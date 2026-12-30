import sys;sys.path.insert(0,'/home/user/emreyukseltr.github.io/araclar/fabrika')
import zk,cv2,numpy as np
from PIL import Image
O='/tmp/ey/arc/wt/onizleme/arcadian/'
im=Image.open('b/lounge-richmond-hill.png').convert('RGB');W,H=im.size
d=np.asarray(zk.derin(im.resize((1200,800),Image.LANCZOS))).astype('f4')/255
# (x,y,yarıçap,güç,an): an 0..1 yanma sırası; koordinatlar 2352x1568 ölçüsünde
L=[(637,440,120,1,.16),(683,550,80,.7,.18),(931,460,120,1,.26),(945,570,80,.7,.28),(525,595,90,.6,.20),(1020,625,80,.6,.30),(1130,505,110,.9,.36),(1304,530,110,.9,.44),(1572,440,140,1,.53),(1725,505,100,.8,.58),(1818,550,100,.8,.62),(2037,250,260,1.4,.72),(2100,440,160,1,.78),(1000,70,200,.6,.50),
 (262,845,90,.8,.40),(549,885,90,.8,.46),(972,935,100,.9,.56),(1013,1185,170,1.2,.86),(1505,985,110,.9,.70),(1562,835,80,.7,.60),(1150,818,80,.7,.50),(1371,795,80,.7,.54),(1030,778,70,.6,.44),(784,797,70,.6,.36),(1694,803,70,.6,.66)]
w,h=800,533;yy,xx=np.mgrid[0:h,0:w].astype('f4');s=w/2352
a=np.full((h,w),1e-5,'f4');t=a*.92
for x,y,r,g,z in L:
    q=((xx-x*s)**2+(yy-y*s)**2)/(r*s)**2;k=g/(1+q)**1.6*(1 if g else 0);k=k**1.5;a+=k;t+=k*z
T=t/a
P=np.asarray(im.resize((w,h),Image.LANCZOS)).astype('f4')/255;Y=P@np.array([.3,.59,.11],'f4')
# ışık kaynağının kendisi: çok parlak ve lambaya yakın pikseller
yak=np.zeros((h,w),'f4')
for x,y,r,g,z in L:yak=np.maximum(yak,np.exp(-(((xx-x*s)**2+(yy-y*s)**2)/(r*1.1*s)**2)**2))
E=np.clip((Y-.42)/.35,0,1)*yak;E=cv2.GaussianBlur(E,(0,0),1.2)
D=cv2.resize(d,(w,h));M=np.dstack([D,T,E]);
def yaz(ad,k,en,mw):
    x0,y0,x1,y1=k;c=im.crop((round(x0*W),round(y0*H),round(x1*W),round(y1*H)));c=c.resize((en,round(en*c.height/c.width)),Image.LANCZOS);c.save(O+f'salon-{ad}.webp',quality=70,method=6)
    m=M[round(y0*h):round(y1*h),round(x0*w):round(x1*w)];m=cv2.resize(m,(mw,round(mw*c.height/c.width)),interpolation=cv2.INTER_CUBIC);Image.fromarray((np.clip(m,0,1)*255+.5).astype('u1')).save(O+f'isik-{ad}.webp',quality=88,method=6);print(ad,c.size,m.shape)
yaz('d',(0,0,1,1),2000,640);yaz('m',(.135,0,.625,1),1000,420)
o=Image.fromarray(np.hstack([(np.clip(M[...,i],0,1)*255).astype('u1') for i in range(3)]));o.save('is/hr.jpg')
