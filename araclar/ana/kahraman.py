#!/usr/bin/env python3
"""İlk ekrandaki iki ekran görüntüsünün telefon kopyaları (AVIF). Avukat örneğinin görüntüsü yenilenince: python3 araclar/ana/kahraman.py, sonra node araclar/ana/kur.js
d-0-s.avif sayfanın içine gömülür (ilk boyamayla birlikte görünsün), m-0-s.avif ayrı iner."""
import os
from PIL import Image
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../media/')
for kaynak, cikti, w, q in (('vitrin/d-avukat.webp', 'hero/d-0-s.avif', 680, 45), ('hero/m-0.webp', 'hero/m-0-s.avif', 240, 45)):
    i = Image.open(M + kaynak).convert('RGB'); i = i.resize((w, round(w * i.height / i.width)), Image.LANCZOS)
    i.save(M + cikti, 'AVIF', quality=q, speed=0); print(cikti, os.path.getsize(M + cikti))
