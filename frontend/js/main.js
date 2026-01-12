// ===== STATE MANAGEMENT =====
let keywords = [];
let selectedKeywords = new Set();
let panelCount = 2;
let sessionId = null;
let currentImageB64 = null;
let currentControlledB64 = null;
let currentStoryB64 = null;
let currentStoryText = '';
let historyImages = [];
let referenceImages = {};
let userCredential = null;

// ===== INITIALIZATION =====
function initializeApp() {
    console.log('Initializing Lunar Storyboard App...');
    fetchKeywords();
    fetchCreditStatus();
    fetchCreditPacks();  // Preload credit packs
    
    // Check for purchase callback from Stripe
    checkPurchaseCallback();
    
    // Initialize Lucide icons
    if (typeof lucide !== 'undefined') {
        lucide.createIcons();
    }
}

// Handle Stripe purchase callback
function checkPurchaseCallback() {
    const params = new URLSearchParams(window.location.search);
    const purchase = params.get('purchase');
    const credits = params.get('credits');
    
    if (purchase === 'success' && credits) {
        // Show success message
        setTimeout(() => {
            alert(`🎉 Purchase successful! ${credits} credits added to your account.`);
            // Refresh credit status
            fetchCreditStatus();
        }, 500);
        
        // Clean URL
        window.history.replaceState({}, document.title, window.location.pathname);
    } else if (purchase === 'canceled') {
        setTimeout(() => {
            alert('Purchase was canceled. No charges were made.');
        }, 500);
        
        // Clean URL
        window.history.replaceState({}, document.title, window.location.pathname);
    }
}

// ===== KEYWORD FUNCTIONS =====
async function fetchKeywords() {
    try {
        log('Loading keywords...', 'info');
        const response = await fetch(`${API_BASE}/keywords/random?count=6`);
        const data = await response.json();
        keywords = data.keywords || [];

        // Randomly select 2 keywords on init
        if (keywords.length >= 2) {
            const shuffled = [...keywords].sort(() => 0.5 - Math.random());
            selectedKeywords.add(shuffled[0].id);
            selectedKeywords.add(shuffled[1].id);
        }

        renderKeywords();
        updateUI();
        log('Ready! 2 keywords pre-selected', 'success');
    } catch (error) {
        log('Failed to load keywords', 'error');
        showError('Failed to load keywords. Please refresh.');
    }
}

function renderKeywords() {
    const list = document.getElementById('keywordsList');
    if (!list) return;

    // Render keywords in single column with Lucide outline icons
    list.innerHTML = keywords.map(kw => `
        <div class="keyword-card${selectedKeywords.has(kw.id) ? ' selected' : ''}"
             data-id="${kw.id}" onclick="toggleKeyword('${kw.id}')">
            ${getIconHTML(kw.id)}
            <span class="keyword-name">${kw.name}</span>
        </div>
    `).join('');

    // Re-initialize Lucide icons after rendering
    if (typeof lucide !== 'undefined') {
        lucide.createIcons();
    }
}

function toggleKeyword(id) {
    if (selectedKeywords.has(id)) {
        selectedKeywords.delete(id);
    } else {
        const maxSelection = getMaxSelection();
        if (selectedKeywords.size >= maxSelection) {
            log(`Max ${maxSelection} keywords allowed for Length ${document.getElementById('panelCount').value}`, 'error');
            return;
        }
        selectedKeywords.add(id);
    }

    const card = document.querySelector(`[data-id="${id}"]`);
    if (card) {
        card.classList.toggle('selected', selectedKeywords.has(id));
    }

    updateUI();
}

function getMaxSelection() {
    return 6;
}

