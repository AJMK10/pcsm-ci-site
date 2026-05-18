/**
 * PCSM-CI — Multilingue FR / EN
 */
const PCSM_I18N = (() => {
  let currentLang = localStorage.getItem('pcsm-lang') || 'fr';

  function t(key) {
    const pack = TRANSLATIONS[currentLang];
    return pack?.[key] ?? TRANSLATIONS.fr[key] ?? key;
  }

  function applyTranslations() {
    document.documentElement.lang = currentLang;

    document.querySelectorAll('[data-i18n]').forEach((el) => {
      const key = el.getAttribute('data-i18n');
      if (!key) return;
      const value = t(key);
      if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
        if (el.hasAttribute('data-i18n-placeholder')) {
          el.placeholder = t(el.getAttribute('data-i18n-placeholder'));
        }
      } else {
        el.textContent = value;
      }
    });

    document.querySelectorAll('[data-i18n-placeholder]').forEach((el) => {
      el.placeholder = t(el.getAttribute('data-i18n-placeholder'));
    });

    document.querySelectorAll('[data-i18n-html]').forEach((el) => {
      el.innerHTML = t(el.getAttribute('data-i18n-html'));
    });

    document.querySelectorAll('[data-i18n-option]').forEach((el) => {
      const key = el.getAttribute('data-i18n-option');
      if (key && el.tagName === 'OPTION') el.textContent = t(key);
    });

    document.querySelectorAll('[data-i18n-aria]').forEach((el) => {
      el.setAttribute('aria-label', t(el.getAttribute('data-i18n-aria')));
    });

    const metaDesc = document.querySelector('meta[name="description"]');
    if (metaDesc) metaDesc.setAttribute('content', t('meta.description'));

    document.title = t('meta.title');

    document.querySelectorAll('.lang-switch__btn').forEach((btn) => {
      const active = btn.dataset.lang === currentLang;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-pressed', active ? 'true' : 'false');
    });

    ['contact-lang', 'newsletter-lang'].forEach((id) => {
      const input = document.getElementById(id);
      if (input) input.value = currentLang;
    });

    document.dispatchEvent(new CustomEvent('pcsm:langchange', { detail: { lang: currentLang } }));
  }

  function setLanguage(lang) {
    if (!TRANSLATIONS[lang]) return;
    currentLang = lang;
    localStorage.setItem('pcsm-lang', lang);
    applyTranslations();
  }

  function initLanguage() {
    document.querySelectorAll('.lang-switch__btn').forEach((btn) => {
      btn.addEventListener('click', () => setLanguage(btn.dataset.lang));
    });
    applyTranslations();
  }

  return { initLanguage, setLanguage, t, getLang: () => currentLang };
})();
