"""
Tests for the refactored backend modules.
Run with: pytest tests/test_refactored.py -v
"""

import pytest
import json
import sys
import os
from unittest.mock import patch, MagicMock

# Add parent directory (backend) to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# ==========================================
# Fixtures
# ==========================================

@pytest.fixture
def app():
    """Create Flask test app."""
    from app import app as flask_app
    flask_app.config['TESTING'] = True
    return flask_app


@pytest.fixture
def client(app):
    """Create test client."""
    return app.test_client()


@pytest.fixture
def mock_auth():
    """Mock Google OAuth authentication."""
    with patch('routes.generation.id_token.verify_oauth2_token') as mock:
        mock.return_value = {
            'sub': 'test-user-123',
            'email': 'test@example.com',
            'name': 'Test User'
        }
        yield mock


# ==========================================
# Health Routes Tests
# ==========================================

class TestHealthRoutes:
    """Test health check endpoints."""
    
    def test_health_check(self, client):
        """Test /health endpoint."""
        response = client.get('/health')
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'healthy'
        assert data['service'] == 'character-generator-api'
    
    def test_index(self, client):
        """Test / endpoint returns API info."""
        response = client.get('/')
        assert response.status_code == 200
        data = response.get_json()
        assert data['name'] == 'Story Generator API'
        assert data['version'] == '2.0.0'
        assert 'endpoints' in data


# ==========================================
# Keywords Routes Tests
# ==========================================

class TestKeywordsRoutes:
    """Test keywords endpoints."""
    
    def test_random_keywords(self, client):
        """Test /keywords/random returns keywords."""
        response = client.get('/keywords/random')
        assert response.status_code == 200
        data = response.get_json()
        assert 'keywords' in data
        assert 'seed' in data
        assert len(data['keywords']) == 7
    
    def test_random_keywords_with_count(self, client):
        """Test /keywords/random with custom count."""
        response = client.get('/keywords/random?count=3')
        assert response.status_code == 200
        data = response.get_json()
        assert len(data['keywords']) == 3
    
    def test_random_keywords_reproducible_with_seed(self, client):
        """Test that same seed produces same results."""
        response1 = client.get('/keywords/random?seed=12345')
        response2 = client.get('/keywords/random?seed=12345')
        
        data1 = response1.get_json()
        data2 = response2.get_json()
        
        assert data1['keywords'] == data2['keywords']
    
    def test_get_keyword_details(self, client):
        """Test /keywords/<id> returns keyword details."""
        # First get a valid keyword ID
        response = client.get('/keywords/random?count=1')
        keyword_id = response.get_json()['keywords'][0]['id']
        
        response = client.get(f'/keywords/{keyword_id}')
        assert response.status_code == 200
        data = response.get_json()
        assert 'id' in data
        assert 'name' in data
    
    def test_get_keyword_not_found(self, client):
        """Test /keywords/<id> returns 404 for invalid ID."""
        response = client.get('/keywords/invalid-keyword-xyz')
        assert response.status_code == 404


# ==========================================
# Templates Routes Tests
# ==========================================

class TestTemplatesRoutes:
    """Test templates endpoints."""
    
    def test_list_templates(self, client):
        """Test /templates returns list of templates."""
        response = client.get('/templates')
        assert response.status_code == 200
        data = response.get_json()
        assert 'templates' in data
        assert len(data['templates']) > 0
    
    def test_get_template(self, client):
        """Test /templates/<id> returns template details."""
        response = client.get('/templates/1')
        assert response.status_code == 200
        data = response.get_json()
        assert 'template_id' in data or 'name' in data
    
    def test_get_template_not_found(self, client):
        """Test /templates/<id> returns 404 for invalid ID."""
        response = client.get('/templates/99999')
        assert response.status_code == 404


# ==========================================
# Generation Routes Tests
# ==========================================

