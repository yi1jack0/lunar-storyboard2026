---
name: ej-deployment-bug-fix
description: EJ's structured deployment debugging workflow for when code changes are not reflected after deployment. Use when users report deployment failures, changes not appearing in production, build errors, CI/CD pipeline issues, or need help creating deployment scripts.
---

# Deployment Bug Fix Workflow

A systematic approach to debugging deployment issues that prioritizes understanding over quick fixes.

## STOP! Before Debugging Code, Check These First

**The Vibe Code Reality:** With AI-assisted coding, syntax errors are rare. The code is usually correct. The real bugs are almost always **data flow issues** - values not arriving, wrong format, or blocked somewhere in the pipeline.

**Debugging Priority Order:**
1. **Deployment/Cache** - Is the new code even running?
2. **Data Flow** - Where is the value getting blocked?
3. **Syntax Errors** - Last resort, rarely the issue

**Lesson learned the hard way (4 hours wasted):** When something doesn't display on the website, DON'T immediately look for syntax errors or code bugs!

### First, verify the code is actually running:

1. **Is the change deployed?**
   - Check deployment logs - did it succeed?
   - Check build output - is the file updated?
   - Add a visible test change (e.g., `console.log("VERSION 2")`) and verify it appears

2. **Is the browser showing the new version?**
   - Hard refresh: `Ctrl+Shift+R` (Windows/Linux) or `Cmd+Shift+R` (Mac)
   - Open in incognito/private window
   - Check Network tab - is the file cached? (304 vs 200 status)
   - Clear browser cache completely

3. **Are you looking at the right environment?**
   - Verify the URL (staging vs production vs localhost)
   - Check which branch is deployed
   - Verify environment variables

4. **Is the build output correct?**
   - Inspect the built/compiled file - is your change there?
   - Check the build timestamp

### Ask these questions BEFORE looking at code:

```
"Can you confirm the deployment completed successfully?"
"Did you hard refresh the browser?"
"Which environment/URL are you checking?"
"Can you add a console.log and verify it appears?"
```

**If the answer is "I don't see my console.log" - It's NOT a code bug, it's a deployment/cache issue!**

---

## Deployment Confirmed? Now Trace the Variable Flow (Primary Debug Method)

**This is where 90% of bugs live.** If deployment is confirmed successful but the value still doesn't display, trace where the value gets blocked.

Don't guess. Don't assume syntax error. **Follow the data.**

### Variable Flow Debugging Steps

```
Source -> Transform -> Pass -> Receive -> Render -> Display
   |         |         |        |         |         |
  API?    Mapping?   Props?   State?   Template?  CSS hidden?
```

### 1. Start from the Source

Add console.log at each step:

```javascript
// Step 1: Where does the value come from?
console.log("1. API Response:", response);

// Step 2: After any transformation
console.log("2. After transform:", transformedData);

// Step 3: Before passing to component
console.log("3. Passing to component:", propsData);

// Step 4: Inside the component receiving it
console.log("4. Component received:", props.value);

// Step 5: Before rendering
console.log("5. About to render:", displayValue);
```

### 2. Find Where It Breaks

| What You See | Likely Problem |
|--------------|----------------|
| Step 1 is empty/wrong | API issue - check endpoint, params, auth |
| Step 1 OK, Step 2 wrong | Transform logic error - check mapping |
| Step 2 OK, Step 3 wrong | Wrong property name being passed |
| Step 3 OK, Step 4 empty | Props not received - check component wiring |
| Step 4 OK, Step 5 wrong | State/logic issue inside component |
| Step 5 OK, but not visible | CSS issue (`display:none`, `visibility:hidden`, `opacity:0`, z-index) |

### 3. Common Blocking Points

**Data not arriving:**
- API returns different structure than expected
- Async timing issue (render before data arrives)
- Error caught silently (check for empty catch blocks)

