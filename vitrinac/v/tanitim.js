const f = document.getElementById('ac'), v = document.getElementById('vitrin'), t = document.getElementById('tabela'), bos = t.textContent;
const yaz = () => { t.textContent = f.ad.value.trim() || bos; v.dataset.renk = f.renk.value; };
f.addEventListener('input', yaz); yaz();

/* Kullanım kayıtları: yaklaşınca indirilir, yalnızca ekrandayken oynar. Başlığa basınca kayıt o ana gider. */
const az = matchMedia('(prefers-reduced-motion: reduce)').matches;
for (const b of document.querySelectorAll('.film')) {
  const k = b.querySelector('video'), dur = b.querySelector('.f-dur'), l = [...b.querySelectorAll('[data-an]')], an = l.map((x) => +x.dataset.an); let gorunur = false, istenen = !az, indi;
  const indir = () => indi ||= fetch(k.dataset.kayit).then((r) => { if (!r.ok) throw 0; return r.blob(); }).then((x) => { k.src = URL.createObjectURL(x); }).catch(() => { indi = null; });
  const isle = () => { if (gorunur && istenen) indir().then(() => k.src && k.play().catch(() => {})); else k.pause(); dur.classList.toggle('durdu', !istenen); dur.setAttribute('aria-label', istenen ? 'Kaydı durdur' : 'Kaydı oynat'); };
  const goster = () => { const z = k.currentTime, s = an.findLastIndex((x) => z >= x - .05); l.forEach((x, i) => { if (i === s) x.setAttribute('aria-current', 'true'); else x.removeAttribute('aria-current'); x.style.setProperty('--o', i === s ? Math.min(1, (z - an[i]) / ((an[i + 1] ?? k.duration) - an[i])) : 0); }); };
  k.addEventListener('timeupdate', goster); k.addEventListener('seeked', goster);
  l.forEach((x, i) => x.addEventListener('click', async () => { const r = k.getBoundingClientRect(); if (r.top < -r.height * .3 || r.bottom > innerHeight + r.height * .3) k.parentNode.scrollIntoView({ block: 'start', behavior: az ? 'auto' : 'smooth' }); await indir(); if (!k.src) return; if (!k.readyState) await new Promise((t) => k.addEventListener('loadedmetadata', t, { once: true })); k.currentTime = an[i] + .01; istenen = true; gorunur = true; isle(); }));
  dur.addEventListener('click', () => { istenen = !istenen; isle(); });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver((e) => { if (e.at(-1).isIntersecting) indir(); }, { rootMargin: '600px' }).observe(k);
    new IntersectionObserver((e) => { gorunur = e.at(-1).isIntersecting; isle(); }, { threshold: .35 }).observe(k);
  }
}
