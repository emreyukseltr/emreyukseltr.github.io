import cv2,numpy as np,glob,os
from PIL import Image,ImageFilter
O='/home/user/emreyukseltr.github.io/media/incir/';os.makedirs('st/icu',exist_ok=True)
def ham(k):return cv2.imread(glob.glob('foto/ham/*'+k+'*')[0])
def gc(im,poly=None,ell=None,pay=.12,it=8,fg=.55,W=700):
    # poly/ell: tam ölçek
    p=np.array(poly,np.float32) if poly is not None else None
    if ell is not None:
        (cx,cy,rx,ry,a)=ell;t=np.linspace(0,2*np.pi,60);c,s=np.cos(np.radians(a)),np.sin(np.radians(a))
        p=np.stack([cx+rx*np.cos(t)*c-ry*np.sin(t)*s,cy+rx*np.cos(t)*s+ry*np.sin(t)*c],1).astype(np.float32)
    x0,y0=p.min(0);x1,y1=p.max(0);m=max(x1-x0,y1-y0)*pay
    X0,Y0,X1,Y1=[int(v) for v in(max(0,x0-m),max(0,y0-m),min(im.shape[1],x1+m),min(im.shape[0],y1+m))]
    c=im[Y0:Y1,X0:X1];k=W/max(c.shape[:2]);c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    q=(p-[X0,Y0])*k;M=np.full(c.shape[:2],cv2.GC_BGD,np.uint8);ce=q.mean(0)
    cv2.fillPoly(M,[((q-ce)*1.05+ce).astype(int)],cv2.GC_PR_BGD);cv2.fillPoly(M,[((q-ce)*.97+ce).astype(int)],cv2.GC_PR_FGD);cv2.fillPoly(M,[((q-ce)*fg+ce).astype(int)],cv2.GC_FGD)
    b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(c,M,None,b,f,it,cv2.GC_INIT_WITH_MASK)
    a=((M==1)|(M==3)).astype(np.uint8)*255
    a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((9,9),np.uint8));a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))
    n,l,s,_=cv2.connectedComponentsWithStats(a);a=(l==1+np.argmax(s[1:,4])).astype(np.uint8)*255
    a=cv2.erode(a,np.ones((3,3),np.uint8),iterations=2);a=cv2.GaussianBlur(a,(0,0),1.6)
    y,x=np.where(a>20);r=np.dstack([c[:,:,::-1],a])[y.min():y.max()+1,x.min():x.max()+1]
    return Image.fromarray(r)
S=3156/1300
K=cv2.imread('st/ic/kume.jpg');I={}
E=lambda cx,cy,rx,ry,a=0:dict(ell=(cx*S,cy*S,rx*S,ry*S,a))
I['f1']=gc(K,**E(342,308,125,121),fg=.93);I['f2']=gc(K,**E(1028,516,102,100),fg=.8)
I['f3']=gc(K,**E(800,648,117,112),fg=.93);I['f4']=gc(K,**E(612,746,110,118),fg=.93)
C=ham('bcd9f82d');s=C.shape[1]/1000
E=lambda cx,cy,rx,ry,a=0:dict(ell=(cx*s,cy*s,rx*s,ry*s,a),W=600)
I['c1']=gc(C,**E(757,80,64,68));I['c2']=gc(C,**E(828,153,68,42,-35))
I['b1']=gc(C,**E(771,341,33,62));I['b2']=gc(C,**E(862,328,59,34,10));I['b3']=gc(C,**E(766,447,38,54,-30));I['b4']=gc(C,**E(842,421,37,62,-8))
T=ham('a52e16c3');h,w=T.shape[:2];x0,y0=w//8,h//5;s=(w*7//8-w//8)/700
E=lambda cx,cy,rx,ry,a=0:dict(ell=(x0+cx*s,y0+(cy-690)*s,rx*s,ry*s,a))
I['e1']=gc(T,**E(471,968,60,62),fg=.93);I['e2']=gc(T,**E(338,952,59,53),fg=.93);I['e3']=gc(T,**E(217,958,61,57),fg=.93)
R=ham('8d6123d4');q=R.shape[1]/360;I['j']=gc(R,ell=(272*q,164*q,63*q,61*q,0),fg=.95);cv2.imwrite('st/icu/recel.jpg',R[:R.shape[0]//2])
for k,v in I.items():v.save('st/icu/'+k+'.png')
o=Image.new('RGB',(1750,800),(90,35,72));x=y=0
for k,v in I.items():
    v=v.copy();v.thumbnail((250,250))
    if x+250>1750:x=0;y+=260
    o.paste(v,(x,y),v);x+=250
r=Image.open('st/icu/recel.jpg');r.thumbnail((360,300));o.paste(r,(1380,500));o.save('st/k18.png')
