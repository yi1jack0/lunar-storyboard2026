# Routes package
"""
Flask Blueprints for the Storyboard Generator API.
"""

from routes.health import health_bp
from routes.keywords import keywords_bp
from routes.templates import templates_bp
from routes.generation import generation_bp

__all__ = [
    'health_bp',
    'keywords_bp',
    'templates_bp',
    'generation_bp',
]
