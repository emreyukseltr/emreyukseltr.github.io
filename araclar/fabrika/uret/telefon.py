"""telefon-tamiri: 050e6a50 fotoğrafındaki telefonun yüzü düzleştirilir (ic.webp), 7fc4551a'daki kırık cam ayrı saydam katman olur (kirik.webp), masa örtüsünün dokusu (altlik.webp) gerçek yüzeyden alınır"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
O=foto.R+'media/telefon-tamiri/';os.makedirs(O,exist_ok=True);G='/tmp/ey/fab/g/'
W,H=860,1862
A=np.asarray(foto.ac('050e6a50').convert('RGB'));k=2560/1500;of=np.array([800,642.6])
dis=(np.array([[70.8,263.9],[552.5,60.5],[1389.5,725.2],[859.8,990.1]])*k+of).astype('f4');M1=cv2.getPerspectiveTransform(dis,np.array([[60,60],[960,60],[960,1900],[60,1900]],'f4'))
q=np.array([[64,90],[921,62],[965,1846],[114,1880]],'f4');M2=cv2.getPerspectiveTransform(q,np.array([[0,0],[W,0],[W,H],[0,H]],'f4'))
ic=cv2.warpPerspective(A,M2@M1,(W,H),flags=cv2.INTER_CUBIC).astype('f4')/255
# parlaklığı aç, siyahı koru, keskinleştir
l=ic.mean(2,keepdims=True);ic=np.clip(ic*1.28,0,1)**.86;b=cv2.GaussianBlur(ic,(0,0),1.6);ic=np.clip(ic+.55*(ic-b),0,1)
im=Image.fromarray((ic*255).astype('u1'));im.save(O+'ic.webp',quality=80,method=6);im.save(G+'t3.png')
# kırık cam
C=np.asarray(foto.ac('7fc4551a').convert('RGB'));s=5538/1036.0;p=np.array([[1187-882+9,209],[1680-882-7,243],[1595-882-7,458],[1031-882+10,383]],'f4')*s
# telefon yatık: sol kenar (home tuşu) alta gelir
p2=np.array([p[1],p[2],p[3],p[0]],'f4');Mc=cv2.getPerspectiveTransform(p2,np.array([[0,0],[W,0],[W,H],[0,H]],'f4'));c=cv2.warpPerspective(C,Mc,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
Image.fromarray(c).save(G+'t4.png')
g=c.astype('f4').mean(2);taban=cv2.medianBlur(cv2.resize(g,(W//4,H//4)).astype('u1'),41);taban=cv2.resize(cv2.GaussianBlur(taban,(0,0),9),(W,H)).astype('f4')
a=np.clip((g-taban-7)/120,0,1)**.8;y=np.dstack([np.full((H,W,3),255,'f4'),a*255]).astype('u1');K=Image.fromarray(y,'RGBA');K.save(O+'kirik.webp',quality=70,method=6,alpha_quality=72)
z=Image.new('RGBA',(W,H),(14,17,22,255));z.alpha_composite(K);z.convert('RGB').save(G+'t5.png')
# yüzey dokusu: dikişsiz 320 px
t=A[60:760,120:820].astype('f4').mean(2);t=t-cv2.GaussianBlur(t,(0,0),3.2);n=320;t=t[:n+80,:n+80]
r=np.linspace(0,1,80)[None,:];t[:,:80]=t[:,:80]*r+t[:,n:n+80]*(1-r);t[:80]=t[:80]*r.T+t[n:n+80]*(1-r.T);t=t[:n,:n];v=np.clip(t/16,-1,1)
y=np.zeros((n,n,4),'u1');y[...,:3]=np.where(v[...,None]>0,255,0);y[...,3]=(np.abs(v)*62).astype('u1');Image.fromarray(y,'RGBA').save(O+'altlik.webp',quality=60,method=6,alpha_quality=60)
print({f:os.path.getsize(O+f)//1024 for f in os.listdir(O)})
