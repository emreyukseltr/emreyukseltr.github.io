/* Döner vitrin: ürün fotoğrafları içe bakan kavisli bir duvarda durur, parmakla ya da fareyle çevrilir.
   İlk görünüm stil dosyasından gelir; betik gelince aynı yerden devam eder. */
export function kavis(kok) {
  const duvar = kok.querySelector('.duvar'), ul = duvar.querySelector('ul'), yaz = kok.querySelector('.a-urun a'), az = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const urun = [...ul.children].map((l) => ({ ad: l.querySelector('img').alt, yol: l.querySelector('a').href, fiyat: l.dataset.fiyat }));
  const n = urun.length;
  while (ul.children.length < 10) [...ul.children].slice(0, n).forEach((l) => { const k = l.cloneNode(true); k.setAttribute('aria-hidden', 'true'); k.querySelector('a').tabIndex = -1; ul.append(k); });
  const p = [...ul.children], N = p.length, K = 3.1, ARA = 1.07;
  let d = 0, h = 0, hedef = 0, w = 0, rk = 0, orta = -1, tut = null, tasindi = false, son = 0, elle = false, gorunur = true, mx = 0, my = 0, ex = 0, ey = 0;
  const olc = () => { w = p[0].offsetWidth; ciz(); };
  function ciz() {
    const kv = K - Math.min(.9, Math.abs(h) * .11), R = w * kv, a = ARA / kv; // hızlandıkça duvar biraz daha kapanır
    for (let i = 0; i < N; i++) {
      let o = ((i - d) % N + N) % N; if (o > N / 2) o -= N;
      const t = o * a, s = p[i].style, g = Math.abs(o) < 3.6 && Math.abs(t) < 1.45;
      if (!g) { if (s.visibility !== 'hidden') s.visibility = 'hidden'; continue; }
      s.visibility = 'visible';
      s.transform = `translate3d(${(R * Math.sin(t)).toFixed(2)}px,0,${(R * (1 - Math.cos(t))).toFixed(2)}px) rotateY(${(-t).toFixed(4)}rad)`;
      s.opacity = Math.max(.32, 1 - Math.min(1, Math.abs(o)) * .42 - Math.max(0, Math.abs(o) - 1) * .16).toFixed(3);
    }
    ul.style.transform = `rotateX(${(ey * -2.2).toFixed(3)}deg) rotateY(${(ex * 3.2).toFixed(3)}deg)`;
    const m = ((Math.round(d) % N) + N) % N;
    if (m !== orta) {
      p[orta]?.classList.remove('orta'); p[m].classList.add('orta');
      const ilk = orta < 0; orta = m; const u = urun[m % n];
      if (!ilk) { yaz.href = u.yol; yaz.innerHTML = '<b></b><span></span>'; yaz.firstChild.textContent = u.ad; yaz.lastChild.textContent = u.fiyat; if (!az) yaz.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 220, easing: 'ease-out' }); }
    }
  }
  function adim(z) {
    rk = 0; const dt = Math.min(.033, (z - son) / 1000 || .016); son = z;
    if (!tut) { // yay: hedefe oturur
      const f = (hedef - d) * 70 - h * 15; h += f * dt; d += h * dt;
      if (Math.abs(hedef - d) < .0006 && Math.abs(h) < .004) { d = hedef; h = 0; }
    }
    ex += (mx - ex) * Math.min(1, dt * 6); ey += (my - ey) * Math.min(1, dt * 6);
    ciz();
    if (tut || h || d !== hedef || Math.abs(mx - ex) + Math.abs(my - ey) > .003) basla();
  }
  const basla = () => { if (!rk) rk = requestAnimationFrame(adim); };
  const git = (x) => { hedef = x; if (az) { d = x; h = 0; ciz(); } else { son = performance.now(); basla(); } };
  duvar.addEventListener('pointerdown', (e) => {
    if (e.button) return; elle = true; tasindi = false;
    tut = { x: e.clientX, d, z: e.timeStamp, sx: e.clientX, id: e.pointerId, v: 0 }; son = performance.now();
  });
  duvar.addEventListener('pointermove', (e) => {
    if (!tut || e.pointerId !== tut.id) return;
    if (!tasindi && Math.abs(e.clientX - tut.x) > 6) { tasindi = true; duvar.setPointerCapture(tut.id); duvar.classList.add('tutuldu'); }
    if (!tasindi) return;
    const dz = Math.max(1, e.timeStamp - tut.z); tut.v = tut.v * .6 + (-(e.clientX - tut.sx) / (w * ARA) / dz * 1000) * .4; tut.sx = e.clientX; tut.z = e.timeStamp;
    d = tut.d - (e.clientX - tut.x) / (w * ARA); h = Math.max(-9, Math.min(9, tut.v)); basla();
  });
  const birak = (e) => { if (!tut || e.pointerId !== tut.id) return; if (e.timeStamp - tut.z > 90) tut.v = 0; h = Math.max(-14, Math.min(14, tut.v)); tut = null; duvar.classList.remove('tutuldu'); if (tasindi) git(Math.round(d + h * .19)); };
  duvar.addEventListener('pointerup', birak); duvar.addEventListener('pointercancel', birak);
  duvar.addEventListener('dragstart', (e) => e.preventDefault());
  // Yandaki parçaya dokununca ortaya gelir, ortadaki açılır. Klavyeyle her parça doğrudan açılır.
  duvar.addEventListener('click', (e) => {
    if (tasindi) { e.preventDefault(); e.stopPropagation(); tasindi = false; return; }
    const i = p.indexOf(e.target.closest('li')); if (i < 0 || !e.detail) return;
    let o = ((i - hedef) % N + N) % N; if (o > N / 2) o -= N;
    if (o) { e.preventDefault(); e.stopPropagation(); git(hedef + o); }
  }, true);
  p.forEach((l, i) => l.addEventListener('focusin', () => { if (!l.matches(':focus-within') || !l.querySelector(':focus-visible')) return; elle = true; let o = ((i - hedef) % N + N) % N; if (o > N / 2) o -= N; git(hedef + o); }));
  kok.querySelectorAll('[data-y]').forEach((b) => b.addEventListener('click', () => { elle = true; git(Math.round(hedef) + +b.dataset.y); }));
  if (matchMedia('(hover:hover)').matches && !az) {
    kok.addEventListener('pointermove', (e) => { mx = e.clientX / innerWidth - .5; my = (e.clientY - duvar.offsetTop) / duvar.offsetHeight - .5; my = Math.max(-.6, Math.min(.6, my)); if (!rk) { son = performance.now(); basla(); } }, { passive: true });
    kok.addEventListener('pointerleave', () => { mx = my = 0; son = performance.now(); basla(); });
  }
  new ResizeObserver(olc).observe(duvar);
  new IntersectionObserver(([x]) => { gorunur = x.isIntersecting; }).observe(duvar);
  // Döndüğünü göstermek için birkaç kez kendiliğinden ilerler, dokununca bırakır.
  let kalan = az ? 0 : 3; const z = setInterval(() => { if (elle || !kalan) return clearInterval(z); if (gorunur && !document.hidden && !kok.matches(':hover')) { kalan--; git(hedef + 1); } }, 3400);
  olc(); kok.classList.add('hazir');
  return { simdiki: () => +/(\d+)$/.exec(urun[orta % n].yol)[1] };
}
