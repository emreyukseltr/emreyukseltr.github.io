# bitir.py sayfa ad… : g/<ad>.png + g/<ad>z.png → media/<sayfa>/<ad>.webp, <ad>z.webp (derinlik 448 uzun kenar, kayıpsız)
import sys,os,numpy as np,cv2
from PIL import Image
p=sys.argv[1];M=f'/home/user/emreyukseltr.github.io/media/{p}/'
EN={'odag':960,'salong':1100,'arka':1200,'arka2':1200}
for ad in sys.argv[2:]:
    ad,_,q=ad.partition(':');q=int(q or 78);im=Image.open(f'g/{ad}.png');w=EN.get(ad.replace('-m',''),1680 if im.width>im.height else 1080);w=min(w,im.width);im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    if im.mode=='RGBA':
        a=np.asarray(im).copy();im=Image.fromarray(a)
    im.save(M+ad+'.webp',quality=q,method=6,alpha_quality=90);zf=f'g/{ad}z.png';n=''
    if os.path.exists(zf):
        a=np.asarray(Image.open(zf).convert('L'),'f4');s=448/max(a.shape);a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);Image.fromarray(a.clip(0,255).astype('u1')).convert('RGB').save(M+ad+'z.webp',lossless=True,method=6);n=f'z {os.path.getsize(M+ad+"z.webp")//1024} KB'
    print(ad,im.size,im.mode,os.path.getsize(M+ad+'.webp')//1024,'KB',n)
