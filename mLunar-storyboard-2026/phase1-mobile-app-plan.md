# Phase 1: Lunar Storyboard Mobile App Development Plan

## Overview

Convert the existing **lunar-storyboard2026** web application to an **Android-only** mobile app using **React Native/Expo**.

**Existing Stack:**
- Frontend: Vanilla JavaScript (to be replaced with React Native)
- Backend: Python/Flask on Google Cloud Run (needs updates for Play Billing + App Check)
- Auth: Google Sign-In (ID token directly to Flask - no Firebase Auth needed)
- AI: Grok Vision (analysis) + Gemini (image generation)
- Payments: **Google Play Billing** (replaces Stripe for mobile)

---

## SECURITY-FIRST APPROACH

> **Critical**: Security is NOT deferred. All security items are integrated into Phase 1.

### Security Requirements (Non-Negotiable)
1. **Firebase App Check** - Required from Day 1 (backend enforces it)
2. **Play Billing verification with CONSUME** - Prevents token replay attacks
3. **No hardcoded secrets** - Use Google Secret Manager
4. **File-based image storage** - NOT base64 in memory/AsyncStorage

---

## 1. Project Setup

### 1.1 Initialize Project

```bash
npx create-expo-app lunar-storyboard-mobile --template expo-template-blank-typescript
cd lunar-storyboard-mobile
npx expo install expo-router@3 expo-dev-client
```

### 1.2 Folder Structure

```
lunar-storyboard-mobile/
├── app/                          # Expo Router (file-based routing)
│   ├── _layout.tsx               # Root layout + App Check init
│   ├── index.tsx                 # Splash screen
│   ├── (auth)/
│   │   └── login.tsx             # Google Sign-In
│   └── (main)/
│       ├── _layout.tsx           # Tab navigation
│       ├── generator.tsx         # Main storyboard generator
│       ├── history.tsx           # Past generations
│       └── profile.tsx           # Settings/account
├── src/
│   ├── components/
│   │   ├── common/               # Button, Card, Loading, etc.
│   │   ├── auth/                 # GoogleSignInButton
│   │   ├── generator/            # KeywordGrid, PanelSelector, StoryboardDisplay
│   │   └── credits/              # CreditBadge, CreditBalance
│   ├── services/
│   │   ├── api.ts                # Axios + App Check interceptor
│   │   ├── appCheckService.ts    # Firebase App Check setup
│   │   ├── authService.ts        # Google Sign-In (no Firebase Auth)
│   │   ├── generationService.ts  # Polling-based generation
│   │   ├── creditsService.ts
│   │   ├── purchaseService.ts    # Play Billing with pending handling
│   │   └── keywordsService.ts
│   ├── stores/                   # Zustand with persistence
│   │   ├── authStore.ts
│   │   ├── creditsStore.ts       # Persisted to SecureStore
│   │   └── generatorStore.ts
│   ├── hooks/
│   ├── types/
│   ├── utils/
│   │   ├── imageStorage.ts       # File-based image cache
│   │   └── storageCleaner.ts     # Auto-cleanup old generations
│   └── constants/
├── app.json
├── eas.json
└── package.json
```

### 1.3 Core Dependencies

```json
{
  "dependencies": {
    "expo": "~51.0.0",
    "expo-router": "~3.5.0",
    "expo-image": "~1.12.0",
    "expo-file-system": "~17.0.0",
    "expo-sharing": "~12.0.0",
    "expo-media-library": "~16.0.0",
    "expo-secure-store": "~13.0.0",
    "expo-constants": "~16.0.0",

    "@react-native-google-signin/google-signin": "^12.0.0",
    "@react-native-firebase/app": "^20.0.0",
    "@react-native-firebase/app-check": "^20.0.0",

    "axios": "^1.7.0",
    "zustand": "^4.5.0",
    "react-native-iap": "^12.15.0",

    "react-native-safe-area-context": "4.10.0",
    "react-native-screens": "~3.31.0",
    "react-native-gesture-handler": "~2.16.0",
    "react-native-reanimated": "~3.10.0"
  }
}
```

**Key Changes from Original:**
- Removed `@react-native-firebase/auth` (use Google ID token directly)
- Added `@react-native-firebase/app-check` (required from Day 1)
- Updated to latest stable versions

---

## 2. Security Implementation (Week 1)

### 2.1 Firebase App Check Setup

