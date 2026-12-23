#!/usr/bin/env python3
"""Ana sayfadaki müşteri ve güvenlik kartlarının ekran görüntüleri: küçük kopya (-s) + ilk anda görünen bulanık hâl.
Yeni görsel eklenince ya da guvenlik.py çalışınca: python3 araclar/gorsel/musteri.py
Asıl dosyalar media/musteri/<ad>-d.webp (1200x750), <ad>-m.webp (520x1126)."""
import re, io, base64
from PIL import Image
R = '/home/user/emreyukseltr.github.io/'; M = 'media/musteri/'
def kod(i, z, q):
    b = io.BytesIO(); i.resize(z, Image.LANCZOS).save(b, 'WEBP', quality=q, method=6); return b.getvalue()
p = R+'araclar/ana/kaynak.html'; s = open(p, encoding='utf-8').read(); n = 0
def yap(m):
    global n; ad, t = m[1], m[2]; i = Image.open(R + M + f'{ad}-{t}.webp').convert('RGB'); d = t == 'd'; g = ad in ('capella', 'vdk'); n += 1
    open(R + M + f'{ad}-{t}-s.webp', 'wb').write(kod(i, (720, 450) if d else (300, 650), 76))
    k = base64.b64encode(kod(i, (20, 12) if d else (9, 20), 30)).decode()
    w = (720, 1200, '37vw' if g else '23vw', '60vw') if d else (300, 520, '10vw' if g else '6vw', '20vw')
    return (f'<img class="l{t}" src="{M}{ad}-{t}-s.webp" srcset="{M}{ad}-{t}-s.webp {w[0]}w, {M}{ad}-{t}.webp {w[1]}w" sizes="(min-width:961px) {w[2]}, {w[3]}" alt="" '
            f'width="{i.width}" height="{i.height}" loading="lazy" decoding="async" style="background-image:url(data:image/webp;base64,{k})">')
s = re.sub(r'<img class="l[dm]" src="media/musteri/(\w+)-([dm])(?:-s)?\.webp"[^>]*>', yap, s)
s = re.sub(r'(<div class="rtel"[^>]*><img [^>]*?sizes=")[^"]*', r'\1(min-width:961px) 250px, 34vw', s)  # Referanslarımız: büyük telefon
open(p, 'w', encoding='utf-8').write(s); print(n, 'görsel')
