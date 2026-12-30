# sayfanın diğer görselleri
import numpy as np,cv2,glob
from PIL import Image,ImageEnhance
O='wt/onizleme/arcadian/'
sv=lambda im,ad,q=74:(im.save(O+ad,quality=q,method=6),print(ad,im.size))
rs=lambda im,w:im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
# aslan (yazısız) : renk + saydamlık
L=Image.open('ham/arcadian-logo.webp').convert('RGBA');a=np.asarray(L)[...,3];sat=np.where(a.max(1)>40)[0]
b=[(p,q) for p,q in zip(sat,sat[1:]) if q-p>4];son=b[0][0] if b else sat[-1];print('boşluklar',b)
A=L.crop((0,0,L.width,son+1));A=A.crop(A.getbbox());print('aslan',A.size)
sv(rs(A,420),'aslan.webp',86);sv(rs(A,132),'aslan-s.webp',86);k=Image.new('RGBA',(180,180),(12,9,7,255));q=A.copy();q.thumbnail((150,160));k.paste(q,((180-q.width)//2,(180-q.height)//2),q);k.convert('RGB').save(O+'ikon.png')
# mermer
M=Image.open('is/p-altin.png').convert('RGB');sv(rs(M.crop((0,0,2400,1440)),1400),'mermer.webp',62);sv(M.crop((300,0,1100,1440)).resize((640,1152),Image.LANCZOS),'mermer-m.webp',60)
def ton(im,kont=1,doy=1,isi=(1,1,1),g=1):
    P=(np.asarray(im.convert('RGB')).astype('f4')/255);Y=(P@np.array([.3,.59,.11],'f4'))[...,None];P=Y+(P-Y)*doy;P=np.clip(P,0,1)**g*np.array(isi,'f4');P=np.clip((P-.5)*kont+.5,0,1) if kont!=1 else P;return Image.fromarray((np.clip(P,0,1)*255+.5).astype('u1'))
# iki kapı
m=Image.open('b/lounge-mississauga.png').convert('RGB');m=ton(m,1.0,.92,(1.08,.97,.84),1.28)
sv(rs(m.crop((900,120,2400,1800)),1100),'kapi-mi.webp',70);sv(m.crop((1220,180,2120,1800)).resize((500,900),Image.LANCZOS),'kapi-mi-m.webp',68)
r=Image.open('b/lounge-richmond-hill.png').convert('RGB')
sv(rs(r.crop((420,160,1980,1600)),1100),'kapi-rh.webp',72);sv(r.crop((520,230,1240,1526)).resize((500,900),Image.LANCZOS),'kapi-rh-m.webp',70)
# yemekler
for f in sorted(glob.glob('k/c-*.png')):
    n=f[4:-4]
    if n=='kase':continue
    im=Image.open(f).convert('RGBA');im=im.crop(im.getbbox());im.thumbnail((760,620),Image.LANCZOS);sv(im,f'd-{n}.webp',78)
sv(rs(Image.open('b/velvet-detail.png').convert('RGB').crop((0,0,2400,3000)),900),'kadife.webp',72)
sv(rs(Image.open('ham/shisha.webp').convert('RGB'),900),'nargile.webp',74)
for n in('garden-mocktail','birthday-arch','anniversary-table','feast-table'):sv(rs(Image.open(f'ham/{n}.webp').convert('RGB'),620),n+'.webp',72)
