import cv2,numpy as np
from PIL import Image
O='/tmp/ey/arc/wt/onizleme/arcadian/'
im=Image.open('b/signature-mocktail.png').convert('RGB').resize((1600,1600),Image.LANCZOS);d=np.load('is/kase-d.npy')
c=Image.open('k/c-kase.png');print(c.size,c.getbbox())
import cv2 as _c
s_=im.resize((1200,1200),Image.LANCZOS);t=np.asarray(c.convert('RGBA')).astype('f4');best=None
for w in range(600,740,5):
    q=_c.resize(t,(w,round(w*t.shape[0]/t.shape[1])),interpolation=_c.INTER_AREA);m=(q[...,3:]>128).astype('f4').repeat(3,2);r_=_c.matchTemplate(np.asarray(s_).astype('f4'),q[...,:3].copy(),_c.TM_CCORR_NORMED,mask=m);_,v,_,l=_c.minMaxLoc(r_)
    if best is None or v>best[0]:best=(v,w,l,q)
print(best[:3]);A=np.zeros((1200,1200),'f4');q=best[3];x_,y_=best[2];A[y_:y_+q.shape[0],x_:x_+q.shape[1]]=q[...,3]/255;A=_c.resize(A,(1600,1600))
P=(np.asarray(im).astype('f4')/255)**2.2
yy,xx=np.mgrid[0:1600,0:1600].astype('f4')/1600
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
L=(P@np.array([.21,.72,.07],'f4'))[...,None]
on=sm(.30,.52,d);masa=np.clip(on-A,0,1)*sm(.60,.64,yy) # kâse dışı ön plan
asl=np.exp(-(((xx-.485)/.17)**2+((yy-.25)/.21)**2)**1.5)[...,None]
duv=(P*.35+L*.65)**1.75*np.array([1.22,.72,.34])*(.012+.42*asl)
r=np.hypot((xx-.465)/.36,(yy-.62)/.30);isik=np.exp(-r**2*1.05)[...,None]
kase=P**1.14*np.array([1.05,.93,.82])*(.10+1.0*isik)
ma=(L**1.25)*np.array([1.1,.80,.55])*(.05+.42*np.exp(-(((xx-.46)/.26)**2+((yy-.86)/.13)**2))[...,None])
o=duv*(1-on[...,None])+(kase*A[...,None]+ma*np.clip(on-A,0,1)[...,None])*1
# alt kenar karanlığa
o*=(1-.75*sm(.90,1.0,yy))[...,None];g=np.clip(o,0,1)**(1/2.2)
Image.fromarray((g*255+.5).astype('u1')).save('is/kase1.png')
I=Image.fromarray((g*255+.5).astype('u1'));I.crop((0,60,1600,1560)).resize((1400,1312),Image.LANCZOS).save(O+'kase.webp',quality=74,method=6);I.crop((260,0,1250,1600)).resize((860,1390),Image.LANCZOS).save(O+'kase-m.webp',quality=70,method=6)
