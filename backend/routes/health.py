"""
Health check routes.
"""

from flask import Blueprint, jsonify

health_bp = Blueprint('health', __name__)


@health_bp.route('/health')
def health():
    """Health check endpoint for Cloud Run."""
    return jsonify({'status': 'healthy', 'service': 'character-generator-api'}), 200


@health_bp.route('/')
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
