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

# Available camera views for storyboard panels
CAMERA_VIEWS = ["full_body", "half_body", "three_quarter", "face_closeup", "profile"]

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
        
        prompt = f"""Create a {panel_count}-frame children's picture book story.

Character: {character}

Scenes to use (in order):
{scenes_text}

Requirements:
- Make it HAPPY, POSITIVE, and FUNNY
- Kid-friendly language (ages 4-8)
- Each frame should be 1-2 short, simple sentences
- Add humor and joy to each scene
- Create a fun, catchy title
- The story should flow naturally from frame to frame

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


# Pydantic models for Grok AI response
if GENAI_AVAILABLE:
    class PanelPlan(BaseModel):
        panel_number: int
        view: str
        scene_description: str
        mood: str
        reason: str

    class StoryboardPlan(BaseModel):
        unique_views: list[str]
        frames: list[PanelPlan]


def analyze_story_with_grok(template_name: str, template_theme: str, story_blocks: list, panel_count: int) -> dict:
    """
    Use Grok AI to analyze story context and determine:
    1. Which unique camera views are required
    2. Detailed scene descriptions for each frame
    3. Mood and composition for each frame
    
    Args:
        template_name: Name of the selected story template
        template_theme: Theme description of the template
        story_blocks: List of {keyword, icon, story} dicts
        panel_count: Number of panels to generate
    
    Returns:
        dict with 'unique_views' list and 'panels' list with view assignments
    """
    if not GROK_API_KEY:
        print("GROK_API_KEY not configured, using fallback view selection")
        return _fallback_view_selection(story_blocks)
    
    # Build context from story blocks
    activities = "\n".join([
        f"Frame {i+1}: {sb['icon']} {sb['story']}"
        for i, sb in enumerate(story_blocks[:panel_count])
    ])
    
    prompt = f"""You are a children's storybook author and illustrator.

FIRST: Write a cohesive story (max 300 words) using SIMPLE, DIRECT English.
- Integrate ALL the following specific activities into the narrative:
{activities}
- Theme: {template_theme} / {template_name}
- Tone: Kid-friendly, happy, positive. NO violence, fighting, killing, or scary elements.

SECOND: Plan exactly {panel_count} panels that best visualize this story.
- Select the {panel_count} most visually interesting moments from the story you wrote.
- Plan the camera shots for these moments.

Available camera views:
- full_body: Shows entire character head to toe. Best for: running, jumping, dancing, walking
- half_body: Waist up view. Best for: eating, reading, cooking, hands-on activities
- three_quarter: Shows 3/4 of body. Best for: conversations, playing games
- face_closeup: Focus on face only. Best for: emotions, reactions, tasting food
- profile: Side view of character. Best for: looking in distance, thoughtful moments

