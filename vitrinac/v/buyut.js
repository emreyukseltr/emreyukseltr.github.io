/* Fotoğrafı tam ekranda inceleme: iki parmakla ya da tekerlekle yakınlaşır, sürüklenir, çift dokunuşla büyür. */
import { $ } from './ortak.js?v=950ebd';
export function buyut(resimler, sira) {
  const d = document.createElement('dialog'); d.id = 'buyut'; d.setAttribute('aria-label', 'Fotoğrafı inceleyin');
  d.innerHTML = `<div class="b-sahne" tabindex="-1"><img alt="" draggable="false"></div><div class="b-alt">${resimler.length > 1 ? '<button type="button" data-b="-1">Önceki</button><output></output><button type="button" data-b="1">Sonraki</button>' : `<span>Yakınlaştırmak için ${matchMedia('(hover:hover)').matches ? 'tıklayın' : 'çift dokunun'}</span>`}</div><button type="button" class="g-x" data-b="x" aria-label="Kapat"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button>`;
  document.body.append(d); document.documentElement.classList.add('kilit');
  const sh = $('.b-sahne', d), i = $('img', sh), p = new Map(); let s = 1, x = 0, y = 0, bas = null, yer = null, tik = 0;
  const EN = 5, yaz = (yumusak) => { i.style.transition = yumusak ? 'transform .28s cubic-bezier(.2,.7,.2,1)' : 'none'; i.style.transform = `translate3d(${x}px,${y}px,0) scale(${s})`; d.classList.toggle('yakin', s > 1.02); };
  const sinir = () => { const a = Math.max(0, (i.offsetWidth * s - sh.clientWidth) / 2), b = Math.max(0, (i.offsetHeight * s - sh.clientHeight) / 2); x = Math.max(-a, Math.min(a, x)); y = Math.max(-b, Math.min(b, y)); };
  const yakin = (n, cx, cy) => { const k = sh.getBoundingClientRect(), ox = cx - k.left - k.width / 2, oy = cy - k.top - k.height / 2, o = Math.max(1, Math.min(EN, n)); x = ox - (ox - x) * o / s; y = oy - (oy - y) * o / s; s = o; sinir(); };
  const koy = (n) => { sira = (n + resimler.length) % resimler.length; i.src = resimler[sira].src; i.alt = resimler[sira].alt; s = 1; x = y = 0; yaz(); const o = $('output', d); if (o) o.textContent = `${sira + 1} / ${resimler.length}`; };
  sh.addEventListener('pointerdown', (e) => { sh.setPointerCapture(e.pointerId); p.set(e.pointerId, e); const l = [...p.values()]; if (l.length === 2) bas = { m: Math.hypot(l[0].clientX - l[1].clientX, l[0].clientY - l[1].clientY), s }; yer = { x: e.clientX, y: e.clientY, ilk: e.clientX, z: e.timeStamp, oynadi: false }; });
  sh.addEventListener('pointermove', (e) => {
    if (!p.has(e.pointerId)) return; const eski = p.get(e.pointerId); p.set(e.pointerId, e); const l = [...p.values()];
    if (l.length === 2 && bas) { const m = Math.hypot(l[0].clientX - l[1].clientX, l[0].clientY - l[1].clientY); yakin(bas.s * m / bas.m, (l[0].clientX + l[1].clientX) / 2, (l[0].clientY + l[1].clientY) / 2); yaz(); yer.oynadi = true; return; }
    if (Math.hypot(e.clientX - yer.x, e.clientY - yer.y) > 5) yer.oynadi = true;
    x += e.clientX - eski.clientX; if (s > 1) { y += e.clientY - eski.clientY; sinir(); } yaz();
  });
  const birak = (e) => {
    if (!p.delete(e.pointerId)) return; if (p.size) { bas = null; return; }
    const dx = e.clientX - yer.ilk;
    if (s <= 1.02) { if (resimler.length > 1 && Math.abs(dx) > 60 && e.type === 'pointerup') return koy(sira + (dx < 0 ? 1 : -1)); s = 1; x = y = 0; yaz(true); }
    if (!yer.oynadi && e.type === 'pointerup') { const f = e.pointerType === 'mouse'; if (f || e.timeStamp - tik < 320) { yakin(s > 1.02 ? 1 : 2.6, e.clientX, e.clientY); yaz(true); tik = 0; } else tik = e.timeStamp; }
  };
  sh.addEventListener('pointerup', birak); sh.addEventListener('pointercancel', birak);
  sh.addEventListener('wheel', (e) => { e.preventDefault(); yakin(s * Math.exp(-e.deltaY * .0022), e.clientX, e.clientY); yaz(); }, { passive: false });
  d.addEventListener('click', (e) => { const b = e.target.closest('[data-b]')?.dataset.b; if (b === 'x') d.close(); else if (b) koy(sira + +b); });
  d.addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') koy(sira + 1); if (e.key === 'ArrowLeft') koy(sira - 1); if (e.key === '+') { yakin(s * 1.4, innerWidth / 2, innerHeight / 2); yaz(true); } if (e.key === '-') { yakin(s / 1.4, innerWidth / 2, innerHeight / 2); yaz(true); } });
  d.addEventListener('close', () => { d.remove(); document.documentElement.classList.remove('kilit'); });
  koy(sira); d.showModal(); sh.focus({ preventScroll: true });
}
