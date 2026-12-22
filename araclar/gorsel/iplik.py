"""Gerçekçi yün iplik dokusu (yatayda dikişsiz tekrar): üç katlı büküm, lif ve tüyler. Çıktı 480x72, ipin kalınlığı yüksekliğin 5/9'u."""
import numpy as np, cv2
from PIL import Image
W, H, S = 480, 72, 4
w, h = W * S, H * S
R = h * 5 / 18
rng = np.random.default_rng(4)
yy, xx = np.mgrid[:h, :w].astype(float)
v = (yy - h / 2 + .5) / R
P = w / 6
z = np.full((h, w), -9.)
pl = np.zeros((h, w)); vv = np.zeros((h, w))
for i in range(3):
    f = 2 * np.pi * (xx / P + i / 3)
    c = .47 * np.sin(f); d = .47 * np.cos(f); r = .56
    q = r * r - (v - c) ** 2
    e = np.where(q > 0, d + np.sqrt(np.maximum(q, 0)), -9)
    m = e > z
    z = np.where(m, e, z); pl = np.where(m, i, pl); vv = np.where(m, (v - c) / r, vv)
al = (z > -5).astype(float)
Z = np.where(z > -5, z, 0)
# lifler: kat boyunca, büküme eğik ince çizgiler
n = rng.normal(0, 1, (h, w))
fib = np.zeros((h, w))
for i in range(3):
    for a, g in ((.5, 1), (.32, .8)):
        # x yönünde uzun, dikişsiz gürültü; kat eğimine göre kaydır
        b = cv2.GaussianBlur(np.tile(rng.normal(0, 1, (h * 2, w)), (1, 3)), (0, 0), sigmaX=16, sigmaY=1.5)[:, w:2 * w]
        sh = (vv * 26 + h / 2 + 40 * i + np.sin(2 * np.pi * xx / P + i) * 14) % (h * 2 - 1)
        fib += np.where(pl == i, b[sh.astype(int), ((xx + vv * 30) % w).astype(int)], 0) * g * 7
gy, gx = np.gradient(cv2.GaussianBlur(np.tile(Z, (1, 3)), (0, 0), 3)[:, w:2 * w] * R)
nz = 1 / np.sqrt(1 + gx ** 2 + gy ** 2)
isik = np.clip((-gx * -.35 + -gy * -.62 + .72) * nz, 0, 1.2)
ao = np.clip((Z + .15) / .8, .25, 1)
L = (.56 + .7 * isik) * (.6 + .4 * ao) + fib * .14
renk = np.array([255, 196, 160]) / 255
rgb = np.clip(L[..., None], 0, 1.16) * renk
gol = np.array([.62, .25, .16])
rgb = rgb * (1 - .35 * (1 - ao[..., None])) + gol * .35 * (1 - ao[..., None]) * .5
al = cv2.GaussianBlur(np.tile(al, (1, 3)), (0, 0), 1.6)[:, w:2 * w]
# tüyler
t = np.zeros((h, w * 3), np.uint8)
for k in range(230):
    x = rng.uniform(0, w); s = rng.choice([-1, 1]); y = h / 2 + s * R * rng.uniform(.55, .95); a = rng.uniform(-.5, .5) + (0 if rng.random() < .5 else np.pi)
    p = []
    b = rng.normal(0, .05)
    for j in range(int(rng.uniform(8, 26))):
        p.append((x, y)); x += 4.2 * np.cos(a); y += 4.2 * np.sin(a) * .8 + s * .5; a += b + rng.normal(0, .07)
    for o in (0, w, 2 * w):
        cv2.polylines(t, [np.int32(np.array(p) * 8 + [o * 8, 0])], False, int(rng.uniform(90, 200)), 2, cv2.LINE_AA, 3)
t = cv2.GaussianBlur(t, (0, 0), .8)[:, w:2 * w] / 255.
A = np.clip(al + t * (1 - al) * .75, 0, 1)
C = rgb * al[..., None] + np.array([1, .78, .66]) * (1 - al[..., None])
C = np.where(al[..., None] > .5, C + t[..., None] * .13, C)
o = np.dstack([np.clip(C, 0, 1), A]) * 255
im = Image.fromarray(o.astype('uint8'), 'RGBA').resize((W, H), Image.LANCZOS)
im.save('/home/user/emreyukseltr.github.io/media/psikolog/iplik.webp', quality=86, method=6)
b = Image.new('RGB', (W * 2, H * 2 + 20), (29, 71, 71))
g = im.resize((W * 2, H * 2)); b.paste(g, (0, 10), g)
