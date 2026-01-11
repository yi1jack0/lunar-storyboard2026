"""
Unit Tests for Stripe Credits Module
Run with: python -m pytest test_stripe_credits.py -v
Or: python test_stripe_credits.py
"""

import unittest
from unittest.mock import patch, MagicMock
from datetime import datetime, timedelta
import json
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Mock stripe before importing our module
sys.modules['stripe'] = MagicMock()

from flask import Flask
from stripe_credits import (
    credits_bp, 
    UserStore, 
    get_or_create_user, 
    check_free_credits_reset,
    FREE_CREDITS,
    FREE_RESET_DAYS,
    CREDIT_PACKS
)


class TestUserStore(unittest.TestCase):
    """Test the in-memory UserStore"""
    
    def setUp(self):
        """Clear store before each test"""
        UserStore.clear_all()
    
    def test_create_user(self):
        """Test creating a new user"""
        user = UserStore.create_user('test_user_1', 'test@example.com')
        
        self.assertEqual(user['id'], 'test_user_1')
        self.assertEqual(user['email'], 'test@example.com')
        self.assertEqual(user['credits']['paid'], 0)
        self.assertEqual(user['credits']['free_remaining'], FREE_CREDITS)
        self.assertEqual(user['total_generations'], 0)
        self.assertIsNone(user['stripe_customer_id'])
    
    def test_get_user(self):
        """Test retrieving a user"""
        UserStore.create_user('test_user_2', 'test2@example.com')
        user = UserStore.get_user('test_user_2')
        
        self.assertIsNotNone(user)
        self.assertEqual(user['email'], 'test2@example.com')
    
    def test_get_nonexistent_user(self):
        """Test retrieving non-existent user returns None"""
        user = UserStore.get_user('nonexistent')
        self.assertIsNone(user)
    
    def test_update_credits(self):
        """Test updating user credits"""
        UserStore.create_user('test_user_3', 'test3@example.com')
        UserStore.update_credits('test_user_3', paid=10, free_remaining=1)
        
        user = UserStore.get_user('test_user_3')
        self.assertEqual(user['credits']['paid'], 10)
        self.assertEqual(user['credits']['free_remaining'], 1)
    
    def test_add_paid_credits(self):
        """Test adding paid credits"""
        UserStore.create_user('test_user_4', 'test4@example.com')
        UserStore.add_paid_credits('test_user_4', 25)
        
        user = UserStore.get_user('test_user_4')
        self.assertEqual(user['credits']['paid'], 25)
        
        # Add more
        UserStore.add_paid_credits('test_user_4', 10)
        user = UserStore.get_user('test_user_4')
        self.assertEqual(user['credits']['paid'], 35)
    
    def test_increment_generations(self):
        """Test incrementing generation count"""
        UserStore.create_user('test_user_5', 'test5@example.com')
        
        count = UserStore.increment_generations('test_user_5')
        self.assertEqual(count, 1)
        
        count = UserStore.increment_generations('test_user_5')
        self.assertEqual(count, 2)
    
    def test_log_purchase(self):
        """Test logging a purchase"""
        purchase = UserStore.log_purchase(
            user_id='test_user',
            credits=25,
            amount=2500,
            currency='usd',
            stripe_session_id='cs_test_123'
        )
        
        self.assertEqual(purchase['credits'], 25)
        self.assertEqual(purchase['amount'], 2500)
        self.assertIn('created_at', purchase)


class TestCreditHelpers(unittest.TestCase):
    """Test helper functions"""
    
    def setUp(self):
        UserStore.clear_all()
    
    def test_get_or_create_user_new(self):
        """Test get_or_create creates new user"""
        user = get_or_create_user('new_user', 'new@example.com')
        
        self.assertEqual(user['id'], 'new_user')
        self.assertEqual(user['credits']['free_remaining'], FREE_CREDITS)
    
    def test_get_or_create_user_existing(self):
        """Test get_or_create returns existing user"""
        UserStore.create_user('existing_user', 'existing@example.com')
        UserStore.update_credits('existing_user', paid=50)
        
        user = get_or_create_user('existing_user', 'existing@example.com')
        
        self.assertEqual(user['credits']['paid'], 50)
    
    def test_check_free_credits_reset_not_due(self):
        """Test free credits don't reset before time"""
        UserStore.create_user('reset_test_1', 'reset1@example.com')
        UserStore.update_credits('reset_test_1', free_remaining=0)
        
        # Reset is in the future, so should not reset
        result = check_free_credits_reset('reset_test_1')
        
        self.assertEqual(result['free_remaining'], 0)
    
    def test_check_free_credits_reset_due(self):
        """Test free credits reset when time is up"""
        UserStore.create_user('reset_test_2', 'reset2@example.com')
        
        # Set reset time to the past
        past_time = (datetime.utcnow() - timedelta(days=1)).isoformat()
        UserStore.update_credits('reset_test_2', free_remaining=0, free_reset_at=past_time)
        
        result = check_free_credits_reset('reset_test_2')
        
        self.assertEqual(result['free_remaining'], FREE_CREDITS)


