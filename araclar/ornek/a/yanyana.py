# python3 yanyana.py cikti.png a.png b.png … : görüntüleri yan yana dizer
import sys
from PIL import Image
I = [Image.open(x).convert('RGB') for x in sys.argv[2:]]
w = sum(i.width for i in I) + 16 * (len(I) - 1)
h = max(i.height for i in I)
o = Image.new('RGB', (w, h), '#999')
x = 0
for i in I:
    o.paste(i, (x, 0))
    x += i.width + 16
o.save(sys.argv[1])
print(sys.argv[1], o.size)
