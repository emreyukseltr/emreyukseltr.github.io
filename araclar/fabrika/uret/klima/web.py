"""Klima: siteye giden resimler. Çalıştırma (harita.py'den sonra, onun klasöründe): python3 web.py <harita klasörü> <repo>"""
import sys,os,numpy as np
from PIL import Image
K,R=sys.argv[1],sys.argv[2];M=R+'/media/klima/';os.makedirs(M,exist_ok=True)
oda=Image.open(K+'/oda-k.png').convert('RGB');har=Image.open(K+'/harita.png').convert('RGB');W,H=oda.size
RAMP=[(16,'#0B0B3B'),(20,'#2B1B8C'),(24,'#6A1FA8'),(27.5,'#C22A78'),(31,'#F0592B'),(35,'#FDB515'),(39,'#FFF7D6')]
def isi(m,A):                                     # sayfadaki gölgelendiriciyle aynı formül (klima kapalı)
    m=np.asarray(m).astype(np.float32)/255;T=A+m[...,1]*10*(1-.03*(33-A));k=np.clip((m[...,0]-.95)/.04,0,1);T=T*(1-k)+k*37.4+(m[...,2]-.5)*6.5
    t=[r[0] for r in RAMP];c=np.array([[int(r[1][i:i+2],16) for i in(1,3,5)] for r in RAMP],np.float32);return Image.fromarray(np.stack([np.interp(T,t,c[:,k]) for k in range(3)],-1).astype(np.uint8))
for ad,(x0,y0,x1,y1),gw,mw in(('',(0,0,W,H),1800,1400),('-m',(860,0,2210,H),1000,880)):
    k=(x0,y0,x1,y1);o=oda.crop(k);h=har.crop(k);a=(y1-y0)/(x1-x0)
    o.resize((gw,round(gw*a)),Image.LANCZOS).save(M+f'oda{ad}.webp',quality=66,method=6)
    h=h.resize((mw,round(mw*a)),Image.LANCZOS);g=Image.new('L',(mw,h.height*3));[g.paste(c,(0,i*h.height)) for i,c in enumerate(h.split())]
    g.save(M+f'isi{ad}.webp',quality=82,method=6);i=isi(har.crop(k).resize((gw,round(gw*a)),Image.LANCZOS),31.4);i.save(M+f'ilk{ad}.webp',quality=56,method=6)
    print(ad or 'geniş',o.size,h.size,[os.path.getsize(M+f'{n}{ad}.webp')//1024 for n in('oda','isi','ilk')],'KB')
if os.path.exists(K+'/u.png'):
    u=Image.open(K+'/u.png');b=u.getbbox();u=u.crop(b);u=u.resize((900,round(900*u.height/u.width)),Image.LANCZOS);u.save(M+'klima.webp',quality=84,method=6);print('ürün',u.size,os.path.getsize(M+'klima.webp')//1024,'KB')
