/* ===========================
   AGRIMIND AI — PROFILE JS
=========================== */

// TAB SWITCHING
const ptabs    = document.querySelectorAll('.ptab');
const psections = document.querySelectorAll('.psection');

ptabs.forEach(tab => {
  tab.addEventListener('click', () => {
    const target = tab.dataset.section;
    ptabs.forEach(t => t.classList.remove('active'));
    psections.forEach(s => s.classList.remove('active'));
    tab.classList.add('active');
    const sec = document.getElementById('section-' + target);
    if (sec) sec.classList.add('active');
  });
});

// SIDEBAR TOGGLE (mobile — reuses dashboard.js)
const sidebarToggle = document.getElementById('sidebarToggle');
const sidebar = document.getElementById('sidebar');
if (sidebarToggle && sidebar) {
  sidebarToggle.addEventListener('click', () => sidebar.classList.toggle('open'));
  document.addEventListener('click', e => {
    if (window.innerWidth < 768 && !sidebar.contains(e.target) && !sidebarToggle.contains(e.target)) {
      sidebar.classList.remove('open');
    }
  });
}

// EDIT / CANCEL TOGGLE
function setupEditToggle(editBtnId, viewId, formId) {
  const editBtn = document.getElementById(editBtnId);
  const viewEl  = document.getElementById(viewId);
  const formEl  = document.getElementById(formId);
  if (!editBtn || !viewEl || !formEl) return;

  editBtn.addEventListener('click', () => {
    viewEl.style.display = 'none';
    formEl.classList.remove('hidden');
    editBtn.style.display = 'none';
  });

  const cancelBtn = formEl.querySelector('.btn-cancel');
  if (cancelBtn) {
    cancelBtn.addEventListener('click', () => {
      formEl.classList.add('hidden');
      viewEl.style.display = '';
      editBtn.style.display = '';
    });
  }

  const saveBtn = formEl.querySelector('.btn-save');
  if (saveBtn) {
    saveBtn.addEventListener('click', () => {
      formEl.classList.add('hidden');
      viewEl.style.display = '';
      editBtn.style.display = '';
      showToast();
    });
  }
}

setupEditToggle('editPersonal',  'personalView',  'personalForm');
setupEditToggle('editFarm',      'farmView',      'farmForm');
setupEditToggle('editFinancial', 'financialView', 'financialForm');

// SAVE TOAST
function showToast() {
  const toast = document.getElementById('saveToast');
  if (!toast) return;
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 3000);
}

// Preferences save
document.querySelectorAll('.btn-save').forEach(btn => {
  if (!btn.closest('form') && !btn.closest('.edit-form')) {
    btn.addEventListener('click', showToast);
  }
});

// AADHAAR REVEAL
document.querySelectorAll('.reveal-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const val = btn.closest('.info-value');
    if (!val) return;
    if (btn.dataset.revealed === 'true') {
      val.querySelector('.masked-num') && (val.querySelector('.masked-num').textContent = 'XXXX XXXX 3421');
      btn.textContent = '👁';
      btn.dataset.revealed = 'false';
    } else {
      const numEl = document.createElement('span');
      numEl.className = 'masked-num';
      numEl.textContent = '1234 5678 3421';
      const existing = val.querySelector('.masked-num');
      existing ? (existing.textContent = '1234 5678 3421') : val.prepend(numEl);
      btn.textContent = '🙈';
      btn.dataset.revealed = 'true';
    }
  });
});

// INCOME BAR ANIMATION on scroll
const bars = document.querySelectorAll('.ibc-bar-fill');
const barObserver = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      bars.forEach(bar => {
        const target = bar.style.width;
        bar.style.width = '0%';
        setTimeout(() => bar.style.width = target, 50);
      });
      barObserver.disconnect();
    }
  });
}, { threshold: 0.3 });
const incomeCard = document.querySelector('.income-bar-card');
if (incomeCard) barObserver.observe(incomeCard);

// TOGGLE SWITCHES accessibility
document.querySelectorAll('.toggle input[type="checkbox"]').forEach(cb => {
  cb.addEventListener('change', () => {
    // Visual handled by CSS :checked; log change
    const label = cb.closest('.pref-toggle-row')?.querySelector('.pref-label')?.textContent;
    console.log(`Toggle: ${label} → ${cb.checked ? 'ON' : 'OFF'}`);
  });
});

// RISK APPETITE colour update live
const riskSelect = document.querySelector('#financialForm select');
if (riskSelect) {
  riskSelect.addEventListener('change', () => {
    const badge = document.querySelector('.risk-badge');
    if (!badge) return;
    badge.className = 'risk-badge ' + riskSelect.value.toLowerCase();
    badge.textContent = riskSelect.value;
  });
}

// AVATAR initial from name
const avatarEl = document.getElementById('avatarMain');
const nameEl   = document.getElementById('displayName');
if (avatarEl && nameEl) {
  const initials = nameEl.textContent.trim().split(' ').map(w => w[0]).join('').slice(0, 2).toUpperCase();
  avatarEl.textContent = initials;
}

// Session revoke
document.querySelectorAll('.session-revoke').forEach(btn => {
  btn.addEventListener('click', () => {
    const item = btn.closest('.session-item');
    if (item) {
      item.style.opacity = '0';
      item.style.transform = 'translateX(16px)';
      item.style.transition = 'all 0.3s ease';
      setTimeout(() => item.remove(), 350);
    }
  });
});

// Delete account confirmation
const deleteBtn = document.querySelector('.btn-danger-solid');
if (deleteBtn) {
  deleteBtn.addEventListener('click', () => {
    if (confirm('Are you sure you want to permanently delete your account? This cannot be undone.')) {
      alert('Account deletion request submitted. You will receive a confirmation email.');
    }
  });
}

console.log('%cAgriMind AI · Profile', 'color:#c8a84b;font-size:14px;font-family:Georgia,serif');
