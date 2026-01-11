"""
Tests for Credit UI CSS and JavaScript integration.
Run with: pytest tests/test_credit_ui.py -v
"""

import pytest
import re
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

# Path to the HTML file (backend/tests -> backend -> lunar-storyboard2026 -> frontend)
HTML_PATH = Path(__file__).parent.parent.parent / "frontend" / "storyboard-generator.html"


@pytest.fixture
def html_content():
    """Load the HTML file content."""
    with open(HTML_PATH, 'r', encoding='utf-8') as f:
        return f.read()


# ==========================================
# CSS Tests
# ==========================================

class TestCreditCSS:
    """Test that credit-related CSS styles exist."""
    
    def test_credit_display_class(self, html_content):
        """Test .credit-display CSS exists."""
        assert '.credit-display' in html_content
        assert 'display: flex' in html_content
    
    def test_credit_count_class(self, html_content):
        """Test .credit-count CSS exists."""
        assert '.credit-count' in html_content
        assert 'font-weight: 700' in html_content
    
    def test_credit_badge_class(self, html_content):
        """Test .credit-badge CSS exists."""
        assert '.credit-badge' in html_content
        assert '.credit-badge.free' in html_content
        assert '.credit-badge.low' in html_content
        assert '.credit-badge.empty' in html_content
    
    def test_credit_modal_overlay(self, html_content):
        """Test .credit-modal-overlay CSS exists."""
        assert '.credit-modal-overlay' in html_content
        assert 'position: fixed' in html_content
        assert 'z-index: 3000' in html_content
    
    def test_credit_modal_class(self, html_content):
        """Test .credit-modal CSS exists."""
        assert '.credit-modal {' in html_content
        assert 'border-radius: 20px' in html_content
    
    def test_credit_balance_class(self, html_content):
        """Test .credit-balance CSS exists."""
        assert '.credit-balance' in html_content
        assert '.balance-amount' in html_content
        assert '.balance-breakdown' in html_content
    
    def test_credit_packs_class(self, html_content):
        """Test .credit-packs CSS exists."""
        assert '.credit-packs' in html_content
        assert '.credit-pack' in html_content
        assert '.credit-pack:hover' in html_content
        assert '.credit-pack.popular' in html_content
    
    def test_pack_info_classes(self, html_content):
        """Test pack info CSS classes exist."""
        assert '.pack-info' in html_content
        assert '.pack-credits' in html_content
        assert '.pack-price' in html_content
        assert '.pack-badge' in html_content
    
    def test_mobile_responsive_credits(self, html_content):
        """Test mobile responsive styles for credits."""
        # Check media query contains credit-related styles
        assert '@media (max-width: 768px)' in html_content
        # Credit display should be adjusted for mobile
        mobile_section = html_content[html_content.rfind('@media (max-width: 768px)'):]
        assert '.credit-display' in mobile_section or '.credit-modal' in mobile_section


# ==========================================
# HTML Structure Tests
# ==========================================

class TestCreditHTML:
    """Test that credit-related HTML elements exist."""
    
    def test_credit_display_in_header(self, html_content):
        """Test credit display is in the header."""
        assert 'id="creditDisplay"' in html_content
        assert 'onclick="showCreditModal()"' in html_content
    
    def test_credit_count_element(self, html_content):
        """Test credit count element exists."""
        assert 'id="creditCount"' in html_content
    
    def test_credit_badge_element(self, html_content):
        """Test credit badge element exists."""
        assert 'id="creditBadge"' in html_content
    
    def test_credit_modal_overlay_element(self, html_content):
        """Test credit modal overlay exists."""
        assert 'id="creditModalOverlay"' in html_content
        assert 'credit-modal-overlay' in html_content
    
    def test_credit_modal_content(self, html_content):
        """Test credit modal has required content."""
        assert 'Your Credits' in html_content
        assert 'Each storyboard generation uses 1 credit' in html_content
    
    def test_modal_credit_count(self, html_content):
        """Test modal has credit count display."""
        assert 'id="modalCreditCount"' in html_content
    
    def test_free_and_paid_credits(self, html_content):
        """Test free and paid credit displays exist."""
        assert 'id="freeCredits"' in html_content
        assert 'id="paidCredits"' in html_content
    
    def test_free_reset_info(self, html_content):
        """Test free reset info element exists."""
        assert 'id="freeResetInfo"' in html_content
        assert 'id="freeResetTime"' in html_content
    
    def test_credit_packs_container(self, html_content):
        """Test credit packs container exists."""
        assert 'id="creditPacks"' in html_content
    
    def test_modal_close_button(self, html_content):
        """Test modal close button exists."""
        assert 'credit-modal-close' in html_content
        assert 'onclick="hideCreditModal()"' in html_content


