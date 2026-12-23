#!/usr/bin/env node
/* Ana sayfayı yayına hazırlar: node araclar/ana/kur.js
   Kaynak: araclar/ana/kaynak.html (elle ya da araçlarla YALNIZ bu dosya değiştirilir).
   Çıktı : /index.html            ilk ekranın stili + içerik (telefonda ilk boyama için küçük tutulur)
           /media/ana.css         stilin tamamı, ilk boyamayı bekletmeden iner
           /media/ana.js          sayfa sonundaki betiklerin tamamı (defer)
   Sürüm numarası içerikten hesaplanır, elle artırılmaz. Gerekli: esbuild (npm i esbuild) ve playwright. */
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const K = path.resolve(__dirname, '../..') + '/';
let esbuild; for (const d of [__dirname, process.cwd(), '/tmp/ey/esb', process.env.ESBUILD_DIR || '/']) { try { esbuild = require(require.resolve('esbuild', { paths: [d] })); break; } catch (e) {} }
if (!esbuild) { console.error('esbuild yok: npm i --prefix /tmp/ey/esb esbuild'); process.exit(1); }
const { chromium } = require('playwright'), uyari = {};
const DIL = 'tr,en,de,nl,fr,es,pt,it,pl,ro,sv,el,bg,uk,ru,az,ar,fa,zh,ja'.split(',');
const oz = s => crypto.createHash('sha1').update(s).digest('hex').slice(0, 8);
const cssK = s => esbuild.transformSync(s, { loader: 'css', minifyWhitespace: true, target: 'esnext' }).code.trim();
const jsK = s => esbuild.transformSync(s, { loader: 'js', minify: true, target: 'es2015', charset: 'utf8', legalComments: 'none' }).code.trim();

