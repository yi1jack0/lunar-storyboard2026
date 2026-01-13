---
name: lunar-storyboard-mobile
description: Build Android mobile app for Lunar Storyboard using React Native/Expo with security-first approach. Use when developing the lunar-storyboard-mobile app, implementing Play Billing, Firebase App Check, polling-based generation, or file-based image storage patterns for React Native apps.
---

# Lunar Storyboard Mobile Development

Convert lunar-storyboard2026 web app to Android using React Native/Expo.

## Stack Overview

| Layer | Technology |
|-------|------------|
| Mobile | React Native + Expo Router + TypeScript |
| Backend | Python/Flask on Google Cloud Run |
| Auth | Google Sign-In (ID token → Flask, no Firebase Auth) |
| AI | Grok Vision (analysis) + Gemini (image gen) |
| Payments | Google Play Billing (mobile) / Stripe (web) |
| Security | Firebase App Check + Play Integrity |

## Security Requirements (Non-Negotiable)

Implement ALL in Week 1 before other features:

1. **Firebase App Check** - Backend enforces on ALL endpoints
2. **Play Billing CONSUME** - Prevents token replay attacks
3. **Secret Manager** - No hardcoded secrets, no service-account.json files
4. **File-based images** - NOT base64 in memory/AsyncStorage

Verification command:
```bash
git grep -i "service-account|api.key|secret" # Must return empty
```

## Project Structure

```
lunar-storyboard-mobile/
├── app/                          # Expo Router
│   ├── _layout.tsx               # Root + App Check init
│   ├── (auth)/login.tsx
│   └── (main)/
│       ├── generator.tsx
│       ├── history.tsx
│       └── profile.tsx
├── src/
│   ├── services/
│   │   ├── api.ts                # Axios + App Check interceptor
│   │   ├── appCheckService.ts
│   │   ├── authService.ts
│   │   ├── generationService.ts  # Polling-based
│   │   ├── purchaseService.ts    # Play Billing
│   │   └── creditsService.ts
│   ├── stores/                   # Zustand + SecureStore
│   ├── utils/
│   │   ├── imageStorage.ts       # File-based cache
│   │   └── storageCleaner.ts     # 30-day TTL
│   └── components/
```

## Core Patterns

### 1. App Check on Every Request

Add interceptor to Axios - see [references/security.md](references/security.md)

```typescript
api.interceptors.request.use(async (config) => {
  config.headers['X-Firebase-AppCheck'] = await getAppCheckToken();
  return config;
});
```

### 2. Play Billing with Pending Handling

Critical: Process pending purchases on app launch, CONSUME after verification.

See [references/play-billing.md](references/play-billing.md) for full implementation.

### 3. Polling-Based Generation

No SSE in React Native. Use 2-second polling intervals.

```
POST /generate-start → { taskId }
GET  /task-status/:id → { status, progress, result }
```

See [references/generation.md](references/generation.md)

### 4. File-Based Image Storage

Save images as JPEG files, only metadata in AsyncStorage.

```typescript
// Store: file:// URI
await FileSystem.writeAsStringAsync(path, base64, { encoding: 'Base64' });

// NOT this: base64 string in memory
// await AsyncStorage.setItem('image', hugeBase64String); ❌
```

See [references/image-storage.md](references/image-storage.md)

## API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/keywords/random` | GET | Fetch keywords |
| `/generate-start` | POST | Start async generation |
| `/task-status/:id` | GET | Poll progress |
| `/generate-again` | POST | Regenerate (0.5 credit) |
| `/credits/status` | GET | Get balance |
| `/credits/verify-purchase` | POST | Verify & consume |

All endpoints require `X-Firebase-AppCheck` header.

## Implementation Timeline

### Week 1: Security Foundation (BLOCKING)
- Firebase App Check + Play Integrity setup
- Secret Manager for backend credentials
- App Check verification on all endpoints
- Axios interceptor with App Check token

### Week 2: Auth & Core
- Google Sign-In (ID token only)
- Expo Router navigation
- Persisted auth store

### Week 3: Generator
- Keyword grid + panel selector
- Polling-based generation
- File-based image storage
- Storyboard display with expo-image

### Week 4: Play Billing
- Play Console in-app products setup
- Purchase service with pending handling
- Backend verify + CONSUME endpoint
- Persisted credits store

### Week 5: History & Polish
- History screen with file-based images
- 30-day TTL cleanup routine
- Save/share functionality
- Sentry crash reporting

### Week 6: Testing & Deploy
- Play Billing sandbox testing
- Pending purchase flow tests
- EAS build + Play Store submission

## Verification Checklist

### Security (Must Pass)
- [ ] Request without App Check → 401
- [ ] Purchase token reuse → 400 "Already consumed"
- [ ] `git grep -i "service-account"` → No matches

### Functional
- [ ] Fresh install → Login → Generate → View result
- [ ] Close during purchase → Reopen → Credits granted
- [ ] 50+ generations → Old images auto-deleted

### Edge Cases
- [ ] Network disconnect during generation → Graceful error
- [ ] Low storage → Old history cleaned up

## Key Dependencies

```json
{
  "@react-native-google-signin/google-signin": "^12.0.0",
  "@react-native-firebase/app": "^20.0.0",
  "@react-native-firebase/app-check": "^20.0.0",
  "react-native-iap": "^12.15.0",
  "expo-file-system": "~17.0.0",
  "expo-secure-store": "~13.0.0",
  "zustand": "^4.5.0"
}
```

Note: No `@react-native-firebase/auth` - use Google ID token directly.

## References

- [references/security.md](references/security.md) - App Check setup, Secret Manager
- [references/play-billing.md](references/play-billing.md) - Full billing implementation
- [references/generation.md](references/generation.md) - Polling service code
- [references/image-storage.md](references/image-storage.md) - File storage utility
- [references/stores.md](references/stores.md) - Zustand store implementations