function updateUI() {
    const panelInput = document.getElementById('panelCount');
    if (panelInput) {
        panelCount = parseInt(panelInput.value) || 2;
        // No need to clamp, dropdown only allows valid values
        panelInput.value = panelCount;
    }

    const maxSelection = getMaxSelection();
    if (selectedKeywords.size > maxSelection) {
        const excess = selectedKeywords.size - maxSelection;
        const keysToRemove = Array.from(selectedKeywords).slice(-excess);
        keysToRemove.forEach(id => {
            selectedKeywords.delete(id);
            const card = document.querySelector(`[data-id="${id}"]`);
            if (card) card.classList.remove('selected');
        });
        log(`Reduced to ${maxSelection} keywords for Length ${panelCount}`, 'info');
    }

    const generateBtn = document.getElementById('generateBtn');
    if (generateBtn) {
        generateBtn.disabled = selectedKeywords.size < 1;
    }
}

// ===== GENERATION FUNCTIONS =====
async function generateStoryboard() {
    const generateBtn = document.getElementById('generateBtn');
    const summaryContainer = document.getElementById('logSummary');

    // Check credits locally for immediate UX feedback
    if (!hasCredits()) {
        showCreditModal();
        return;
    }

    // Note: Credit deduction is now handled by backend via @require_credits decorator
    // Frontend just checks for UX, backend is source of truth

    if (generateBtn) {
        generateBtn.disabled = true;
        generateBtn.classList.add('loading');
        generateBtn.querySelector('.gen-label').textContent = 'Generating...';
        generateBtn.querySelector('.gen-icon').textContent = '⏳';
    }
    
    if (summaryContainer) summaryContainer.innerHTML = '';
    
    const referencesGrid = document.getElementById('referencesGrid');
    if (referencesGrid) referencesGrid.innerHTML = '<div class="empty-state">Generating...</div>';

    const totalStart = performance.now();
    log('═══ GENERATION STARTED ═══', 'info');
    log(`Keywords: [${Array.from(selectedKeywords).join(', ')}], Panels: ${panelCount}`);

    try {
        const keywordsObj = {};
        selectedKeywords.forEach(id => keywordsObj[id] = 1);

        log('▶ Sending to AI backend...', 'info');
        const response = await fetch(`${API_BASE}/generate-storyboard`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${userCredential}`
            },
            body: JSON.stringify({
                keywords: keywordsObj,
                panelCount: panelCount,
                useGrokAI: true
            })
        });

        if (!response.ok) {
            const text = await response.text();
            try {
                const err = JSON.parse(text);
                // Handle 402 Insufficient Credits from backend
                if (response.status === 402 || err.code === 'INSUFFICIENT_CREDITS') {
                    await fetchCreditStatus();  // Refresh to get accurate count
                    showCreditModal();
                    return;
                }
                throw new Error(err.error || `Server Error ${response.status}`);
            } catch (e) {
                if (e.message && e.message !== 'Unexpected token') throw e;
                throw new Error(`Server Error ${response.status}`);
            }
        }

        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let buffer = '';

        while (true) {
            const { value, done } = await reader.read();
            if (done) break;

            buffer += decoder.decode(value, { stream: true });
            const lines = buffer.split('\n');
            buffer = lines.pop();

            for (const line of lines) {
                if (!line.trim()) continue;
                try {
                    const msg = JSON.parse(line);
                    if (msg.type === 'log') {
                        log(msg.message, msg.level || 'info');
                    } else if (msg.type === 'progress_update') {
                        updateLogSummary(msg.tasks);
                    } else if (msg.type === 'image_result') {
                        // Show all generated images in References panel
                        appendReferenceImage(msg.view, msg.image);
                    } else if (msg.type === 'result') {
                        sessionId = msg.data.sessionId;
                        
                        // Check if both storyboards failed to generate
                        const hasControlled = msg.data.storyboardControlled;
                        const hasStory = msg.data.storyboardStory;
                        
                        if (!hasControlled && !hasStory) {
                            // Both failed - refund credit and show error
                            throw new Error('Both storyboards failed to generate. Credit refunded.');
                        }
                        
                        displayResults(msg.data);
                        const totalTime = ((performance.now() - totalStart) / 1000).toFixed(1);
                        
                        // Warn if one failed but not both
                        if (!hasControlled || !hasStory) {
                            const failed = !hasControlled ? 'Controlled' : 'Story';
                            log(`⚠️ ${failed} storyboard failed, but ${hasControlled ? 'Controlled' : 'Story'} succeeded`, 'warning');
                        }
                        
                        log(`═══ COMPLETE ═══ (${totalTime}s)`, 'success');
                    } else if (msg.type === 'error') {
                        throw new Error(msg.message);
                    }
                } catch (e) {
                    if (e instanceof SyntaxError) {
                        console.warn('JSON Parse Error on chunk:', line);
                    } else {
                        throw e;
                    }
                }
            }
        }

    } catch (error) {
        log(`✖ ERROR: ${error.message}`, 'error');
        showError(error.message);
        // Note: Refund is now handled by backend automatically on error
    } finally {
        if (generateBtn) {
            generateBtn.disabled = false;
            generateBtn.classList.remove('loading');
            generateBtn.querySelector('.gen-label').textContent = 'Generate';
            generateBtn.querySelector('.gen-icon').textContent = '⚡';
        }
        // Always refresh credits from server after generation attempt
        await fetchCreditStatus();
    }
}

function updateLogSummary(tasks) {
    const container = document.getElementById('logSummary');
    const bar = document.getElementById('progressBarFill');
    if (!container || !bar) return;

    if (!tasks || !tasks.length) {
        container.style.display = 'none';
        bar.style.width = '0%';
        return;
    }

    container.style.display = 'flex';
    // Progress: percent of completed or failed steps
    const total = tasks.length;
    const done = tasks.filter(t => t.status === 'completed' || t.status === 'failed').length;
    const percent = Math.round((done / total) * 100);
    bar.style.width = percent + '%';

    container.innerHTML = tasks.map(t => {
        let icon = '⏳';
        let statusClass = 'running';
        let durationHtml = '';
        let modelHtml = '';

        if (t.status === 'completed') {
            icon = '✅';
            statusClass = 'completed';
        } else if (t.status === 'failed') {
            icon = '❌';
            statusClass = 'failed';
        } else if (t.status === 'pending') {
            icon = '⏸️';
            statusClass = 'pending';
        }

        // Duration formatting (show only when completed or failed)
        if (t.duration && (t.status === 'completed' || t.status === 'failed')) {
            durationHtml = `<span class="duration-tag">${t.duration}</span>`;
        }

        // Model tag (always show if available)
        if (t.model) {
            modelHtml = `<span class="model-tag">${t.model}</span>`;
        }

        return `
            <div class="status-badge ${statusClass}">
                <span>${icon} ${t.name}</span>
                ${durationHtml}
                ${modelHtml}
            </div>
        `;
    }).join('');
}

function displayResults(data) {
    currentImageB64 = data.storyboardImage;
    currentStoryText = data.storyText || '';

    const storyTextEl = document.getElementById('storyText');
    const storyToggleBtn = document.getElementById('storyToggleBtn');
    const controlledPromptSection = document.getElementById('controlledPromptSection');
    const controlledPromptText = document.getElementById('controlledPromptText');

    // Set story text if available
    if (currentStoryText && storyTextEl) {
        storyTextEl.textContent = currentStoryText;
    }

    // Set controlled prompt if available
    if (data.controlledPrompt && controlledPromptSection && controlledPromptText) {
        controlledPromptText.textContent = data.controlledPrompt;
        controlledPromptSection.style.display = 'block';
    }

    // Set story prompt if available
    const storyPromptSection = document.getElementById('storyPromptSection');
    const storyPromptText = document.getElementById('storyPromptText');
    if (data.storyPrompt && storyPromptSection && storyPromptText) {
        storyPromptText.textContent = data.storyPrompt;
        storyPromptSection.style.display = 'block';
    }

    // Show toggle button if we have any content (story OR prompts)
    const hasContent = currentStoryText || data.controlledPrompt || data.storyPrompt;
    if (hasContent && storyToggleBtn) {
        storyToggleBtn.style.display = 'flex';
        storyToggleBtn.innerHTML = '📖 Story & prompts ready - click to view';
    }

    const placeholder = document.getElementById('placeholder');
    const dualStoryboard = document.getElementById('dualStoryboard');
    const controlledImg = document.getElementById('storyboardControlled');
    const storyImg = document.getElementById('storyboardStory');

    if (placeholder) placeholder.style.display = 'none';
    if (dualStoryboard) dualStoryboard.style.display = 'flex';

    if (data.storyboardControlled) {
        currentControlledB64 = data.storyboardControlled;
        if (controlledImg) {
            controlledImg.src = `data:image/png;base64,${data.storyboardControlled}`;
        }
        addToHistory(data.storyboardControlled);
    }

    if (data.storyboardStory) {
        currentStoryB64 = data.storyboardStory;
        if (storyImg) {
            storyImg.src = `data:image/png;base64,${data.storyboardStory}`;
        }
        addToHistory(data.storyboardStory);
    }

    if (data.storyboardImage && !data.storyboardControlled) {
        currentControlledB64 = data.storyboardImage;
        if (controlledImg) {
            controlledImg.src = `data:image/png;base64,${data.storyboardImage}`;
        }
        addToHistory(data.storyboardImage);
    }

    if (data.referenceImages) {
        referenceImages = data.referenceImages;
        displayReferenceImages(data.referenceImages);
        log(`Reference images: ${Object.keys(data.referenceImages).join(', ')}`, 'info');
    }
}

async function regenerateStoryboard(mode = 'both') {
    if (!sessionId) {
        log('No session found. Generate first!', 'error');
        return;
    }

    // Check credits locally for immediate UX feedback
    if (!hasCredits()) {
        showCreditModal();
        return;
    }

    // Note: Credit deduction (0.5) is now handled by backend via @require_credits decorator

    log(`Regenerating ${mode}... (0.5 credit)`, 'info');

    try {
        const response = await fetch(`${API_BASE}/generate-again`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${userCredential}`
            },
            body: JSON.stringify({ sessionId, mode })
        });

        // Handle 402 Insufficient Credits from backend
        if (response.status === 402) {
            await fetchCreditStatus();
            showCreditModal();
            return;
        }

        const data = await response.json();

        if (data.error) {
            log(`Regenerate error: ${data.error}`, 'error');
            return;
        }

        if (data.storyboardControlled) {
            currentControlledB64 = data.storyboardControlled;
            document.getElementById('storyboardControlled').src = `data:image/png;base64,${data.storyboardControlled}`;
            addToHistory(data.storyboardControlled);
        }
        if (data.storyboardStory) {
            currentStoryB64 = data.storyboardStory;
            document.getElementById('storyboardStory').src = `data:image/png;base64,${data.storyboardStory}`;
            addToHistory(data.storyboardStory);
        }

        log(`Regenerated ${mode} successfully!`, 'success');
    } catch (e) {
        log(`Regenerate failed: ${e.message}`, 'error');
    } finally {
        // Always refresh credits from server after regeneration attempt
        await fetchCreditStatus();
    }
}

