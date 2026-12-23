import { $, kac, para, iste, form, fotoYolu } from './ortak.js?v=950ebd';
import { kavis } from './kavis.js?v=950ebd';
const az = matchMedia('(prefers-reduced-motion:reduce)').matches, $$ = (s, k = document) => [...k.querySelectorAll(s)];
const V = JSON.parse($('#veri').textContent), ANAHTAR = 'sepet-' + V.no, d = $('#sepet');
const sec = new Map(V.urunler.flatMap((u) => u.s.map((s) => [s.id, { ...s, u }])));
let sepet = {};
try { sepet = JSON.parse(localStorage.getItem(ANAHTAR)) || {}; } catch { /* gizli gezinme */ }
// Satıştan kalkan ya da stoğu azalan ürünler sepette de düzelir.
for (const k of Object.keys(sepet)) { const s = sec.get(+k), n = Math.min(sepet[k] | 0, s?.stok ?? 0); if (n > 0) sepet[k] = n; else delete sepet[k]; }
const sayi = () => Object.values(sepet).reduce((a, b) => a + b, 0);
const kaydet = () => { try { localStorage.setItem(ANAHTAR, JSON.stringify(sepet)); } catch { /* yer yok */ } $('#sepetSayi').textContent = sayi(); };
const satirlar = () => Object.entries(sepet).map(([k, n]) => ({ ...sec.get(+k), n }));
const sec_ = { teslimat: V.teslimat[0], odeme: V.odeme[0] };
const tutar = () => { const ara = satirlar().reduce((t, s) => t + s.u.fiyat * s.n, 0), kargo = sec_.teslimat === 'kargo' && V.kargo && !(V.limit && ara >= V.limit) ? V.kargo : 0; return { ara, kargo, toplam: ara + kargo }; };
kaydet();

/* ---------- Beğendiklerim: yalnızca bu cihazda durur ---------- */
const KALP = $('#begeniAc svg').outerHTML, magazaAdresi = $('.m-ad').href;
const urunBul = (id) => V.urunler.find((u) => u.id === id), urunYolu = (id) => `${V.yol}/urun/${id}`;
let begeni = [];
try { begeni = (JSON.parse(localStorage.getItem('begeni-' + V.no)) || []).filter(urunBul); } catch { /* gizli gezinme */ }
function begeniYaz() {
  try { localStorage.setItem('begeni-' + V.no, JSON.stringify(begeni)); } catch { /* yer yok */ }
  $('#begeniSayi').textContent = begeni.length; $('#begeniAc').hidden = !begeni.length;
  $$('[data-kalp]').forEach((b) => b.setAttribute('aria-pressed', begeni.includes(+b.dataset.kalp)));
}
function begen(id, kesin) {
  const var_ = begeni.includes(id); if (var_ && kesin) return;
  begeni = var_ ? begeni.filter((x) => x !== id) : [...begeni, id]; begeniYaz();
  if (!var_ && !az) $$(`[data-kalp="${id}"] svg, #begeniAc svg`).forEach((e) => e.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.35)' }, { transform: 'scale(1)' }], { duration: 380, easing: 'cubic-bezier(.3,1.6,.5,1)' }));
}
document.addEventListener('click', (e) => { const b = e.target.closest('[data-kalp]'); if (b) begen(+b.dataset.kalp); });
begeniYaz();

