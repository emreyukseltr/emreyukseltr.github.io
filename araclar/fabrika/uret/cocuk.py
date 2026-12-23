# python3 araclar/fabrika/uret/cocuk.py : balonlu çocuk fotoğrafı (b11afca7) → duvar (balonsuz, iki yana uzatılmış) + balon kesiği
import sys,os;B=os.path.dirname(os.path.abspath(__file__))+'/..';sys.path.insert(0,B)
import numpy as np,cv2,foto,zk
from PIL import Image
T='/tmp/ey/coc/';os.makedirs(T,exist_ok=True);M=foto.R+'media/cocuk-doktoru/';os.makedirs(M,exist_ok=True)
im=foto.ac('b11afca7');im=im.resize((2408,round(im.height*2408/im.width)),Image.LANCZOS);k=4;W,H=im.size
f=T+'m.png'
if not os.path.exists(f):zk.maske(im.resize((1204,round(H/2)),Image.LANCZOS),[(x/602,y/902) for x,y in[(400,120),(380,130),(425,150)]],[(330/602,.13),(470/602,.13)],kutu=(345/602,15/902,455/602,228/902),hangi=1).save(f)
m=np.array(Image.open(f).convert('L').resize((W,H)));m[232*k:]=0;ys,xs=np.where(m>127);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();print(W,H,'balon',x0/k,x1/k,y0/k,y1/k)
a=np.asarray(im).copy()
# balon: kenar sızıntısı olmadan, kendi rengiyle kesilir
p=12;c=a[y0-p:y1+p,x0-p:x1+p];al=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),'u1')),(0,0),1.4)[y0-p:y1+p,x0-p:x1+p]
b=Image.fromarray(np.dstack([c,al]),'RGBA');b.thumbnail((300,700),Image.LANCZOS);b.save(M+'balon.webp',quality=84,method=6,alpha_quality=90);print('balon',b.size,os.path.getsize(M+'balon.webp')//1024)
# duvar: balon, gölgesi ve ip düz duvarın renk geçişiyle doldurulur
s=im.resize((602,round(H/4)),Image.LANCZOS);z=np.asarray(s).astype('f4');h=z.shape[0]
q=np.zeros((h,602),'u1');cv2.rectangle(q,(334,0),(486,238),255,-1);cv2.fillPoly(q,[np.array([[390,230],[414,230],[419,420],[419,556],[402,556],[394,420]])],255)
cocuk=np.zeros_like(q);cv2.rectangle(cocuk,(0,560),(602,h),255,-1);cv2.ellipse(cocuk,(322,470),(100,140),0,0,360,255,-1)
q[cocuk>0]=np.where(np.arange(602)[None,:].repeat(h,0)[cocuk>0]>396,q[cocuk>0],0)
kal=(q==0)&(cocuk==0);yy,xx=np.mgrid[0:h,0:602].astype('f4');X=xx/602-.5;Y=yy/h-.4;A=np.stack([X**i*Y**j for i in range(5) for j in range(5-i)],-1)
d=np.zeros_like(z)
for i in range(3):
    w=np.linalg.lstsq(A[kal][::7],z[...,i][kal][::7],rcond=None)[0];d[...,i]=A@w
fark=z-d;gl=cv2.GaussianBlur((kal*1.)[...,None]*fark,(0,0),22);pay=cv2.GaussianBlur(kal.astype('f8'),(0,0),22);d=d+gl/np.maximum(pay,1e-3)[...,None]
D=cv2.resize(d.astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC);rng=np.random.default_rng(3);g=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype('f4'),(0,0),.8)*2.6
Q=cv2.GaussianBlur(cv2.resize(q,(W,H)).astype('f4')/255,(0,0),7)[...,None];y=a*(1-Q)+(D+g[...,None])*Q
# yanlara uzat: kenar sütunu yumuşatılıp dışa doğru taşınır (alt kısım: duvar rulosunun üstünden kesilir)
alt=round(822*k);y=y[:alt];sol,sag=round(1500*1.0),round(620)
def uz(kn,n,yon):
    kn=cv2.GaussianBlur(kn.mean(1,keepdims=True).astype('f4'),(1,0) if 0 else (1,201),0,60).reshape(-1,1,3);r=np.repeat(kn,n,1);t=np.linspace(0,1,n)[None,:,None]
    if yon<0:t=t[:,::-1]
    return r*(1+ (.05*t))+cv2.GaussianBlur(rng.normal(0,1,(kn.shape[0],n)).astype('f4'),(0,0),.8)[...,None]*2.6
L=uz(y[:,6:40],sol,-1);S=uz(y[:,-40:-6],sag,1);n=300;t=np.linspace(0,1,n)[None,:,None];t=t*t*(3-2*t);y[:,:n]=L[:,-n:]*(1-t)+y[:,:n]*t;y[:,-n:]=y[:,-n:]*(1-t)+S[:,:n]*t
G=np.clip(np.concatenate([L,y,S],1),0,255).astype('u1');g=Image.fromarray(G);g.save(T+'genis.png');print('genis',g.size)
a=g.resize((2200,round(g.height*2200/g.width)),Image.LANCZOS);a.save(M+'duvar.webp',quality=74,method=6)
g.crop((2130,616,3708,3288)).resize((1000,1693),Image.LANCZOS).save(M+'duvar-m.webp',quality=70,method=6)
