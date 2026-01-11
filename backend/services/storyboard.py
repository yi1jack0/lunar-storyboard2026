"""
Storyboard Service - Design elements and story blocks management.
"""

import random
from keywords import KEYWORDS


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
