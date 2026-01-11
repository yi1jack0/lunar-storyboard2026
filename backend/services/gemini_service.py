"""
Gemini AI Service - Image generation.
"""

import os
import base64
import io
from pathlib import Path

# Configuration
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
BASE_CHARACTER_PATH = Path(__file__).parent.parent / "base_character.jpg"

# Gemini SDK availability
try:
    from google import genai
    from google.genai import types
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False
    print("Warning: google-genai not installed. Image generation disabled.")


def load_base_character_image() -> str:
    """Load and return base character image as base64."""
    if not BASE_CHARACTER_PATH.exists():
        raise FileNotFoundError(f"Base character image not found at {BASE_CHARACTER_PATH}")
    
    with open(BASE_CHARACTER_PATH, 'rb') as f:
        return base64.b64encode(f.read()).decode('utf-8')


def generate_single_image_with_gemini(
    prompt: str, 
    reference_image_b64: str = None, 
    reference_images: dict = None, 
    aspect_ratio: str = "1:1", 
    resolution: str = "2K"
) -> str:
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
    
    if not GEMINI_API_KEY:
        raise Exception("GEMINI_API_KEY not configured")
    
    client = genai.Client(api_key=GEMINI_API_KEY)
    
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