class TestCreditsAPI(unittest.TestCase):
    """Test the Flask API endpoints"""
    
    def setUp(self):
        """Set up test client"""
        UserStore.clear_all()
        
        self.app = Flask(__name__)
        self.app.register_blueprint(credits_bp)
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
        
        # Create a test user
        self.test_user_id = 'google_user_123'
        self.test_email = 'testuser@gmail.com'
        UserStore.create_user(self.test_user_id, self.test_email)
    
    def _mock_auth(self, user_id='google_user_123', email='testuser@gmail.com'):
        """Helper to mock authentication"""
        return patch('stripe_credits.verify_google_token', return_value={
            'id': user_id,
            'email': email,
            'name': 'Test User'
        })
    
    def test_get_credit_packs(self):
        """Test GET /credits/packs returns available packs"""
        response = self.client.get('/credits/packs')
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        
        self.assertIn('packs', data)
        self.assertEqual(len(data['packs']), 3)
        
        # Check pack structure
        pack_ids = [p['id'] for p in data['packs']]
        self.assertIn('pack_10', pack_ids)
        self.assertIn('pack_25', pack_ids)
        self.assertIn('pack_60', pack_ids)
    
    def test_get_credit_status_unauthorized(self):
        """Test GET /credits/status without auth returns 401"""
        response = self.client.get('/credits/status')
        self.assertEqual(response.status_code, 401)
    
    def test_get_credit_status_authorized(self):
        """Test GET /credits/status with auth returns credit info"""
        with self._mock_auth():
            response = self.client.get(
                '/credits/status',
                headers={'Authorization': 'Bearer fake_token'}
            )
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        
        self.assertTrue(data['success'])
        self.assertIn('credits', data)
        self.assertEqual(data['credits']['free'], FREE_CREDITS)
        self.assertEqual(data['credits']['paid'], 0)
        self.assertEqual(data['credits']['total'], FREE_CREDITS)
    
    def test_use_credit_success(self):
        """Test POST /credits/use deducts a credit"""
        with self._mock_auth():
            response = self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        
        self.assertTrue(data['success'])
        self.assertTrue(data['used_free_credit'])
        self.assertEqual(data['credits_remaining'], FREE_CREDITS - 1)
    
    def test_use_credit_uses_free_first(self):
        """Test that free credits are used before paid"""
        # Give user some paid credits
        UserStore.update_credits(self.test_user_id, paid=10, free_remaining=2)
        
        with self._mock_auth():
            response = self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
        
        data = json.loads(response.data)
        self.assertTrue(data['used_free_credit'])
        
        # Check that paid credits weren't touched
        user = UserStore.get_user(self.test_user_id)
        self.assertEqual(user['credits']['paid'], 10)
        self.assertEqual(user['credits']['free_remaining'], 1)
    
    def test_use_credit_uses_paid_when_no_free(self):
        """Test that paid credits are used when no free credits"""
        UserStore.update_credits(self.test_user_id, paid=10, free_remaining=0)
        
        with self._mock_auth():
            response = self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
        
        data = json.loads(response.data)
        self.assertFalse(data['used_free_credit'])
        
        user = UserStore.get_user(self.test_user_id)
        self.assertEqual(user['credits']['paid'], 9)
    
    def test_use_credit_insufficient(self):
        """Test POST /credits/use with no credits returns 402"""
        UserStore.update_credits(self.test_user_id, paid=0, free_remaining=0)
        
        with self._mock_auth():
            response = self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
        
        self.assertEqual(response.status_code, 402)
        data = json.loads(response.data)
        self.assertEqual(data['code'], 'INSUFFICIENT_CREDITS')
    
    def test_refund_credit(self):
        """Test POST /credits/refund restores a credit"""
        # Use a credit first
        UserStore.update_credits(self.test_user_id, paid=0, free_remaining=1)
        
        with self._mock_auth():
            # Use the credit
            self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
            
            # Now refund
            response = self.client.post(
                '/credits/refund',
                headers={'Authorization': 'Bearer fake_token'}
            )
        
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data['success'])
        
        # Check credit was restored
        user = UserStore.get_user(self.test_user_id)
        self.assertEqual(user['credits']['free_remaining'], 1)
    
    def test_checkout_invalid_pack(self):
        """Test POST /credits/checkout with invalid pack returns 400"""
        with self._mock_auth():
            with patch('stripe_credits.STRIPE_SECRET_KEY', 'sk_test_fake'):
                response = self.client.post(
                    '/credits/checkout',
                    headers={
                        'Authorization': 'Bearer fake_token',
                        'Content-Type': 'application/json'
                    },
                    data=json.dumps({'packId': 'invalid_pack'})
                )
        
        self.assertEqual(response.status_code, 400)


