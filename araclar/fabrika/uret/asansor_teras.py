"""asansor: teras fotoğrafındaki (k5) çatı kenarında duran kişiyi, arkasındaki cephenin üst katlarıyla kapatır.
kur.py asansor k5'i yeniden indirirse bir kez çalıştırın: python3 araclar/fabrika/uret/asansor_teras.py"""
import os
from PIL import Image,ImageDraw,ImageFilter
f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../media/asansor/k5.webp');o=Image.open(f).convert('RGB');k=228/900
P=[(319.2+x*k,532+y*k) for x,y in ((334,252),(494,252),(494,690),(470,684),(400,674),(345,664),(334,668))]
m=Image.new('L',(o.width*4,o.height*4));ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in P],fill=255);m=m.resize(o.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6))
for _ in (0,1):
    s=Image.new('RGB',o.size);s.paste(o,(0,66));o=Image.composite(s,o,m)
o.save(f,quality=72,method=6)
