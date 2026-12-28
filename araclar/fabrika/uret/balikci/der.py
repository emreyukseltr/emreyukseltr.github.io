# derinlik düzeltmeleri (deneme boyunda, g/*z.png); son boyda da aynı işlev kullanılır
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
def genlet(a,n,x0=0,y0=0,x1=1,y1=1):
    """yakın cisimleri n piksel şişirir: gerilme cismin kenarında değil düz zeminde olur"""
    im=Image.fromarray(a.clip(0,255).astype('u1'));b=np.asarray(im.filter(ImageFilter.MaxFilter(n)).filter(ImageFilter.GaussianBlur(1)),'f4');h,w=a.shape;r=a.copy();s=np.s_[int(y0*h):int(y1*h),int(x0*w):int(x1*w)];r[s]=np.maximum(a[s],b[s]);return r
def duz(a,x0,y0,x1,y1,p):
    h,w=a.shape;a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]=p*255;return a
def cok(a,P,p):
    h,w=a.shape;im=Image.fromarray(a.clip(0,255).astype('u1'));d=ImageDraw.Draw(im)
    for q in P:d.polygon([(x*w,y*h) for x,y in q],fill=round(p*255))
    return np.asarray(im,'f4').copy()
def iskele(a):
    b=genlet(a,13,0,.55,.42,1);b=genlet(b,13,.6,.55,1,1);return b
def salon(a):
    a=genlet(a,7,0,.45)
    return cok(a,[[(x-.029,.38),(x-.029,.345),(x-.009,.295),(x+.009,.295),(x+.029,.345),(x+.029,.38)] for x in (.427,.5045,.586)],.169)
def tezgah(a):
    return cok(a,[[(x-.066,.205),(x-.066,.17),(x-.03,.06),(x+.03,.06),(x+.066,.17),(x+.066,.205)] for x in (.27,.505,.735)],.49)
if __name__=='__main__':
    for n,f in (('iskele',iskele),('salon',salon),('tezgah',tezgah)):
        import os
        if not os.path.exists(f'g/{n}z0.png'):os.rename(f'g/{n}z.png',f'g/{n}z0.png')
        Image.fromarray(f(np.asarray(Image.open(f'g/{n}z0.png').convert('L'),'f4').copy()).clip(0,255).astype('u1')).save(f'g/{n}z.png')
