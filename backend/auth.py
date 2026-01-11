"""
Authentication module for the Storyboard Generator API.
Provides decorators and utilities for Google OAuth verification.
"""

from functools import wraps
from flask import request, jsonify, g
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests

from config import GOOGLE_CLIENT_ID


def require_auth(f):
    """
    Decorator that requires a valid Google OAuth token.
    Sets request.user_info with the decoded token info on success.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'error': 'Missing or invalid Authorization header'}), 401
        
        token = auth_header.split(' ')[1]
        try:
            # Verify token with Google
            idinfo = id_token.verify_oauth2_token(
                token, 
                google_requests.Request(), 
                GOOGLE_CLIENT_ID
            )
            
            # Store user info in Flask's g object for access in route
            g.user_info = idinfo
            
        except ValueError as e:
            return jsonify({'error': f'Invalid token: {str(e)}'}), 401
        except Exception as e:
            return jsonify({'error': 'Authentication failed'}), 401
            
        return f(*args, **kwargs)
    return decorated


def get_current_user():
    """
    Get the current authenticated user info.
    Must be called within a request context after @require_auth.
    
    Returns:
        dict: User info from Google token, or None if not authenticated
    """
    return getattr(g, 'user_info', None)


def verify_token(token: str) -> dict:
    """
    Verify a Google OAuth token and return user info.
    
    Args:
        token: The JWT token string
        
    Returns:
        dict: Decoded token payload with user info
        
    Raises:
        ValueError: If token is invalid
    """
    return id_token.verify_oauth2_token(
        token,
        google_requests.Request(),
        GOOGLE_CLIENT_ID
    )
