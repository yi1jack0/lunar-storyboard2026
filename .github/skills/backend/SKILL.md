---
name: ej-backend
description: Backend debugging workflow. Use when (1) deployment fails or changes not visible, (2) CI/CD pipeline errors, (3) API returns errors, (4) environment variables missing, (5) build failures, (6) cache issues.
---

# Backend Debugging Guide

## Quick Diagnosis

| Issue | Check | Fix |
|-------|-------|-----|
| Changes not visible | Build step running? | Add build to deploy script |
| Stale content | CDN/browser cache | Add cache invalidation |
| Wrong files deployed | Output directory | Match paths in config |
| Build fails | Dependencies, Node version | Commit lockfile, add `.nvmrc` |
| Pipeline fails | Tokens, SSH keys | Regenerate credentials |
| API errors | Endpoint, params, auth | Check network tab, logs |
| Env vars missing | CI/CD secrets config | Add to deployment platform |

---

## Deployment Checklist

When user says "I deployed but don't see my changes":

1. **Do they have a deployment script?**
   - If NO: Create one for them
   - If YES: Review for missing build step or wrong directory

2. **Review script for:**
   - Correct branch being deployed
   - Build step included before deploy
   - Correct output directory
   - Environment variables set
   - Cache invalidation step

---

## Deploy Script Template

```bash
#!/bin/bash
set -e

npm ci              # Install dependencies
npm run build       # Build project
# deploy command    # Push to platform
# cache purge       # Invalidate CDN
```

### Script Checklist
1. Install dependencies (`npm ci`)
2. Run tests (`npm test`) - optional
3. Build project (`npm run build`)
4. Deploy files
5. Invalidate cache
6. Health check

---

## API Debugging

```javascript
console.log("Request:", { url, method, headers, body });
console.log("Response:", { status, data });
```

| Symptom | Check |
|---------|-------|
| 401/403 | Auth token valid? Expired? |
| 404 | Endpoint URL correct? Trailing slash? |
| 500 | Server logs, error handling |
| CORS | Server headers, proxy config |
| Timeout | Network, server load, query performance |

---

## Common Gotchas

| Mistake | Fix |
|---------|-----|
| Forgot build before deploy | Create deploy script with build step |
| Wrong branch deployed | Check CI/CD branch settings |
| Env vars not in production | Add to deployment platform secrets |
| CDN cache not purged | Add invalidation to deploy script |
| Git submodules not updated | Add `git submodule update --init` |

---

## Verification

After fix, have user:
- [ ] Redeploy
- [ ] Hard refresh (`Ctrl+Shift+R`)
- [ ] Check in incognito
- [ ] Verify deployment logs show success
