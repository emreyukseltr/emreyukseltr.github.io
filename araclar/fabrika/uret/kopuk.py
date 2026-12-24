"""Halı yıkama dokuları. kopuk.webp (döşenebilir: RG kabarcık eğimi, B yükseklik) ve kir-g/kir-t.webp (kir haritası: çamur, pati izi, çay lekesi). python3 uret/kopuk.py"""
import numpy as np,cv2,os
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../media/hali-yikama/')
def kopuk(N=512):
    rng=np.random.default_rng(3);H=np.zeros((N,N),'f4')
    for n,g in((90,.95),(420,.8),(2600,.62)):
        ort=N/np.sqrt(n)*.6
        for a,b,c in rng.random((n,3)):
            r=ort*(c**2.2*.75+.42);R=int(r)+1;cx,cy=a*N,b*N;ix=np.arange(int(cx)-R,int(cx)+R+1);iy=np.arange(int(cy)-R,int(cy)+R+1);d=(ix[None]-cx)**2+(iy[:,None]-cy)**2;h=np.sqrt(np.maximum(0,r*r-d))/ort*g;I=np.ix_(iy%N,ix%N);H[I]=np.maximum(H[I],h)
    H=np.maximum(H,.12);gx=(np.roll(H,-1,1)-np.roll(H,1,1))*4.2;gy=(np.roll(H,-1,0)-np.roll(H,1,0))*4.2;Hn=(H-H.min())/(H.max()-H.min())
    A=np.dstack([Hn,np.clip(gy*.5+.5,0,1),np.clip(gx*.5+.5,0,1)]);cv2.imwrite(M+'kopuk.webp',(A*255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,84])
def kir(ad,w,h,G,x0,y0,X,Y,tohum):
    """halı dikdörtgeni x0,y0,X,Y (m), kare genişliği G"""
    s=w/G;rng=np.random.default_rng(tohum);A=np.zeros((h,w),'f4')
    for k,g in((6,.30),(14,.22),(40,.14),(120,.10)):A+=cv2.resize(rng.random((max(2,k*h//w),k)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)*g
    A=.20+.40*np.clip((A-.22)/.36,0,1);yy,xx=np.mgrid[0:h,0:w]
    def leke(x,y,rx,ry,a,g):
        P=np.zeros((h,w),'f4');cv2.ellipse(P,(int(x*s*8),int(y*s*8)),(max(8,int(rx*s*8)),max(8,int(ry*s*8))),a,0,360,1,-1,cv2.LINE_AA,3);np.maximum(A,P*g,out=A)
    # pati izleri: halıyı çaprazlama geçen kedi
    yol=np.array([X,Y*.86]);n=11;aci=np.degrees(np.arctan2(yol[1],yol[0]))
    for k in range(n):
        t=(k+.4)/n;ya=(-1)**k*.095;d=yol/np.linalg.norm(yol);c=np.array([x0+X*.02,y0+Y*.10])+yol*t+np.array([-d[1],d[0]])*ya;g=1-.35*t;r=np.array([-d[1],d[0]])
        leke(*c,.044,.052,aci,g)
        for q,(a,b) in enumerate(((.072,-.058),(.095,-.020),(.095,.020),(.072,.058))):leke(*(c+d*a+r*b),.0195,.015,aci,g)
    # çay lekesi: halka ve sıçrama
    cx,cy=x0+X*.66,y0+Y*.27;d=np.hypot(xx/s-cx,yy/s-cy)+.006*np.sin(np.arctan2(yy/s-cy,xx/s-cx)*3+1)+.003*np.sin(np.arctan2(yy/s-cy,xx/s-cx)*8);A=np.maximum(A,np.exp(-((d-.125)/.012)**2)*.95);A=np.maximum(A,(d<.12)*.70)
    for _ in range(26):
        a,r=rng.random()*6.28,.15+rng.random()**2*.28;q=.004+rng.random()**3*.02;leke(cx+r*np.cos(a),cy+r*np.sin(a),q,q*.8,rng.random()*180,.85)
    # çamur sürtmesi
    for _ in range(90):
        a=rng.normal(0,.13);b=rng.normal(0,.05);q=.004+rng.random()**2*.024;leke(x0+X*.30+a*1.6,y0+Y*.76+b*1.5,q*1.9,q*.7,rng.normal(8,14),.7+.3*rng.random())
    A=cv2.GaussianBlur(A,(0,0),s*.0035)*(.9+.1*rng.random((h,w)));cv2.imwrite(M+f'kir-{ad}.webp',(np.clip(A,0,1)*255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,72])
kopuk();kir('g',1000,530,5.6,2.8+1.12-1.5,1.484-1,3,2,2);kir('t',620,738,2.72,.36,.1185,2,3,5);print('tamam')
