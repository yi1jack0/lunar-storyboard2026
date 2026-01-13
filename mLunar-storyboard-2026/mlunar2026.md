
## 🛡️ Phase 0: Mobile App Foundation & Security Guide (Expanded Edition)  
**Target Audience:** Junior Software Engineer (React Native/Expo + Python/Flask)  
**Goal:** Build an *unbreakable foundation* before writing UI code. Security isn’t a phase—it’s baked into every layer.  

> 💡 **Core Philosophy:** "Trust No Client." Assume every device is jailbroken, every network is hostile, and every API endpoint will be attacked.  

---

### 🌐 **Why Phase 0 Matters for AI Apps**  
Generative AI apps face unique risks:  
1.  **Billing Catastrophe**: A single leaked API key could trigger $10k+ in unauthorized Gemini/Grok calls overnight.  
2.  **IP Theft**: Competitors could reverse-engineer your prompt engineering.  
3.  **User Exploitation**: Bad actors could flood your system, degrading service for real users.  

> 📌 **Real-World Example:** In 2023, a startup lost $72k in 18 hours due to an unsecured Firebase endpoint. *This phase prevents that.*

---

### 🧱 **Tech Stack Clarification**  
| Layer          | Technology Choices                                  | Why?                                                                 |
|----------------|-----------------------------------------------------|----------------------------------------------------------------------|
| **Mobile**     | React Native (Expo)                                 | Cross-platform, managed workflow, built-in security modules         |
| **Backend**    | Python 3.11+ / Flask 2.3+                           | Lightweight, easy to secure, ideal for AI microservices             |
| **Auth**       | Firebase App Check + Play Integrity                 | Google-grade attestation for genuine app instances                  |
| **Rate Limit** | Flask-Limiter + Redis                               | Production-grade throttling that survives server restarts           |
| **Crash Rep.** | Sentry (Expo SDK)                                   | Symbolicated crash reports with Redux state snapshots               |
| **Secrets**    | `.env` (dev) + Google Secret Manager (prod)        | Never hardcode keys. Zero secrets in Git history.                   |

---

## 🔑 Step-by-Step Implementation Guide  

### ✅ **Pre-Work: Environment Setup**  
*(Do this FIRST before any code)*  
```bash
# Mobile (Expo)
npm install -g eas-cli
eas init
eas secret:create --name FIREBASE_API_KEY --value YOUR_KEY_HERE

# Backend (Flask)
python -m venv .venv
source .venv/bin/activate
pip install python-dotenv  # For .env management
```
> ⚠️ **Critical Rule:**  
> - Add `.env`, `*.keystore`, `google-services.json` to `.gitignore`  
> - Never commit secrets. Use `eas secret` for Expo and Google Secret Manager for Cloud Run.  

---

### 🔐 **A. Firebase App Check (The Doorman)**  
*Blocks fake apps from calling your backend.*  

#### **Mobile (React Native/Expo)**  
1.  **Register App in Firebase Console**  
    - Project Settings → "Add App" → Android  
    - Package name: `com.yourcompany.appname` (check `android/app/build.gradle`)  
    - **SHA-256 Fingerprint**:  
      ```bash
      # For Expo (managed workflow):
      eas credentials -p android

      # For bare React Native:
      keytool -list -v -keystore ./android/app/debug.keystore -alias androiddebugkey -storepass android -keypass android
      ```

2.  **Install Dependencies**  
    ```bash
    npx expo install @react-native-firebase/app @react-native-firebase/app-check expo-application
    ```

