"""burger_kes.py maskelerinden eksiksiz katmanlar: gizli kalan köfte üstü, domates ve ekmekteki yaprak izi tamamlanır; kenar rengi temizlenir."""
import os,sys,json,numpy as np,cv2
from PIL import Image
R='/home/user/emreyukseltr.github.io/media/burger/';os.makedirs(R,exist_ok=True)
im=np.asarray(Image.open('/tmp/ey/brg/b0.png').convert('RGB').resize((1850,1700),Image.LANCZOS),'f4');M=dict(np.load('/tmp/ey/brg/mask.npz'));H,W=im.shape[:2];X,Y=np.meshgrid(np.arange(W),np.arange(H));k=1.25   # 1480'lik koordinat -> 1850
def dolgu(m):
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);o=np.zeros_like(m);cv2.drawContours(o,c,-1,1,-1);return o
def egri(P):
    P=np.array(P,'f4')*k;x=np.arange(W);from numpy import interp;y=interp(x,P[:,0],P[:,1]);return cv2.GaussianBlur(y.astype('f4')[None],(0,0),22)[0]
rg=np.random.default_rng(5)
def gur(s):n=rg.normal(0,1,(H,W)).astype('f4');n=cv2.GaussianBlur(n,(0,0),s);return n/n.std()
L={}
# üst ekmek: yaprağın kapattığı alt kenar
u=dolgu(M['ust']);al=egri([(270,540),(420,566),(700,572),(900,572),(1080,596),(1220,632),(1310,644)]);tam=((Y<al)&(Y>al-110)&(X>300*k)&(X<1290*k)).astype('u1');yeni=dolgu(np.maximum(u,cv2.morphologyEx(np.maximum(u,tam),cv2.MORPH_OPEN,np.ones((15,15),'u1'))))
yap=np.maximum(cv2.dilate(M['yes'],np.ones((13,13),'u1')),((yeni>0)&(u==0)).astype('u1'))&yeni
kucuk=cv2.resize(im.astype('u1'),(W//4,H//4),interpolation=cv2.INTER_AREA);km=cv2.dilate(cv2.resize(yap,(W//4,H//4),interpolation=cv2.INTER_NEAREST),np.ones((3,3),'u1'));dis=cv2.erode(cv2.resize(u,(W//4,H//4),interpolation=cv2.INTER_NEAREST),np.ones((3,3),'u1'));km=((km>0)|(dis==0)).astype('u1')
f=cv2.resize(cv2.inpaint(kucuk,km,9,cv2.INPAINT_TELEA),(W,H),interpolation=cv2.INTER_CUBIC).astype('f4');kn=cv2.GaussianBlur(yap.astype('f4'),(0,0),4)[...,None];ue=im*(1-kn)+(f+gur(1.6)[...,None]*4+gur(6)[...,None]*4+gur(18)[...,None]*4)*kn
gl=np.clip((Y-(al-46))/60,0,1)[...,None];ue=ue*(1-.45*gl*kn);lu=ue.mean(2,keepdims=True);mor=np.clip((ue[...,2:3]-ue[...,1:2]+6)/30,0,1);ue=ue*(1-mor)+(lu*np.array([1.2,.98,.82]))*mor;L['ust']=(ue,yeni)
# yeşillik: ekmeğin üstündeki kırıntı atılır
y=M['yes'].copy();y[(Y<590*k)&(X>1040*k)&(X<1120*k)]=0;y[(Y<548*k)&(X>420*k)&(X<540*k)]=0;y[(Y<600*k)&(X>1060*k)&(X<1110*k)]=0;L['yes']=(im,y)
# domates: görünen dilim, yaprakların altında tam dilime tamamlanır
ust_=egri([(225,628),(330,612),(640,606),(1000,628),(1200,650),(1300,672)]);alt_=egri([(225,672),(330,664),(620,694),(720,718),(900,757),(1080,777),(1200,772),(1290,742)])
d=((Y>ust_)&(Y<alt_)&(X>228*k)&(X<1294*k)).astype('u1');d=cv2.morphologyEx(d,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)));d=np.maximum(d,M['dom'])
g=cv2.erode(M['dom'],np.ones((9,9),'u1'));g[X>1215*k]=0;g[X<330*k]=0;w=g.astype('f4');s=34;n=cv2.GaussianBlur(im*w[...,None],(0,0),s);dn=cv2.GaussianBlur(w,(0,0),s)[...,None];genel=(im*w[...,None]).sum((0,1))/w.sum();rn=(n+genel*.004)/(dn+.004)
v=np.clip((Y-ust_)/(alt_-ust_+1e-3),0,1)[...,None];rn=rn*np.array([1.5,1.32,1.2])*(1.12-.3*v)+np.exp(-((v-.22)/.09)**2)*26*np.array([1,.55,.5]);rn+=gur(9)[...,None]*7+gur(2.4)[...,None]*5+gur(1.1)[...,None]*3
kn=cv2.GaussianBlur(((d>0)&(g==0)).astype('f4'),(0,0),3)[...,None];dt=im*np.array([1.34,1.16,1.1]);L['dom']=(dt*(1-kn)+rn*kn,d)
L['yum']=(im,dolgu(M['yum']))
# köfte: yumurtanın altındaki üst yüz, alttaki dokunun yansımasıyla
q=dolgu(M['kof']);tp=egri([(175,900),(215,835),(300,795),(420,780),(700,770),(1000,776),(1200,790),(1300,815),(1345,850)]);ke=im.copy();mk=q.copy()
for x in range(W):
    c=np.flatnonzero(q[:,x])
    if len(c)<20:continue
    a,b=c[0],c[-1];t=int(tp[x])
    if a<=t:continue
    bas=a+7;kal=max(18,min(b-bas-10,150));yy=np.arange(t,bas);z=(bas-1-yy)%(2*kal);z=np.where(z<kal,z,2*kal-1-z);ke[yy,x]=im[bas+z,x];mk[t:a+1,x]=1
