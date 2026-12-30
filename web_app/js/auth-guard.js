// Authentication Guard - Protect routes that require login
function requireAuth() {
    const token = localStorage.getItem('token');
    
    if (!token) {
        // Show message
        if (typeof showToast === 'function') {
            showToast('Please login to access this feature', 'warning');
        } else {
            alert('Please login to access this feature');
        }
        
        // Redirect to login
        setTimeout(() => {
            window.location.href = 'login.html?redirect=' + encodeURIComponent(window.location.pathname);
        }, 1500);
        
        return false;
    }
    
    return true;
}

// Check auth on page load for protected pages
document.addEventListener('DOMContentLoaded', () => {
    // List of protected pages (pages that require login)
    const protectedPages = [
        'crop-recommendation.html',
        'yield-predictor.html',
        'price-forecast.html',
        'fields.html'
    ];
    
    const currentPage = window.location.pathname.split('/').pop();
    
    if (protectedPages.includes(currentPage)) {
        if (!requireAuth()) {
            // Stop page rendering if not authenticated
            document.body.innerHTML = `
                <div style="display: flex; align-items: center; justify-content: center; min-height: 100vh; flex-direction: column; gap: 1rem;">
                    <div class="spinner-large"></div>
                    <p style="font-size: 1.2rem; color: var(--text-color);">Redirecting to login...</p>
                </div>
            `;
        }
    }
});

