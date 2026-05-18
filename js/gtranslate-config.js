/**
 * PCSM-CI — Langues (bonnes pratiques Smartling)
 * Noms en langue maternelle + codes ISO, sans drapeaux
 * @see https://fr-ca.smartling.com/blog/language-selector-best-practices
 */
(function () {
  const defaultLang = 'fr';

  /** @type {{ code: string, native: string, iso: string, siteLang?: boolean }[]} */
  window.PCSM_LANGUAGES = [
    { code: 'fr', native: 'Français', iso: 'FR', siteLang: true },
    { code: 'en', native: 'English', iso: 'EN' },
    { code: 'es', native: 'Español', iso: 'ES' },
    { code: 'de', native: 'Deutsch', iso: 'DE' },
    { code: 'pt', native: 'Português', iso: 'PT' },
    { code: 'ar', native: 'العربية', iso: 'AR' },
    { code: 'zh-CN', native: '简体中文', iso: 'ZH' },
    { code: 'it', native: 'Italiano', iso: 'IT' },
  ];

  window.PCSM_GT = {
    defaultLang,
    getSelectedLang() {
      const m = document.cookie.match(/(?:^|;\s*)googtrans=([^;]*)/);
      if (m && m[1]) {
        const parts = decodeURIComponent(m[1]).split('/').filter(Boolean);
        const target = parts[parts.length - 1];
        if (target && target !== defaultLang) {
          return target === 'zh-CN' ? 'zh-CN' : target.split('.')[0];
        }
      }
      return defaultLang;
    },
    isSiteLanguage(code) {
      return code === defaultLang;
    },
    getLanguage(code) {
      return window.PCSM_LANGUAGES.find((l) => l.code === code)
        || window.PCSM_LANGUAGES.find((l) => l.code === defaultLang);
    },
  };
})();