class TestStripeWebhook(unittest.TestCase):
    """Test Stripe webhook handling"""
    
    def setUp(self):
        UserStore.clear_all()
        
        self.app = Flask(__name__)
        self.app.register_blueprint(credits_bp)
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
        
        # Create test user
        UserStore.create_user('webhook_test_user', 'webhook@example.com')
    
    @patch('stripe_credits.STRIPE_WEBHOOK_SECRET', 'whsec_test')
    @patch('stripe_credits.stripe')
    def test_webhook_checkout_completed(self, mock_stripe):
        """Test webhook adds credits on successful checkout"""
        # Mock the webhook event
        mock_event = {
            'type': 'checkout.session.completed',
            'data': {
                'object': {
                    'id': 'cs_test_123',
                    'metadata': {
                        'userId': 'webhook_test_user',
                        'credits': '25'
                    },
                    'amount_total': 2500,
                    'currency': 'usd'
                }
            }
        }
        
        mock_stripe.Webhook.construct_event.return_value = mock_event
        
        response = self.client.post(
            '/webhook',
            data=json.dumps(mock_event),
            headers={
                'Content-Type': 'application/json',
                'Stripe-Signature': 'test_sig'
            }
        )
        
        self.assertEqual(response.status_code, 200)
        
        # Check credits were added
        user = UserStore.get_user('webhook_test_user')
        self.assertEqual(user['credits']['paid'], 25)


class TestCreditPackConfiguration(unittest.TestCase):
    """Test credit pack configuration"""
    
    def test_pack_10_config(self):
        """Test 10-credit pack configuration"""
        pack = CREDIT_PACKS['pack_10']
        self.assertEqual(pack['credits'], 10)
        self.assertEqual(pack['price'], 1200)
        self.assertEqual(pack['price_display'], '$12')
    
    def test_pack_25_config(self):
        """Test 25-credit pack configuration"""
        pack = CREDIT_PACKS['pack_25']
        self.assertEqual(pack['credits'], 25)
        self.assertEqual(pack['price'], 2500)
        self.assertEqual(pack['badge'], 'POPULAR')
    
    def test_pack_60_config(self):
        """Test 60-credit pack configuration"""
        pack = CREDIT_PACKS['pack_60']
        self.assertEqual(pack['credits'], 60)
        self.assertEqual(pack['price'], 4800)
        self.assertEqual(pack['badge'], 'BEST VALUE')
    
    def test_free_credits_config(self):
        """Test free tier configuration"""
        self.assertEqual(FREE_CREDITS, 3)
        self.assertEqual(FREE_RESET_DAYS, 3)


class TestIntegrationScenarios(unittest.TestCase):
    """Integration tests for common user scenarios"""
    
    def setUp(self):
        UserStore.clear_all()
        
        self.app = Flask(__name__)
        self.app.register_blueprint(credits_bp)
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()
    
    def _mock_auth(self, user_id='scenario_user', email='scenario@example.com'):
        return patch('stripe_credits.verify_google_token', return_value={
            'id': user_id,
            'email': email,
            'name': 'Scenario User'
        })
    
    def test_new_user_flow(self):
        """Test complete new user flow"""
        with self._mock_auth():
            # 1. Get status (creates user)
            response = self.client.get(
                '/credits/status',
                headers={'Authorization': 'Bearer fake_token'}
            )
            data = json.loads(response.data)
            self.assertEqual(data['credits']['total'], FREE_CREDITS)  # 3 free credits
            
            # 2. Use first free credit (3 -> 2)
            response = self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
            data = json.loads(response.data)
            self.assertEqual(data['credits_remaining'], FREE_CREDITS - 1)  # 2 remaining
            
            # 3. Use second free credit (2 -> 1)
            response = self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
            data = json.loads(response.data)
            self.assertEqual(data['credits_remaining'], FREE_CREDITS - 2)  # 1 remaining
            
            # 4. Use third free credit (1 -> 0)
            response = self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
            data = json.loads(response.data)
            self.assertEqual(data['credits_remaining'], 0)
            
            # 5. Try to use more - should fail
            response = self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
            self.assertEqual(response.status_code, 402)
    
    def test_paid_user_flow(self):
        """Test user with purchased credits"""
        # Create user with paid credits
        UserStore.create_user('paid_user', 'paid@example.com')
        UserStore.update_credits('paid_user', paid=25, free_remaining=0)
        
        with self._mock_auth('paid_user', 'paid@example.com'):
            # Check status
            response = self.client.get(
                '/credits/status',
                headers={'Authorization': 'Bearer fake_token'}
            )
            data = json.loads(response.data)
            self.assertEqual(data['credits']['total'], 25)
            self.assertEqual(data['credits']['paid'], 25)
            
            # Use credit (should use paid since no free)
            response = self.client.post(
                '/credits/use',
                headers={'Authorization': 'Bearer fake_token'}
            )
            data = json.loads(response.data)
            self.assertFalse(data['used_free_credit'])
            self.assertEqual(data['credits_remaining'], 24)


if __name__ == '__main__':
    unittest.main(verbosity=2)
