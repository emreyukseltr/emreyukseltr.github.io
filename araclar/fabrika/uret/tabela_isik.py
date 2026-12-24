# tabela örneği: kamera, derinlikten yer ve yön, tabela/vitrin ışığının sokağa düşüşü. python3 uret/tabela_isik.py <klasör> (önce tabela_foto.py)
import sys,os,json;H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H)
import numpy as np,cv2
O=sys.argv[1];W0,H0=2048,2560;f=3400.;c=np.array([1024.,1280.])
v=np.array([-7605.,1618.]);X=-np.array([*(v-c),f]);X/=np.linalg.norm(X)
Y=np.array([0,-1.,0]);Y-=X*(X@Y)
# düşeyler yukarıda birleşir (kamera hafif yukarı bakıyor)
Y=np.array([0,-f,0])+0;p=np.array([0,-f*f/(1618-1280.),f]);Y=p-X*(X@p);Y/=np.linalg.norm(Y);Z=np.cross(X,Y);Z=Z if Z[2]<0 else -Z
R=np.stack([X,Y,Z],1)  # dünya->kamera
def isin(u):
    u=np.asarray(u,float);return np.stack([(u[...,0]-c[0])/f,(u[...,1]-c[1])/f,np.ones(u.shape[:-1])],-1)
kos=isin([1240,1116]);t=kos*(f*105/403.)          # panonun sağ alt köşesi = başlangıç
def duz(P):
    q=(np.asarray(P,float)@R.T)+t;return q[...,:2]/q[...,2:]*f+c
Cw=-t@R
def pano(u):   # pikselden pano düzlemine (cm)
    d=isin(u)@R;k=-Cw[2]/d[...,2];return (Cw+d*k[...,None])[...,:2]
for n,u in dict(sol_ust=(0,858),sol_alt=(0,1186),sag_ust=(1228,712),rulo=(1130,748),zemin=(1236,2110),sag=(1416,2125)).items():print(n,np.round(pano(u),1))
print('kamera',np.round(Cw,1))
json.dump(dict(C=[round(float(x),2) for x in Cw],M=[[round(float(x),7) for x in r] for r in (R.T@np.array([[1/f,0,-c[0]/f],[0,1/f,-c[1]/f],[0,0,1]]))]),open(O+'/kam.json','w'))
np.savez(O+'/kam.npz',R=R,t=t,Cw=Cw,f=f,c=c)
if len(sys.argv)>2 and sys.argv[2]=='1':
    im=cv2.imread(O+'/temiz.png');
    for i in range(-450,1,50):cv2.line(im,tuple(int(x) for x in duz([i,0,0])),tuple(int(x) for x in duz([i,100,0])),(0,255,0),3)
    for i in range(0,101,25):cv2.line(im,tuple(int(x) for x in duz([-450,i,0])),tuple(int(x) for x in duz([0,i,0])),(0,255,0),3)
    for i in (-300,-150,0):cv2.arrowedLine(im,tuple(int(x) for x in duz([i,50,0])),tuple(int(x) for x in duz([i,50,40])),(0,0,255),6)
    for i in range(-450,151,100):cv2.line(im,tuple(int(x) for x in duz([i,-257,0])),tuple(int(x) for x in duz([i,-257,250])),(255,200,0),3)
    cv2.imwrite(O+'/x.jpg',cv2.resize(im[500:2560],None,fx=.45,fy=.45))
# --- derinlik: yapay zekâ derinliği bilinen iki düzleme (pano duvarı, kaldırım) oturtulur
import zk
from PIL import Image
S=4;w,h=W0//S,H0//S
dp=np.asarray(zk.derin(Image.open(O+'/temiz.png').convert('RGB')).resize((w,h),Image.BICUBIC),dtype=np.float32)/255
yy,xx=np.mgrid[0:h,0:w];uv=np.stack([xx*S+S/2,yy*S+S/2],-1).astype(float);D=isin(uv)   # kamera ışınları, z=1
Dw=D@R
def dz(ek,yer):  # dünya düzlemi ile kesişme: derinlik
    k=(yer-Cw[ek])/Dw[...,ek];return k
