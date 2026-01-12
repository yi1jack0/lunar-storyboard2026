"""
Stripe Credit Pack Integration for Lunar Storyboard Generator
Cost per generation: ~$0.40
Pricing: 3-5x markup for profit
Free tier: 2 credits every 3 days

Flask Blueprint for credit management and Stripe payments.
"""

import os
import stripe
from datetime import datetime, timedelta
from flask import Blueprint, request, jsonify, g
from functools import wraps
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests

# ============ CONFIGURATION ============

# Stripe Configuration
STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY')
STRIPE_WEBHOOK_SECRET = os.environ.get('STRIPE_WEBHOOK_SECRET')
FRONTEND_URL = os.environ.get('FRONTEND_URL', 'https://gen-lang-client-0588247855.web.app')
GOOGLE_CLIENT_ID = os.environ.get('GOOGLE_CLIENT_ID', '564440783008-38upbdbim2lv4ipq6la18mq0bfnotlg2.apps.googleusercontent.com')

# Initialize Stripe
if STRIPE_SECRET_KEY:
    stripe.api_key = STRIPE_SECRET_KEY

# Credit Pack Configuration
CREDIT_PACKS = {
    'pack_10': {
        'credits': 10,
        'price': 1200,        # $12.00 in cents
        'price_display': '$12',
        'per_credit': '$1.20',
        'stripe_price_id': os.environ.get('STRIPE_PRICE_10_PACK', 'price_1SoH0dDSHTBMOBmxpIHHubgU')
    },
    'pack_25': {
        'credits': 25,
        'price': 2500,        # $25.00
        'price_display': '$25',
        'per_credit': '$1.00',
        'stripe_price_id': os.environ.get('STRIPE_PRICE_25_PACK', 'price_1SoH1mDSHTBMOBmxBuv2bb1i'),
        'badge': 'POPULAR'
    },
    'pack_60': {
        'credits': 60,
        'price': 4800,        # $48.00
        'price_display': '$48',
        'per_credit': '$0.80',
        'stripe_price_id': os.environ.get('STRIPE_PRICE_60_PACK', 'price_1SoH20DSHTBMOBmxmaph0QF0'),
        'badge': 'BEST VALUE'
    }
}

FREE_CREDITS = 3
FREE_RESET_DAYS = 3

# ============ IN-MEMORY STORE (for development/testing) ============

# Simple in-memory store for development/testing
# Structure: { user_id: { email, credits: {paid, free_remaining, free_reset_at}, ... } }
_users_store = {}
_purchases_store = []


class InMemoryUserStore:
    """
    In-memory user store for local development.
    Data is lost when server restarts.
    """
    
    @staticmethod
    def get_user(user_id: str) -> dict | None:
        return _users_store.get(user_id)
    
    @staticmethod
    def create_user(user_id: str, email: str) -> dict:
        now = datetime.utcnow()
        user = {
            'id': user_id,
            'email': email,
            'created_at': now.isoformat(),
            'stripe_customer_id': None,
            'credits': {
                'paid': 0,
                'free_remaining': FREE_CREDITS,
                'free_reset_at': (now + timedelta(days=FREE_RESET_DAYS)).isoformat()
            },
            'total_generations': 0
        }
        _users_store[user_id] = user
        return user
    
    @staticmethod
    def update_user(user_id: str, updates: dict) -> dict | None:
        if user_id not in _users_store:
            return None
        _users_store[user_id].update(updates)
        return _users_store[user_id]
    
    @staticmethod
    def update_credits(user_id: str, paid: int = None, free_remaining: int = None, 
                       free_reset_at: str = None, partial_used: float = None) -> dict | None:
        if user_id not in _users_store:
            return None
        if paid is not None:
            _users_store[user_id]['credits']['paid'] = paid
        if free_remaining is not None:
            _users_store[user_id]['credits']['free_remaining'] = free_remaining
        if free_reset_at is not None:
            _users_store[user_id]['credits']['free_reset_at'] = free_reset_at
        if partial_used is not None:
            _users_store[user_id]['credits']['partial_used'] = partial_used
        return _users_store[user_id]
    
    @staticmethod
    def increment_generations(user_id: str) -> int:
        if user_id not in _users_store:
            return 0
        _users_store[user_id]['total_generations'] += 1
        return _users_store[user_id]['total_generations']
    
    @staticmethod
    def add_paid_credits(user_id: str, credits: int) -> int:
        if user_id not in _users_store:
            return 0
        _users_store[user_id]['credits']['paid'] += credits
        return _users_store[user_id]['credits']['paid']
    
    @staticmethod
    def log_purchase(user_id: str, credits: int, amount: int, currency: str, 
                     stripe_session_id: str) -> dict:
        purchase = {
            'user_id': user_id,
            'credits': credits,
            'amount': amount,
            'currency': currency,
            'stripe_session_id': stripe_session_id,
            'created_at': datetime.utcnow().isoformat()
        }
        _purchases_store.append(purchase)
        return purchase
    
    @staticmethod
    def get_all_users() -> list:
        """Get all users (for admin panel)"""
        users = []
        for user_id, user_data in _users_store.items():
            users.append({
                'id': user_id,
                'email': user_data.get('email', 'Unknown'),
                'credits': user_data.get('credits', {}),
                'total_generations': user_data.get('total_generations', 0)
            })
        return users
    
    @staticmethod
    def clear_all():
        """Clear all data (for testing)"""
        _users_store.clear()
        _purchases_store.clear()