/* ---------- Sepete koyma: fotoğraf sepete uçar, altında kısa bir haber çıkar ---------- */
function uc(resim, hedef) {
  const a = resim?.getBoundingClientRect(), b = hedef.getBoundingClientRect();
  if (!a?.width || az) return;
  const boy = Math.min(a.width, a.height, 260), k = new Image(); k.src = resim.currentSrc || resim.src; k.alt = ''; k.className = 'ucan'; k.style.width = k.style.height = boy + 'px';
  ($('dialog[open]:last-of-type') || document.body).append(k);
  const x0 = a.left + (a.width - boy) / 2, y0 = Math.max(0, a.top) + (Math.min(a.bottom, innerHeight) - Math.max(0, a.top) - boy) / 2, x1 = b.left + b.width / 2 - boy / 2, y1 = b.top + b.height / 2 - boy / 2;
  k.animate(Array.from({ length: 13 }, (_, i) => { const t = i / 12, q = 1 - t, mx = x0 + (x1 - x0) * .25, my = Math.min(y0, y1) - 40; return { transform: `translate(${q * q * x0 + 2 * q * t * mx + t * t * x1}px,${q * q * y0 + 2 * q * t * my + t * t * y1}px) scale(${1 - t * .9})`, borderRadius: `${8 + t * 120}px`, opacity: t > .9 ? .3 : 1 }; }), { duration: 620, easing: 'cubic-bezier(.45,.05,.4,1)' }).onfinish = () => { k.remove(); hedef.animate([{ transform: 'scale(1)' }, { transform: 'scale(1.12)' }, { transform: 'scale(1)' }], { duration: 320, easing: 'cubic-bezier(.3,1.6,.5,1)' }); };
}
let hz;
function haber(s, uyari) {
  let h = $('#haber'); if (!h) { h = document.createElement('div'); h.id = 'haber'; h.setAttribute('role', 'status'); $('.m-ust').append(h); }
  if (uyari) h.innerHTML = `<p>${kac(uyari)}</p><button class="d" type="button">Sepeti aç</button>`; else {
  const t = tutar(), kalan = V.teslimat.includes('kargo') && V.kargo && V.limit ? V.limit - t.ara : 0;
  h.innerHTML = `<p><b>${kac(s.u.ad)}${s.ad ? `, ${kac(s.ad)}` : ''}</b> sepetinizde.${kalan > 0 ? ` ${para(kalan)} daha eklerseniz kargo ücretsiz.` : V.kargo && V.limit && V.teslimat.includes('kargo') ? ' Kargonuz ücretsiz.' : ''}</p><button class="d" type="button">Sepeti aç</button>`; }
  h.className = ''; void h.offsetWidth; h.className = 'acik'; clearTimeout(hz); hz = setTimeout(() => { h.className = ''; }, 5000);
}
document.addEventListener('click', (e) => { if (e.target.closest('#haber button')) { $('#haber').className = ''; ac(); } });
/** Sepete bir adet koyar. Olmazsa nedenini döndürür. */
function koy(id, resim, hedef = $('#sepetAc')) {
  const s = sec.get(id); if (!s || !s.stok) return 'Bu ürün tükendi.';
  if ((sepet[id] || 0) >= s.stok) return `Stokta ${s.stok} adet var, hepsi sepetinizde.`;
  sepet[id] = (sepet[id] || 0) + 1; kaydet(); uc(resim, hedef); if (hedef.id === 'sepetAc') haber(s); return '';
}
/* Listeden ekleme: seçeneği olan üründe önce küçük bir pencere açılır. */
function hizliEkle(id, resim) {
  const u = urunBul(id), acik = u.s.filter((x) => x.stok);
  if (u.s.length === 1 && !u.s[0].ad) { const h = koy(u.s[0].id, resim); if (h) haber(null, h); return; }
  const p = document.createElement('dialog'); p.className = 'secim-p'; p.setAttribute('aria-label', u.ad);
  p.innerHTML = `<div class="sp-u">${u.fotolar[0] ? `<img src="${fotoYolu(u.fotolar[0], true)}" alt="">` : ''}<div><b>${kac(u.ad)}</b><span>${para(u.fiyat)}</span></div></div><div class="secenekler" role="radiogroup" aria-label="Seçenek">${u.s.map((x) => `<label><input type="radio" name="hs" value="${x.id}"${x.stok ? '' : ' disabled'}${acik.length === 1 && x.stok ? ' checked' : ''}><span>${kac(x.ad)}</span></label>`).join('')}</div><p class="hata" role="alert" hidden></p><div class="sp-d"><button class="d buyuk" type="button">Sepete ekle</button><button class="s-kapat" type="button">Vazgeç</button></div>`;
  document.body.append(p); p.showModal(); p.addEventListener('close', () => p.remove());
  p.addEventListener('click', (e) => {
    if (e.target === p || e.target.closest('.s-kapat')) return p.close(); if (!e.target.closest('.d')) return;
    const s = $('input:checked', p), h = s ? '' : 'Önce bir seçenek belirleyin.', y = $('.hata', p); if (h) { y.textContent = h; y.hidden = false; return; }
    p.close(); const k = koy(+s.value, resim); if (k) haber(null, k);
  });
}
document.addEventListener('click', (e) => { const b = e.target.closest('[data-ekle]'); if (b) hizliEkle(+b.dataset.ekle, $('img', b.closest('li')) || $('.sp-u img')); });

