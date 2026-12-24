# vana.py çekimlerinden sayfa dosyaları: python3 vana_kare.py <çekim klasörü> <media/tesisatci>
import sys,numpy as np,cv2
from PIL import Image
G,C=sys.argv[1:3];W,H=2108,2066;MIL=(.59478,.48358)
rd=lambda f:cv2.cvtColor(cv2.imread(f'{G}/{f}.png',-1)[...,:3],cv2.COLOR_BGR2RGB).astype(np.float32)/65535
def yaz(a,ad,q,**k):Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f'{C}/{ad}.webp',quality=q,method=6,**k)
t=rd('t');lk=np.zeros((H,W),np.uint8)
for x0,y0,x1,y1 in((1822,1030,1852,1064),(1942,1240,1970,1296)):lk[y0:y1,x0:x1]=1 # kararan iki akıntı izi
t=np.where(lk[...,None]>0,cv2.inpaint((np.clip(t,0,1)*255).astype(np.uint8),lk,5,cv2.INPAINT_TELEA).astype(np.float32)/255,t);yaz(t,'sahne-d',84);yaz(cv2.resize(t,(1400,1372),interpolation=cv2.INTER_AREA),'sahne-m',80)
# kol: her açı kendi ekseninde yatırılır, 16 şerit alt alta
SW,SH=580,140;AX,AY=.36,.43;yy,xx=np.mgrid[0:SH,0:SW].astype(np.float32);qx=(xx+.5)/SW*13.2-11.3;qy=(yy+.5)/SH*3.2-1.6;S=[]
for i in range(16):
    k,m=rd(f'k{i}'),rd(f'm{i}')[...,0];h,w=m.shape;kal=(cv2.dilate(m,np.ones((5,5)))>.002).astype(np.uint8)
    bg=cv2.inpaint((np.clip(k,0,1)*255).astype(np.uint8),kal,3,cv2.INPAINT_TELEA).astype(np.float32)/255
    p=np.clip(k-bg*(1-m[...,None]),0,1)*(m[...,None]>.004)
    a=np.radians(i*6);s,c=np.sin(a),np.cos(a);cx=qx*c+qy*s;cy=-qx*s+qy*c
    X=((MIL[0]+cx/50)-AX)*W-.5;Y=((MIL[1]+cy/49)-AY)*H-.5
    M=cv2.remap(m,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderValue=0);P=cv2.remap(p,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderValue=0)
    M=np.clip(M,0,1);r=np.where(M[...,None]>.02,P/np.maximum(M[...,None],.02),0);bos=(M<.35).astype(np.uint8)
    r=cv2.inpaint((np.clip(r,0,1)*255).astype(np.uint8),bos,2,cv2.INPAINT_TELEA).astype(np.float32)/255 if bos.any() else r
    S.append(np.dstack([r,M]))
yaz(np.vstack(S),'kol',86,alpha_quality=92)
# gölge oranı: 4x4
tg=rd('tg');L=[]
for i in range(16):
    g,n=rd(f'g{i}'),rd(f'n{i}')[...,0];b=lambda x:cv2.GaussianBlur(x,(0,0),1.1);r=np.clip((b(g)+.012)/(b(tg)+.012),0,1.5);kal=(cv2.dilate(n,np.ones((9,9)))>.002).astype(np.uint8)
    r=cv2.inpaint((r/1.5*255).astype(np.uint8),kal,5,cv2.INPAINT_TELEA).astype(np.float32)/255;L.append(cv2.resize(r,(300,304),interpolation=cv2.INTER_AREA))
yaz(np.vstack([np.hstack(L[j:j+4]) for j in range(0,16,4)]),'golge',82)
