(function () {
  'use strict';

  const domains = { instagram: ['instagram.com'], facebook: ['facebook.com'], youtube: ['youtube.com'], twitter: ['x.com', 'twitter.com'] };

  function socialUrl(value, network) {
    if (!value) return '';
    try {
      const url = new URL(value);
      if (url.protocol === 'https:' && !url.username && !url.password && !url.port && url.pathname.split('/').some(Boolean) &&
          domains[network]?.some((domain) => url.hostname === domain || url.hostname === 'www.' + domain)) return url.href;
    } catch (_) {}
    return '';
  }

  function phoneLink(value) {
    const digits = String(value || '').replace(/[\s().-]/g, '');
    if (/^0\d{10}$/.test(digits)) return '+90' + digits.slice(1);
    if (/^\+?90\d{10}$/.test(digits)) return '+' + digits.replace(/^\+/, '');
    return '';
  }

  function apply(settings) {
    const profile = settings.profil || {};
    document.documentElement.dataset.tema = ['gece', 'kahve'].includes(profile.tema) ? profile.tema : 'bahce';
    const themeColor = document.querySelector('meta[name="theme-color"]');
    if (themeColor) themeColor.content = getComputedStyle(document.documentElement).getPropertyValue('--bg').trim();
    const currentLogo = document.getElementById('profile-logo');
    currentLogo.src = TU.img(profile.logo) || '/onizleme/tach/logo.png';
    const address = document.getElementById('profile-address');
    const addressText = typeof profile.adres === 'string' && profile.adres.trim() || address.dataset.default;
    address.querySelector('span').textContent = addressText;
    address.href = 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent('T.A.C.H. Garden Cafe, ' + addressText);
    const phone = document.getElementById('profile-phone');
    const number = phoneLink(settings.tel);
    phone.href = 'tel:' + (number || phone.dataset.defaultNumber);
    phone.querySelector('span').textContent = number ? settings.tel : phone.dataset.default;
    Object.keys(domains).forEach((network) => {
      const link = document.getElementById('profile-' + network);
      const url = socialUrl(profile[network], network) || link.dataset.default || '';
      link.hidden = !url;
      if (url) link.href = url; else link.removeAttribute('href');
      if (network === 'instagram' && url) link.querySelector('span').textContent = '@' + new URL(url).pathname.split('/').filter(Boolean)[0];
    });
  }

  window.TachBusiness = { apply, phoneLink, socialUrl };
})();
