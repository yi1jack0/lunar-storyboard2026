"""
Keywords routes.
"""

import random
from flask import Blueprint, request, jsonify
from keywords import KEYWORDS, get_keyword, get_keyword_summary, get_all_keyword_ids

keywords_bp = Blueprint('keywords', __name__)


@keywords_bp.route('/keywords/random')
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


@keywords_bp.route('/keywords/<keyword_id>')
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