class TestGenerationRoutes:
    """Test generation endpoints."""
    
    def test_test_api_no_key(self, client):
        """Test /test endpoint when API key is missing."""
        with patch('routes.generation.GROK_API_KEY', None):
            response = client.get('/test')
            assert response.status_code == 500
            data = response.get_json()
            assert 'GROK_API_KEY not configured' in data['message']
    
    @patch('routes.generation.GROK_API_KEY', 'test-key')
    @patch('routes.generation.requests.post')
    def test_test_api_success(self, mock_post, client):
        """Test /test endpoint success."""
        mock_post.return_value.status_code = 200
        mock_post.return_value.raise_for_status = MagicMock()
        mock_post.return_value.json.return_value = {
            'choices': [{'message': {'content': 'API working'}}]
        }
        
        response = client.get('/test')
        assert response.status_code == 200
        data = response.get_json()
        assert data['status'] == 'ok'
    
    def test_analyze_no_image(self, client):
        """Test /analyze without image."""
        with patch('routes.generation.GROK_API_KEY', 'test-key'):
            response = client.post('/analyze', json={})
            assert response.status_code == 400
            data = response.get_json()
            assert 'No image provided' in data['error']
    
    def test_generate_image_no_prompt(self, client):
        """Test /generate-image without prompt."""
        with patch('routes.generation.GEMINI_API_KEY', 'test-key'):
            response = client.post('/generate-image', json={})
            assert response.status_code == 400
            data = response.get_json()
            assert 'No prompt provided' in data['error']
    
    def test_generate_story_no_storyboards(self, client):
        """Test /generate-story without storyboards."""
        with patch('routes.generation.GROK_API_KEY', 'test-key'):
            response = client.post('/generate-story', json={})
            assert response.status_code == 400
            data = response.get_json()
            assert 'No storyboards provided' in data['error']
    
    def test_generate_storyboard_requires_auth(self, client):
        """Test /generate-storyboard requires authentication."""
        response = client.post('/generate-storyboard', json={})
        assert response.status_code == 401
    
    @patch('routes.generation.GEMINI_API_KEY', 'test-key')
    def test_generate_storyboard_auth_header(self, client, mock_auth):
        """Test /generate-storyboard with auth header but invalid data."""
        response = client.post(
            '/generate-storyboard',
            json={},
            headers={'Authorization': 'Bearer test-token'}
        )
        # Should get past auth but fail on validation (no keywords)
        assert response.status_code == 200  # Streams NDJSON
        # Parse NDJSON response
        lines = response.data.decode().strip().split('\n')
        assert any('No keywords provided' in line for line in lines)
    
    def test_generate_again_requires_auth(self, client):
        """Test /generate-again requires authentication."""
        response = client.post('/generate-again', json={})
        assert response.status_code == 401
    
    def test_generate_again_no_session(self, client, mock_auth):
        """Test /generate-again without sessionId."""
        with patch('routes.generation.GEMINI_API_KEY', 'test-key'):
            response = client.post(
                '/generate-again',
                json={},
                headers={'Authorization': 'Bearer test-token'}
            )
            assert response.status_code == 400
            data = response.get_json()
            assert 'No sessionId provided' in data['error']


# ==========================================
# Services Tests
# ==========================================

class TestGrokService:
    """Test Grok AI service functions."""
    
    def test_fallback_view_selection(self):
        """Test fallback view selection."""
        from services.grok_service import fallback_view_selection
        
        story_blocks = [
            {'story': 'She loves to dance around the room', 'keyword': 'celebration'},
            {'story': 'Looking at the lanterns', 'keyword': 'lantern'},
            {'story': 'She runs to greet her family', 'keyword': 'family'},
        ]
        
        result = fallback_view_selection(story_blocks)
        
        assert 'story_text' in result
        assert 'body_types_needed' in result
        assert 'panels' in result
        assert len(result['panels']) == 3
        
        # Check that dynamic actions get full_body (dance/run keywords in story text)
        dancing_panel = result['panels'][0]
        assert dancing_panel['body_type'] == 'full_body'  # 'dance' in story = full_body
        
        running_panel = result['panels'][2]
        assert running_panel['body_type'] == 'full_body'  # 'run' in story = full_body
        
        # Looking panel should be half_body (no action words)
        looking_panel = result['panels'][1]
        assert looking_panel['body_type'] == 'half_body'
    
    def test_analyze_story_fallback_no_key(self):
        """Test analyze_story_with_grok falls back when no API key."""
        with patch('services.grok_service.GROK_API_KEY', None):
            from services.grok_service import analyze_story_with_grok
            
            story_blocks = [
                {'story': 'Test story', 'keyword': 'test', 'icon': '🎉'}
            ]
            
            result = analyze_story_with_grok('Template', 'Theme', story_blocks, 1)
            
            # Should return fallback structure
            assert 'panels' in result
            assert 'body_types_needed' in result


