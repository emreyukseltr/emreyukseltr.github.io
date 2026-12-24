# damlayan musluk fotoğrafı: damlasız zemin (d, m) + kesilmiş damla + kopan damla. python3 uret/damla.py  (araclar/fabrika içinden)
import sys;sys.path.insert(0,'.')
import foto,numpy as np,cv2
from PIL import Image
C='../../media/tesisatci/';I=np.asarray(foto.ac('18c8be94').convert('RGB').resize((2400,1600),Image.LANCZOS)).astype(np.float32);OX,OY=980,560
def yaz(a,ad,q,**k):Image.fromarray((np.clip(a,0,255)+.5).astype(np.uint8)).save(C+ad+'.webp',quality=q,method=6,**k)
KN=[(178,160,279),(185,163,277),(215,171,273),(260,177,271),(320,181,271),(360,180,272),(390,171,276),(420,159,288),(450,148,298),(480,141,305),(510,138,308),(540,140,307),(565,146,302),(585,156,292),(600,171,276),(610,186,258),(617,204,241),(620,216,228)]
ky=np.array([k[0] for k in KN],float);kl=np.array([k[1] for k in KN],float);kr=np.array([k[2] for k in KN],float)
# damla: x 120..328, y 178..626 (kırpma koordinatı)
X0,X1,Y0,Y1=120,328,178,626;yy,xx=np.mgrid[Y0:Y1,X0:X1].astype(np.float32);L=np.interp(yy[:,0],ky,kl,right=222);R=np.interp(yy[:,0],ky,kr,right=222)
A=np.clip((xx-L[:,None])/2.4+.5,0,1)*np.clip((R[:,None]-xx)/2.4+.5,0,1)*(yy<621);A=cv2.GaussianBlur(A,(0,0),.8);A[:3]=np.maximum(A[:3],(xx[:3]>158)&(xx[:3]<281))
D=I[OY+Y0:OY+Y1,OX+X0:OX+X1];yaz(np.dstack([D,A*255]),'damla',88,alpha_quality=95)
# kopan damla: boynu incelerek kapanan gözyaşı
T0=318;by=np.arange(T0,Y1);w=np.sin(np.clip((by-T0)/150,0,1)*np.pi/2)**1.25;mid=(np.interp(by,ky,kl,right=222)+np.interp(by,ky,kr,right=222))/2
gx,gy=np.meshgrid(np.arange(X0,X1,dtype=np.float32),by.astype(np.float32));sx=mid[:,None]+(gx-mid[:,None])/np.maximum(w[:,None],.03);full=np.zeros((Y1-Y0,X1-X0,4),np.float32);full[...,:3]=D;full[...,3]=A*255
S=cv2.remap(full,(sx-X0).astype(np.float32),(gy-Y0).astype(np.float32),cv2.INTER_LINEAR,borderValue=0);ic=S[...,3]<40;S[...,:3]=cv2.inpaint(S[...,:3].clip(0,255).astype(np.uint8),ic.astype(np.uint8),3,cv2.INPAINT_TELEA);yaz(S,'kopan',88,alpha_quality=95);print('damla',D.shape,'kopan',S.shape,'kopan üst',T0-Y0)
# damlasız zemin: iki yandan ara değer
B=I.copy();a0,a1=OX+116,OX+334
for y in range(OY+Y0-2,OY+646):
    l=B[y,a0-10:a0].mean(0);r=B[y,a1:a1+10].mean(0);t=np.linspace(0,1,a1-a0)[:,None];t=t*t*(3-2*t);B[y,a0:a1]=l*(1-t)+r*t
rg=np.random.default_rng(3);z=B[OY+Y0-2:OY+646,a0:a1];z+=cv2.GaussianBlur(rg.normal(0,5,z.shape[:2]).astype(np.float32),(0,0),1.1)[...,None]
s=B[OY+186:OY+646,a0-30:a1+30];B[OY+186:OY+646,a0-30:a1+30]=np.where(True,cv2.GaussianBlur(s,(0,0),1.2),s)
# masaüstü: solda yazı yeri, ahşap çizgilerin aynası + yana bulanıklık
E=900;ix=np.arange(E);ix=np.where(ix<640,ix,1279-ix)[::-1];sol=cv2.GaussianBlur(np.concatenate([B[:,ix],B[:,:200]],1),(0,0),26)[:,:E];O=np.zeros((1600,2400+E,3),np.float32);O[:,E:]=B;O[:,:E]=sol
g=cv2.GaussianBlur(np.concatenate([B[:,ix[-200:]],B[:,:680]],1),(0,0),26)[:,200:];t=np.clip((np.arange(680)-300)/380,0,1)[None,:,None];t=t*t*(3-2*t);O[:,E:E+680]=g*(1-t)+B[:,:680]*t
yaz(cv2.resize(O,(2200,1067),interpolation=cv2.INTER_AREA),'taban-d',80)
M=B[60:1500,640:1780];yaz(cv2.resize(M,(900,1137),interpolation=cv2.INTER_AREA),'taban-m',78);print('alt renk',M[-30:].mean((0,1)),'sol renk',O[:,:900].mean((0,1)))
# yer oranları
for ad,W,H,ox,oy in(('d',3300,1600,E,0),('m',1140,1440,-640,-60)):print(ad,'left %.3f top %.3f width %.3f height %.3f'%tuple(100*v for v in((OX+X0+ox)/W,(OY+Y0+oy)/H,(X1-X0)/W,(Y1-Y0)/H)))
