// Login and Registration
document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('loginForm');
    const registerForm = document.getElementById('registerForm');
    const tabButtons = document.querySelectorAll('.tab-btn');
    
    // Password toggle functionality
    const toggleLoginPassword = document.getElementById('toggleLoginPassword');
    const toggleRegisterPassword = document.getElementById('toggleRegisterPassword');
    const loginPasswordInput = document.getElementById('loginPassword');
    const registerPasswordInput = document.getElementById('registerPassword');
    
    if (toggleLoginPassword && loginPasswordInput) {
        toggleLoginPassword.addEventListener('click', () => {
            const type = loginPasswordInput.getAttribute('type') === 'password' ? 'text' : 'password';
            loginPasswordInput.setAttribute('type', type);
            toggleLoginPassword.textContent = type === 'password' ? '👁️' : '🙈';
        });
    }
    
    if (toggleRegisterPassword && registerPasswordInput) {
        toggleRegisterPassword.addEventListener('click', () => {
            const type = registerPasswordInput.getAttribute('type') === 'password' ? 'text' : 'password';
            registerPasswordInput.setAttribute('type', type);
            toggleRegisterPassword.textContent = type === 'password' ? '👁️' : '🙈';
        });
    }

    // Tab switching
    tabButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const tab = btn.dataset.tab;
            
            tabButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');

            if (tab === 'login') {
                loginForm.classList.add('active');
                registerForm.classList.remove('active');
            } else {
                loginForm.classList.remove('active');
                registerForm.classList.add('active');
            }
        });
    });

    // Login form
    if (loginForm) {
        loginForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const errorDiv = document.getElementById('loginError');
            const submitBtn = loginForm.querySelector('button[type="submit"]');
            errorDiv.textContent = '';
            errorDiv.className = 'error-message';
            
            // Disable button and show loading
            const originalText = submitBtn.textContent;
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<span class="spinner" style="width: 20px; height: 20px; border-width: 2px; display: inline-block; margin-right: 8px;"></span> Logging in...';

            const username = document.getElementById('loginUsername').value.trim();
            const password = document.getElementById('loginPassword').value;

            if (!username || !password) {
                errorDiv.textContent = 'Please fill in all fields';
                errorDiv.className = 'error-message';
                submitBtn.disabled = false;
                submitBtn.textContent = originalText;
                return;
            }

            try {
                // Check if backend is reachable first
                try {
                    const API_BASE_URL = 'http://localhost:8000';
                    const healthCheck = await fetch(`${API_BASE_URL}/health`);
                    if (!healthCheck.ok) {
                        throw new Error('Backend server is not responding. Please ensure it is running on port 8000.');
                    }
                } catch (healthError) {
                    errorDiv.innerHTML = '<span style="color: var(--error-color);">✕</span> Cannot connect to server. Please ensure the backend is running on port 8000.<br><small>Start it with: cd backend_api && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000</small>';
                    errorDiv.className = 'error-message';
                    submitBtn.disabled = false;
                    submitBtn.innerHTML = originalText;
                    return;
                }
                
                const result = await api.login(username, password);
                
                // Show success message
                errorDiv.innerHTML = '<span style="color: var(--success-color);">✓</span> Login successful! Redirecting...';
                errorDiv.className = 'success-message';
                
                // Show toast notification
                if (typeof showToast === 'function') {
                    showToast('Login successful! Welcome back!', 'success');
                } else {
                    // Fallback if toast not loaded
                    console.log('Login successful');
                }
                
                // Store user info
                if (result.access_token) {
                    localStorage.setItem('token', result.access_token);
                    localStorage.setItem('username', username);
                }
                
                // Check for redirect parameter
                const urlParams = new URLSearchParams(window.location.search);
                const redirect = urlParams.get('redirect');
                
                // Redirect after short delay
                setTimeout(() => {
                    if (redirect) {
                        window.location.href = redirect;
                    } else {
                        window.location.href = 'index.html';
                    }
                }, 1000);
            } catch (error) {
                let errorMsg = 'Login failed. Please check your credentials.';
                
                // Parse error message
                if (error.message) {
                    errorMsg = error.message;
                } else if (error.detail) {
                    errorMsg = error.detail;
                }
                
                errorDiv.innerHTML = `<span style="color: var(--error-color);">✕</span> ${errorMsg}`;
                errorDiv.className = 'error-message';
                
                // Show toast notification
                if (typeof showToast === 'function') {
                    showToast(errorMsg, 'error');
                }
                
                // Shake animation on error
                loginForm.style.animation = 'shake 0.5s';
                setTimeout(() => {
                    loginForm.style.animation = '';
                }, 500);
                
                submitBtn.disabled = false;
                submitBtn.innerHTML = originalText;
            }
        });
    }

    // Register form
    if (registerForm) {
        registerForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const errorDiv = document.getElementById('registerError');
            const submitBtn = registerForm.querySelector('button[type="submit"]');
            errorDiv.textContent = '';
            errorDiv.className = 'error-message';

            // Disable button and show loading
            const originalText = submitBtn.textContent;
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<span class="spinner" style="width: 20px; height: 20px; border-width: 2px; display: inline-block; margin-right: 8px;"></span> Registering...';

            const userData = {
                username: document.getElementById('registerUsername').value.trim(),
                email: document.getElementById('registerEmail').value.trim(),
                password: document.getElementById('registerPassword').value,
                full_name: document.getElementById('registerFullName').value.trim() || null,
            };

            // Validation
            if (!userData.username || !userData.email || !userData.password) {
                errorDiv.textContent = 'Please fill in all required fields';
                errorDiv.className = 'error-message';
                submitBtn.disabled = false;
                submitBtn.textContent = originalText;
                return;
            }

            if (userData.password.length < 6) {
                errorDiv.textContent = 'Password must be at least 6 characters';
                errorDiv.className = 'error-message';
                submitBtn.disabled = false;
                submitBtn.textContent = originalText;
                return;
            }

            try {
                await api.register(userData);
                
                // Show success message
                errorDiv.innerHTML = '<span style="color: var(--success-color);">✓</span> Registration successful! Logging you in...';
                errorDiv.className = 'success-message';
                
                // Show toast notification
                if (typeof showToast === 'function') {
                    showToast('Registration successful! Welcome!', 'success');
                }
                
                // Auto login after registration
                try {
                    const loginResult = await api.login(userData.username, userData.password);
                    
                    if (loginResult.access_token) {
                        localStorage.setItem('token', loginResult.access_token);
                        localStorage.setItem('username', userData.username);
                    }
                    
                    setTimeout(() => {
                        window.location.href = 'index.html';
                    }, 1000);
                } catch (loginError) {
                    errorDiv.innerHTML = '<span style="color: var(--success-color);">✓</span> Registration successful! Please login.';
                    errorDiv.className = 'success-message';
                    
                    // Switch to login tab
                    const loginTab = document.querySelector('.tab-btn[data-tab="login"]');
                    if (loginTab) {
                        loginTab.click();
                    }
                    
                    // Pre-fill username
                    const loginUsernameInput = document.getElementById('loginUsername');
                    if (loginUsernameInput) {
                        loginUsernameInput.value = userData.username;
                        loginUsernameInput.focus();
                    }
                    
                    submitBtn.disabled = false;
                    submitBtn.innerHTML = originalText;
                }
            } catch (error) {
                let errorMsg = 'Registration failed. Please try again.';
                
                // Parse error message
                if (error.message) {
                    errorMsg = error.message;
                } else if (error.detail) {
                    errorMsg = error.detail;
                }
                
                errorDiv.innerHTML = `<span style="color: var(--error-color);">✕</span> ${errorMsg}`;
                errorDiv.className = 'error-message';
                
                // Show toast notification
                if (typeof showToast === 'function') {
                    showToast(errorMsg, 'error');
                }
                
                // Shake animation on error
                registerForm.style.animation = 'shake 0.5s';
                setTimeout(() => {
                    registerForm.style.animation = '';
                }, 500);
                
                submitBtn.disabled = false;
                submitBtn.innerHTML = originalText;
            }
        });
    }
});

