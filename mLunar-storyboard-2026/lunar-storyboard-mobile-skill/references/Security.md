# Security Implementation

## Firebase App Check Setup

### Mobile Service

```typescript
// src/services/appCheckService.ts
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

### Axios Interceptor

```typescript
// src/services/api.ts
import axios from 'axios';
import { getAppCheckToken } from './appCheckService';
import * as SecureStore from 'expo-secure-store';

const api = axios.create({
  baseURL: process.env.EXPO_PUBLIC_API_BASE_URL,
  timeout: 120000,
});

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

### Backend Middleware

```python
# middleware/app_check.py
from firebase_admin import app_check
from functools import wraps
from flask import request, jsonify

def require_app_check(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('X-Firebase-AppCheck')
        if not token:
            return jsonify({"error": "App Check token required"}), 401
        
        try:
            app_check.verify_token(token)
        except Exception as e:
            return jsonify({"error": "Invalid App Check token"}), 401
        
        return f(*args, **kwargs)
    return decorated
```

## Secret Manager (No Hardcoded Secrets)

### Backend Config

```python
# config.py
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
GROK_API_KEY = get_secret('GROK_API_KEY')
GEMINI_API_KEY = get_secret('GEMINI_API_KEY')
```

### Required Secrets in Secret Manager

| Secret ID | Purpose |
|-----------|---------|
| `PLAY_BILLING_SERVICE_ACCOUNT` | Play Developer API access |
| `GROK_API_KEY` | Vision analysis |
| `GEMINI_API_KEY` | Image generation |

## Setup Checklist

- [ ] Create Firebase project
- [ ] Enable App Check in Firebase Console
- [ ] Enable Play Integrity API in Play Console
- [ ] Get debug token for development
- [ ] Create secrets in Google Secret Manager
- [ ] Grant Cloud Run service account access to secrets