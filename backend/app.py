"""
Character Generator API - Cloud Run Backend
Flask API for character analysis (Grok Vision) and image generation (Gemini)

REFACTORED: This file now serves as the main entry point, importing
modular blueprints from routes/ and services from services/.
"""

import os
from flask import Flask
from flask_cors import CORS

# Import blueprints
from routes.health import health_bp
from routes.keywords import keywords_bp
from routes.templates import templates_bp
from routes.generation import generation_bp

# Import Stripe Credits Blueprint (optional)
try:
    from stripe_credits import credits_bp
    STRIPE_CREDITS_AVAILABLE = True
except ImportError:
    STRIPE_CREDITS_AVAILABLE = False
    print("Warning: stripe_credits module not available. Credit system disabled.")

# Import Geo-restriction middleware (optional)
try:
    from middleware.geo_restrict import geo_restrict_middleware
    GEO_RESTRICT_AVAILABLE = True
except ImportError:
    GEO_RESTRICT_AVAILABLE = False
    print("Warning: geo_restrict module not available. Geo-restriction disabled.")

# Create Flask app
app = Flask(__name__)

# Configure CORS - allow all origins for now (can restrict later)
CORS(app, resources={
    r"/*": {
        "origins": "*",
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization", "X-Admin-Secret"]
    }
})

# Apply geo-restriction middleware (only if enabled via environment variable)
if GEO_RESTRICT_AVAILABLE:
    @app.before_request
    def check_geo_restriction():
        return geo_restrict_middleware()

# Register Blueprints
app.register_blueprint(health_bp)
app.register_blueprint(keywords_bp)
app.register_blueprint(templates_bp)
app.register_blueprint(generation_bp)

# Register Stripe Credits Blueprint (optional)
if STRIPE_CREDITS_AVAILABLE:
    app.register_blueprint(credits_bp)
    print("✅ Stripe Credits module loaded")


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