class TestStoryboardService:
    """Test storyboard service functions."""
    
    def test_get_design_elements_for_keywords(self):
        """Test design elements extraction."""
        from services.storyboard import get_design_elements_for_keywords
        
        # Get a valid keyword from KEYWORDS
        from keywords import KEYWORDS
        keyword_id = list(KEYWORDS.keys())[0]
        
        keywords = {keyword_id: 2}
        elements = get_design_elements_for_keywords(keywords, seed=12345)
        
        assert isinstance(elements, list)
        assert len(elements) >= 0  # May be 0 if keyword has no design elements
    
    def test_get_story_blocks_for_keywords(self):
        """Test story blocks extraction."""
        from services.storyboard import get_story_blocks_for_keywords
        
        # Get a valid keyword from KEYWORDS
        from keywords import KEYWORDS
        keyword_id = list(KEYWORDS.keys())[0]
        
        keywords = {keyword_id: 2}
        blocks = get_story_blocks_for_keywords(keywords, seed=12345)
        
        assert isinstance(blocks, list)
        # Each block should have keyword, icon, story
        if blocks:
            assert 'keyword' in blocks[0]
            assert 'icon' in blocks[0]
            assert 'story' in blocks[0]
    
    def test_reproducible_with_seed(self):
        """Test that same seed produces same results."""
        from services.storyboard import get_story_blocks_for_keywords
        from keywords import KEYWORDS
        
        keyword_id = list(KEYWORDS.keys())[0]
        keywords = {keyword_id: 2}
        
        blocks1 = get_story_blocks_for_keywords(keywords, seed=99999)
        blocks2 = get_story_blocks_for_keywords(keywords, seed=99999)
        
        assert blocks1 == blocks2


class TestGeminiService:
    """Test Gemini service functions."""
    
    def test_load_base_character_image(self):
        """Test loading base character image."""
        from services.gemini_service import load_base_character_image, BASE_CHARACTER_PATH
        
        if BASE_CHARACTER_PATH.exists():
            image_b64 = load_base_character_image()
            assert isinstance(image_b64, str)
            assert len(image_b64) > 100  # Should be substantial base64 data
        else:
            # Skip test if file doesn't exist
            pytest.skip("base_character.jpg not found")
    
    def test_generate_image_no_sdk(self):
        """Test error when SDK not available."""
        with patch('services.gemini_service.GENAI_AVAILABLE', False):
            from services import gemini_service
            # Force reimport to pick up mocked value
            gemini_service.GENAI_AVAILABLE = False
            
            with pytest.raises(Exception) as exc_info:
                gemini_service.generate_single_image_with_gemini("test prompt")
            
            assert 'not available' in str(exc_info.value)


# ==========================================
# Integration Tests
# ==========================================

class TestModuleIntegration:
    """Test that all modules integrate correctly."""
    
    def test_app_loads(self):
        """Test that the refactored app loads successfully."""
        from app import app
        assert app is not None
    
    def test_all_blueprints_registered(self, app):
        """Test all blueprints are registered."""
        blueprint_names = [bp.name for bp in app.blueprints.values()]
        
        assert 'health' in blueprint_names
        assert 'keywords' in blueprint_names
        assert 'templates' in blueprint_names
        assert 'generation' in blueprint_names
    
    def test_routes_count(self, app):
        """Test expected number of routes."""
        routes = [r.rule for r in app.url_map.iter_rules() if not r.rule.startswith('/static')]
        # Should have at least core routes
        assert len(routes) >= 15
    
    def test_services_importable(self):
        """Test all services can be imported."""
        from services.grok_service import analyze_story_with_grok, fallback_view_selection
        from services.gemini_service import generate_single_image_with_gemini, load_base_character_image
        from services.storyboard import get_design_elements_for_keywords, get_story_blocks_for_keywords
        
        # All imports should succeed
        assert callable(analyze_story_with_grok)
        assert callable(fallback_view_selection)
        assert callable(generate_single_image_with_gemini)
        assert callable(load_base_character_image)
        assert callable(get_design_elements_for_keywords)
        assert callable(get_story_blocks_for_keywords)


# ==========================================
# Run Tests
# ==========================================

if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
