# katmanlar: açıklıkları saydam yapar, arkasına manzara levhası üretir. python3 katman.py  → g/*.png
import numpy as np,json,os,sys
from PIL import Image,ImageDraw,ImageFilter
F=.4663;H=.5
def maske(P,W,Hh,k=4,b=.7):
    m=Image.new('L',(W*k,Hh*k));ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in P],fill=255);return m.resize((W,Hh),Image.BOX).filter(ImageFilter.GaussianBlur(b))
KP=[(383,338.3),(383,226),(385.5,205),(394,186),(407.5,166),(422.5,149),(437.5,136),(450.5,129),(464,135.5),(477.5,147),(492.5,164),(506,185),(514.5,205),(517.5,226),(517.5,338.3)]
OP=[(399,363),(399,194),(386,185),(390,178),(400,167),(412,157),(425,149),(440,144.5),(455,144),(470,146),(485,151),(500,160),(512,172),(522,183),(527,189),(524.5,194),(524.5,364),(533,373.5),(396.5,373.5)]
def oku(f):return Image.open(f)
def p2z(p,y,u):A=1/u;return 1/(A+(1/y-A)*p)
def z2p(z,y,u):A=1/u;return (1/z-A)/(1/y-A)
def delik(ad,kay,m,dz,p,bolge=None):
    """resmi m içinde saydam yapar, derinliğini orada p'ye oturtur"""
    im=oku(kay).convert('RGB');W,Hh=im.size;mm=m.resize((W,Hh),Image.LANCZOS) if m.size!=im.size else m
    r=im.convert('RGBA');r.putalpha(mm.point(lambda v:255-v));r.save(f'g/{ad}.png')
    if dz:
        d=np.asarray(oku(dz).convert('L'),'f4');g=np.asarray((bolge or m).resize((d.shape[1],d.shape[0])).filter(ImageFilter.MaxFilter(5)),'f4')/255;d=d*(1-g)+255*p*g;Image.fromarray(d.clip(0,255).astype('u1')).save(f'g/{ad}z.png')
def levha(ad,kay,x0,x1,ys,yd,yf,yu=266/512):
    """açıklıktan görünen manzarayı yana aynalayarak genişletir; ys: göğün başladığı, yd: korkuluk üstü, yf: korkuluk dibi"""
    a=np.asarray(oku(kay).convert('RGB'),'f4');Hh,W=a.shape[:2];k=W/896;x0,x1,ys=x0*k,x1*k,ys*k;n=x1-x0;X=np.arange(W)-x0;t=np.mod(X,2*n);X=(np.where(t<n,t,2*n-t)+x0).clip(0,W-1).astype(int)
    r=a[:,X].copy();s=int(ys)+4;uf=int(yu*Hh);c0,c1=int(440*k),int(472*k);d0,d1=x0+2*k,x1-2*k
    G=np.stack([a[y,(int(c0) if y<190*k else int(d0)):(int(c1) if y<190*k else int(d1))].mean(0) for y in range(s,uf)]);n0=len(G);t=np.arange(n0);P=[np.polyfit(t,G[:,q],3) for q in range(3)];G=np.stack([np.polyval(p,t) for p in P],1)
    e=(G[0]-G[int(30*k)])/(30*k);ust=G[0]+np.outer(np.minimum(np.arange(s,0,-1),40*k),e)*.8;gok=np.concatenate([ust,G])[:,None]+np.random.default_rng(2).normal(0,1.2,(uf,W,1));q=int(8*k);w=np.clip((uf-np.arange(uf))/q,0,1)[:,None,None];r[:uf]=gok*w+r[:uf]*(1-w)
    alt=int(371*k)
    for y in range(alt,Hh):r[y]=r[max(alt-(y-alt)%int(26*k)-1,0)]
    Image.fromarray(r.clip(0,255).astype('u1')).save(f'g/{ad}.png')
    Y=(np.arange(512)+.5)/512;z=np.where(Y<yd,12,np.where(Y<yf,H/((yf-.5)*2*F),H/np.maximum((Y-.5)*2*F,.05)));p=z2p(z.clip(1.05,12),1.05,12);Image.fromarray(np.repeat((p*255)[:,None],896,1).clip(0,255).astype('u1')).save(f'g/{ad}z.png')
if __name__=='__main__':
    W,Hh=896,512;B=os.path.exists
    def sec(b,h):return b if B(b) else h
    KM=maske([(x*2,y*2) for x,y in KP],W*2,Hh*2,3,1);OM=maske([(x*2,y*2) for x,y in OP],W*2,Hh*2,3,1)
    delik('avlu',sec('b/avluk.png','ham/avlu1.png'),KM,'g/avluz0.png',.215)
    kp=Image.new('L',(W,Hh));ImageDraw.Draw(kp).rectangle((354,142,549,383),fill=255);ImageDraw.Draw(kp).ellipse((370,128,540,240),fill=255)
    for ad,b,h,l in (('oda','b/odak.png','ham/sgeceo.png','arka'),('s06','b/s06k.png','ham/s06o.png','arka2')):
        f=sec(b,h) if B(h) else 'ham/sgeceo.png'
        delik(ad,f,OM,'g/odaz0.png' if ad=='oda' else None,.137,kp)
        levha(l,f,402,522,144,299/512,337.5/512)
