"""
Generation routes - Image analysis, generation, and storyboard creation.
"""

import os
import json
import time
import requests
from concurrent.futures import ThreadPoolExecutor
from functools import wraps

from flask import Blueprint, request, jsonify, Response, stream_with_context, g
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests

from story_templates import get_template, get_random_template
import session_cache
from services.grok_service import analyze_story_with_grok
from services.gemini_service import generate_single_image_with_gemini, load_base_character_image
from services.storyboard import get_design_elements_for_keywords, get_story_blocks_for_keywords
from stripe_credits import require_credits, deduct_credit_internal, refund_credit_internal

generation_bp = Blueprint('generation', __name__)

# Configuration
GROK_API_KEY = os.environ.get('GROK_API_KEY')
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
GROK_API_URL = "https://api.x.ai/v1/chat/completions"
GROK_VISION_MODEL = "grok-4-1-fast-reasoning"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image-preview:generateContent"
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
            idinfo = id_token.verify_oauth2_token(token, google_requests.Request(), GOOGLE_CLIENT_ID)
            g.user_info = idinfo
        except ValueError as e:
            return jsonify({'error': f'Invalid token: {str(e)}'}), 401
        except Exception as e:
            return jsonify({'error': 'Authentication failed'}), 401
            
        return f(*args, **kwargs)
    return decorated


@generation_bp.route('/analyze', methods=['POST'])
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


@generation_bp.route('/generate-image', methods=['POST'])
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


@generation_bp.route('/test', methods=['GET'])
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


@generation_bp.route('/generate-story', methods=['POST'])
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
            "model": GROK_VISION_MODEL if GROK_VISION_MODEL else "grok-4-1-fast-reasoning",
            "stream": False,
            "temperature": 0.7
        }
        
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