TASK: Return your response as JSON with this exact structure:
{{
  "story_text": "The full story you wrote (max 300 words, simple english)",
  "unique_views": ["view1", "view2", ...],
  "panels": [
    {{
      "panel_number": 1,
      "view": "the_best_view",
      "scene_description": "Detailed visual description of this specific moment",
      "mood": "joyful excitement",
      "reason": "Why this view works for this action"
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
                    {"role": "system", "content": "You are an expert children's book illustrator who chooses camera angles that best capture the action in each scene. Always respond with valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                "model": "grok-4-1-fast-reasoning",
                "temperature": 0.3,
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
        if 'unique_views' not in plan or 'panels' not in plan:
            print("Grok response missing required fields, using fallback")
            return _fallback_view_selection(story_blocks)
        
        # Validate views are valid
        valid_views = set(CAMERA_VIEWS)
        plan['unique_views'] = [v for v in plan['unique_views'] if v in valid_views]
        
        for frame in plan['panels']:
            if frame.get('view') not in valid_views:
                frame['view'] = 'half_body'  # Safe default
        
        print(f"Grok determined {len(plan['unique_views'])} unique views: {plan['unique_views']}")
        return plan
        
    except Exception as e:
        print(f"Grok analysis failed: {e}, using fallback")
        return _fallback_view_selection(story_blocks)


def _fallback_view_selection(story_blocks: list) -> dict:
    """Fallback view selection when Grok API is unavailable."""
    # Simple rule-based fallback
    views = []
    for i, sb in enumerate(story_blocks):
        story_lower = sb.get('story', '').lower()
        
        # Basic keyword matching for view selection
        if any(word in story_lower for word in ['run', 'jump', 'dance', 'walk', 'play', 'chase']):
            view = 'full_body'
        elif any(word in story_lower for word in ['eat', 'cook', 'make', 'craft', 'read', 'hold']):
            view = 'half_body'
        elif any(word in story_lower for word in ['smile', 'laugh', 'cry', 'blow', 'taste', 'kiss']):
            view = 'face_closeup'
        elif any(word in story_lower for word in ['look', 'watch', 'gaze', 'dream']):
            view = 'profile'
        else:
            view = 'three_quarter'
        
        views.append({
            'panel_number': i + 1,
            'view': view,
            'scene_description': sb.get('story', ''),
            'mood': 'joyful',
            'reason': 'rule-based fallback'
        })
    
    unique_views = list(set(v['view'] for v in views))
    
    return {
        'unique_views': unique_views,
        'panels': views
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
    
    # Build contents array
    contents = []
    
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
    
    # Add prompt after images
    contents.append(prompt)
    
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
            
            design_prompt = f"Add elements: {', '.join(design_elements)}. Keep base char consistent."
            yield json.dumps({'type': 'log', 'message': f'Design: {", ".join(design_elements)}', 'level': 'info'}) + '\n'
            
            # --- Phase 1: Grok Analysis + Speculative Parallel Generation ---
            yield json.dumps({'type': 'log', 'message': 'Phase 1: Analyzing Story & Speculative Generation...', 'level': 'info'}) + '\n'
            
            grok_plan = None
            newchar_img = None
            
            speculative_views = ['three_quarter', 'profile', 'back']
            reference_images_by_view = {} 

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
                
                # --- Wait for NewChar (while monitoring Grok) ---
                newchar_done = False
                completed_futures = set()
                newchar_img = None
                
                while not newchar_done:
                    if future_newchar.done():
                        newchar_done = True
                        try:
                            newchar_img = future_newchar.result()
                            if newchar_img:
                                reference_images_by_view['front'] = newchar_img
                                yield json.dumps({'type': 'image_result', 'view': 'front', 'image': newchar_img}) + '\n'
                            task_complete('newchar')
                        except Exception as e:
                            print(f"NewChar failed: {e}")
                            task_failed('newchar')
                            yield json.dumps({'type': 'error', 'message': f'Critical: Char Align Failed. Stopping. ({str(e)})'}) + '\n'
                            return
                        completed_futures.add(future_newchar)
                    
                    if future_grok and future_grok.done() and future_grok not in completed_futures:
                        completed_futures.add(future_grok)
                        try:
                            grok_plan = future_grok.result()
                            task_complete('grok')
                        except Exception as e:
                            task_failed('grok')
                            
                    if not newchar_done:
                        yield yield_status()
                        time.sleep(2.0)

                # 3. Speculative (Launch using NewChar result)
                # Use newchar_img if available, else fallback to base_image_b64
                source_img = newchar_img if newchar_img else base_image_b64
                spec_futures = {}
                
                for view in speculative_views:
                    task_key = f'spec_{view}'
                    yield task_start(task_key, f'Ref View ({view})', 'gemini-3-pro')
                    
                    p = f"Character reference sheet, {view} view. {design_prompt}"
                    f = executor.submit(generate_single_image_with_gemini, p, source_img, None, "1:1")
                    spec_futures[f] = view

                # Watch remaining futures (Speculative + Grok if not done)
                future_map = {}
                if future_grok: future_map[future_grok] = 'grok'
                for f, v in spec_futures.items():
                    future_map[f] = f'spec_{v}'

                futures_to_watch = list(future_map.keys())
                
                while not all(f.done() for f in futures_to_watch):
                    for f in futures_to_watch:
                        if f.done() and f not in completed_futures:
                            completed_futures.add(f)
                            key = future_map[f]
                            try: 
                                img = f.result()
                                view = spec_futures[f]
                                yield json.dumps({'type': 'image_result', 'view': view, 'image': img}) + '\n'
                                task_complete(key)
                            except Exception as e:
                                task_failed(key)
                    yield yield_status()
                    time.sleep(2.0) 
                
                # Final Cleanup
                for f in futures_to_watch:
                    if f not in completed_futures:
                        key = future_map[f]
                        try: 
                            f.result()
                            task_complete(key)
                        except:
                            task_failed(key)
                yield yield_status()

                # Collect Results
                if future_grok and not grok_plan:
                     try: grok_plan = future_grok.result()
                     except: pass
                
                for f, view in spec_futures.items():
                    if f.done():
                        try:
                            img = f.result()
                            reference_images_by_view[view] = img
                        except: pass
            
            # ... Fallback logic ...
            if not grok_plan or 'unique_views' not in grok_plan:
                 if not grok_plan:
                     grok_plan = {'story_text': '', 'unique_views': ['three_quarter'], 'panels': []}
            
            required_views = grok_plan.get('unique_views', []) if grok_plan else []
            final_panels_plan = grok_plan.get('panels', []) if grok_plan else []
            story_text = grok_plan.get('story_text', '') if grok_plan else ''
            
            if not required_views: required_views = ['three_quarter']

            # --- Phase 2: Missing Views ---
            # User Request: Skip explicit generation for 'full_body', 'half_body', and 'face_closeup'
            ignored_deltas = ['full_body', 'half_body', 'face_closeup']
            missing_views = [v for v in required_views if v not in reference_images_by_view and v not in ignored_deltas]
            
            if missing_views:
                yield json.dumps({'type': 'log', 'message': f'Phase 2: Generating {len(missing_views)} Delta Views', 'level': 'info'}) + '\n'
                
                # Add Phase 2 tasks to tracker
                phase2_futures = {}
                with ThreadPoolExecutor(max_workers=3) as executor:
                    for view in missing_views:
                        task_key = f'delta_{view}'
                        # Launch & Announce
                        yield task_start(task_key, f'Delta View ({view})', 'gemini-3-pro')
                        
                        p = f"Character reference sheet, {view} view. {design_prompt}"
                        ref_img = newchar_img if newchar_img else base_image_b64
                        f = executor.submit(generate_single_image_with_gemini, p, ref_img, None, "1:1")
                        phase2_futures[f] = task_key
                    
                    while not all(f.done() for f in phase2_futures):
                        for f, key in phase2_futures.items():
                             if f.done():
                                try: 
                                    f.result()
                                    # Delta image result is handled in the final cleanup loop below, 
                                    # but we should ideally yield it here for speed.
                                    # However, the structure below uses zip() to map back.
                                    # Let's adjust the structure slightly to yield here.
                                    img = f.result()
                                    view = phase2_futures[f].replace('delta_', '')
                                    yield json.dumps({'type': 'image_result', 'view': view, 'image': img}) + '\n'
                                    task_complete(key)
                                except:
                                    task_failed(key)
                        yield yield_status()
                        time.sleep(2.0)
                    
                    for f, view in zip(phase2_futures.keys(), missing_views):
                        try:
                            img = f.result()
                            reference_images_by_view[view] = img
                            task_complete(phase2_futures[f])
                        except:
                            task_failed(phase2_futures[f])
                    yield yield_status()
            
            else:
                 yield json.dumps({'type': 'log', 'message': 'Phase 2 Skipped (All views ready!)', 'level': 'success'}) + '\n'

            # ... Session Creation ... (No change needed)

            # Create session for Generate Again functionality
            session_cache.create_session(
                reference_images=list(reference_images_by_view.values()),
                design_prompt=design_prompt,
                keywords=keywords,
                panel_count=panel_count,
                view_assignments=[{'view': f['view'], 'panel_number': f['panel_number']} for f in final_panels_plan],
                session_id=session_id
            )
            session_cache.update_session_metadata(session_id, {
                'reference_images_by_view': reference_images_by_view,
                'panel_plans': final_panels_plan,
                'template': template
            })

            # --- Phase 3: Composite (Gemini) ---
            yield json.dumps({'type': 'log', 'message': 'Phase 3: Composing Final Storyboard...', 'level': 'info'}) + '\n'
            
            # Start Composite Task
            yield task_start('composite', 'Final Composite', 'gemini-3-pro')

            aspect_ratio = "16:9"
            
            scenes_prompt = ""
            for i, panel_plan in enumerate(final_panels_plan):
                view_type = panel_plan.get('view', 'three_quarter')
                scene_description = panel_plan.get('scene_description', story_blocks[i]['story'] if i < len(story_blocks) else 'A festive scene.')
                mood = panel_plan.get('mood', 'joyful')
                scenes_prompt += f"Panel {i+1} ({view_type}): {scene_description} (Mood: {mood})\n"

            composite_prompt = f"""Generate a {panel_count} panel photo sequence.
 
Story Context:
{story_text}

Content for each panel:
{scenes_prompt}

STYLE REQUIREMENTS:
- Realistic photography
- Clean lines, smooth surfaces, and idealized forms
- Warm, soft lighting with gentle shadows
- Rich, vibrant colors with Lunar New Year festive atmosphere

Character Consistency:
Use the provided reference images. The character appearance, clothing, and accessories in ALL panels MUST exactly match the reference images."""

            with ThreadPoolExecutor(max_workers=1) as executor:
                future_final = executor.submit(generate_single_image_with_gemini, composite_prompt, None, reference_images_by_view, aspect_ratio, "2K")
                
                waited = 0
                while not future_final.done():
                    yield json.dumps({'type': 'log', 'message': f'Rendering final image... ({waited}s)', 'level': 'debug'}) + '\n'
                    time.sleep(2) # Final render is slow, 2s is fine
                    waited += 2
                
                final_image_b64 = future_final.result()
                task_complete('composite')
                yield yield_status()

            # --- Final Result ---
            result_data = {
                'success': True,
                'sessionId': session_id,
                'storyboardImage': final_image_b64,
                'panelCount': panel_count,
                'storyBlocks': story_blocks,
                'storyText': story_text,
                'template': {'id': template['template_id'], 'name': template['name'], 'theme': template['theme']},
                'grokAnalysis': grok_plan,
                'referenceImages': reference_images_by_view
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
    Regenerate storyboard using cached Stage 1 reference images.
    Only runs Stage 2 with new random story blocks.
    """
    
    if not GEMINI_API_KEY:
        return jsonify({'error': 'GEMINI_API_KEY not configured'}), 500
    
    try:
        data = request.json
        session_id = data.get('sessionId')
        
        if not session_id:
            return jsonify({'error': 'No sessionId provided'}), 400
        
        # Retrieve cached session
        session = session_cache.get_session(session_id)
        if session is None:
            return jsonify({'error': 'Session expired or not found. Please start over.'}), 404
        
        # Get new story blocks with new random seed
        new_seed = random.randint(100000, 999999)
        story_blocks = get_story_blocks_for_keywords(session['keywords'], new_seed)[:session['panel_count']]
        
        # Stage 2 only: Generate final storyboard images with cached references
        storyboard_images = []
        reference_images = session['reference_images']
        
        for i, story_block in enumerate(story_blocks):
            ref_image_b64 = reference_images[i] if i < len(reference_images) else reference_images[0]
            
            scene_prompt = f"""Generate this scene with the character from the reference image.
Keep all character details exactly as shown including face, clothing, and accessories.

Scene: {story_block['icon']} {story_block['story']}

Setting: Lunar New Year celebration, vibrant colors, festive atmosphere.
Quality: 4K cinematic photography, detailed environment, warm lighting.
Preserve character appearance exactly from reference image."""

            try:
                final_image = generate_single_image_with_gemini(scene_prompt, ref_image_b64)
                storyboard_images.append({
                    'panel': i + 1,
                    'image': final_image,
                    'mimeType': 'image/png',
                    'scene': f"{story_block['icon']} {story_block['story']}",
                    'keyword': story_block['keyword']
                })
            except Exception as e:
                print(f"Storyboard image {i+1} failed: {e}")
                storyboard_images.append({
                    'panel': i + 1,
                    'image': None,
                    'error': str(e),
                    'scene': f"{story_block['icon']} {story_block['story']}",
                    'keyword': story_block['keyword']
                })
        
        return jsonify({
            'success': True,
            'sessionId': session_id,
            'storyboardImages': storyboard_images,
            'panelCount': session['panel_count'],
            'storyBlocks': story_blocks,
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
    print("\n💡 Press Ctrl+C to stop\n")
    app.run(debug=True, host='0.0.0.0', port=port, threaded=True)

