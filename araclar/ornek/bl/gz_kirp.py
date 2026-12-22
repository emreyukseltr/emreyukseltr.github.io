# v/bin/python gz_kirp.py : gz/son içindeki çizimleri siteye webp olarak koyar (eksikleri düşük kaliteli denemeden alır)
import os, glob, json
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from gz_bak import golge
C = '/home/user/emreyukseltr.github.io/media/optik/g/'
os.makedirs(C, exist_ok=True)
SEC = [x.split(':') for x in "derya:siyah derya:havana derya:buz ada:altin ada:gumus ada:mat selin:bordo selin:pudra selin:siyah defne:bal defne:yesil defne:havana kaptan:altin kaptan:gumus kaptan:mat".split()]
CAM = json.load(open('gz/cam.json'))
T = 0


def yaz(i, ad, q):
    global T
    i.save(C + ad, 'WEBP', quality=q, method=6, alpha_quality=88)
    T += os.path.getsize(C + ad)


def bul(t, m, r):
    for d in ('gz/son/', 'gz/'):
        if os.path.exists(d + f'{t}_{m}_{r}.png'):
            return d + f'{t}_{m}_{r}.png'


def gunes(i, m):
    # güneş gözlüğü: camın yeri koyudan açığa boyanır, çerçeve üstte kalır
    w, h = i.size
    t = Image.new('L', (w, h), 0)
    c = ImageDraw.Draw(t)
    p = CAM[m]['p']
    for f in (0, 1):
        c.polygon([((100 - x if f else x) / 100 * w, y / 100 * h) for x, y in p], fill=255)
    t = t.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1))
    y0, y1 = min(y for _, y in p), max(y for _, y in p)
    g = (np.linspace(0, 100, h) - y0) / (y1 - y0)
    k = np.clip(.80 - .46 * g, .3, .8)[:, None]
    r = Image.new('RGBA', (w, h), (12, 30, 24, 255))
    r.putalpha(Image.fromarray((np.asarray(t) * k).astype('uint8')))
    r.alpha_composite(i)
    return r


def ince(i):
    # küçük resimde metal tel kaybolmasın: çizgiyi kalınlaştır, koyulaştır
    k = np.asarray(i.getchannel('A').filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1)))
    y = np.asarray(Image.merge('RGB', i.split()[:3]).filter(ImageFilter.MinFilter(5))).astype(float) * .8
    t = Image.fromarray(np.dstack([y, k]).clip(0, 255).astype('uint8'), 'RGBA')
    t.alpha_composite(i)
    return t


eksik = []
for m, r in SEC:
    f = bul('on', m, r)
    if f:
        i = Image.open(f).convert('RGBA').resize((1440, 620), Image.LANCZOS)
        # cam yüzeyindeki çok hafif örtüyü at: alfa 14'ün altı saydam
        a = np.asarray(i).copy()
        a[..., 3] = np.where(a[..., 3] < 14, 0, a[..., 3])
        b = i = Image.fromarray(a)
        if m == 'kaptan':
            i = gunes(i, m)
        yaz(i, f'on_{m}_{r}.webp', 84)
        q = ince(b) if m in ('ada', 'kaptan') else i
        if m == 'kaptan':
            q = gunes(q, m)
        yaz(q.resize((240, 103), Image.LANCZOS), f'kc_{m}_{r}.webp', 86)
        if r == [x[1] for x in SEC if x[0] == m][0]:
            al = b.getchannel('A').point(lambda v: 255 if v > 110 else 0).resize((480, 207), Image.LANCZOS).filter(ImageFilter.GaussianBlur(5))
            s = Image.new('RGBA', (480, 207), (0, 40, 20, 255))
            s.putalpha(al)
            yaz(s, f'gl_{m}.webp', 60)
    else:
        eksik.append('on ' + m + r)
    f = bul('uc', m, r)
    if f:
        i = Image.open(f).convert('RGBA').resize((1200, 760), Image.LANCZOS)
        t = Image.new('RGBA', i.size, (0, 0, 0, 0))
        q = glob.glob('gz/son/golge_' + m + '_*.png') or glob.glob('gz/golge_' + m + '_*.png')
        if q:
            t.paste(Image.new('RGBA', i.size, (14, 34, 26, 255)), (0, 0), golge(q[0], *i.size))
        t.alpha_composite(i)
        t = t.crop((0, 110, 1200, 740))
        yaz(t, f'uc_{m}_{r}.webp', 78)
        yaz(t.resize((560, 294), Image.LANCZOS), f'uc_{m}_{r}-s.webp', 80)
    else:
        eksik.append('uc ' + m + r)
print('toplam', T // 1024, 'KB', 'eksik:', eksik)
