"""guvenlik-kamerasi: Blender çıktıları → media/guvenlik-kamerasi (python3 uret/guvenlik_kamerasi_web.py)"""
import os,numpy as np
from PIL import Image
G='/tmp/ey/yp/market/';M=os.path.abspath(os.path.dirname(__file__)+'/../../..')+'/media/guvenlik-kamerasi/';os.makedirs(M,exist_ok=True)
def yuk(f):
    h=np.asarray(Image.open(G+f));h=h[...,0] if h.ndim==3 else h;return h.astype('f4')/(65535 if h.dtype!=np.uint8 else 255)
u=Image.open(G+'ust.png').convert('RGBA');gri=lambda a,f:Image.fromarray(np.clip(a,0,255).round().astype('u1')).convert('RGB').save(M+f,lossless=True,method=6)
gri(yuk('yuk.png')*255,'yuk.webp');e=yuk('engel.png')[::-1]*3.2;b=e.copy()   # raflarda ürün boyu dalgalanmasın: çevredeki en yüksek
for dy in range(-4,5):
    for dx in range(-4,5):b=np.maximum(b,np.roll(np.roll(e,dy,0),dx,1))
e=np.where((e>.95)&(e<2.6),np.minimum(b,2.12),e);gri(e*80,'engel.webp')   # engel: satır 0 = cadde cephesi
u.save(M+'ust.webp',quality=80,method=6,alpha_quality=90) if u.width<=2000 else u.resize((2000,round(u.height*2000/u.width)),Image.LANCZOS).save(M+'ust.webp',quality=78,method=6,alpha_quality=90)
u.resize((1100,round(u.height*1100/u.width)),Image.LANCZOS).save(M+'ust-m.webp',quality=74,method=6,alpha_quality=90)
if os.path.exists(G+'kam.png'):Image.open(G+'kam.png').resize((128,128),Image.LANCZOS).save(M+'kam.webp',quality=86,method=6)
for k in range(8):
    if os.path.exists(G+f'p{k}.png'):
        p=Image.open(G+f'p{k}.png').convert('RGB');p.resize((1600,round(p.height*1600/p.width)),Image.LANCZOS).save(M+f'p{k}.webp',quality=66,method=6);p.resize((1000,round(p.height*1000/p.width)),Image.LANCZOS).save(M+f'p{k}-m.webp',quality=60,method=6)
print({f:os.path.getsize(M+f)//1024 for f in sorted(os.listdir(M))})
