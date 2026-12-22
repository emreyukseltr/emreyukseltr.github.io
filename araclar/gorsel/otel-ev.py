import cv2,numpy as np
d=cv2.imread('n/ev.png')[0:3800,500:5700]; k=1600/900
W,H=1600,int(658*k); d=cv2.resize(d,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
x0,x1,y0,y1=[int(v*k) for v in(10,880,40,656)]
G=[[(90,128,177,270),(139,181,177,270)],[(419,458,179,272),(466,506,179,272)],[(677,713,181,272),(722,763,181,272)],[(160,198,456,549)],[(461,499,456,548),(508,547,456,548)],[(639,679,455,546),(686,725,455,546)]]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);xx/=k;yy/=k
g=d.mean(2)
gece=np.power(d,1.25)*np.array([.60,.40,.29],np.float32)*.78   # BGR
gece*= (0.72+0.28*np.clip((yy-0)/300,0,1))[...,None]
isik=gece.copy(); hav=np.zeros((H,W),np.float32); cam=np.zeros((H,W),np.float32)
for i,w in enumerate(G):
    a=min(p[0] for p in w);b=max(p[1] for p in w);c=w[0][2];e=w[0][3];cx=(a+b)/2;cy=(c+e)/2
    dx=np.maximum(np.abs(xx-cx)-(b-a)/2,0);dy=np.maximum(np.abs(yy-cy)-(e-c)/2,0);r=np.hypot(dx,dy*np.where(yy>cy,.8,1.15))
    f=np.exp(-(r/26)**1.15); s=i%3;kx0=10+290*s;ky0,ky1=(150,405) if i<3 else (405,658)
    f*=np.clip((xx-kx0)/22,0,1)*np.clip((kx0+290-xx)/22,0,1)*np.clip((yy-ky0)/16,0,1)*np.clip((ky1-yy)/16,0,1)
    hav=np.maximum(hav,f)
    for p in w:
        m=((xx>p[0])&(xx<p[1])&(yy>p[2])&(yy<p[3])).astype(np.float32); cam=np.maximum(cam,m)
cam=cv2.GaussianBlur(cam,(0,0),1.1)[...,None]
warm=np.array([.36,.70,1.05],np.float32)
isik=gece+np.power(d,1.05)*warm*hav[...,None]*.95
# cam: kursun kafes koyu, tul perde acik
loc=cv2.GaussianBlur(g,(0,0),9);det=np.clip((g-loc)*3.2,-.55,.4);per=np.clip((g-.30)/.35,0,1)
yuk=1.02-.25*np.clip(((yy%275)-180)/95,0,1)
L=(.80+det+per*.25)[...,None]*yuk[...,None]
camr=np.clip(L*np.array([.42,.78,1.08],np.float32),0,1.1)
isik=isik*(1-cam)+camr*cam
bl=cv2.GaussianBlur(np.clip(isik-.55,0,1),(0,0),16);isik=isik+bl*.35*np.minimum(1,hav[...,None]*2)
for n,a in(('ev',gece),('ev-isik',isik)):
    o=np.clip(a[y0:y1,x0:x1]*255,0,255).astype(np.uint8);cv2.imwrite('c/otel/%s.png'%n,o);print(o.shape)
a=cv2.imread('c/otel/ev.png');b=cv2.imread('c/otel/ev-isik.png');cv2.imwrite('c/e.png',np.vstack([a,b])[::2,::2])
