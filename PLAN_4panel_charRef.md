# Plan: Replace NewChar with 4-Panel Character Layout (charRef)

## Summary

Instead of generating a 1:1 front-facing NewChar image, generate a **16:9 2K 4-panel character layout** called **charRef** as the reference image. This replaces both the current NewChar AND the turnaround sheet.

**charRef is ALWAYS full_body** - Gemini can crop to half-body when needed:
- Panel 1: Side full body
- Panel 2: Back full body
- Panel 3: Face close-up
- Panel 4: Foot close-up

**Critical: The 4 panels must be in ONE single image, not 4 separate images.**

**Grok still returns per-panel breakdown** (needed for Controlled composite).

---

## COMPLETE FLOW COMPARISON

### ORIGINAL FLOW (BEFORE)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                                    START                                             │
└─────────────────────────────────────────────────────────────────────────────────────┘
                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  INPUT:                                                                            │
│  - template_id (optional) or random template                                        │
│  - keywords {keyword: click_count}                                                  │
│  - panel_count (2-6)                                                                │
│  - use_grok (boolean)                                                               │
└─────────────────────────────────────────────────────────────────────────────────────┘
                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  PHASE 1: GROK ANALYSIS                                                             │
│  ┌───────────────────────────────────────────────────────────────────────────────┐  │
│  │ Function: analyze_story_with_grok()                                            │  │
│  │                                                                               │  │
│  │ INPUT:                                                                         │  │
│  │   - template['name']  (e.g., "CNY Story")                                     │  │
│  │   - template['theme'] (e.g., "Lunar New Year celebration")                    │  │
│  │   - story_blocks (from keywords: {keyword, icon, story})                     │  │
│  │   - panel_count (2-6)                                                         │  │
│  │                                                                               │  │
│  │ PROCESS:                                                                        │  │
│  │   1. Build activities list from story_blocks                                  │  │
│  │   2. Send prompt to Grok API                                                   │  │
│  │   3. Receive story_text (200+ words) + panels[]                               │  │
│  │                                                                               │  │
│  │ OUTPUT:                                                                        │  │
│  │   {                                                                            │  │
│  │     "story_text": "Visual story...",                                          │  │
│  │     "body_types_needed": ["full_body", "half_body"],                          │  │
│  │     "panels": [                                                                │  │
│  │       {panel_number, body_type, facing, scene}                                │  │
│  │     ]                                                                          │  │
│  │   }                                                                            │  │
│  └───────────────────────────────────────────────────────────────────────────────┘  │
│                                          │                                          │
│                                          ▼                                          │
│  [~60 seconds]                                                                        │
│                                          │                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  PHASE 1b: GENERATE NEWCHAR (1:1)                                                   │
│  ┌───────────────────────────────────────────────────────────────────────────────┐  │
│  │ Function: generate_single_image_with_gemini()                                  │  │
│  │                                                                               │  │
│  │ INPUT:                                                                         │  │
│  │   - newchar_prompt = "Add {design_elements} to this character..."             │  │
│  │   - reference_image = base_image_b64                                           │  │
│  │   - aspect_ratio = "1:1"                                                       │  │
│  │                                                                               │  │
│  │ PROCESS:                                                                        │  │
│  │   1. Send prompt + reference image to Gemini API                               │  │
│  │   2. Receive aligned character image                                           │  │
│  │                                                                               │  │
│  │ OUTPUT: newchar_img (1:1 front-facing aligned character)                      │  │
│  └───────────────────────────────────────────────────────────────────────────────┘  │
│                                          │                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  PHASE 1c: (Wait for both Grok AND NewChar to complete)                             │
│  ┌───────────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                               │  │
│  │   while not (future_grok.done() and future_newchar.done()):                   │  │
│  │       sleep(1)                                                                │  │
│  │                                                                               │  │
│  └───────────────────────────────────────────────────────────────────────────────┘  │
│                                          │                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  PHASE 2: GENERATE TURNAROUND SHEETS (per body_type)                                │
│  ┌───────────────────────────────────────────────────────────────────────────────┐  │
│  │ For each body_type in body_types_needed:                                       │  │
│  │   Function: generate_single_image_with_gemini()                                │  │
│  │                                                                               │  │
│  │   INPUT:                                                                       │  │
│  │     - turnaround_prompt = "Character turnaround sheet: same girl              │  │
│  │       with {elements_str} shown from 3 angles - front, side, back"            │  │
│  │     - reference_image = newchar_img                                            │  │
│  │     - aspect_ratio = "16:9"                                                    │  │
│  │                                                                               │  │
│  │   OUTPUT: turnaround_images[body_type]                                         │  │
│  │                                                                               │  │
│  │   Example output keys:                                                         │  │
│  │     - {'newchar': newchar_img, 'turnaround_full_body': img, ...}              │  │
│  └───────────────────────────────────────────────────────────────────────────────┘  │
│                                          │                                          │
│                                          ▼                                          │
│  [~60 seconds per body_type]                                                         │
│                                          │                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  PHASE 3: COMPOSITE STORYBOARD (Controlled + Story)                                 │
│  ┌───────────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                               │  │
│  │ Build reference_images dict:                                                   │  │
│  │   reference_images = {                                                         │  │
│  │     'newchar': newchar_img,                                                    │  │
│  │     'turnaround_full_body': img,                                               │  │
│  │     'turnaround_half_body': img                                                │  │
│  │   }                                                                            │  │
│  │                                                                               │  │
│  │ Controlled Prompt:                                                             │  │
│  │   "Generate {panel_count}-panel storyboard...                                  │  │
│  │    Panel 1: {scene} (full_body, side)..."                                      │  │
│  │                                                                               │  │
│  │ Story Prompt:                                                                  │  │
│  │   "Generate {panel_count}-panel storyboard...                                  │  │
│  │    1. {icon} {story}..."                                                       │  │
│  │                                                                               │  │
│  │ Generate both in parallel                                                      │  │
│  │                                                                               │  │
│  │ OUTPUT: storyboardControlled + storyboardStory                                 │  │
│  └───────────────────────────────────────────────────────────────────────────────┘  │
│                                          │                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  PHASE 4: FINAL RESULT                                                              │
│  ┌───────────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                               │  │
│  │   result_data = {                                                              │  │
│  │     'storyboardControlled': controlled_image,                                  │  │
│  │     'storyboardStory': story_image,                                            │  │
│  │     'turnaroundImages': turnaround_images,                                     │  │
│  │     'grokAnalysis': grok_plan,                                                 │  │
│  │     ...                                                                       │  │
│  │   }                                                                            │  │
│  │                                                                               │  │
│  └───────────────────────────────────────────────────────────────────────────────┘  │
│                                          │                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                                    END                                               │
└─────────────────────────────────────────────────────────────────────────────────────┘

