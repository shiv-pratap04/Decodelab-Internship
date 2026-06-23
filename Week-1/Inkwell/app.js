/* =============================================
   INKWELL — app.js
   DecodeLabs Project 1 | Responsive Blog UI
   ============================================= */

'use strict';

/* ---- DOM references ---- */
const header          = document.getElementById('siteHeader');
const hamburger       = document.getElementById('hamburger');
const mobileMenu      = document.getElementById('mobileMenu');
const searchToggle    = document.getElementById('searchToggle');
const searchBox       = document.getElementById('searchBox');
const searchInput     = document.getElementById('searchInput');
const searchClear     = document.getElementById('searchClear');
const mobileSearch    = document.getElementById('mobileSearchInput');
const categoryBar     = document.getElementById('categoryBar');
const articlesGrid    = document.getElementById('articlesGrid');
const noResults       = document.getElementById('noResults');
const headerSubBtn    = document.getElementById('headerSubscribeBtn');
const viewAllBtn      = document.getElementById('viewAllBtn');
const trendingList    = document.getElementById('trendingList');
const tagsCloud       = document.getElementById('tagsCloud');
const authorsList     = document.getElementById('authorsList');
const modalOverlay    = document.getElementById('modalOverlay');
const modalClose      = document.getElementById('modalClose');
const modalEmail      = document.getElementById('modalEmail');
const modalBtn        = document.getElementById('modalBtn');
const newsletterEmail = document.getElementById('newsletterEmail');
const newsletterBtn   = document.getElementById('newsletterBtn');
const toast           = document.getElementById('toast');
const toastMsg        = document.getElementById('toastMsg');

/* ---- State ---- */
let toastTimer   = null;
let activeSearch = '';
let activeCat    = 'all';

/* ============================================================
   STICKY HEADER — add shadow on scroll
   ============================================================ */
window.addEventListener('scroll', () => {
  header.classList.toggle('scrolled', window.scrollY > 10);
}, { passive: true });

/* ============================================================
   HAMBURGER MENU
   ============================================================ */
hamburger.addEventListener('click', () => {
  const isOpen = mobileMenu.classList.toggle('open');
  hamburger.classList.toggle('open', isOpen);
  hamburger.setAttribute('aria-expanded', isOpen);
  mobileMenu.setAttribute('aria-hidden', !isOpen);

  if (isOpen) {
    // focus the first link for accessibility
    const firstLink = mobileMenu.querySelector('.mobile-link');
    if (firstLink) firstLink.focus();
  }
});

// Close mobile menu on nav-link click
mobileMenu.querySelectorAll('.mobile-link').forEach(link => {
  link.addEventListener('click', closeMobileMenu);
});

function closeMobileMenu() {
  mobileMenu.classList.remove('open');
  hamburger.classList.remove('open');
  hamburger.setAttribute('aria-expanded', 'false');
  mobileMenu.setAttribute('aria-hidden', 'true');
}

/* ============================================================
   SEARCH — desktop
   ============================================================ */
searchToggle.addEventListener('click', () => {
  const isOpen = searchBox.classList.toggle('open');
  if (isOpen) {
    searchInput.focus();
  } else {
    clearSearch();
  }
});

searchInput.addEventListener('input', () => {
  activeSearch = searchInput.value.trim().toLowerCase();
  filterArticles();
});

searchClear.addEventListener('click', () => {
  clearSearch();
  searchBox.classList.remove('open');
});

// Close search on Escape
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') {
    clearSearch();
    searchBox.classList.remove('open');
    closeMobileMenu();
    closeModal();
  }
});

/* ============================================================
   SEARCH — mobile
   ============================================================ */
mobileSearch.addEventListener('input', () => {
  activeSearch = mobileSearch.value.trim().toLowerCase();
  searchInput.value = mobileSearch.value; // keep in sync
  filterArticles();
});

/* ============================================================
   CATEGORY FILTER
   ============================================================ */
categoryBar.addEventListener('click', e => {
  const pill = e.target.closest('.cat-pill');
  if (!pill) return;

  categoryBar.querySelectorAll('.cat-pill').forEach(p => {
    p.classList.remove('active');
    p.setAttribute('aria-selected', 'false');
  });

  pill.classList.add('active');
  pill.setAttribute('aria-selected', 'true');
  activeCat = pill.dataset.cat;
  filterArticles();
});

/* ============================================================
   FILTER ARTICLES (category + search combined)
   ============================================================ */
function filterArticles() {
  const cards = articlesGrid.querySelectorAll('.card');
  let visibleCount = 0;

  cards.forEach(card => {
    const cat   = card.dataset.category;
    const title = card.querySelector('.card-title').textContent.toLowerCase();
    const excerpt = card.querySelector('.card-excerpt')
      ? card.querySelector('.card-excerpt').textContent.toLowerCase()
      : '';

    const catMatch    = activeCat === 'all' || cat === activeCat;
    const searchMatch = !activeSearch || title.includes(activeSearch) || excerpt.includes(activeSearch);
    const visible     = catMatch && searchMatch;

    card.style.display = visible ? '' : 'none';

    if (visible) {
      // Re-trigger entrance animation
      card.style.animation = 'none';
      card.offsetHeight; // reflow
      card.style.animation = '';
      visibleCount++;
    }
  });

  noResults.classList.toggle('hidden', visibleCount > 0);
}

