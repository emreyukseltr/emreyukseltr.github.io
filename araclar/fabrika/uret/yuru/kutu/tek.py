# balıkçı: tek ana duvar + tek ana tezgâh → bütün kareler (salon, sofra, 2., 3.) aynı üç boyutlu yerleşimden çizilir, geçişte piksel piksel çakışır
import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *
os.chdir('/tmp/ey/yr/v');A=2*F*IA;B=2*F;rng=np.random.default_rng(7)
# dünya: duvar 4.32'de; T fotoğrafı ÖL ölçekli, kamerası CT
WD=4.32;OL=.5991;CS=(2.9,.0078,0.);CT=(WD-1.15*OL,.0275,.0190);ZF=CT[0]+.483*OL;CD=(2.35,0.,0.)
K1=CS;K2=(3.377,0.,.0190);K3=(3.631,0.,.0190)
SAL=[[1/1.97,0,0]]+SALON[1:]
def tasi3(Y,d):# Y kaynak kamerada; d=(dz,dy,dx) yeni kamera farkı
    o=[]
    for a,b,c,*r in Y:
        nx=b/A*1.;nx=b/2/(F*IA);ny=-c/2/F;nz=a+b/2+c/2;q=1/(1-ny*d[1]-nz*d[0]-nx*d[2]);nx*=q;ny*=q;nz*=q;b2=nx*2*F*IA;c2=-ny*2*F
        o.append([nz-b2/2-c2/2,b2,c2]+([1/(1/r[0]-d[0])] if r else []))
    return o
fark=lambda a,b:tuple(p-q for p,q in zip(a,b))
TEZT=[[1/(1.15*OL),0,0],[(1.176-3.438*.64)/OL,0,3.438/OL,1/(.483*OL)]]
SAL29=tasi3(SAL,fark(CS,CD))
def isin(cam,W,H,g=1,ox=0,oy=0,w0=None,h0=None):
    """çıktı pikselinden ışın (kamera ekseni ortada)"""
    w0=w0 or W;h0=h0 or H;u=(np.arange(W)+.5+ox)/w0;v=(np.arange(H)+.5+oy)/h0
    return ((2*u-1)*F*IA*g).astype('f4')[None].repeat(H,0),((1-2*v)*F*g).astype('f4')[:,None].repeat(W,1)
def duzlem(dx,dy,z,cam,src,sw,sh,sx=0,sy=0,sf=None):
    """dünyada z=sabit düzlem: kaynak kamera src, kaynak tam kare sw×sh (px), kırpma sx,sy"""
    t=z-cam[0];X=dx*t+cam[2]-src[2];Y=dy*t+cam[1]-src[1];zs=z-src[0]
    return ((X/(zs*F*IA)+1)/2*sw-.5-sx).astype('f4'),((1-Y/(zs*F))/2*sh-.5-sy).astype('f4')
def izd(dx,dy,Y,cam,src,sw,sh,sx=0,sy=0):
    """genel: kaynağın düzlemleri Y (kaynak kamerasında, kapaksız) – en yakın yüzey"""
    d=fark(cam,src);t=np.full(dx.shape,1e9,'f4')
    for a,b,c in Y:
        nx=b/2/(F*IA);ny=-c/2/F;nz=a+b/2+c/2;p=nx*dx+ny*dy+nz;q=1-ny*d[1]-nz*d[0]-nx*d[2]
        with np.errstate(all='ignore'):s=q/p
        t=np.where((p>1e-6)&(s>0)&(s<t),s,t)
    X=dx*t+d[2];Yy=dy*t+d[1];Z=np.maximum(t+d[0],.02);return ((X/(Z*F*IA)+1)/2*sw-.5-sx).astype('f4'),((1-Yy/(Z*F))/2*sh-.5-sy).astype('f4')
al=lambda im,m,b=cv2.BORDER_REPLICATE:cv2.remap(im,m[0],m[1],cv2.INTER_LINEAR,borderMode=b)
def pol(P,W,H,s=1.):
    m=np.zeros((H,W),'u1');cv2.fillPoly(m,[np.round(np.array(P)*16).astype('i4')],255,cv2.LINE_AA,4);return cv2.GaussianBlur(m.astype('f4')/255,(0,0),s)
yum=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
oku8=lambda f:np.asarray(Image.open(f).convert('RGB'))
