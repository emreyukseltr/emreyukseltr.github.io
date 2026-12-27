# pis.py foto.png önek : kesit yüzünü iç sıcaklığa göre yeniden renklendirir (ısı kabuktan içe azalır)
import sys;sys.path.insert(0,'/tmp/ey/zk')
import zk,numpy as np,cv2
from PIL import Image
F,O=sys.argv[1:3];im=Image.open(F).convert('RGB');W,H=im.size;s=W/896
NOK=dict(sol=([(.33,.55),(.22,.62),(.42,.6),(.34,.72)],[(.3,.2),(.13,.4),(.3,.85),(.55,.55)],(.11,.32,.54,.79)),sag=([(.7,.55),(.6,.6),(.8,.6),(.7,.72)],[(.7,.22),(.9,.5),(.7,.86),(.4,.55)],(.52,.32,.91,.8)))
M=np.zeros((H,W),'f4');DK=np.zeros((H,W),'f4')
for ad,(a,b,k) in NOK.items():
    m=np.asarray(zk.maske(im,a,b,kutu=k),'f4')/255;m=(m>.5).astype('u1');n,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(st[1:,4])).astype('u1')
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),'u1'));d=cv2.distanceTransform(m,cv2.DIST_L2,5)/s;DK=np.maximum(DK,d*m);M=np.maximum(M,m)
Image.fromarray((M*255).astype('u1')).save(O+'maske.png')
I=np.asarray(im,'f4')/255;L=I**2.2
al=np.clip(DK/5,0,1);al=al*al*(3-2*al);al=cv2.GaussianBlur(al,(0,0),1.2*s)*(M>0)
Y=L@np.array([.2126,.7152,.0722],'f4');sg=26*s;w=M;yb=cv2.GaussianBlur(Y*w,(0,0),sg)/np.maximum(cv2.GaussianBlur(w,(0,0),sg),1e-3);det=Y/np.maximum(yb,1e-3)
ort=(Y*w).sum()/w.sum();gol=np.clip(yb/ort,.55,1.6)**.55   # fotoğrafın kendi ışık dağılımı
# parlak noktalar (su, tuz) beyaza yakın kalsın
par=np.clip((det-1.55)/1.2,0,1)
T=np.array([38,46,50,54,58,62,66,70,75,95],'f4')
R=np.array([[104,20,34],[130,28,42],[148,40,50],[166,62,67],[183,92,90],[192,120,110],[182,130,112],[164,126,104],[146,116,93],[124,95,74]],'f4')/255
R=R**2.2
def renk(t):return np.stack([np.interp(t,T,R[:,i]) for i in range(3)],-1).astype('f4')
gur=cv2.GaussianBlur(np.random.default_rng(3).normal(size=(H,W)).astype('f4'),(0,0),14*s);gur/=gur.std()
r_=max(3,int(12*s)|1);BN=np.clip(cv2.dilate(M,np.ones((r_,r_),'u1'))-al,0,1)*np.clip((I[...,0]-I[...,1]-.2)/.12,0,1)*np.clip((I[...,2]-I[...,1]+.0)/.04,0,1);BN=cv2.GaussianBlur(BN,(0,0),1.0*s)
def yap(tc):
    # rare: ince bant; iyi pişmiş: bant içe yayılır
    lam=5.5+(tc-46)*.55;d=np.maximum(DK-3,0)*(1+.1*gur);t=tc+(92-tc)*np.exp(-(d/lam)**1.15)
    c=renk(t)*(det**(1.0-.12*(tc-46)/26))[...,None]*gol[...,None]
    c=c*(1-par[...,None]*.7)+L*par[...,None]*.7*np.array([1,.93,.9])
    o=L*(1-al[...,None])+c*al[...,None];o=o*(1-BN[...,None])+(renk(np.full((H,W),tc+6,'f4'))*np.clip(Y/.16,0,2.2)[...,None])*BN[...,None];return Image.fromarray((np.clip(o,0,1)**(1/2.2)*255+.5).astype('u1'))
if __name__=='__main__':
    for t in [int(x) for x in sys.argv[3].split(',')]:yap(t).resize((1500,857),3).save(f'{O}{t}.webp',quality=80,method=6)