function clearSearch() {
  searchInput.value   = '';
  mobileSearch.value  = '';
  activeSearch        = '';
  filterArticles();
}

/* ============================================================
   CARDS — click handler
   ============================================================ */
articlesGrid.addEventListener('click', e => {
  const card = e.target.closest('.card');
  if (card) {
    const title = card.querySelector('.card-title').textContent;
    showToast(`Opening: "${truncate(title, 40)}"…`);
  }
});

articlesGrid.addEventListener('keydown', e => {
  if (e.key === 'Enter' || e.key === ' ') {
    const card = e.target.closest('.card');
    if (card) card.click();
  }
});

/* ============================================================
   TRENDING — click
   ============================================================ */
trendingList.addEventListener('click', e => {
  const item = e.target.closest('.trending-item');
  if (item) {
    const title = item.querySelector('.trend-title').textContent;
    showToast(`Opening: "${truncate(title, 38)}"…`);
  }
});

/* ============================================================
   TAGS — click
   ============================================================ */
tagsCloud.addEventListener('click', e => {
  const tag = e.target.closest('.tag');
  if (!tag) return;

  tagsCloud.querySelectorAll('.tag').forEach(t => t.classList.remove('active'));
  tag.classList.add('active');

  const tagText = tag.textContent.trim();
  showToast(`Filtering by #${tagText}`);
});

/* ============================================================
   AUTHORS — click
   ============================================================ */
authorsList.addEventListener('click', e => {
  const row = e.target.closest('.author-row');
  if (row) {
    const name = row.querySelector('.author-name').textContent;
    showToast(`Viewing ${name}'s profile`);
  }
});

/* ============================================================
   VIEW ALL BUTTON
   ============================================================ */
viewAllBtn.addEventListener('click', () => {
  showToast('Loading all articles…');
});

/* ============================================================
   SUBSCRIBE MODAL
   ============================================================ */
function openModal() {
  modalOverlay.classList.add('open');
  modalOverlay.setAttribute('aria-hidden', 'false');
  modalEmail.focus();
}

function closeModal() {
  modalOverlay.classList.remove('open');
  modalOverlay.setAttribute('aria-hidden', 'true');
}

headerSubBtn.addEventListener('click', openModal);

// Close on overlay backdrop click
modalOverlay.addEventListener('click', e => {
  if (e.target === modalOverlay) closeModal();
});

modalClose.addEventListener('click', closeModal);

modalBtn.addEventListener('click', () => {
  const email = modalEmail.value.trim();
  if (!isValidEmail(email)) {
    showToast('Please enter a valid email address.');
    modalEmail.focus();
    return;
  }
  closeModal();
  showToast('Subscribed! Welcome to Inkwell 🎉');
  modalEmail.value = '';
});

/* ============================================================
   SIDEBAR NEWSLETTER
   ============================================================ */
newsletterBtn.addEventListener('click', () => {
  const email = newsletterEmail.value.trim();
  if (!isValidEmail(email)) {
    showToast('Please enter a valid email address.');
    newsletterEmail.focus();
    return;
  }
  newsletterEmail.value = '';
  showToast('Subscribed! Check your inbox 🎉');
});

newsletterEmail.addEventListener('keydown', e => {
  if (e.key === 'Enter') newsletterBtn.click();
});

/* ============================================================
   SOCIAL BUTTONS
   ============================================================ */
document.querySelectorAll('.social-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    const label = btn.getAttribute('aria-label') || btn.textContent;
    showToast(`Opening ${label}…`);
  });
});

/* ============================================================
   HERO READ MORE
   ============================================================ */
document.getElementById('heroReadMore').addEventListener('click', e => {
  e.preventDefault();
  showToast('Opening featured article…');
});

/* ============================================================
   TOAST
   ============================================================ */
function showToast(message) {
  toastMsg.textContent = message;
  toast.classList.add('show');

  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    toast.classList.remove('show');
  }, 2800);
}

/* ============================================================
   UTILS
   ============================================================ */
function isValidEmail(email) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
}

function truncate(str, max) {
  return str.length > max ? str.slice(0, max).trimEnd() + '…' : str;
}

/* ============================================================
   INIT — highlight current nav link on load
   ============================================================ */
(function initNavActive() {
  const links = document.querySelectorAll('.nav-link');
  links.forEach(link => {
    link.addEventListener('click', function () {
      links.forEach(l => l.classList.remove('active'));
      this.classList.add('active');
    });
  });
})();