# UserStore will be set to either InMemoryUserStore or FirestoreUserStore
# based on environment (see bottom of file)
UserStore = InMemoryUserStore  # Default, may be overwritten below


# ============ HELPER FUNCTIONS ============

def get_or_create_user(user_id: str, email: str) -> dict:
    """Get existing user or create new one with free credits."""
    store = _get_user_store()
    try:
        user = store.get_user(user_id)
    except Exception as e:
        print(f"Firestore get_user failed: {e}, falling back to in-memory")
        _firestore_state['failed'] = True
        store = InMemoryUserStore
        user = store.get_user(user_id)

    if user is None:
        try:
            user = store.create_user(user_id, email)
        except Exception as e:
            print(f"Firestore create_user failed: {e}, falling back to in-memory")
            _firestore_state['failed'] = True
            store = InMemoryUserStore
            user = store.create_user(user_id, email)
    return user


def check_free_credits_reset(user_id: str) -> dict:
    """Check and reset free credits if 3 days have passed."""
    store = _get_user_store()
    try:
        user = store.get_user(user_id)
    except Exception as e:
        print(f"Firestore get_user failed in check_free_credits_reset: {e}")
        _firestore_state['failed'] = True
        store = InMemoryUserStore
        user = store.get_user(user_id)

    if not user:
        return {'free_remaining': 0, 'free_reset_at': None}
    
    now = datetime.utcnow()
    reset_at_str = user['credits'].get('free_reset_at')
    
    if reset_at_str:
        reset_at = datetime.fromisoformat(reset_at_str)
        if now >= reset_at:
            # Reset free credits
            new_reset_at = now + timedelta(days=FREE_RESET_DAYS)
            store.update_credits(
                user_id,
                free_remaining=FREE_CREDITS,
                free_reset_at=new_reset_at.isoformat()
            )
            return {
                'free_remaining': FREE_CREDITS,
                'free_reset_at': new_reset_at.isoformat()
            }
    
    return {
        'free_remaining': user['credits']['free_remaining'],
        'free_reset_at': reset_at_str
    }


def verify_google_token(token: str) -> dict:
    """Verify Google OAuth token and return user info."""
    idinfo = id_token.verify_oauth2_token(
        token, 
        google_requests.Request(), 
        GOOGLE_CLIENT_ID
    )
    return {
        'id': idinfo['sub'],
        'email': idinfo.get('email', ''),
        'name': idinfo.get('name', '')
    }


# ============ AUTHENTICATION DECORATOR ============

