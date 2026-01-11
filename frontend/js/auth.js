// AUTH HANDLER
function handleCredentialResponse(response) {
    console.log("Encoded JWT ID token: " + response.credential);
    userCredential = response.credential;
    document.getElementById('loginOverlay').classList.add('hidden');
    log('Signed in successfully!', 'success');

    // Fetch credit status after login
    fetchCreditStatus();
}