(async () => {
  let s = fs.readFileSync(__dirname + '/kaynak.html', 'utf8');
  s = s.replace(/gom:([\w./-]+)/g, (_, f) => `data:image/${f.split('.').pop()};base64,` + fs.readFileSync(K + f).toString('base64'));
  /* 1. stil */
  const m = s.match(/<style>\n([\s\S]*?)<\/style>/g).filter(x => x.length > 5000); if (m.length !== 1) throw Error('stil bloğu');
  let css = m[0].replace(/^<style>\n|<\/style>$/g, '').replace(/url\((['"]?)media\//g, 'url($1/media/');
  /* müşteri görsellerinin bulanık ilk hâli sayfadan stile taşınır */
  const bul = {}; let n = 0;
  s = s.replace(/ style="background-image:url\((data:image\/webp;base64,[^)]+)\)"/g, (_, u) => { const a = bul[u] || (bul[u] = 'bl' + (++n)); return ` data-bl="${a}"`; });
  css += '\n' + Object.entries(bul).map(([u, a]) => `[data-bl=${a}]{background-image:url(${u})}`).join('\n');
  /* 2. ilk ekranda geçerli olabilecek kurallar: gövde, kahraman bölümü, üst/alt çubuklar; bütün diller, temalar ve genişlikler */
  const b = await chromium.launch(), g = await b.newPage({ javaScriptEnabled: true });
  await g.setContent(s.replace(/<script[\s\S]*?<\/script>/g, '').replace(m[0], '').replace(/<link [^>]*>/g, '').replace(/ (src|srcset)="[^"]*"/g, ''));
  await g.addStyleTag({ content: '/*x*/' });
  const krit = await g.evaluate(({ css, DIL }) => {
    const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    const H = document.documentElement, E = [H, document.body];
    const kok = document.querySelectorAll('.skip,#shell,.tbar,.mbar,#topBtn,main');
    kok.forEach(k => { E.push(k); if (k.tagName !== 'MAIN') E.push(...k.querySelectorAll('*')); });
    const D = [];
    for (const l of DIL) for (const t of ['', 'dark', 'light']) D.push([l, t]);
    const say = sel => {
      /* sözde sınıfları at; önünde seçici yoksa yerine * koy */
      const at = (x, ...a) => { const y = a[a.length - 2], z = a[a.length - 1]; return y && /[\w\])*-]/.test(z[y - 1]) ? '' : '*'; };
      const q = sel.replace(/::?(?:before|after|marker|placeholder|selection|backdrop|-webkit-[\w-]+|-moz-[\w-]+)(?:\([^)]*\))?/g, at).replace(/:(?:hover|focus-visible|focus-within|focus|active|visited|target|checked|disabled|autofill)\b/g, at);
      for (const [l, t] of D) {
        H.lang = l; H.dir = l === 'ar' || l === 'fa' ? 'rtl' : 'ltr'; t ? H.setAttribute('data-theme', t) : H.removeAttribute('data-theme'); H.className = 'js ey-wait';
        try { if (E.some(e => e.matches(q))) return true; } catch (e) { return true; }
        if (!/lang|dir|data-theme/.test(q)) return false;
      }
      return false;
    };
    const yaz = R => { let o = ''; for (const r of R) {
      if (r instanceof CSSStyleRule) { const k = r.selectorText.split(/,(?![^(]*\))/).filter(x => say(x.trim())); if (k.length) o += k.join(',') + '{' + r.cssText.slice(r.cssText.indexOf('{') + 1, -1).trim() + '}\n'; }
      else if (r instanceof CSSMediaRule) { if (/print/.test(r.conditionText)) continue; const i = yaz(r.cssRules); if (i) o += '@media ' + r.conditionText + '{' + i + '}\n'; }
      else if (r instanceof CSSSupportsRule) { const i = yaz(r.cssRules); if (i) o += '@supports ' + r.conditionText + '{' + i + '}\n'; }
      else if (r instanceof CSSFontFaceRule || r instanceof CSSKeyframesRule) o += r.cssText + '\n';
      else o += r.cssText + '\n'; }
      return o; };
    let o = yaz(st.sheet.cssRules);
    /* kullanılmayan animasyonlar */
    o = o.replace(/@keyframes ([\w-]+) \{(?:[^{}]*\{[^{}]*\})*[^{}]*\}\n/g, (x, a) => o.split(a).length > 2 ? x : '');
    return o;
  }, { css, DIL });
  await b.close();
  const tam = cssK(css), ilk = cssK(krit); fs.writeFileSync(K + 'media/ana.css', tam + '\n');
  const cv = '/media/ana.css?v=' + oz(tam);
  s = s.replace(m[0], () => `<style>${ilk}</style>\n<noscript><link rel="stylesheet" href="${cv}"></noscript>`);
  /* 3. sayfa sonundaki betikler */
  const gi = s.indexOf('<body>'); let govde = s.slice(gi); const js = [];
  /* ilk ekranın hemen altındaki iki betik sayfada kalır: çeviri ve yükleyici */
  const ii = govde.indexOf('<main id="icerik">'), us = govde.slice(0, ii);
  govde = govde.slice(ii).replace(/<script>([\s\S]*?)<\/script>\n?/g, (_, k) => { js.push(k); return ''; });
  if (js.length < 8) throw Error('betik sayısı ' + js.length);
  const kod = js.map(k => jsK(k)).join('\n'); fs.writeFileSync(K + 'media/ana.js', kod + '\n');
  let bas = s.slice(0, gi);
  /* yapılandırılmış veri ilk boyamadan sonra gelsin */
  const ld = []; bas = bas.replace(/<script type="application\/ld\+json">\n([\s\S]*?)\n?<\/script>\n?/g, (_, k) => { ld.push(JSON.stringify(JSON.parse(k))); return ''; });
  bas = bas.replace(/<script>([\s\S]*?)<\/script>/g, (_, k) => '<script>' + jsK(k) + '</script>');
  const ilkB = us.match(/<script[^>]*>[\s\S]*?<\/script>/g), sira = [], ILK = {}; if (ilkB.length !== 3) throw Error('ilk betikler');
  const shell = us.slice(0, us.indexOf('<script'));
  for (const x of shell.matchAll(/data-(i18n|fs|an|ar)="([^"]*)"/g)) { const k = { ar: 'a', an: 'an_' }[x[1]] || ''; if (!sira.includes(k + x[2])) sira.push(k + x[2]); }
  const kod3 = js.find(k => k.includes('LANGS = {')), LANGS = eval('({' + kod3.match(/LANGS = \{([\s\S]*?)\n  \}/)[1] + '})');
  for (const l of ['en', 'de']) { const window = {}; eval(fs.readFileSync(K + `media/dil/${l}.js`, 'utf8')); const d = window.eyDil[l], ok = l === 'ar' || l === 'fa' ? ' ←' : ' →';
    ILK[l] = [d.title, LANGS[l][1], sira.map(k => k === 'p_link' ? d.open + ': ' + d.n.p1 + ok : /^a\d/.test(k) ? d.ar[+k.slice(1)] : k.startsWith('an_') ? (d.s || {})[k.slice(3)] : d.n[k] !== undefined ? d.n[k] : (d.f || {})[k])];
    const bos = sira.filter((k, i) => ILK[l][2][i] === undefined); if (bos.length) uyari[bos] = (uyari[bos] || '') + ' ' + l; }
  const ilk1 = jsK(ilkB[0].replace(/<\/?script[^>]*>/g, '').replace(/=EY_ILK/, () => '=' + JSON.stringify(ILK)).replace('EY_SIRA.', JSON.stringify(sira) + '.'));
  const ilk2 = jsK(ilkB[1].replace(/<\/?script[^>]*>/g, '') + ilkB[2].replace(/<\/?script[^>]*>/g, '').replace('EY_CSS', cv).replace('EY_JS', '/media/ana.js?v=' + oz(kod)));
  govde = shell + `<script>${ilk1}</script>\n<script>${ilk2}</script>\n` + govde;
  govde = govde.replace(/<!--(?!\s*\/?ey-)[\s\S]*?-->/g, '').replace('</body>', () => ld.map(k => `<script type="application/ld+json">${k}</script>\n`).join('') + '</body>');
  const sik = t => t.replace(/[ \t]*\n\s*/g, '\n');
  if (Object.keys(uyari).length) console.log('EKSİK çeviri:', uyari);
  const cik = sik(bas) + sik(govde);
  fs.writeFileSync(K + 'index.html', cik.replace('<head>\n', '<head>\n<!-- Üretilen dosya: kaynak araclar/ana/kaynak.html, komut node araclar/ana/kur.js -->\n'));
  const gz = x => (require('zlib').gzipSync(x, { level: 9 }).length / 1024).toFixed(1) + ' KB';
  console.log('index.html', gz(cik), '| ilk stil', gz(ilk), '| ana.css', gz(tam), '| ana.js', gz(kod), '| betik', js.length, '| bulanık', n);
})();