**Mobile (src/services/appCheckService.ts):**
```typescript
import { firebase } from '@react-native-firebase/app';
import appCheck from '@react-native-firebase/app-check';

export async function initializeAppCheck() {
  const rnfbProvider = appCheck().newReactNativeFirebaseAppCheckProvider();

  rnfbProvider.configure({
    android: {
      provider: __DEV__ ? 'debug' : 'playIntegrity',
      debugToken: 'YOUR-DEBUG-TOKEN-HERE', // From Firebase Console
    },
  });

  await appCheck().initializeAppCheck({
    provider: rnfbProvider,
    isTokenAutoRefreshEnabled: true,
  });
}

export async function getAppCheckToken(): Promise<string> {
  const { token } = await appCheck().getToken(true);
  return token;
}
```

**Axios Interceptor (src/services/api.ts):**
```typescript
import axios from 'axios';
import { getAppCheckToken } from './appCheckService';
import * as SecureStore from 'expo-secure-store';

const api = axios.create({
  baseURL: process.env.EXPO_PUBLIC_API_BASE_URL,
  timeout: 120000,
});

// Add App Check + Auth tokens to every request
api.interceptors.request.use(async (config) => {
  const [appCheckToken, idToken] = await Promise.all([
    getAppCheckToken(),
    SecureStore.getItemAsync('google_id_token'),
  ]);

  config.headers['X-Firebase-AppCheck'] = appCheckToken;
  if (idToken) {
    config.headers['Authorization'] = `Bearer ${idToken}`;
  }

  return config;
});

export default api;
```

### 2.2 Backend Secret Management

**DO NOT use `service-account.json` file. Use environment variables:**

```python
# config.py - Load from Secret Manager
from google.cloud import secretmanager
import os

def get_secret(secret_id: str) -> str:
    if os.getenv('LOCAL_DEV'):
        return os.getenv(secret_id)

    client = secretmanager.SecretManagerServiceClient()
    name = f"projects/{os.getenv('GCP_PROJECT')}/secrets/{secret_id}/versions/latest"
    response = client.access_secret_version(request={"name": name})
    return response.payload.data.decode("UTF-8")

# Usage
PLAY_BILLING_CREDENTIALS = get_secret('PLAY_BILLING_SERVICE_ACCOUNT')
```

---

## 3. Google Play Billing (Fixed)

### 3.1 Play Console Setup
1. Create **consumable** in-app products:
   - `credits_10` - 10 credits ($12)
   - `credits_25` - 25 credits ($25)
   - `credits_60` - 60 credits ($48)

2. Configure licensing testers
3. Enable Play Integrity API

### 3.2 Mobile Implementation (with Pending Handling)

```typescript
// src/services/purchaseService.ts
import * as IAP from 'react-native-iap';
import api from './api';
import { useCreditsStore } from '../stores/creditsStore';

let purchaseUpdateSubscription: any = null;

export async function initializePurchases() {
  await IAP.initConnection();

  // Handle pending purchases on app launch (CRITICAL!)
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

export function cleanupPurchases() {
  purchaseUpdateSubscription?.remove();
  IAP.endConnection();
}
```

### 3.3 Backend Verification (with CONSUME - Critical Fix)

```python
# routes/play_billing.py
from google.oauth2 import service_account
from googleapiclient.discovery import build
from flask import request, jsonify
from functools import wraps
import json
import os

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
        if result.get('consumptionState') == 1:  # Already consumed
            return jsonify({"success": False, "error": "Already consumed"}), 400

        # 3. Grant credits to user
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

---

## 4. File-Based Image Storage (Not Base64)

### 4.1 Image Storage Utility

```typescript
// src/utils/imageStorage.ts
import * as FileSystem from 'expo-file-system';

const HISTORY_DIR = `${FileSystem.documentDirectory}history/`;
const MAX_HISTORY_ITEMS = 50;
const MAX_AGE_DAYS = 30;

interface StoredGeneration {
  id: string;
  timestamp: number;
  keywords: string[];
  panelCount: number;
  controlledImageUri: string;  // file:// URI, NOT base64
  storyImageUri: string;
  storyText: string;
}

export async function initImageStorage() {
  const dirInfo = await FileSystem.getInfoAsync(HISTORY_DIR);
  if (!dirInfo.exists) {
    await FileSystem.makeDirectoryAsync(HISTORY_DIR, { intermediates: true });
  }
}

