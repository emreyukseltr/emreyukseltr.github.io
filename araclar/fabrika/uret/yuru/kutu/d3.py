import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *;from kutu2 import bak
os.chdir('/tmp/ey/yr/v')
D=Image.open('cik/D3.png');a=np.asarray(D.convert('RGB'),'f4');h,w=a.shape[:2]
L,_=bak(oku('cik/D2.png'),tasi(ODA2,.7),.7,0,w,h)
# yalnız yatak örtüsü (sol alt)
m=np.zeros((h,w),'u1');cv2.fillPoly(m,[np.array([(0,.885*h),(.05*w,.876*h),(.225*w,.884*h),(.27*w,.93*h),(.31*w,h),(0,h)],'i4')],255);m=cv2.GaussianBlur(m.astype('f4')/255,(0,0),7)[...,None]
Image.fromarray(L.clip(0,255).astype('u1')).resize((900,514)).save('t1.png');G=a*(1-m)+L*m;yaz(G,'cik/D3b.png',np.asarray(D.getchannel('A'),'f4'))