f=cv2.GaussianBlur(ke,(9,3),0);nw=((mk>0)&(cv2.erode(q,np.ones((15,15),'u1'))==0)&(Y<990*k)).astype('f4');kn=cv2.GaussianBlur(nw,(0,0),3)[...,None]*.35;ke=ke*(1-kn)+f*kn
h=np.clip((Y-tp)/(80*k),0,1)[...,None];ust=((mk>0)&(q==0)).astype('f4');ust=cv2.GaussianBlur(ust,(0,0),8)[...,None];ke=ke*(1+.16*(1-h)*ust)+gur(7)[...,None]*6*ust
L['kof']=(ke,mk);L['alt']=(im,dolgu(M['alt']))
# ikinci fotoğraftan: turşu, soğan, peynir (ışığı ilk fotoğrafa yaklaştırılır)
i2=np.asarray(Image.open('/tmp/ey/brg/c0.png').convert('RGB').resize((1875,1328),Image.LANCZOS),'f4');M2=dict(np.load('/tmp/ey/brg/mask2.npz'));Y2,X2=np.mgrid[:1328,:1875]
kap=lambda m,n:cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)));ac=lambda m,n:cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)))
def buyuk(m,n):
    c,l,s_,_=cv2.connectedComponentsWithStats(m);return np.isin(l,[i for i in range(1,c) if s_[i,4]>n]).astype('u1')
t=M2['tur'].copy();t[(M2['sog']>0)]=0;t=buyuk(ac(dolgu(kap(t,15)),9),3000);t[M2['sog']>0]=0
so=buyuk(ac(kap(M2['sog'],9),7),2500);pe=M2['ped'].copy();pe[(X2>1455)]=0;pe[(X2<330)&(Y2<620)]=0;pe=buyuk(ac(kap(pe,21),21),20000)
def yumusak(m,s_):return (cv2.GaussianBlur(m.astype('f4'),(0,0),s_)>.5).astype('u1')
L['tur']=(i2*np.array([.98,1.1,1.02]),yumusak(t,2.5));L['sog']=(i2*np.array([1.0,1.06,1.16]),yumusak(so,2));g2=i2.mean(2,keepdims=True);L['ped']=((g2*np.array([1.17,.93,.36])+i2*np.array([.12,.02,0])),yumusak(pe,5))
# dışa aktar
S0=.62;J={};EK={'tur':1.02,'sog':.98,'ped':1.06}
for a,(c,m) in L.items():
    S=S0*EK.get(a,1)
    m=cv2.morphologyEx(m.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5),'u1'));ic=cv2.erode(m,np.ones((7,7),'u1')).astype('f4');n=cv2.blur(c*ic[...,None],(25,25));dd=cv2.blur(ic,(25,25))[...,None];kr=np.where(dd>.01,n/np.maximum(dd,1e-3),c);al=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),'u1')).astype('f4'),(0,0),1.3)
    kg=cv2.GaussianBlur(ic,(0,0),2.2)[...,None];c=c*kg+kr*(1-kg);o=np.dstack([c,al*255]).clip(0,255).astype('u1');ys,xs=np.where(al>.02);x0,x1,y0,y1=int(xs.min()),int(xs.max())+1,int(ys.min()),int(ys.max())+1
    q_=Image.fromarray(o[y0:y1,x0:x1],'RGBA');q_=q_.resize((round(q_.width*S),round(q_.height*S)),Image.LANCZOS);q_.save(R+a+'.webp',quality=82,alpha_quality=88,method=6);J[a]=[round(v*S,1) for v in(x0,y0,x1-x0,y1-y0)];print(a,q_.size,os.path.getsize(R+a+'.webp')//1024,'KB',J[a])
json.dump(J,open('/tmp/ey/brg/kat.json','w'))
t=Image.new('RGB',(1147,1900),(158,210,238));y=60
for a in('ust','yes','sog','dom','tur','yum','ped','kof','alt'):
    q_=Image.open(R+a+'.webp');t.paste(q_,((1147-q_.width)//2,y),q_);y+=q_.height+8
t.save('/tmp/ey/brg/dag.jpg',quality=90)
