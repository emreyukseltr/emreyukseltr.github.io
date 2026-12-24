"""ana_oda çizimleri -> media/anaokulu. python3 uret/ana_web.py"""
import numpy as np,cv2,os
from PIL import Image
K='/tmp/ey/yp/ana/';M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../media/anaokulu/');os.makedirs(M,exist_ok=True)
def y(a,ad,q,**k):a.save(M+ad+'.webp',quality=q,method=6,**k);print(ad,a.size,os.path.getsize(M+ad+'.webp')//1024)
o,g,d=[np.load(K+a+'.npy').astype('f4') for a in('ort','gun','dol')];A=o+cv2.GaussianBlur((g-d).clip(0),(0,0),2);pm=A.shape[1]/26
def kod(a,w,h):a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA);a=np.sqrt((a/1.1).clip(0,1))*255;return Image.fromarray((a+np.random.default_rng(1).random(a.shape)-.5).round().clip(0,255).astype('u1'))
for ek,x0,W,pq in (('g',-13,26,96),('t',-8,16,84)):
    s=slice(round((x0+13)*pm),round((x0+13+W)*pm));y(kod(A[:,s],round(W*pq),10*pq),'ort-'+ek,93);y(kod(d[:,s],round(W*pq),10*pq),'gun-'+ek,88)
y(Image.open(K+'maske.png').convert('L').resize((512,512),1),'maske',82)
a=np.array(Image.open(K+'kayin-r.png').convert('RGB').resize((640,640),1)).astype('f4');b=128
for _ in (0,1):  # kenarları birbirine geçir
    r=np.linspace(0,1,b)[:,None,None];a=np.concatenate([a[:b]*r+a[-b:]*(1-r),a[b:-b]],0).transpose(1,0,2)
y(Image.fromarray(a.clip(0,255).astype('u1')),'tahta',80)
for a in('saat','akrep','yelkovan'):y(Image.open(K+a+'.png'),a,86,alpha_quality=90)
