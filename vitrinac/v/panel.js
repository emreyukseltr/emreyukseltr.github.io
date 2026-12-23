import { $, kac, para, iste, form, kanit } from './ortak.js?v=4b03a1';
import { karekod } from './karekod.js?v=4b03a1';
const kok = $('#uygulama'), DURUM = { yeni: 'Yeni', hazirlaniyor: 'Hazırlanıyor', kargoda: 'Kargoda', teslim: 'Teslim edildi', iptal: 'İptal' };
const SONRA = { yeni: ['hazirlaniyor', 'Hazırlamaya başladım'], hazirlaniyor: ['kargoda', 'Kargoya verdim'], kargoda: ['teslim', 'Teslim edildi'] };
const ODEME = { havale: 'Havale ya da EFT', kapida: 'Kapıda ödeme', konus: 'Kararlaştırılacak' };
const gelal = (s) => s.teslimat === 'gelal';
const durumAdi = (s, d = s.durum) => d === 'kargoda' && gelal(s) ? 'Teslime hazır' : DURUM[d];
const odemeAdi = (s) => s.odeme === 'kapida' && gelal(s) ? 'Mağazada ödeme' : ODEME[s.odeme];
const sonraki = (s) => { const x = SONRA[s.durum]; return x && [x[0], x[0] === 'kargoda' && gelal(s) ? 'Teslime hazır' : x[1]]; };
let D, sekme = 'ozet', suz = '', araS = '', acik = new Set();
const adres = () => location.origin + '/vitrinac/magaza';
const yukle = async () => { D = await iste('/api/panel'); };
const hata = (e) => { if (e.kod === 401) location.href = '/vitrinac/panel'; else bildir(e.message, true); };
let bz; function bildir(m, kotu) { $('.bildirim')?.remove(); const b = document.createElement('div'); b.className = 'bildirim' + (kotu ? ' kotu' : ''); b.role = kotu ? 'alert' : 'status'; b.textContent = m; document.body.append(b); clearTimeout(bz); bz = setTimeout(() => b.remove(), kotu ? 6000 : 3000); }
function sor(baslik, metin, evet, alan) {
  return new Promise((ok) => {
    const d = document.createElement('dialog'); d.className = 'sor';
    d.innerHTML = `<form method="dialog"><h2>${kac(baslik)}</h2><p>${kac(metin)}</p>${alan ? `<div class="alan"><label for="sorAlan">${kac(alan)}</label><input id="sorAlan" maxlength="60" autocomplete="off"></div>` : ''}<div class="dugmeler"><button class="d ${alan ? '' : 'kirmizi'}" value="evet">${kac(evet)}</button><button class="d acik" value="">Vazgeç</button></div></form>`;
    document.body.append(d); d.showModal();
    d.addEventListener('close', () => { const e = d.returnValue === 'evet'; ok(e && (alan ? { deger: $('#sorAlan', d).value } : true)); d.remove(); });
  });
}
const kurus = (s) => { let t = String(s).trim().replace(/\s|TL|₺/gi, ''); t = t.includes(',') ? t.replace(/\./g, '').replace(',', '.') : /^\d{1,3}(\.\d{3})+$/.test(t) ? t.replace(/\./g, '') : t; const n = Math.round(Number(t) * 100); return t && Number.isFinite(n) && n >= 0 ? n : null; };
const yazKurus = (k) => (k / 100).toLocaleString('tr-TR', { maximumFractionDigits: 2, minimumFractionDigits: k % 100 ? 2 : 0 });

function ciz() {
  const yeni = D.siparisler.filter((s) => s.durum === 'yeni').length;
  document.title = (yeni ? `(${yeni}) ` : '') + D.magaza.ad + ' paneli';
  kok.innerHTML = `<header class="p-ust"><b>${kac(D.magaza.ad)}</b><a href="${adres()}" target="_blank" rel="noopener">Mağazayı gör</a><button class="ince" data-i="cikis">Çıkış</button></header>
  <nav class="sekmeler" aria-label="Panel">${[['ozet', 'Özet'], ['siparis', 'Siparişler' + (yeni ? `<i>${yeni}</i>` : '')], ['urun', 'Ürünler'], ['magaza', 'Mağazam']].map(([k, a]) => `<button data-s="${k}"${k === sekme ? ' aria-current="page"' : ''}>${a}</button>`).join('')}</nav><main class="p-ana">${ustKisim()}<div id="ic"></div></main>`;
  icerik();
}
function ustKisim() {
  const m = D.magaza, E = { urun: ['urun', 'İlk ürününüzü ekleyin'], whatsapp: ['magaza', 'WhatsApp numaranızı yazın'], satici: ['magaza', 'Satıcı adını, adresini ve e-postasını yazın'], teslim: ['magaza', 'Teslimat ve iade bilgisini yazın'] };
  return (m.durum === 'askida' ? '<p class="uyari">Mağazanız yönetici tarafından durduruldu. Ayrıntı için bize yazın.</p>' : m.durum === 'kapali' ? '<p class="uyari">Mağazanız kapalı. Müşteriler göremez, Mağazam bölümünden açabilirsiniz.</p>' : '')
    + (sekme !== 'ozet' ? '' : `<div class="adres-k"><div><small>Mağaza adresiniz</small><a href="${adres()}" target="_blank" rel="noopener">${kac(adres().replace(/^https?:\/\//, ''))}</a></div><button class="d acik" data-i="kopyala">Kopyala</button><button class="d acik" data-i="karekod">Karekod</button><a class="d" href="https://wa.me/?text=${encodeURIComponent(`${m.ad} internet mağazası: ${adres()}`)}" target="_blank" rel="noopener">WhatsApp’ta paylaş</a></div>`)
    + (D.eksik.length ? `<section class="eksik"><h2>Sipariş almaya ${D.eksik.length} adım kaldı</h2><ul>${D.eksik.map((e) => `<li><button data-git="${E[e][0]}" data-odak="${e}">${E[e][1]}</button></li>`).join('')}</ul></section>` : '');
}
function icerik() { $('main', kok).classList.remove('formda'); ({ ozet, siparis: siparisler, urun: urunler, magaza: magaza })[sekme]($('#ic')); }

