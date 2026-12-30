import sys;sys.path.insert(0,'/home/user/emreyukseltr.github.io/araclar/fabrika')
import zk,cv2,numpy as np
from PIL import Image
O='/tmp/ey/arc/wt/onizleme/arcadian/'
im=Image.open('b/signature-mocktail.png').convert('RGB').resize((1600,1600),Image.LANCZOS)
d=np.asarray(zk.derin(im.resize((800,800)))).astype('f4')/255;d=cv2.resize(d,(1600,1600))
np.save('is/kase-d.npy',d);P=(np.asarray(im).astype('f4')/255)**2.2
yy,xx=np.mgrid[0:1600,0:1600].astype('f4')/1600
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
on=sm(.30,.52,d) # ön plan
# duvar: aslan karanlıkta, altın ışıkla
L=(P@np.array([.21,.72,.07],'f4'))[...,None]
asl=np.exp(-(((xx-.485)/.20)**2+((yy-.26)/.24)**2)**1.4)[...,None]
duv=(P*.55+L*.45)**1.55*np.array([1.15,.74,.42])*(.045+.34*asl)
# masa ve kâse
r=np.hypot((xx-.465)/.42,(yy-.63)/.34);isik=np.exp(-r**2*1.15)[...,None]
say=(xx<.0)[...,None]
one=P**1.12*np.array([1.06,.95,.86])*(.07+1.02*isik)
o=duv*(1-on[...,None])+one*on[...,None]
cv2.imwrite('is/kase0.png',(np.clip(o,0,1)**(1/2.2)*255)[...,::-1].astype('u1'))
Image.fromarray((np.hstack([d,on])*255).astype('u1')).resize((1600,800)).save('is/kase-d.jpg')
