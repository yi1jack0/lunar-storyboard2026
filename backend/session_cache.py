"""
Session Cache for Storyboard Generator
In-memory cache for Stage 1 reference images to enable fast "Generate Again"
"""

import time
import uuid
from typing import Dict, Any, Optional

# TTL for cached sessions (30 minutes)
SESSION_TTL_SECONDS = 30 * 60

# In-memory cache
_sessions: Dict[str, Dict[str, Any]] = {}


def generate_session_id() -> str:
    """Generate a unique session ID (8 characters from UUID)."""
    return str(uuid.uuid4())[:8]


def create_session(
    reference_images: list,
    design_prompt: str,
    keywords: dict,
    panel_count: int,
    view_assignments: list,
    session_id: str = None
) -> str:
    """
    Create a new session with Stage 1 results.
    
    Args:
        reference_images: List of base64-encoded reference images
        design_prompt: The design modification prompt used
        keywords: Dict of keyword_id -> click_count
        panel_count: Number of panels
        view_assignments: List of camera view assignments per frame
        session_id: Optional pre-generated session ID
    
    Returns:
        session_id: Unique session identifier
    """
    if session_id is None:
        session_id = generate_session_id()
    
    _sessions[session_id] = {
        'reference_images': reference_images,
        'design_prompt': design_prompt,
        'keywords': keywords,
        'panel_count': panel_count,
        'view_assignments': view_assignments,
        'created_at': time.time()
    }
    
    # Cleanup old sessions
    _cleanup_expired()
    
    return session_id


def get_session(session_id: str) -> Optional[Dict[str, Any]]:
    """
    Retrieve a session by ID.
    
    Returns:
        Session data or None if not found/expired
    """
    session = _sessions.get(session_id)
    
    if session is None:
        return None
    
    # Check if expired
    if time.time() - session['created_at'] > SESSION_TTL_SECONDS:
        del _sessions[session_id]
        return None
    
    return session


def delete_session(session_id: str) -> bool:
    """Delete a session by ID."""
    if session_id in _sessions:
        del _sessions[session_id]
        return True
    return False


def update_session_metadata(session_id: str, metadata: Dict[str, Any]) -> bool:
    """
    Update session with additional metadata (e.g., Grok analysis results).
    
    Args:
        session_id: Session identifier
        metadata: Dict of additional data to store
    
    Returns:
        True if session exists and updated, False otherwise
    """
    session = _sessions.get(session_id)
    if session is None:
        return False
    
    session['metadata'] = metadata
    return True


def _cleanup_expired():
    """Remove all expired sessions."""
    current_time = time.time()
    expired = [
        sid for sid, data in _sessions.items()
        if current_time - data['created_at'] > SESSION_TTL_SECONDS
    ]
    for sid in expired:
        del _sessions[sid]