TOTAL API CALLS: Grok(1) + NewChar(1) + Turnaround(N) + Composite(2) = 4-5 calls
TOTAL TIME: ~180-240 seconds
```

---

### NEW FLOW (AFTER)

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                                    START                                             │
└─────────────────────────────────────────────────────────────────────────────────────┘
                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  INPUT:                                                                            │
│  - template_id (optional) or random template                                        │
│  - keywords {keyword: click_count}                                                  │
│  - panel_count (2-6)                                                                │
│  - use_grok (boolean)                                                               │
└─────────────────────────────────────────────────────────────────────────────────────┘
                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  PARALLEL PHASE: GROK ANALYSIS + CHARREF GENERATION                                 │
│                                                                                     │
│  ┌──────────────────────────┐     ┌──────────────────────────┐                      │
│  │  Thread 1: Grok          │     │  Thread 2: charRef        │                      │
│  │                          │     │                          │                      │
│  │  analyze_story_with_grok │     │  generate_single_image_  │                      │
│  │                          │     │  with_gemini             │                      │
│  │  INPUT:                  │     │                          │                      │
│  │    - template['name']    │     │  INPUT:                  │                      │
│  │    - template['theme']   │     │    - charRef_prompt      │                      │
│  │    - story_blocks        │     │    - base_image_b64      │                      │
│  │    - panel_count         │     │    - aspect_ratio="16:9" │                      │
│  │                          │     │    - image_size="2K"     │                      │
│  │  OUTPUT: grok_plan       │     │                          │                      │
│  │    {story_text, panels}  │     │  OUTPUT: charRef_img     │                      │
│  │                          │     │    (4-panel layout)      │                      │
│  └──────────┬───────────────┘     └──────────────┬───────────┘                      │
│             │                                    │                                   │
│             │      [PARALLEL - SAME TIME]        │                                   │
│             │                                    │                                   │
│             └──────────────┬─────────────────────┘                                   │
│                            │                                                         │
│                            ▼                                                         │
│  ┌──────────────────────────────────────────────────────────────────────────────┐   │
│  │ charRef_prompt = """Generate a SINGLE IMAGE (16:9, 2K resolution)            │   │
│  │ containing 4 panels arranged horizontally left to right.                      │   │
│  │ The image must show one girl with {elements_str} in all panels...             │   │
│  │                                                                              │   │
│  │ Panels (ALL full_body):                                                       │   │
│  │   1. Side view: full body standing pose, looking right, festive outfit       │   │
│  │   2. Back view: full body standing pose, showing back of outfit and hair     │   │
│  │   3. Face close-up: head and shoulders, showing expressions...               │   │
│  │   4. Foot close-up: shoes/feet showing decorative details                    │   │
│  │                                                                              │   │
│  │ IMPORTANT: Create ONE single image with 4 panels.                            │   │
│  │ Do NOT generate 4 separate images."""                                         │   │
│  └──────────────────────────────────────────────────────────────────────────────┘   │
│                                                                                     │
│  [~60 seconds total for both threads]                                               │
│                                                                                     │
└─────────────────────────────────────────────────────────────────────────────────────┘
                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  FALLBACK CHECK                                                                    │
│  ┌───────────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                               │  │
│  │   if charRef_img is None:                                                     │  │
│  │       charRef_img = base_image_b64  # Use base image as fallback             │  │
│  │       log_warning("charRef failed, using base image as fallback")            │  │
│  │                                                                               │  │
│  └───────────────────────────────────────────────────────────────────────────────┘  │
│                                          │                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  PHASE 2: COMPOSITE STORYBOARD (Controlled + Story)                                 │
│  ┌───────────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                               │  │
│  │ Build reference_images dict:                                                   │  │
│  │   reference_images = {'charRef': charRef_img}                                 │  │
│  │                                                                               │  │
│  │ Controlled Prompt:                                                             │  │
│  │   "Generate {panel_count}-panel storyboard...                                  │  │
│  │    Panel 1: {scene} (full_body, side)..."                                      │  │
│  │                                                                               │  │
│  │ Story Prompt:                                                                  │  │
│  │   "Generate {panel_count}-panel storyboard...                                  │  │
│  │    1. {icon} {story}..."                                                       │  │
│  │                                                                               │  │
│  │ Generate both in parallel (same as before)                                     │  │
│  │                                                                               │  │
│  │ OUTPUT: storyboardControlled + storyboardStory                                 │  │
│  └───────────────────────────────────────────────────────────────────────────────┘  │
│                                          │                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│  PHASE 3: FINAL RESULT                                                              │
│  ┌───────────────────────────────────────────────────────────────────────────────┐  │
│  │                                                                               │  │
│  │   result_data = {                                                              │  │
│  │     'storyboardControlled': controlled_image,                                  │  │
│  │     'storyboardStory': story_image,                                            │  │
│  │     'grokAnalysis': grok_plan,                                                 │  │
│  │     ...                                                                       │  │
│  │   }                                                                            │  │
│  │                                                                               │  │
│  │   NOTE: 'turnaroundImages' REMOVED                                             │  │
│  └───────────────────────────────────────────────────────────────────────────────┘  │
│                                          │                                          │
                                          ▼
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                                    END                                               │
└─────────────────────────────────────────────────────────────────────────────────────┘

TOTAL API CALLS: Grok(1) + charRef(1) + Composite(2) = 4 calls
TOTAL TIME: ~120-150 seconds (parallel processing)
```

