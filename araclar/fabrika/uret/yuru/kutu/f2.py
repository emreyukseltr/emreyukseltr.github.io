import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *;from kutu2 import bak
os.chdir('/tmp/ey/yr/v')
from son import buyut
R='/home/user/emreyukseltr.github.io/media/balikci/'
O=oku('m2.png');K=renk(oku('kT.png'),O,1/9,.55,1.35,.6);G=renk(oku('gT.png'),K,1/12,.6,1.5,1);yy,xx=np.mgrid[:640,:1120]
def yum(x0,y0,x1,y1,s):
    m=np.zeros((640,1120),'f4');m[y0:y1,x0:x1]=1;return cv2.GaussianBlur(m,(0,0),s)[...,None]
Wm=np.asarray(Image.open('mT.png'),'f4')[...,None]/255;m=yum(300,150,690,320,22)*cv2.GaussianBlur(Wm,(0,0),1)[...,None] if Wm.ndim==2 else yum(300,150,690,320,22)*cv2.GaussianBlur(Wm[...,0],(0,0),1)[...,None]
K=K*(1-m)+(G*.8+K*.2)*m
# terazinin kolu ve zinciri eski fotoğraftan
r,g,b=O[...,0],O[...,1],O[...,2];br=np.clip((r-52)/35,0,1)*np.clip((r-b-14)/20,0,1);br*=((xx>940)&(xx<1066)&(yy>86)&(yy<340));br=cv2.GaussianBlur(br.astype('f4'),(0,0),.7)[...,None];K=K*(1-br)+O*br
B=buyut(K,'T');h,w=B.shape[:2];E=np.asarray(Image.open(R+'tezgah.webp').convert('RGB').resize((w,h),Image.LANCZOS),'f4')
ust=np.interp(np.arange(w)/2,[0,100,185,290,420,470,555,640,700,800,900,1000,1060,1120],[438,430,395,372,350,315,292,312,322,352,385,395,438,445])*2
Y,X=np.mgrid[:h,:w];a=np.clip((Y-ust[None]-16)/28,0,1).astype('f4');a*=1-cv2.GaussianBlur(((X>1790)&(X<2140)&(Y<860)).astype('f4'),(0,0),14);E=renk(E,B,1/10,.8,1.35,.8);B=B*(1-a[...,None])+E*a[...,None];yaz(B,'cik/T.png')
s=cv2.resize(B,(1120,640),interpolation=cv2.INTER_AREA)
# F2 tabanı
F=oku('cik/F1.png') if os.path.exists('cik/F1.png') else oku('kF1b.png')
def tc(Y,dz,dy):
    o=tasi([y[:3] for y in Y],dz,dy);return [q+([1/(1/y[3]-dz)] if len(y)>3 else []) for q,y in zip(o,Y)]
TEZ=[[1/1.15,0,0],[1.176-3.438*.64,0,3.438,1/.483]]
F1p=tasi(SALON,.55,.0078);f,_=bak(F,F1p,.5,.0179,1120,640)
# tezgâh katmanı: kapaklı eğim için iki yüzey
def tez(im,dz,dy):
    A1,d1=bak(im,[TEZ[0],TEZ[1][:3]],dz,dy,1120,640);A2,d2=bak(im,[[1/.483,0,0]],dz,dy,1120,640);vv=np.repeat(np.arange(h)[:,None]/h,w,1).astype('f4');V1,_=bak(vv,[TEZ[0],TEZ[1][:3]],dz,dy,1120,640);V2,_=bak(vv,[[1/.483,0,0]],dz,dy,1120,640);k=V2>=.9
    return np.where(k[...,None] if A1.ndim==3 else k,A2,A1),(np.where(k,d2,d1))
al=np.clip((Y-ust[None]-4)/10,0,1).astype('f4')
br2=np.zeros((h,w),'f4');bb=B;bm=(np.clip((bb[...,0]-bb[...,2]-30)/25,0,1)*(X>1660)*(X<2150)*(Y>170)*(Y<860));al=np.maximum(al,cv2.GaussianBlur(bm.astype('f4'),(0,0),1.2))
L,d=tez(B,-.437,-.0163);A,_=tez(al,-.437,-.0163);A=np.where(d,0,A)[...,None];yaz(f*(1-A)+L*A,'gF2.png')
