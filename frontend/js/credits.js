// ===== CREDIT SYSTEM =====
let userCredits = { paid: 0, free_remaining: 0, total: 0, free_reset_at: null };
let creditPacks = [];
let selectedPackId = null;  // Track selected pack for purchase

// Fallback credit packs if API fails
const FALLBACK_CREDIT_PACKS = [
    { id: 'pack_10', credits: 10, price: '$12', price_per_credit: '$1.20', badge: null },
    { id: 'pack_25', credits: 25, price: '$25', price_per_credit: '$1.00', badge: 'POPULAR' },
    { id: 'pack_60', credits: 60, price: '$48', price_per_credit: '$0.80', badge: 'BEST VALUE' }
];

async function fetchCreditStatus() {
    // Defensive check - userCredential is defined in main.js
    if (typeof userCredential === 'undefined' || !userCredential) {
        console.warn('Credits: userCredential not available, skipping fetch');
        return;
    }

    try {
        const response = await fetch(`${API_BASE}/credits/status`, {
            headers: { 'Authorization': `Bearer ${userCredential}` }
        });

        if (response.ok) {
            const data = await response.json();
            userCredits = {
                paid: data.credits?.paid || 0,
                free_remaining: data.credits?.free || 0,
                total: data.credits?.total || 0,
                free_reset_at: data.credits?.free_reset_at || null
            };
            updateCreditDisplay();
        } else {
            // Log detailed error from backend
            try {
                const errorData = await response.json();
                console.error('Credit status error:', response.status, errorData);
                if (errorData.hint) {
                    console.info('Hint:', errorData.hint);
                }
            } catch (e) {
                console.warn('Credit status endpoint returned', response.status);
            }
        }
    } catch (error) {
        console.error('Failed to fetch credits:', error);
    }
}

async function fetchCreditPacks() {
    try {
        const response = await fetch(`${API_BASE}/credits/packs`);
        if (response.ok) {
            const data = await response.json();
            creditPacks = data.packs || [];
            renderCreditPacks();
        } else {
            // Use fallback packs if API not available
            console.warn('Credit packs API not available, using fallback');
            creditPacks = FALLBACK_CREDIT_PACKS;
            renderCreditPacks();
        }
    } catch (error) {
        console.error('Failed to fetch credit packs:', error);
        // Use fallback packs on error
        creditPacks = FALLBACK_CREDIT_PACKS;
        renderCreditPacks();
    }
}

function updateCreditDisplay() {
    const countEl = document.getElementById('creditCount');
    const badgeEl = document.getElementById('creditBadge');
    const modalCountEl = document.getElementById('modalCreditCount');
    const freeEl = document.getElementById('freeCredits');
    const paidEl = document.getElementById('paidCredits');
    
    if (countEl) countEl.textContent = userCredits.total;
    if (modalCountEl) modalCountEl.textContent = userCredits.total;
    if (freeEl) freeEl.textContent = userCredits.free_remaining;
    if (paidEl) paidEl.textContent = userCredits.paid;
    
    if (badgeEl) {
        if (userCredits.total === 0) {
            badgeEl.textContent = 'EMPTY';
            badgeEl.className = 'credit-badge empty';
            badgeEl.style.display = 'inline';
        } else if (userCredits.free_remaining > 0) {
            badgeEl.textContent = 'FREE';
            badgeEl.className = 'credit-badge free';
            badgeEl.style.display = 'inline';
        } else if (userCredits.total <= 2) {
            badgeEl.textContent = 'LOW';
            badgeEl.className = 'credit-badge low';
            badgeEl.style.display = 'inline';
        } else {
            badgeEl.style.display = 'none';
        }
    }
    
    const resetInfoEl = document.getElementById('freeResetInfo');
    const resetTimeEl = document.getElementById('freeResetTime');
    if (resetInfoEl && resetTimeEl && userCredits.free_reset_at) {
        const resetDate = new Date(userCredits.free_reset_at);
        const now = new Date();
        if (resetDate > now) {
            const diffMs = resetDate - now;
            const diffHours = Math.floor(diffMs / (1000 * 60 * 60));
            const diffDays = Math.floor(diffHours / 24);
            
            if (diffDays > 0) {
                resetTimeEl.textContent = `${diffDays}d ${diffHours % 24}h`;
            } else {
                resetTimeEl.textContent = `${diffHours}h`;
            }
            resetInfoEl.style.display = 'block';
        } else {
            resetInfoEl.style.display = 'none';
        }
    }
}

