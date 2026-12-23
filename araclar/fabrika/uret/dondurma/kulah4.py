import cv2,numpy as np
from PIL import Image
G='/tmp/ey/don/';k=np.asarray(Image.open(G+'kulah-b.png').convert('RGB')).astype(np.float32);h,w=k.shape[:2];q=w/667.;bi=np.load(G+'bi.npy');el=np.load(G+'el.npy');pa=np.load(G+'pa.npy')
L=lambda y:(128+(y/q-152)*.107)*q;R=lambda y:(334-(y/q-210)*.22)*q
yy,xx=np.mgrid[0:h,0:w].astype(np.float32);u=(xx-L(yy))/(R(yy)-L(yy))
# ahududunun alt sınırı (elle), altında kalan şekerli kenar aşağıdaki kendi dokusundan
S=np.array([(100,150),(128,153),(150,160),(180,166),(205,183),(240,193),(262,197),(285,210),(300,215),(335,216),(360,216)],np.float32)*q
sn=np.interp(xx[0],S[:,0],S[:,1])[None,:]+4*q;alt=np.interp(u,[0,.5,1],[272*q,274*q,257*q]);kay=np.maximum(20*q,np.minimum(62*q,alt-sn-6*q))
ys=yy+kay*np.ceil(np.clip((sn+2-yy)/kay,0,9));sr=cv2.remap(k,(L(ys)+u*(R(ys)-L(ys))).astype(np.float32),ys.astype(np.float32),cv2.INTER_LANCZOS4)
t=np.clip((yy-sn)/(3*q)+.5,0,1)[...,None];d=k*t+sr*(1-t)
rim=(146+10*np.sqrt(np.clip(1-(2*u-1)**2,0,1)))*q-8*q
kn=np.clip((u*(R(yy)-L(yy)))/1.6,0,1)*np.clip(((1-u)*(R(yy)-L(yy)))/1.6,0,1)*np.clip((yy-rim)/2,0,1)
A=np.where(yy<sn+6*q,kn*(yy<262*q),np.clip((bi-.3)/.5,0,1)*((u>-.06)&(u<1.06)));A=np.maximum(A,np.clip((np.maximum(el,pa)-.35)/.4,0,1)*(yy>240*q))
A=cv2.morphologyEx(A.astype(np.float32),cv2.MORPH_CLOSE,np.ones((5,5)));b=(A>.5).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(b);A*=(cv2.dilate((l==1+np.argmax(st[1:,4])).astype(np.uint8),None,iterations=3)>0)
A=np.clip((cv2.GaussianBlur(A,(0,0),1.3)-.42)/.5,0,1);ic=(cv2.erode((A>.9).astype(np.uint8),None,iterations=3)>0).astype(np.float32);wt=cv2.GaussianBlur(ic,(0,0),4)[...,None];yay=cv2.GaussianBlur(d*ic[...,None],(0,0),4)/np.maximum(wt,1e-3);d=np.where(ic[...,None]>0,d,yay)
# üstteki topun gölgesi
d*=(1-.38*np.clip(1-(yy-rim)/(40*q),0,1)**1.6*(u>-.1)*(u<1.1))[...,None]
x0,x1,y0,y1=int(98*q),int(655*q),int(138*q),int(486*q);o=np.dstack([d.clip(0,255),A*255]).astype(np.uint8)[y0:y1,x0:x1];Image.fromarray(o).save(G+'t-kulah.png');print(o.shape, 'eksen üst x', ((L(152*q)+R(152*q))/2-x0),'genişlik',R(152*q)-L(152*q),'rim y',(146*q-y0))