def require_credits_auth(f):
    """Decorator to require authentication and set g.user"""
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'error': 'Unauthorized'}), 401
        
        token = auth_header.split(' ')[1]
        
        try:
            user_info = verify_google_token(token)
            g.user = user_info
        except ValueError as e:
            return jsonify({'error': f'Invalid token: {str(e)}'}), 401
        except Exception as e:
            return jsonify({'error': 'Authentication failed'}), 401
        
        return f(*args, **kwargs)
    return decorated


# ============ FLASK BLUEPRINT ============

credits_bp = Blueprint('credits', __name__)


@credits_bp.route('/credits/status', methods=['GET'])
@require_credits_auth
def get_credit_status():
    """
    GET /credits/status
    Returns user's current credit balance and free reset time.
    """
    try:
        print(f"Getting credit status for user: {g.user['id']}, email: {g.user['email']}")
        user = get_or_create_user(g.user['id'], g.user['email'])
        print(f"User data: {user}")
        free_status = check_free_credits_reset(g.user['id'])
        print(f"Free status: {free_status}")
        
        # Recalculate total available
        total_credits = user['credits']['paid'] + free_status['free_remaining']
        
        return jsonify({
            'success': True,
            'credits': {
                'total': total_credits,
                'paid': user['credits']['paid'],
                'free': free_status['free_remaining'],
                'free_reset_at': free_status['free_reset_at'],
                'free_reset_days': FREE_RESET_DAYS
            },
            'total_generations': user['total_generations']
        })
    except Exception as e:
        import traceback
        error_trace = traceback.format_exc()
        print(f"Credit status error: {str(e)}")
        print(f"Full traceback: {error_trace}")
        return jsonify({'error': f'Failed to get credit status: {str(e)}'}), 500


@credits_bp.route('/credits/packs', methods=['GET'])
def get_credit_packs():
    """
    GET /credits/packs
    Returns available credit packs for purchase.
    """
    packs = []
    for pack_id, pack in CREDIT_PACKS.items():
        packs.append({
            'id': pack_id,
            'credits': pack['credits'],
            'price': pack['price_display'],
            'price_cents': pack['price'],
            'price_per_credit': pack['per_credit'],
            'badge': pack.get('badge')
        })
    
    return jsonify({'packs': packs})


