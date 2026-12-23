import { $, kac, para, iste, form } from './ortak.js?v=4b03a1';
const V = JSON.parse($('#veri').textContent), ANAHTAR = 'sepet-' + V.no, d = $('#sepet');
const sec = new Map(V.urunler.flatMap((u) => u.s.map((s) => [s.id, { ...s, u }])));
let sepet = {};
try { sepet = JSON.parse(localStorage.getItem(ANAHTAR)) || {}; } catch { /* gizli gezinme */ }
// Satıştan kalkan ya da stoğu azalan ürünler sepette de düzelir.
for (const k of Object.keys(sepet)) { const s = sec.get(+k), n = Math.min(sepet[k] | 0, s?.stok ?? 0); if (n > 0) sepet[k] = n; else delete sepet[k]; }
const kaydet = () => { try { localStorage.setItem(ANAHTAR, JSON.stringify(sepet)); } catch { /* yer yok */ } $('#sepetSayi').textContent = Object.values(sepet).reduce((a, b) => a + b, 0); };
const satirlar = () => Object.entries(sepet).map(([k, n]) => ({ ...sec.get(+k), n }));
const sec_ = { teslimat: V.teslimat[0], odeme: V.odeme[0] };
const tutar = () => { const ara = satirlar().reduce((t, s) => t + s.u.fiyat * s.n, 0), kargo = sec_.teslimat === 'kargo' && V.kargo && !(V.limit && ara >= V.limit) ? V.kargo : 0; return { ara, kargo, toplam: ara + kargo }; };
kaydet();

const ust = (b, geri) => `<div class="s-ust"><h2 id="sepetBaslik" tabindex="-1">${b}</h2><button class="s-kapat" type="button" data-i="${geri ? 'geri' : 'kapat'}">${geri ? 'Sepete dön' : 'Kapat'}</button></div>`;
const ozet = () => { const t = tutar(), kalan = t.kargo && V.limit ? V.limit - t.ara : 0; return `${kalan > 0 ? `<p class="bedava">${para(kalan)} daha eklerseniz kargo ücretsiz.</p>` : ''}<ul class="ozet"><li><span>Ürünler</span><b>${para(t.ara)}</b></li>${sec_.teslimat === 'kargo' ? `<li><span>Kargo</span><b>${t.kargo ? para(t.kargo) : 'Ücretsiz'}</b></li>` : ''}<li class="toplam"><span>Toplam</span><b>${para(t.toplam)}</b></li></ul>`; };
function sepetCiz(uyari = '') {
  const s = satirlar();
  d.innerHTML = `<div class="s-ic">${ust('Sepet')}${uyari ? `<p class="hata" role="alert">${kac(uyari)}</p>` : ''}${s.length ? `<ul class="s-liste">${s.map((x) => `<li>${x.u.foto ? `<img src="/vitrinac/foto/k/${x.u.foto}.webp" alt="">` : `<span class="fotoyok">${kac(x.u.ad[0])}</span>`}<div><div class="s-ad">${kac(x.u.ad)}${x.ad ? `<small>${kac(x.ad)}</small>` : ''}</div><div class="adet"><button type="button" data-a="-1" data-s="${x.id}" aria-label="${kac(x.u.ad)} azalt">−</button><output>${x.n}</output><button type="button" data-a="1" data-s="${x.id}" aria-label="${kac(x.u.ad)} artır"${x.n >= x.stok ? ' disabled' : ''}>+</button></div></div><b>${para(x.u.fiyat * x.n)}</b></li>`).join('')}</ul>
  <div class="s-son">${ozet()}${V.hazir ? '<button class="d buyuk" type="button" data-i="bilgi">Siparişi tamamla</button>' : '<p>Bu mağaza hazırlanıyor, henüz sipariş almıyor.</p>'}</div>` : '<p>Sepetiniz boş. Beğendiğiniz ürünü açıp “Sepete ekle”ye dokunun.</p>'}</div>`;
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
  else if (b.dataset.i === 'kapat') d.close();
  else if (b.dataset.i === 'geri') { sepetCiz(); $('#sepetBaslik').focus(); }
  else if (b.dataset.i === 'bilgi') { bilgiCiz(); $('#sepetBaslik').focus(); }
});
const ac = () => { sepetCiz(); d.showModal(); };
$('#sepetAc').addEventListener('click', ac);

const ekle = $('#ekle');
ekle?.addEventListener('click', () => {
  const h = $('#uHata'), id = +(ekle.dataset.s || $('.secenekler input:checked')?.value || 0), s = sec.get(id);
  h.hidden = true;
  if (!s) { h.textContent = 'Önce bir seçenek belirleyin.'; h.hidden = false; return; }
  if ((sepet[id] || 0) >= s.stok) { h.textContent = `Stokta ${s.stok} adet var, hepsi sepetinizde.`; h.hidden = false; return; }
  sepet[id] = (sepet[id] || 0) + 1; kaydet(); ac();
});
document.querySelectorAll('.secenekler input').forEach((x) => x.addEventListener('change', () => { const n = +x.dataset.stok, k = $('#kalan'); k.hidden = n > 3; k.textContent = n > 3 ? '' : `Bu seçenekten ${n} adet kaldı.`; $('#uHata').hidden = true; }));

/* Fotoğraflar parmakla kaydırılır; küçük resimler aynı şeridi oynatır. */
const galeri = $('#galeri'), kucuk = [...document.querySelectorAll('.kucukler button')];
if (galeri && kucuk.length) {
  kucuk.forEach((b, i) => b.addEventListener('click', () => galeri.scrollTo({ left: i * galeri.clientWidth, behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' })));
  const g = new IntersectionObserver((l) => l.forEach((x) => { if (x.isIntersecting) { const i = [...galeri.children].indexOf(x.target); kucuk.forEach((b, j) => b.setAttribute('aria-pressed', i === j)); } }), { root: galeri, threshold: .6 });
  [...galeri.children].forEach((x) => g.observe(x));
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
  const uygula = () => {
    const k = duz(ara?.value || '').split(/\s+/).filter(Boolean); let n = 0;
    kartlar.forEach((l, i) => { l.hidden = !((!kat || (kat === '*' ? l.querySelector('s') : l.dataset.k === kat)) && k.every((x) => metinler[i].includes(x))); if (!l.hidden) n++; });
    $('#yok').hidden = n > 0;
  };
  const dugmeler = [...document.querySelectorAll('.kategoriler button')];
  dugmeler.forEach((b) => b.addEventListener('click', () => { kat = b.dataset.k; dugmeler.forEach((x) => x.setAttribute('aria-pressed', x === b)); uygula(); }));
  ara?.addEventListener('input', uygula);
  sirala?.addEventListener('change', () => { const y = { a: 1, z: -1 }[sirala.value]; liste.append(...(y ? [...kartlar].sort((a, b) => (a.dataset.f - b.dataset.f) * y) : kartlar)); });
  if (ara?.value || sirala?.value) { uygula(); sirala.dispatchEvent(new Event('change')); } // geri tuşuyla dönünce alanlar dolu kalır
}