const ust = (b, geri) => `<div class="s-ust"><h2 id="sepetBaslik" tabindex="-1">${b}</h2><button class="s-kapat" type="button" data-i="${geri ? 'geri' : 'kapat'}">${geri ? 'Sepete dön' : 'Kapat'}</button></div>`;
const yolda = () => { const a = tutar().ara; if (!V.kargo || !V.limit || sec_.teslimat !== 'kargo') return ''; const k = V.limit - a; return `<div class="yolda${k > 0 ? '' : ' tamam'}"><p>${k > 0 ? `<b>${para(k)}</b> daha eklerseniz kargo ücretsiz` : 'Kargonuz ücretsiz'}</p><span><i data-dolu="${Math.min(100, Math.round(a / V.limit * 100))}"></i></span></div>`; };
/** Kargoyu ücretsiz yapmaya yetecek ya da sepettekilere yakın ürünler. */
function oneri() {
  const var_ = new Set(satirlar().map((x) => x.u.id)), k = V.limit && V.kargo ? V.limit - tutar().ara : 0, kat = new Set(satirlar().map((x) => x.u.k));
  const l = V.urunler.filter((u) => !var_.has(u.id) && u.fotolar[0] && u.s.some((s) => s.stok)).sort((a, b) => k > 0 ? (a.fiyat < k) - (b.fiyat < k) || Math.abs(a.fiyat - k) - Math.abs(b.fiyat - k) : begeni.includes(b.id) - begeni.includes(a.id) || kat.has(a.k) - kat.has(b.k)).slice(0, 3);
  return l.length < 2 ? '' : `<section class="oneri"><h3>${k > 0 ? 'Kargoyu ücretsiz yapar' : 'Yanına yakışır'}</h3><ul>${l.map((u) => `<li><a href="${urunYolu(u.id)}"><img src="${fotoYolu(u.fotolar[0], true)}" alt=""><span>${kac(u.ad)}</span></a><b>${para(u.fiyat)}</b><button type="button" class="ince-d" data-ekle="${u.id}">Ekle</button></li>`).join('')}</ul></section>`;
}
const dolu = () => $$('[data-dolu]', d).forEach((e) => { const y = e.dataset.dolu + '%'; if (az) e.style.width = y; else requestAnimationFrame(() => requestAnimationFrame(() => { e.style.width = y; })); });
const ozet = () => { const t = tutar(); return `<ul class="ozet"><li><span>Ürünler</span><b>${para(t.ara)}</b></li>${sec_.teslimat === 'kargo' ? `<li><span>Kargo</span><b>${t.kargo ? para(t.kargo) : 'Ücretsiz'}</b></li>` : ''}<li class="toplam"><span>Toplam</span><b>${para(t.toplam)}</b></li></ul>`; };
function sepetCiz(uyari = '') {
  const s = satirlar();
  d.innerHTML = `<div class="s-ic">${ust('Sepet')}${uyari ? `<p class="hata" role="alert">${kac(uyari)}</p>` : ''}${s.length ? `${yolda()}<ul class="s-liste">${s.map((x) => `<li>${x.u.fotolar[0] ? `<img src="${fotoYolu(x.u.fotolar[0], true)}" alt="">` : `<span class="fotoyok">${kac(x.u.ad[0])}</span>`}<div><div class="s-ad">${kac(x.u.ad)}${x.ad ? `<small>${kac(x.ad)}</small>` : ''}</div><div class="adet"><button type="button" data-a="-1" data-s="${x.id}" aria-label="${kac(x.u.ad)} azalt">−</button><output>${x.n}</output><button type="button" data-a="1" data-s="${x.id}" aria-label="${kac(x.u.ad)} artır"${x.n >= x.stok ? ' disabled' : ''}>+</button></div></div><b>${para(x.u.fiyat * x.n)}</b></li>`).join('')}</ul>${oneri()}
  <div class="s-son">${ozet()}${V.hazir ? '<button class="d buyuk" type="button" data-i="bilgi">Siparişi tamamla</button>' : '<p>Bu mağaza hazırlanıyor, henüz sipariş almıyor.</p>'}</div>` : `<p>Sepetiniz boş. Beğendiğiniz ürünün artı düğmesine dokunun.</p>${begeni.length ? '<button class="d ikinci" type="button" data-i="begeni">Beğendiklerime bak</button>' : ''}`}</div>`;
  dolu();
}
function begeniCiz() {
  const l = begeni.map(urunBul), yol = `${magazaAdresi}?begeni=${begeni.join(',')}`, m = `${V.ad} mağazasında beğendiklerim:\n${l.map((u) => `${u.ad}, ${para(u.fiyat)}`).join('\n')}\n${yol}`;
  d.innerHTML = `<div class="s-ic">${ust('Beğendiklerim')}${l.length ? `<ul class="s-liste">${l.map((u) => `<li>${u.fotolar[0] ? `<a href="${urunYolu(u.id)}" tabindex="-1" aria-hidden="true"><img src="${fotoYolu(u.fotolar[0], true)}" alt=""></a>` : `<span class="fotoyok">${kac(u.ad[0])}</span>`}<div><a class="s-ad" href="${urunYolu(u.id)}">${kac(u.ad)}</a><div class="b-is">${u.s.some((s) => s.stok) ? `<button type="button" class="ince-d" data-ekle="${u.id}">Sepete ekle</button>` : '<span>Tükendi</span>'}<button type="button" class="ince-m" data-cikar="${u.id}">Çıkar</button></div></div><b>${para(u.fiyat)}</b></li>`).join('')}</ul>
  <div class="s-son"><p>Listenizi gönderin, karşınızdaki aynı ürünleri mağazada görsün.</p><a class="d buyuk" href="https://wa.me/?text=${encodeURIComponent(m)}" target="_blank" rel="noopener">WhatsApp’tan gönder</a><button class="d ikinci" type="button" data-kopya="${kac(yol)}">Bağlantıyı kopyala</button></div>` : '<p>Listeniz boş. Ürünlerin üzerindeki kalbe dokunun, beğendikleriniz burada toplansın.</p>'}</div>`;
}
const TESLIM = { kargo: 'Adresime gönderilsin', gelal: 'Mağazadan teslim alacağım' };
const odemeAdi = (o) => ({ havale: 'Havale ya da EFT', kapida: sec_.teslimat === 'gelal' ? 'Teslim alırken mağazada' : 'Kapıda ödeme', konus: 'Mağaza ile kararlaştırılacak' })[o];
const secim = (ad, baslik, l, yaz) => l.length < 2 ? '' : `<fieldset class="secim"><legend>${baslik}</legend>${l.map((x) => `<label><input type="radio" name="${ad}" value="${x}"${sec_[ad] === x ? ' checked' : ''}><span>${yaz(x)}</span></label>`).join('')}</fieldset>`;
const ODEME_NOT = { havale: 'Siparişten sonra IBAN gösterilir.', kapida: '', konus: 'Ödemeyi mağaza ile WhatsApp’tan kararlaştırırsınız.' };
const bilgi = { ad: '', telefon: '', adres: '', notu: '' };
function bilgiCiz() {
  d.innerHTML = `<div class="s-ic">${ust('Teslimat ve ödeme', true)}<form class="s-form" novalidate>${secim('teslimat', 'Teslimat', V.teslimat, (x) => TESLIM[x])}<p class="gelal"${sec_.teslimat === 'gelal' ? '' : ' hidden'}>${kac(V.gelal)}</p>
  <div class="alan"><label for="f-ad">Ad soyad</label><input id="f-ad" name="ad" autocomplete="name" required minlength="3" maxlength="80"></div>
  <div class="alan"><label for="f-tel">Telefon</label><input id="f-tel" name="telefon" type="tel" autocomplete="tel" inputmode="tel" required maxlength="20" placeholder="05…"></div>
  <div class="alan" id="adresAlan"><label for="f-adres">Teslimat adresi</label><textarea id="f-adres" name="adres" autocomplete="street-address" required minlength="10" maxlength="300"></textarea></div>
  <div class="alan"><label for="f-not">Not (isteğe bağlı)</label><input id="f-not" name="notu" maxlength="300"></div>
  <div id="odemeAlan"></div>
  <label class="onay"><input type="checkbox" name="kosul" required><span><a href="${V.yol}/bilgi" target="_blank" rel="noopener">Satıcı, teslimat ve iade bilgilerini</a> okudum.</span></label>
  <div id="ozetAlan"></div><p class="hata" role="alert" hidden></p><button class="d buyuk">Siparişi onayla</button><small id="odemeNot"></small></form></div>`;
  const f = $('form', d);
  for (const k in bilgi) f.elements[k].value = bilgi[k];
  const tazele = () => {
    const gel = sec_.teslimat === 'gelal'; $('#adresAlan', f).hidden = gel; f.elements.adres.disabled = gel; $('.gelal', f).hidden = !gel;
    $('#odemeAlan', f).innerHTML = secim('odeme', 'Ödeme', V.odeme, odemeAdi); $('#ozetAlan', f).innerHTML = ozet();
    $('#odemeNot', f).textContent = `Onayladığınızda toplam tutarı ödemeyi kabul edersiniz. ${ODEME_NOT[sec_.odeme]} Kart bilgisi istenmez.`.replace(/ {2}/, ' ');
  };
  tazele();
  f.addEventListener('change', (e) => { if (e.target.name in sec_) { sec_[e.target.name] = e.target.value; tazele(); f.querySelector(`[name="${e.target.name}"]:checked`)?.focus(); } });
  f.addEventListener('input', () => { for (const k in bilgi) bilgi[k] = f.elements[k].value; });
  form(f, async () => {
    const kalemler = satirlar();
    try {
      const r = await iste(`/api/magaza/${V.no}/siparis`, { y: 'POST', g: { ...bilgi, ...sec_, kosul: true, toplam: tutar().toplam, sepet: kalemler.map((x) => ({ id: x.id, adet: x.n })) } });
      for (const x of kalemler) sec.get(x.id).stok -= x.n;
      sepet = {}; kaydet(); bitti(r, kalemler);
    } catch (e) {
      if (e.ek?.yenile) { e.message += ' Sayfa yenileniyor…'; setTimeout(() => location.reload(), 2200); }
      if (e.ek?.stok) { for (const s of e.ek.stok) { if (sec.has(s.id)) sec.get(s.id).stok = s.stok; if (s.stok > 0) sepet[s.id] = Math.min(sepet[s.id], s.stok); else delete sepet[s.id]; } kaydet(); return sepetCiz(e.message); }
      throw e;
    }
  });
}
function bitti(r, kalemler) {
  const takip = `${location.origin}/vitrinac/takip?s=${r.anahtar}`;
  const m = `Merhaba, ${V.ad} mağazanızdan sipariş verdim.\nSipariş no: ${r.no}\n${kalemler.map((x) => `${x.n} × ${x.u.ad}${x.ad ? ` (${x.ad})` : ''}`).join('\n')}\nToplam: ${para(r.toplam)}\nTeslimat: ${r.teslimat === 'gelal' ? 'Mağazadan alacağım' : 'Adresime gönderilecek'}\nÖdeme: ${odemeAdi(r.odeme)}\n${takip}`;
  d.innerHTML = `<div class="s-ic"><div class="s-ust"><span></span><button class="s-kapat" type="button" data-i="kapat">Kapat</button></div><div class="s-bitti"><h2 id="sepetBaslik" tabindex="-1">Siparişiniz alındı</h2><p>Sipariş numaranız <b>${r.no}</b>. Ürünler sizin için ayrıldı.${r.odeme === 'havale' ? ` <b>${para(r.toplam)}</b> tutarını aşağıdaki hesaba gönderin, açıklamaya sipariş numaranızı yazın.` : ''} Mağazaya WhatsApp’tan haber verin, mesajınız hazır.</p>${r.iban ? `<dl class="iban"><div><dt>IBAN</dt><dd>${kac(r.iban.replace(/(.{4})(?=.)/g, '$1 '))}</dd></div><div><dt>Hesap sahibi</dt><dd>${kac(r.iban_ad)}</dd></div></dl><button class="d ikinci" type="button" data-kopya="${kac(r.iban)}">IBAN’ı kopyala</button>` : ''}<a class="d buyuk" href="https://wa.me/${r.whatsapp}?text=${encodeURIComponent(m)}" target="_blank" rel="noopener">WhatsApp’tan yaz</a><a href="${takip}">Siparişimi takip et</a></div></div>`;
  $('#sepetBaslik').focus();
}
d.addEventListener('click', (e) => {
  if (e.target === d) return d.close();
  const b = e.target.closest('button'); if (!b) return;
  if (b.dataset.kopya) { navigator.clipboard?.writeText(b.dataset.kopya).then(() => { b.textContent = 'Kopyalandı'; }, () => {}); return; }
  if (b.dataset.a) { const k = b.dataset.s, n = (sepet[k] || 0) + +b.dataset.a; if (n > 0) sepet[k] = Math.min(n, sec.get(+k).stok); else delete sepet[k]; kaydet(); sepetCiz(); (d.querySelector(`[data-s="${k}"][data-a="${b.dataset.a}"]:not(:disabled)`) || $('#sepetBaslik')).focus(); }
  else if (b.dataset.cikar) { begen(+b.dataset.cikar); begeniCiz(); $('#sepetBaslik').focus(); }
  else if (b.dataset.i === 'begeni') { begeniCiz(); $('#sepetBaslik').focus(); }
  else if (b.dataset.i === 'kapat') d.close();
  else if (b.dataset.i === 'geri') { sepetCiz(); $('#sepetBaslik').focus(); }
  else if (b.dataset.i === 'bilgi') { bilgiCiz(); $('#sepetBaslik').focus(); }
});
const ac = () => { sepetCiz(); d.showModal(); }, begeniAc = () => { begeniCiz(); d.showModal(); };
$('#sepetAc').addEventListener('click', ac); $('#begeniAc').addEventListener('click', begeniAc);
/* Sepet açıkken eklenen ürün listede hemen görünür. */
new MutationObserver(() => { if (d.open && $('.oneri', d)) { const y = $('.s-ic', d).parentNode.scrollTop; sepetCiz(); d.scrollTop = y; } }).observe($('#sepetSayi'), { childList: true, characterData: true, subtree: true });

