/* Vitrinaç gezilebilir örneği: sunucu yok. Siparişler ve değişiklikler yalnızca bu cihazda (localStorage) durur, hiçbir yere gitmez. */
(function () {
  var K = '/vitrinac', A = 'vitrinac-deneme', G = 864e5, D = document, gercek = window.fetch.bind(window), S = {};
  try { S = JSON.parse(localStorage.getItem(A)) || {}; } catch (e) { /* gizli gezinme */ }
  function yaz() { try { localStorage.setItem(A, JSON.stringify(S)); } catch (e) { /* yer yok */ } }
  addEventListener('storage', function (e) { if (e.key === A) { try { S = JSON.parse(e.newValue) || {}; } catch (_) { S = {}; } } });
  var bugun = Math.floor((Date.now() + 108e5) / G), P = null;
  S.siparis = S.siparis || []; S.durum = S.durum || {}; S.urun = S.urun || {}; S.yeniUrun = S.yeniUrun || []; S.magaza = S.magaza || {}; S.stok = S.stok || {}; S.foto = S.foto || {};
  function taban() {
    if (P) return Promise.resolve(P);
    return gercek(K + '/panel.json').then(function (r) { return r.json(); }).then(function (j) { P = j; return j; });
  }
  function panel() {
    return taban().then(function (b) {
      var j = JSON.parse(JSON.stringify(b)), kay = bugun - j.ozet.gunler[29].gun;
      j.ozet.gunler.forEach(function (g) { g.gun += kay; });
      j.siparisler.forEach(function (s) { s.olusma += kay * G; if (s.olusma > Date.now()) s.olusma = Date.now() - 36e5 * 2; });
      S.siparis.forEach(function (s) { j.siparisler.unshift(JSON.parse(JSON.stringify(s))); var g = j.ozet.gunler[29 - Math.max(0, bugun - Math.floor((s.olusma + 108e5) / G))]; if (g) { g.adet++; g.tutar += s.toplam; } });
      j.siparisler.forEach(function (s) { Object.assign(s, S.durum[s.id] || {}); });
      j.urunler = S.yeniUrun.concat(j.urunler).map(function (u) { return Object.assign(u, S.urun[u.id] || {}); }).filter(function (u) { return !u.silindi; });
      j.urunler.forEach(function (u) { u.secenekler.forEach(function (s) { s.stok = Math.max(0, s.stok - (S.stok[s.id] || 0)); }); u.son = u.indirim != null ? u.indirim : u.fiyat; });
      if (S.bas) j.urunler.sort(function (a, c) { return (S.bas.indexOf(c.id) + 1 || 0) - (S.bas.indexOf(a.id) + 1 || 0); });
      Object.assign(j.magaza, S.magaza); if (S.ad) j.magaza.ad = S.magaza.ad || S.ad; if (S.renk && !S.magaza.renk) j.magaza.renk = S.renk;
      return j;
    });
  }
  function cvp(j, k) { return new Response(JSON.stringify(j), { status: k || 200, headers: { 'content-type': 'application/json' } }); }
  function anahtar() { var b = new Uint8Array(12); crypto.getRandomValues(b); return [].map.call(b, function (x) { return ('0' + x.toString(16)).slice(-2); }).join(''); }
  window.fetch = function (y, o) {
    var u = String(y); if (u.indexOf('/api/') !== 0) return gercek(y, o);
    var m = (o && o.method) || 'GET', g = {}, e; if (o && typeof o.body === 'string') try { g = JSON.parse(o.body); } catch (_) { /* dosya */ }
    if (u === '/api/panel') return panel().then(cvp);
    if (u === '/api/son') return panel().then(function (j) { return cvp({ id: j.siparisler[0] && j.siparisler[0].id }); });
    if (/^\/api\/siparisler\//.test(u)) return Promise.resolve(cvp({ siparisler: [], dahaVar: false }));
    if (u === '/api/magaza') { Object.assign(S.magaza, g); if (g.ad) S.ad = g.ad; yaz(); return Promise.resolve(cvp({ tamam: true })); }
    if (u === '/api/foto') return new Promise(function (ok) { var r = new FileReader(), b = o.body, n = +(o.headers['x-kucuk'] || 0); r.onload = function () { var k = 'f' + anahtar().slice(0, 15); S.foto[k] = r.result; yaz(); ok(cvp({ id: k })); }; r.readAsDataURL(n ? b.slice(0, n, b.type) : b); });
    if (u === '/api/urun') return Promise.resolve().then(function () { var id = Date.now(); S.yeniUrun.unshift(Object.assign({ id: id, onceki: null }, g, { gizli: g.gizli ? 1 : 0, secenekler: g.secenekler.map(function (s, i) { return { id: id + i + 1, ad: s.ad, stok: s.stok }; }) })); yaz(); return cvp({ id: id }); });
    if ((e = u.match(/^\/api\/urun\/(\d+)(\/basa)?$/))) {
      var id = +e[1];
      return taban().then(function (b) {
        if (e[2]) { S.bas = (S.bas || []).filter(function (x) { return x !== id; }).concat(id); yaz(); return cvp({ tamam: true }); }
        var u0 = b.urunler.concat(S.yeniUrun).filter(function (x) { return x.id === id; })[0];
        if (m === 'DELETE') S.urun[id] = Object.assign(S.urun[id] || {}, { silindi: 1 });
        else { g.secenekler = g.secenekler.map(function (s, i) { delete S.stok[s.id]; return { id: s.id || id * 1000 + i, ad: s.ad, stok: s.stok }; }); S.urun[id] = Object.assign({}, g, { gizli: g.gizli ? 1 : 0, onceki: g.indirim != null ? (u0 ? u0.fiyat : g.fiyat) : null }); }
        yaz(); return cvp({ tamam: true });
      });
    }
    if ((e = u.match(/^\/api\/stok\/(\d+)$/))) return panel().then(function (j) {
      var no = +e[1], s = null; j.urunler.forEach(function (x) { x.secenekler.forEach(function (q) { if (q.id === no) s = q; }); });
      var y = Math.max(0, s.stok + g.fark); S.stok[no] = (S.stok[no] || 0) + (s.stok - y); yaz(); return cvp({ stok: y });
    });
    if ((e = u.match(/^\/api\/siparis\/(\d+)$/))) { var d = S.durum[e[1]] = S.durum[e[1]] || {}; if (g.odendi !== undefined) d.odendi = g.odendi ? 1 : 0; else if (g.durum) { d.durum = g.durum; if (g.takip !== undefined) d.takip = g.takip; } else Object.assign(d, { ad: 'Silindi', telefon: '', adres: '', notu: '' }); yaz(); return Promise.resolve(cvp({ tamam: true })); }
    if (/^\/api\/magaza\/\d+\/siparis$/.test(u)) return panel().then(function (j) {
      var sec = {}; j.urunler.forEach(function (x) { x.secenekler.forEach(function (s) { sec[s.id] = { u: x, s: s }; }); });
      var kal = g.sepet.map(function (x) { var q = sec[x.id]; return { ad: q.u.ad, secenek: q.s.ad, adet: x.adet, fiyat: q.u.son }; }), ara = kal.reduce(function (t, x) { return t + x.fiyat * x.adet; }, 0);
      var kargo = g.teslimat === 'gelal' || (j.magaza.kargo_limit && ara >= j.magaza.kargo_limit) ? 0 : j.magaza.kargo, no = 1000 + j.siparisler.length + 1, s = { id: Date.now(), no: no, anahtar: anahtar(), ad: g.ad, telefon: String(g.telefon).replace(/\D/g, '').replace(/^0/, '90'), adres: g.adres || '', notu: g.notu || '', ara: ara, kargo: kargo, toplam: ara + kargo, durum: 'yeni', takip: '', teslimat: g.teslimat, odeme: g.odeme, odendi: 0, olusma: Date.now(), kalemler: kal };
      g.sepet.forEach(function (x) { S.stok[x.id] = (S.stok[x.id] || 0) + x.adet; }); S.siparis.push(s); yaz();
      return cvp({ no: no, anahtar: s.anahtar, toplam: s.toplam, teslimat: s.teslimat, odeme: s.odeme, whatsapp: j.magaza.whatsapp, iban: g.odeme === 'havale' ? 'TR000000000000000000000000' : undefined, iban_ad: 'Örnek hesap, para göndermeyin' });
    });
    if (u === '/api/cihaz' || u === '/api/cikis' || /bildir$/.test(u)) return Promise.resolve(cvp({ tamam: true }));
    return Promise.resolve(cvp({ hata: 'Bu özellik örnekte kapalı, gerçek mağazada çalışır.' }, 400));
  };
  /* Panelden eklenen fotoğraflar ve seçilen ad, renk */
  function resim(k) { [].forEach.call(k.querySelectorAll ? k.querySelectorAll('img') : [], function (i) { var e = (i.getAttribute('src') || '').match(/\/foto\/(?:k\/)?(f[0-9a-f]{15})/); if (e && S.foto[e[1]]) i.src = S.foto[e[1]]; }); }
  var AD = 'İnci Işığı Takı';
  function isim(k) { var y = S.magaza.ad || S.ad; if (!y || y === AD) return; var w = D.createTreeWalker(k, 4), n; while ((n = w.nextNode())) if (n.data.indexOf(AD) > -1 && n.parentNode.id !== 'veri') n.data = n.data.split(AD).join(y); }
  window.vdFoto = function (k) { return S.foto[k]; };
  /* Panelde eklenen, değiştirilen ve silinen ürünler mağazada da görünür (yalnızca bu cihazda). */
  function para(n) { return (n / 100).toLocaleString('tr-TR', { minimumFractionDigits: n % 100 ? 2 : 0, maximumFractionDigits: 2 }) + ' TL'; }
  function el(k, m) { var e = D.createElement(k); if (m !== undefined) e.textContent = m; return e; }
  function adr(f, k) { return S.foto[f] || K + '/foto/' + (k ? 'k/' : '') + f + '.webp'; }
  function fiyatKoy(e, u) { e.textContent = ''; if (u.eski) { e.append(el('s', para(u.eski)), ' ', el('b', para(u.fiyat))); } else e.append(para(u.fiyat)); }
  function urunleriIsle(v) {
    var j = JSON.parse(v.textContent), yok = {}, degisen = {}, l = D.querySelectorAll('#urunler > li'), ornek = l[0] || D.querySelector('.diger-u li'), ul = D.getElementById('urunler'), pn = new URLSearchParams(location.search).get('u'), yer = location.pathname.match(/\/urun\/(\d+)/);
    function cevir(o, u) { return { id: o.id, ad: u.ad, fiyat: u.indirim != null ? u.indirim : u.fiyat, eski: u.indirim != null ? u.onceki : 0, fotolar: u.fotolar, k: u.kategori, s: u.secenekler, ac: u.aciklama }; }
    var yeni = S.yeniUrun.map(function (u) { return Object.assign({}, u, S.urun[u.id] || {}); }).filter(function (u) { return !u.silindi && !u.gizli; }).map(function (u) { return cevir(u, u); });
    j.urunler = j.urunler.map(function (o) { var u = S.urun[o.id]; if (!u) return o; if (u.silindi || u.gizli) { yok[o.id] = 1; return null; } if (!u.ad) return o; return (degisen[o.id] = cevir(o, u)); }).filter(Boolean);
    j.urunler = yeni.concat(j.urunler);
    j.urunler.forEach(function (u) { u.s = u.s.map(function (s) { return { id: s.id, ad: s.ad, stok: Math.max(0, s.stok - (S.stok[s.id] || 0)) }; }); });
    function kart(li, u, y) {
      var a = li.querySelector('a'), im = li.querySelector('img'), f = li.querySelector('.u-fiyat'), em = li.querySelector('em'); li.setAttribute('data-u', u.id); li.setAttribute('data-k', u.k); li.setAttribute('data-f', u.fiyat); li.setAttribute('data-a', (u.ad + ' ' + u.k).toLocaleLowerCase('tr'));
      if (y) a.href = K + '/urun/1?u=' + u.id; if (im && u.fotolar[0]) { im.src = adr(u.fotolar[0], 1); im.loading = 'eager'; } li.querySelector('.u-ad').textContent = u.ad; fiyatKoy(f, u); if (em) em.remove();
      [].forEach.call(li.querySelectorAll('[data-kalp]'), function (b) { b.setAttribute('data-kalp', u.id); }); [].forEach.call(li.querySelectorAll('[data-ekle]'), function (b) { b.setAttribute('data-ekle', u.id); b.setAttribute('aria-label', u.ad + ', sepete ekle'); });
    }
    [].forEach.call(l, function (li) { var n = li.getAttribute('data-u'); if (yok[n]) li.remove(); else if (degisen[n]) kart(li, degisen[n]); });
    if (ul && ornek) yeni.slice().reverse().forEach(function (u) { var c = ornek.cloneNode(true); kart(c, u, 1); ul.prepend(c); });
    var dv = D.querySelector('.duvar ul'); if (dv) {
      var ilk = dv.children[0]; [].forEach.call(dv.children, function (li) { var n = li.querySelector('a').href.match(/(\d+)$/)[1]; if (yok[n]) li.remove(); else if (degisen[n]) duv(li, degisen[n]); });
      yeni.filter(function (u) { return u.fotolar[0]; }).reverse().forEach(function (u) { var c = ilk.cloneNode(true); duv(c, u, 1); dv.prepend(c); });
      var b = dv.children[0]; if (b) { [].forEach.call(dv.children, function (x) { x.className = x === b ? 'orta' : ''; }); var y = D.querySelector('.a-urun a'); y.href = b.querySelector('a').href; y.textContent = ''; y.append(el('b', b.querySelector('img').alt), el('span', b.getAttribute('data-fiyat'))); }
    }
    function duv(li, u, y) { li.setAttribute('data-fiyat', para(u.fiyat)); var i = li.querySelector('img'); i.src = adr(u.fotolar[0], 1); i.alt = u.ad; if (y) li.querySelector('a').href = K + '/urun/1?u=' + u.id; }
    if (yer) { // ürün sayfası
      var no = +(pn || yer[1]), u = j.urunler.filter(function (x) { return x.id === no; })[0];
      if (u && (pn || degisen[no])) {
        D.title = u.ad; D.querySelector('.urun').setAttribute('data-urun', no); D.querySelector('.u-bilgi h1').textContent = u.ad; fiyatKoy(D.querySelector('.fiyat-s .u-fiyat'), u); var r = D.querySelector('.fiyat-s .ind'); if (r) r.remove();
        var gl = D.getElementById('galeri'); if (gl && u.fotolar.length) { gl.textContent = ''; u.fotolar.forEach(function (f) { var i = el('img'); i.src = adr(f); i.alt = u.ad; i.width = i.height = 1000; gl.append(i); }); var kc = D.querySelector('.kucukler'); if (kc) kc.remove(); }
        var ac = D.querySelector('.u-aciklama'); if (ac) { ac.textContent = ''; (u.ac || '').split(/\n+/).filter(Boolean).forEach(function (t) { ac.append(el('p', t)); }); ac.hidden = !u.ac; }
        var sc = D.querySelector('.secenekler'), ek = D.getElementById('ekle'), tek = u.s.length === 1 && !u.s[0].ad, var_ = u.s.some(function (s) { return s.stok; }); if (sc) sc.remove();
        if (tek) ek.setAttribute('data-s', u.s[0].id); else { ek.removeAttribute('data-s'); sc = el('fieldset'); sc.className = 'secenekler'; sc.append(el('legend', 'Seçenek')); u.s.forEach(function (s) { var lb = el('label'), i = el('input'); i.type = 'radio'; i.name = 's'; i.value = s.id; i.dataset.stok = s.stok; i.disabled = !s.stok; lb.append(i, el('span', s.ad)); sc.append(lb); }); D.getElementById('kalan').before(sc); }
        ek.disabled = !var_; ek.textContent = var_ ? 'Sepete ekle' : 'Tükendi'; [].forEach.call(D.querySelectorAll('.u-bilgi [data-kalp]'), function (b) { b.setAttribute('data-kalp', no); });
        var wa = D.querySelector('.yanlar a'); if (wa) wa.href = 'https://wa.me/905306284284?text=' + encodeURIComponent('Merhaba, bu ürün hakkında bilgi almak istiyorum: ' + u.ad);
      }
    }
    v.textContent = JSON.stringify(j).replace(/</g, '\\u003c');
  }
  /* Açılış görünümü: örnek dosyası döner vitrinle üretilir, sade ve kapaklı hâline burada çevrilir. */
  function acilis() {
    var a = new URLSearchParams(location.search).get('onizle') || S.magaza.acilis, s = D.getElementById('acilis'), kp = S.magaza.kapak && S.foto[S.magaza.kapak]; if (!s || !a || a === 'doner' || (a === 'kapak' && !kp)) return;
    var i = el('div'), h = s.querySelector('h1'), p = s.querySelector('.a-ad p'), g = s.querySelector('[data-gez]'); i.append(h); if (p) i.append(p); if (g) i.append(g); s.textContent = ''; s.removeAttribute('id'); s.className = 'kapak' + (a === 'kapak' ? '' : ' fotosuz'); if (a === 'kapak') { var m = el('img'); m.src = kp; m.alt = ''; s.append(m); } s.append(i);
  }
  /* 'interactive' anı, mağaza betiği çalışmadan hemen öncedir */
  function basla() {
    var h = D.documentElement, v = D.getElementById('veri'), sf = D.body.getAttribute('data-sayfa'), y = S.magaza.ad || S.ad, sl; if (self !== top) h.classList.add('cercevede'); if (sf === 'magaza') acilis(); sl = D.querySelector('.kapak p,.a-ad p');
    if (sf === 'magaza' || sf === 'takip') {
      if (y && v) { D.title = D.title.replace(AD, y); var j = JSON.parse(v.textContent); j.ad = y; v.textContent = JSON.stringify(j); }
      if (v) urunleriIsle(v); isim(D.body); var r = S.magaza.renk || S.renk; if (r) h.setAttribute('data-renk', r); if (S.magaza.yazi) h.setAttribute('data-yazi', S.magaza.yazi); if (S.magaza.slogan !== undefined && sl) sl.textContent = S.magaza.slogan;
    }
    var f = D.getElementById('ac'); if (f && sf === 'tanitim') f.addEventListener('submit', function (e) { e.preventDefault(); var a = f.ad.value.trim(); if (!a) { f.ad.focus(); return; } S = { siparis: S.siparis, durum: S.durum, urun: S.urun, yeniUrun: S.yeniUrun, magaza: {}, stok: S.stok, foto: S.foto, ad: a, renk: f.renk.value }; yaz(); location.href = K + '/magaza'; });
    new MutationObserver(function (l) { l.forEach(function (m) { [].forEach.call(m.addedNodes, function (n) { if (n.nodeType === 1) { resim(n); if (sf !== 'panel') isim(n); } }); }); }).observe(D.body, { childList: true, subtree: true });
    if (sf === 'takip') takip();
  }
  D.addEventListener('readystatechange', function f() { if (D.readyState !== 'loading') { D.removeEventListener('readystatechange', f); basla(); } });
  function takip() {
    var k = new URLSearchParams(location.search).get('s'), s = S.siparis.filter(function (x) { return x.anahtar === k; })[0], a = D.getElementById('takip'), kac = function (x) { var d = D.createElement('i'); d.textContent = x; return d.innerHTML; }, para = function (n) { return (n / 100).toLocaleString('tr-TR') + ' TL'; };
    if (!s) { a.innerHTML = '<h1>Sipariş bulunamadı</h1><p>Örnek siparişler yalnızca verildikleri cihazda görünür.</p>'; return; }
    function ciz() {
      var d = Object.assign({}, s, S.durum[s.id] || {}), L = ['yeni', 'hazirlaniyor', 'kargoda', 'teslim'], N = ['Alındı', 'Hazırlanıyor', d.teslimat === 'gelal' ? 'Teslime hazır' : 'Kargoda', 'Teslim edildi'], i = L.indexOf(d.durum);
      a.innerHTML = '<h1>Sipariş ' + s.no + '</h1><p>Örnek sipariş. Panelde durumunu değiştirin, bu sayfa kendiliğinden yenilenir.</p>' + (d.durum === 'iptal' ? '<p class="iptal">Bu sipariş iptal edildi.</p>' : '<ol class="adimlar">' + N.map(function (x, n) { return '<li class="' + (n <= i ? 'oldu' : '') + '"' + (n === i ? ' aria-current="step"' : '') + '>' + x + '</li>'; }).join('') + '</ol>') + (d.takip ? '<p>Kargo takip numarası: <b>' + kac(d.takip) + '</b></p>' : '') + '<ul class="ozet">' + s.kalemler.map(function (x) { return '<li><span>' + x.adet + ' × ' + kac(x.ad) + (x.secenek ? ' (' + kac(x.secenek) + ')' : '') + '</span><b>' + para(x.fiyat * x.adet) + '</b></li>'; }).join('') + (s.kargo ? '<li><span>Kargo</span><b>' + para(s.kargo) + '</b></li>' : '') + '<li class="toplam"><span>Toplam</span><b>' + para(s.toplam) + '</b></li></ul><a class="d" href="' + K + '/panel">Siparişi panelde gör</a>';
    }
    ciz(); addEventListener('storage', function () { setTimeout(ciz, 0); });
  }
})();