// ===== REFERENCE IMAGES =====
function appendReferenceImage(view, imgB64) {
    const grid = document.getElementById('referencesGrid');
    if (!grid) {
        console.error('appendReferenceImage: referencesGrid not found!');
        return;
    }
    console.log(`Adding ${view} to references (${imgB64?.length || 0} chars)`);
    
    // Remove placeholder elements
    const emptyState = grid.querySelector('.empty-state');
    if (emptyState) emptyState.remove();
    const decoration = grid.querySelector('.reference-decoration');
    if (decoration) decoration.remove();

    const div = document.createElement('div');
    div.className = 'reference-thumb';
    div.onclick = () => openLightboxWithImage(imgB64);
    div.title = view.replace('_', ' ');
    div.innerHTML = `<img src="data:image/png;base64,${imgB64}" alt="${view}">`;
    div.style.animation = 'fadeIn 0.5s ease-out';

    grid.appendChild(div);
}

function displayReferenceImages(refImages) {
    const grid = document.getElementById('referencesGrid');
    if (!grid) return;
    
    const entries = Object.entries(refImages);

    if (entries.length === 0) {
        grid.innerHTML = '<div class="empty-state">No references generated</div>';
        return;
    }

    window.refImagesData = refImages;

    grid.innerHTML = entries.map(([view, imgB64]) => `
        <div class="reference-thumb" onclick="openRefImage('${view}')" title="${view.replace('_', ' ')}">
            <img src="data:image/png;base64,${imgB64}" alt="${view}">
        </div>
    `).join('');
}

