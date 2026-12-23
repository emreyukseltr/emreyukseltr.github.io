import sys;sys.path.insert(0,'/home/user/emreyukseltr.github.io/araclar/fabrika')
import cv2,numpy as np,zk
from PIL import Image
G='/tmp/ey/don/'
T={'fistik':([(.4,.2),(.7,.3),(.8,.55),(.3,.4)],[(.3,.6),(.8,.8),(.9,.1),(.2,.9)]),
'cikolata':([(.4,.12),(.75,.25),(.3,.3),(.6,.38)],[(.5,.5),(.7,.55),(.1,.05),(.9,.45)]),
'frambuaz':([(.5,.2),(.3,.35),(.6,.4),(.85,.35)],[(.5,.52),(.2,.55),(.9,.1),(.4,.7)]),
'vanilya':([(.4,.3),(.65,.3),(.35,.5),(.5,.2)],[(.6,.65),(.45,.6),(.1,.1),(.9,.7)]),
'karadut':([(.4,.3),(.6,.3),(.3,.5),(.72,.45)],[(.6,.65),(.2,.65),(.1,.1),(.5,.8)]),
'kaymak':([(.4,.2),(.6,.3),(.3,.35),(.8,.32)],[(.5,.55),(.02,.2),(.9,.1),(.2,.8)])}
for ad,(p,n) in T.items():
    if len(sys.argv)>1 and ad not in sys.argv[1:]:continue
    im=Image.open(G+ad+'.png').convert('RGB');s=min(1,1100/im.width);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);w,h=im.size;a=np.asarray(im).astype(np.float32)
    m=np.asarray(zk.maske(im,p,n,yum=2.2)).astype(np.float32)/255
    b=(m>.5).astype(np.uint8);c,l,st,_=cv2.connectedComponentsWithStats(b);b=(l==1+np.argmax(st[1:,4])).astype(np.uint8);b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))
    q=cv2.copyMakeBorder(b,1,1,1,1,cv2.BORDER_CONSTANT,value=0);cv2.floodFill(q,None,(0,0),2);b[q[1:-1,1:-1]!=2]=1
    r=w/1100;f=np.clip((cv2.GaussianBlur(b.astype(np.float32),(0,0),2.4*r)-.5)/.36,0,1)          # biraz içeriden, yumuşak kenar
    ici=(cv2.erode(b,cv2.getStructuringElement(2,(5,5)),iterations=max(1,round(3*r)))>0).astype(np.float32);sg=5*r;wt=cv2.GaussianBlur(ici,(0,0),sg)[...,None];yay=cv2.GaussianBlur(a*ici[...,None],(0,0),sg)/np.maximum(wt,1e-3);z=cv2.GaussianBlur(ici,(0,0),1.5*r)[...,None]*ici[...,None];z=np.clip(z*1.2,0,1);d=a*z+yay*(1-z)
    o=np.dstack([d.clip(0,255),f*255]).astype(np.uint8);y,x=np.where(f>.02);o=Image.fromarray(o[y.min():y.max()+1,x.min():x.max()+1]);o.save(G+'t-'+ad+'.png');print(ad,o.size,flush=True)
