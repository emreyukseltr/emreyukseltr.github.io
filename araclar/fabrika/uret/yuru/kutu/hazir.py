# ham (klein) kareleri → son renk/kesim/alfa, ek/ altına
import sys;sys.path.insert(0,'.')
import numpy as np,cv2,subprocess,os
from PIL import Image
from kutu import *
def renk(K,G,s=1/18,lo=.3,hi=1.7,p=.85):
    h,w=K.shape[:2];G=cv2.resize(G,(w,h),interpolation=cv2.INTER_AREA) if G.shape[0]>h else cv2.resize(G,(w,h),interpolation=cv2.INTER_CUBIC);b=lambda a:cv2.GaussianBlur(a,(0,0),w*s)+5;r=np.clip(b(G)/b(K),lo,hi)**p;return (K*r).clip(0,255)
oku=lambda f:np.asarray(Image.open(f).convert('RGB'),'f4')
def yaz(a,f,al=None):
    i=Image.fromarray(a.clip(0,255).round().astype('u1'))
    if al is not None:i.putalpha(Image.fromarray(al.clip(0,255).round().astype('u1')))
    i.save(f)

def renkL(K,G,s=1/24,ab=3):
    # ayrıntı K'dan, renk ve ışık dağılımı G'den (geometri aynı olmalı)
    h,w=K.shape[:2];G=cv2.resize(G,(w,h),interpolation=cv2.INTER_AREA);t=lambda a:cv2.cvtColor((a/255).astype('f4').clip(0,1),cv2.COLOR_RGB2LAB);k,g=t(K),t(G);b=lambda a,q:cv2.GaussianBlur(a,(0,0),q)
    L=k[...,0]*np.clip((b(g[...,0],w*s)+3)/(b(k[...,0],w*s)+3),.3,2);r=(L+4)/(g[...,0]+4);o=np.dstack([L,b(g[...,1],ab)*np.clip(r,.6,1.4),b(g[...,2],ab)*np.clip(r,.6,1.4)]).astype('f4');return cv2.cvtColor(o,cv2.COLOR_LAB2RGB).clip(0,1)*255
