/* Vitrin gezisi: ürünler tek tek, tam ekran gezilir. Fotoğrafın kenar renkleri ekrana yayılır, böylece her ürün kendi ortamında görünür. */
import { $, kac, para, fotoYolu } from './ortak.js?v=950ebd';
const X = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';
let d, m, sira = [];
function zemin(s, i) {
  if (!i.naturalWidth) return;
  const cv = $('canvas', s), W = s.clientWidth, H = s.clientHeight, f = $('.g-f', s), k = f.getBoundingClientRect(), y = s.getBoundingClientRect(), o = 36 / Math.max(W, H);
  const c = cv.width = Math.max(4, Math.round(W * o)), r = cv.height = Math.max(4, Math.round(H * o)), x = cv.getContext('2d', { willReadFrequently: true }), a = Math.round((k.left - y.left) * o), b = Math.round((k.top - y.top) * o), g = Math.round(k.width * o), h = Math.round(k.height * o), w = i.naturalWidth, z = i.naturalHeight, n = Math.min(w, z), sx = (w - n) / 2, sy = (z - n) / 2, e = n * .05;
  // Fotoğraf yerine çizilir, dört kenarı ekranın kenarına kadar uzatılır; küçük tuval büyüyünce kendiliğinden yumuşar.
  if (b > 0) x.drawImage(i, sx, sy, n, e, a, 0, g, b);
  if (b + h < r) x.drawImage(i, sx, sy + n - e, n, e, a, b + h, g, r - b - h);
  x.drawImage(i, sx, sy, n, n, a, b, g, h);
  if (a > 0) x.drawImage(cv, a, 0, 1, r, 0, 0, a, r);
  if (a + g < c) x.drawImage(cv, a + g - 1, 0, 1, r, a + g, 0, c - a - g, r);
  const t = $('.g-b', s).getBoundingClientRect(), p = x.getImageData(Math.max(0, Math.floor((t.left - y.left) * o)), Math.max(0, Math.min(r - 2, Math.floor((t.top - y.top) * o))), Math.max(1, Math.min(c, Math.floor(t.width * o))), 2).data;
  let l = 0; for (let q = 0; q < p.length; q += 4) l += (.2126 * p[q] + .7152 * p[q + 1] + .0722 * p[q + 2]) / 255; l /= p.length / 4;
  s.classList.toggle('acik', l > .5); s.classList.add('boyali');
}
function yukle(s) {
  if (s.dataset.t) return; s.dataset.t = 1;
  $$('.g-f img', s).forEach((i, n) => {
    const id = i.dataset.f, b = new Image();
    i.onload = () => { if (!n) zemin(s, i); }; i.src = fotoYolu(id, true);
    b.onload = () => { i.src = b.src; }; if (!n) b.src = fotoYolu(id); else s.addEventListener('pointerdown', () => { b.src = fotoYolu(id); }, { once: true });
  });
}
const $$ = (q, k) => [...k.querySelectorAll(q)];
const fiyat = (u) => u.eski ? `<s><span class="gz">İndirimden önce </span>${para(u.eski)}</s> <b>${para(u.fiyat)}</b>` : `<b>${para(u.fiyat)}</b>`;
const parca = (u) => {
  const v = u.s.some((x) => x.stok), tek = u.s.length === 1 && !u.s[0].ad;
  return `<section class="g-s" data-u="${u.id}" aria-label="${kac(u.ad)}"><canvas aria-hidden="true"></canvas>
  <div class="g-f${u.fotolar.length > 1 ? ' cok" tabindex="0" role="group" aria-label="Fotoğraflar' : ''}">${u.fotolar.map((f, i) => `<img data-f="${f}" alt="${kac(u.ad)}${i ? `, fotoğraf ${i + 1}` : ''}" width="1000" height="1000" draggable="false">`).join('')}</div>${u.fotolar.length > 1 ? `<div class="g-n" aria-hidden="true">${u.fotolar.map((_, i) => `<i${i ? '' : ' class="s"'}></i>`).join('')}</div>` : ''}
  <div class="g-b"><h3>${kac(u.ad)}</h3><p class="u-fiyat">${fiyat(u)}</p>
  ${!v ? '<p class="g-yok">Tükendi</p>' : tek ? '' : `<div class="g-sec" role="radiogroup" aria-label="Seçenek">${u.s.map((x) => `<label><input type="radio" name="g${u.id}" value="${x.id}"${x.stok ? '' : ' disabled'}><span>${kac(x.ad)}</span></label>`).join('')}</div>`}
  <p class="g-uyari" role="alert" hidden></p><div class="g-d">${v ? `<button class="d buyuk" type="button" data-gkoy${tek ? `="${u.s[0].id}"` : ''}>Sepete ekle</button>` : ''}${m.kalp(u.id)}<a href="${m.yol(u.id)}">Ayrıntılar</a></div></div></section>`;
};
const son = () => { const b = m.begeniler(); return `<section class="g-s g-son"><div class="g-b"><h3>Hepsini gördünüz</h3><p>${b.length ? `${b.length} ürün beğendiniz. Listenizi yakınlarınıza gönderebilirsiniz.` : 'Kalbe dokunduğunuz ürünler burada toplanır, sonra dönüp bakabilirsiniz.'}</p><div class="g-d">${b.length ? '<button class="d buyuk" type="button" data-gb>Beğendiklerimi aç</button>' : ''}<button class="d buyuk ${b.length ? 'ikinci' : ''}" type="button" data-bas>Başa dön</button></div></div></section>`; };
export function kesfet(baglam, idler, ilk) {
  m = baglam; sira = idler.map((i) => m.urun(i)).filter((u) => u?.fotolar.length); if (!sira.length) return;
  d = document.createElement('dialog'); d.id = 'kesfet'; d.setAttribute('aria-label', 'Vitrin gezisi');
  d.innerHTML = `<div class="g-ust"><output>1 / ${sira.length}</output><button type="button" class="g-sepet" data-gs>Sepet <b>${m.sayi()}</b></button><button type="button" class="g-x" data-gx aria-label="Geziyi kapat">${X}</button></div><div class="g-ak" tabindex="0">${sira.map(parca).join('')}${son()}</div><p class="g-ip" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20"><path d="M12 20V5M5 12l7-7 7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Sıradaki için kaydırın</span></p>`;
  document.body.append(d); document.documentElement.classList.add('kilit');
  const ak = $('.g-ak', d), l = $$('.g-s', ak), say = $('output', d);
  d.showModal();
  let suan = Math.max(0, sira.findIndex((u) => u.id === ilk)); ak.scrollTop = suan * ak.clientHeight; ak.focus({ preventScroll: true }); say.textContent = `${suan + 1} / ${sira.length}`;
  const g = new IntersectionObserver((e) => e.forEach((x) => { if (x.isIntersecting && x.target.dataset.u) yukle(x.target); }), { root: ak, rootMargin: '110% 0px' }); l.forEach((s) => g.observe(s));
  ak.addEventListener('scroll', () => {
    const y = Math.round(ak.scrollTop / ak.clientHeight); if (y === suan) return; suan = y; d.classList.add('gezildi');
    say.textContent = y < sira.length ? `${y + 1} / ${sira.length}` : ''; if (y === sira.length) { l[y].outerHTML = son(); l[y] = ak.lastElementChild; }
  }, { passive: true });
  l.forEach((s) => { const f = $('.g-f.cok', s); f?.addEventListener('scroll', () => { const n = Math.round(f.scrollLeft / f.clientWidth); $$('.g-n i', s).forEach((i, j) => i.classList.toggle('s', i && j === n)); }, { passive: true }); });
  let dk = 0, dz = 0;
  ak.addEventListener('click', (e) => {
    const f = e.target.closest('.g-f'), s = e.target.closest('.g-s'); if (!f || !s) return;
    if (e.timeStamp - dz < 320 && dk === s) { m.begen(+s.dataset.u, true); kalpUcur(s, e); dz = 0; } else { dk = s; dz = e.timeStamp; } // çift dokunuş beğenir
  });
  d.addEventListener('click', (e) => {
    const b = e.target.closest('button'); if (!b) return; const s = b.closest('.g-s');
    if ('gx' in b.dataset) return d.close();
    if ('gs' in b.dataset) return m.sepetAc();
    if ('gb' in b.dataset) return m.begeniAc();
    if ('bas' in b.dataset) return ak.scrollTo({ top: 0, behavior: 'auto' });
    if ('gkoy' in b.dataset) { const id = +(b.dataset.gkoy || $('.g-sec input:checked', s)?.value || 0), u = $('.g-uyari', s), h = id ? m.koy(id, $('.g-f img', s), $('.g-sepet', d)) : 'Önce bir seçenek belirleyin.'; u.textContent = h || ''; u.hidden = !h; if (!h) { $('.g-sepet b', d).textContent = m.sayi(); b.textContent = 'Sepete eklendi'; setTimeout(() => { b.textContent = 'Sepete ekle'; }, 1500); } }
  });
  d.addEventListener('change', (e) => { const s = e.target.closest('.g-s'); if (s) $('.g-uyari', s).hidden = true; });
  const boy = () => l.forEach((s) => { const i = $('.g-f img', s); if (i?.complete && s.dataset.t) zemin(s, i); }); addEventListener('resize', boy);
  d.addEventListener('close', () => { removeEventListener('resize', boy); g.disconnect(); d.remove(); document.documentElement.classList.remove('kilit'); });
}
function kalpUcur(s, e) {
  if (matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  const k = document.createElement('div'); k.className = 'g-kalp'; k.innerHTML = m.KALP; k.style.left = e.clientX + 'px'; k.style.top = e.clientY - s.getBoundingClientRect().top + 'px'; s.append(k);
  k.animate([{ transform: 'translate(-50%,-50%) scale(.2) rotate(-12deg)', opacity: 0 }, { transform: 'translate(-50%,-50%) scale(1.15) rotate(-6deg)', opacity: 1, offset: .25 }, { transform: 'translate(-50%,-50%) scale(1) rotate(-6deg)', opacity: 1, offset: .6 }, { transform: 'translate(-50%,-120%) scale(1.05) rotate(0)', opacity: 0 }], { duration: 850, easing: 'cubic-bezier(.2,.7,.2,1)' }).onfinish = () => k.remove();
}
