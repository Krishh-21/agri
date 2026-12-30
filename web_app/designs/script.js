/* ===========================
   AGRIMIND AI — INTERACTIONS
=========================== */

// NAV: scroll state
const navbar = document.getElementById('navbar');
let lastScroll = 0;

window.addEventListener('scroll', () => {
  const scrollY = window.scrollY;
  if (scrollY > 40) {
    navbar.classList.add('scrolled');
  } else {
    navbar.classList.remove('scrolled');
  }
  lastScroll = scrollY;
});

// NAV: hamburger toggle
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');

hamburger.addEventListener('click', () => {
  const isOpen = mobileMenu.classList.toggle('open');
  hamburger.setAttribute('aria-expanded', isOpen);
  // Animate hamburger
  const spans = hamburger.querySelectorAll('span');
  if (isOpen) {
    spans[0].style.transform = 'translateY(7px) rotate(45deg)';
    spans[1].style.opacity = '0';
    spans[2].style.transform = 'translateY(-7px) rotate(-45deg)';
  } else {
    spans[0].style.transform = '';
    spans[1].style.opacity = '';
    spans[2].style.transform = '';
  }
});

// Close mobile menu on link click
mobileMenu.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => {
    mobileMenu.classList.remove('open');
    const spans = hamburger.querySelectorAll('span');
    spans[0].style.transform = '';
    spans[1].style.opacity = '';
    spans[2].style.transform = '';
  });
});

// REVEAL: Intersection Observer
const revealElements = document.querySelectorAll('.reveal');

const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry, i) => {
    if (entry.isIntersecting) {
      // Stagger siblings in the same parent
      const siblings = Array.from(entry.target.parentElement.querySelectorAll('.reveal:not(.in)'));
      const index = siblings.indexOf(entry.target);
      setTimeout(() => {
        entry.target.classList.add('in');
      }, index * 80);
      revealObserver.unobserve(entry.target);
    }
  });
}, {
  threshold: 0.12,
  rootMargin: '0px 0px -40px 0px'
});

revealElements.forEach(el => revealObserver.observe(el));

// SMOOTH SCROLL: for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function (e) {
    const targetId = this.getAttribute('href');
    if (targetId === '#') return;
    const target = document.querySelector(targetId);
    if (target) {
      e.preventDefault();
      const offset = 80;
      const top = target.getBoundingClientRect().top + window.scrollY - offset;
      window.scrollTo({ top, behavior: 'smooth' });
    }
  });
});

// CARD STACK: subtle parallax on mouse move
const heroVisual = document.querySelector('.hero-visual');
const cards = document.querySelectorAll('.visual-card');

if (heroVisual) {
  document.addEventListener('mousemove', (e) => {
    const { innerWidth, innerHeight } = window;
    const x = (e.clientX / innerWidth - 0.5) * 2;
    const y = (e.clientY / innerHeight - 0.5) * 2;

    cards.forEach((card, i) => {
      const depth = (i + 1) * 3;
      card.style.transform = `
        translateX(${x * depth}px)
        translateY(${y * depth}px)
        ${card.classList.contains('card-back') ? 'rotate(-4deg)' : ''}
        ${card.classList.contains('card-mid') ? 'rotate(3deg)' : ''}
      `;
    });
  });
}

// FLOW STEP: hover highlight active state
const flowSteps = document.querySelectorAll('.flow-step');
flowSteps.forEach(step => {
  step.addEventListener('mouseenter', () => {
    step.style.transition = 'all 0.35s ease';
  });
});

// MODULE CARDS: tilt effect
const moduleCards = document.querySelectorAll('.module-card');

moduleCards.forEach(card => {
  card.addEventListener('mousemove', (e) => {
    const rect = card.getBoundingClientRect();
    const x = (e.clientX - rect.left) / rect.width;
    const y = (e.clientY - rect.top) / rect.height;
    const tiltX = (y - 0.5) * -6;
    const tiltY = (x - 0.5) * 6;
    card.style.transform = `translateY(-4px) rotateX(${tiltX}deg) rotateY(${tiltY}deg)`;
    card.style.transition = 'transform 0.1s ease';
  });
  card.addEventListener('mouseleave', () => {
    card.style.transform = '';
    card.style.transition = 'transform 0.4s ease, border-color 0.35s, box-shadow 0.35s';
  });
});

// ABOUT PILLS: sequential reveal on scroll
const pills = document.querySelectorAll('.about-pill');
const pillObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      pills.forEach((pill, i) => {
        setTimeout(() => {
          pill.style.opacity = '1';
          pill.style.transform = 'translateX(0)';
        }, i * 100);
      });
      pillObserver.disconnect();
    }
  });
}, { threshold: 0.2 });

if (pills.length) {
  pills.forEach(pill => {
    pill.style.opacity = '0';
    pill.style.transform = 'translateX(20px)';
    pill.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
  });
  pillObserver.observe(pills[0]);
}

// STAT NUMBERS: count-up animation
function animateCountUp(el) {
  const text = el.textContent;
  const num = parseFloat(text.replace(/[^0-9.]/g, ''));
  if (isNaN(num)) return;

  const prefix = text.match(/^[^0-9]*/)?.[0] || '';
  const suffix = text.match(/[^0-9.]+$/)?.[0] || '';
  const decimals = (text.includes('.')) ? (text.split('.')[1]?.replace(/[^0-9]/g,'').length || 0) : 0;
  const duration = 1400;
  const start = performance.now();

  function update(now) {
    const elapsed = now - start;
    const progress = Math.min(elapsed / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    const current = num * eased;
    el.textContent = prefix + current.toFixed(decimals) + suffix;
    if (progress < 1) requestAnimationFrame(update);
  }
  requestAnimationFrame(update);
}

const statNums = document.querySelectorAll('.stat-num');
const impactBigs = document.querySelectorAll('.impact-big');

const countObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      animateCountUp(entry.target);
      countObserver.unobserve(entry.target);
    }
  });
}, { threshold: 0.5 });

[...statNums, ...impactBigs].forEach(el => countObserver.observe(el));

// SPARKLINE: animate on load
const sparkline = document.querySelector('.card-sparkline polyline');
if (sparkline) {
  sparkline.style.strokeDasharray = '300';
  sparkline.style.strokeDashoffset = '300';
  sparkline.style.transition = 'stroke-dashoffset 1.5s ease 0.5s';
  setTimeout(() => {
    sparkline.style.strokeDashoffset = '0';
  }, 100);
}

// ACTIVE NAV LINK: highlight based on scroll position
const sections = document.querySelectorAll('section[id]');
const navLinksAll = document.querySelectorAll('.nav-links a');

const sectionObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const id = entry.target.getAttribute('id');
      navLinksAll.forEach(link => {
        link.style.color = '';
        link.style.background = '';
        if (link.getAttribute('href') === `#${id}`) {
          link.style.color = 'var(--gold)';
        }
      });
    }
  });
}, { threshold: 0.4 });

sections.forEach(sec => sectionObserver.observe(sec));

console.log('%cAgriMind AI', 'color: #c8a84b; font-size: 20px; font-weight: bold; font-family: Georgia, serif;');
console.log('%cAI-Driven Decision Support for India\'s Smallholder Farmers', 'color: #9a9285; font-size: 12px;');