# ==========================================
# JavaScript Tests
# ==========================================

class TestCreditJavaScript:
    """Test that credit-related JavaScript functions exist."""
    
    def test_fetch_credit_status_function(self, html_content):
        """Test fetchCreditStatus function exists."""
        assert 'async function fetchCreditStatus()' in html_content
        assert '/credits/status' in html_content
    
    def test_fetch_credit_packs_function(self, html_content):
        """Test fetchCreditPacks function exists."""
        assert 'async function fetchCreditPacks()' in html_content
        assert '/credits/packs' in html_content
    
    def test_update_credit_display_function(self, html_content):
        """Test updateCreditDisplay function exists."""
        assert 'function updateCreditDisplay()' in html_content
    
    def test_render_credit_packs_function(self, html_content):
        """Test renderCreditPacks function exists."""
        assert 'function renderCreditPacks()' in html_content
    
    def test_show_credit_modal_function(self, html_content):
        """Test showCreditModal function exists."""
        assert 'function showCreditModal()' in html_content
    
    def test_hide_credit_modal_function(self, html_content):
        """Test hideCreditModal function exists."""
        assert 'function hideCreditModal(' in html_content
    
    def test_purchase_pack_function(self, html_content):
        """Test purchasePack function exists."""
        assert 'async function purchasePack(' in html_content
        assert '/credits/checkout' in html_content
    
    def test_use_credit_function(self, html_content):
        """Test useCredit function exists."""
        assert 'async function useCredit()' in html_content
        assert '/credits/use' in html_content
    
    def test_refund_credit_function(self, html_content):
        """Test refundCredit function exists."""
        assert 'async function refundCredit()' in html_content
        assert '/credits/refund' in html_content
    
    def test_has_credits_function(self, html_content):
        """Test hasCredits function exists."""
        assert 'function hasCredits()' in html_content
        assert 'userCredits.total > 0' in html_content
    
    def test_user_credits_state_variable(self, html_content):
        """Test userCredits state variable exists."""
        assert 'let userCredits = {' in html_content
        assert 'paid:' in html_content
        assert 'free_remaining:' in html_content
    
    def test_credit_packs_state_variable(self, html_content):
        """Test creditPacks state variable exists."""
        assert 'let creditPacks = []' in html_content
    
    def test_fetch_credits_on_login(self, html_content):
        """Test credits are fetched after login."""
        # Look for fetchCreditStatus call in handleCredentialResponse
        auth_handler_start = html_content.find('function handleCredentialResponse')
        auth_handler_end = html_content.find('}', auth_handler_start + 100)
        auth_handler = html_content[auth_handler_start:auth_handler_end]
        assert 'fetchCreditStatus()' in auth_handler
    
    def test_fetch_credits_on_dom_load(self, html_content):
        """Test credits are fetched on page load."""
        # Look for fetchCreditStatus call in DOMContentLoaded
        dom_loaded_section = html_content[html_content.find("DOMContentLoaded"):]
        dom_loaded_section = dom_loaded_section[:dom_loaded_section.find('});') + 3]
        assert 'fetchCreditStatus()' in dom_loaded_section


# ==========================================
# Integration Tests
# ==========================================

class TestCreditIntegration:
    """Test credit UI integration."""
    
    def test_api_endpoints_used(self, html_content):
        """Test all required API endpoints are referenced."""
        assert '/credits/status' in html_content
        assert '/credits/packs' in html_content
        assert '/credits/checkout' in html_content
        assert '/credits/use' in html_content
        assert '/credits/refund' in html_content
    
    def test_stripe_checkout_redirect(self, html_content):
        """Test Stripe checkout URL redirect is implemented."""
        assert 'checkout_url' in html_content
        assert 'window.location.href' in html_content
    
    def test_insufficient_credits_handling(self, html_content):
        """Test insufficient credits handling."""
        assert 'Insufficient' in html_content
        assert 'showCreditModal()' in html_content
    
    def test_badge_states_complete(self, html_content):
        """Test all badge states are handled."""
        assert "'EMPTY'" in html_content
        assert "'FREE'" in html_content
        assert "'LOW'" in html_content
    
    def test_free_reset_time_calculation(self, html_content):
        """Test free reset time is calculated."""
        assert 'diffHours' in html_content or 'diffMs' in html_content
        assert 'free_reset_at' in html_content


# ==========================================
# Run Tests
# ==========================================

if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