/* ---------- Özet ---------- */
const gunYaz = (g, ek = {}) => new Date(g * 864e5).toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', timeZone: 'UTC', ...ek });
const azalan = () => D.urunler.filter((u) => !u.gizli && u.secenekler.some((s) => s.stok < 3));
function ozet(k) {
  k.className = 'p-ana ic';
  const g = D.ozet.gunler, top = (n, x) => g.slice(-n).reduce((t, y) => t + y[x], 0), say = (f) => D.siparisler.filter(f).length;
  const isler = [[say((s) => s.durum === 'yeni'), 'yeni sipariş hazırlanmayı bekliyor', 'data-gitsuz="yeni"'], [say((s) => s.durum === 'hazirlaniyor'), 'sipariş hazırlanıyor', 'data-gitsuz="hazirlaniyor"'], [say((s) => s.odeme === 'havale' && !s.odendi && s.durum !== 'iptal'), 'siparişin havalesi bekleniyor', 'data-gitsuz="havale"'], [azalan().length, 'üründe stok azaldı ya da bitti', 'data-gitaz="1"']].filter((x) => x[0]);
  const kutu = (b, n) => `<div><h3>${b}</h3><b>${para(top(n, 'tutar'))}</b><small>${top(n, 'adet')} sipariş, ${top(n, 'ziyaret')} görüntülenme</small></div>`;
  k.innerHTML = `<h1>Özet</h1><section class="isler"><h2>Yapılacaklar</h2>${isler.length ? `<ul>${isler.map(([n, y, d]) => `<li><button ${d}><b>${n}</b><span>${y}</span></button></li>`).join('')}</ul>` : '<p>Bekleyen işiniz yok.</p>'}</section>
  <div class="sayilar">${kutu('Bugün', 1)}${kutu('Son 7 gün', 7)}${kutu('Son 30 gün', 30)}</div>
  <section class="kart"><h2>Son 30 günün siparişleri</h2><div class="grafik" id="grafik"></div><details class="tablo"><summary>Tablo olarak göster</summary><table><thead><tr><th scope="col">Gün</th><th scope="col">Tutar</th><th scope="col">Sipariş</th><th scope="col">Görüntülenme</th></tr></thead><tbody>${[...g].reverse().map((x) => `<tr><th scope="row">${gunYaz(x.gun)}</th><td>${para(x.tutar)}</td><td>${x.adet}</td><td>${x.ziyaret}</td></tr>`).join('')}</tbody></table></details><small class="not">İptal edilen siparişler sayılmaz. Görüntülenmede kimin baktığı tutulmaz, sizin girişleriniz sayılmaz.</small></section>
  <div class="ikili"><section class="kart"><h2>En çok satanlar</h2>${D.ozet.cok.length ? `<ol class="cok">${D.ozet.cok.map((x) => `<li><span>${kac(x.ad)}</span><b>${x.adet} adet</b><small>${para(x.tutar)}</small></li>`).join('')}</ol>` : '<p>İlk satışınızdan sonra burada görünür.</p>'}</section>
  <section class="kart" id="bildirimK"></section></div>`;
  grafik($('#grafik')); bildirimKarti();
}
/** Tek seri sütun grafik: ölçü ekran genişliğinden alınır, renk tek, değer dokununca görünür. */
function grafik(e) {
  if (!e) return; const g = D.ozet.gunler, W = Math.max(240, e.clientWidth), H = 190, S = 8, A = 24, U = 16, enB = Math.max(...g.map((x) => x.tutar));
  if (!enB) { e.innerHTML = '<p>Son 30 günde sipariş yok. Mağaza adresinizi paylaşarak başlayabilirsiniz.</p>'; return; }
  const us = 10 ** Math.floor(Math.log10(enB)), tavan = [1, 1.5, 2, 3, 4, 5, 6, 8, 10].map((x) => x * us).find((x) => x >= enB), y = (t) => U + (H - U - A) * (1 - t / tavan), gen = (W - S * 2) / g.length, bar = Math.min(24, Math.max(3, gen - 2));
  e.innerHTML = `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="Son 30 günün sipariş tutarı, en yüksek gün ${para(enB)}">${[tavan, tavan / 2].map((t) => `<line x1="${S}" x2="${W - S}" y1="${y(t)}" y2="${y(t)}"/><text x="${S}" y="${y(t) - 4}">${para(Math.round(t))}</text>`).join('')}<line class="taban" x1="${S}" x2="${W - S}" y1="${H - A}" y2="${H - A}"/>
  ${g.map((x, i) => { const l = S + i * gen, h = H - A - y(x.tutar), b = l + (gen - bar) / 2, r = Math.min(4, bar / 2, h); return `<g data-g="${i}">${h > 0 ? `<path d="M${b} ${H - A}v${-(h - r)}q0 ${-r} ${r} ${-r}h${bar - 2 * r}q${r} 0 ${r} ${r}v${h - r}z"/>` : ''}<rect x="${l}" y="0" width="${gen}" height="${H - A}"/></g>`; }).join('')}
  ${[[0, 'start'], [15, 'middle'], [29, 'end']].map(([i, a]) => `<text x="${a === 'start' ? S : a === 'end' ? W - S : S + (i + .5) * gen}" y="${H - 6}" text-anchor="${a}">${i === 29 ? 'Bugün' : gunYaz(g[i].gun)}</text>`).join('')}</svg><div class="ipucu" hidden></div>`;
  const ip = $('.ipucu', e), goster = (o) => { const i = o.target.closest?.('[data-g]')?.dataset.g; e.querySelector('.ustunde')?.classList.remove('ustunde'); ip.hidden = i == null; if (i == null) return; const x = g[i]; o.target.closest('g').classList.add('ustunde'); ip.innerHTML = `<b>${para(x.tutar)}</b><span>${gunYaz(x.gun)}, ${x.adet} sipariş</span>`; ip.style.left = Math.min(W - ip.offsetWidth, Math.max(0, S + (+i + .5) * gen - ip.offsetWidth / 2)) + 'px'; };
  e.onpointermove = goster; e.onpointerdown = goster; e.onpointerleave = () => { ip.hidden = true; e.querySelector('.ustunde')?.classList.remove('ustunde'); };
}
let sonEn = innerWidth; addEventListener('resize', () => { if (innerWidth !== sonEn) { sonEn = innerWidth; if (D && sekme === 'ozet') grafik($('#grafik')); } });