@generation_bp.route('/generate-storyboard', methods=['POST'])
@require_credits(amount=1)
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

    # Capture user info for credit operations inside stream
    user_id = g.user['id']
    credit_amount = g.credit_amount

    def generate_stream():
        credit_deducted = False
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

            # --- Deduct credit now that validation passed ---
            deduct_credit_internal(user_id, credit_amount)
            credit_deducted = True
            yield json.dumps({'type': 'log', 'message': 'Credit deducted', 'level': 'info'}) + '\n'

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

            newchar_prompt = f"{design_prompt}, Studio lighting, 3D render style, white background."

            # --- Event-Driven Task Tracker ---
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
                
                # Final collection - ensure newchar image is yielded
                if not newchar_img:
                    try:
                        newchar_img = future_newchar.result()
                        task_complete('newchar')
                        # Yield the image result that was missed in the loop
                        if newchar_img:
                            yield json.dumps({'type': 'image_result', 'view': 'newchar', 'image': newchar_img}) + '\n'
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
                    grok_plan = {'story_text': '', 'panels': []}

            final_panels_plan = grok_plan.get('panels', []) if grok_plan else []
            story_text = grok_plan.get('story_text', '') if grok_plan else ''

            # --- Phase 2: sibeh (Side+Back) + Story Composite (PARALLEL!) ---
            yield json.dumps({'type': 'log', 'message': 'Phase 2: Generating sibeh & Story composite...', 'level': 'info'}) + '\n'

            elements_str = ', '.join(design_elements) if design_elements else 'accessories'

            # Check if we need sibeh (any panel needs side or back view)
            needs_sibeh = any(
                panel.get('facing') in ['side', 'back']
                for panel in final_panels_plan
            ) if grok_plan else False

            sibeh_img = None
            story_image = None
            story_done = False

            with ThreadPoolExecutor(max_workers=2) as executor:
                # sibeh (if needed) - uses newchar_img as reference
                future_sibeh = None
                if needs_sibeh:
                    yield json.dumps({'type': 'log', 'message': 'Generating sibeh (Side+Back)...', 'level': 'info'}) + '\n'
                    yield task_start('sibeh', 'Ref (Side+Back)', 'gemini-3-pro')

                    sibeh_prompt = f"{design_prompt}. create a side by side photo of a side view and back view short from this character."
                    future_sibeh = executor.submit(
                        generate_single_image_with_gemini,
                        sibeh_prompt,
                        newchar_img,
                        None,
                        "16:9",
                        "2K"
                    )

                # === STORY starts IMMEDIATELY - no sibeh wait! ===
                yield task_start('composite_story', 'Composite (Story)', 'gemini-3-pro')

                # Build story prompt
                story_scenes = ""
                for i, sb in enumerate(story_blocks[:panel_count]):
                    story_scenes += f"{i+1}. {sb['icon']} {sb['story']}\n"

                story_prompt = f"Generate a {panel_count}-panel photorealistic Lunar New Year scene layout showing a girl's celebration. Keep the same girl with {elements_str} consistent across all panels.\nPanels:\n{story_scenes}\nWarm festive lighting. Each panel tells part of the story."

                # Story uses only NewChar as reference
                future_story = executor.submit(
                    generate_single_image_with_gemini,
                    story_prompt,
                    None,
                    {'newchar': newchar_img},
                    "16:9",
                    "2K"
                )

                # Wait for sibeh to complete (if running) while Story runs in parallel
                if future_sibeh:
                    while not future_sibeh.done():
                        # Check if Story finished first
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
                        time.sleep(1.5)

                    # sibeh complete
                    try:
                        sibeh_img = future_sibeh.result()
                        if sibeh_img:
                            task_complete('sibeh')
                            yield json.dumps({'type': 'image_result', 'view': 'sibeh', 'image': sibeh_img}) + '\n'
                        else:
                            task_failed('sibeh')
                    except Exception as e:
                        task_failed('sibeh')
                        print(f"sibeh generation failed: {e}")

                # Wait for Story if not done yet
                if not story_done:
                    while not future_story.done():
                        yield yield_status()
                        time.sleep(1.5)
                    try:
                        story_image = future_story.result()
                        task_complete('composite_story')
                        yield json.dumps({'type': 'image_result', 'view': 'story', 'image': story_image}) + '\n'
                    except Exception as e:
                        task_failed('composite_story')
                        print(f"Story composite failed: {e}")

                yield yield_status()

            # Create session for Generate Again functionality
            session_cache.create_session(
                reference_images=[newchar_img] + ([sibeh_img] if sibeh_img else []),
                design_prompt=design_prompt,
                keywords=keywords,
                panel_count=panel_count,
                view_assignments=[{'body_type': f.get('body_type', 'half_body'), 'facing': f.get('facing', 'front'), 'panel_number': f['panel_number']} for f in final_panels_plan],
                session_id=session_id
            )
            session_cache.update_session_metadata(session_id, {
                'newchar_image': newchar_img,
                'sibeh_img': sibeh_img if needs_sibeh else None,
                'panel_plans': final_panels_plan,
                'template': template,
                'design_elements': design_elements,
                'story_blocks': story_blocks,
                'needs_sibeh': needs_sibeh
            })

            # --- Phase 3: Controlled Composite (waits for sibeh) ---
            yield json.dumps({'type': 'log', 'message': 'Phase 3: Composing Controlled Storyboard...', 'level': 'info'}) + '\n'

            # Build Controlled prompt
            controlled_scenes = ""
            for i, panel_plan in enumerate(final_panels_plan):
                body_type = panel_plan.get('body_type', 'half_body')
                facing = panel_plan.get('facing', 'front')
                scene = panel_plan.get('scene', story_blocks[i]['story'] if i < len(story_blocks) else 'A festive scene.')
                controlled_scenes += f"Panel {i+1}: {scene} ({body_type.replace('_', ' ')}, {facing})\n"

            controlled_prompt = f"Generate a {panel_count}-panel photorealistic Lunar New Year scene layout. Keep the same girl with {elements_str} consistent across all panels. Warm festive lighting. Scenes:\n{controlled_scenes}"

            # Build reference images for Controlled (newchar + sibeh if available)
            controlled_refs = {'newchar': newchar_img}
            if needs_sibeh and sibeh_img:
                controlled_refs['sibeh'] = sibeh_img

            # Start Controlled (after sibeh is done)
            yield task_start('composite_controlled', 'Composite (Controlled)', 'gemini-3-pro')

            controlled_image = None

            with ThreadPoolExecutor(max_workers=1) as executor:
                future_controlled = executor.submit(
                    generate_single_image_with_gemini,
                    controlled_prompt,
                    None,
                    controlled_refs,
                    "16:9",
                    "2K"
                )

                # Wait for Controlled
                while not future_controlled.done():
                    yield yield_status()
                    time.sleep(1.5)

                try:
                    controlled_image = future_controlled.result()
                    task_complete('composite_controlled')
                    yield json.dumps({'type': 'image_result', 'view': 'controlled', 'image': controlled_image}) + '\n'
                except Exception as e:
                    task_failed('composite_controlled')
                    print(f"Controlled composite failed: {e}")

                yield yield_status()

            # --- Final Result ---
            result_data = {
                'success': True,
                'sessionId': session_id,
                'storyboardControlled': controlled_image,
                'storyboardStory': story_image,
                'sibeh': sibeh_img if needs_sibeh else None,
                'panelCount': panel_count,
                'storyBlocks': story_blocks,
                'storyText': story_text,
                'controlledPrompt': controlled_prompt,
                'storyPrompt': story_prompt,
                'template': {'id': template['template_id'], 'name': template['name'], 'theme': template['theme']},
                'grokAnalysis': grok_plan
            }

            yield json.dumps({'type': 'result', 'data': result_data}) + '\n'
            yield json.dumps({'type': 'log', 'message': 'Generation Complete!', 'level': 'success'}) + '\n'

        except Exception as e:
            print(f"Stream Error: {e}")
            # Refund credit if it was deducted before the error
            if credit_deducted:
                try:
                    refund_credit_internal(user_id)
                    yield json.dumps({'type': 'log', 'message': 'Credit refunded due to error', 'level': 'info'}) + '\n'
                except Exception as refund_error:
                    print(f"Refund Error: {refund_error}")
            yield json.dumps({'type': 'error', 'message': str(e)}) + '\n'

    return Response(stream_with_context(generate_stream()), mimetype='application/x-ndjson')


