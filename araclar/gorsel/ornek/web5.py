import os
from PIL import Image
R='/home/user/emreyukseltr.github.io/media/kuafor/'
def y(im,d,q):im.save(R+d,quality=q,method=6);print(d,im.size,os.path.getsize(R+d)//1024)
for i in range(8):
    im=Image.open('c/kua/ton%d.png'%i);w=880;y(im.resize((w,round(im.height*w/im.width)),Image.LANCZOS),'ton-%d.webp'%i,68)
for a in('ece','mert','selin'):y(Image.open('c/kua/%s.png'%a),'%s.webp'%a,76)
h=Image.open('n/sac2.png');y(h.resize((1920,1281),Image.LANCZOS),'hero.webp',70)
k=h.width/1100;y(h.crop((int(250*k),0,int(800*k),int(733*k))).resize((900,1200),Image.LANCZOS),'hero-m.webp',66)
y(h.crop((int(430*k),int(120*k),int(690*k),int(284*k))).convert('L').resize((720,454),Image.LANCZOS),'sac-doku.webp',62)
