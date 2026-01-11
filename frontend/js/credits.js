// ===== CREDIT SYSTEM =====
let userCredits = { paid: 0, free_remaining: 0, total: 0, free_reset_at: null };
let creditPacks = [];

// Fallback credit packs if API fails
const FALLBACK_CREDIT_PACKS = [
    { id: 'pack_10', credits: 10, price: '$12', price_per_credit: '$1.20', badge: null },
    { id: 'pack_25', credits: 25, price: '$25', price_per_credit: '$1.00', badge: 'POPULAR' },
    { id: 'pack_60', credits: 60, price: '$48', price_per_credit: '$0.80', badge: 'BEST VALUE' }
];

async function fetchCreditStatus() {
    if (!userCredential) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE}/credits/status`, {
            headers: { 'Authorization': `Bearer ${userCredential}` }
        });
        
        if (response.ok) {
            const data = await response.json();
            userCredits = {
                paid: data.paid_credits || 0,
                free_remaining: data.free_credits || 0,
                total: data.total_credits || 0,
                free_reset_at: data.free_reset_at || null
            };
            updateCreditDisplay();
        } else {
            console.warn('Credit status endpoint not available');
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
        <div class="credit-pack ${pack.badge === 'POPULAR' ? 'popular' : ''}" 
             onclick="purchasePack('${pack.id}')">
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
}

function showCreditModal() {
    fetchCreditPacks();
    fetchCreditStatus();
    document.getElementById('creditModalOverlay').classList.add('show');
}

function hideCreditModal(event) {
    if (event && event.target !== event.currentTarget) return;
    document.getElementById('creditModalOverlay').classList.remove('show');
}

async function purchasePack(packId) {
    if (!userCredential) {
        showError('Please sign in to purchase credits');
        return;
    }
    
    try {
        log(`Creating checkout for ${packId}...`, 'info');
        
        const response = await fetch(`${API_BASE}/credits/checkout`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${userCredential}`
            },
            body: JSON.stringify({ packId: packId })
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Checkout failed');
        }
        
        const data = await response.json();
        
        // Backend returns 'url', redirect to Stripe checkout
        if (data.url) {
            window.location.href = data.url;
        } else if (data.checkout_url) {
            window.location.href = data.checkout_url;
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
        
        const data = await response.json();
        userCredits = {
            paid: data.paid_credits || 0,
            free_remaining: data.free_credits || 0,
            total: data.remaining_credits || 0,
            free_reset_at: userCredits.free_reset_at
        };
        updateCreditDisplay();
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
