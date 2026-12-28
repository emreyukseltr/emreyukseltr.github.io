# gen.py derinlik.png çıktı.png [px=2] : yakındaki eşyanın derinliğini kenarından birkaç nokta dışarı taşırır; yürürken eşyanın kendi rengi değil arkasındaki koyu zemin uzar (testere dişi kalmaz). 448'lik ölçüde çalışır
import sys,numpy as np,cv2
a=cv2.imread(sys.argv[1],0);n=int(sys.argv[3]) if len(sys.argv)>3 else 2;s=448/max(a.shape);a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
m=cv2.medianBlur(a,3);b=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1)));k=np.clip((b.astype('f4')-a-8)/14,0,1);k=cv2.dilate(k,np.ones((3,3)));b=cv2.GaussianBlur(b,(0,0),.7)
cv2.imwrite(sys.argv[2],(a*(1-k)+b*k).round().clip(0,255).astype('u1'))
