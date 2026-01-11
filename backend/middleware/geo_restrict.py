"""
Geo-restriction middleware - Allow only Malaysia (MY) and Singapore (SG) IPs
"""
from functools import wraps
from flask import request, jsonify
import requests
import os

# Allowed country codes
ALLOWED_COUNTRIES = {'MY', 'SG'}

# Set to True to enable geo-restriction (False for development/testing)
GEO_RESTRICT_ENABLED = os.environ.get('GEO_RESTRICT_ENABLED', 'false').lower() == 'true'

# Cache for IP lookups (simple in-memory cache)
_ip_cache = {}


def get_client_ip():
    """Get the real client IP, handling proxies and Cloud Run headers."""
    # Cloud Run / Load Balancer
    if request.headers.get('X-Forwarded-For'):
        # X-Forwarded-For can contain multiple IPs: client, proxy1, proxy2...
        # The first one is the original client
        return request.headers.get('X-Forwarded-For').split(',')[0].strip()
    
    # Direct connection
    return request.remote_addr


def get_country_code(ip_address):
    """
    Get country code for an IP address using free ip-api.com service.
    Returns country code (e.g., 'MY', 'SG') or None if lookup fails.
    
    Free tier: 45 requests/minute (sufficient for most apps)
    """
    # Check cache first
    if ip_address in _ip_cache:
        return _ip_cache[ip_address]
    
    # Skip localhost/private IPs
    if ip_address in ('127.0.0.1', 'localhost') or ip_address.startswith(('10.', '192.168.', '172.')):
        return 'LOCAL'
    
    try:
        # Using ip-api.com (free, no API key needed)
        response = requests.get(
            f'http://ip-api.com/json/{ip_address}?fields=status,countryCode',
            timeout=2
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get('status') == 'success':
                country_code = data.get('countryCode')
                _ip_cache[ip_address] = country_code  # Cache result
                return country_code
    except Exception:
        pass  # Fail open - allow if lookup fails
    
    return None


def geo_restrict(f):
    """
    Decorator to restrict endpoint access to allowed countries only.
    
    Usage:
        @app.route('/api/generate')
        @geo_restrict
        def generate():
            ...
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Skip if geo-restriction is disabled
        if not GEO_RESTRICT_ENABLED:
            return f(*args, **kwargs)
        
        client_ip = get_client_ip()
        country_code = get_country_code(client_ip)
        
        # Allow local development
        if country_code == 'LOCAL':
            return f(*args, **kwargs)
        
        # Allow if country lookup failed (fail open)
        if country_code is None:
            return f(*args, **kwargs)
        
        # Check if country is allowed
        if country_code not in ALLOWED_COUNTRIES:
            return jsonify({
                'error': 'Service not available in your region',
                'message': 'This service is only available in Malaysia and Singapore.',
                'code': 'GEO_RESTRICTED'
            }), 403
        
        return f(*args, **kwargs)
    
    return decorated_function


def geo_restrict_middleware():
    """
    Middleware function to check geo-restriction for all requests.
    Call this in a before_request handler.
    
    Usage:
        @app.before_request
        def check_geo():
            return geo_restrict_middleware()
    """
    if not GEO_RESTRICT_ENABLED:
        return None
    
    # Skip health check endpoints
    if request.path in ('/health', '/healthz', '/'):
        return None
    
    # Skip static files
    if request.path.startswith('/static'):
        return None
    
    client_ip = get_client_ip()
    country_code = get_country_code(client_ip)
    
    # Allow local development
    if country_code == 'LOCAL':
        return None
    
    # Allow if country lookup failed (fail open)
    if country_code is None:
        return None
    
    # Block if country not allowed
    if country_code not in ALLOWED_COUNTRIES:
        return jsonify({
            'error': 'Service not available in your region',
            'message': 'This service is only available in Malaysia and Singapore.',
            'code': 'GEO_RESTRICTED'
        }), 403
    
    return None
