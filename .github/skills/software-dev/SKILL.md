---
name: ej-software-dev
description: Core debugging philosophy and process. Use when (1) code changes not appearing, (2) values not displaying, (3) general bugs with unclear cause, (4) need systematic debug approach. Start here before ej-backend or ej-frontend.
---

# Software Development Debugging Guide

## Debug Priority Order

1. **Deployment/Cache** - Is the new code even running?
2. **Data Flow** - Where is the value getting blocked?
3. **Syntax Errors** - Last resort (rare with AI-assisted coding)

---

## Phase 1: Verify Code is Running

| Check | How |
|-------|-----|
| Deployed? | Check logs, add `console.log("VERSION 2")` |
| Browser cache? | Hard refresh (`Ctrl+Shift+R`), incognito mode |
| Right environment? | Verify URL, branch, env variables |
| Build output? | Inspect compiled file, check timestamp |
| API calls correct? | Check API usage page (e.g., Gemini: aistudio.google.com/usage) to see actual prompts sent |

**If console.log doesn't appear = deployment/cache issue, NOT code bug**

---

## Phase 2: Trace Data Flow

90% of bugs are data flow issues. Follow the data:

```
Source -> Transform -> Pass -> Receive -> Render -> Display
  API?    Mapping?   Props?   State?   Template?  CSS hidden?
```

### Debug Template
```javascript
console.log("=== DEBUG ===");
console.log("Value:", yourValue);
console.log("Type:", typeof yourValue);
console.log("JSON:", JSON.stringify(yourValue, null, 2));
```

### Where It Breaks

| Symptom | Problem |
|---------|---------|
| Source empty | API issue (endpoint, params, auth) |
| Transform wrong | Mapping logic error |
| Props empty | Wrong property name or wiring |
| Render OK but invisible | CSS hiding (`display:none`, z-index) |

### Common Blocking Points

- **Data not arriving:** Wrong API structure, async timing, silent catch blocks
- **Data wrong:** Property typo (`user.name` vs `user.Name`), wrong path, type mismatch
- **Not displaying:** Conditional render failing, CSS hiding, stale state

---

## Debugging Process

1. **Reproduce** - Confirm issue, hard refresh, check environment
2. **Identify 2+ causes** - Don't jump to conclusions
3. **Confirm with user** - Get agreement before fixing
4. **Propose 2+ solutions** - Evaluate trade-offs
5. **Assess risk** - Downtime? Rollback possible?
6. **Apply & verify** - Test, have user redeploy and confirm

---

## Questions to Ask

- "Deployment completed successfully?"
- "Did you hard refresh?"
- "Which environment/URL?"
- "Can you add console.log and verify it appears?"
- "Where does this value come from?"
