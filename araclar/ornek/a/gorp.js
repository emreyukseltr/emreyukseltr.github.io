// node gorp.js <port> <cikti.png> "yol|gen|yuk|seçici ya da px|bekle|dil" … : yan yana görüntü (dil verilirse yabancı ziyaretçi)
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const P = +process.argv[2];
require('./srv')(P);
const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Version/17.0 Mobile/15E148 Safari/604.1';
(async () => {
  const b = await chromium.launch();
  const R = await Promise.all(process.argv.slice(4).map(async (x, i) => {
    const [y, w, h, q, bk, dil] = x.split('|');
    const o = { viewport: { width: +w, height: +h }, isMobile: +w < 700, hasTouch: +w < 700, serviceWorkers: 'block', locale: dil || 'tr-TR', timezoneId: dil ? 'Europe/Berlin' : 'Europe/Istanbul' };
    if (dil) o.userAgent = UA;
    const c = await b.newContext(o), g = await c.newPage();
    g.on('pageerror', e => console.log(y, 'HATA', e.message));
    await g.goto('http://localhost:' + P + '/' + y, { waitUntil: 'load' });
    await g.waitForTimeout(+bk || 1800);
    if (q) {
      await g.evaluate(q => {
        document.documentElement.style.scrollBehavior = 'auto';
        if (/^\d+$/.test(q)) scrollTo(0, +q); else document.querySelector(q).scrollIntoView({ block: 'start' });
      }, q);
      await g.waitForTimeout(700);
    }
    const f = 'gorp_' + P + '_' + i + '.png';
    await g.screenshot({ path: f });
    await c.close();
    return f;
  }));
  await b.close();
  console.log(execFileSync('python3', ['yanyana.py', process.argv[3], ...R]).toString());
  process.exit();
})();
