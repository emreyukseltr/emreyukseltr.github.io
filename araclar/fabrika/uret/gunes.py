"""gunes-enerjisi: 9fb19348 evi -> yukarı doğru uzatılmış gök, maske: üst yarı R gök, G pencere ışığı, B pencere yansıması; alt yarı R yüzün baktığı yan (0 sol, .5 düz, 1 sağ)"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,numpy as np,cv2
from PIL import Image
O=foto.R+'media/gunes-enerjisi/';os.makedirs(O,exist_ok=True);W,H,E=2400,1350,700
A=np.asarray(foto.ac('9fb19348').convert('RGB').resize((W,H),Image.LANCZOS)).astype('f4')/255
r,g,b=A[...,0],A[...,1],A[...,2];lum=A@np.array([.3,.59,.11],'f4');y,x=np.mgrid[0:H,0:W].astype('f4')
s=np.clip((b-np.maximum(r,g*.93)-.045)/.09,0,1)*np.clip((b-.5)/.12,0,1)*(y<560)
bul=((x>2110)&(y>500)&(y<712)&(lum>.60)&(b>r-.03)&(b>g-.02)).astype('f4');s=np.maximum(s,cv2.GaussianBlur(cv2.morphologyEx(bul,cv2.MORPH_OPEN,np.ones((7,7))),(0,0),1))
n,lab,st,_=cv2.connectedComponentsWithStats((s>.4).astype('u1'));bil=np.zeros(n,bool);bil[1:]=st[1:,4]>1500;s=s*cv2.dilate(bil[lab].astype('u1'),np.ones((5,5)))
s=cv2.morphologyEx(s.astype('f4'),cv2.MORPH_CLOSE,np.ones((5,5)))
# gök yukarı uzar: üst 150 satıra düzlem oturt
Y,X=np.mgrid[0:150,0:W];K=np.stack([np.ones(X.size),X.ravel()/W,(X.ravel()/W)**2,Y.ravel()/150.],1);yy,xx=np.mgrid[-E:0,0:W];K2=np.stack([np.ones(xx.size),xx.ravel()/W,(xx.ravel()/W)**2,yy.ravel()/150.],1);ms=(s[:150]>.95).ravel()
UST=np.zeros((E,W,3),'f4')
for c in range(3):
    k,*_=np.linalg.lstsq(K[ms],A[:150,:,c].ravel()[ms],rcond=None);k[3]*=.4;UST[...,c]=(K2@k).reshape(E,W)
UST+=np.random.default_rng(3).normal(0,.006,(E,W,1));
A2=np.vstack([UST,A]);gec=np.clip(np.arange(60)/60,0,1)[:,None,None]
m0=(K2:=None)
for c in range(3):
    k,*_=np.linalg.lstsq(K[ms],A[:150,:,c].ravel()[ms],rcond=None);k[3]*=.4;t=(K[:60*W]@k).reshape(60,W);a=s[:60]*(1-gec[...,0]);A2[E:E+60,:,c]=A[:60,:,c]*(1-a)+t*a
# pencereler
P=np.zeros((H,W),'f4')
for q,k,cer in [([(1259,617),(1327,633),(1327,787),(1259,783)],1,1),([(1478,652),(1520,664),(1520,797),(1478,793)],1,1),([(1645,673),(1688,684),(1688,806),(1645,802)],1,1),([(1260,915),(1322,917),(1322,1086),(1260,1078)],.8,0),([(1651,917),(1689,918),(1689,1036),(1651,1034)],.8,0),([(1480,932),(1524,936),(1524,1062),(1480,1062)],.45,1)]:
    m=np.zeros((H,W),'u1');cv2.fillPoly(m,[np.array(q,'i4')],255,cv2.LINE_AA);m=m/255.
    if cer:m=m*(1-np.clip((lum-.5)/.12,0,1)*(r>b-.01))
    P=np.maximum(P,m*k)
P=cv2.GaussianBlur(P,(0,0),.8);YA=cv2.GaussianBlur(P,(0,0),34)*1.9+cv2.GaussianBlur(P,(0,0),110)*4.5
N=np.full((H,W),.5,'f4')
for q,v in(([(855,300),(1072,552),(1062,575),(1052,800),(900,790),(720,712),(700,600)],0.),([(1075,556),(1826,668),(1800,905),(1240,870),(1090,800)],.86),([(850,95),(925,95),(925,340),(862,300)],.1),([(925,95),(985,95),(985,330),(925,340)],.8),([(150,480),(700,680),(1200,870),(1240,1190),(0,1250),(0,560)],.38),([(1700,470),(2330,840),(2100,1010),(1880,900)],.62)):
    m=np.zeros((H,W),'u1');cv2.fillPoly(m,[np.array(q,'i4')],255,cv2.LINE_AA);m=cv2.GaussianBlur(m/255.,(0,0),1.2 if v in(0.,.86,.1,.8) else 60).astype('f4');N=N*(1-m)+v*m
M=np.dstack([s,P,np.clip(YA,0,1)]);M=np.vstack([np.dstack([np.ones((E,W)),np.zeros((E,W)),np.zeros((E,W))]).astype('f4'),M])
im=Image.fromarray(np.clip(A2*255,0,255).astype('u1'));mk=Image.fromarray(np.clip(M*255,0,255).astype('u1'));T=H+E;N=np.vstack([np.full((E,W),.5,'f4'),N]);nk=Image.fromarray(np.clip(np.dstack([N]*3)*255,0,255).astype('u1'))
for ad,(x0,x1),y0,wd in(('',(0,W),280,2000),('-m',(800,1900),0,960)):
    h=round((T-y0)*wd/(x1-x0));im.crop((x0,y0,x1,T)).resize((wd,h),Image.LANCZOS).save(O+'ev%s.webp'%ad,quality=60 if ad else 66,method=6);mw,mh=wd*5//8,h*5//8;o=Image.new('RGB',(mw,mh*2));[o.paste(k.crop((x0,y0,x1,T)).resize((mw,mh),Image.LANCZOS),(0,j*mh)) for j,k in((0,mk),(1,nk))];print(ad,wd,h);o.save(O+'maske%s.webp'%ad,quality=72,method=6)
im.resize((1200,1025)).save('/tmp/ey/fab/g/c1.jpg',quality=88);nk.resize((1200,1025)).save('/tmp/ey/fab/g/c2.jpg',quality=88);print({f:os.path.getsize(O+f)//1024 for f in os.listdir(O)},T)