---

## FILE CHANGES SUMMARY

| File | Change Type | Description |
|------|-------------|-------------|
| `backend/routes/generation.py` | MODIFY | Remove NewChar + Turnaround, add charRef parallel generation |
| `backend/services/grok_service.py` | MINIMAL | Update prompt to emphasize full_body (optional) |

---

## DATA STRUCTURE CHANGES

### Before:
```python
# reference_images
{
    'newchar': newchar_img,                    # 1:1 front-facing
    'turnaround_full_body': full_body_img,     # 16:9, 3 panels
    'turnaround_half_body': half_body_img      # 16:9, 3 panels (if needed)
}

# result_data includes:
{
    ...,
    'turnaroundImages': {
        'full_body': img,
        'half_body': img
    }
}
```

### After:
```python
# reference_images
{
    'charRef': charRef_img                     # 16:9, 4 panels (ALWAYS)
}

# result_data NO LONGER includes:
{
    ...,
    # 'turnaroundImages' REMOVED
}
```

---

## What's REMOVED
- 1:1 front-facing NewChar generation
- 3-angle turnaround sheet generation (per body_type)
- Multiple turnaround images in reference_images
- `turnaroundImages` in final result
- body_type conditional logic for charRef (always full_body)

## What's REPLACED
- NewChar (1:1 front-facing) + Turnaround (3-angle) → charRef (4-panel full_body)

