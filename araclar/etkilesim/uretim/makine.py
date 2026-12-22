import cv2,numpy as np
from PIL import Image
i=cv2.imread('../stok2/makine.jpg');h,w=i.shape[:2]
g=np.full((h,w),cv2.GC_PR_BGD,np.uint8);m=i.min(2);g[m<200]=cv2.GC_PR_FGD;g[m<120]=cv2.GC_FGD;g[m>250]=cv2.GC_BGD
cv2.grabCut(i,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
a=((g==1)|(g==3)).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(a);a=(l==1+np.argmax(s[1:,4])).astype(np.uint8)*255
a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(0,0),1)
R=Image.fromarray(i[:,:,::-1].copy()).transpose(Image.FLIP_LEFT_RIGHT);L=Image.fromarray(a).transpose(Image.FLIP_LEFT_RIGHT)
def don(c,r):
  global R,L
  R=R.rotate(r,expand=1,resample=Image.BICUBIC,fillcolor=(255,255,255));L=L.rotate(r,expand=1,resample=Image.BICUBIC)
def kirp(b):
  global R,L
  R=R.crop(b);L=L.crop(b)
don(0,209);kirp(L.getbbox());W,H=L.size;kirp((0,0,int(W*.795),H));don(0,-57);kirp(L.getbbox())
k=L.width/560;b=np.array(L);P=(np.array([(85,150),(210,150),(260,270),(400,370),(425,385),(425,470),(510,490),(520,515),(495,548),(400,445),(300,385),(180,295),(138,276)],float)-10)*k
q=np.zeros(b.shape,np.uint8);cv2.fillPoly(q,[P.astype(int)],255)
C=cv2.morphologyEx(np.pad(b,120),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(121,121)))[120:-120,120:-120]
f=cv2.GaussianBlur(cv2.erode(cv2.bitwise_and(q,C),np.ones((3,3))),(0,0),1.2)
im=Image.fromarray(np.dstack([np.array(R),np.maximum(b,f)]));im=im.crop((0,0,int(im.width*.975),im.height));im.thumbnail((560,760),Image.LANCZOS)
im.resize((420,int(420*im.height/im.width)),Image.LANCZOS).save('/home/user/emreyukseltr.github.io/media/berber/makine.webp',quality=84,method=6)
o=Image.new('RGB',(600,620),'#422');o.paste(im,(10,10),im);o.save('../a/gk.png')
