import sys
sys.path.insert(0, '/tmp/claude-0/s/317149020415/scratchpad/st')
from kafe_kirp import kare, L
from PIL import Image
D = '/home/user/emreyukseltr.github.io/media/kafe/'
T = {x[0]: x[1:] for x in L}
SIRA = [('turk', 'turk'), ('espresso', 'espresso'), ('filtre', 'filtre2'), ('americano', 'americano'), ('cortado', 'cortado'), ('flat', 'flat'), ('cappuccino', 'mocha'),
        ('latte', 'latte'), ('karamel', 'karamel'), ('mocha', 'mocha2'), ('sahlep', 'sahlep'), ('coldbrew', 'cold'), ('bamericano', 'bamer'), ('tonik', 'tonik'),
        ('blatte', 'blatte'), ('bmocha', 'bmocha2'), ('affogato', 'affo')]
sp = Image.new('RGB', (17 * 120, 120))
for i, (ad, k) in enumerate(SIRA):
    im = kare(*T[k])
    if ad == 'tonik':
        im = im.point(lambda v: min(255, int(255 * (v / 255) ** .72)))
    im.resize((880, 880), Image.LANCZOS).save(D + ad + '.webp', quality=76, method=6)
    im.resize((520, 520), Image.LANCZOS).save(D + ad + '-m.webp', quality=74, method=6)
    sp.paste(im.resize((120, 120), Image.LANCZOS), (i * 120, 0))
sp.save(D + 'liste.webp', quality=78, method=6)