export async function saveGeneration(
  base64Controlled: string,
  base64Story: string,
  metadata: Omit<StoredGeneration, 'id' | 'timestamp' | 'controlledImageUri' | 'storyImageUri'>
): Promise<StoredGeneration> {
  const id = `gen_${Date.now()}`;
  const timestamp = Date.now();

  // Save as JPEG files (compressed)
  const controlledPath = `${HISTORY_DIR}${id}_controlled.jpg`;
  const storyPath = `${HISTORY_DIR}${id}_story.jpg`;

  await Promise.all([
    FileSystem.writeAsStringAsync(controlledPath, base64Controlled, {
      encoding: FileSystem.EncodingType.Base64,
    }),
    FileSystem.writeAsStringAsync(storyPath, base64Story, {
      encoding: FileSystem.EncodingType.Base64,
    }),
  ]);

  const generation: StoredGeneration = {
    id,
    timestamp,
    controlledImageUri: controlledPath,
    storyImageUri: storyPath,
    ...metadata,
  };

  // Save metadata index (small JSON, OK for AsyncStorage)
  await updateHistoryIndex(generation);

  return generation;
}

export async function cleanupOldGenerations() {
  const index = await getHistoryIndex();
  const cutoff = Date.now() - (MAX_AGE_DAYS * 24 * 60 * 60 * 1000);

  const toDelete = index.filter(g => g.timestamp < cutoff);
  const toKeep = index.filter(g => g.timestamp >= cutoff).slice(0, MAX_HISTORY_ITEMS);

  // Delete old files
  for (const gen of toDelete) {
    await FileSystem.deleteAsync(gen.controlledImageUri, { idempotent: true });
    await FileSystem.deleteAsync(gen.storyImageUri, { idempotent: true });
  }

  // Update index
  await saveHistoryIndex(toKeep);

  return toKeep;
}
```

---

## 5. Generation with Polling Progress

### 5.1 Backend: Add Task Status Endpoint

```python
# routes/generation.py - Add polling support
import uuid
from threading import Thread

# In-memory task store (use Redis in production)
generation_tasks = {}

@app.route("/generate-start", methods=["POST"])
@require_auth
@require_app_check
def start_generation():
    """Start async generation, return task ID for polling."""
    user_id = get_user_id_from_token()
    task_id = str(uuid.uuid4())

    # Deduct credit
    if not deduct_credit(user_id):
        return jsonify({"error": "Insufficient credits"}), 402

    # Initialize task
    generation_tasks[task_id] = {
        "status": "pending",
        "progress": 0,
        "message": "Starting generation...",
        "result": None,
    }

    # Start async generation
    def run_generation():
        try:
            # Update progress as generation proceeds
            generation_tasks[task_id]["progress"] = 20
            generation_tasks[task_id]["message"] = "Analyzing keywords..."

            # ... actual generation logic ...

            generation_tasks[task_id]["progress"] = 100
            generation_tasks[task_id]["status"] = "completed"
            generation_tasks[task_id]["result"] = result
        except Exception as e:
            generation_tasks[task_id]["status"] = "failed"
            generation_tasks[task_id]["error"] = str(e)

    Thread(target=run_generation).start()

    return jsonify({"taskId": task_id})

