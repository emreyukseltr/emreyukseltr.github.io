"""galeri.html girişi: aynı fotoğrafın alacakaranlık (gece) ve farları yanan (far) hâli. python3 galeri-far.py"""
import cv2,numpy as np,pathlib
from PIL import Image
K=pathlib.Path(__file__).resolve().parents[2]/'media/galeri'
def oku(n):return cv2.cvtColor(cv2.imread(str(K/n)),cv2.COLOR_BGR2RGB)
A=oku('hero.webp');B=oku('hero-m.webp')
o=cv2.SIFT_create(6000);ka,da=o.detectAndCompute(A,None);kb,db=o.detectAndCompute(B,None)
m=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.72*q.distance]
H,_=cv2.estimateAffinePartial2D(np.float32([ka[p.queryIdx].pt for p in m]),np.float32([kb[p.trainIdx].pt for p in m]),ransacReprojThreshold=2);print(H,len(m))
def yap(I,H,yer):
    h,w=I.shape[:2];s=np.hypot(H[0,0],H[1,0]);P=lambda x,y:(H@np.array([x,y,1.]));yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    l=(I/255.)**2.2;lum=(l@np.array([.21,.72,.07]))[...,None]
    G=lambda x,y,a,b=None:np.exp(-(((xx-P(x,y)[0])/(a*s))**2+((yy-P(x,y)[1])/((b or a)*s))**2))[...,None]
    ust=np.clip((P(0,250)[1]-yy)/(P(0,250)[1]),0,1)[...,None]
    amb=l*.75+lum*.25;gece=np.minimum(amb,.55)*np.array([.085,.115,.17])*1.25
    gece*=1-.45*ust
    # far camı: fotoğrafın kendi ayrıntısı parlar
    cam=np.zeros((h,w),np.float32)
    for P_ in([(425,378),(560,384),(592,405),(590,437),(555,441),(425,434)],[(1187,378),(1052,384),(1025,405),(1027,437),(1062,441),(1192,434)]):cv2.fillPoly(cam,[np.int32([P(*q) for q in P_])],1.)
    cam=cv2.GaussianBlur(cam,(0,0),2.5*s)[...,None];sis=np.zeros((h,w),np.float32)
    for c in((476,576),(1144,576)):cv2.ellipse(sis,(tuple(map(float,P(*c))),(66*s,24*s),0),1.,-1)
    sis=cv2.GaussianBlur(sis,(0,0),2*s)[...,None]
    be=np.array([1.,.97,.90]);so=np.array([.80,.90,1.])
    L=gece.copy();det=np.clip(l,0,1)
    L+=cam*(det**1.15*1.5+.02)*so;L+=sis*(det**1.1*1.3+.03)*be
    for x,y in((492,400),(1120,400)):   # uzun far merceği: küçük çok parlak çekirdek, dar hale
        L+=G(x,y,15)*7*be+G(x,y,30)*.55*so+G(x,y,85)*.055*so+G(x,y,260,190)*.013*so+G(x,y,230,1.8)*.05*so
    for x,y in((563,415),(1060,415)):L+=G(x,y,17,10)*2.4*be+G(x,y,45)*.10*so
    for x,y in((476,576),(1144,576)):L+=G(x,y,18,6)*1.5*be+G(x,y,60,36)*.035*be
    yr=np.clip((yy-P(0,745)[1])/(60*s),0,1)[...,None];isik=(G(500,960,250,120)+G(1115,960,250,120)+.45*G(805,960,330,90))
    L+=l*yr*isik*.62*be
    L+=l*(G(505,470,130,80)+G(1110,470,130,80))*.28*so*(1-yr)
    L+=l*np.clip((P(0,330)[1]-yy)/(200*s),0,1)[...,None]*(G(492,250,420,260)+G(1120,250,420,260))*.05*so
    t=lambda q:(np.clip(1-np.exp(-q*1.35),0,1)**(1/2.2)*255+np.random.default_rng(1).uniform(-.5,.5,q.shape)).clip(0,255).astype(np.uint8)
    for a,q in(('gece',gece),('far',L)):Image.fromarray(t(q)).save(K/f'{a}{yer}.webp',quality=80,method=6);print(a,yer,(K/f'{a}{yer}.webp').stat().st_size//1024)
yap(A,np.float64([[1,0,0],[0,1,0]]),'');yap(B,H,'-m')
