# teraziyi temiz bir katman olarak kurar (cik/Tz.png) ve sofra/salon fotoğraflarına doğru uzaklıkta yerleştirir
import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *;from kutu2 import bak
os.chdir('/tmp/ey/yr/v');R='/home/user/emreyukseltr.github.io/media/balikci/'
B=oku('cik/T.png');h,w=B.shape[:2];Y,X=np.mgrid[:h,:w];Q=4
def cok(*Ps):
    m=np.zeros((h,w),'f4');x0,y0=1640,160;b=np.zeros((720*Q,560*Q),'u1')
    for P in Ps:cv2.fillPoly(b,[np.round((np.array(P,'f4')-[x0,y0])*Q).astype('i4')],255)
    m[y0:y0+720,x0:x0+560]=cv2.resize(b,(560,720),interpolation=cv2.INTER_AREA)/255.;return m
DIREK=[(1912,224),(1928,222),(1929,236),(1937,256),(1943,258),(1941,276),(1935,288),(1931,292),(1930,329),(1935,336),(1936,362),(1929,370),(1927,560),(1926,700),(1925,765),(1936,792),(1884,792),(1901,765),(1900,700),(1902,560),(1908,372),(1901,360),(1902,336),(1912,328),(1913,290),(1904,286),(1901,272),(1903,258),(1911,250),(1917,236)]
KEFE=[(1902,701),(1925,701),(1960,697.5),(2000,696.5),(2050,698.5),(2090,703),(2122,711),(2140,717.5),(2124,726),(2112,741),(2094,752),(2060,757.5),(2000,758),(1968,753),(1948,744),(1932,731),(1912,717)]
KOL=[(1862,727),(1872,722.5),(1903,722),(1903,761),(1884,754),(1866,745),(1861,736)]
TABAN=[(1812,812),(1828,801),(1852,793),(1884,791),(1936,791),(1964,799),(1988,811),(2001,822),(2006,834),(2003,843),(1992,850),(1962,854),(1925,855.5),(1890,853),(1866,847),(1842,841),(1826,830),(1812,821)]
z=B.copy();a=cok(DIREK,KEFE,KOL,TABAN)
c=1922
# sağ kol: soldakinin aynası
s=B[262:282,1690:1904][:,::-1];am=cok([(1690,265.5),(1904,263.5),(1904,277.5),(1690,279)])[262:282,1690:1904][:,::-1]
def koy(P,al,x,y):
    H,W=al.shape;q=al[...,None]>a[y:y+H,x:x+W][...,None];z[y:y+H,x:x+W]=np.where(q,P,z[y:y+H,x:x+W]);a[y:y+H,x:x+W]=np.maximum(a[y:y+H,x:x+W],al)
sol=cok([(1690,265.5),(1904,263.5),(1904,277.5),(1690,279)]);a=np.maximum(a,sol)
n=96;koy(s[:,:n],am[:,:n],1940,262)
# zincirler ve denge ağırlığı
def zincir(p,q,k=1.0):
    global z,a
    L=int(np.hypot(q[0]-p[0],q[1]-p[1]));t=np.linspace(0,1,L*2)
    pts=np.array(p)[None]*(1-t[:,None])+np.array(q)[None]*t[:,None];pts[:,1]+=np.sin(t*np.pi)*3
    m=np.zeros((h*1,w),'f4');col=np.zeros((h,w),'f4');b=np.zeros((720*Q,560*Q),'u1');cb=np.zeros((720*Q,560*Q),'u1')
    for i,(x,y) in enumerate(pts):
        f=np.sin(i/2*np.pi/3.2);cv2.circle(b,(int((x-1640)*Q),int((y-160)*Q)),int(round((1.05+.75*abs(f))*Q*k)),255,-1);cv2.circle(cb,(int((x-1640-.5)*Q),int((y-160)*Q)),int(round(.55*Q)),int(120+110*abs(f)),-1)
    m=cv2.resize(b,(560,720),interpolation=cv2.INTER_AREA)/255.;v=cv2.resize(cb,(560,720),interpolation=cv2.INTER_AREA)/255.
    K=np.array([70,54,24.])+v[...,None]*np.array([150,128,84.]);S=z[160:880,1640:2200];A=a[160:880,1640:2200];S[:]=S*(1-m[...,None])+K*m[...,None];A[:]=np.maximum(A,m)
u=(2030,276)
zincir(u,(1920,703));zincir(u,(2126,713));zincir(u,(2046,724),1.15)
g=B[736:764,1901:1926];koy(cv2.resize(g,(30,34)),cv2.resize(np.pad(np.ones((30,26),'f4'),2),(30,34)),1686,292);zincir((1701,276),(1701,295),1.2)
bm=cv2.GaussianBlur(a.astype('f4'),(0,0),.7)
yaz(z,'cik/Tz.png',bm*255)
P=[[1/.95,0,0]]
def kat(dz,dy):
    L,_=bak(cv2.GaussianBlur(z,(0,0),1.1),P,dz,dy,w,h);A,d=bak(cv2.GaussianBlur(bm,(0,0),1.1),P,dz,dy,w,h);return L,np.where(d,0,A)[...,None]
if __name__=='__main__':
    kay_=lambda a,x,y:cv2.warpAffine(a,np.float32([[1,0,x],[0,1,y]]),(w,h)).reshape(h,w,-1)
    F=oku('cik/F1.png');L,A=[kay_(q.astype('f4'),-84,-22) for q in kat(-.937,.0078-.042)];G=F*(1-A)+L*A;yaz(G,'cik/F1t.png')
    L,A=[kay_(q.astype('f4'),-64,-16) for q in kat(-1.487,-.042)];S=np.asarray(Image.open('sal.webp').convert('RGB').resize((w,h),Image.LANCZOS),'f4');G=S*(1-A)+L*A;Image.fromarray(G.clip(0,255).astype('u1')).resize((1680,960),Image.LANCZOS).save('cik/salon.webp',quality=84,method=6)
    x=(w-896)//2;c_=lambda a:cv2.resize(a[:,x:x+896],(1080,1543),interpolation=cv2.INTER_AREA);m=np.asarray(Image.open('sal-m.webp').convert('RGB'),'f4');al=c_(A[...,0])[...,None];Image.fromarray((m*(1-al)+c_(L)*al).clip(0,255).astype('u1')).save('cik/salon-m.webp',quality=84,method=6)
