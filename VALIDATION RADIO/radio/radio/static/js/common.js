// Common utility functions
console.log('Common JS loaded');

// Mouse move effect for background
document.addEventListener('mousemove', function(e) {
    document.body.style.setProperty('--mouse-x', e.clientX + 'px');
    document.body.style.setProperty('--mouse-y', e.clientY + 'px');
});

// Logout handler
document.addEventListener('DOMContentLoaded', function() {
    // Handle logout links
    const logoutLinks = document.querySelectorAll('a[href*="logout"]');
    logoutLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            if (confirm('Êtes-vous sûr de vouloir vous déconnecter?')) {
                return true;
            } else {
                e.preventDefault();
                return false;
            }
        });
    });
});
