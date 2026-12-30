/* ===========================
   AGRIMIND AI — DASHBOARD JS
=========================== */

// Tab navigation
const navItems   = document.querySelectorAll('.nav-item[data-tab]');
const panels     = document.querySelectorAll('.panel');
const breadcrumb = document.getElementById('breadcrumbActive');

const TAB_LABELS = {
  crop:          'Crop Recommendation',
  yield:         'Yield Prediction',
  price:         'Price Forecast',
  weather:       'Weather Forecast',
  risk:          'Risk Assessment',
  subsidies:     'Subsidies',
  comprehensive: 'Comprehensive Analysis',
  ai:            'AI Assistant',
};

navItems.forEach(item => {
  item.addEventListener('click', e => {
    e.preventDefault();
    const tab = item.dataset.tab;

    // Update nav
    navItems.forEach(n => n.classList.remove('active'));
    item.classList.add('active');

    // Update panels
    panels.forEach(p => p.classList.remove('active'));
    const target = document.getElementById('panel-' + tab);
    if (target) target.classList.add('active');

    // Update breadcrumb
    if (breadcrumb) breadcrumb.textContent = TAB_LABELS[tab] || tab;

    // Close sidebar on mobile
    if (window.innerWidth < 768) {
      sidebar.classList.remove('open');
    }
  });
});

// Sidebar toggle (mobile)
const sidebar      = document.getElementById('sidebar');
const sidebarToggle = document.getElementById('sidebarToggle');

sidebarToggle.addEventListener('click', () => {
  sidebar.classList.toggle('open');
});

// Close sidebar on outside click (mobile)
document.addEventListener('click', e => {
  if (window.innerWidth < 768 &&
      !sidebar.contains(e.target) &&
      !sidebarToggle.contains(e.target)) {
    sidebar.classList.remove('open');
  }
});

// Risk toggles
document.querySelectorAll('.toggle-chip').forEach(chip => {
  chip.addEventListener('click', () => {
    chip.classList.toggle('active');
  });
});

// Doc checkboxes: update visual state
document.querySelectorAll('.doc-check input').forEach(cb => {
  cb.addEventListener('change', () => {
    const parent = cb.closest('.doc-check');
    if (cb.checked) {
      parent.style.borderColor = 'rgba(200,168,75,0.35)';
      parent.style.background  = 'rgba(200,168,75,0.06)';
      parent.style.color       = 'var(--cream)';
    } else {
      parent.style.borderColor = '';
      parent.style.background  = '';
      parent.style.color       = '';
    }
  });
});

// AI Assistant chat
const aiInput    = document.getElementById('aiInput');
const aiSend     = document.getElementById('aiSend');
const aiMessages = document.getElementById('aiMessages');

function appendMsg(text, role = 'bot') {
  const msg = document.createElement('div');
  msg.className = `ai-msg ${role}`;
  msg.innerHTML = `
    <div class="ai-avatar">${role === 'bot' ? '🌾' : '👤'}</div>
    <div class="ai-bubble"></div>
  `;
  const bubble = msg.querySelector('.ai-bubble');
  if (role === 'user') {
    bubble.textContent = text;
  } else {
    bubble.innerHTML = text;
  }
  aiMessages.appendChild(msg);
  aiMessages.scrollTop = aiMessages.scrollHeight;
}

function handleSend() {
  const val = aiInput.value.trim();
  if (!val) return;
  appendMsg(val, 'user');
  aiInput.value = '';

  // Simulate a typed response
  setTimeout(() => {
    const lc = val.toLowerCase();
    let reply = '';

    if (lc.includes('crop') || lc.includes('पीक') || lc.includes('फसल')) {
      reply = 'Based on your soil parameters and local climate, I recommend considering <strong>Soybean</strong> for Kharif season — it performs well with medium nitrogen levels and moderate rainfall. Use the <em>Crop Recommendation</em> tab for a full ranked list with SHAP explanations.';
    } else if (lc.includes('price') || lc.includes('mandi') || lc.includes('भाव') || lc.includes('किंमत')) {
      reply = 'Current rice modal price in Pune mandi is approximately ₹2,100/qtl. My Bi-LSTM model suggests a <strong>4.2% upside</strong> over the next 30 days — consider holding inventory if storage costs permit. Switch to the <em>Price Forecast</em> tab for a full chart.';
    } else if (lc.includes('pm-kisan') || lc.includes('subsidy') || lc.includes('scheme') || lc.includes('अनुदान')) {
      reply = 'You may be eligible for <strong>PM-KISAN</strong> (₹6,000/year), <strong>PMFBY crop insurance</strong>, and the <strong>Soil Health Card Scheme</strong>. Complete the <em>Subsidies</em> section with your Aadhaar and land records for a full eligibility check.';
    } else if (lc.includes('weather') || lc.includes('rain') || lc.includes('पाऊस') || lc.includes('मौसम')) {
      reply = 'Current forecast for your region shows <strong>37°C</strong> with thunderstorm risk this week. Rainfall probability is 65% over the next 7 days — good for Kharif sowing if temperatures moderate. Check the <em>Weather Forecast</em> tab for hourly breakdown.';
    } else if (lc.includes('risk') || lc.includes('जोखीम') || lc.includes('जोखिम')) {
      reply = 'For your current crop-capital profile, the composite <strong>Agricultural Risk Score (ARS)</strong> is estimated at <em>Medium-Low</em>. Main contributor: market price volatility (38% weight). Use the <em>Risk Assessment</em> tab for a full Monte Carlo simulation.';
    } else {
      reply = 'That\'s a great question. Please use the relevant module tab for detailed analysis, or rephrase your query with specific details like crop name, location, or season. I support Marathi (मराठी), Hindi (हिंदी), and English.';
    }

    appendMsg(reply, 'bot');
  }, 900);
}

aiSend.addEventListener('click', handleSend);
aiInput.addEventListener('keydown', e => {
  if (e.key === 'Enter') handleSend();
});

// Form submission feedback (simulate loading state)
document.querySelectorAll('.btn-primary-action').forEach(btn => {
  btn.addEventListener('click', function () {
    const original = this.innerHTML;
    this.innerHTML = `
      <svg width="18" height="18" viewBox="0 0 18 18" fill="none" style="animation: spin 0.8s linear infinite">
        <circle cx="9" cy="9" r="7" stroke="currentColor" stroke-width="2" stroke-dasharray="22 10" stroke-linecap="round"/>
      </svg>
      Processing…
    `;
    this.style.opacity = '0.8';
    this.style.pointerEvents = 'none';

    setTimeout(() => {
      this.innerHTML = original;
      this.style.opacity = '';
      this.style.pointerEvents = '';
    }, 2000);
  });
});

// Add spin keyframe dynamically
const style = document.createElement('style');
style.textContent = '@keyframes spin { to { transform: rotate(360deg); } }';
document.head.appendChild(style);

// Input autofill animation
document.querySelectorAll('input, select').forEach(el => {
  el.addEventListener('focus', function () {
    this.closest('.field')?.querySelector('label')?.style.setProperty('color', 'var(--gold)');
  });
  el.addEventListener('blur', function () {
    this.closest('.field')?.querySelector('label')?.style.setProperty('color', '');
  });
});

// Highlight active sidebar item on section scroll (if applicable)
console.log('%cAgriMind AI Dashboard', 'color:#c8a84b;font-size:18px;font-family:Georgia,serif;font-weight:bold');
console.log('%cAI-Powered Decision Support · Kharif 2025', 'color:#8a8278;font-size:11px');
