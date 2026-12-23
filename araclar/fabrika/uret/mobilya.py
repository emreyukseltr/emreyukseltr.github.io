"""mobilya örneğinin odası: koltuk, duvar ve halı nötr griye çekilir; sayfada CSS çarpma katmanı renklendirir. Maskeler mob.py ile alındı.
python3 mobilya.py  (girdi: /tmp/ey/fab/m_{s,w,r}.png, çizimler /tmp/ey/fab/mr)"""
import sys,os,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import foto
from PIL import Image
O=foto.R+'media/mobilya/';os.makedirs(O,exist_ok=True);W,H=2000,1325
im=np.asarray(foto.ac('ed0ac74f').resize((W,H),Image.LANCZOS),'f4')/255
def mk(a):return np.asarray(Image.open(f'/tmp/ey/fab/m_{a}.png').convert('L'),'f4')/255
def dol(m,k):   # küçük delikleri kapat, uzak lekeleri at
    b=(m>.5).astype('u1');b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((k,k),'u1'));n,l,s,_=cv2.connectedComponentsWithStats(b);t=1+np.argmax(s[1:,4]);q=(l==t).astype('u1')
    f=q.copy();c,_=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(f,c,-1,1,-1);return q,f
s,sf=dol(mk('s'),9);w,_=dol(mk('w'),25);r,rf=dol(mk('r'),9)
r=rf;w=np.where(sf>0,0,w).astype('u1')
# duvar ile koltuk arasında kalan ince boşluğu duvara ver
aralik=cv2.dilate(w,np.ones((13,13),'u1'))&cv2.dilate(sf,np.ones((13,13),'u1'))&(1-sf);w=np.maximum(w,aralik)
yum=lambda q,g:cv2.GaussianBlur(q.astype('f4'),(0,0),g)
M={'s':np.maximum(yum(sf,1.1)*1.0,0),'w':yum(w,1.2),'r':yum(r,1.4)}
im=np.clip(im*np.array([1.035,1.0,.925],'f4'),0,1)   # tavandaki mor alacayı al
L=(im**2.2@np.array([.2126,.7152,.0722],'f4'))**(1/2.2);A=im.copy()
for a,ref,ust in(('s',.86,.96),('w',.80,.965),('r',.93,.97)):
    k=M[a]>.9;R=np.quantile(L[k],ref);g=np.clip(L/R*ust,0,1);g=np.where(L/R>1,ust+(1-ust)*(1-np.exp(-(L/R-1)*4)),g)
    print(a,'başvuru',round(float(R),3),'alan %',round(float(k.mean()*100),1));A=A*(1-M[a][...,None])+np.repeat(g[...,None],3,2)*M[a][...,None]
B=Image.fromarray((np.clip(A,0,1)*255).round().astype('u1'));MM={a:Image.fromarray((np.clip(m,0,1)*255).astype('u1')) for a,m in M.items()}
def yaz(ad,kutu,g):
    b=B.crop(kutu);b=b.resize((g,round(b.height*g/b.width)),Image.LANCZOS);b.save(O+ad+'.webp',quality=80,method=6);print(ad,b.size,os.path.getsize(O+ad+'.webp')//1024,'KB')
    for a,m in MM.items():
        q=m.crop(kutu).resize((b.width*3//4,b.height*3//4),Image.LANCZOS);z=Image.new('RGBA',q.size,(0,0,0,0));z.putalpha(q);z.save(O+f'{ad}-{a}.webp',quality=40,alpha_quality=75,method=6);print('  ',a,os.path.getsize(O+f'{ad}-{a}.webp')//1024,'KB')
yaz('oda',(0,0,W,H),1800);yaz('oda-m',(880,205,2000,1325),1000)
# kumaş dokusu ayrı: python3 doku.py 7c9c8cfd 60,500,1300,1300 media/mobilya/doku.webp 420 1.1
if '-c' in sys.argv:
    for ad,c in(('kadife','kadife'),('koltuk','sandalye'),('berjer','berjer'),('klasik','deri')):
        for i in range(16):
            q=Image.open(f'/tmp/ey/fab/mr/{c}-{i:02}.png');q.save(O+f'{ad}-{i:02}.webp',quality=78,alpha_quality=80,method=6)
        print(ad,sum(os.path.getsize(O+f'{ad}-{i:02}.webp') for i in range(16))//1024,'KB')
# deneme: renkler uygulanmış görüntü
T=A.copy()
for a,c in(('s','#1F5A4C'),('w','#D9C7A8'),('r','#C96F4A')):
    c=np.array([int(c[i:i+2],16)/255 for i in(1,3,5)]);T=T*(1-M[a][...,None]*(1-c))
Image.fromarray((np.clip(T,0,1)*255).astype('u1')).resize((1200,795)).save('/tmp/ey/fab/dene.jpg',quality=90)
