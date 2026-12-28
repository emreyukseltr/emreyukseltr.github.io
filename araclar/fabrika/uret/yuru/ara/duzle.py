# duzle.py girdi çıktı x0 y0 x1 y1 : verilen bölgede duvarın önündeki küçük eşyayı (lamba) duvarla aynı uzaklığa alır; karo çizgileri yürürken dalgalanmaz. Bölge kenarı yumuşak
import sys,numpy as np,cv2
a=cv2.imread(sys.argv[1],0);h,w=a.shape;x0,y0,x1,y1=[float(v) for v in sys.argv[3:7]];X0,X1=int(x0*w),int(x1*w);Y0,Y1=int(y0*h),int(y1*h);r=a[Y0:Y1,X0:X1].astype('f4')
yy,xx=np.mgrid[0:r.shape[0],0:r.shape[1]];A=np.c_[xx.ravel(),yy.ravel(),np.ones(r.size)];v=r.ravel();k=v<=np.quantile(v,.6)
for _ in range(5):
    c=np.linalg.lstsq(A[k],v[k],rcond=None)[0];e=v-A@c;k=np.abs(e)<max(1.5,np.quantile(np.abs(e[k]),.85))
p=(A@c).reshape(r.shape);n=max(3,int(.012*max(w,h)));m=np.zeros((h,w),'f4');m[Y0:Y1,X0:X1]=1;m=cv2.GaussianBlur(cv2.erode(m,np.ones((2*n+1,2*n+1)),borderValue=1),(0,0),n/2);P=a.astype('f4').copy();P[Y0:Y1,X0:X1]=p
cv2.imwrite(sys.argv[2],(a*(1-m)+P*m).round().clip(0,255).astype('u1'));print(sys.argv[2],'duvar',round(float(p.mean()),1),'en yakın',r.max())
