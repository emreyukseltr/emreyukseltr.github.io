# v/bin/python birlestir.py <çıktı> r,g,b [kremaRengi] katman...   (kat_ katmanları krema rengiyle çarpılır)
import sys
from PIL import Image,ImageChops
C,zem=sys.argv[1],tuple(int(x) for x in sys.argv[2].split(','));kr=tuple(int(x) for x in sys.argv[3].split(','));o=None
for f in sys.argv[4:]:
    a=Image.open(__import__('os').environ.get('KLS','c')+'/'+f+'.png').convert('RGBA')
    if o is None:o=Image.new('RGBA',a.size,zem+(255,))
    if f.startswith('kat') or f.endswith('_k'):
        r=ImageChops.multiply(a.convert('RGB'),Image.new('RGB',a.size,kr));r.putalpha(a.getchannel('A'));a=r
    o=Image.alpha_composite(o,a)
o.convert('RGB').save(C)
