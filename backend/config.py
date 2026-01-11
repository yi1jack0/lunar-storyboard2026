"""
Configuration module for the Storyboard Generator API.
Centralizes all environment variables and constants.
"""

import os
from pathlib import Path

# ===========================================
# API KEYS (loaded from environment)
# ===========================================
GROK_API_KEY = os.environ.get('GROK_API_KEY')
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

# ===========================================
# API URLS
# ===========================================
GROK_API_URL = "https://api.x.ai/v1/chat/completions"
GROK_VISION_MODEL = "grok-4-1-fast-reasoning"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image-preview:generateContent"

# ===========================================
# GOOGLE AUTH
# ===========================================
GOOGLE_CLIENT_ID = os.environ.get(
    'GOOGLE_CLIENT_ID',
    "564440783008-38upbdbim2lv4ipq6la18mq0bfnotlg2.apps.googleusercontent.com"
)

# ===========================================
# FILE PATHS
# ===========================================
BASE_DIR = Path(__file__).parent
BASE_CHARACTER_PATH = BASE_DIR / "base_character.jpg"

# ===========================================
# GENERATION SETTINGS
# ===========================================
MIN_PANELS = 2
MAX_PANELS = 6
DEFAULT_ASPECT_RATIO = "16:9"
DEFAULT_RESOLUTION = "2K"

# ===========================================
# FEATURE FLAGS
# ===========================================
# Check if google-genai SDK is available
try:
    from google import genai
    from google.genai import types
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False

# Check if Stripe credits module is available
try:
    from stripe_credits import credits_bp
    STRIPE_CREDITS_AVAILABLE = True
except ImportError:
    STRIPE_CREDITS_AVAILABLE = False
    credits_bp = None
