# numpy ile kutu iz düşümü: kare(resimler,[planes],of,oy,g) kamerayı (cz,cy,g) → görüntü ; ayna=1: resim dışı yerler aynalanır
import numpy as np,cv2
from kutu import F,IA
def bak(im,Y,dz,dy,W,H,g=1,ga=1,ayna=False,iac=None,ia=None,mx=None):
    """im: kaynak (HxWx3/4 float), Y: kaynağın düzlemleri (resim koordinatında), kamera kaynağa göre dz ileri dy yukarı; g: çıktının görüş katı; iac: çıktı oranı"""
    ia=ia or IA;iac=iac or IA
    u=(np.arange(W)+.5)/W;v=(np.arange(H)+.5)/H;dx=((2*u-1)*F*iac*g)[None].repeat(H,0);dyy=((1-2*v)*F*g)[:,None].repeat(W,1)
    # ışın: P=(dx,dyy,1)*t + (0,dy,dz); düzlem n·P=1
    t=np.full((H,W),1e9)
    for a,b,c in Y:
        nx=b/2/(F*ia);ny=-c/2/F;nz=a+b/2+c/2;p=nx*dx+ny*dyy+nz;q=1-ny*dy-nz*dz
        with np.errstate(all='ignore'):s=q/p
        t=np.where((p>1e-6)&(s>0)&(s<t),s,t)
    X=dx*t;Yy=dyy*t+dy;Z=t+dz;Zs=np.where(Z>.02,Z,.02);U=(X/(Zs*F*ia)+1)/2;V=(1-Yy/(Zs*F))/2
    h,w=im.shape[:2];dis=(U<0)|(U>1)|(V<0)|(V>1)|(Z<=.02)
    if ayna:U=np.abs(((U+1)%2)-1);V=np.abs(((V+1)%2)-1)
    r=cv2.remap(im,(U*w-.5).astype('f4'),(V*h-.5).astype('f4'),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return r,dis