@credits_bp.route('/credits/checkout', methods=['POST'])
@require_credits_auth
def create_checkout():
    """
    POST /credits/checkout
    Create Stripe checkout session for credit pack purchase.
    """
    if not STRIPE_SECRET_KEY:
        return jsonify({'error': 'Stripe not configured'}), 500
    
    data = request.get_json() or {}
    pack_id = data.get('packId')
    
    if not pack_id or pack_id not in CREDIT_PACKS:
        return jsonify({'error': 'Invalid pack selected'}), 400
    
    pack = CREDIT_PACKS[pack_id]
    
    try:
        # Get or create user
        user = get_or_create_user(g.user['id'], g.user['email'])
        customer_id = user.get('stripe_customer_id')
        store = _get_user_store()

        # Create Stripe customer if needed
        if not customer_id:
            customer = stripe.Customer.create(
                email=g.user['email'],
                metadata={'userId': g.user['id']}
            )
            customer_id = customer.id
            store.update_user(g.user['id'], {'stripe_customer_id': customer_id})
        
        # Create checkout session
        session = stripe.checkout.Session.create(
            customer=customer_id,
            mode='payment',
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'usd',
                    'product_data': {
                        'name': f"{pack['credits']} Generation Credits",
                        'description': f"{pack['credits']} credits for Lunar Storyboard Generator"
                    },
                    'unit_amount': pack['price']
                },
                'quantity': 1
            }],
            metadata={
                'userId': g.user['id'],
                'packId': pack_id,
                'credits': str(pack['credits'])
            },
            success_url=f"{FRONTEND_URL}?purchase=success&credits={pack['credits']}",
            cancel_url=f"{FRONTEND_URL}?purchase=canceled"
        )
        
        return jsonify({
            'sessionId': session.id,
            'url': session.url
        })
        
    except stripe.error.StripeError as e:
        return jsonify({'error': f'Stripe error: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'Failed to create checkout: {str(e)}'}), 500


@credits_bp.route('/credits/use', methods=['POST'])
@require_credits_auth
def use_credit():
    """
    POST /credits/use
    Deduct 1 credit for generation (call this before generating).
    Uses free credits first, then paid.
    """
    try:
        store = _get_user_store()
        user = store.get_user(g.user['id'])
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Check free credit reset first
        now = datetime.utcnow()
        reset_at_str = user['credits'].get('free_reset_at')
        
        free_remaining = user['credits']['free_remaining']
        new_reset_at = reset_at_str
        
        if reset_at_str:
            reset_at = datetime.fromisoformat(reset_at_str)
            if now >= reset_at:
                free_remaining = FREE_CREDITS
                new_reset_at = (now + timedelta(days=FREE_RESET_DAYS)).isoformat()
        
        paid_credits = user['credits']['paid']
        total_credits = paid_credits + free_remaining
        
        if total_credits < 1:
            return jsonify({
                'error': 'Insufficient credits',
                'code': 'INSUFFICIENT_CREDITS'
            }), 402
        
        # Deduct: use free credits first, then paid
        used_free_credit = False
        if free_remaining > 0:
            new_free = free_remaining - 1
            new_paid = paid_credits
            used_free_credit = True
        else:
            new_free = free_remaining
            new_paid = paid_credits - 1
        
        # Update user credits
        store.update_credits(
            g.user['id'],
            paid=new_paid,
            free_remaining=new_free,
            free_reset_at=new_reset_at
        )
        store.increment_generations(g.user['id'])
        
        return jsonify({
            'success': True,
            'credits_remaining': new_paid + new_free,
            'used_free_credit': used_free_credit
        })
        
    except Exception as e:
        return jsonify({'error': f'Failed to use credit: {str(e)}'}), 500


@credits_bp.route('/credits/use-partial', methods=['POST'])
@require_credits_auth
def use_partial_credit():
    """
    POST /credits/use-partial
    Deduct a partial credit (e.g., 0.5 for regeneration).
    Accumulates partial usage - when total reaches 1, deducts a full credit.
    """
    try:
        data = request.json or {}
        amount = data.get('amount', 0.5)  # Default to 0.5 credit

        if amount <= 0 or amount > 1:
            return jsonify({'error': 'Amount must be between 0 and 1'}), 400

        store = _get_user_store()
        user = store.get_user(g.user['id'])
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get current partial credit accumulator
        partial_used = user['credits'].get('partial_used', 0.0)
        
        # Check free credit reset first
        now = datetime.utcnow()
        reset_at_str = user['credits'].get('free_reset_at')
        
        free_remaining = user['credits']['free_remaining']
        new_reset_at = reset_at_str
        
        if reset_at_str:
            reset_at = datetime.fromisoformat(reset_at_str)
            if now >= reset_at:
                free_remaining = FREE_CREDITS
                new_reset_at = (now + timedelta(days=FREE_RESET_DAYS)).isoformat()
        
        paid_credits = user['credits']['paid']
        total_credits = paid_credits + free_remaining
        
        # Check if we have enough credits
        # We need at least the partial amount OR enough to complete a full credit
        new_partial = partial_used + amount
        credits_to_deduct = int(new_partial)  # How many full credits to deduct
        remaining_partial = new_partial - credits_to_deduct  # Leftover partial
        
        if credits_to_deduct > 0 and total_credits < credits_to_deduct:
            return jsonify({
                'error': 'Insufficient credits',
                'code': 'INSUFFICIENT_CREDITS'
            }), 402
        
        # Deduct full credits if needed
        new_free = free_remaining
        new_paid = paid_credits
        used_free_credit = False
        
        for _ in range(credits_to_deduct):
            if new_free > 0:
                new_free -= 1
                used_free_credit = True
            else:
                new_paid -= 1
        
        # Update user credits with new partial accumulator
        store.update_credits(
            g.user['id'],
            paid=new_paid,
            free_remaining=new_free,
            free_reset_at=new_reset_at,
            partial_used=remaining_partial
        )
        
        return jsonify({
            'success': True,
            'amount_used': amount,
            'credits_deducted': credits_to_deduct,
            'credits_remaining': new_paid + new_free,
            'partial_accumulated': remaining_partial,
            'used_free_credit': used_free_credit
        })
        
    except Exception as e:
        return jsonify({'error': f'Failed to use partial credit: {str(e)}'}), 500


@credits_bp.route('/credits/refund', methods=['POST'])
@require_credits_auth
def refund_credit():
    """
    POST /credits/refund
    Refund 1 credit if generation failed.
    Call this if generation fails after /credits/use was called.
    """
    try:
        store = _get_user_store()
        user = store.get_user(g.user['id'])

        if not user:
            return jsonify({'error': 'User not found'}), 404

        # Refund to free credits first (up to FREE_CREDITS), then to paid
        free_remaining = user['credits']['free_remaining']
        paid_credits = user['credits']['paid']

        if free_remaining < FREE_CREDITS:
            new_free = free_remaining + 1
            new_paid = paid_credits
        else:
            new_free = free_remaining
            new_paid = paid_credits + 1

        store.update_credits(
            g.user['id'],
            paid=new_paid,
            free_remaining=new_free
        )

        # Decrement generation count
        if user['total_generations'] > 0:
            _users_store[g.user['id']]['total_generations'] -= 1
        
        return jsonify({
            'success': True,
            'credits_remaining': new_paid + new_free,
            'message': 'Credit refunded due to generation failure'
        })
        
    except Exception as e:
        return jsonify({'error': f'Failed to refund credit: {str(e)}'}), 500


@credits_bp.route('/webhook', methods=['POST'])
def stripe_webhook():
    """
    POST /webhook
    Stripe webhook handler for payment events.
    """
    if not STRIPE_WEBHOOK_SECRET:
        return jsonify({'error': 'Webhook not configured'}), 500
    
    payload = request.get_data()
    sig_header = request.headers.get('Stripe-Signature')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, STRIPE_WEBHOOK_SECRET
        )
    except ValueError:
        return jsonify({'error': 'Invalid payload'}), 400
    except stripe.error.SignatureVerificationError:
        return jsonify({'error': 'Invalid signature'}), 400
    
    # Handle the event
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        
        user_id = session['metadata'].get('userId')
        credits = int(session['metadata'].get('credits', 0))
        
        if user_id and credits:
            # Add credits to user
            store = _get_user_store()
            store.add_paid_credits(user_id, credits)

            # Log the purchase
            store.log_purchase(
                user_id=user_id,
                credits=credits,
                amount=session.get('amount_total', 0),
                currency=session.get('currency', 'usd'),
                stripe_session_id=session['id']
            )
            
            print(f"Added {credits} credits to user {user_id}")
    
    elif event['type'] == 'payment_intent.payment_failed':
        payment_intent = event['data']['object']
        print(f"Payment failed: {payment_intent['id']}")
    
    return jsonify({'received': True})


# ============ ADMIN/DEBUG ENDPOINTS ============
# Protected by simple secret key for admin access

ADMIN_SECRET = 'qianqian2026'  # Simple secret for admin panel

def check_admin_secret():
    """Check if request has valid admin secret"""
    secret = request.headers.get('X-Admin-Secret')
    return secret == ADMIN_SECRET


@credits_bp.route('/credits/debug/user/<user_id>', methods=['GET'])
def debug_get_user(user_id):
    """Debug endpoint to view user data"""
    if not check_admin_secret():
        return jsonify({'error': 'Not available'}), 404

    store = _get_user_store()
    user = store.get_user(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user)


@credits_bp.route('/credits/debug/add', methods=['POST'])
def debug_add_credits():
    """Debug endpoint to add credits"""
    if not check_admin_secret():
        return jsonify({'error': 'Not available'}), 404

    data = request.get_json() or {}
    user_id = data.get('userId')
    credits = data.get('credits', 10)

    if not user_id:
        return jsonify({'error': 'userId required'}), 400

    store = _get_user_store()
    user = store.get_user(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404

    store.add_paid_credits(user_id, credits)
    return jsonify({'success': True, 'added': credits})


@credits_bp.route('/credits/debug/users', methods=['GET'])
def debug_list_users():
    """Debug endpoint to list all users"""
    if not check_admin_secret():
        return jsonify({'error': 'Not available'}), 404

    store = _get_user_store()
    users = store.get_all_users()
    return jsonify({'users': users})


@credits_bp.route('/credits/debug/create-user', methods=['POST'])
def debug_create_user():
    """Debug endpoint to create a test user"""
    if not check_admin_secret():
        return jsonify({'error': 'Not available'}), 404

    data = request.get_json() or {}
    email = data.get('email', '')

    if not email:
        return jsonify({'error': 'email required'}), 400

    # Generate a simple user ID from email
    import hashlib
    user_id = hashlib.md5(email.encode()).hexdigest()[:16]

    store = _get_user_store()
    # Check if user already exists
    existing = store.get_user(user_id)
    if existing:
        return jsonify({'error': 'User already exists', 'user': existing}), 409

    user = store.create_user(user_id, email)
    return jsonify({'success': True, 'user': user})


# ============ FIRESTORE IMPLEMENTATION (Production) ============

class FirestoreUserStore:
    """
    Firestore implementation of UserStore for production.
    Cloud Run automatically has access to Firestore via default credentials.
    """
    
    _db = None
    _initialized = False
    
    @classmethod
    def _get_db(cls):
        if cls._db is None:
            try:
                import firebase_admin
                from firebase_admin import firestore, credentials

                # Initialize Firebase (uses default credentials in Cloud Run)
                if not firebase_admin._apps:
                    # Use application default credentials
                    firebase_admin.initialize_app()
                    print("Firebase Admin initialized successfully")

                cls._db = firestore.client()
                print("Firestore client created successfully")
            except Exception as e:
                print(f"Firestore initialization error: {e}")
                print(f"Error type: {type(e).__name__}")
                print("Falling back to in-memory storage for this request")
                cls._db = None
                _firestore_state['failed'] = True
                raise  # Re-raise so caller knows to use fallback
        return cls._db
    
    @classmethod
    def get_user(cls, user_id: str) -> dict | None:
        db = cls._get_db()
        doc = db.collection('users').document(user_id).get()
        if doc.exists:
            data = doc.to_dict()
            data['id'] = user_id
            # Convert Firestore timestamps to ISO strings
            if 'created_at' in data and hasattr(data['created_at'], 'isoformat'):
                data['created_at'] = data['created_at'].isoformat()
            if 'credits' in data and 'free_reset_at' in data['credits']:
                if hasattr(data['credits']['free_reset_at'], 'isoformat'):
                    data['credits']['free_reset_at'] = data['credits']['free_reset_at'].isoformat()
            return data
        return None
    
    @classmethod
    def create_user(cls, user_id: str, email: str) -> dict:
        db = cls._get_db()
        
        now = datetime.utcnow()
        user = {
            'email': email,
            'created_at': now,
            'stripe_customer_id': None,
            'credits': {
                'paid': 0,
                'free_remaining': FREE_CREDITS,
                'free_reset_at': now + timedelta(days=FREE_RESET_DAYS)
            },
            'total_generations': 0
        }
        
        db.collection('users').document(user_id).set(user)
        user['id'] = user_id
        # Return with ISO strings
        user['created_at'] = now.isoformat()
        user['credits']['free_reset_at'] = user['credits']['free_reset_at'].isoformat()
        return user
    
    @classmethod
    def update_user(cls, user_id: str, updates: dict) -> dict | None:
        db = cls._get_db()
        user_ref = db.collection('users').document(user_id)
        
        if not user_ref.get().exists:
            return None
        
        user_ref.update(updates)
        return cls.get_user(user_id)
    
    @classmethod
    def update_credits(cls, user_id: str, paid: int = None, free_remaining: int = None,
                       free_reset_at: str = None, partial_used: float = None) -> dict | None:
        db = cls._get_db()
        user_ref = db.collection('users').document(user_id)
        
        if not user_ref.get().exists:
            return None
        
        updates = {}
        if paid is not None:
            updates['credits.paid'] = paid
        if free_remaining is not None:
            updates['credits.free_remaining'] = free_remaining
        if free_reset_at is not None:
            updates['credits.free_reset_at'] = datetime.fromisoformat(free_reset_at)
        if partial_used is not None:
            updates['credits.partial_used'] = partial_used
        
        if updates:
            user_ref.update(updates)
        
        return cls.get_user(user_id)
    
    @classmethod
    def increment_generations(cls, user_id: str) -> int:
        from firebase_admin import firestore
        db = cls._get_db()
        
        user_ref = db.collection('users').document(user_id)
        user_ref.update({
            'total_generations': firestore.Increment(1)
        })
        
        user = user_ref.get().to_dict()
        return user.get('total_generations', 0)
    
    @classmethod
    def add_paid_credits(cls, user_id: str, credits: int) -> int:
        from firebase_admin import firestore
        db = cls._get_db()
        
        user_ref = db.collection('users').document(user_id)
        user_ref.update({
            'credits.paid': firestore.Increment(credits)
        })
        
        user = user_ref.get().to_dict()
        return user['credits']['paid']
    
    @classmethod
    def log_purchase(cls, user_id: str, credits: int, amount: int,
                     currency: str, stripe_session_id: str) -> dict:
        db = cls._get_db()
        
        purchase = {
            'user_id': user_id,
            'credits': credits,
            'amount': amount,
            'currency': currency,
            'stripe_session_id': stripe_session_id,
            'created_at': datetime.utcnow()
        }
        
        db.collection('purchases').add(purchase)
        return purchase
    
    @classmethod
    def get_all_users(cls) -> list:
        """Get all users (for admin panel)"""
        db = cls._get_db()
        users = []
        for doc in db.collection('users').stream():
            user_data = doc.to_dict()
            user_data['id'] = doc.id
            # Convert timestamps
            if 'created_at' in user_data and hasattr(user_data['created_at'], 'isoformat'):
                user_data['created_at'] = user_data['created_at'].isoformat()
            if 'credits' in user_data and 'free_reset_at' in user_data['credits']:
                if hasattr(user_data['credits']['free_reset_at'], 'isoformat'):
                    user_data['credits']['free_reset_at'] = user_data['credits']['free_reset_at'].isoformat()
            users.append(user_data)
        return users
    
    @classmethod
    def clear_all(cls):
        """Clear all data (for testing only - be careful!)"""
        pass  # Not implemented for safety


# ============ AUTO-SELECT STORE BASED ON ENVIRONMENT ============
# Use Firestore in production (Cloud Run), in-memory for local development

def _is_cloud_run():
    """Check if running on Cloud Run - more robust detection"""
    k_service = os.environ.get('K_SERVICE')
    flask_env = os.environ.get('FLASK_ENV')
    cloud_run_env = os.environ.get('CLOUD_RUN')
    region = os.environ.get('CLOUD_RUN_REGION')
    print(f"Environment check: K_SERVICE={k_service}, FLASK_ENV={flask_env}, CLOUD_RUN={cloud_run_env}, REGION={region}")
    return k_service is not None or flask_env == 'production' or cloud_run_env is not None

# Track if Firestore failed - use a dict for module-level mutability
_firestore_state = {'failed': False, 'tried': False}

def _get_user_store():
    """Get the appropriate user store, with runtime fallback to in-memory if Firestore fails"""
    global UserStore
    if _firestore_state['failed']:
        return InMemoryUserStore
    return UserStore

# Initial store selection at module load time
if _is_cloud_run() and not _firestore_state['tried']:
    try:
        print("Attempting to use Firestore for persistent storage...")
        # Test Firestore connection
        UserStore = FirestoreUserStore
        # Quick test to verify connection works
        test_db = FirestoreUserStore._get_db()
        print("Firestore connection successful")
        _firestore_state['tried'] = True
    except Exception as e:
        print(f"Firestore initialization failed: {e}")
        print("Falling back to in-memory storage")
        _firestore_state['failed'] = True
        _firestore_state['tried'] = True
        UserStore = InMemoryUserStore
else:
    print("Using in-memory storage (development mode)")
    # UserStore already set to InMemoryUserStore above
