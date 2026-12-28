# camduz.py girdi çıktı "x1,y1 x2,y2 ..." [...] : yan duvar çokgeninde camı (uzak görünen yeri) duvarın düzlemine çeker; pencere kenarı yürürken dalgalanmaz. Önde duran eşyaya dokunmaz
import sys,numpy as np,cv2
a=cv2.imread(sys.argv[1],0).astype('f4');h,w=a.shape;yy,xx=np.mgrid[0:h,0:w];o=a.copy()
for p in sys.argv[3:]:
    P=np.array([[float(v) for v in q.split(',')] for q in p.split()])*[w,h];m=np.zeros((h,w),'u1');cv2.fillPoly(m,[P.round().astype('i4')],1);k=m>0;A=np.c_[xx[k],yy[k],np.ones(k.sum())];v=a[k];W=np.ones(len(v))
    for _ in range(40):
        c=np.linalg.lstsq(A*W[:,None]**.5,v*W**.5,rcond=None)[0];e=v-A@c;W=np.where(e>0,.85,.15)/np.maximum(np.abs(e),1.5)
    pl=(c[0]*xx+c[1]*yy+c[2]);s=cv2.GaussianBlur(m.astype('f4'),(0,0),2.2);y=a+np.maximum(pl-a,0);near=(a-pl)>10;y=np.where((np.abs(a-pl)<=10),pl*.8+a*.2,y);o=o*(1-s)+y*s;print('düzlem',c.round(3))
cv2.imwrite(sys.argv[2],o.round().clip(0,255).astype('u1'))
