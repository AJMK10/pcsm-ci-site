/**
 * PCSM-CI — Site vitrine
 */

document.addEventListener('DOMContentLoaded', () => {
  initLoader();
  initLogo();
  initHeader();
  initNav();
  initReveal();
  initCounter();
  initTestimonials();
  initGallery();
  initForms();
  initYear();
});

function initLoader() {
  const loader = document.getElementById('loader');
  window.addEventListener('load', () => {
    setTimeout(() => loader?.classList.add('hidden'), 600);
  });
  setTimeout(() => loader?.classList.add('hidden'), 3000);
}

function initLogo() {
  const logos = document.querySelectorAll('.site-logo');
  if (!logos.length) return;

  const extensions = ['png', 'jpg', 'jpeg', 'svg', 'webp'];
  const baseNames = ['log', 'logo'];

  function tryLoad(img, nameIndex = 0, extIndex = 0) {
    if (img.classList.contains('is-loaded') && img.complete && img.naturalWidth > 0) return;
    if (nameIndex >= baseNames.length) return;

    const src = `images/logo/${baseNames[nameIndex]}.${extensions[extIndex]}`;
    const test = new Image();
    test.onload = () => {
      img.src = src;
      img.classList.add('is-loaded');
    };
    test.onerror = () => {
      if (extIndex + 1 < extensions.length) tryLoad(img, nameIndex, extIndex + 1);
      else tryLoad(img, nameIndex + 1, 0);
    };
    test.src = src;
  }

  logos.forEach((img) => {
    if (img.complete && img.naturalWidth > 0) {
      img.classList.add('is-loaded');
    } else {
      img.addEventListener('load', () => img.classList.add('is-loaded'));
      img.addEventListener('error', () => tryLoad(img));
    }
  });
}

function initHeader() {
  const header = document.getElementById('header');
  const onScroll = () => {
    header?.classList.toggle('is-scrolled', window.scrollY > 24);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
}

function initNav() {
  const toggle = document.getElementById('nav-toggle');
  const menu = document.getElementById('nav-menu');
  const backdrop = document.getElementById('nav-backdrop');
  const page = (window.location.pathname.split('/').pop() || 'index.html').toLowerCase();

  const standaloneNav = { 'contact.html': 'contact.html', 'faq.html': 'faq.html' };
  if (standaloneNav[page]) {
    document.querySelectorAll('.topbar__link').forEach((link) => {
      const href = link.getAttribute('href') || '';
      link.classList.toggle('active', href.includes(standaloneNav[page]));
    });
  }

  const links = document.querySelectorAll('.topbar__link[href^="#"]');
  const sections = document.querySelectorAll('section[id]');

  function closeMenu() {
    menu?.classList.remove('open');
    toggle?.classList.remove('active');
    toggle?.setAttribute('aria-expanded', 'false');
    backdrop?.classList.remove('is-visible');
    backdrop?.setAttribute('hidden', '');
    document.body.style.overflow = '';
  }

  function openMenu() {
    menu?.classList.add('open');
    toggle?.classList.add('active');
    toggle?.setAttribute('aria-expanded', 'true');
    backdrop?.removeAttribute('hidden');
    backdrop?.classList.add('is-visible');
    document.body.style.overflow = 'hidden';
  }

  toggle?.addEventListener('click', () => {
    if (menu?.classList.contains('open')) closeMenu();
    else openMenu();
  });

  backdrop?.addEventListener('click', closeMenu);

  document.querySelectorAll('.topbar__link').forEach((link) => {
    link.addEventListener('click', () => closeMenu());
  });

  if (!standaloneNav[page] && links.length && sections.length) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const id = entry.target.getAttribute('id');
            links.forEach((l) => {
              l.classList.toggle('active', l.getAttribute('href') === `#${id}`);
            });
          }
        });
      },
      { rootMargin: '-40% 0px -55% 0px' }
    );

    sections.forEach((s) => observer.observe(s));
  }
}

function initReveal() {
  const reveals = document.querySelectorAll('.reveal');
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
  );
  reveals.forEach((el) => observer.observe(el));
}

function initCounter() {
  const counters = document.querySelectorAll('[data-count]');
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const el = entry.target;
        const target = parseInt(el.dataset.count, 10);
        const duration = 1500;
        const start = performance.now();

        const animate = (now) => {
          const progress = Math.min((now - start) / duration, 1);
          const eased = 1 - Math.pow(1 - progress, 3);
          el.textContent = Math.floor(target * eased);
          if (progress < 1) requestAnimationFrame(animate);
          else el.textContent = target;
        };

        requestAnimationFrame(animate);
        observer.unobserve(el);
      });
    },
    { threshold: 0.5 }
  );
  counters.forEach((c) => observer.observe(c));
}

