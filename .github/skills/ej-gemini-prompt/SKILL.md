# Gemini Image Prompt Guidelines

## Golden Rules

1. **Keep prompts SIMPLE** - Complex prompts confuse Gemini
2. **Don't use "IMPORTANT" or "MUST"** - This creates tension/confusion for the model
3. **Don't specify aspect ratio/resolution in prompt** - These are set via `image_config` code
4. **Use short, direct sentences** - Each requirement as a separate line

## Good vs Bad Examples

### Bad (Too Complex)
```
IMPORTANT: Create ONE single image with 4 panels. Do NOT generate 4 separate images.
The image must show one girl with festive elements in all panels, with consistent character appearance.
White background, consistent lighting, same girl, same outfit across all panels.
Studio lighting, 3D render style, white background.
```

### Good (Simple)
```
Full body girl with festive outfit.
Side view on left, back view on right.
Same girl in both panels, matching style.
```

## sibeh Prompt (FIXED)

```python
sibeh_prompt = f"""{design_prompt}.
create a side by side photo of a side view and back view short from this character."""
```

## For Multi-Panel Images

```python
# Good: Simple, direct
multi_panel_prompt = f"""{design_prompt}.
Full body girl, festive outfit.
Panel 1: Side view.
Panel 2: Back view.
Same girl in all panels."""

# Bad: Too complex with constraints
multi_panel_prompt = f"""{design_prompt}.
IMPORTANT: Create ONE single image with multiple panels.
The image must show one girl in ALL panels with consistent appearance.
Do NOT generate separate images.
White background, consistent lighting across all panels.
Studio lighting, 3D render style.
"""
```

## ImageConfig (Code, Not Prompt!)

```python
# Aspect ratio and resolution are set via code
image_config = types.ImageConfig(
    aspect_ratio=aspect_ratio,  # e.g., "16:9"
    image_size=resolution       # e.g., "2K"
)

# Prompt should NOT mention these
```

## Quick Reference

| Do | Don't |
|---|---|
| Short sentences | Long, complex sentences |
| List requirements | Explain/justify |
| Simple vocabulary | Technical jargon |
| Separate concerns | Nested requirements |
| Code handles config | Prompt mentions config |