**Data arrives but wrong:**
- Property name typo (`user.name` vs `user.Name`)
- Nested path wrong (`data.user.name` vs `data.users[0].name`)
- Type mismatch (string `"123"` vs number `123`)

**Data correct but not displaying:**
- Conditional render failing (`{value && <div>{value}</div>}`)
- CSS hiding element
- Wrong element targeted
- Component not re-rendering (stale state)

### 4. Quick Debug Template

Copy-paste this to trace any value:

```javascript
// Add this debug block - remove after fixing
const DEBUG_VALUE = yourValue;
console.log("=== DEBUG START ===");
console.log("Value:", DEBUG_VALUE);
console.log("Type:", typeof DEBUG_VALUE);
console.log("Truthy?:", !!DEBUG_VALUE);
console.log("JSON:", JSON.stringify(DEBUG_VALUE, null, 2));
console.log("=== DEBUG END ===");
```

### 5. Ask User These Questions

```
"The deployment is confirmed. Let's trace the value:"
"1. Where does this value come from? (API, state, props, hardcoded?)"
"2. Can you add console.log at the source and confirm the value is there?"
"3. Can you add console.log right before it should display?"
"4. If both logs show the value, check CSS - is the element visible?"
```

---

## Bug Categories

Identify which category first:

| Category | Symptoms |
|----------|----------|
| Changes Not Visible | Deployed but old version still showing |
| Build Failure | Build process errors, compilation fails |
| Pipeline Failure | CI/CD workflow stops, job fails |
| Environment Mismatch | Works locally but fails in production |
| Permission/Auth | Access denied, credentials invalid |
| Cache Issues | Stale content served despite new deployment |

## Process

### 1. Reproduce & Isolate

- Confirm the deployment actually completed (check logs/dashboard)
- Hard refresh browser (Ctrl+Shift+R) to rule out browser cache
- Check in incognito mode or different browser
- Verify which environment is affected (staging vs production)

### 2. Check Deployment Script (Critical Step)

**When user says "I deployed but don't see my changes":**

First, ask: "Do you have a deployment script?"

**If YES:** Review the deployment script for:
- Correct branch being deployed
- Build step included before deploy
- Correct output directory
- Environment variables set properly
- Cache invalidation step present

**If NO:** Create a deployment script for them (see templates below).

### 3. Identify Root Causes (minimum 2)

Propose at least two possible causes before investigating:
- Is it a build issue? (code not compiled)
- Is it a deploy issue? (wrong files pushed)
- Is it a cache issue? (CDN/browser serving old content)
- Is it an environment issue? (wrong env variables)

### 4. Confirm with User

Present findings and get agreement on root cause before proceeding.

### 5. Propose Solutions (minimum 2)

For the confirmed root cause, propose at least two fix approaches. Evaluate trade-offs: speed, reliability, complexity.

### 6. Risk Assessment

Before applying any fix:
- Could this cause downtime?
- Will this affect other environments?
- Is rollback possible if something goes wrong?

Present: Risks | Current state | Expected state after fix

### 7. Apply & Verify

- Apply the fix
- **Encourage user to redeploy**: "Please run your deployment again and confirm the changes are visible"
- Provide verification steps

## Quick Diagnosis by Category

### Changes Not Visible After Deploy

**Check deployment script exists and is correct**
- Ask: "Can you share your deployment script or deployment steps?"
- If no script: Create one for them
- If script exists: Review for missing build step or wrong directory

**Verify build output**
- Check: Is the build actually running? Check build logs
- Check: Is the correct branch being built?
- Fix: Ensure build step runs before deploy

**Check cache invalidation**
- Check: CDN cache (CloudFront, Cloudflare, Vercel)
- Check: Service worker caching old assets
- Fix: Add cache purge step to deployment script

**Verify correct files deployed**
- Check: Output directory matches deploy source
- Check: `.gitignore` not excluding built files needed for deploy
- Fix: Update deployment script with correct paths

### Build Failures

