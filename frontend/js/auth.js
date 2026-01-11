// AUTH HANDLER
function handleCredentialResponse(response) {
    console.log("Encoded JWT ID token: " + response.credential);
    userCredential = response.credential;
    document.getElementById('loginOverlay').classList.add('hidden');
    log('Signed in successfully!', 'success');

    // Fetch credit status after login
    fetchCreditStatus();
}

// DEV MODE - Bypass login for GUI development
function bypassLogin() {
    console.log('DEV MODE: Bypassing login');
    userCredential = 'DEV_MODE_TOKEN';
    document.getElementById('loginOverlay').classList.add('hidden');
    log('Dev mode active - login bypassed', 'info');
    
    // Set mock credits for testing
    if (typeof updateCreditDisplay === 'function') {
        updateCreditDisplay(10, 5, 5);
    }
}

// Show dev bypass button if DEV_MODE is enabled
function initDevMode() {
    if (typeof DEV_MODE !== 'undefined' && DEV_MODE === true) {
        const devBypass = document.getElementById('devModeBypass');
        if (devBypass) {
            devBypass.style.display = 'block';
            console.log('DEV MODE enabled - bypass button visible');
        }
    }
}