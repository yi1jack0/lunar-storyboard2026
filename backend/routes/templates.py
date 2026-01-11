"""
Templates routes.
"""

from flask import Blueprint, jsonify
from story_templates import get_template, get_all_templates

templates_bp = Blueprint('templates', __name__)


@templates_bp.route('/templates')
def list_templates():
    """Get list of all story templates."""
    return jsonify({'templates': get_all_templates()})


@templates_bp.route('/templates/<int:template_id>')
def get_template_details(template_id):
    """Get a single template by ID."""
    template = get_template(template_id)
    if template is None:
        return jsonify({'error': f'Template {template_id} not found'}), 404
    return jsonify(template)