function renderCreditPacks() {
    const container = document.getElementById('creditPacks');
    if (!container) return;
    
    if (!creditPacks || !creditPacks.length) {
        container.innerHTML = '<div class="no-packs">Loading credit packs...</div>';
        return;
    }
    
    container.innerHTML = creditPacks.map(pack => `
        <div class="credit-pack ${pack.badge === 'POPULAR' ? 'popular' : ''} ${selectedPackId === pack.id ? 'selected' : ''}" 
             data-pack-id="${pack.id}"
             onclick="selectPack('${pack.id}')">
            <div class="pack-info">
                <span class="pack-credits">
                    ${pack.credits} credits
                    ${pack.badge ? `<span class="pack-badge">${pack.badge}</span>` : ''}
                </span>
                <span class="pack-price-per">${pack.price_per_credit} per credit</span>
            </div>
            <span class="pack-price">${pack.price}</span>
        </div>
    `).join('');
    
    // Update purchase button state
    updatePurchaseButton();
}

function selectPack(packId) {
    selectedPackId = packId;
    
    // Update visual selection
    document.querySelectorAll('.credit-pack').forEach(el => {
        el.classList.remove('selected');
    });
    const selectedEl = document.querySelector(`[data-pack-id="${packId}"]`);
    if (selectedEl) {
        selectedEl.classList.add('selected');
    }
    
    // Update purchase button
    updatePurchaseButton();
}

function updatePurchaseButton() {
    const btn = document.getElementById('purchaseBtn');
    if (!btn) return;
    
    if (selectedPackId) {
        btn.disabled = false;
        btn.textContent = 'Purchase';
        btn.classList.add('active');
    } else {
        btn.disabled = true;
        btn.textContent = 'Select a pack above';
        btn.classList.remove('active');
    }
}

function showCreditModal() {
    selectedPackId = null;  // Reset selection when opening
    fetchCreditPacks();
    fetchCreditStatus();
    document.getElementById('creditModalOverlay').classList.add('show');
    updatePurchaseButton();
}

function hideCreditModal(event) {
    if (event && event.target !== event.currentTarget) return;
    selectedPackId = null;  // Reset selection when closing
    document.getElementById('creditModalOverlay').classList.remove('show');
}

async function purchasePack(packId) {
    // Use selectedPackId if no packId provided (called from Purchase button)
    const targetPackId = packId || selectedPackId;
    
    if (!targetPackId) {
        showError('Please select a credit pack first');
        return;
    }
    
    if (!userCredential) {
        showError('Please sign in to purchase credits');
        return;
    }
    
    try {
        log(`Creating checkout for ${targetPackId}...`, 'info');
        
        const response = await fetch(`${API_BASE}/credits/checkout`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${userCredential}`
            },
            body: JSON.stringify({ packId: targetPackId })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Checkout failed');
        }
        
        const data = await response.json();
        
        // Backend returns 'url', open Stripe checkout in new tab
        const checkoutUrl = data.url || data.checkout_url;
        if (checkoutUrl) {
            window.open(checkoutUrl, '_blank');  // Open in new tab
            log('Checkout opened in new tab', 'success');
        } else {
            throw new Error('No checkout URL received');
        }
    } catch (error) {
        log(`Checkout error: ${error.message}`, 'error');
        showError(error.message);
    }
}

async function useCredit() {
    if (!userCredential) return false;
    
    try {
        const response = await fetch(`${API_BASE}/credits/use`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${userCredential}`
            }
        });
        
        if (!response.ok) {
            const error = await response.json();
            if (error.error && error.error.includes('Insufficient')) {
                showCreditModal();
                return false;
            }
            throw new Error(error.error || 'Failed to use credit');
        }

        // Refresh credits from server
        await fetchCreditStatus();
        return true;
    } catch (error) {
        log(`Credit error: ${error.message}`, 'error');
        return false;
    }
}

async function usePartialCredit(amount = 0.5) {
    if (!userCredential) return false;
    
    try {
        const response = await fetch(`${API_BASE}/credits/use-partial`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${userCredential}`
            },
            body: JSON.stringify({ amount })
        });
        
        if (!response.ok) {
            const error = await response.json();
            if (error.error && error.error.includes('Insufficient')) {
                showCreditModal();
                return false;
            }
            throw new Error(error.error || 'Failed to use partial credit');
        }
        
        const data = await response.json();
        // Update credits display - refresh to get accurate count
        await fetchCreditStatus();
        return true;
    } catch (error) {
        log(`Credit error: ${error.message}`, 'error');
        return false;
    }
}

async function refundCredit() {
    if (!userCredential) return;
    
    try {
        await fetch(`${API_BASE}/credits/refund`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${userCredential}`
            }
        });
        await fetchCreditStatus();
    } catch (error) {
        console.error('Refund failed:', error);
    }
}

function hasCredits() {
    return userCredits.total > 0;
}
