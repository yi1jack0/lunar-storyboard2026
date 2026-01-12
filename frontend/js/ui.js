// Toggle collapsible sections in right sidebar
function toggleSection(contentId, headerBtn) {
    const content = document.getElementById(contentId);
    const toggleIcon = headerBtn.querySelector('.toggle-icon');
    content.classList.toggle('collapsed');
    toggleIcon.textContent = content.classList.contains('collapsed') ? '∨' : '∧';
}

// Toggle story panel
function toggleStoryPanel() {
    const storyPanel = document.getElementById('storyPanel');
    const storyBtn = document.getElementById('storyDropdownBtn');
    if (storyPanel) {
        storyPanel.classList.toggle('collapsed');
        if (storyBtn) {
            storyBtn.innerHTML = storyPanel.classList.contains('collapsed') 
                ? 'Click to view story text... <span class="dropdown-arrow">▼</span>'
                : 'Hide story text <span class="dropdown-arrow">▲</span>';
        }
    }
}

// Lucide Icon mapping - maps keyword IDs to Lucide icon names
// All 30 keywords from keywords.py with correct Lucide icons
const lucideIconMap = {
    'dragon': 'flame',              // 🐉 Dragon
    'fireworks': 'sparkles',        // 🎆 Fireworks
    'lanterns': 'lamp',             // 🏮 Lanterns
    'red_envelope': 'gift',         // 🧧 Red Envelope
    'dumplings': 'utensils',        // 🥟 Dumplings
    'lion_dance': 'crown',          // 🦁 Lion Dance
    'firecrackers': 'zap',          // 🧨 Firecrackers
    'oranges': 'citrus',            // 🍊 Mandarin Oranges
    'couplets': 'scroll-text',      // 🎋 Spring Couplets
    'reunion_dinner': 'users',      // 👨‍👩‍👧 Reunion Dinner
    'temple': 'landmark',           // 🏯 Temple
    'gold_coins': 'coins',          // 🪙 Gold Coins
    'kumquat': 'tree-deciduous',    // 🌳 Kumquat Tree
    'horse': 'chess-knight',        // 🐴 Horse (zodiac) - represented as chess knight
    'moon': 'moon',                 // 🌙 Moon
    'bamboo': 'leaf',               // 🎍 Bamboo
    'koi': 'fish',                  // 🐟 Koi Fish
    'lucky_cat': 'cat',             // 🐱 Lucky Cat
    'fan': 'fan',                   // 🪭 Paper Fan
    'tea_cup': 'coffee',            // 🍵 Tea Cup
    'dog': 'dog',                   // 🐕 Dog (zodiac)
    'rice_cake': 'cake-slice',      // 🍰 Rice Cake
    'candy': 'candy',               // 🍬 Candy
    'candy_box': 'candy',           // 🍬 Candy Box
    'incense': 'flame-kindling',    // 🪔 Incense
    'pig': 'piggy-bank',            // 🐷 Pig (zodiac)
    'plum_blossom': 'flower-2',     // 🌸 Plum Blossom
    'drums': 'drum',                // 🥁 Drums
    'phoenix': 'bird',              // 🦅 Phoenix
    'noodles': 'soup',              // 🍜 Noodles
    'jade': 'gem'                   // 💎 Jade
};

function getIconHTML(keywordId) {
    const iconName = lucideIconMap[keywordId] || 'sparkles';
    return `<i data-lucide="${iconName}" class="keyword-icon"></i>`;
}

// Logging
function log(message, type = '') {
    const logContent = document.getElementById('logContent');
    if (!logContent) return;
    
    const now = new Date();
    const timestamp = now.toLocaleTimeString('en-US', { hour12: false });
    const entry = document.createElement('div');
    entry.className = 'log-entry' + (type ? ' ' + type : '');
    entry.innerHTML = `<span class="timestamp">${timestamp}:</span> ${message}`;
    logContent.appendChild(entry);
    logContent.scrollTop = logContent.scrollHeight;
}

function clearLog() {
    const logContent = document.getElementById('logContent');
    if (logContent) {
        logContent.innerHTML = '<div class="log-entry">Cleared.</div>';
    }
}