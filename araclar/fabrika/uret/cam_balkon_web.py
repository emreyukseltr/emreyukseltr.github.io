"""cam-balkon katmanları → media/cam-balkon (python3 uret/cam_balkon_web.py)"""
import os,cv2,numpy as np
from PIL import Image
G='/tmp/ey/yp/balkon/';M=os.path.abspath(os.path.dirname(__file__)+'/../../..')+'/media/cam-balkon/';os.makedirs(M,exist_ok=True)
for e,w in(('g',1700),('t',940)):
    for k,o,q in(('kuru','kuru',82),('islak','isl',76),('lamba','lam',70),('kor','kor',72)):
        a=cv2.imread(G+f'{e}-{k}.png',-1)
        if a is None:print('yok',e,k);continue
        a=a.astype('f4')
        if k!='kor':# kenar pikselleri: rengi yanındaki dolu pikselden al (gürültü gidericinin beyaz noktaları kalkar)
            m=(a[...,3]>64500).astype('f4');m=cv2.erode(m,np.ones((3,3)));y=cv2.GaussianBlur(a[...,:3]*m[...,None],(0,0),2.2);n=cv2.GaussianBlur(m,(0,0),2.2);z=(m<.5)&(n>.004);a[...,:3][z]=(y/np.maximum(n,1e-4)[...,None])[z]
        a=(a/257).round().clip(0,255).astype('u1')[...,[2,1,0,3]];b=Image.fromarray(a,'RGBA');b=b.resize((w,round(b.height*w/b.width)),Image.LANCZOS);b.save(M+f'{o}-{e}.webp',quality=q,method=6,alpha_quality=90)
print({f:os.path.getsize(M+f)//1024 for f in sorted(os.listdir(M))})