@app.route("/task-status/<task_id>", methods=["GET"])
@require_auth
@require_app_check
def get_task_status(task_id):
    """Poll for generation status."""
    task = generation_tasks.get(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(task)
```

### 5.2 Mobile: Polling Service

```typescript
// src/services/generationService.ts
import api from './api';

interface GenerationProgress {
  status: 'pending' | 'processing' | 'completed' | 'failed';
  progress: number;
  message: string;
  result?: GenerationResult;
  error?: string;
}

export async function generateWithPolling(
  request: GenerationRequest,
  onProgress: (progress: GenerationProgress) => void
): Promise<GenerationResult> {
  // 1. Start generation
  const { data: { taskId } } = await api.post('/generate-start', request);

  // 2. Poll for status
  return new Promise((resolve, reject) => {
    const poll = async () => {
      try {
        const { data } = await api.get<GenerationProgress>(`/task-status/${taskId}`);
        onProgress(data);

        if (data.status === 'completed' && data.result) {
          resolve(data.result);
        } else if (data.status === 'failed') {
          reject(new Error(data.error || 'Generation failed'));
        } else {
          // Continue polling every 2 seconds
          setTimeout(poll, 2000);
        }
      } catch (error) {
        reject(error);
      }
    };

    poll();
  });
}
```

---

## 6. State Persistence (Credits Store)

```typescript
// src/stores/creditsStore.ts
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import * as SecureStore from 'expo-secure-store';

const secureStorage = {
  getItem: async (name: string) => await SecureStore.getItemAsync(name),
  setItem: async (name: string, value: string) => await SecureStore.setItemAsync(name, value),
  removeItem: async (name: string) => await SecureStore.deleteItemAsync(name),
};

interface CreditsState {
  total: number;
  paid: number;
  free: number;
  freeResetAt: string | null;
  lastFetched: number;

  fetchStatus: () => Promise<void>;
  hasCredits: () => boolean;
}

export const useCreditsStore = create<CreditsState>()(
  persist(
    (set, get) => ({
      total: 0,
      paid: 0,
      free: 0,
      freeResetAt: null,
      lastFetched: 0,

      fetchStatus: async () => {
        try {
          const response = await api.get('/credits/status');
          set({
            total: response.data.credits.total,
            paid: response.data.credits.paid,
            free: response.data.credits.free,
            freeResetAt: response.data.credits.free_reset_at,
            lastFetched: Date.now(),
          });
        } catch (error) {
          console.error('Failed to fetch credits:', error);
        }
      },

      hasCredits: () => get().total > 0,
    }),
    {
      name: 'credits-storage',
      storage: createJSONStorage(() => secureStorage),
    }
  )
);
```

---

## 7. Revised Implementation Steps

### Week 1: Security Foundation (BLOCKING)
- [ ] Set up Firebase project with App Check enabled
- [ ] Configure Play Integrity API in Play Console
- [ ] Implement `appCheckService.ts` with debug token for dev
- [ ] Add App Check interceptor to Axios
- [ ] Set up Google Secret Manager for backend credentials
- [ ] Update backend to verify App Check tokens on ALL endpoints

### Week 2: Authentication & Core
- [ ] Implement Google Sign-In (ID token only, no Firebase Auth)
- [ ] Create persisted auth store
- [ ] Build login screen
- [ ] Set up Expo Router navigation
- [ ] Create API service layer with error handling

### Week 3: Generator Feature
- [ ] Build keyword grid component
- [ ] Build panel count selector
- [ ] Implement polling-based generation service
- [ ] Build progress indicator component
- [ ] Build storyboard display with expo-image
- [ ] Implement file-based image storage

### Week 4: Play Billing & Credits
- [ ] Set up Play Console with in-app products
- [ ] Implement purchase service with pending handling
- [ ] Add backend `/credits/verify-purchase` with CONSUME
- [ ] Build credit badge component
- [ ] Build purchase modal
- [ ] Implement persisted credits store

### Week 5: History & Polish
- [ ] Build history screen with file-based images
- [ ] Implement storage cleanup routine (30-day TTL)
- [ ] Add save to gallery functionality
- [ ] Add share functionality
- [ ] Add Sentry crash reporting
- [ ] Performance optimization

### Week 6: Testing & Deployment
- [ ] Unit tests for stores and services
- [ ] Play Billing sandbox testing
- [ ] Test pending purchase flows
- [ ] EAS build configuration
- [ ] Play Store pre-launch report
- [ ] Submit for review

---

## 8. API Endpoints Summary

| Endpoint | Method | Purpose | App Check |
|----------|--------|---------|-----------|
| `/keywords/random` | GET | Fetch keywords | Required |
| `/generate-start` | POST | Start async generation | Required |
| `/task-status/:id` | GET | Poll generation progress | Required |
| `/generate-again` | POST | Regenerate (0.5 credit) | Required |
| `/credits/status` | GET | Get balance | Required |
| `/credits/products` | GET | Get Play Store product IDs | Required |
| `/credits/verify-purchase` | POST | Verify & consume purchase | Required |

---

## 9. Verification Checklist

### Security Tests (MUST PASS)
- [ ] API call without App Check token -> 401
- [ ] API call with invalid App Check token -> 401
- [ ] Purchase token reuse attempt -> 400 "Already consumed"
- [ ] `git grep -i "service-account|api.key|secret"` -> No matches

### Functional Tests
- [ ] Fresh install -> Login -> Generate -> View result
- [ ] Close app during generation -> Reopen -> See result
- [ ] Purchase credits -> Balance updates -> Generate works
- [ ] Close app during purchase -> Reopen -> Credits granted
- [ ] Generate 50+ times -> Old images auto-deleted

### Edge Case Tests
- [ ] Network disconnect during generation -> Graceful error
- [ ] Network disconnect during purchase -> Retry on reconnect
- [ ] Low storage warning -> Old history cleaned up

---

## Notes

- **Security First**: App Check + Billing verification are Week 1, not deferred
- **No Firebase Auth**: Use Google ID token directly (simpler, fewer dependencies)
- **File Storage**: Images saved as JPEG files, only metadata in AsyncStorage
- **Polling**: 2-second intervals for generation progress (no SSE in RN)
- **TTL**: Auto-delete generations older than 30 days
- **Web Unchanged**: Stripe remains for web; Play Billing for mobile only
