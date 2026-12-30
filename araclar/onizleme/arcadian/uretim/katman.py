# plan katmanları: taban + bölge ışıkları (screen ile eklenir). screen: 1-(1-a)(1-b) → b=1-(1-t)/(1-a)
import numpy as np,sys
from PIL import Image
from ton import film,srgb
O='wt/onizleme/arcadian/'
def yaz(a,ad,q=74,al=None):
    im=Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1'));im.save(O+ad,quality=q,method=6);return im
def plan(y,E=1.75):
    T=np.load(f'is/plan-{y}-taban.npy').astype('f4');a=np.clip(srgb(film(T*E*.95)),0,1);yaz(a,f'plan-{y}.webp',72);h,w=a.shape[:2];top=[a]
    for b in('loca','avize','kose','buyuk'):
        L=np.load(f'is/plan-{y}-{b}.npy').astype('f4');t=np.clip(srgb(film(T*E*.95+L*E*.5)),0,1);d=np.clip(1-(1-t)/np.maximum(1-a,1e-3),0,1);d=np.where(d<.012,0,d)
        yaz(d,f'plan-{y}-{b}.webp',68);top.append(1-(1-a)*(1-d))
    Image.fromarray((np.vstack([np.hstack([top[0],top[1]]),np.hstack([top[2],top[4]])])*255).astype('u1')).resize((1500,round(1500*h/w))).save(f'is/pk-{y}.jpg',quality=88)
if __name__=="__main__":
  for y in sys.argv[1:]:plan(y)