function openRefImage(view) {
    if (window.refImagesData && window.refImagesData[view]) {
        openLightboxWithImage(window.refImagesData[view]);
    }
}

// ===== HISTORY =====
function addToHistory(imageB64) {
    historyImages.unshift(imageB64);
    if (historyImages.length > 6) historyImages.pop();

    const grid = document.getElementById('historyGrid');
    if (!grid) return;
    
    grid.innerHTML = historyImages.map((img, i) => `
        <div class="history-thumb" onclick="loadFromHistory(${i})">
            <img src="data:image/png;base64,${img}" alt="History ${i + 1}">
        </div>
    `).join('');
}

function loadFromHistory(index) {
    const img = historyImages[index];
    if (img) {
        openLightboxWithImage(img);
    }
}

// ===== STORY PANEL =====
function toggleStoryPanel() {
    const panel = document.getElementById('storyPanel');
    const btn = document.getElementById('storyToggleBtn');
    if (panel) {
        panel.classList.toggle('collapsed');
        if (btn) {
            btn.innerHTML = panel.classList.contains('collapsed') 
                ? '📖 Click to view story & prompts...'
                : '📖 Hide story & prompts';
        }
    }
}

function copyStoryText() {
    if (currentStoryText) {
        navigator.clipboard.writeText(currentStoryText);
        log('Story text copied!', 'success');
    }
}

