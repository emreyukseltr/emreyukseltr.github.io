# v/bin/python gz_bak.py cikti.png uc_derya_siyah on_ada_altin … : gölgesiyle birleştirip açık zeminde gösterir
import sys, os
from PIL import Image, ImageFilter, ImageChops
import numpy as np


def golge(yol, W, H):
    g = Image.open(yol).convert('RGBA').resize((W, H))
    a = np.asarray(g)[..., 3].astype(float) / 255
    # kenarlardaki taban koyuluğu çıkar, kenara doğru söndür
    tab = np.median(np.concatenate([a[int(H * .9):, :].ravel(), a[int(H * .45):, :int(W * .04)].ravel()]))
    a = np.clip((a - tab) / (1 - tab), 0, 1)
    y, x = np.mgrid[0:H, 0:W]
    v = np.clip(np.minimum(np.minimum(x, W - x) / (W * .10), np.minimum(y, H - y) / (H * .10)), 0, 1)
    v = v * v * (3 - 2 * v)
    return Image.fromarray((a * v * 255).astype('uint8'))


if __name__ == '__main__':
    A = sys.argv[2:]
    n = min(4, len(A))
    s = (len(A) + n - 1) // n
    o = Image.new('RGB', (n * 620, s * 400), (236, 242, 240))
    for k, f in enumerate(A):
        i = Image.open('gz/%s.png' % f).convert('RGBA')
        t = Image.new('RGBA', i.size, (0, 0, 0, 0))
        p = f.split('_')
        gy = 'gz/golge_%s_%s.png' % (p[1], p[2])
        if p[0] == 'uc' and not os.path.exists(gy):
            q = [x for x in os.listdir('gz') if x.startswith('golge_' + p[1])]
            gy = 'gz/' + q[0] if q else ''
        if p[0] == 'uc' and gy:
            g = golge(gy, *i.size)
            t.paste(Image.new('RGBA', i.size, (18, 30, 26, 255)), (0, 0), g)
        t.alpha_composite(i)
        t.thumbnail((610, 390))
        o.paste(t, ((k % n) * 620 + 5, (k // n) * 400 + 5), t)
    o.save(sys.argv[1])
    print(o.size)
