// Toggle collapsible sections in right sidebar
function toggleSection(contentId, headerBtn) {
    const content = document.getElementById(contentId);
    const toggleIcon = headerBtn.querySelector('.toggle-icon');
    content.classList.toggle('collapsed');
    toggleIcon.textContent = content.classList.contains('collapsed') ? '+' : '−';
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
    'horse': 'horse',               // 🐴 Horse (zodiac)
    'moon': 'moon',                 // 🌙 Moon
    'bamboo': 'leaf',               // 🎍 Bamboo
    'koi': 'fish',                 // 🐟 Koi Fish
    'lucky_cat': 'cat',             // 🐱 Lucky Cat
    'fan': 'fan',                   // 🪭 Paper Fan
    'tea_cup': 'coffee',            // 🍵 Tea Cup
    'dog': 'dog',                   // 🐕 Dog (zodiac)
    'rice_cake': 'cake-slice',      // 🍰 Rice Cake
    'candy': 'candy',               // 🍬 Candy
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

// Legacy support
function getIconPath(keywordId) {
    return getIconHTML(keywordId);
}

// Logging
function log(message, type = '') {
    const logContent = document.getElementById('logContent');
    const now = new Date();
    const timestamp = now.toLocaleTimeString('en-US', { hour12: false });
    const entry = document.createElement('div');
    entry.className = 'log-entry' + (type ? ' ' + type : '');
    entry.innerHTML = `<span class="timestamp">[${timestamp}]</span> ${message}`;
    logContent.appendChild(entry);
    logContent.scrollTop = logContent.scrollHeight;
}

function clearLog() {
    document.getElementById('logContent').innerHTML = '<div class="log-entry">Cleared.</div>';
}