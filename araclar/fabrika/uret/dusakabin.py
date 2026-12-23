"""dusakabin: f56ca4da (yeşil banyo, buğulu cam arkası), 9b22d67b (duş, cam ve profil katmanları), damla dokusu"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,numpy as np,cv2
from PIL import Image,ImageFilter
O=foto.R+'media/dusakabin/';os.makedirs(O,exist_ok=True);L=Image.LANCZOS
def yaz(im,ad,q):im.save(O+ad+'.webp',quality=q,method=6);print(ad,im.size,os.path.getsize(O+ad+'.webp')//1024,'KB')
# banyo
im=foto.ac('f56ca4da').convert('RGB')
for ad,k,s in(('',(0,470,2501,1877),(1920,1080)),('-m',(500,240,2130,2910),(900,1474))):
    a=im.crop(k).resize(s,L);yaz(a,'oda'+ad,66 if not ad else 62)
    yaz(a.resize((s[0]//12,s[1]//12),L).filter(ImageFilter.GaussianBlur(3.2)),'bulanik'+ad,80)
# damla dokusu: R,G yüzey eğimi, B yükseklik; kenarları birleşir
N=512;rng=np.random.default_rng(5);Hh=np.zeros((N,N),'f4');yy,xx=np.mgrid[0:N,0:N].astype('f4');yer=[]
for r0,r1,n in((15,24,16),(8,14,60),(4,7,190),(2,3.6,520)):
    for _ in range(n*9):
        if n<=0:break
        r=rng.uniform(r0,r1);x,y=rng.uniform(0,N,2)
        if any((min(abs(x-a),N-abs(x-a))**2+min(abs(y-b),N-abs(y-b))**2)<(r+c+1.2)**2 for a,b,c in yer):continue
        yer.append((x,y,r));n-=1;e=rng.uniform(.86,1.16)
        dx=(xx-x+N/2)%N-N/2;dy=(yy-y+N/2)%N-N/2;ang=np.arctan2(dy,dx);rr=r*(1+.07*np.sin(ang*2+x)+.05*np.sin(ang*3+y));q=(dx*e)**2+(dy/e)**2;Hh=np.maximum(Hh,np.sqrt(np.clip(1-q/rr**2,0,1))*min(1,r/9)**.35)
gx=(np.roll(Hh,-1,1)-np.roll(Hh,1,1));gy=(np.roll(Hh,-1,0)-np.roll(Hh,1,0));nn=np.dstack([np.clip(.5-gx*1.9,0,1),np.clip(.5-gy*1.9,0,1),np.clip(Hh,0,1)])
Image.fromarray((nn*255).astype('u1')).save(O+'damla.webp',quality=88,method=6);print('damla',os.path.getsize(O+'damla.webp')//1024)
# duş: cam çeşitleri
X0,X1,Y1=430,1650,1570;P=foto.ac('9b22d67b').convert('RGB').crop((X0,0,X1,Y1));A=np.asarray(P).astype('f4')/255;H,W=A.shape[:2]
A=np.clip((A-.5)*1.06+.49,0,1)*np.array([1.01,1,.985],'f4');S=(900,round(900*H/W));T=lambda a:Image.fromarray(np.clip(a*255,0,255).astype('u1')).resize(S,L)
yaz(T(A),'dus',68);x=np.arange(W,dtype='f4')+X0;C0,C1,C2=457,1145,1532
y,xg=np.mgrid[0:H,0:W].astype('f4');xg+=X0
def par(m,g,a):return a*np.exp(-(((xg-m)+(y-H/2)*.42)/g)**2)[...,None]
yan=par(640,60,.09)+par(760,22,.07)+par(1300,46,.10)+par(1372,14,.07)
def maske(a,b):return ((xg>=a)&(xg<b)).astype('f4')[...,None]
def kaydet(ad,G,q):
    G=np.clip(G+yan*.55,0,1);kn=np.exp(-((xg-C1+3)/2.2)**2)[...,None]*maske(C0,C1);G=G*(1-kn*.6)+np.array([.75,.88,.84])*kn*.6
    kn=np.exp(-((xg-C2+3)/2.2)**2)[...,None]*maske(C0,C2);G=G*(1-kn*.6)+np.array([.75,.88,.84])*kn*.6
    a,b=C0-X0,C2-X0;s=900/W;im=T(A*(1-maske(C0,C2))+G*maske(C0,C2)).crop((round(a*s),0,round(b*s),S[1]));yaz(im,ad,q);return round(a*s)/900,round(b*s)/900
print(kaydet('seffaf',A*np.array([.955,.985,.975],'f4'),64))
kaydet('fume',(A**1.12)*np.array([.36,.37,.38],'f4'),64)
b=cv2.GaussianBlur(A,(0,0),17);kaydet('buzlu',b*.66+np.array([.90,.93,.925],'f4')*.33+np.random.default_rng(1).normal(0,.012,(H,W,1)),62)
p=30.;t=((xg-C0)/p)%1-.5;mx=(np.floor((xg-C0)/p)+.5)*p+C0-X0-t*92+np.sin(t*9)*3;f=cv2.remap(cv2.GaussianBlur(A,(0,0),2.4),mx.astype('f4'),y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
isik=(.93+.10*np.cos(t*np.pi*2)+.16*np.exp(-((t+.27)/.07)**2)-.15*np.exp(-((np.abs(t)-.5)/.05)**2))[...,None];kaydet('fitilli',f*isik*np.array([.975,1,.99],'f4'),64)
# profiller: krom, siyah, pirinç; panel ve kapı ayrı
def met(u,ad):
    k={'krom':([.42,.92,1.,.62,.34,.55,.80,.5],[1,1.005,1.01]),'siyah':([.05,.13,.24,.12,.05,.07,.12,.05],[1,1,1.03]),'pirinc':([.40,.82,1.,.66,.36,.52,.74,.42],[1.,.78,.46])}[ad];return np.interp(u,np.linspace(0,1,8),k[0])[...,None]*np.array(k[1])
for ad in('krom','siyah','pirinc'):
    for par_ in('panel','kapi'):
        R=np.zeros((H,W,4),'f4')
        def dik(a,b,y0,y1,yu=False):
            m=(xg>=a)&(xg<=b)&(y>=y0)&(y<=y1);u=(xg-a)/(b-a);c=met(u,ad)
            if yu:c=c*(.92+.08*np.cos((y-y0)/(y1-y0)*6))[...,None]
            R[...,:3]=np.where(m[...,None],c,R[...,:3]);R[...,3]=np.where(m,1,R[...,3])
        def golge(a,b,y0,y1,g=9,k=.30):
            m=((xg>=a+5)&(xg<=b+8)&(y>=y0+6)&(y<=y1+10)).astype('f4');m=cv2.GaussianBlur(m,(0,0),g)*k;R[...,3]=np.maximum(R[...,3],m)
        if par_=='panel':golge(C0-10,C0+8,-50,H+50);dik(C0-9,C0+9,-1,H+1)
        else:
            for yy0 in(270,1235):golge(C1-34,C1+34,yy0,yy0+62);dik(C1-34,C1-3,yy0,yy0+62,1);dik(C1+3,C1+34,yy0,yy0+62,1)
            golge(1450,1466,560,1010,12,.36);dik(1449,1467,560,1010)
            for yy0 in(596,960):dik(1444,1472,yy0,yy0+15,1)
            golge(C2-3,C2+9,-50,H+50);dik(C2-3,C2+9,-1,H+1)
        r=np.random.default_rng(2);R[...,:3]*=1+r.normal(0,.012,(H,W,1));im=Image.fromarray(np.clip(R*255,0,255).astype('u1'),'RGBA').resize(S,L);bx=im.getbbox();im.crop(bx).save(O+f'{par_}-{ad}.webp',quality=82,method=6);print(par_,ad,[round(v,4) for v in(bx[0]/S[0],bx[1]/S[1],bx[2]/S[0],bx[3]/S[1])],os.path.getsize(O+f'{par_}-{ad}.webp')//1024)
