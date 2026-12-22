"""kafe içecek kareleri: [dosya adı, kaynak, merkez x, merkez y, kare kenarı (kısa kenarın oranı)]"""
import glob, os, sys
from PIL import Image, ImageDraw
H = '/tmp/claude-0/s/317149020415/scratchpad/foto/ham/'
M = '/home/user/emreyukseltr.github.io/media/masa/'
L = [
    ('turk', 'be70c27c', .5, .5, 1), ('turk2', M + 'turk*.webp', .5, .5, 1), ('espresso', 'f31161f5', .5, .55, .7), ('espresso2', '6bcf76cb', .5, .5, 1),
    ('filtre', M + 'filtre*.webp', .5, .5, 1), ('filtre2', 'dd54844f', .5, .5, 1), ('americano', '47f3c051', .5, .4, .85), ('cortado', '2c68fa5e', .74, .68, .55),
    ('flat', '0c7950b1', .5, .48, 1), ('capp', '5faaa1d8', .52, .5, 1), ('latte', 'a5cb7543', .5, .5, 1), ('karamel', '0aa5454a', .55, .5, 1),
    ('mocha', '17516cec', .5, .55, .9), ('mocha2', '09d90c85', .6, .72, .85), ('sahlep', '0aeba825', .5, .42, 1), ('cold', '5e58e46a', .55, .5, .8),
    ('bamer', 'bb72bf4b', .5, .6, .85), ('bamer2', '0c3829ba', .55, .7, .7), ('tonik', '06d9fca6', .5, .5, .85), ('blatte', '7eace9ed', .5, .62, .85),
    ('bmocha', 'f1bfcee8', .55, .5, 1), ('bmocha2', '08f1801e', .5, .5, 1), ('affo', 'd51c9c6d', .5, .5, 1), ('affo2', 'c0485a62', .4, .45, .8)]


def kare(src, cx, cy, z):
    f = glob.glob(src if '/' in src else H + '*' + src + '*')
    im = Image.open(sorted(f, key=os.path.getsize)[-1])
    im.draft('RGB', (2400, 2400))
    im = im.convert('RGB')
    W, h = im.size
    a = min(W, h) * z
    x = min(max(0, cx * W - a / 2), W - a)
    y = min(max(0, cy * h - a / 2), h - a)
    return im.crop((int(x), int(y), int(x + a), int(y + a)))


if __name__ == '__main__':
    o = Image.new('RGB', (8 * 240, 3 * 240))
    d = ImageDraw.Draw(o)
    for i, (ad, s, cx, cy, z) in enumerate(L):
        try:
            o.paste(kare(s, cx, cy, z).resize((236, 236), Image.LANCZOS), (i % 8 * 240, i // 8 * 240))
        except Exception as e:
            print(ad, e)
        d.text((i % 8 * 240 + 4, i // 8 * 240 + 4), ad, fill=(255, 0, 0))
    o.save('/tmp/claude-0/s/317149020415/scratchpad/st/kf.png')