**Dependency issues**
- Check: `package-lock.json` or `yarn.lock` committed?
- Check: Node version matches local and CI?
- Fix: Add `.nvmrc` or specify engine in `package.json`

**Environment variables missing**
- Check: Are secrets configured in CI/CD platform?
- Check: Variable names match between local and production?
- Fix: Add missing env vars to deployment platform

**Out of memory**
- Check: Build logs for heap allocation errors
- Fix: Increase memory limit or optimize build

### Pipeline Failures

**Job timeout**
- Check: Is build taking too long?
- Fix: Add caching for dependencies, parallelize jobs

**Permission denied**
- Check: SSH keys, API tokens configured?
- Check: Token expired?
- Fix: Regenerate and update credentials

**Script errors**
- Check: Shell script syntax (especially on different OS)
- Fix: Use portable shell syntax or specify shell explicitly

### Cache Issues

**CDN serving stale content**
- Check: Cache-Control headers on assets
- Check: CDN cache purge after deploy
- Fix: Add cache invalidation to deployment script

**Browser cache**
- Check: Asset filenames include hash?
- Fix: Enable content hashing in build config

**Service worker cache**
- Check: Service worker update logic
- Fix: Version service worker or add skip waiting

## Deployment Script Templates

### Basic Static Site (Vercel/Netlify style)

```bash
#!/bin/bash
set -e

echo "Installing dependencies..."
npm ci

echo "Building project..."
npm run build

echo "Deploying..."
# Replace with your deploy command
netlify deploy --prod --dir=dist

echo "Deployment complete!"
```

### GitHub Pages

```bash
#!/bin/bash
set -e

echo "Installing dependencies..."
npm ci

echo "Building project..."
npm run build

echo "Deploying to GitHub Pages..."
git add dist -f
git commit -m "Deploy to GitHub Pages"
git subtree push --prefix dist origin gh-pages

echo "Deployment complete!"
```

### Docker Deployment

```bash
#!/bin/bash
set -e

echo "Building Docker image..."
docker build -t myapp:latest .

echo "Tagging image..."
docker tag myapp:latest registry.example.com/myapp:latest

echo "Pushing to registry..."
docker push registry.example.com/myapp:latest

echo "Restarting service..."
# kubectl rollout restart deployment/myapp
# or: docker-compose up -d

echo "Deployment complete!"
```

### Generic Deploy Script Checklist

A good deployment script should include:
1. **Install dependencies** - `npm ci` or equivalent
2. **Run tests** - `npm test` (optional but recommended)
3. **Build project** - `npm run build`
4. **Deploy files** - Copy to server or push to platform
5. **Invalidate cache** - Purge CDN if applicable
6. **Verify deployment** - Health check or smoke test

## Verification Checklist

After fixing and redeploying, ask user to verify:

- [ ] Hard refresh the page (Ctrl+Shift+R)
- [ ] Check in incognito/private browsing mode
- [ ] Verify the deployment logs show success
- [ ] Check the build timestamp or version number if available
- [ ] Test on a different device/network if possible

## Common Gotchas

| Mistake | Why It Happens | Fix |
|---------|----------------|-----|
| Forgot to build before deploy | Manual process, no script | Create deployment script with build step |
| Wrong branch deployed | Default branch misconfigured | Check CI/CD branch settings |
| Env vars not set in production | Only set locally | Add to deployment platform secrets |
| CDN cache not purged | No invalidation step | Add cache purge to deploy script |
| Deploy directory wrong | Build outputs to different folder | Match output dir in deploy config |
| Git submodules not updated | Shallow clone in CI | Add `git submodule update --init` |

## Encourage Redeployment

After making fixes, always encourage the user to redeploy:

> "I've identified the issue and suggested a fix. Please:
> 1. Apply the changes to your deployment script/configuration
> 2. Commit and push the changes (if applicable)
> 3. Trigger a new deployment
> 4. Hard refresh your browser and verify the changes are visible
>
> Let me know once you've redeployed and I'll help verify everything is working!"