duv=dz(2,0.);yerz=dz(1,-255.)
kp=lambda x0,y0,x1,y1:np.s_[y0//S:y1//S,x0//S:x1//S]
m1=np.zeros((h,w),bool);m1[kp(40,900,1180,1090)]=1;m1[kp(1270,1200,1380,1700)]=1;m1[kp(330,1890,900,1960)]=0
m2=np.zeros((h,w),bool);m2[kp(40,2120,1300,2260)]=1
A=np.concatenate([np.stack([dp[m1],np.ones(m1.sum())],1),np.stack([dp[m2],np.ones(m2.sum())],1)]);B=np.concatenate([1/duv[m1],1/yerz[m2]])
s=np.linalg.lstsq(A,B,rcond=None)[0];z=1/np.maximum(dp*s[0]+s[1],1/3000.);print('uyum',s,'duvar hata cm',np.abs(z[m1]-duv[m1]).mean().round(1),'zemin',np.abs(z[m2]-yerz[m2]).mean().round(1))
P=Cw+Dw*z[...,None]
pan=lambda q:cv2.fillPoly(np.zeros((h,w),np.uint8),[np.round(np.array(q)/S).astype(np.int32)],255)>0
cephe=pan([(0,800),(1240,690),(1420,700),(1420,2125),(0,2020)])
of=P[...,2].copy();print('cephe derinlik yüzdeleri',np.percentile(of[cephe],[2,10,50,90,98]).round(1))
P=cv2.bilateralFilter(P.astype(np.float32),7,30,5)
gx=cv2.Sobel(P,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(P,cv2.CV_32F,0,1,ksize=5);N=np.cross(gy,gx);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-6
N[((Cw-P)*N).sum(-1)<0]*=-1
N=cv2.GaussianBlur(N,(0,0),1.5);N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-6
np.savez_compressed(O+'/der.npz',P=P.astype(np.float32),N=N.astype(np.float32))
def isik(nok,yon,sar,dolgu):
    E=np.zeros((h,w),np.float32)
    for q in nok:
        d=q-P;r2=(d**2).sum(-1)+60;r=np.sqrt(r2);cr=np.clip((d*N).sum(-1)/r,0,1);cs=np.clip(-(d@yon)/r,0,1)
        E+=((cs*(1-dolgu)+dolgu)*np.clip((cr+sar)/(1+sar),0,1)/r2).astype(np.float32)
    return E/len(nok)*1e4
seg=[isik([np.array([x,y,14.]) for x in np.linspace(a,b,5) for y in (35,65)],np.array([0,0,1.]),.12,.22) for a,b in ((-330,-245),(-240,-150),(-145,-60))]
vit=isik([np.array([x,y,-6.]) for x in np.linspace(-255,-10,8) for y in np.linspace(-215,-25,5)],np.array([0,0,1.]),.05,.03)
# vitrin camı (öndeki nesneler çıkarılır)
cam=pan([(462,1208),(1236,1158),(1240,1905),(462,1908)])|pan([(352,1205),(442,1200),(442,1735),(352,1735)])|pan([(185,1215),(300,1208),(300,1880),(185,1880)])
on=(P[...,2]>14)&(yy*S>1560);cam=cam&~on
cam=cv2.GaussianBlur(cam.astype(np.float32),(0,0),1.0)
pno=pan([(0,850),(1130,742),(1235,712),(1241,1118),(0,1188)]).astype(np.float32);pyum=cv2.GaussianBlur(pno,(0,0),1.2)
E=np.stack(seg,-1)*(1-pyum)[...,None];k=np.percentile(E,99.6);print('ışık ölçeği',k,'pano içi en çok',np.stack(seg,-1).max());E=np.sqrt(np.clip(E/k,0,1));v1=np.percentile(vit[(yy*S>2000)],99);vit=np.sqrt(np.clip(vit/v1,0,1))*(1-cam)
ust=np.clip((900/S-yy)/12.,0,1)[...,None];E=cv2.GaussianBlur(E,(0,0),1.6)*(1-ust)+cv2.GaussianBlur(E,(0,0),9)*ust*(1-pyum)[...,None];vit=cv2.GaussianBlur(vit,(0,0),2)
np.save(O+'/E.npy',E);np.save(O+'/K.npy',np.stack([cam,vit],-1))
g=lambda x:(np.clip(x,0,1)*255).astype(np.uint8)
if len(sys.argv)>2 and sys.argv[2]=='yaz':
    R0=os.path.join(os.path.dirname(os.path.dirname(H)),'media/tabela/');os.makedirs(R0,exist_ok=True)
    Image.fromarray(g(E)).save(R0+'isik.webp',quality=82,method=6);Image.fromarray(g(np.dstack([cam,vit,pyum]))).save(R0+'maske.webp',quality=86,method=6)
    a=Image.open(O+'/temiz.png').convert('RGB')
    for n,k,b,q in (('d',(0,300,2048,2300),1536,70),('m',(0,440,1400,2140),900,66)):
        i=a.crop(k).resize((b,round(b*(k[3]-k[1])/(k[2]-k[0]))),Image.LANCZOS);i.save(R0+'cephe-%s.webp'%n,quality=q,method=6);print(n,i.size,os.path.getsize(R0+'cephe-%s.webp'%n)//1024,'KB')
cv2.imwrite(O+'/x.jpg',np.hstack([g(E)[...,::-1],np.dstack([g(cam)]*3),np.dstack([g(vit)]*3),g(N*.5+.5)]))
