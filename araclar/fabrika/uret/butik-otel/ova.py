# ova.py saat : odanın kapısından görünen ufkun altına terastaki ovayı yerleştirir (deniz gibi görünmesin). ham/sSS.png → ham/sSSo.png
import sys,numpy as np
from PIL import Image,ImageFilter
import katman as K
T={'gece':((.10,.20,.44),.10,(22,62,128),.7),'06':((.60,.70,.98),.14,(176,172,206),.72),'10':((.90,1.0,.82),.10,(196,212,222),.1),'14':((1.05,1.06,1.02),.36,(228,228,220),.2),'18':((1.12,.80,.52),.10,(240,160,96),0)}
def band(sa,w,h,al=None):
    t=np.asarray(Image.open('ham/teras1.png').convert('RGB').crop((0,204,896,299)).resize((round(896*h/95),h),Image.LANCZOS),'f4');c,b,s,ds=T[sa];t=t*(1-ds)+t.mean(2,keepdims=True)*ds;t=t*np.array(c);k=np.linspace(1,0,h)[:,None,None]**1.3;t=t*(1-b)+np.array(s)*b;t=t*(1-.7*k)+np.array(s)*.7*k
    n=t.shape[1];o=(n-w)//2
    if w<=n:return t[:,o:o+w]
    X=np.abs((np.arange(w)-(w-n)//2)%(2*n));X=np.where(X<n,X,2*n-1-X);return t[:,X]
def yap(sa,kay,cik,y0=266,y1=299,P=None,x0=372,x1=540):
    a=np.asarray(Image.open(kay).convert('RGB'),'f4').copy();H,W=a.shape[:2];m=np.asarray(K.maske(P or K.OP,W,H,4,.6),'f4')[...,None]/255
    r=a.copy();r[y0:y1,x0:x1]=band(sa,x1-x0,y1-y0);v=np.zeros((H,W,1),'f4');v[y0:y1]=1;v[y0]=.5
    m=m*v
    if P is None:
        g=np.maximum(np.asarray(K.maske([(373.5,250),(392.3,250),(392.3,310),(373.5,310)],W,H,4,.6),'f4'),np.asarray(K.maske([(529.5,250),(536.5,250),(536.5,310),(529.5,310)],W,H,4,.6),'f4'))[...,None]/255*v*.8;m=np.maximum(m,g)
    if sa=='gece':  # ovadaki uzak köy ışıkları
        g=np.random.default_rng(7);k=W/896;q=np.zeros((H,W,3),'f4');Y,X=np.mgrid[:H,:W]
        for i in range(46):
            t=g.random()**1.7;y=y0+1.5+t*(y1-y0-9);x=x0+22+g.random()*(x1-x0-44);p=(.35+.65*g.random())*(1 if t<.5 else .8);w=.42+.25*t
            q+=np.exp(-(((X-x)/w)**2+((Y-y)/(w*.8))**2)/2)[...,None]*np.array((255,186,104),'f4')*p
        r=r+q
    Image.fromarray((a*(1-m)+r*m).clip(0,255).astype('u1')).save(cik)
if __name__=='__main__':
    for sa in sys.argv[1:]:yap(sa,f'ham/s{sa}.png',f'ham/s{sa}o.png')