## What's Unchanged
- Grok story generation + per-panel breakdown (for Controlled composite)
- Final composite storyboard generation (Controlled + Story versions)
- Frontend display logic
- session_cache structure (updated keys only)

---

## POTENTIAL ISSUES & SOLUTIONS

| Issue | Decision |
|-------|----------|
| Grok fails (no story_text) | **TERMINATE** whole generation - no fallback |
| charRef fails | Use base_image_b64 as fallback (log warning) |
| /generate-again endpoint | Update to use charRef as reference (same cached charRef) |
| session_cache metadata | Update to store `charRef` instead of `newchar` + `turnaround_images` |
| Frontend expects turnaroundImages | Remove from result_data (not needed anymore) |

---

## /generate-again ENDPOINT UPDATE

The `/generate-again` endpoint also needs updating:

**Before:**
```python
# Used newchar_img + turnaround_images as reference
reference_images = {'newchar': newchar_img}
reference_images.update(turnaround_images)
```

**After:**
```python
# Uses only charRef as reference
reference_images = {'charRef': metadata.get('charRef_img')}
```

**session_cache metadata changes:**
```python
# BEFORE:
session_cache.update_session_metadata(session_id, {
    'newchar_image': newchar_img,
    'turnaround_images': turnaround_images,
    ...
})

# AFTER:
session_cache.update_session_metadata(session_id, {
    'charRef_img': charRef_img,  # Only charRef stored
    ...
})
```

---

## Rollback Plan

```
┌─────────────────────────────────────┐     ┌─────────────────────────────────────┐
│ Parallel Thread 1                   │     │ Parallel Thread 2                   │
│ Grok Analysis                       │     │ charRef Generation                  │
│ - Story generation                  │     │ - 4-panel full_body layout          │
│ - Per-panel breakdown               │     │ - Uses base_image + elements only   │
└─────────────────────────────────────┘     └─────────────────────────────────────┘
         ↓                                           ↓
         └────────────────┬──────────────────────────┘
                          ↓
              ┌───────────────────────┐
              │ Composite Generation  │
              │ (Controlled + Story)  │
              └───────────────────────┘
```

**Benefits:**
- **Faster**: charRef and Grok run in parallel
- **Total time**: max(Grok, charRef) + Composite instead of Grok + charRef + Composite

**How Grok Generates Story:**
Grok uses:
- **Template**: Pre-defined template with `template_name` + `template_theme` (e.g., "CNY Story" / "Lunar New Year celebration")
- **Story Blocks**: Selected story blocks from user keywords (e.g., keyword "red envelope" → story about receiving red envelopes)
- **Panel Count**: Number of panels (2-6)

