"""Klima: oda fotoğrafı + klima, ısı haritası (R gecikme, G güneş/pencere ısısı, B yüzey ayrıntısı)."""
import numpy as np,sys,geo
from PIL import Image,ImageFilter
KL=sys.argv[1]  # çalışma klasörü
im=Image.open(KL+'/oda.png').convert('RGB');W,H=im.size
a=Image.open(KL+'/o.png').convert('RGBA');A=np.asarray(a).astype(np.float32)/255
F=np.asarray(im).astype(np.float32)/255
al=A[...,3:];K=F*(1-al)+A[...,:3]*al
rng=np.random.default_rng(3);gr=np.asarray(Image.fromarray((rng.normal(0,1,(H,W))*40+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))).astype(np.float32);gr=(gr-gr.mean())/gr.std()
K=np.clip(K+gr[...,None]*.017*(al>.5),0,1);oda=Image.fromarray((K*255).astype(np.uint8));oda.save(KL+'/oda-k.png')
d=np.asarray(Image.open(KL+'/oda-d.png').convert('L')).astype(np.float32)/255
v,u=np.mgrid[0:H,0:W].astype(np.float32);R=np.stack([(u-geo.c[0])/geo.f,(v-geo.c[1])/geo.f,np.ones_like(u)],-1).astype(np.float32)
zem=-geo.h/(R@geo.up);duv=geo.D/(R@geo.e2)
X,Y=[],[]
def al_(m,Z):X.extend(d[m][::97]);Y.extend((1/Z[m])[::97])
m=np.zeros((H,W),bool);m[1010:1480,60:900]=1;al_(m,zem);m[:]=0;m[250:440,1650:1900]=1;m[420:600,1700:1830]=1;al_(m,duv)
X,Y=np.array(X),np.array(Y);G=np.stack([X,np.ones_like(X)],1);(p,q),*_=np.linalg.lstsq(G,Y,rcond=None);print('uydurma',p,q,'hata',np.abs(G@[p,q]-Y).mean()/Y.mean())
Z=1/np.maximum(p*d+q,1/14);P=R*Z[...,None]
# klima: duvar düzleminde
kl=np.asarray(a.split()[3]).astype(np.float32)/255;kg=(kl>.93)
Zk=duv*.965;Z=np.where(kg,Zk,Z);P=R*Z[...,None]
e1,e2,up=P@geo.e1,P@geo.e2,P@geo.up+geo.h
yer=geo.duvar(1765,235);O=np.array([yer@geo.e1,geo.D-.20,yer@geo.up+geo.h+.03]);print('ağız',O)
w=e1-O[0];n=O[1]-e2;h=up-O[2]
from PIL import ImageDraw
pg=Image.new('L',(W,H));pd=ImageDraw.Draw(pg)       # cam bölmeleri (köşeler 1,5 kat büyütülmüş kesitten okundu)
for q in(((47,57),(535,82),(606,853),(230,895),(120,900),(110,600)),((571,84),(971,101),(1014,803),(640,850)),((1024,105),(1349,120),(1373,762),(1065,797)),((1378,122),(1638,135),(1636,235),(1607,245),(1613,735),(1398,757)),((400,909),(1014,836),(1024,962),(795,995),(480,1050),(400,1060)),((1067,826),(1613,765),(1617,875),(1072,955))):
    pd.polygon([(x/1.5+150,y/1.5+220) for x,y in q],fill=255)
cam=(np.asarray(pg)>0)&(d<.29)
# hava yolu: odaya doğru uzağa, sonra aşağı; yukarısı ve klimanın arkası geç soğur
g=np.sqrt((np.maximum(np.abs(w)-.35,0)/1.0)**2+(np.maximum(n,0)/1.7)**2+(np.where(h<0,h/1.35,h/.42))**2+(np.minimum(n,0)/.6)**2+.0)
g=g+.25*np.maximum(0,-w-1.2)
gec=np.clip(g/6.2,0,1)
L=np.asarray(oda.convert('L')).astype(np.float32)/255
bl=np.asarray(Image.fromarray((L*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26))).astype(np.float32)/255
ay=np.clip((L-bl)*1.5,-.5,.5)
yak=np.exp(-np.maximum(8.6-e1,0)/1.9)
zm=np.clip(1-up/.14,0,1)
gun=np.clip((bl-.60)/.28,0,1)*zm*np.clip(1-(8.6-e1)/6.8,0,1)     # güneş vuran döşeme
esya=(up>.18)&(up<1.6)&(e2<geo.D-.35)&(e1<8.2)
gn=.03+.30*yak+.60*gun+.12*np.clip((up-1.7)/1.2,0,1)+np.where(esya,np.clip(.62-bl,0,.5)*.75,0)
gn=np.where(kg,.0,gn);gn=np.where(cam,.35,gn)
gec=np.minimum(gec,.93)
gec=np.where(cam,1.0,gec)
def yum(x,r):return np.asarray(Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
gec,gn=yum(gec,1.6),yum(gn,2.4)
M=np.stack([gec,gn,ay+.5],-1);Image.fromarray((np.clip(M,0,1)*255).astype(np.uint8)).save(KL+'/harita.png')
RAMP=[(16,'#0B0B3B'),(20,'#2B1B8C'),(24,'#6A1FA8'),(27.5,'#C22A78'),(31,'#F0592B'),(35,'#FDB515'),(39,'#FFF7D6')]
def renk(T):
    t=[r[0] for r in RAMP];c=np.array([[int(r[1][i:i+2],16) for i in(1,3,5)] for r in RAMP],np.float32);return np.stack([np.interp(T,t,c[:,k]) for k in range(3)],-1)
def gor(fn,q=1):                                   # fn: gecikme (0-1) → hava derecesi ; q: üfleme gücü
    g_=M[...,0];A_=fn(g_);T=A_+M[...,1]*10*(1-.03*(33-A_))-q*9*np.exp(-g_/.05)
    k=np.clip((g_-.95)/.04,0,1);T=T*(1-k)+k*37.4;T=T+(M[...,2]-.5)*6.5
    return Image.fromarray(renk(T).clip(0,255).astype(np.uint8))
if len(sys.argv)<2:
    g0=gor(lambda g:0*g+31.2,0);g1=gor(lambda g:31.2-9*np.clip((.45-g)/.35,0,1));g2=gor(lambda g:0*g+22.5,.6)
    s=(1000,667);o=Image.new('RGB',(2010,1344));
    for i,x in enumerate((oda,g0,g1,g2)):o.paste(x.resize(s,Image.LANCZOS),((i%2)*1010,(i//2)*677))
    o.save(KL+'/onizleme.jpg',quality=88)
