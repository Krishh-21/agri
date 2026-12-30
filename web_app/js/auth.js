// Authentication utilities
function checkAuth() {
    const token = localStorage.getItem('token');
    const username = localStorage.getItem('username');
    const loginLink = document.getElementById('loginLink');
    const logoutLink = document.getElementById('logoutLink');
    const userGreeting = document.getElementById('userGreeting');

    if (token) {
        if (loginLink) loginLink.style.display = 'none';
        if (logoutLink) logoutLink.style.display = 'block';
        if (userGreeting) {
            userGreeting.style.display = 'block';
            userGreeting.textContent = `👤 ${username || 'User'}`;
        }
    } else {
        if (loginLink) loginLink.style.display = 'block';
        if (logoutLink) logoutLink.style.display = 'none';
        if (userGreeting) userGreeting.style.display = 'none';
    }
}

function logout() {
    if (typeof showToast === 'function') {
        showToast('Logged out successfully', 'info');
    }
    localStorage.removeItem('token');
    localStorage.removeItem('username');
    setTimeout(() => {
        window.location.href = 'index.html';
    }, 500);
}

function getCurrentUsername() {
    return localStorage.getItem('username') || 'User';
}

// Initialize auth check on page load
document.addEventListener('DOMContentLoaded', () => {
    checkAuth();

        const logoutLink = document.getElementById('logoutLink');
        if (logoutLink) {
            logoutLink.addEventListener('click', (e) => {
                e.preventDefault();
                if (confirm('Are you sure you want to logout?')) {
                    logout();
                }
            });
        }

        // Mobile menu toggle
        const menuToggle = document.getElementById('menuToggle');
        const navMenu = document.getElementById('navMenu');
        
        if (menuToggle && navMenu) {
            menuToggle.addEventListener('click', () => {
                navMenu.classList.toggle('active');
            });
        }

        // Hide hero login button if already logged in
        const heroLoginBtn = document.getElementById('heroLoginBtn');
        const token = localStorage.getItem('token');
        if (heroLoginBtn) {
            if (token) {
                heroLoginBtn.style.display = 'none';
            } else {
                heroLoginBtn.style.display = 'inline-flex';
            }
        }
    });