@generation_bp.route('/generate-again', methods=['POST'])
@require_credits(amount=0.5)
def generate_again():
    """
    Regenerate storyboard using cached reference images.
    Supports mode: 'both', 'controlled', 'story'
    Costs 0.5 credits (accumulates - 2 regenerations = 1 credit)
    """

    if not GEMINI_API_KEY:
        return jsonify({'error': 'GEMINI_API_KEY not configured'}), 500

    try:
        # Deduct credit at start of regeneration
        deduct_credit_internal(g.user['id'], g.credit_amount)

        data = request.json
        session_id = data.get('sessionId')
        mode = data.get('mode', 'both')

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
        sibeh_img = metadata.get('sibeh_img')
        panel_plans = metadata.get('panel_plans', [])
        design_elements = metadata.get('design_elements', [])
        story_blocks = metadata.get('story_blocks', [])
        panel_count = session.get('panel_count', len(story_blocks))

        if not newchar_img:
            return jsonify({'error': 'Session missing character image. Please start over.'}), 400

        elements_str = ', '.join(design_elements) if design_elements else 'festive accessories'
        aspect_ratio = "16:9"

        results = {}

        with ThreadPoolExecutor(max_workers=2) as executor:
            futures = {}

            # Build references for Controlled (newchar + sibeh if available)
            controlled_refs = {'newchar': newchar_img}
            if sibeh_img:
                controlled_refs['sibeh'] = sibeh_img

            # Controlled prompt
            if mode in ['both', 'controlled']:
                controlled_scenes = ""
                for i, panel_plan in enumerate(panel_plans):
                    body_type = panel_plan.get('body_type', 'half_body')
                    facing = panel_plan.get('facing', 'front')
                    scene = panel_plan.get('scene', story_blocks[i]['story'] if i < len(story_blocks) else 'A festive scene.')
                    controlled_scenes += f"Panel {i+1}: {scene} ({body_type.replace('_', ' ')}, {facing})\n"

                controlled_prompt = f"Make a {panel_count} panel Lunar New Year storyboard in warm, festive style. Keep child with {elements_str} consistent across all panels. Scenes:\n{controlled_scenes}"
                futures['controlled'] = executor.submit(generate_single_image_with_gemini, controlled_prompt, None, controlled_refs, aspect_ratio, "2K")

            # Story prompt (uses only newchar as reference)
            if mode in ['both', 'story']:
                story_scenes = ""
                for i, sb in enumerate(story_blocks[:panel_count]):
                    story_scenes += f"{i+1}. {sb['icon']} {sb['story']}\n"

                story_prompt = f"Create a {panel_count} panel Lunar New Year storyboard showing a girl's celebration. Keep child with {elements_str} consistent across all panels.\nPanels:\n{story_scenes}\nWarm, festive style. Each panel tells part of the story."
                futures['story'] = executor.submit(generate_single_image_with_gemini, story_prompt, None, {'newchar': newchar_img}, aspect_ratio, "2K")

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
