# oluklu karton dokusu: lif, benek ve oluk izi (döşenebilir, 8 cm = 768 px). python3 uret/kutu_doku.py
import numpy as np,cv2
N=768;r=np.random.default_rng(5)
def bul(a,s):
    k=int(s*4)|1;p=cv2.copyMakeBorder(a,k,k,k,k,cv2.BORDER_WRAP);return cv2.GaussianBlur(p,(0,0),s)[k:-k,k:-k]
def gur(s):
    a=bul(r.standard_normal((N,N)).astype('f4'),s);return a/a.std()
L=np.zeros((N,N),'f4')
for k in range(5200): # lifler
    x,y=r.uniform(0,N,2);a=r.normal(np.pi/2,.75);u=r.uniform(6,34);kv=r.normal(0,.03);g=r.uniform(.25,1)*(1 if r.random()<.55 else -1.15)
    P=[]
    for i in range(6):P.append((x,y));x+=np.cos(a)*u/5;y+=np.sin(a)*u/5;a+=kv*u/5+r.normal(0,.08)
    P=np.array(P)
    for dx in(-N,0,N):
        for dy in(-N,0,N):
            Q=P+[dx,dy]
            if Q[:,0].max()<0 or Q[:,1].max()<0 or Q[:,0].min()>N or Q[:,1].min()>N:continue
            t=np.zeros((1,),'f4');cv2.polylines(L,[np.round(Q*16).astype('i4')],False,float(g),1,cv2.LINE_AA,4)
L=bul(L,.6)
B=(r.random((N,N))<.0016).astype('f4');B=np.clip(bul(B,1.0)*7,0,1);A=(r.random((N,N))<.0012).astype('f4');A=np.clip(bul(A,.9)*7,0,1)
y=np.arange(N)/N*8/.72*2*np.pi;ol=np.sin(np.arange(N)/N*round(8/.72)*2*np.pi)[None].repeat(N,0) # oluk izi: 7,2 mm
D=gur(1.1)*.016+gur(5)*.010+gur(26)*.012+L*.05-B*.16+A*.10+ol*.009
im=np.clip(.5+D*1.0,0,1);im=(im*255+.5).astype('u1');cv2.imwrite('/tmp/ey/yp/kutu/karton.png',im)
from PIL import Image
Image.fromarray(im).save('../../media/matbaa/karton.webp',quality=70,method=6);Image.fromarray(np.tile(im,(1,2))).save('/tmp/ey/fab/g/x1.jpg');import os;print(os.path.getsize('../../media/matbaa/karton.webp')//1024,im.mean(),im.std())
