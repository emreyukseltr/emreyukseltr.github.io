import os
from PIL import Image
R='/home/user/emreyukseltr.github.io/media/'
def y(src,dst,w,q,h=None):
    im=Image.open(src);im=im.resize((w,h or round(im.height*w/im.width)),Image.LANCZOS);im.save(R+dst,quality=q,method=6,alpha_quality=80);print(dst,im.size,os.path.getsize(R+dst)//1024)
for i in '0123':y(f'c/pey/cim-{i}.png',f'peyzaj/cim-{i}.webp',760,46);y(f'c/pey/cic-{i}.png',f'peyzaj/cic-{i}.webp',760,50)
for i in '0123p':y(f'c/pey/agac-{i}.png',f'peyzaj/agac-{i}.webp',240,66)
for n,q in(('tas',30),('cakil',28),('ahsap',58),('su',62)):y(f'c/pey/{n}.png',f'peyzaj/{n if n!="tas" else "tasyol"}.webp',760,q)
y('c/pey/ev.png','peyzaj/ev.webp',640,60)
for n in('ev','ev-isik'):y(f'c/otel/{n}.png',f'otel/{n}.webp',1547,68);y(f'c/otel/{n}.png',f'otel/{n}-m.webp',900,66)
y('c/oto/kadran.png','oto-servis/kadran.webp',900,74);y('c/oto/ibre.png','oto-servis/ibre.webp',72,84)
