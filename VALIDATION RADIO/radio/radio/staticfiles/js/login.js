// Login page specific JavaScript
document.addEventListener('DOMContentLoaded', function () {
    // Focus on first input
    const usernameInput = document.getElementById('username');
    if (usernameInput) {
        usernameInput.focus();
    }

    // Handle Enter key to submit form
    const loginForm = document.querySelector('form');
    if (loginForm) {
        const inputs = loginForm.querySelectorAll('input');
        inputs.forEach(input => {
            input.addEventListener('keypress', function (e) {
                if (e.key === 'Enter') {
                    loginForm.submit();
                }
            });
        });
    }
});
