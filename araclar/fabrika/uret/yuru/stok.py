# stok balık fotoğrafından kesim: ad [x0,y0,x1,y1 oran] ayna döndür parça(ler)
import sys,os,numpy as np
sys.path.insert(0,'/tmp/ey/zk');import zk
from PIL import Image,ImageOps
import cv2
M='/home/user/emreyukseltr.github.io/media/balikci/'
L={'hamsi':(None,1,0,0),'cipura':(None,1,0,0),'istavrit':(None,1,0,0),'kalkan':(None,0,0,0),'levrek':(None,0,0,0),'sarikuyruk':(None,0,0,0),'sardalya':(None,0,0,0),'mercan':((0,.36,1,.63),1,0,1),'barbun':((.27,.12,.61,.75),0,33,0)}
for a in sys.argv[1:]:
    k,f,d,tek=L[a];im=Image.open(f'/tmp/ey/bal/stok/{a}.jpg').convert('RGB')
    if k: w,h=im.size;im=im.crop((int(k[0]*w),int(k[1]*h),int(k[2]*w),int(k[3]*h)))
    s=1700/max(im.size)
    if s<1: im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    r=zk.kes(im,1);r=r if r.mode=='RGBA' else r.convert('RGBA');A=np.array(r)
    m=A[...,3]>30;n,l,st,_=cv2.connectedComponentsWithStats(m.astype('uint8'));b=st[1:,4].astype(float);tut=np.argsort(-b)[:1] if tek else np.where(b>b.max()*.12)[0]
    A[...,3][~np.isin(l,tut+1)]=0;r=Image.fromarray(A)
    if d: r=r.rotate(d,Image.BICUBIC,expand=True)
    if f: r=ImageOps.mirror(r)
    r=r.crop(r.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox());s=900/max(r.size);r=r.resize((round(r.width*s),round(r.height*s)),Image.LANCZOS)
    o=M+f'b-{a}.webp';r.save(o,quality=80,method=6);print(a,r.size,os.path.getsize(o)//1024,flush=True)
