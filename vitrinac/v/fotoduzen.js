/* Fotoğraf düzeltme: kare çerçeveye yerleştirme, ışık, renk ve kendiliğinden düzeltme. Hepsi telefonda yapılır. */
import { $ } from './ortak.js?v=950ebd';
const EN = 1400;
/** Çözümlenen resmi verir: dosya ya da adres. */
export async function resimAc(kaynak) {
  const u = typeof kaynak === 'string' ? kaynak : URL.createObjectURL(kaynak), i = new Image();
  try { i.src = u; await i.decode(); } catch { throw new Error('Bu dosya fotoğraf olarak açılamadı.'); } finally { if (u !== kaynak) setTimeout(() => URL.revokeObjectURL(u), 1000); }
  return i;
}
/** Kendiliğinden düzeltme: karanlık ve soluk fotoğrafta ışığı yayar, sarı ya da mavi kaymayı yarıya indirir. */
function olc(i) {
  const c = document.createElement('canvas'); c.width = c.height = 96; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(i, 0, 0, 96, 96);
  const p = x.getImageData(0, 0, 96, 96).data, h = [0, 1, 2].map(() => new Uint32Array(256)); for (let k = 0; k < p.length; k += 4) for (let r = 0; r < 3; r++) h[r][p[k + r]]++;
  const yuzde = (d, o) => { let t = 0; for (let v = 0; v < 256; v++) { t += d[v]; if (t >= 9216 * o) return v; } return 255; }, ort = (d) => d.reduce((t, n, v) => t + n * v, 0) / 9216;
  const o = h.map(ort), g = (o[0] + o[1] + o[2]) / 3, l = h[0].map((_, v) => (h[0][v] + h[1][v] + h[2][v]) / 3), alt = Math.min(40, yuzde(l, .005)), ust = Math.max(200, yuzde(l, .995));
  return { alt, ust, kazanc: o.map((v) => 1 + (g / Math.max(1, v) - 1) * .35), us: Math.max(.72, Math.min(1.12, Math.log(.5) / Math.log(Math.max(.12, Math.min(.88, (g - alt) / (ust - alt)))) * .45 + .55)) };
}
const tablo = (a) => [0, 1, 2].map((r) => Uint8ClampedArray.from({ length: 256 }, (_, v) => {
  let y = v; if (a.oto) { y = Math.max(0, (v * a.oto.kazanc[r] - a.oto.alt) / (a.oto.ust - a.oto.alt)); y = 255 * Math.min(1, y) ** a.oto.us; }
  y = 255 * Math.min(1, y / 255) ** (1 - a.isik * .006); y = (y - 128) * (1 + a.canli * .004) + 128; return y * (1 + [1, .1, -1][r] * a.sicak * .0016);
}));
const boya = (x, n, a) => { if (!a.oto && !a.isik && !a.canli && !a.sicak) return; const t = tablo(a), g = x.getImageData(0, 0, n, n), p = g.data; for (let k = 0; k < p.length; k += 4) { p[k] = t[0][p[k]]; p[k + 1] = t[1][p[k + 1]]; p[k + 2] = t[2][p[k + 2]]; } x.putImageData(g, 0, 0); };
/** Pencereyi açar; kaydedilirse kare fotoğrafı (Blob), vazgeçilirse null döndürür. */
export async function fotoDuzenle(kaynak) {
  const i = await resimAc(kaynak), w = i.naturalWidth, h = i.naturalHeight, d = document.createElement('dialog'); d.className = 'sor f-duzen';
  const a = { s: 1, x: 0, y: 0, don: 0, isik: 0, canli: 0, sicak: 0, oto: null };
  d.innerHTML = `<h2>Fotoğrafı düzeltin</h2><div class="fd-s"><canvas aria-label="Fotoğraf önizlemesi"></canvas></div><small>Sürükleyerek yerleştirin, iki parmakla ya da aşağıdan yakınlaştırın.</small>
  <div class="fd-a">${[['s', 'Yakınlık', 100, 400, 100], ['isik', 'Işık', -60, 60, 0], ['canli', 'Canlılık', -40, 60, 0], ['sicak', 'Sıcaklık', -60, 60, 0]].map(([k, ad, az, en, v]) => `<label><span>${ad}</span><input type="range" data-k="${k}" min="${az}" max="${en}" value="${v}"></label>`).join('')}</div>
  <div class="dugmeler fd-d"><button class="d acik" type="button" data-f="oto" aria-pressed="false">Otomatik düzelt</button><button class="d acik" type="button" data-f="don">Çevir</button><button class="d acik" type="button" data-f="sifir">Baştan</button></div>
  <div class="dugmeler fd-t"><button class="d buyuk" type="button" data-f="tamam">Bunu kullan</button><button class="d acik" type="button" data-f="yok">Vazgeç</button></div>`;
  document.body.append(d); d.showModal();
  const c = $('canvas', d), N = c.width = c.height = 640, x = c.getContext('2d', { willReadFrequently: true }); let bekle = 0;
  const ciz = (y, n) => { // y: çizilecek alan, n: kare kenarı
    const o = a.don % 2, en = o ? h : w, boy = o ? w : h, k = n / Math.min(en, boy) * a.s, mx = Math.max(0, (en * k - n) / 2), my = Math.max(0, (boy * k - n) / 2);
    a.x = Math.max(-mx / n, Math.min(mx / n, a.x)); a.y = Math.max(-my / n, Math.min(my / n, a.y));
    y.save(); y.fillStyle = '#fff'; y.fillRect(0, 0, n, n); y.imageSmoothingQuality = 'high'; y.translate(n / 2 + a.x * n, n / 2 + a.y * n); y.rotate(a.don * Math.PI / 2); y.scale(k, k); y.drawImage(i, -w / 2, -h / 2); y.restore(); boya(y, n, a);
  };
  const yenile = () => { if (!bekle) bekle = requestAnimationFrame(() => { bekle = 0; ciz(x, N); }); };
  const p = new Map(); let bas = null;
  c.addEventListener('pointerdown', (e) => { c.setPointerCapture(e.pointerId); p.set(e.pointerId, e); const l = [...p.values()]; if (l.length === 2) bas = { m: Math.hypot(l[0].clientX - l[1].clientX, l[0].clientY - l[1].clientY), s: a.s }; });
  c.addEventListener('pointermove', (e) => { const f = p.get(e.pointerId); if (!f) return; p.set(e.pointerId, e); const l = [...p.values()], q = c.clientWidth; if (l.length === 2 && bas) { a.s = Math.max(1, Math.min(4, bas.s * Math.hypot(l[0].clientX - l[1].clientX, l[0].clientY - l[1].clientY) / bas.m)); $('[data-k=s]', d).value = a.s * 100; } a.x += (e.clientX - f.clientX) / q / l.length; a.y += (e.clientY - f.clientY) / q / l.length; yenile(); });
  for (const t of ['pointerup', 'pointercancel']) c.addEventListener(t, (e) => { p.delete(e.pointerId); bas = null; });
  c.addEventListener('wheel', (e) => { e.preventDefault(); a.s = Math.max(1, Math.min(4, a.s * Math.exp(-e.deltaY * .0015))); $('[data-k=s]', d).value = a.s * 100; yenile(); }, { passive: false });
  d.addEventListener('input', (e) => { const k = e.target.dataset.k; if (k) { a[k] = k === 's' ? e.target.value / 100 : +e.target.value; yenile(); } });
  yenile();
  return new Promise((ok) => {
    let sonuc = null; d.addEventListener('close', () => { d.remove(); ok(sonuc); });
    d.addEventListener('click', (e) => {
      const b = e.target.closest('[data-f]'), f = b?.dataset.f; if (!f) return;
      if (f === 'yok') return d.close(); if (f === 'oto') { a.oto = a.oto ? null : olc(i); b.setAttribute('aria-pressed', !!a.oto); } if (f === 'don') { a.don = (a.don + 1) % 4; a.x = a.y = 0; }
      if (f === 'sifir') { Object.assign(a, { s: 1, x: 0, y: 0, don: 0, isik: 0, canli: 0, sicak: 0, oto: null }); d.querySelectorAll('[data-k]').forEach((r) => { r.value = r.defaultValue; }); $('[data-f=oto]', d).setAttribute('aria-pressed', 'false'); }
      if (f === 'tamam') { const n = Math.min(EN, Math.max(640, Math.min(w, h))), t = document.createElement('canvas'); t.width = t.height = n; ciz(t.getContext('2d', { willReadFrequently: true }), n); t.toBlob((s) => { sonuc = s; d.close(); }, 'image/jpeg', .95); return; }
      yenile();
    });
  });
}
