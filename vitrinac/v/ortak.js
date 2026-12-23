export const $ = (s, k = document) => k.querySelector(s);
const K = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
export const kac = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => K[c]);
export const para = (k) => (k / 100).toLocaleString('tr-TR', { minimumFractionDigits: k % 100 ? 2 : 0, maximumFractionDigits: 2 }) + ' TL';
/** Ürün fotoğrafının adresi; küçük olan listelerde kullanılır. */
export const fotoYolu = (id, kucuk) => window.vdFoto?.(id) || '/vitrinac/foto/' + (kucuk ? 'k/' : '') + id + '.webp';
export async function iste(yol, { y = 'GET', g, ham, tur, ek } = {}) {
  let c;
  try {
    c = await fetch(yol, { method: y, credentials: 'same-origin', cache: 'no-store', headers: ham ? { 'content-type': tur, ...ek } : g ? { 'content-type': 'application/json' } : {}, body: ham ?? (g ? JSON.stringify(g) : undefined) });
  } catch { throw Object.assign(new Error('Bağlantı kurulamadı. İnternetinizi kontrol edip tekrar deneyin.'), { kod: 0 }); }
  const j = await c.json().catch(() => ({}));
  if (!c.ok) throw Object.assign(new Error(j.hata || 'Bir sorun oldu. Tekrar deneyin.'), { kod: c.status, ek: j });
  return j;
}
/** Şifre telefonda karıştırılır, sunucuya açık hâli hiç gitmez. */
export async function kanit(eposta, sifre) {
  const e = new TextEncoder(), a = await crypto.subtle.importKey('raw', e.encode(sifre.normalize('NFKC')), 'PBKDF2', false, ['deriveBits']);
  const b = await crypto.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt: e.encode('ey-magaza:v1:' + eposta.trim().toLowerCase()), iterations: 600000 }, a, 256);
  return [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, '0')).join('');
}
/** Formu gönderirken düğmeyi kilitler, hatayı formun içinde gösterir. */
export function form(f, is) {
  const h = $('.hata', f), d = $('button:not([type=button])', f);
  f.addEventListener('input', (o) => { o.target.removeAttribute('aria-invalid'); h.hidden = true; });
  f.addEventListener('submit', async (o) => {
    o.preventDefault();
    f.querySelectorAll('[aria-invalid]').forEach((x) => x.removeAttribute('aria-invalid'));
    h.hidden = true;
    const bozuk = [...f.elements].find((x) => x.willValidate && !x.checkValidity());
    if (bozuk) { bozuk.setAttribute('aria-invalid', 'true'); bozuk.focus(); h.textContent = bozuk.type === 'checkbox' ? 'Devam etmek için onay kutusunu işaretleyin.' : bozuk.validity.tooShort ? `En az ${bozuk.minLength} harf yazın.` : bozuk.type === 'email' && bozuk.value ? 'E-posta adresini kontrol edin.' : `“${f.querySelector(`label[for="${bozuk.id}"]`)?.textContent || 'Bu alan'}” boş bırakılamaz.`; h.hidden = false; return; }
    d.disabled = true; f.setAttribute('aria-busy', 'true');
    try { await is(f); } catch (e) { h.textContent = e.message; h.hidden = false; h.scrollIntoView({ block: 'nearest' }); }
    finally { d.disabled = false; f.removeAttribute('aria-busy'); }
  });
}