function initTestimonials() {
  const track = document.getElementById('testimonials-track');
  const prev = document.getElementById('testimonial-prev');
  const next = document.getElementById('testimonial-next');
  const dotsContainer = document.getElementById('testimonials-dots');
  if (!track) return;

  const slides = track.querySelectorAll('.testimonial');
  let current = 0;
  let autoplay;

  slides.forEach((_, i) => {
    const dot = document.createElement('button');
    dot.className = `testimonials__dot${i === 0 ? ' active' : ''}`;
    dot.setAttribute('aria-label', `Témoignage ${i + 1}`);
    dot.addEventListener('click', () => goTo(i));
    dotsContainer?.appendChild(dot);
  });

  const dots = dotsContainer?.querySelectorAll('.testimonials__dot');

  function goTo(index) {
    current = (index + slides.length) % slides.length;
    track.style.transform = `translateX(-${current * 100}%)`;
    dots?.forEach((d, i) => d.classList.toggle('active', i === current));
  }

  prev?.addEventListener('click', () => goTo(current - 1));
  next?.addEventListener('click', () => goTo(current + 1));

  function startAutoplay() {
    autoplay = setInterval(() => goTo(current + 1), 6000);
  }

  function stopAutoplay() {
    clearInterval(autoplay);
  }

  track.parentElement?.addEventListener('mouseenter', stopAutoplay);
  track.parentElement?.addEventListener('mouseleave', startAutoplay);
  startAutoplay();

  let touchStart = 0;
  track.addEventListener('touchstart', (e) => {
    touchStart = e.touches[0].clientX;
  }, { passive: true });

  track.addEventListener('touchend', (e) => {
    const diff = touchStart - e.changedTouches[0].clientX;
    if (Math.abs(diff) > 50) goTo(diff > 0 ? current + 1 : current - 1);
  }, { passive: true });
}

/* Galerie — filtres + lightbox */
function initGallery() {
  const cards = Array.from(document.querySelectorAll('.gallery__card'));
  const filters = document.querySelectorAll('.gallery__filter');
  const lightbox = document.getElementById('lightbox');
  const content = document.getElementById('lightbox-content');
  const counter = document.getElementById('lightbox-counter');
  const closeBtn = document.getElementById('lightbox-close');
  const prevBtn = document.getElementById('lightbox-prev');
  const nextBtn = document.getElementById('lightbox-next');

  if (!cards.length) return;

  cards.forEach((card) => {
    const img = card.querySelector('img');
    img?.addEventListener('error', () => {
      img.setAttribute('data-error', 'true');
      img.alt = img.alt || 'Image non disponible';
    }, { once: true });
  });

  let visibleCards = [...cards];
  let currentIndex = 0;

  filters.forEach((btn) => {
    btn.addEventListener('click', () => {
      const filter = btn.dataset.filter;
      filters.forEach((b) => {
        b.classList.toggle('is-active', b === btn);
        b.setAttribute('aria-selected', b === btn ? 'true' : 'false');
      });

      cards.forEach((card) => {
        const show = filter === 'all' || card.dataset.category === filter;
        card.classList.toggle('is-hidden', !show);
      });

      visibleCards = cards.filter((c) => !c.classList.contains('is-hidden'));
    });
  });

  function openLightbox(index) {
    if (!visibleCards.length) return;
    currentIndex = ((index % visibleCards.length) + visibleCards.length) % visibleCards.length;
    const card = visibleCards[currentIndex];
    const img = card.querySelector('img');
    const title = card.querySelector('.gallery__card-body h3')?.textContent || '';
    const desc = card.querySelector('.gallery__card-body p')?.textContent || '';

    if (content && img) {
      content.innerHTML = `
        <img src="${img.src}" alt="${img.alt}">
        <h4>${title}</h4>
        <p>${desc}</p>
      `;
    }
    if (counter) {
      counter.textContent = `${currentIndex + 1} / ${visibleCards.length}`;
    }
    lightbox?.classList.add('active');
    lightbox?.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    lightbox?.classList.remove('active');
    lightbox?.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  cards.forEach((card) => {
    const open = () => {
      visibleCards = cards.filter((c) => !c.classList.contains('is-hidden'));
      const idx = visibleCards.indexOf(card);
      openLightbox(idx >= 0 ? idx : 0);
    };
    card.addEventListener('click', open);
    card.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        open();
      }
    });
  });

  prevBtn?.addEventListener('click', (e) => {
    e.stopPropagation();
    openLightbox(currentIndex - 1);
  });

  nextBtn?.addEventListener('click', (e) => {
    e.stopPropagation();
    openLightbox(currentIndex + 1);
  });

  closeBtn?.addEventListener('click', closeLightbox);
  lightbox?.addEventListener('click', (e) => {
    if (e.target === lightbox) closeLightbox();
  });

  document.addEventListener('keydown', (e) => {
    if (!lightbox?.classList.contains('active')) return;
    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowLeft') openLightbox(currentIndex - 1);
    if (e.key === 'ArrowRight') openLightbox(currentIndex + 1);
  });
}

