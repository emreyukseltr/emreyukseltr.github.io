# teneke yüzü: renk alanı + büyük rakam + zeytin yaprağı siluetleri
from PIL import Image,ImageDraw,ImageFont
import sys,math,glob
F=sys.argv[1]
for L,W,H,bg,ink in(('5',1000,1720,(44,101,128),(237,189,43)),('2',1000,1581,(232,238,232),(44,101,128))):
    a=Image.new('RGB',(W*2,H*2),bg);d=ImageDraw.Draw(a);d.rectangle((0,H*2*.80,W*2,H*2),fill=ink);
    f=ImageFont.truetype(F,int(H*1.02));
    try:f.set_variation_by_axes([700])
    except Exception:pass
    b=d.textbbox((0,0),L,font=f);d.text((W-(b[0]+b[2])/2,H*2*.40-(b[1]+b[3])/2),L,font=f,fill=ink)
    g=ImageFont.truetype(F,int(H*.17))
    try:g.set_variation_by_axes([600])
    except Exception:pass
    s='litre';b=d.textbbox((0,0),s,font=g);d.text((W-(b[0]+b[2])/2,H*2*.685-(b[1]+b[3])/2),s,font=g,fill=ink)
    s='zeytinyağı';b=d.textbbox((0,0),s,font=g);k=min(1,W*2*.8/(b[2]-b[0]));g=ImageFont.truetype(F,int(H*.17*k))
    try:g.set_variation_by_axes([700])
    except Exception:pass
    b=d.textbbox((0,0),s,font=g);d.text((W-(b[0]+b[2])/2,H*2*.90-(b[1]+b[3])/2),s,font=g,fill=bg)
    a.resize((W,H),Image.LANCZOS).save(f'et{L}.png')
