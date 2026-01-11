"""
Grok AI Service - Story analysis and planning.
"""

import os
import json
import requests

# Configuration
GROK_API_KEY = os.environ.get('GROK_API_KEY')
GROK_API_URL = "https://api.x.ai/v1/chat/completions"
GROK_VISION_MODEL = "grok-4-1-fast-reasoning"


def analyze_story_with_grok(template_name: str, template_theme: str, story_blocks: list, panel_count: int) -> dict:
    """
    Use Grok AI to analyze story context and determine:
    1. A visual story (200+ words) with color, forms, objects, actions, mood
    2. Panel plans with facing direction and body type
    
    Args:
        template_name: Name of the selected story template
        template_theme: Theme description of the template
        story_blocks: List of {keyword, icon, story} dicts
        panel_count: Number of panels to generate
    
    Returns:
        dict with 'story_text', 'body_types_needed' list, and 'panels' list
    """
    if not GROK_API_KEY:
        print("GROK_API_KEY not configured, using fallback view selection")
        return fallback_view_selection(story_blocks)
    
    # Build context from story blocks
    activities = "\n".join([
        f"- {sb['icon']} {sb['story']}"
        for i, sb in enumerate(story_blocks[:panel_count])
    ])
    
    prompt = f"""You are a commercial storyboard artist for a Lunar New Year advertisement.

Theme: {template_theme} / {template_name}

Activities to incorporate into the story:
{activities}

STEP 1: Write a VISUAL story (at least 200 words)
Focus your descriptions on:
- COLORS: Specific colors in each scene (crimson lanterns, golden coins, jade bracelet)
- FORMS: Shapes, compositions, visual arrangements
- OBJECTS: Props, items, decorations that appear
- ACTIONS: What the girl character is physically doing
- MOOD: Emotional atmosphere (warm, joyful, excited, peaceful)

Make it kid-friendly, happy, and heartwarming. NO violence or scary elements.

STEP 2: Plan exactly {panel_count} panels to visualize key moments from your story.
For each panel, specify:
- body_type: full_body OR half_body
- facing: front, left, right, or back
- scene: Brief visual description of this panel

Return JSON:
{{
  "story_text": "Your 200+ word visual story here...",
  "body_types_needed": ["full_body", "half_body"],
  "panels": [
    {{
      "panel_number": 1,
      "body_type": "half_body",
      "facing": "front",
      "scene": "Girl holds red envelope, golden coins spilling out, warm smile"
    }}
  ]
}}"""

    try:
        response = requests.post(
            GROK_API_URL,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {GROK_API_KEY}"
            },
            json={
                "messages": [
                    {"role": "system", "content": "You are a commercial storyboard artist. Write vivid visual stories and plan effective shot compositions. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                "model": GROK_VISION_MODEL,
                "temperature": 0.5,
                "response_format": {"type": "json_object"}
            },
            timeout=60
        )
        
        if response.status_code != 200:
            print(f"Grok API error: {response.status_code} - {response.text}")
            return fallback_view_selection(story_blocks)
        
        result = response.json()
        content = result.get('choices', [{}])[0].get('message', {}).get('content', '')
        
        # Parse the JSON response
        plan = json.loads(content)
        
        # Validate the response structure
        if 'panels' not in plan:
            print("Grok response missing panels field, using fallback")
            return fallback_view_selection(story_blocks)
        
        # Validate facing values
        valid_facings = {'front', 'left', 'right', 'back'}
        valid_body_types = {'full_body', 'half_body'}
        
        for frame in plan['panels']:
            if frame.get('facing') not in valid_facings:
                frame['facing'] = 'front'  # Safe default
            if frame.get('body_type') not in valid_body_types:
                frame['body_type'] = 'half_body'  # Safe default
        
        # Build body_types_needed from panels if not provided
        if 'body_types_needed' not in plan:
            plan['body_types_needed'] = list(set(p.get('body_type', 'half_body') for p in plan['panels']))
        
        # Filter to valid body types only
        plan['body_types_needed'] = [bt for bt in plan['body_types_needed'] if bt in valid_body_types]
        if not plan['body_types_needed']:
            plan['body_types_needed'] = ['half_body']
        
        print(f"Grok story: {len(plan.get('story_text', ''))} chars, Body types needed: {plan['body_types_needed']}")
        return plan
        
    except Exception as e:
        print(f"Grok analysis failed: {e}, using fallback")
        return fallback_view_selection(story_blocks)


def fallback_view_selection(story_blocks: list) -> dict:
    """Fallback view selection when Grok API is unavailable."""
    # Simple rule-based fallback using facing/body_type
    panels = []
    for i, sb in enumerate(story_blocks):
        story_lower = sb.get('story', '').lower()
        
        # Determine body type based on action
        if any(word in story_lower for word in ['run', 'jump', 'dance', 'walk', 'play', 'chase']):
            body_type = 'full_body'
        else:
            body_type = 'half_body'
        
        # Determine facing based on keywords
        if any(word in story_lower for word in ['turn', 'look away', 'behind']):
            facing = 'back'
        elif any(word in story_lower for word in ['side', 'profile', 'left']):
            facing = 'left'
        elif any(word in story_lower for word in ['right']):
            facing = 'right'
        else:
            facing = 'front'
        
        panels.append({
            'panel_number': i + 1,
            'body_type': body_type,
            'facing': facing,
            'scene': sb.get('story', '')
        })
    
    body_types_needed = list(set(p['body_type'] for p in panels))
    
    return {
        'story_text': '',
        'body_types_needed': body_types_needed,
        'panels': panels
    }
