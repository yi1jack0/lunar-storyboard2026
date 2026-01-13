---
name: ej-frontend
description: Frontend debugging workflow. Use when (1) CSS not applying, (2) layout broken, (3) z-index issues, (4) flexbox/grid problems, (5) responsive breakpoints failing, (6) cross-browser inconsistencies.
---

# Frontend Debugging Guide

## Quick Diagnosis

| Issue | Check | Fix |
|-------|-------|-----|
| Element wrong size | `box-sizing` | `* { box-sizing: border-box; }` |
| Margins collapsing | Vertical margins combine | Use padding or flexbox |
| Flex not wrapping | `flex-wrap` default nowrap | `flex-wrap: wrap;` |
| Flex won't shrink | `min-width` default auto | `min-width: 0;` |
| z-index no effect | Not positioned | Add `position: relative;` |
| z-index still hidden | Parent stacking context | Move element or raise parent |
| Style not applying | Specificity override | Check Computed tab |
| Media query not firing | Missing viewport meta | Add viewport meta tag |
| Sticky not working | Parent has `overflow: hidden` | Remove overflow from ancestors |
| `width: 100%` overflows | Doesn't include padding | Use `box-sizing: border-box` |
| Grid item overflows | Implicit min-width | Add `min-width: 0` |
| `vh` jumps on mobile | Browser chrome shows/hides | Use `dvh` or JavaScript |

---

## Stacking Context Triggers

`position` + `z-index`, `opacity < 1`, `transform`, `filter`, `will-change`, `isolation: isolate`

---

## Specificity Order

```
element < .class < #id < inline < !important
```

---

## DevTools Quick Reference

| Task | Action |
|------|--------|
| Inspect | Right-click -> Inspect |
| Computed styles | Elements -> Computed tab |
| Toggle CSS rule | Checkbox next to rule |
| Test changes live | Edit values in Styles panel |
| Find what's overriding | Look for crossed-out rules |
| Debug Flexbox | Click "flex" badge |
| Debug Grid | Click "grid" badge |
| Debug z-index | More tools -> Layers |
| Force :hover/:focus | Right-click -> Force state |
| Find unused CSS | Ctrl+Shift+P -> "Coverage" |

---

## Browser Testing

1. Hard refresh (`Ctrl+Shift+R`)
2. Test in incognito (extensions interfere)
3. Test Chrome, Firefox, Safari, Edge
4. Use DevTools responsive mode for breakpoints