Grok generates a cohesive visual story that incorporates ALL selected story blocks into a single narrative.

## 4-Panel Layout Specification

| Body Type | Panel 1 | Panel 2 | Panel 3 | Panel 4 |
|-----------|---------|---------|---------|---------|
| `full_body` | Side full body | Back full body | Face close-up | Foot close-up |
| `half_body` | Side half upper body | Back half upper body | Face close-up | Arm close-up |

## Implementation Steps

### Step 0: Backup Original Implementation

```bash
# Create backup branch
git checkout -b backup/original-algorithm-$(date +%Y%m%d)

# Or copy the files to backup
cp backend/services/grok_service.py backend/services/grok_service.py.backup
cp backend/routes/generation.py backend/routes/generation.py.backup
```

### Step 1: Update `grok_service.py`

**MINIMAL CHANGES** - Grok already returns per-panel breakdown. Just update prompt to emphasize `full_body`:

```python
# Prompt update - emphasize full_body for all panels:
STEP 2: Plan panel views - ALL panels use full_body framing:
- Panel views: side, back, front, or based on scene description
- Each panel shows the girl with [elements] in the described action

Return JSON with panels array (same format as before).
```

The `fallback_view_selection()` returns `full_body` already - no changes needed.

### Step 2: Update `generation.py`

**1. Run Grok and charRef in PARALLEL (they are independent):**

```python
# Setup prompt (available immediately, no Grok needed)
charRef_prompt = f"""Generate a SINGLE IMAGE (16:9, 2K resolution) containing 4 panels arranged horizontally left to right.
The image must show one girl with {elements_str} in all panels, with consistent character appearance.

Panels (ALL full_body):
1. Side view: full body standing pose, looking right, festive outfit
2. Back view: full body standing pose, showing back of outfit and hair
3. Face close-up: head and shoulders, showing expressions, detailed features
4. Foot close-up: shoes/feet showing decorative details

IMPORTANT: Create ONE single image with 4 panels. Do NOT generate 4 separate images.
White background, consistent lighting, same girl, same outfit across all panels."""

with ThreadPoolExecutor(max_workers=2) as executor:
    # Launch Grok and charRef in parallel
    # Grok uses: template_name, template_theme, story_blocks, panel_count
    future_grok = executor.submit(analyze_story_with_grok, template['name'], template['theme'], story_blocks, panel_count)
    future_charRef = executor.submit(generate_single_image_with_gemini, charRef_prompt, base_image_b64, None, "16:9", "2K")

    # Wait for both to complete
    grok_plan = future_grok.result()
    charRef_img = future_charRef.result()

# Fallback: if charRef fails, use base image as reference
if charRef_img is None:
    charRef_img = base_image_b64
    yield json.dumps({'type': 'log', 'message': 'charRef failed, using base image as fallback', 'level': 'warn'})
```

**2. Update reference_images:**

```python
reference_images = {'charRef': charRef_img}  # Only key needed
# Remove turnaround_images entirely
```

**3. Update session_cache:**

```python
session_cache.create_session(
    reference_images=[charRef_img],  # Only charRef
    ...
)
```

## What's REMOVED

- 1:1 front-facing NewChar generation
- 3-angle turnaround sheet generation
- Multiple turnaround images in reference_images
- `turnaroundImages` in final result
- body_type conditional logic (charRef always full_body)

## What's REPLACED

- NewChar (1:1 front-facing) + Turnaround (3-angle) → charRef (4-panel full_body)

## What's Unchanged

- Grok story generation + per-panel breakdown (needed for Controlled composite)
- Final composite storyboard generation (Controlled + Story versions)
- Frontend display logic

## Rollback Plan

If something goes wrong, you can rollback:

```bash
# Option 1: Restore from backup files
cp backend/services/grok_service.py.backup backend/services/grok_service.py
cp backend/routes/generation.py.backup backend/routes/generation.py

# Option 2: Restore from backup branch (replace YYYYMMDD with actual date)
git checkout backup/original-algorithm-YYYYMMDD -- backend/services/grok_service.py backend/routes/generation.py
```
