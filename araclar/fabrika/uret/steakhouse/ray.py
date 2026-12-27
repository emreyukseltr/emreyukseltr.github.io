# pirinç korkuluğun derinliğini satır satır düzle (kamera üstünden geçerken dalgalanmasın)
import cv2,numpy as np,sys
M='/home/user/emreyukseltr.github.io/media/steakhouse/'
for n,y0,y1 in (('ocakz',.74,.82),('ocak-mz',.68,.84)):
    a=cv2.imread(M+n+'.webp',0).astype('f4');H=a.shape[0];md=np.median(a,1);sd=np.percentile(a,85,1)-np.percentile(a,15,1);b=slice(int(y0*H),int(y1*H))
    print(n,[(round(y/H,3),int(md[y]),int(sd[y])) for y in range(b.start,b.stop,2)])
    if len(sys.argv)>1:
        for y in range(b.start,b.stop):
            if md[y]>float(sys.argv[1]):a[y]=md[y]
        cv2.imwrite(M+n+'.webp',cv2.cvtColor(cv2.GaussianBlur(a,(0,0),.6).clip(0,255).astype('u1'),cv2.COLOR_GRAY2BGR),[cv2.IMWRITE_WEBP_QUALITY,101])