/* Telefona bildirim: tarayıcının kendi bildirim sistemi, ek uygulama gerekmez. */
async function bildirimKarti() {
  const e = $('#bildirimK'), a = kok.dataset.bildirim; if (!e) return;
  const yaz = (m, d = '') => { e.innerHTML = `<h2>Sipariş bildirimi</h2><p>${m}</p>${d}`; };
  if (!a) return yaz('Panel açıkken yeni siparişler kendiliğinden görünür.');
  if (!('serviceWorker' in navigator) || !('PushManager' in window)) return yaz(/iP(hone|ad)/.test(navigator.userAgent) ? 'iPhone’da bildirim almak için bu sayfada Paylaş düğmesine dokunun, “Ana Ekrana Ekle”yi seçin ve paneli oradan açın.' : 'Bu tarayıcı bildirim göstermiyor. Panel açıkken yeni siparişler kendiliğinden görünür.');
  if (Notification.permission === 'denied') return yaz('Bu cihazda bildirimler kapalı. Tarayıcının site ayarlarından bu siteye izin verebilirsiniz.');
  const k = await navigator.serviceWorker.getRegistration('/panel'), var_ = await k?.pushManager.getSubscription();
  yaz(var_ ? 'Bu cihaza yeni sipariş geldiğinde bildirim gelir.' : 'Panel kapalıyken de haberiniz olsun: yeni sipariş geldiğinde bu cihaza bildirim gönderelim.', `<button class="d${var_ ? ' acik' : ''}" data-i="${var_ ? 'bildirimKapat' : 'bildirimAc'}">${var_ ? 'Bildirimi kapat' : 'Bildirimi aç'}</button>`);
}
async function bildirimAc() {
  if (await Notification.requestPermission() !== 'granted') { bildirimKarti(); throw new Error('Bildirim izni verilmedi.'); }
  await navigator.serviceWorker.register('/sw.js', { scope: '/panel' }); const k = await navigator.serviceWorker.getRegistration('/panel');
  if (!k.active) await new Promise((ok) => { const w = k.installing || k.waiting; w.addEventListener('statechange', () => w.state === 'activated' && ok()); });
  const ham = Uint8Array.from(atob(kok.dataset.bildirim.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
  let s; try { s = await k.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: ham }); } catch { throw new Error('Bu cihazda bildirim açılamadı. Başka bir tarayıcıyla deneyin.'); }
  await iste('/api/cihaz', { y: 'POST', g: { adres: s.endpoint } }); await bildirimKarti(); bildir('Bildirim açıldı.');
}
async function bildirimKapat() {
  const s = await (await navigator.serviceWorker.getRegistration('/panel'))?.pushManager.getSubscription();
  if (s) { await iste('/api/cihaz', { y: 'POST', g: { adres: s.endpoint, sil: true } }); await s.unsubscribe(); }
  await bildirimKarti(); bildir('Bildirim kapatıldı.');
}

/* ---------- Yazdırma ve dosya ---------- */
function yazdir(h) {
  $('#yazdir')?.remove(); const d = document.createElement('div'); d.id = 'yazdir'; d.innerHTML = h; document.body.append(d); document.body.classList.add('yaziciya');
  addEventListener('afterprint', () => { d.remove(); document.body.classList.remove('yaziciya'); }, { once: true });
  print();
}
const kareSvg = (t) => { const q = karekod.encode(t), n = q.size; return `<svg class="kare" viewBox="-4 -4 ${n + 8} ${n + 8}" role="img" aria-label="Mağaza adresinin karekodu" shape-rendering="crispEdges"><rect x="-4" y="-4" width="${n + 8}" height="${n + 8}" fill="#fff"/><path fill="#000" d="${q.modules.map((r, y) => r.map((v, x) => v ? `M${x} ${y}h1v1h-1z` : '').join('')).join('')}"/></svg>`; };
const afis = () => `<div class="afis"><h1>${kac(D.magaza.ad)}</h1>${kareSvg(adres())}<p>Telefonunuzun kamerasını karekoda tutun, ürünlerimizi görün ve sipariş verin.</p><b>${kac(adres().replace(/^https?:\/\//, ''))}</b></div>`;
const fis = (s) => `<div class="fis"><header><h1>${kac(D.magaza.ad)}</h1><div><b>Sipariş ${s.no}</b><br>${new Date(s.olusma).toLocaleString('tr-TR', { dateStyle: 'long', timeStyle: 'short' })}</div></header>
  <section><h2>${gelal(s) ? 'Mağazadan teslim' : 'Teslim edilecek kişi'}</h2><p><b>${kac(s.ad)}</b><br>${s.adres ? kac(s.adres) + '<br>' : ''}${s.telefon ? '+' + s.telefon : ''}</p>${s.notu ? `<p>Müşteri notu: ${kac(s.notu)}</p>` : ''}</section>
  <table><thead><tr><th>Ürün</th><th>Adet</th><th>Tutar</th></tr></thead><tbody>${s.kalemler.map((x) => `<tr><td>${kac(x.ad)}${x.secenek ? ` (${kac(x.secenek)})` : ''}</td><td>${x.adet}</td><td>${para(x.fiyat * x.adet)}</td></tr>`).join('')}${s.kargo ? `<tr><td>Kargo</td><td></td><td>${para(s.kargo)}</td></tr>` : ''}<tr class="top"><td>Toplam</td><td></td><td>${para(s.toplam)}</td></tr></tbody></table>
  <p>Ödeme: ${odemeAdi(s)}${s.odendi ? ', alındı' : ''}</p><p class="kucuk">Bu belge hazırlık fişidir, fatura yerine geçmez.</p></div>`;
function indir(ad, blob) { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = ad; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); }
function karekodPenceresi() {
  const d = document.createElement('dialog'); d.className = 'sor afis-d';
  d.innerHTML = `<div>${afis()}</div><div class="dugmeler"><button class="d" data-a="yaz">Afişi yazdır</button><button class="d acik" data-a="indir">Karekodu indir</button><button class="d acik" data-a="kapat">Kapat</button></div>`;
  document.body.append(d); d.showModal(); d.addEventListener('close', () => d.remove());
  d.addEventListener('click', (e) => {
    const a = e.target.closest('button')?.dataset.a;
    if (a === 'kapat') d.close();
    if (a === 'yaz') { d.close(); yazdir(afis()); }
    if (a === 'indir') { const q = karekod.encode(adres()), o = 24, n = (q.size + 8) * o, c = document.createElement('canvas'); c.width = c.height = n; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, n, n); x.fillStyle = '#000'; q.modules.forEach((r, i) => r.forEach((v, j) => v && x.fillRect((j + 4) * o, (i + 4) * o, o, o))); c.toBlob((b) => indir('karekod.png', b)); }
  });
}
const eskiGetir = async () => { const r = await iste('/api/siparisler/' + D.siparisler.at(-1).id); D.siparisler.push(...r.siparisler); D.dahaVar = r.dahaVar; };
async function excel() {
  while (D.dahaVar) await eskiGetir();
  // Hücre =, +, - ya da @ ile başlarsa Excel formül sanır: başına kesme işareti konur.
  const h = (v) => { let t = String(v ?? ''); if (/^[=+\-@\t\r]/.test(t)) t = "'" + t; return `"${t.replace(/"/g, '""')}"`; }, tl = (n) => (n / 100).toFixed(2).replace('.', ',');
  const s = [['Sipariş no', 'Tarih', 'Durum', 'Ad soyad', 'Telefon', 'Adres', 'Ürünler', 'Kargo (TL)', 'Toplam (TL)', 'Ödeme', 'Ödeme alındı', 'Teslimat', 'Takip no', 'Not'].map(h), ...D.siparisler.map((x) => [x.no, new Date(x.olusma).toLocaleString('tr-TR'), durumAdi(x), x.ad, x.telefon, x.adres, x.kalemler.map((y) => `${y.adet} × ${y.ad}${y.secenek ? ` (${y.secenek})` : ''}`).join(', '), tl(x.kargo), tl(x.toplam), odemeAdi(x), x.odendi ? 'Evet' : 'Hayır', gelal(x) ? 'Mağazadan' : 'Gönderim', x.takip, x.notu].map(h))];
  indir(`siparisler-${new Date().toISOString().slice(0, 10)}.csv`, new Blob(['\ufeff' + s.map((x) => x.join(';')).join('\r\n')], { type: 'text/csv;charset=utf-8' }));
}

