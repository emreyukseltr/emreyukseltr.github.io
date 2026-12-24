# tabela örneği: cephe fotoğrafındaki yazıları siler. python3 uret/tabela_foto.py <çıktı klasörü>
import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import foto,numpy as np,cv2
O=sys.argv[1];a=cv2.cvtColor(np.asarray(foto.ac('62b2bcc1').convert('RGB')),cv2.COLOR_RGB2BGR).astype(np.float32)
def dol(a,x0,y0,x1,y1,esik,k,s,kay):
    p=140;Y0,Y1,X0,X1=y0-p,y1+p,x0-p,x1+p;u=a[Y0:Y1,X0:X1].copy()
    g=cv2.GaussianBlur(u.mean(2),(0,0),1.6);z=cv2.medianBlur(np.clip(g,0,255).astype(np.uint8),71).astype(np.float32)
    m=np.zeros(g.shape,np.uint8);ic=np.s_[p:-p,p:-p];m[ic]=((g-z)[ic]>esik);m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)))
    w=1-m.astype(np.float32);y=u*w[...,None]
    # delikleri yakından uzağa doldur: normalleştirilmiş bulanıklık, büyüyen yarıçap
    o=np.zeros_like(u);d=np.zeros(g.shape,np.float32)
    for r in (3,6,12,24,48):
        n=cv2.GaussianBlur(w,(0,0),r);v=cv2.GaussianBlur(y,(0,0),r)/np.maximum(n,1e-5)[...,None];c=(1-d)*np.clip(n*6-.6,0,1);o+=v*c[...,None];d+=c
    o/=np.maximum(d,1e-4)[...,None]
    dx,dy=kay;h=a[Y0+dy:Y1+dy,X0+dx:X1+dx];gr=h-cv2.GaussianBlur(h,(0,0),4)
    f=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None];f=np.maximum(f,m[...,None]);a[Y0:Y1,X0:X1]=u*(1-f)+(o+gr*(s>0))*f;return m.mean()
print(dol(a,690,830,1060,1090,14,19,1,(-420,20)))
print(dol(a,1050,1812,1192,1888,10,15,0,(0,0)))
a=np.clip(a,0,255);cv2.imwrite(O+'/temiz.png',a)
b=cv2.resize(a,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA);cv2.imwrite(O+'/x.jpg',np.hstack([b[440:950,0:1000],np.pad(b[1290:1500,640:1090],((0,300),(0,0),(0,0)))]))