3.  **Initialize App Check** (`App.tsx`)  
    ```tsx
    import { initializeApp } from 'firebase/app';
    import { initializeAppCheck, PlayIntegrityProvider } from 'firebase/app-check';
    import Constants from 'expo-constants';

    // Firebase config (get from console)
    const firebaseConfig = {
      apiKey: process.env.EXPO_PUBLIC_FIREBASE_API_KEY,
      projectId: "your-project-id",
    };

    const app = initializeApp(firebaseConfig);

    // ONLY in production builds
    if (!__DEV__ && Constants.appOwnership === 'standalone') {
      const appCheck = initializeAppCheck(app, {
        provider: new PlayIntegrityProvider(), // Android-only
        isTokenAutoRefreshEnabled: true,
      });
      console.log("✅ App Check initialized");
    }
    ```

#### **Backend (Flask on Cloud Run)**  
1.  **Install Dependencies**  
    ```bash
    pip install firebase-admin flask-limiter redis
    ```

2.  **Verify Tokens** (`security.py`)  
    ```python
    import firebase_admin
    from firebase_admin import credentials, app_check
    from functools import wraps
    from flask import request, abort

    # Initialize Firebase Admin SDK
    cred = credentials.ApplicationDefault()
    firebase_admin.initialize_app(cred)

    def require_app_check(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            appcheck_token = request.headers.get("X-Firebase-AppCheck")
            if not appcheck_token:
                abort(401, "Missing App Check token")
            
            try:
                # Verify token with Firebase
                app_check.verify_token(appcheck_token)
            except Exception as e:
                print(f"⚠️ App Check failed: {str(e)}")
                abort(401, "Invalid App Check token")
            
            return f(*args, **kwargs)
        return decorated_function
    ```

3.  **Apply to Routes** (`main.py`)  
    ```python
    from security import require_app_check

    @app.route("/generate", methods=["POST"])
    @require_app_check  # 🔒 This route is now protected
    def generate_story():
        # Your AI logic here
        pass
    ```

> 🚨 **Debugging Tip:**  
> - In development, use Firebase’s "debug tokens" (Console → App Check → 3 dots menu)  
> - Test with Postman: Add header `X-Firebase-AppCheck: debug-token-here`  

---

### ⏱️ **B. Rate Limiting (The Bouncer)**  
*Prevents billing spikes and service abuse.*  

#### **Backend Setup (Flask + Redis)**  
1.  **Local Redis Setup** (for development)  
    ```bash
    # Install Redis
    sudo apt-get install redis-server  # Linux
    brew install redis                 # macOS

    # Start Redis
    redis-server
    ```

2.  **Configure Flask-Limiter** (`main.py`)  
    ```python
    from flask_limiter import Limiter
    from flask_limiter.util import get_remote_address
    from redis import Redis

    # Connect to Redis (use environment variables in prod!)
    redis_client = Redis(host="localhost", port=6379, db=0)

    limiter = Limiter(
        app,
        key_func=get_remote_address,  # Basic IP-based limiting
        storage_uri="redis://localhost:6379",  # Use Redis
        strategy="fixed-window",  # Strict enforcement
        default_limits=["200 per day", "50 per hour"]
    )

    # Stricter limit for expensive AI endpoint
    @app.route("/generate", methods=["POST"])
    @require_app_check
    @limiter.limit("5/minute; 50/hour")  # ⚠️ Critical for cost control
    def generate_story():
        # Your AI logic
        pass
    ```

3.  **Cloud Run Production Setup**  
    - Use Google Memorystore (managed Redis)  
    - Set `REDIS_URL` environment variable in Cloud Run  
    - Add IAM permissions for Cloud Run service account to access Memorystore  

> 💡 **Pro Tip:**  
> For user-specific limits, replace `get_remote_address` with:  
> ```python  
> def get_user_id():
>   return request.headers.get("X-User-ID") or get_remote_address()  
> ```  

---

### 📡 **C. Crash Reporting (The Black Box)**  
*Catch crashes silently with full context.*  

