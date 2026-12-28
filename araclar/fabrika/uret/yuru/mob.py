# mob.py ad… : g/<ad>.png (892×… 1.75 oran) ortasından .7 oranında dikey kesit alır, 2 kat büyütür (alfa ayrı) → g/<ad>-m.png, g/<ad>z-m.png
import sys,subprocess,os,numpy as np
from PIL import Image,ImageFilter
O=.7
for ad in sys.argv[1:]:
    a=Image.open(f'g/{ad}.png');W,H=a.size;w=round(H*O/8)*8;x=(W-w)//2;k=a.crop((x,0,x+w,H));t=f'g/_{ad}.png';k.convert('RGB').save(t);c=f'g/_{ad}2.png'
    subprocess.run(['/tmp/ey/mm/root/envs/t/bin/python','/tmp/ey/mm/buyut.py',t,c],check=True)
    b=Image.open(c).convert('RGB');s=k.convert('RGB').resize(b.size,Image.LANCZOS);n=np.random.default_rng(3).normal(0,2.2,(b.height,b.width,1))
    r=Image.fromarray((np.asarray(b,'f4')*.6+np.asarray(s,'f4')*.4+n).clip(0,255).astype('u1')).resize((1120,1600),Image.LANCZOS)
    if a.mode=='RGBA':r=r.convert('RGBA');r.putalpha(k.getchannel('A').resize(r.size,Image.LANCZOS))
    r.save(f'g/{ad}-m.png')
    z=f'g/{ad}z.png'
    if os.path.exists(z):
        z=Image.open(z).convert('L');h=z.height;q=round(h*O);z.crop(((z.width-q)//2,0,(z.width-q)//2+q,h)).save(f'g/{ad}-mz.png')
    print(ad,r.size,r.mode,flush=True)
