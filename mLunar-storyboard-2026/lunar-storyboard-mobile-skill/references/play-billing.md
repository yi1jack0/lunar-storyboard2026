# Play Billing Implementation

## Play Console Setup

1. Create **consumable** in-app products:
   - `credits_10` - 10 credits ($12)
   - `credits_25` - 25 credits ($25)
   - `credits_60` - 60 credits ($48)

2. Configure licensing testers
3. Enable Play Integrity API

## Mobile Implementation

```typescript
// src/services/purchaseService.ts
import * as IAP from 'react-native-iap';
import api from './api';
import { useCreditsStore } from '../stores/creditsStore';

let purchaseUpdateSubscription: any = null;

export async function initializePurchases() {
  await IAP.initConnection();

  // CRITICAL: Handle pending purchases on app launch
  const pendingPurchases = await IAP.getAvailablePurchases();
  for (const purchase of pendingPurchases) {
    await processPurchase(purchase);
  }

  // Subscribe to purchase updates
  purchaseUpdateSubscription = IAP.purchaseUpdatedListener(async (purchase) => {
    await processPurchase(purchase);
  });
}

async function processPurchase(purchase: IAP.Purchase) {
  try {
    // 1. Verify with backend
    const result = await api.post('/credits/verify-purchase', {
      purchaseToken: purchase.purchaseToken,
      productId: purchase.productId,
    });

    if (result.data.success) {
      // 2. Finish transaction ONLY after backend confirms
      await IAP.finishTransaction({ purchase, isConsumable: true });

      // 3. Update local state
      useCreditsStore.getState().fetchStatus();
    }
  } catch (error) {
    console.error('Purchase verification failed:', error);
    // Don't finish transaction - will retry on next app launch
  }
}

export async function purchaseCredits(productId: string) {
  return IAP.requestPurchase({ sku: productId });
}

export async function getProducts() {
  return IAP.getProducts({
    skus: ['credits_10', 'credits_25', 'credits_60'],
  });
}

export function cleanupPurchases() {
  purchaseUpdateSubscription?.remove();
  IAP.endConnection();
}
```

## Backend Verification with CONSUME

```python
# routes/play_billing.py
from google.oauth2 import service_account
from googleapiclient.discovery import build
from flask import request, jsonify
import json

PRODUCT_CREDITS = {
    'credits_10': 10,
    'credits_25': 25,
    'credits_60': 60,
}

def get_play_billing_service():
    """Get Play Billing service using Secret Manager credentials."""
    creds_json = get_secret('PLAY_BILLING_SERVICE_ACCOUNT')
    credentials = service_account.Credentials.from_service_account_info(
        json.loads(creds_json),
        scopes=['https://www.googleapis.com/auth/androidpublisher']
    )
    return build('androidpublisher', 'v3', credentials=credentials)

@app.route("/credits/verify-purchase", methods=["POST"])
@require_auth
@require_app_check
def verify_purchase():
    user_id = get_user_id_from_token()
    purchase_token = request.json.get("purchaseToken")
    product_id = request.json.get("productId")

    if product_id not in PRODUCT_CREDITS:
        return jsonify({"success": False, "error": "Invalid product"}), 400

    service = get_play_billing_service()
    package_name = 'com.lunarstoryboard.app'

    try:
        # 1. Verify purchase is valid
        result = service.purchases().products().get(
            packageName=package_name,
            productId=product_id,
            token=purchase_token
        ).execute()

        if result.get('purchaseState') != 0:  # 0 = Purchased
            return jsonify({"success": False, "error": "Invalid purchase state"}), 400

        # 2. Check if already consumed (prevent replay attacks)
        if result.get('consumptionState') == 1:
            return jsonify({"success": False, "error": "Already consumed"}), 400

        # 3. Grant credits
        credits = PRODUCT_CREDITS[product_id]
        add_credits_to_user(user_id, credits)

        # 4. CONSUME the purchase (CRITICAL - prevents token reuse!)
        service.purchases().products().consume(
            packageName=package_name,
            productId=product_id,
            token=purchase_token
        ).execute()

        return jsonify({
            "success": True,
            "credits_added": credits,
            "new_balance": get_user_credits(user_id)
        })

    except Exception as e:
        print(f"Purchase verification error: {e}")
        return jsonify({"success": False, "error": "Verification failed"}), 500
```

## Critical Flow

```
User taps "Buy" 
    → Play Store dialog
    → Purchase completes
    → purchaseUpdatedListener fires
    → POST /credits/verify-purchase
    → Backend: verify → grant credits → CONSUME
    → Mobile: finishTransaction
    → Update credits store
```

**If app closes during purchase:**
```
App reopens
    → initializePurchases()
    → getAvailablePurchases() returns pending
    → processPurchase() retries verification
    → Credits granted, transaction finished
```

## Testing Checklist

- [ ] Sandbox purchase completes
- [ ] Credits appear in app
- [ ] Token reuse returns "Already consumed"
- [ ] Kill app during purchase → credits granted on reopen
- [ ] Refund removes credits (webhook)