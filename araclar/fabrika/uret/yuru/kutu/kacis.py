import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *
os.chdir('/tmp/ey/yr/v')
S=oku('sal.webp');h,w=S.shape[:2];L=S.mean(2).astype('f4');L=L-cv2.GaussianBlur(L,(0,0),12);L=np.minimum(L,0)
a,b=.74,.985;ys=np.linspace(a,b,60);R=np.linspace(-.17,.16,900)
def puan(vx,vy):
    T=(ys-vy)/(1-vy);mx=((vx+R[None]*T[:,None])*w-.5).astype('f4');my=np.repeat((ys*h-.5)[:,None],900,1).astype('f4')
    P=cv2.remap(L,mx,my,cv2.INTER_LINEAR);return P.mean(0).std()
B=max((puan(x,y),x,y) for x in np.arange(.48,.541,.004) for y in np.arange(.36,.56,.008));_,x0,y0=B
B=max((puan(x,y),x,y) for x in np.arange(x0-.005,x0+.0051,.0005) for y in np.arange(y0-.01,y0+.0101,.001))
print(S.shape,B,'eski',puan(.51,.455))