const ekle = $('#ekle'), galeri = $('#galeri');
const simdiki = () => galeri && $$('img', galeri)[Math.min(galeri.children.length - 1, Math.round(galeri.scrollLeft / galeri.clientWidth))];
let ez;
ekle?.addEventListener('click', () => {
  const h = $('#uHata'), id = +(ekle.dataset.s || $('.secenekler input:checked')?.value || 0), m = id ? koy(id, simdiki()) : 'Önce bir seçenek belirleyin.';
  h.textContent = m; h.hidden = !m; if (m) return;
  ekle.textContent = 'Sepete eklendi'; clearTimeout(ez); ez = setTimeout(() => { ekle.textContent = 'Sepete ekle'; }, 1600);
});
document.querySelectorAll('.secenekler input').forEach((x) => x.addEventListener('change', () => { const n = +x.dataset.stok, k = $('#kalan'); k.hidden = n > 3; k.textContent = n > 3 ? '' : `Bu seçenekten ${n} adet kaldı.`; $('#uHata').hidden = true; }));

/* Fotoğraflar parmakla kaydırılır; küçük resimler aynı şeridi oynatır. */
const kucuk = [...document.querySelectorAll('.kucukler button')];
if (galeri && kucuk.length) {
  kucuk.forEach((b, i) => b.addEventListener('click', () => galeri.scrollTo({ left: i * galeri.clientWidth, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' })));
  const g = new IntersectionObserver((l) => l.forEach((x) => { if (x.isIntersecting) { const i = [...galeri.children].indexOf(x.target); kucuk.forEach((b, j) => b.setAttribute('aria-pressed', i === j)); } }), { root: galeri, threshold: .6 });
  [...galeri.children].forEach((x) => g.observe(x));
}
/* Fare fotoğrafın üzerindeyken o nokta yakınlaşır; dokununca tam ekran inceleme açılır. */
if (galeri) {
  let bas = null; galeri.addEventListener('pointerdown', (e) => { bas = [e.clientX, e.clientY]; });
  galeri.addEventListener('click', async (e) => { if (bas && Math.hypot(e.clientX - bas[0], e.clientY - bas[1]) > 8) return; const l = $$('img', galeri); (await import('./buyut.js?v=950ebd')).buyut(l, l.indexOf(simdiki())); });
  if (matchMedia('(hover:hover) and (pointer:fine)').matches && !az) {
    galeri.addEventListener('pointermove', (e) => { const i = simdiki(); if (!i.classList.contains('mercek')) i.classList.add('mercek'); i.style.transformOrigin = `${((e.clientX - galeri.getBoundingClientRect().left) / galeri.clientWidth * 100).toFixed(2)}% ${((e.clientY - galeri.getBoundingClientRect().top) / galeri.clientHeight * 100).toFixed(2)}%`; });
    galeri.addEventListener('pointerleave', () => $$('.mercek', galeri).forEach((i) => i.classList.remove('mercek')));
  }
}
$('#paylas')?.addEventListener('click', async (e) => {
  const url = $('link[rel=canonical]').href, title = $('.u-bilgi h1').textContent;
  if (navigator.share) return navigator.share({ title, url }).catch(() => {});
  try { await navigator.clipboard.writeText(url); e.target.textContent = 'Bağlantı kopyalandı'; } catch { prompt('Bağlantıyı kopyalayın', url); }
});

/* Kategori, arama ve sıralama birlikte çalışır. Türkçe harfler sadeleşir: "kupe" yazan "küpe"yi bulur. */
const liste = $('#urunler');
if (liste) {
  const kartlar = [...liste.children], duz = (t) => t.toLocaleLowerCase('tr').replace(/ı/g, 'i').normalize('NFD').replace(/[\u0300-\u036f]/g, ''), ara = $('#ara'), sirala = $('#sirala');
  const metinler = kartlar.map((l) => duz(l.dataset.a)); let kat = '';
  const secki = new Set((new URLSearchParams(location.search).get('begeni') || '').split(',').map(Number).filter(urunBul));
  /* Süzünce ve sıralayınca kartlar yeni yerlerine kayar. */
  const kaydir = (is) => {
    if (!document.startViewTransition || az || kartlar.length > 60) return is();
    const ek = () => kartlar.forEach((l) => { const k = l.getBoundingClientRect(); l.style.viewTransitionName = !l.hidden && k.bottom > -300 && k.top < innerHeight + 300 ? 'kart-' + l.dataset.u : ''; });
    ek(); const g = document.startViewTransition(() => { is(); ek(); }), sil = () => kartlar.forEach((l) => { l.style.viewTransitionName = ''; }); g.finished.then(sil, sil);
  };
  const uygula = () => {
    const k = duz(ara?.value || '').split(/\s+/).filter(Boolean); let n = 0;
    kartlar.forEach((l, i) => { l.hidden = !((!kat || (kat === '*' ? l.querySelector('s') : kat === '@' ? secki.has(+l.dataset.u) : l.dataset.k === kat)) && k.every((x) => metinler[i].includes(x))); if (!l.hidden) n++; });
    $('#yok').hidden = n > 0;
  };
  const dugmeler = [...document.querySelectorAll('.kategoriler button')];
  dugmeler.forEach((b) => b.addEventListener('click', () => { kat = b.dataset.k; dugmeler.forEach((x) => x.setAttribute('aria-pressed', x === b)); $('#secki').hidden = true; kaydir(uygula); }));
  ara?.addEventListener('input', uygula);
  sirala?.addEventListener('change', () => kaydir(() => { const y = { a: 1, z: -1 }[sirala.value]; liste.append(...(y ? [...kartlar].sort((a, b) => (a.dataset.f - b.dataset.f) * y) : kartlar)); }));
  if (ara?.value || sirala?.value) { uygula(); sirala.dispatchEvent(new Event('change')); } // geri tuşuyla dönünce alanlar dolu kalır
  if (secki.size) { // paylaşılan beğeni listesi
    const e = $('#secki'); e.innerHTML = `<p><b>Sizin için seçilen ${secki.size} ürün</b></p><button class="d ikinci" type="button">Bütün ürünleri göster</button>`; e.hidden = false; kat = '@'; uygula();
    dugmeler.forEach((x) => x.setAttribute('aria-pressed', false)); $('button', e).addEventListener('click', () => { kat = ''; dugmeler.forEach((x, i) => x.setAttribute('aria-pressed', !i)); e.hidden = true; history.replaceState(null, '', location.pathname); kaydir(uygula); });
    addEventListener('load', () => setTimeout(() => e.scrollIntoView({ block: 'start' }), 60));
  }
  /* İkinci fotoğraf fare üzerine gelince görünür. */
  if (matchMedia('(hover:hover)').matches) kartlar.forEach((l) => l.addEventListener('pointerenter', () => { const f = urunBul(+l.dataset.u)?.fotolar[1]; if (!f || $('.iki', l)) return; const i = new Image(); i.className = 'iki'; i.alt = ''; i.onload = () => $('.cerceve', l).append(i); i.src = fotoYolu(f, true); }, { once: true }));
}

/* ---------- Döner vitrin ve tam ekran gezi ---------- */
const acilis = $('#acilis'), duvar = acilis && kavis(acilis);
const baglam = { urun: urunBul, yol: urunYolu, sayi, koy, begen, begeniler: () => begeni, sepetAc: ac, begeniAc, KALP, kalp: (id) => `<button class="kalp" type="button" data-kalp="${id}" aria-pressed="${begeni.includes(id)}" aria-label="Beğendiklerime ekle">${KALP}</button>` };
$('[data-gez]')?.addEventListener('click', async () => {
  const l = liste ? [...liste.children].filter((x) => !x.hidden).map((x) => +x.dataset.u) : [];
  (await import('./kesfet.js?v=950ebd')).kesfet(baglam, l.length > 1 ? l : V.urunler.map((u) => u.id), duvar?.simdiki());
});