const FORM_MSG = {
  fr: {
    'form.error.required': 'Veuillez remplir tous les champs obligatoires.',
    'form.error.network': 'Erreur réseau. Vérifiez votre connexion et réessayez.',
    'form.sending': 'Envoi en cours...',
    'contact.send': 'Envoyer le message',
    'newsletter.btn': "S'abonner",
  },
  en: {
    'form.error.required': 'Please fill in all required fields.',
    'form.error.network': 'Network error. Check your connection and try again.',
    'form.sending': 'Sending...',
    'contact.send': 'Send message',
    'newsletter.btn': 'Subscribe',
  },
};

function getPageLang() {
  if (typeof PCSM_GT !== 'undefined') return PCSM_GT.getSelectedLang() === 'en' ? 'en' : 'fr';
  return 'fr';
}

function t(key) {
  const lang = getPageLang();
  return FORM_MSG[lang]?.[key] ?? FORM_MSG.fr[key] ?? key;
}

async function postForm(url, formData) {
  const res = await fetch(url, { method: 'POST', body: formData });
  const data = await res.json().catch(() => null);
  if (!data) throw new Error('invalid_json');
  return { ok: res.ok, data };
}

function initForms() {
  const contactForm = document.getElementById('contact-form');
  const newsletterForm = document.getElementById('newsletter-form');
  const contactSubmit = document.getElementById('contact-submit');
  const newsletterSubmit = document.getElementById('newsletter-submit');

  contactForm?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const feedback = document.getElementById('form-feedback');
    if (!contactForm.checkValidity()) {
      feedback.textContent = t('form.error.required');
      feedback.className = 'form-feedback error';
      return;
    }

    const formData = new FormData(contactForm);
    formData.set('lang', getPageLang());
    if (contactSubmit) {
      contactSubmit.disabled = true;
      const label = contactSubmit.querySelector('[data-i18n]');
      if (label) label.textContent = t('form.sending');
    }

    try {
      const { ok, data } = await postForm('api/contact.php', formData);
      feedback.textContent = data.message;
      feedback.className = `form-feedback ${ok && data.success ? 'success' : 'error'}`;
      if (ok && data.success) contactForm.reset();
    } catch {
      feedback.textContent = t('form.error.network');
      feedback.className = 'form-feedback error';
    } finally {
      if (contactSubmit) {
        contactSubmit.disabled = false;
        const label = contactSubmit.querySelector('[data-i18n]');
        if (label) label.textContent = t('contact.send');
      }
      setTimeout(() => {
        feedback.textContent = '';
        feedback.className = 'form-feedback';
      }, 6000);
    }
  });

  newsletterForm?.addEventListener('submit', async (e) => {
    e.preventDefault();
    const feedback = document.getElementById('newsletter-feedback');
    if (!newsletterForm.checkValidity()) {
      feedback.textContent = t('form.error.required');
      feedback.className = 'newsletter__feedback error';
      return;
    }

    const formData = new FormData(newsletterForm);
    formData.set('lang', getPageLang());
    if (newsletterSubmit) {
      newsletterSubmit.disabled = true;
      newsletterSubmit.textContent = t('form.sending');
    }

    try {
      const { ok, data } = await postForm('api/newsletter.php', formData);
      feedback.textContent = data.message;
      feedback.className = `newsletter__feedback ${ok && data.success ? 'success' : 'error'}`;
      if (ok && data.success) newsletterForm.reset();
    } catch {
      feedback.textContent = t('form.error.network');
      feedback.className = 'newsletter__feedback error';
    } finally {
      if (newsletterSubmit) {
        newsletterSubmit.disabled = false;
        newsletterSubmit.textContent = t('newsletter.btn');
      }
      setTimeout(() => { feedback.textContent = ''; feedback.className = 'newsletter__feedback'; }, 6000);
    }
  });
}

function initYear() {
  const yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();
}