/* ---------- Siparişler ---------- */
const duz = (t) => String(t).toLocaleLowerCase('tr').replace(/ı/g, 'i').normalize('NFD').replace(/[\u0300-\u036f]/g, '');
function siparisler(k) {
  const bekleyen = (s) => s.odeme === 'havale' && !s.odendi && s.durum !== 'iptal', l = D.siparisler.filter((s) => !suz || (suz === 'havale' ? bekleyen(s) : s.durum === suz));
  const sayi = (d) => D.siparisler.filter((s) => s.durum === d).length;
  k.className = 'p-ana ic';
  k.innerHTML = `<div class="bas"><h1>Siparişler</h1>${D.siparisler.length ? '<button class="d acik" data-i="excel">Excel’e aktar</button>' : ''}</div>${D.siparisler.length > 5 ? `<input class="ara" type="search" id="araS" placeholder="Ad, telefon ya da sipariş no" aria-label="Siparişlerde ara" value="${kac(araS)}">` : ''}${D.siparisler.length ? `<div class="suz">${['', ...Object.keys(DURUM)].filter((d) => !d || sayi(d)).map((d) => `<button data-suz="${d}" aria-pressed="${suz === d}">${d ? `${DURUM[d]} ${sayi(d)}` : 'Hepsi'}</button>`).join('')}${D.siparisler.some(bekleyen) ? `<button data-suz="havale" aria-pressed="${suz === 'havale'}">Havale bekleyen ${D.siparisler.filter(bekleyen).length}</button>` : ''}</div>` : '<p>Henüz sipariş yok. Mağaza adresinizi paylaştığınızda gelen siparişler burada görünür.</p>'}
  ${l.map((s) => `<details class="siparis" data-id="${s.id}" data-ara="${kac(duz(`${s.no} ${s.ad} ${s.telefon} 0${String(s.telefon).slice(2)}`))}"${acik.has(s.id) ? ' open' : ''}><summary><span class="rozet ${s.durum}">${durumAdi(s)}</span><strong>${s.no}, ${kac(s.ad)}</strong><b>${para(s.toplam)}</b><small>${new Date(s.olusma).toLocaleString('tr-TR', { day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' })}, ${s.kalemler.reduce((t, x) => t + x.adet, 0)} ürün${gelal(s) ? ', mağazadan teslim' : ''}${s.odendi ? ', ödendi' : bekleyen(s) ? ', havale bekleniyor' : ''}</small></summary>
  <div class="s-detay"><ul>${s.kalemler.map((x) => `<li><span>${x.adet} × ${kac(x.ad)}${x.secenek ? ` (${kac(x.secenek)})` : ''}</span><b>${para(x.fiyat * x.adet)}</b></li>`).join('')}${s.kargo ? `<li><span>Kargo</span><b>${para(s.kargo)}</b></li>` : ''}</ul>
  ${s.telefon ? `<p>${s.adres ? kac(s.adres) + '<br>' : ''}<a href="tel:+${s.telefon}">+${s.telefon}</a>${s.notu ? `<br>Not: ${kac(s.notu)}` : ''}</p>` : '<p>Müşteri bilgisi silindi.</p>'}${s.takip ? `<p>Kargo takip: <b>${kac(s.takip)}</b></p>` : ''}<p>Teslimat: <b>${gelal(s) ? 'Mağazadan teslim' : 'Adrese gönderim'}</b><br>Ödeme: <b>${odemeAdi(s)}</b>${s.odendi ? ', alındı' : ''}</p>
  <div class="dugmeler">${sonraki(s) ? `<button class="d" data-durum="${sonraki(s)[0]}">${sonraki(s)[1]}</button>` : ''}${s.durum === 'iptal' ? '' : `<button class="d acik" data-odendi="${s.odendi ? 0 : 1}">${s.odendi ? 'Ödeme alınmadı yap' : 'Ödeme alındı'}</button>`}<button class="d acik" data-i="fis">Fişi yazdır</button>${s.telefon ? `<a class="d acik" target="_blank" rel="noopener" href="https://wa.me/${s.telefon}?text=${encodeURIComponent(`Merhaba, ${D.magaza.ad} mağazasından ${s.no} numaralı siparişiniz için yazıyorum. Durumu buradan görebilirsiniz: ${location.origin}/takip/${s.anahtar}`)}">WhatsApp’tan yaz</a>` : ''}${['teslim', 'iptal'].includes(s.durum) ? (s.telefon ? '<button class="d acik" data-i="kisisel">Müşteri bilgisini sil</button>' : '') : '<button class="d kirmizi" data-durum="iptal">İptal et</button>'}</div></div></details>`).join('')}<p id="yokS" hidden>Aramanıza uyan sipariş yok.</p>${D.dahaVar ? '<button class="d acik" data-i="eski">Daha eski siparişleri göster</button>' : ''}`;
  const suzA = () => { const a = duz($('#araS')?.value || '').trim(); let n = 0; k.querySelectorAll('.siparis').forEach((d) => { d.hidden = !!a && !d.dataset.ara.includes(a); n += !d.hidden; }); $('#yokS').hidden = n > 0 || !a; };
  $('#araS')?.addEventListener('input', (e) => { araS = e.target.value; suzA(); }); if (araS) suzA();
  k.querySelectorAll('details').forEach((d) => d.addEventListener('toggle', () => acik[d.open ? 'add' : 'delete'](+d.dataset.id)));
}
let azU = false;
function urunler(k) {
  k.className = 'p-ana ic';
  k.innerHTML = `<div class="bas"><h1>Ürünler</h1><button class="d" data-i="yeniUrun">Ürün ekle</button></div>${D.urunler.length > 8 ? '<input class="ara" type="search" id="araU" placeholder="Ürün ara" aria-label="Ürünlerde ara">' : ''}${azU ? `<div class="suz"><button data-i="azKapat" aria-pressed="true">Stoğu azalanlar</button><button data-i="azKapat" aria-pressed="false">Hepsi</button></div>` : ''}${D.urunler.length ? `<ul class="u-liste">${(azU ? azalan() : D.urunler).map((u, i) => { const t = u.secenekler.reduce((a, s) => a + s.stok, 0); return `<li data-ara="${kac(duz(u.ad + ' ' + u.kategori))}">${u.fotolar[0] ? `<img src="/vitrinac/foto/k/${u.fotolar[0]}.webp" alt="" loading="lazy">` : `<span class="foto-yok">${kac(u.ad[0])}</span>`}<div><b>${kac(u.ad)}</b><small>${u.indirim != null ? `<s>${para(u.onceki)}</s> ${para(u.indirim)}, indirimde` : para(u.fiyat)}${u.gizli ? ', mağazada gizli' : ''}</small><small${t < 3 ? ' class="az"' : ''}>${t ? `Stok ${t}` : 'Tükendi'}${t && u.secenekler.length > 1 && u.secenekler.some((s) => !s.stok) ? `, biten: ${kac(u.secenekler.filter((s) => !s.stok).map((s) => s.ad).join(', '))}` : ''}</small></div><div class="u-is">${i && !azU ? `<button class="ince" data-basa="${u.id}" aria-label="${kac(u.ad)} başa al">Başa al</button>` : ''}<button class="d acik" data-duzenle="${u.id}" aria-label="${kac(u.ad)} düzenle">Düzenle</button></div></li>`; }).join('')}</ul>` : '<p>Henüz ürün yok. Bir fotoğraf, ad ve fiyat yeter.</p>'}`;
  $('#araU')?.addEventListener('input', (e) => { const a = duz(e.target.value).trim(); k.querySelectorAll('.u-liste li').forEach((l) => { l.hidden = !l.dataset.ara.includes(a); }); });
}

/* Fotoğraf telefonda küçültülür: en uzun kenar 1400 px, en fazla 400 KB; liste için bir de 640 px'lik hâli gider. */
const BUYUK = [[1400, .82], [1200, .76], [1000, .7], [800, .62]], KUCUK = [[640, .76], [560, .68], [480, .6]];
async function kucult(dosya, olculer = BUYUK, sinir = 400 * 1024) {
  const u = URL.createObjectURL(dosya), i = new Image();
  try { i.src = u; await i.decode(); } catch { throw new Error('Bu dosya fotoğraf olarak açılamadı.'); } finally { setTimeout(() => URL.revokeObjectURL(u), 1000); }
  for (const [en, kalite] of olculer) {
    const o = Math.min(1, en / Math.max(i.naturalWidth, i.naturalHeight)), c = document.createElement('canvas');
    c.width = Math.max(1, Math.round(i.naturalWidth * o)); c.height = Math.max(1, Math.round(i.naturalHeight * o));
    const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.drawImage(i, 0, 0, c.width, c.height);
    let b = await new Promise((r) => c.toBlob(r, 'image/webp', kalite));
    if (b?.type !== 'image/webp') b = await new Promise((r) => c.toBlob(r, 'image/jpeg', kalite)); // Safari webp yazamaz
    if (b && b.size <= sinir) return b;
  }
  throw new Error('Fotoğraf küçültülemedi, başka bir fotoğraf deneyin.');
}
const fotoGonder = async (dosya) => { const b = await kucult(dosya), k = await kucult(dosya, KUCUK, 85 * 1024).catch(() => null), ayni = k?.type === b.type; return (await iste('/api/foto', { y: 'POST', ham: ayni ? new Blob([k, b], { type: b.type }) : b, tur: b.type, ek: ayni ? { 'x-kucuk': k.size } : {} })).id; };

function urunFormu(u) {
  $('main', kok).classList.add('formda');
  const k = $('#ic'), y = u ? structuredClone(u) : { ad: '', aciklama: '', kategori: '', fiyat: 0, fotolar: [], gizli: 0, secenekler: [{ ad: '', stok: 1 }] };
  k.innerHTML = `<form class="kart" novalidate><h1>${u ? 'Ürünü düzenle' : 'Yeni ürün'}</h1>
  <div class="alan"><span id="fEt"><b>Fotoğraflar</b></span><div class="fotolar"></div><small>İlk fotoğraf mağazada kapak olur. En fazla 6 tane.</small></div>
  <div class="alan"><label for="u-ad">Ürün adı</label><input id="u-ad" name="ad" required minlength="2" maxlength="80" value="${kac(y.ad)}"></div>
  <div class="yan"><div class="alan"><label for="u-fiyat">Fiyat (TL)</label><input id="u-fiyat" name="fiyat" inputmode="decimal" required maxlength="12" value="${u ? yazKurus(y.fiyat) : ''}"></div><div class="alan"><label for="u-kat">Kategori (isteğe bağlı)</label><input id="u-kat" name="kategori" maxlength="30" list="katlar" value="${kac(y.kategori)}"><datalist id="katlar">${[...new Set(D.urunler.map((x) => x.kategori).filter(Boolean))].map((x) => `<option value="${kac(x)}">`).join('')}</datalist></div></div>
  ${u ? `<div class="alan"><label for="u-ind">İndirimli fiyat (isteğe bağlı)</label><input id="u-ind" name="indirim" inputmode="decimal" maxlength="12" value="${u.indirim == null ? '' : yazKurus(u.indirim)}"><small>${u.indirim == null ? 'Yazarsanız ürün bu fiyattan satılır. Üstü çizili eski fiyatı sistem koyar: indirimden önceki son 10 günün en düşük fiyatı (Fiyat Etiketi Yönetmeliği).' : `Mağazada üstü çizili fiyat: ${para(u.onceki)}. İndirimi bitirmek için alanı boşaltın.`}</small></div>` : ''}
  <div class="alan"><label for="u-ac">Açıklama (isteğe bağlı)</label><textarea id="u-ac" name="aciklama" maxlength="1500">${kac(y.aciklama)}</textarea></div>
  <fieldset><legend>Stok</legend><div class="sec"></div><button class="ince" type="button" data-e="sec">Beden, ölçü ya da renk ekle</button></fieldset>
  <label class="onay"><input type="checkbox" name="gizli"${y.gizli ? ' checked' : ''}><span>Mağazada gizle</span></label>
  <p class="hata" role="alert" hidden></p><div class="dugmeler"><button class="d buyuk">Kaydet</button><button class="d acik" type="button" data-e="vazgec">Vazgeç</button>${u && D.urunler[0].id !== u.id ? `<button class="d acik" type="button" data-basa="${u.id}">Listenin başına al</button>` : ''}${u ? '<button class="d kirmizi" type="button" data-e="sil">Ürünü sil</button>' : ''}</div></form>`;
  const f = $('form', k), fk = $('.fotolar', f), sk = $('.sec', f);
  const fCiz = () => { fk.innerHTML = y.fotolar.map((x, i) => `<div><img src="/vitrinac/foto/k/${x}.webp" alt="Fotoğraf ${i + 1}"><button type="button" data-fsil="${i}">Kaldır</button></div>`).join('') + (y.fotolar.length < 6 ? '<label class="yukle"><span>Fotoğraf ekle</span><input type="file" accept="image/*" multiple aria-label="Fotoğraf ekle"></label>' : ''); };
  const sOku = () => sk.querySelectorAll('[data-n]').forEach((r) => { const s = y.secenekler[r.dataset.n]; if ($('.sad', r)) s.ad = $('.sad', r).value; s.stok = $('.sst', r).value === '' ? NaN : Number($('.sst', r).value); });
  const sCiz = () => { const cok = y.secenekler.length > 1 || y.secenekler[0].ad || y.cok; sk.innerHTML = y.secenekler.map((s, i) => `<div data-n="${i}" class="${cok ? '' : 'tek'}">${cok ? `<div class="alan"><label for="sa${i}">Seçenek</label><input id="sa${i}" class="sad" maxlength="24" placeholder="S, 38, Kırmızı…" value="${kac(s.ad)}"></div>` : ''}<div class="alan"><label for="ss${i}">Adet</label><input id="ss${i}" class="sst" type="number" inputmode="numeric" min="0" max="99999" step="1" required value="${Number.isNaN(s.stok) ? '' : s.stok}"></div>${cok ? `<button type="button" class="ince" data-ssil="${i}" aria-label="Seçeneği kaldır">Kaldır</button>` : ''}</div>`).join(''); };
  fCiz(); sCiz();
  fk.addEventListener('change', async (e) => {
    const d = [...e.target.files].slice(0, 6 - y.fotolar.length), et = $('.yukle span', fk); f.setAttribute('aria-busy', 'true'); $('.buyuk', f).disabled = true;
    for (const [i, x] of d.entries()) { et.textContent = `Yükleniyor ${i + 1}/${d.length}`; try { y.fotolar.push(await fotoGonder(x)); } catch (h) { hata(h); break; } }
    $('.buyuk', f).disabled = false; f.removeAttribute('aria-busy'); fCiz();
  });
  f.addEventListener('click', async (e) => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.fsil) { y.fotolar.splice(+b.dataset.fsil, 1); fCiz(); }
    else if (b.dataset.ssil) { sOku(); y.secenekler.splice(+b.dataset.ssil, 1); if (!y.secenekler.length) { y.secenekler = [{ ad: '', stok: 1 }]; y.cok = false; } sCiz(); }
    else if (b.dataset.e === 'sec') { sOku(); if (y.secenekler.length === 1 && !y.secenekler[0].ad && !y.cok) y.cok = true; else if (y.secenekler.length < 20) y.secenekler.push({ ad: '', stok: 1 }); sCiz(); [...sk.querySelectorAll('.sad')].at(-1).focus(); }
    else if (b.dataset.e === 'vazgec') icerik();
    else if (b.dataset.e === 'sil' && await sor('Ürün silinsin mi?', `“${u.ad}” mağazadan kalkar, fotoğrafları silinir. Eski siparişler etkilenmez.`, 'Ürünü sil')) { try { await iste('/api/urun/' + u.id, { y: 'DELETE' }); await yukle(); ciz(); bildir('Ürün silindi.'); } catch (h) { hata(h); } }
  });
  form(f, async () => {
    sOku(); const fiyat = kurus(f.fiyat.value);
    if (!fiyat || fiyat < 100) throw new Error('Fiyatı 1.250 ya da 99,90 gibi yazın.');
    const ind = f.indirim?.value.trim() ? kurus(f.indirim.value) : null; if (f.indirim?.value.trim() && !ind) throw new Error('İndirimli fiyatı 1.250 ya da 99,90 gibi yazın.');
    if (y.secenekler.some((s) => !Number.isInteger(s.stok))) throw new Error('Stok adedini tam sayı olarak yazın.');
    await iste('/api/urun' + (u ? '/' + u.id : ''), { y: u ? 'PUT' : 'POST', g: { ad: f.ad.value, aciklama: f.aciklama.value, kategori: f.kategori.value, fiyat, indirim: ind, fotolar: y.fotolar, gizli: f.gizli.checked, secenekler: y.secenekler.map(({ id, ad, stok }) => ({ id, ad, stok })) } });
    await yukle(); ciz(); scrollTo(0, 0); bildir('Ürün kaydedildi.');
  });
  scrollTo(0, 0); if (!u) f.ad.focus({ preventScroll: true });
}

const acikK = new Set(['Görünüm']);
function magaza(k) {
  const m = D.magaza, a = (ad, et, d = '', ek = '', ip = '') => `<div class="alan"><label for="m-${ad}">${et}</label><input id="m-${ad}" name="${ad}" value="${kac(d)}" ${ek}>${ip ? `<small>${ip}</small>` : ''}</div>`, kutu = (ad, et, d) => `<label class="onay"><input type="checkbox" name="${ad}"${d ? ' checked' : ''}><span>${et}</span></label>`;
  k.className = 'p-ana ic';
  k.innerHTML = `<h1>Mağazam</h1>
  <form class="kart" data-f="gorunum" novalidate><h2>Görünüm</h2>${a('ad', 'Mağaza adı', m.ad, 'required minlength="2" maxlength="40"')}${a('slogan', 'Kısa tanıtım', m.slogan, 'maxlength="120"', 'Mağazanın en üstünde, adınızın altında görünür.')}${a('duyuru', 'Duyuru şeridi (isteğe bağlı)', m.duyuru, 'maxlength="140"', 'Bütün sayfaların en üstünde görünür. Örneğin: Bayram boyunca kargo çıkışı yok.')}
  <div class="alan"><label for="m-hakkinda">Mağaza hakkında (isteğe bağlı)</label><textarea id="m-hakkinda" name="hakkinda" maxlength="1200" placeholder="Ne yaptığınızı ve nasıl çalıştığınızı birkaç cümleyle anlatın.">${kac(m.hakkinda)}</textarea></div>
  <fieldset><legend>Renk</legend><div class="renkler">${[['zeytin', 'Zeytin'], ['gul', 'Gül'], ['deniz', 'Deniz'], ['toprak', 'Toprak'], ['gece', 'Gece'], ['sade', 'Sade']].map(([r, t]) => `<label data-r="${r}"><input type="radio" name="renk" value="${r}"${m.renk === r ? ' checked' : ''}><span>${t}</span></label>`).join('')}</div></fieldset>
  <fieldset><legend>Yazı tipi</legend><div class="renkler">${[['sade', 'Sade', ''], ['vitrin', 'Vitrin', 'vitrinf']].map(([r, t, s]) => `<label class="y"><input type="radio" name="yazi" value="${r}"${m.yazi === r ? ' checked' : ''}><span class="${s}">${t}</span></label>`).join('')}</div></fieldset>
  <div class="alan"><b>Kapak fotoğrafı (isteğe bağlı)</b>${m.kapak ? `<img class="kapak-o" src="/vitrinac/foto/${m.kapak}.webp" alt="Kapak">` : ''}<label class="yukle genis"><span id="kapakYazi">${m.kapak ? 'Kapağı değiştir' : 'Kapak ekle'}</span><input type="file" accept="image/*" id="kapak" aria-label="Kapak fotoğrafı"></label>${m.kapak ? '<button class="ince" type="button" data-i="kapakSil">Kapağı kaldır</button>' : ''}</div>
  <p class="hata" role="alert" hidden></p><button class="d">Görünümü kaydet</button></form>
  <form class="kart" data-f="iletisim" novalidate><h2>İletişim ve satıcı</h2><div class="yan">${a('whatsapp', 'WhatsApp numarası', m.whatsapp && '+' + m.whatsapp, 'type="tel" inputmode="tel" autocomplete="tel" maxlength="20" placeholder="05…"')}${a('instagram', 'Instagram (isteğe bağlı)', m.instagram, 'maxlength="80" autocapitalize="none"')}${a('sehir', 'İlçe ve şehir', m.sehir, 'maxlength="40"')}</div>
  ${a('satici_ad', 'Satıcının adı ya da unvanı', m.satici_ad, 'maxlength="120"', 'Müşterileriniz “Satıcı, teslimat ve iade” sayfasında görür.')}${a('satici_adres', 'Satıcı adresi', m.satici_adres, 'maxlength="250"')}<div class="yan">${a('satici_eposta', 'Satıcı e-postası', m.satici_eposta, 'type="email" inputmode="email" maxlength="120"')}${a('satici_vergi', 'Vergi dairesi ve numarası', m.satici_vergi, 'maxlength="80"', 'Şahıs şirketiyseniz T.C. kimlik numaranızı yazmadan önce mali müşavirinize danışın.')}</div>
  <p class="hata" role="alert" hidden></p><button class="d">Bilgileri kaydet</button></form>
  <form class="kart" data-f="teslim" novalidate><h2>Teslimat ve iade</h2>${kutu('gonder', 'Kargo ya da kurye ile gönderiyorum', m.gonder)}<div class="yan" data-bagli="gonder">${a('kargo', 'Kargo ücreti (TL)', yazKurus(m.kargo), 'inputmode="decimal" maxlength="10"', 'Almıyorsanız 0 yazın.')}${a('kargo_limit', 'Kaç TL üzeri ücretsiz?', yazKurus(m.kargo_limit), 'inputmode="decimal" maxlength="10"', 'Böyle bir sınır yoksa 0 yazın.')}</div>
  ${kutu('gelal', 'Müşteri mağazadan teslim alabilir', m.gelal)}<div data-bagli="gelal">${a('gelal_bilgi', 'Teslim alma adresi ve saatleri', m.gelal_bilgi, 'maxlength="200" placeholder="Örneğin: Cumhuriyet Cad. No: 5, hafta içi 10.00–18.00"')}</div>
  <div class="alan"><label for="m-teslim">Teslimat bilgisi</label><textarea id="m-teslim" name="teslim" maxlength="600" placeholder="Örneğin: Siparişler iki iş günü içinde kargoya verilir.">${kac(m.teslim)}</textarea></div><div class="alan"><label for="m-iade">İade bilgisi</label><textarea id="m-iade" name="iade" maxlength="600" placeholder="Örneğin: Teslimden sonra 14 gün içinde iade edebilirsiniz.">${kac(m.iade)}</textarea></div>
  <p class="hata" role="alert" hidden></p><button class="d">Teslimatı kaydet</button></form>
  <form class="kart" data-f="odeme" novalidate><h2>Ödeme</h2><p>Müşterinizin ödemesi doğrudan size gelir, araya biz girmeyiz. Hiçbirini seçmezseniz ödemeyi WhatsApp’tan kararlaştırırsınız.</p>
  ${kutu('havale', 'Havale ya da EFT', m.havale)}<div class="yan" data-bagli="havale">${a('iban', 'IBAN', m.iban.replace(/(.{4})(?=.)/g, '$1 '), 'maxlength="34" autocapitalize="characters" autocomplete="off" placeholder="TR…"', 'Yalnızca sipariş veren müşteri görür.')}${a('iban_ad', 'Hesap sahibi', m.iban_ad, 'maxlength="80"')}</div>
  ${kutu('kapida', 'Kapıda ya da mağazada ödeme', m.kapida)}<p class="hata" role="alert" hidden></p><button class="d">Ödemeyi kaydet</button></form>
  <form class="kart" data-f="adres" novalidate><h2>Mağaza adresi</h2><p>Numaralı adresiniz hep çalışır: <b>${location.host}/magaza${m.no}</b></p>${a('kisa_ad', 'Kısa adres (isteğe bağlı)', m.kisa_ad || '', 'maxlength="30" autocapitalize="none" spellcheck="false" placeholder="nar-cicek"', `Yazarsanız mağazanız ${location.host}/nar-cicek gibi açılır.`)}<p class="hata" role="alert" hidden></p><button class="d">Adresi kaydet</button></form>
  <form class="kart" data-f="sifre" novalidate><h2>Hesap ve şifre</h2><p>Giriş e-postanız: <b>${kac(D.hesap.eposta)}</b></p><input type="email" value="${kac(D.hesap.eposta)}" autocomplete="username" hidden><div class="yan">${a('eski', 'Şu anki şifre', '', 'type="password" required autocomplete="current-password" maxlength="200"')}${a('yeni', 'Yeni şifre', '', 'type="password" required autocomplete="new-password" minlength="8" maxlength="200"', 'En az 8 harf ya da rakam. Diğer cihazlardaki oturumlar kapanır.')}</div><p class="hata" role="alert" hidden></p><button class="d">Şifremi değiştir</button></form>
  <section class="kart"><h2>Mağazayı kapat</h2><p>${m.durum === 'kapali' ? 'Mağazanız şu an kapalı, müşteriler göremez.' : 'Tatilde ya da sayımda mağazayı geçici olarak kapatabilirsiniz. Ürünleriniz silinmez.'}</p><div class="dugmeler">${m.durum === 'askida' ? '' : `<button class="d acik" data-i="acKapa">${m.durum === 'kapali' ? 'Mağazayı aç' : 'Geçici olarak kapat'}</button>`}<button class="d kirmizi" data-i="hesapSil">Hesabımı sil</button></div></section>`;
  // Uzun ayarlar başlık başlık açılır; kaydedince açık olan açık kalır.
  k.querySelectorAll('.kart').forEach((e) => { const d = document.createElement('details'), s = document.createElement('summary'), h = $('h2', e), ad = h.textContent; d.className = 'kart-d'; d.open = acikK.has(ad); s.append(h); e.before(d); d.append(s, e); d.addEventListener('toggle', () => acikK[d.open ? 'add' : 'delete'](ad)); });
  const kaydet = async (g, soz) => { await iste('/api/magaza', { y: 'PUT', g }); const y = scrollY; await yukle(); ciz(); scrollTo(0, y); bildir(soz); };
  const oku = { gorunum: (f) => ({ ad: f.ad.value, slogan: f.slogan.value, duyuru: f.duyuru.value, hakkinda: f.hakkinda.value, renk: f.renk.value, yazi: f.yazi.value }), iletisim: (f) => Object.fromEntries(['whatsapp', 'instagram', 'sehir', 'satici_ad', 'satici_adres', 'satici_eposta', 'satici_vergi'].map((x) => [x, f[x].value])), adres: (f) => ({ kisa_ad: f.kisa_ad.value }),
    teslim: (f) => { const kargo = kurus(f.kargo.value || 0), kargo_limit = kurus(f.kargo_limit.value || 0); if (kargo == null || kargo_limit == null) throw new Error('Kargo tutarını 89,90 gibi yazın.'); return { gonder: f.gonder.checked, gelal: f.gelal.checked, gelal_bilgi: f.gelal_bilgi.value, kargo, kargo_limit, teslim: f.teslim.value, iade: f.iade.value }; },
    odeme: (f) => ({ havale: f.havale.checked, iban: f.iban.value, iban_ad: f.iban_ad.value, kapida: f.kapida.checked }) };
  k.querySelectorAll('[data-bagli]').forEach((e) => { const c = e.closest('form')[e.dataset.bagli], u = () => { e.hidden = !c.checked; }; c.addEventListener('change', u); u(); });
  k.querySelectorAll('form').forEach((f) => form(f, async () => {
    if (f.dataset.f !== 'sifre') return kaydet(oku[f.dataset.f](f), 'Kaydedildi.');
    const e = D.hesap.eposta; await iste('/api/sifre', { y: 'POST', g: { eski: await kanit(e, f.eski.value), kanit: await kanit(e, f.yeni.value) } }); f.reset(); bildir('Şifreniz değişti.');
  }));
  $('#kapak').addEventListener('change', async (e) => { if (!e.target.files[0]) return; $('#kapakYazi').textContent = 'Yükleniyor…'; try { await kaydet({ kapak: await fotoGonder(e.target.files[0]) }, 'Kapak değişti.'); } catch (h) { $('#kapakYazi').textContent = 'Kapak ekle'; hata(h); } });
  k.onclick = async (e) => {
    const i = e.target.closest('[data-i]')?.dataset.i;
    try {
      if (i === 'kapakSil') await kaydet({ kapak: null }, 'Kapak kaldırıldı.');
      if (i === 'acKapa') await kaydet({ durum: m.durum === 'kapali' ? 'acik' : 'kapali' }, m.durum === 'kapali' ? 'Mağaza açıldı.' : 'Mağaza kapatıldı.');
      if (i === 'hesapSil') { const c = await sor('Hesabınız silinsin mi?', 'Mağazanız, ürünleriniz ve siparişleriniz kalıcı olarak silinir. Onaylamak için mağaza numaranızı yazın.', 'Kalıcı olarak sil', `Mağaza numarası (${m.no})`); if (c) { await iste('/api/hesap-sil', { y: 'POST', g: { no: c.deger.trim() } }); location.href = '/vitrinac/'; } }
    } catch (h) { hata(h); }
  };
}

kok.addEventListener('click', async (e) => {
  const b = e.target.closest('button'); if (!b) return; const v = b.dataset;
  try {
    if (v.s) { sekme = v.s; azU = false; $('#ic').onclick = null; ciz(); scrollTo(0, 0); }
    else if (v.git) { sekme = v.git; ciz(); if (v.odak === 'urun') urunFormu(); else { const e = $({ whatsapp: '#m-whatsapp', satici: '#m-satici_ad', teslim: '#m-teslim' }[v.odak]); e.closest('details').open = true; e.focus(); } }
    else if (v.suz !== undefined) { suz = v.suz; icerik(); }
    else if (v.i === 'cikis') { await iste('/api/cikis', { y: 'POST', g: {} }); location.href = '/vitrinac/'; }
    else if (v.i === 'kopyala') { await navigator.clipboard.writeText(adres()); bildir('Adres kopyalandı.'); }
    else if (v.gitsuz) { sekme = 'siparis'; suz = v.gitsuz; ciz(); scrollTo(0, 0); }
    else if (v.gitaz) { sekme = 'urun'; azU = true; ciz(); scrollTo(0, 0); }
    else if (v.i === 'azKapat') { azU = false; icerik(); }
    else if (v.i === 'karekod') karekodPenceresi();
    else if (v.i === 'excel') { b.disabled = true; try { await excel(); } finally { b.disabled = false; } }
    else if (v.i === 'eski') { b.disabled = true; try { await eskiGetir(); } finally { b.disabled = false; } icerik(); }
    else if (v.i === 'bildirimAc') await bildirimAc();
    else if (v.i === 'bildirimKapat') await bildirimKapat();
    else if (v.i === 'fis') yazdir(fis(D.siparisler.find((x) => x.id === +b.closest('.siparis').dataset.id)));
    else if (v.basa) { await iste(`/api/urun/${v.basa}/basa`, { y: 'POST', g: {} }); await yukle(); ciz(); bildir('Ürün listenin başına alındı.'); }
    else if (v.odendi) { await iste('/api/siparis/' + b.closest('.siparis').dataset.id, { y: 'PUT', g: { odendi: v.odendi === '1' } }); await yukle(); ciz(); bildir(v.odendi === '1' ? 'Ödeme alındı olarak işaretlendi.' : 'Ödeme işareti kaldırıldı.'); }
    else if (v.i === 'yeniUrun') urunFormu();
    else if (v.duzenle) urunFormu(D.urunler.find((u) => u.id === +v.duzenle));
    else if (v.durum || v.i === 'kisisel') {
      const id = +b.closest('.siparis').dataset.id, s = D.siparisler.find((x) => x.id === id), g = v.i ? { kisiselSil: true } : { durum: v.durum };
      if (v.durum === 'iptal' && !await sor('Sipariş iptal edilsin mi?', `${s.no} numaralı siparişin ürünleri stoğa geri döner. Bu işlem geri alınamaz.`, 'Siparişi iptal et')) return;
      if (v.i && !await sor('Müşteri bilgisi silinsin mi?', 'Ad, telefon, adres ve not silinir. Ürünler ve tutar kalır.', 'Bilgileri sil')) return;
      if (v.durum === 'kargoda' && !gelal(s)) { const c = await sor('Kargoya verildi', 'Takip numarası yazarsanız müşteriniz sipariş sayfasında görür. Boş da bırakabilirsiniz.', 'Kargoda olarak işaretle', 'Takip numarası'); if (!c) return; g.takip = c.deger; }
      await iste('/api/siparis/' + id, { y: 'PUT', g }); await yukle(); ciz(); bildir(v.i ? 'Müşteri bilgisi silindi.' : `Sipariş ${s.no}: ${durumAdi(s, v.durum)}.`);
    }
  } catch (h) { hata(h); }
});
yukle().then(ciz).catch(hata);
// Panel açıkken yeni sipariş gelirse kendiliğinden görünsün (form doluyken dokunma).
setInterval(async () => {
  if (document.hidden || !D || $('dialog[open]') || $('main.formda')) return;
  try {
    const { id } = await iste('/api/son'); if (!id || id === D.siparisler[0]?.id) return;
    await yukle(); if (sekme === 'magaza') { const n = D.siparisler.filter((s) => s.durum === 'yeni').length; document.title = `(${n}) ${D.magaza.ad} paneli`; } else ciz(); // yarım kalan form silinmesin
    bildir('Yeni sipariş geldi.');
  } catch { /* sonraki turda */ }
}, 2500);
