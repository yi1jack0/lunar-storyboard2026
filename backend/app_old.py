"""
Character Generator API - Cloud Run Backend
Flask API for character analysis (Grok Vision) and image generation (Gemini)
"""

import os
import json
import base64
import random
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import time
from flask import Flask, request, jsonify, Response, stream_with_context
from flask_cors import CORS
from keywords import KEYWORDS, get_keyword, get_keyword_summary, get_all_keyword_ids
import session_cache
from keywords import KEYWORDS, get_keyword, get_keyword_summary, get_all_keyword_ids
import session_cache
from story_templates import STORY_TEMPLATES, get_template, get_template_frames, get_all_templates, get_random_template
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests
from functools import wraps

# Import Stripe Credits Blueprint
try:
    from stripe_credits import credits_bp
    STRIPE_CREDITS_AVAILABLE = True
except ImportError:
    STRIPE_CREDITS_AVAILABLE = False
    print("Warning: stripe_credits module not available. Credit system disabled.")

# Gemini SDK for story generation
try:
    from google import genai
    from google.genai import types
    from pydantic import BaseModel, Field
    from typing import List
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False
    print("Warning: google-genai not installed. Story generation disabled.")

app = Flask(__name__)

# Configure CORS - allow all origins for now (can restrict later)
CORS(app, resources={
    r"/*": {
        "origins": "*",
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

# Register Stripe Credits Blueprint
if STRIPE_CREDITS_AVAILABLE:
    app.register_blueprint(credits_bp)
    print("✅ Stripe Credits module loaded")

# API Configuration - loaded from environment variables
GROK_API_KEY = os.environ.get('GROK_API_KEY')
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

GROK_API_URL = "https://api.x.ai/v1/chat/completions"
GROK_VISION_MODEL = "grok-4-1-fast-reasoning"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image-preview:generateContent"

# Base character image for storyboard generation
BASE_CHARACTER_PATH = Path(__file__).parent / "base_character.jpg"

# Google Auth Config
GOOGLE_CLIENT_ID = "564440783008-38upbdbim2lv4ipq6la18mq0bfnotlg2.apps.googleusercontent.com"

# --- Authentication Decorator ---
def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'error': 'Missing or invalid Authorization header'}), 401
        
        token = auth_header.split(' ')[1]
        try:
            # Verify token with Google
            # Note: We skip client_id check for 'localhost' vs 'web.app' flexibility, 
            # but ideally you specify the client_id here.
            idinfo = id_token.verify_oauth2_token(token, google_requests.Request(), GOOGLE_CLIENT_ID)
            
            # (Optional) You can access user info here: idinfo['email'], idinfo['name']
            # request.user = idinfo
            
        except ValueError as e:
            return jsonify({'error': f'Invalid token: {str(e)}'}), 401
        except Exception as e:
            return jsonify({'error': 'Authentication failed'}), 401
            
        return f(*args, **kwargs)
    return decorated

@app.route('/health')
def health():
    """Health check endpoint for Cloud Run."""
    return jsonify({'status': 'healthy', 'service': 'character-generator-api'}), 200


@app.route('/')
def index():
    """Root endpoint with API info."""
    return jsonify({
        'name': 'Story Generator API',
        'version': '2.0.0',
        'endpoints': {
            '/health': 'Health check',
            '/keywords/random': 'GET - Get 7 random keywords',
            '/keywords/<id>': 'GET - Get keyword with story blocks',
            '/analyze': 'POST - Analyze image with Grok Vision',
            '/generate-image': 'POST - Generate image with Gemini',
            '/generate-story': 'POST - Generate kid-friendly story with Gemini',
            '/test': 'GET - Test API connectivity'
        }
    })


@app.route('/keywords/random')
def get_random_keywords():
    """Get 7 random unique keywords for selection screen."""
    count = request.args.get('count', 7, type=int)
    seed = request.args.get('seed', type=int)
    count = min(count, len(KEYWORDS))  # Don't exceed total keywords
    
    # Use seed if provided for reproducible results
    if seed is not None:
        random.seed(seed)
    
    random_ids = random.sample(get_all_keyword_ids(), count)
    keywords = [get_keyword_summary(kid) for kid in random_ids]
    
    # Return the seed used (generate new one if not provided)
    response_seed = seed if seed is not None else random.randint(100000, 999999)
    
    return jsonify({'keywords': keywords, 'seed': response_seed})


@app.route('/keywords/<keyword_id>')
def get_keyword_details(keyword_id):
    """Get a single keyword with 3 random design elements."""
    seed = request.args.get('seed', type=int)
    
    # Use seed if provided for reproducible results
    if seed is not None:
        # Combine seed with keyword_id hash for unique but reproducible results
        random.seed(seed + hash(keyword_id))
    
    keyword = get_keyword(keyword_id)
    
    if keyword is None:
        return jsonify({'error': f'Keyword "{keyword_id}" not found'}), 404
    
    return jsonify(keyword)


@app.route('/templates')
def list_templates():
    """Get list of all story templates."""
    return jsonify({'templates': get_all_templates()})


@app.route('/templates/<int:template_id>')
def get_template_details(template_id):
    """Get a single template by ID."""
    template = get_template(template_id)
    if template is None:
        return jsonify({'error': f'Template {template_id} not found'}), 404
    return jsonify(template)

@app.route('/analyze', methods=['POST'])
def analyze_image():
    """Analyze an uploaded image using Grok Vision API."""
    
    if not GROK_API_KEY:
        return jsonify({'error': 'GROK_API_KEY not configured'}), 500
    
    try:
        data = request.json
        base64_image = data.get('image')  # Base64 encoded image
        media_type = data.get('mediaType', 'image/png')
        
        if not base64_image:
            return jsonify({'error': 'No image provided'}), 400
        
        # System prompt for character analysis
        system_prompt = """You are an expert character design analyst. 
Your task is to analyze character images and extract detailed, prompt-ready descriptions.
Focus ONLY on the subject/character - completely ignore any background elements.
Pay special attention to COLORS - use precise, specific color terms (e.g., 'crimson red', 'platinum blonde', 'emerald green', 'cobalt blue')."""

        # User prompt for extraction
        user_prompt = """Analyze this character image and provide a detailed description in this exact JSON format.
IMPORTANT: Focus ONLY on the subject/character. Completely ignore the background - do not describe or mention it.
Pay close attention to specific COLORS throughout your description.

{
    "summary": "A concise 1-2 sentence summary of the character (subject only, no background)",
    "physical": {
        "hair": "specific color (e.g., 'midnight black', 'honey blonde'), style, length",
        "eyes": "specific color (e.g., 'amber', 'sapphire blue'), shape, notable features", 
        "skin": "specific tone (e.g., 'porcelain', 'warm tan', 'deep brown')",
        "face": "shape, notable features",
        "body": "build impression"
    },
    "outfit": "Detailed description of clothing and accessories with SPECIFIC colors for each item",
    "artStyle": "The visual style (anime, semi-realistic, etc.)",
    "uniqueFeatures": "Any distinctive marks, accessories, or features with their colors",
    "promptDescription": "A single paragraph describing ONLY the character (no background). Combine all key features optimized for image generation. Be VERY specific about ALL colors (use terms like 'cobalt blue', 'rose gold', 'charcoal gray'). Include hair color, eye color, skin tone, outfit colors, and any unique features."
}

Return ONLY the JSON, no additional text."""

        # Build the request payload
        payload = {
            "model": GROK_VISION_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:{media_type};base64,{base64_image}"
                            }
                        },
                        {
                            "type": "text", 
                            "text": user_prompt
                        }
                    ]
                }
            ],
            "temperature": 0.3,
            "max_tokens": 1500
        }
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {GROK_API_KEY}"
        }
        
        response = requests.post(GROK_API_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        
        result = response.json()
        content = result["choices"][0]["message"]["content"]
        
        # Try to parse as JSON
        try:
            # Clean up the response - remove markdown code blocks if present
            cleaned = content.strip()
            if cleaned.startswith('```'):
                cleaned = cleaned.split('\n', 1)[1]  # Remove first line
            if cleaned.endswith('```'):
                cleaned = cleaned.rsplit('```', 1)[0]
            cleaned = cleaned.strip()
            
            analysis = json.loads(cleaned)
            return jsonify({'success': True, 'analysis': analysis})
        except json.JSONDecodeError:
            # Return raw text if JSON parsing fails
            return jsonify({'success': True, 'rawAnalysis': content})
            
    except requests.exceptions.RequestException as e:
        error_msg = str(e)
        if hasattr(e, 'response') and e.response is not None:
            error_msg = e.response.text
        return jsonify({'error': f'API Error: {error_msg}'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/generate-image', methods=['POST'])
def generate_image():
    """Generate images using Gemini Image API."""
    
    if not GEMINI_API_KEY:
        return jsonify({'error': 'GEMINI_API_KEY not configured'}), 500
    
    try:
        data = request.json
        prompt = data.get('prompt')
        reference_image = data.get('referenceImage')  # Base64 encoded
        media_type = data.get('mediaType', 'image/png')
        aspect_ratio = data.get('aspectRatio', '9:16')
        image_size = data.get('imageSize', '2K')
        copies = data.get('copies', 2)
        
        if not prompt:
            return jsonify({'error': 'No prompt provided'}), 400
        
        generated_images = []
        
        # Generate requested number of copies
        for i in range(copies):
            # Build parts - reference image first, then prompt
            parts = []
            
            if reference_image:
                parts.append({
                    "inline_data": {
                        "mime_type": media_type,
                        "data": reference_image
                    }
                })
            
            parts.append({"text": prompt})
            
            payload = {
                "contents": [{
                    "parts": parts
                }],
                "generationConfig": {
                    "responseModalities": ["TEXT", "IMAGE"],
                    "imageConfig": {
                        "aspectRatio": aspect_ratio,
                        "imageSize": image_size
                    }
                }
            }
            
            headers = {
                "Content-Type": "application/json",
                "x-goog-api-key": GEMINI_API_KEY
            }
            
            response = requests.post(GEMINI_API_URL, headers=headers, json=payload, timeout=120)
            response.raise_for_status()
            
            result = response.json()
            
            # Extract image from response
            if 'candidates' in result and len(result['candidates']) > 0:
                candidate = result['candidates'][0]
                if 'content' in candidate and 'parts' in candidate['content']:
                    for part in candidate['content']['parts']:
                        if 'inlineData' in part:
                            image_data = part['inlineData']['data']
                            mime = part['inlineData'].get('mimeType', 'image/png')
                            generated_images.append({
                                'data': image_data,
                                'mimeType': mime,
                                'index': i + 1
                            })
                            break
        
        return jsonify({
            'success': True,
            'images': generated_images,
            'count': len(generated_images)
        })
            
    except requests.exceptions.RequestException as e:
        error_msg = str(e)
        if hasattr(e, 'response') and e.response is not None:
            error_msg = e.response.text
        return jsonify({'error': f'Gemini API Error: {error_msg}'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/test', methods=['GET'])
def test_api():
    """Test if the Grok API is working."""
    
    if not GROK_API_KEY:
        return jsonify({'status': 'error', 'message': 'GROK_API_KEY not configured'}), 500
    
    try:
        payload = {
            "model": "grok-2-latest",
            "messages": [
                {"role": "user", "content": "Say 'API working' and nothing else."}
            ],
            "temperature": 0
        }
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {GROK_API_KEY}"
        }
        
        response = requests.post(GROK_API_URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        
        return jsonify({'status': 'ok', 'message': 'Grok API is working!'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500


# Pydantic model for story response
if GENAI_AVAILABLE:
    class StoryFrame(BaseModel):
        panel_number: int = Field(description="The frame number (1, 2, 3, etc.)")
        scene: str = Field(description="The original story block/scene")
        story_text: str = Field(description="The kid-friendly story narration for this frame (1-2 sentences)")

    class StoryResponse(BaseModel):
        title: str = Field(description="A fun, catchy title for the story")
        frames: List[StoryFrame] = Field(description="The story frames in order")


@app.route('/generate-story', methods=['POST'])
def generate_story():
    """Generate a kid-friendly story from storyboards using Grok AI."""
    
    if not GROK_API_KEY:
        return jsonify({'error': 'GROK_API_KEY not configured'}), 500
    
    try:
        data = request.json
        storyboards = data.get('storyboards', [])
        panel_count = data.get('panelCount', len(storyboards))
        character = data.get('character', 'A cheerful child')
        
        if not storyboards:
            return jsonify({'error': 'No storyboards provided'}), 400
        
        # Build the scene descriptions
        scenes = [f"{s.get('icon', '')} {s.get('story', '')}" for s in storyboards[:panel_count]]
        scenes_text = "\n".join([f"{i+1}. {scene}" for i, scene in enumerate(scenes)])
        
        prompt = f"""Create a {panel_count}-frame Lunar New Year storyboard narration.

Character: {character}

Scenes to use (in order):
{scenes_text}

Requirements:
- Make it HAPPY, POSITIVE, and HEARTWARMING
- Kid-friendly language (ages 4-8)
- Each frame should be 1-2 short, simple sentences
- Add warmth and joy to each scene
- Create a fun, catchy title
- The narration should flow naturally from frame to frame

Return ONLY a JSON object with this structure (no markdown):
{{
  "title": "Story Title",
  "frames": [
    {{
      "panel_number": 1,
      "scene": "original scene text",
      "story_text": "narrative text for this frame"
    }}
  ]
}}"""

        # Call Grok API
        headers = {
            "Authorization": f"Bearer {GROK_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "messages": [
                {"role": "system", "content": "You are a creative children's book author. Return valid JSON only."},
                {"role": "user", "content": prompt}
            ],
            # Use configured GROK_VISION_MODEL or fallback to grok-4-1-fast-reasoning
            "model": GROK_VISION_MODEL if GROK_VISION_MODEL else "grok-4-1-fast-reasoning",
            "stream": False,
            "temperature": 0.7
        }
        
        # print(f"DEBUG: Calling Grok with model {payload['model']}")
        response = requests.post(GROK_API_URL, headers=headers, json=payload)
        response.raise_for_status()
        
        result = response.json()
        content = result['choices'][0]['message']['content']
        
        # Clean up code blocks if present
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()
            
        story_data = json.loads(content)
        
        return jsonify({
            'success': True,
            'title': story_data.get('title', 'My Lunar New Year Story'),
            'panels': [
                {
                    'panelNumber': f.get('panel_number'),
                    'scene': f.get('scene'),
                    'storyText': f.get('story_text'),
                    'icon': storyboards[f.get('panel_number', 0) - 1].get('icon', '') if f.get('panel_number', 0) <= len(storyboards) else ''
                }
                for f in story_data.get('frames', [])
            ]
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e),
            'type': type(e).__name__
        }), 500


# ==========================================
# STORYBOARD GENERATION ENDPOINTS
# ==========================================

def load_base_character_image():
    """Load and return base character image as base64."""
    if not BASE_CHARACTER_PATH.exists():
        raise FileNotFoundError(f"Base character image not found at {BASE_CHARACTER_PATH}")
    
    with open(BASE_CHARACTER_PATH, 'rb') as f:
        return base64.b64encode(f.read()).decode('utf-8')


def get_design_elements_for_keywords(keywords: dict, seed: int = None) -> list:
    """
    Get random design elements based on keyword selections.
    
    Args:
        keywords: Dict of keyword_id -> click_count
        seed: Optional seed for reproducible randomness
    
    Returns:
        List of design element strings
    """
    if seed is not None:
        random.seed(seed)
    
    design_elements = []
    for keyword_id, count in keywords.items():
        kw_data = KEYWORDS.get(keyword_id)
        if kw_data and count > 0:
            # Get 'count' design elements from this keyword
            available = kw_data.get('designElements', [])
            selected = random.sample(available, min(count, len(available)))
            design_elements.extend(selected)
    
    return design_elements


def get_story_blocks_for_keywords(keywords: dict, seed: int = None) -> list:
    """
    Get random story blocks based on keyword selections.
    
    Args:
        keywords: Dict of keyword_id -> click_count
        seed: Optional seed for reproducible randomness
    
    Returns:
        List of {keyword, icon, story} dicts
    """
    if seed is not None:
        random.seed(seed)
    
    story_blocks = []
    for keyword_id, count in keywords.items():
        kw_data = KEYWORDS.get(keyword_id)
        if kw_data and count > 0:
            available = kw_data.get('storyBlocks', [])
            selected = random.sample(available, min(count, len(available)))
            for story in selected:
                story_blocks.append({
                    'keyword': kw_data['name'],
                    'icon': kw_data['icon'],
                    'story': story
                })
    
    # Shuffle the final order
    random.shuffle(story_blocks)
    return story_blocks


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
        dict with 'story_text', 'required_facings' list, and 'panels' list
    """
    if not GROK_API_KEY:
        print("GROK_API_KEY not configured, using fallback view selection")
        return _fallback_view_selection(story_blocks)
    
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
                "model": "grok-4-1-fast-reasoning",
                "temperature": 0.5,
                "response_format": {"type": "json_object"}
            },
            timeout=60
        )
        
        if response.status_code != 200:
            print(f"Grok API error: {response.status_code} - {response.text}")
            return _fallback_view_selection(story_blocks)
        
        result = response.json()
        content = result.get('choices', [{}])[0].get('message', {}).get('content', '')
        
        # Parse the JSON response
        import json
        plan = json.loads(content)
        
        # Validate the response structure
        if 'panels' not in plan:
            print("Grok response missing panels field, using fallback")
            return _fallback_view_selection(story_blocks)
        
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
        return _fallback_view_selection(story_blocks)


def _fallback_view_selection(story_blocks: list) -> dict:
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


def generate_single_image_with_gemini(prompt: str, reference_image_b64: str = None, reference_images: dict = None, aspect_ratio: str = "1:1", resolution: str = "2K") -> str:
    """
    Generate a single image using Gemini SDK.
    
    Args:
        prompt: Text prompt for generation
        reference_image_b64: Single base64-encoded reference image (legacy support)
        reference_images: Dict of {view_name: base64_image} for multiple references
        aspect_ratio: Image aspect ratio (default "1:1")
        resolution: Image resolution (default "2K")
    
    Returns:
        Base64-encoded image data
    """
    if not GENAI_AVAILABLE:
        raise Exception("google-genai SDK not available")
    
    client = genai.Client(api_key=GEMINI_API_KEY)
    
    import io
    from PIL import Image
    
    # Build contents array - prompt first, then reference images
    contents = [prompt]
    
    # Add multiple reference images if provided (deduplicated by content hash)
    if reference_images:
        seen_hashes = set()
        for view_name, img_b64 in reference_images.items():
            # Hash first 1000 chars of base64 to detect duplicates (faster than full hash)
            img_hash = hash(img_b64[:1000]) if len(img_b64) > 1000 else hash(img_b64)
            if img_hash not in seen_hashes:
                seen_hashes.add(img_hash)
                image_bytes = base64.b64decode(img_b64)
                pil_image = Image.open(io.BytesIO(image_bytes))
                contents.append(pil_image)
        print(f"    → Reference images: {len(reference_images)} provided, {len(seen_hashes)} unique sent")
    # Fallback to single reference image
    elif reference_image_b64:
        image_bytes = base64.b64decode(reference_image_b64)
        pil_image = Image.open(io.BytesIO(image_bytes))
        contents.append(pil_image)
    
    # Generate with SDK
    response = client.models.generate_content(
        model="gemini-3-pro-image-preview",
        contents=contents,
        config=types.GenerateContentConfig(
            response_modalities=['TEXT', 'IMAGE'],
            image_config=types.ImageConfig(
                aspect_ratio=aspect_ratio,
                image_size=resolution
            ),
        )
    )
    
    # Extract image from response
    for part in response.parts:
        if hasattr(part, 'inline_data') and part.inline_data:
            # Ensure we return base64 string, not raw bytes
            if isinstance(part.inline_data.data, bytes):
                return base64.b64encode(part.inline_data.data).decode('utf-8')
            return part.inline_data.data
        elif hasattr(part, 'as_image'):
            img = part.as_image()
            if img:
                # Convert PIL Image back to base64
                buffer = io.BytesIO()
                img.save(buffer, format='PNG')
                return base64.b64encode(buffer.getvalue()).decode('utf-8')
    
    raise Exception("No image generated in response")


@app.route('/generate-storyboard', methods=['POST'])
@require_auth
def generate_storyboard():
    """
    Generate a complete storyboard with streaming logs.
    Returns NDJSON stream:
    {"type": "log", "message": "..."}
    {"type": "result", "data": {...}}
    {"type": "error", "message": "..."}
    """
    if not GEMINI_API_KEY:
        return jsonify({'error': 'GEMINI_API_KEY not configured'}), 500
    
    # Capture request data before streaming
    try:
        data = request.json
        panel_count = data.get('panelCount', 2)
        keywords = data.get('keywords', {})
        template_id = data.get('templateId')
        seed = data.get('seed')
        use_grok = data.get('useGrokAI', True)
    except Exception as e:
        return jsonify({'error': 'Invalid JSON'}), 400

    def generate_stream():
        try:
            # --- Validation ---
            if not keywords:
                yield json.dumps({'type': 'error', 'message': 'No keywords provided'}) + '\n'
                return
            
            total_clicks = sum(keywords.values())
            if total_clicks < 2:
                yield json.dumps({'type': 'error', 'message': 'Please select at least 2 keywords'}) + '\n'
                return
            
            if panel_count < 2 or panel_count > 6:
                yield json.dumps({'type': 'error', 'message': 'Frame count must be between 2 and 6'}) + '\n'
                return

            # --- Setup ---
            session_id = session_cache.generate_session_id()
            yield json.dumps({'type': 'log', 'message': f'Request Started [ID: {session_id}]', 'level': 'info'}) + '\n'
            
            # Template
            if template_id:
                template = get_template(template_id)
                if not template:
                    yield json.dumps({'type': 'error', 'message': f'Template {template_id} not found'}) + '\n'
                    return
            else:
                template = get_random_template()
            
            yield json.dumps({'type': 'log', 'message': f'Selected Template: {template["name"]}', 'level': 'info'}) + '\n'

            # Resources
            base_image_b64 = load_base_character_image()
            design_elements = get_design_elements_for_keywords(keywords, seed)
            story_blocks = get_story_blocks_for_keywords(keywords, seed)[:panel_count]
            
            design_prompt = f"Add {', '.join(design_elements)} to this character. Keep face, hair, outfit, and all other details the same."
            yield json.dumps({'type': 'log', 'message': f'Design: {", ".join(design_elements)}', 'level': 'info'}) + '\n'
            
            # --- Phase 1: Grok Analysis + NewChar Generation ---
            yield json.dumps({'type': 'log', 'message': 'Phase 1: Analyzing Story & Character Setup...', 'level': 'info'}) + '\n'
            
            grok_plan = None
            newchar_img = None
            turnaround_images = {}  # {body_type: turnaround_image_b64}

            newchar_prompt = f"{design_prompt}, Studio lighting, 3D render style, white background."

            # --- Event-Driven Task Tracker ---
            
            # 1. Initialize with only the completed Design task
            task_tracker = {
                'design': {'name': 'Design Analysis', 'model': 'algorithm', 'status': 'completed', 'duration': '0.1s'}
            }
            task_start_times = {}

            # Helper to yield full status update
            def yield_status():
                return json.dumps({'type': 'progress_update', 'tasks': list(task_tracker.values())}) + '\n'

            # Helper to register and announce a started task
            def task_start(key, name, model):
                task_tracker[key] = {'name': name, 'model': model, 'status': 'running'}
                task_start_times[key] = time.time()
                return yield_status()

            # Helper to mark task complete
            def task_complete(key):
                if key in task_start_times:
                    duration = time.time() - task_start_times[key]
                    task_tracker[key]['duration'] = f"{duration:.1f}s"
                task_tracker[key]['status'] = 'completed'

            # Helper to mark task failed
            def task_failed(key):
                task_tracker[key]['status'] = 'failed'

            yield yield_status()

            with ThreadPoolExecutor(max_workers=5) as executor:
                # 1. Grok (Launch & Announce)
                future_grok = None
                if use_grok:
                    yield task_start('grok', 'Story Analysis', 'grok-4-1')
                    future_grok = executor.submit(analyze_story_with_grok, template['name'], template['theme'], story_blocks, panel_count)
                
                # 2. NewChar (Launch & Announce)
                yield task_start('newchar', 'Char Align (Front)', 'gemini-3-pro')
                future_newchar = executor.submit(generate_single_image_with_gemini, newchar_prompt, base_image_b64, None, "1:1")
                
                # --- Wait for both NewChar and Grok ---
                while not future_newchar.done() or (future_grok and not future_grok.done()):
                    if future_newchar.done() and 'newchar' not in [t for t, v in task_tracker.items() if v.get('status') == 'completed']:
                        try:
                            newchar_img = future_newchar.result()
                            task_complete('newchar')
                            if newchar_img:
                                yield json.dumps({'type': 'image_result', 'view': 'newchar', 'image': newchar_img}) + '\n'
                        except Exception as e:
                            print(f"NewChar failed: {e}")
                            task_failed('newchar')
                            yield json.dumps({'type': 'error', 'message': f'Critical: Char Align Failed. Stopping. ({str(e)})'}) + '\n'
                            return
                    
                    if future_grok and future_grok.done() and 'grok' not in [t for t, v in task_tracker.items() if v.get('status') == 'completed']:
                        try:
                            grok_plan = future_grok.result()
                            task_complete('grok')
                        except Exception as e:
                            task_failed('grok')
                    
                    yield yield_status()
                    time.sleep(1.0)
                
                # Final collection
                if not newchar_img:
                    try:
                        newchar_img = future_newchar.result()
                        task_complete('newchar')
                    except Exception as e:
                        yield json.dumps({'type': 'error', 'message': f'Critical: Char Align Failed. ({str(e)})'}) + '\n'
                        return
                
                if future_grok and not grok_plan:
                    try:
                        grok_plan = future_grok.result()
                        task_complete('grok')
                    except:
                        pass
                
                yield yield_status()
            
            # --- Fallback if Grok failed ---
            if not grok_plan or 'panels' not in grok_plan:
                if not grok_plan:
                    grok_plan = {'story_text': '', 'body_types_needed': ['half_body'], 'panels': []}
            
            body_types_needed = grok_plan.get('body_types_needed', ['half_body']) if grok_plan else ['half_body']
            final_panels_plan = grok_plan.get('panels', []) if grok_plan else []
            story_text = grok_plan.get('story_text', '') if grok_plan else ''
            
            if not body_types_needed:
                body_types_needed = ['half_body']

            # --- Phase 2: Generate Turnaround Sheets ---
            yield json.dumps({'type': 'log', 'message': f'Phase 2: Generating {len(body_types_needed)} turnaround sheet(s): {body_types_needed}', 'level': 'info'}) + '\n'
            
            elements_str = ', '.join(design_elements) if design_elements else 'accessories'
            source_img = newchar_img if newchar_img else base_image_b64
            
            with ThreadPoolExecutor(max_workers=2) as executor:
                turnaround_futures = {}
                
                for body_type in body_types_needed:
                    task_key = f'turnaround_{body_type}'
                    yield task_start(task_key, f'Turnaround ({body_type})', 'gemini-3-pro')
                    
                    # 3-panel turnaround prompt
                    turnaround_prompt = f"Character turnaround sheet: same girl with {elements_str} shown from 3 angles arranged left to right - front view, side view, back view. {body_type.replace('_', ' ')} framing. White background, consistent lighting, same pose, same outfit."
                    
                    f = executor.submit(generate_single_image_with_gemini, turnaround_prompt, source_img, None, "16:9", "2K")
                    turnaround_futures[f] = body_type
                
                # Wait for turnarounds
                processed_turnarounds = set()
                while not all(f.done() for f in turnaround_futures):
                    for f, body_type in turnaround_futures.items():
                        if f.done() and body_type not in processed_turnarounds:
                            processed_turnarounds.add(body_type)
                            task_key = f'turnaround_{body_type}'
                            try:
                                img = f.result()
                                turnaround_images[body_type] = img
                                task_complete(task_key)
                                yield json.dumps({'type': 'image_result', 'view': f'turnaround_{body_type}', 'image': img}) + '\n'
                            except Exception as e:
                                task_failed(task_key)
                                print(f"Turnaround {body_type} failed: {e}")
                    yield yield_status()
                    time.sleep(1.5)
                
                # Final collection
                for f, body_type in turnaround_futures.items():
                    if body_type not in turnaround_images:
                        try:
                            img = f.result()
                            turnaround_images[body_type] = img
                            task_complete(f'turnaround_{body_type}')
                        except:
                            task_failed(f'turnaround_{body_type}')
                
                yield yield_status()

            # Create session for Generate Again functionality
            session_cache.create_session(
                reference_images=[newchar_img] + list(turnaround_images.values()),
                design_prompt=design_prompt,
                keywords=keywords,
                panel_count=panel_count,
                view_assignments=[{'body_type': f.get('body_type', 'half_body'), 'facing': f.get('facing', 'front'), 'panel_number': f['panel_number']} for f in final_panels_plan],
                session_id=session_id
            )
            session_cache.update_session_metadata(session_id, {
                'newchar_image': newchar_img,
                'turnaround_images': turnaround_images,
                'panel_plans': final_panels_plan,
                'template': template,
                'design_elements': design_elements,
                'story_blocks': story_blocks
            })

            # --- Phase 3: Dual Composite (Controlled + Story) ---
            yield json.dumps({'type': 'log', 'message': 'Phase 3: Composing Final Storyboards (2 versions)...', 'level': 'info'}) + '\n'
            
            aspect_ratio = "16:9"
            elements_str = ', '.join(design_elements) if design_elements else 'festive accessories'
            
            # Build reference images dict from turnaround sheets
            reference_images = {'newchar': newchar_img}
            reference_images.update(turnaround_images)
            
            # --- Prompt A: Controlled (with body_type, facing hints) ---
            controlled_scenes = ""
            for i, panel_plan in enumerate(final_panels_plan):
                body_type = panel_plan.get('body_type', 'half_body')
                facing = panel_plan.get('facing', 'front')
                scene = panel_plan.get('scene', story_blocks[i]['story'] if i < len(story_blocks) else 'A festive scene.')
                controlled_scenes += f"Panel {i+1}: {scene} ({body_type.replace('_', ' ')}, {facing})\n"
            
            controlled_prompt = f"Generate a {panel_count}-panel photorealistic Lunar New Year scene layout. Keep the same girl with {elements_str} consistent across all panels. Warm festive lighting. Scenes:\n{controlled_scenes}"
            
            # --- Prompt B: Story-driven (just the story, let Gemini decide) ---
            story_scenes = ""
            for i, sb in enumerate(story_blocks[:panel_count]):
                story_scenes += f"{i+1}. {sb['icon']} {sb['story']}\n"
            
            story_prompt = f"Generate a {panel_count}-panel photorealistic Lunar New Year scene layout showing a girl's celebration. Keep the same girl with {elements_str} consistent across all panels.\nPanels:\n{story_scenes}\nWarm festive lighting. Each panel tells part of the story."
            
            # Start both tasks
            yield task_start('composite_controlled', 'Composite (Controlled)', 'gemini-3-pro')
            yield task_start('composite_story', 'Composite (Story)', 'gemini-3-pro')
            
            controlled_image = None
            story_image = None
            controlled_done = False
            story_done = False
            
            with ThreadPoolExecutor(max_workers=2) as executor:
                future_controlled = executor.submit(generate_single_image_with_gemini, controlled_prompt, None, reference_images, aspect_ratio, "2K")
                future_story = executor.submit(generate_single_image_with_gemini, story_prompt, None, reference_images, aspect_ratio, "2K")
                
                waited = 0
                while not future_controlled.done() or not future_story.done():
                    # Check controlled (only once)
                    if future_controlled.done() and not controlled_done:
                        controlled_done = True
                        try:
                            controlled_image = future_controlled.result()
                            task_complete('composite_controlled')
                            yield json.dumps({'type': 'image_result', 'view': 'controlled', 'image': controlled_image}) + '\n'
                        except Exception as e:
                            task_failed('composite_controlled')
                            print(f"Controlled composite failed: {e}")
                    
                    # Check story (only once)
                    if future_story.done() and not story_done:
                        story_done = True
                        try:
                            story_image = future_story.result()
                            task_complete('composite_story')
                            yield json.dumps({'type': 'image_result', 'view': 'story', 'image': story_image}) + '\n'
                        except Exception as e:
                            task_failed('composite_story')
                            print(f"Story composite failed: {e}")
                    
                    yield yield_status()
                    time.sleep(2)
                    waited += 2
                
                # Final collection
                if controlled_image is None:
                    try:
                        controlled_image = future_controlled.result()
                        task_complete('composite_controlled')
                    except Exception as e:
                        task_failed('composite_controlled')
                
                if story_image is None:
                    try:
                        story_image = future_story.result()
                        task_complete('composite_story')
                    except Exception as e:
                        task_failed('composite_story')
                
                yield yield_status()

            # --- Final Result ---
            result_data = {
                'success': True,
                'sessionId': session_id,
                'storyboardControlled': controlled_image,
                'storyboardStory': story_image,
                'panelCount': panel_count,
                'storyBlocks': story_blocks,
                'storyText': story_text,
                'controlledPrompt': controlled_prompt,
                'storyPrompt': story_prompt,
                'template': {'id': template['template_id'], 'name': template['name'], 'theme': template['theme']},
                'grokAnalysis': grok_plan,
                'turnaroundImages': turnaround_images
            }
            
            yield json.dumps({'type': 'result', 'data': result_data}) + '\n'
            yield json.dumps({'type': 'log', 'message': 'Generation Complete!', 'level': 'success'}) + '\n'

        except Exception as e:
            print(f"Stream Error: {e}")
            yield json.dumps({'type': 'error', 'message': str(e)}) + '\n'

    return Response(stream_with_context(generate_stream()), mimetype='application/x-ndjson')


@app.route('/generate-again', methods=['POST'])
@require_auth
def generate_again():
    """
    Regenerate storyboard using cached reference images.
    Supports mode: 'both', 'controlled', 'story'
    """
    
    if not GEMINI_API_KEY:
        return jsonify({'error': 'GEMINI_API_KEY not configured'}), 500
    
    try:
        data = request.json
        session_id = data.get('sessionId')
        mode = data.get('mode', 'both')  # 'both', 'controlled', 'story'
        
        if not session_id:
            return jsonify({'error': 'No sessionId provided'}), 400
        
        if mode not in ['both', 'controlled', 'story']:
            return jsonify({'error': 'Invalid mode. Use: both, controlled, story'}), 400
        
        # Retrieve cached session
        session = session_cache.get_session(session_id)
        if session is None:
            return jsonify({'error': 'Session expired or not found. Please start over.'}), 404
        
        # Get cached data
        metadata = session.get('metadata', {})
        newchar_img = metadata.get('newchar_image')
        turnaround_images = metadata.get('turnaround_images', {})
        panel_plans = metadata.get('panel_plans', [])
        design_elements = metadata.get('design_elements', [])
        story_blocks = metadata.get('story_blocks', [])
        panel_count = session.get('panel_count', len(story_blocks))
        
        if not newchar_img:
            return jsonify({'error': 'Session missing character image. Please start over.'}), 400
        
        # Build reference images
        reference_images = {'newchar': newchar_img}
        reference_images.update(turnaround_images)
        
        elements_str = ', '.join(design_elements) if design_elements else 'festive accessories'
        aspect_ratio = "16:9"
        
        results = {}
        
        with ThreadPoolExecutor(max_workers=2) as executor:
            futures = {}
            
            # Controlled prompt
            if mode in ['both', 'controlled']:
                controlled_scenes = ""
                for i, panel_plan in enumerate(panel_plans):
                    body_type = panel_plan.get('body_type', 'half_body')
                    facing = panel_plan.get('facing', 'front')
                    scene = panel_plan.get('scene', story_blocks[i]['story'] if i < len(story_blocks) else 'A festive scene.')
                    controlled_scenes += f"Panel {i+1}: {scene} ({body_type.replace('_', ' ')}, {facing})\n"
                
                controlled_prompt = f"Make a {panel_count} panel Lunar New Year storyboard in warm, festive style. Keep child with {elements_str} consistent across all panels. Scenes:\n{controlled_scenes}"
                futures['controlled'] = executor.submit(generate_single_image_with_gemini, controlled_prompt, None, reference_images, aspect_ratio, "2K")
            
            # Story prompt
            if mode in ['both', 'story']:
                story_scenes = ""
                for i, sb in enumerate(story_blocks[:panel_count]):
                    story_scenes += f"{i+1}. {sb['icon']} {sb['story']}\n"
                
                story_prompt = f"Create a {panel_count} panel Lunar New Year storyboard showing a girl's celebration. Keep child with {elements_str} consistent across all panels.\nPanels:\n{story_scenes}\nWarm, festive style. Each panel tells part of the story."
                futures['story'] = executor.submit(generate_single_image_with_gemini, story_prompt, None, reference_images, aspect_ratio, "2K")
            
            # Collect results
            for key, future in futures.items():
                try:
                    results[key] = future.result(timeout=120)
                except Exception as e:
                    print(f"Regenerate {key} failed: {e}")
                    results[key] = None
        
        return jsonify({
            'success': True,
            'sessionId': session_id,
            'mode': mode,
            'storyboardControlled': results.get('controlled'),
            'storyboardStory': results.get('story'),
            'panelCount': panel_count,
            'regenerated': True
        })
        
    except Exception as e:
        return jsonify({'error': str(e), 'type': type(e).__name__}), 500


if __name__ == '__main__':
    # Local development
    port = int(os.environ.get('PORT', 8080))
    print("=" * 50)
    print("🚀 Storyboard Generator API - Local Development")
    print("=" * 50)
    print(f"\n🌐 Running on: http://localhost:{port}")
    print("\n📋 Endpoints:")
    print("   GET  /health              - Health check")
    print("   GET  /keywords/random     - Get random keywords")
    print("   POST /generate-storyboard - Generate full storyboard (Stage 1+2)")
    print("   POST /generate-again      - Regenerate with cached refs (Stage 2)")
    print("   POST /generate-image      - Generate single image")
    if STRIPE_CREDITS_AVAILABLE:
        print("\n💳 Credit Endpoints:")
        print("   GET  /credits/status      - Get user credit balance")
        print("   GET  /credits/packs       - Get available credit packs")
        print("   POST /credits/checkout    - Create Stripe checkout session")
        print("   POST /credits/use         - Use 1 credit for generation")
        print("   POST /credits/refund      - Refund credit on failure")
        print("   POST /webhook             - Stripe webhook handler")
    print("\n💡 Press Ctrl+C to stop\n")
    app.run(debug=True, host='0.0.0.0', port=port, threaded=True)

