// User info from Google token
let userInfo = { name: '', email: '', picture: '' };

// Decode JWT token to extract user info
function decodeJwtPayload(token) {
    try {
        const base64Url = token.split('.')[1];
        const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
        const jsonPayload = decodeURIComponent(atob(base64).split('').map(c => {
            return '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2);
        }).join(''));
        return JSON.parse(jsonPayload);
    } catch (e) {
        console.error('Failed to decode JWT:', e);
        return null;
    }
}

// AUTH HANDLER
function handleCredentialResponse(response) {
    console.log("Encoded JWT ID token: " + response.credential);
    userCredential = response.credential;

    // Decode token to get user info
    const payload = decodeJwtPayload(response.credential);
    if (payload) {
        userInfo = {
            name: payload.name || '',
            email: payload.email || '',
            picture: payload.picture || ''
        };
        updateUserDisplay();
    }

    document.getElementById('loginOverlay').classList.add('hidden');
    log('Signed in successfully!', 'success');

    // Fetch credit status after login
    fetchCreditStatus();
}

// Update user display in header
function updateUserDisplay() {
    const userNameEl = document.getElementById('userName');
    const userEmailEl = document.getElementById('userEmail');
    const userAvatarEl = document.getElementById('userAvatar');

    if (userNameEl) {
        userNameEl.textContent = userInfo.name || 'User';
    }
    if (userEmailEl) {
        userEmailEl.textContent = userInfo.email || '';
    }
    if (userAvatarEl && userInfo.picture) {
        userAvatarEl.src = userInfo.picture;
        userAvatarEl.style.display = 'block';
    }
}