// ===== LIGHTBOX =====
function openLightbox(type = 'controlled') {
    const imgB64 = type === 'story' ? currentStoryB64 : currentControlledB64;
    if (imgB64) {
        document.getElementById('lightboxImage').src = `data:image/png;base64,${imgB64}`;
        document.getElementById('lightbox').classList.add('show');
        document.getElementById('lightbox').dataset.type = type;
    }
}

function openLightboxWithImage(imgB64) {
    if (imgB64) {
        const src = imgB64.startsWith('data:') ? imgB64 : `data:image/png;base64,${imgB64}`;
        const rawB64 = imgB64.startsWith('data:') ? imgB64.split(',')[1] : imgB64;
        document.getElementById('lightboxImage').src = src;
        document.getElementById('lightbox').classList.add('show');
        document.getElementById('lightbox').dataset.customImage = rawB64;
    }
}

function closeLightbox() {
    document.getElementById('lightbox').classList.remove('show');
}

function downloadImage() {
    const lightbox = document.getElementById('lightbox');
    let imgB64 = lightbox.dataset.customImage;
    if (!imgB64) {
        const type = lightbox.dataset.type || 'controlled';
        imgB64 = type === 'story' ? currentStoryB64 : currentControlledB64;
    }
    if (imgB64) {
        const link = document.createElement('a');
        link.href = `data:image/png;base64,${imgB64}`;
        link.download = `lunar-storyboard-${Date.now()}.png`;
        link.click();
        log('Image downloaded!', 'success');
    }
    delete lightbox.dataset.customImage;
}

// ===== ERROR HANDLING =====
function showError(message) {
    document.getElementById('errorMessage').textContent = message;
    document.getElementById('errorOverlay').classList.add('show');
    document.getElementById('errorModal').classList.add('show');
}

function hideError() {
    document.getElementById('errorOverlay').classList.remove('show');
    document.getElementById('errorModal').classList.remove('show');
}