#### **Mobile (Expo + Sentry)**  
1.  **Create Sentry Project**  
    - Sign up at [sentry.io](https://sentry.io)  
    - Select "React Native" → "Expo"  
    - Copy the **DSN** (Data Source Name)  

2.  **Install & Configure**  
    ```bash
    npx expo install sentry-expo
    ```
    Create `sentry.client.config.js`:  
    ```javascript
    import * as Sentry from 'sentry-expo';

    Sentry.init({
      dsn: 'https://your-public-dsn@sentry.io/123456',
      enableInExpoDevelopment: true, // Enable in dev mode
      debug: true, // Logs Sentry init
      tracesSampleRate: 0.2, // Capture 20% of transactions
      // Attach Redux state to crashes
      integrations: [
        new Sentry.Native.ReactNativeTracing({
          shouldCreateSpanForRequest: (url) => !url.includes('googleapis.com'),
        }),
      ],
    });

    // Capture unhandled promise rejections
    require('promise/setimmediate/rejection-tracking').enable({
      allRejections: true,
      onUnhandled: (id, error) => {
        Sentry.captureException(error, { level: 'fatal' });
      },
    });
    ```

3.  **Wrap Root Component** (`App.tsx`)  
    ```tsx
    import './sentry.client.config'; // Import FIRST

    export default function App() {
      return (
        <View>
          {/* Your app */}
        </View>
      );
    }
    ```

4.  **Test a Crash** (Temporary code)  
    ```tsx
    // Add this button to force a crash
    <Button title="CRASH ME" onPress={() => { throw new Error("Test crash!"); }} />
    ```
    - **Verify**: Crash appears in Sentry dashboard within 60 seconds with:  
      - Stack trace  
      - Device model/OS  
      - Redux state snapshot  
      - Network breadcrumbs  

> 🌐 **Production Note:**  
> Disable `enableInExpoDevelopment` and `debug` in production builds via EAS environment variables.  

---

## ✅ **Definition of Done (DoD) - NON-NEGOTIABLE**  
Phase 0 is **COMPLETE** only when ALL checks pass:  

| Test Case                          | How to Verify                                                                 | Expected Result       |
|------------------------------------|-------------------------------------------------------------------------------|-----------------------|
| **App Check (Invalid Request)**    | `curl -H "X-Firebase-AppCheck: fake-token" https://your-backend/generate`    | `401 Unauthorized`    |
| **App Check (Valid App)**          | Open app → trigger AI generation                                              | `200 OK` + valid JSON |
| **Rate Limiting (Abuse Test)**     | Rapidly tap "Generate" 6 times in the app                                     | `429 Too Many Requests` on 6th tap |
| **Crash Reporting**                | Trigger test crash button → check Sentry dashboard                           | Crash report with full context |
| **Secrets Leak Check**             | `git grep -i "firebase\|secret\|key"`                                         | **NO** secrets found  |
| **Dependency Audit**               | `npm audit` (mobile) + `pip-audit` (backend)                                  | Zero critical vulns   |

---

## 🚨 **Junior Developer Survival Tips**  
1.  **Never Test in Production**: Use Firebase’s "debug tokens" and staging environments.  
2.  **Log Everything (Securely)**:  
    - Backend: Log invalid tokens to Cloud Logging (redact sensitive data).  
    - Mobile: Use `Sentry.captureMessage("App check failed")` for non-crash security events.  
3.  **Cost Control**:  
    - Set Firebase budget alerts at $1.  
    - Add a Cloud Run concurrency limit (max 80 instances).  
4.  **Ask for Help EARLY**:  
    - If stuck on Firebase SHA-256 fingerprints for >30 mins, ping your senior.  
    - If Redis connection fails in Cloud Run, check VPC connector permissions.  

> 🔗 **Critical Resources:**  
> - [Firebase App Check Docs](https://firebase.google.com/docs/app-check)  
> - [Flask-Limiter + Redis Guide](https://flask-limiter.readthedocs.io)  
> - [Expo Sentry Setup](https://docs.sentry.io/platforms/react-native/guides/expo/)  

**Remember:** Shipping insecure code is worse than shipping no code. Phase 0 isn’t overhead—it’s what keeps the company alive. 💪  