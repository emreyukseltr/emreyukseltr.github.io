/* Paylaşım görseli: ürünün fotoğrafından Instagram hikâyesi ya da gönderisi hazırlar. Telefonda çizilir, sunucuya gitmez. */
import { $, kac, para, fotoYolu } from './ortak.js?v=950ebd';
import { resimAc } from './fotoduzen.js?v=950ebd';
const BOY = { hikaye: [1080, 1920], gonderi: [1080, 1350] };
const sigdir = (x, metin, en, punto, kalin, yazi) => { // satırlara böler, sığana kadar küçültür
  for (let p = punto; p > 34; p -= 4) { x.font = `${kalin} ${p}px ${yazi}`; const s = []; let l = ''; for (const k of metin.split(/\s+/)) { const y = l ? l + ' ' + k : k; if (x.measureText(y).width > en && l) { s.push(l); l = k; } else l = y; } s.push(l); if (s.length < 3 && s.every((q) => x.measureText(q).width <= en)) return { p, s }; }
  return { p: 34, s: [metin] };
};
async function ciz(c, u, D, adres, bicim) {
  const [W, H] = BOY[bicim]; c.width = W; c.height = H; const x = c.getContext('2d'), i = u.fotolar.length ? await resimAc(fotoYolu(u.fotolar[0])) : null, yazi = D.yazi === 'vitrin' ? 'Bricolage, Onest, sans-serif' : 'Onest, sans-serif';
  await Promise.all([document.fonts.load(`700 90px ${yazi.split(',')[0]}`, u.ad + 'ığşİ'), document.fonts.load('600 40px Onest', u.ad + 'ığşİ')]);
  const ust = bicim === 'hikaye' ? 300 : 0; let acik = false;
  if (i) { // fotoğrafın kenarları görselin tamamına yayılır
    const k = document.createElement('canvas'), o = 30 / W; k.width = 30; k.height = Math.round(H * o); const y = k.getContext('2d', { willReadFrequently: true }), n = Math.min(i.naturalWidth, i.naturalHeight), sx = (i.naturalWidth - n) / 2, sy = (i.naturalHeight - n) / 2, a = Math.round(ust * o), b = 30;
    if (a) y.drawImage(i, sx, sy, n, n * .05, 0, 0, 30, a); y.drawImage(i, sx, sy + n * .95, n, n * .05, 0, a + b, 30, k.height - a - b); y.drawImage(i, sx, sy, n, n, 0, a, 30, b);
    x.imageSmoothingQuality = 'high'; const ara = document.createElement('canvas'); ara.width = 135; ara.height = Math.round(H / 8); const z = ara.getContext('2d'); z.imageSmoothingQuality = 'high'; z.drawImage(k, 0, 0, 135, ara.height); x.drawImage(ara, 0, 0, W, H);
    const f = document.createElement('canvas'); f.width = f.height = W; const q = f.getContext('2d'); q.imageSmoothingQuality = 'high'; q.drawImage(i, sx, sy, n, n, 0, 0, W, W); q.globalCompositeOperation = 'destination-in'; const m = q.createLinearGradient(0, 0, 0, W); m.addColorStop(0, ust ? '#0000' : '#000'); m.addColorStop(.1, '#000'); m.addColorStop(.8, '#000'); m.addColorStop(1, '#0000'); q.fillStyle = m; q.fillRect(0, 0, W, W); x.drawImage(f, 0, ust);
    const p = y.getImageData(0, Math.min(k.height - 4, a + b), 30, 4).data; let l = 0; for (let j = 0; j < p.length; j += 4) l += (.2126 * p[j] + .7152 * p[j + 1] + .0722 * p[j + 2]) / 255; acik = l / (p.length / 4) > .5;
  } else { x.fillStyle = '#23211d'; x.fillRect(0, 0, W, H); }
  const yazar = acik ? '#17130e' : '#fff', ters = acik ? '255,255,255' : '12,10,8', g = x.createLinearGradient(0, H - 760, 0, H); g.addColorStop(0, `rgba(${ters},0)`); g.addColorStop(.6, `rgba(${ters},.5)`); g.addColorStop(1, `rgba(${ters},.66)`); x.fillStyle = g; x.fillRect(0, H - 760, W, 760);
  x.fillStyle = yazar; x.textBaseline = 'alphabetic'; const alt = H - (bicim === 'hikaye' ? 300 : 90), ad = sigdir(x, u.ad, W - 160, 118, 700, yazi);
  x.font = '600 38px Onest, sans-serif'; const yol = adres.replace(/^https?:\/\//, ''); x.fillText(yol, 80, alt); let y0 = alt - 78;
  x.font = '650 62px Onest, sans-serif'; x.fillText(para(u.son), 80, y0); if (u.indirim != null) { const g2 = x.measureText(para(u.son)).width; x.font = '400 46px Onest, sans-serif'; x.globalAlpha = .75; x.fillText(para(u.onceki), 80 + g2 + 34, y0); const g3 = x.measureText(para(u.onceki)).width; x.fillRect(80 + g2 + 34, y0 - 16, g3, 4); x.globalAlpha = 1; }
  y0 -= 96; x.font = `700 ${ad.p}px ${yazi}`; for (const s of ad.s.toReversed()) { x.fillText(s, 76, y0); y0 -= ad.p * 1.04; }
  if (bicim === 'hikaye') { x.font = `700 52px ${yazi}`; x.fillText(D.ad, 80, 230); }
}
export function hikaye(u, D, adres, indir, bildir) {
  const d = document.createElement('dialog'); d.className = 'sor h-pen'; let bicim = 'hikaye';
  d.innerHTML = `<h2>Paylaşım görseli</h2><div class="suz"><button type="button" data-h="hikaye" aria-pressed="true">Hikâye</button><button type="button" data-h="gonderi" aria-pressed="false">Gönderi</button></div><canvas aria-label="${kac(u.ad)} için paylaşım görseli"></canvas><div class="dugmeler"><button class="d" type="button" data-h="paylas">Paylaş</button><button class="d acik" type="button" data-h="indir">Telefona kaydet</button><button class="d acik" type="button" data-h="yok">Kapat</button></div>`;
  document.body.append(d); d.showModal(); const c = $('canvas', d), y = () => ciz(c, u, D, adres, bicim).catch((e) => bildir(e.message, true)), dosya = () => new Promise((ok) => c.toBlob((b) => ok(new File([b], `${bicim}-${u.id}.jpg`, { type: 'image/jpeg' })), 'image/jpeg', .92));
  $('[data-h=paylas]', d).hidden = !navigator.canShare?.({ files: [new File(['a'], 'a.jpg', { type: 'image/jpeg' })] }); y();
  d.addEventListener('close', () => d.remove());
  d.addEventListener('click', async (e) => {
    const h = e.target.closest('[data-h]')?.dataset.h; if (!h) return; if (h === 'yok') return d.close();
    if (BOY[h]) { bicim = h; d.querySelectorAll('.suz button').forEach((b) => b.setAttribute('aria-pressed', b.dataset.h === h)); return y(); }
    const f = await dosya(); if (h === 'indir') { indir(f.name, f); return bildir('Görsel kaydedildi.'); }
    navigator.share({ files: [f], title: u.ad, text: `${u.ad}, ${para(u.son)}\n${location.origin}/vitrinac/urun/${u.id}` }).catch(() => {});
  });
}
