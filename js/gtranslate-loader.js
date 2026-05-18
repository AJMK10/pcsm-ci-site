/**
 * Sélecteur de langue PCSM-CI + moteur GTranslate (Google)
 */
(function () {
  const DEFAULT = window.PCSM_GT?.defaultLang || 'fr';
  const LANGUAGES = window.PCSM_LANGUAGES || [];

  const picker = document.getElementById('lang-picker');
  const trigger = document.getElementById('lang-picker-trigger');
  const panel = document.getElementById('lang-picker-panel');
  const list = document.getElementById('lang-picker-list');
  const nameEl = document.getElementById('lang-picker-name');
  const isoEl = document.getElementById('lang-picker-iso');

  if (!picker || !trigger || !panel || !list) return;

  function getCurrentCode() {
    return window.PCSM_GT.getSelectedLang();
  }

  function applyDocumentLang(code) {
    const htmlLang = code === 'zh-CN' ? 'zh-CN' : code.split('-')[0];
    document.documentElement.lang = htmlLang;
    document.getElementById('contact-lang')?.setAttribute('value', code === 'fr' ? 'fr' : 'en');
    document.getElementById('newsletter-lang')?.setAttribute('value', code === 'fr' ? 'fr' : 'en');
  }

  function clearTranslationCookies() {
    const expired = 'Thu, 01 Jan 1970 00:00:00 GMT';
    document.cookie = `googtrans=;expires=${expired};path=/`;
    document.cookie = `googtrans=;expires=${expired};path=/;domain=${location.hostname}`;
    document.cookie = `googtrans=;expires=${expired};path=/;domain=.${location.hostname}`;
  }

  function updateTrigger(code) {
    const lang = window.PCSM_GT.getLanguage(code);
    if (nameEl) nameEl.textContent = lang.native;
    if (isoEl) isoEl.textContent = lang.iso;
    applyDocumentLang(code);
    list.querySelectorAll('.lang-picker__option').forEach((btn) => {
      const active = btn.dataset.lang === code;
      btn.classList.toggle('is-active', active);
      btn.setAttribute('aria-selected', active ? 'true' : 'false');
    });
  }

  function buildList() {
    list.innerHTML = '';
    LANGUAGES.forEach((lang) => {
      const li = document.createElement('li');
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'lang-picker__option';
      btn.dataset.lang = lang.code;
      btn.setAttribute('role', 'option');
      const siteNote = lang.siteLang
        ? '<span class="lang-picker__option-note notranslate">Langue du site</span>'
        : '';
      btn.innerHTML = `
        <span class="lang-picker__option-name">${lang.native}</span>
        <span class="lang-picker__option-iso">${lang.iso}</span>
        ${siteNote}
        <i class="fas fa-check lang-picker__option-check" aria-hidden="true"></i>
      `;
      btn.addEventListener('click', () => selectLanguage(lang.code));
      li.appendChild(btn);
      list.appendChild(li);
    });
  }

  function ensureEngine() {
    if (!document.getElementById('google_translate_element2')) {
      const wrap = document.getElementById('gt-wrapper-pcsm');
      if (wrap) {
        const el = document.createElement('div');
        el.id = 'google_translate_element2';
        wrap.appendChild(el);
      }
    }
    if (!window.gt_translate_script) {
      window.gt_translate_script = document.createElement('script');
      window.gt_translate_script.src =
        'https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit2';
      document.body.appendChild(window.gt_translate_script);
    }
  }

  function getGtCurrent() {
    const m = document.cookie.match(/(^|;) ?googtrans=([^;]*)(;|$)/);
    return m ? m[2].split('/')[2] : null;
  }

  function fireEvent(el, type) {
    try {
      const evt = document.createEvent('HTMLEvents');
      evt.initEvent(type, true, true);
      el.dispatchEvent(evt);
    } catch {
      /* ignore */
    }
  }

  window.googleTranslateElementInit2 = function () {
    new window.google.translate.TranslateElement(
      { pageLanguage: DEFAULT, autoDisplay: false },
      'google_translate_element2'
    );
  };

  window.doGTranslate = function (langPair) {
    if (langPair?.value) langPair = langPair.value;
    if (!langPair) return;
    const lang = langPair.split('|')[1];
    if (getGtCurrent() === null && lang === langPair.split('|')[0]) return;

    let teCombo;
    const selects = document.getElementsByTagName('select');
    for (let i = 0; i < selects.length; i++) {
      if (selects[i].className.indexOf('goog-te-combo') !== -1) {
        teCombo = selects[i];
        break;
      }
    }

    const el = document.getElementById('google_translate_element2');
    if (
      !el ||
      !el.innerHTML.length ||
      !teCombo ||
      !teCombo.innerHTML.length
    ) {
      setTimeout(() => window.doGTranslate(langPair), 500);
      return;
    }
    teCombo.value = lang;
    fireEvent(teCombo, 'change');
    fireEvent(teCombo, 'change');
  };

  function selectLanguage(code) {
    closePanel();
    if (code === getCurrentCode()) return;

    if (code === DEFAULT) {
      clearTranslationCookies();
      updateTrigger(DEFAULT);
      location.reload();
      return;
    }

    ensureEngine();
    const pair = `${DEFAULT}|${code}`;
    const run = () => window.doGTranslate(pair);

    if (window.google?.translate?.TranslateElement) {
      run();
    } else if (window.gt_translate_script) {
      window.gt_translate_script.addEventListener('load', run, { once: true });
    }
    setTimeout(run, 900);
    setTimeout(() => updateTrigger(code), 1000);
  }

  function openPanel() {
    picker.classList.add('is-open');
    trigger.setAttribute('aria-expanded', 'true');
    panel.hidden = false;
  }

  function closePanel() {
    picker.classList.remove('is-open');
    trigger.setAttribute('aria-expanded', 'false');
    panel.hidden = true;
  }

  function togglePanel() {
    if (picker.classList.contains('is-open')) closePanel();
    else openPanel();
  }

  buildList();
  updateTrigger(getCurrentCode());

  trigger.addEventListener('click', (e) => {
    e.stopPropagation();
    togglePanel();
    ensureEngine();
  });

  document.addEventListener('click', (e) => {
    if (!picker.contains(e.target)) closePanel();
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closePanel();
  });

  const style = document.createElement('style');
  style.textContent =
    'div.skiptranslate,#google_translate_element2{display:none!important}body{top:0!important}';
  document.head.appendChild(style);

  if (getCurrentCode() !== DEFAULT) ensureEngine();
})();
