import cv2,numpy as np,sys
from PIL import Image
R='/home/user/emreyukseltr.github.io/media/zeytinyagi/';import os;os.makedirs(R,exist_ok=True)
for m in sys.argv[1]:
    def oku(g):return cv2.imread(f's-{m}-{g}.png',-1)[...,2::-1]/65535.
    for g,ad in(('k','kara'),('w','ak')):
        a=np.clip(oku(g),0,1)**(1/2.2)*255;Image.fromarray(np.round(a).astype('uint8')).save(R+f'{ad}-{m}.webp',quality=84 if m=='d' else 82,method=6)
    c=oku('c');i=oku('i');z=(i[...,2]>.5);ids=np.round(i[...,0]*16);ids[~z]=0
    # kenarın dışına taşır: her zeytinin koordinatı 4 piksel genişler
    k=np.ones((3,3),'uint8');cc=c.copy();dolu=z.copy();cc[~z]=0;idd=ids.copy()
    for _ in range(4):
        w=cv2.blur(dolu.astype('float32'),(3,3));s=cv2.blur((cc*dolu[...,None]).astype('float32'),(3,3));yeni=(w>0)&~dolu
        cc[yeni]=(s/np.maximum(w,1e-6)[...,None])[yeni];b=cv2.dilate(idd.astype('uint8'),k);idd[yeni]=b[yeni];dolu|=yeni
    Image.fromarray(np.round(np.clip(cc,0,1)*255).astype('uint8')).save(R+f'yer-{m}.webp',lossless=True,method=6,quality=100)
    zm=cv2.GaussianBlur(z.astype('float32'),(0,0),.75);ym=cv2.GaussianBlur((i[...,1]>.5).astype('float32'),(0,0),.9)
    e=np.dstack([idd*16,ym*255,zm*255]);Image.fromarray(np.round(np.clip(e,0,255)).astype('uint8')).save(R+f'kim-{m}.webp',lossless=True,method=6,quality=100)
    print(m,[(f,os.path.getsize(R+f'{f}-{m}.webp')//1024) for f in('kara','ak','yer','kim')])
