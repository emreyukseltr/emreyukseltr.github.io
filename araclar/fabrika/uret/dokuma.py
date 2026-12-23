"""perde: döşenebilir keten dokusu (iplik iplik), media/perde/dokuma.webp"""
import numpy as np,os
from PIL import Image
N=512;S=4;K=N//S;r=np.random.default_rng(7)
def gur(sx,sy):
    a=np.fft.rfft2(r.normal(size=(N,N)));fy=np.fft.fftfreq(N)[:,None];fx=np.fft.rfftfreq(N)[None];b=np.fft.irfft2(a*np.exp(-2*np.pi**2*((fx*sx)**2+(fy*sy)**2)),(N,N));return b/b.std()
y,x=np.mgrid[0:N,0:N].astype('f4');ix=(x//S).astype(int);iy=(y//S).astype(int);u=(x%S+.5)/S-.5;v=(y%S+.5)/S-.5
yat=gur(26,.6)*.5+np.roll(r.normal(size=K),0)[iy]*.55;dik=gur(.6,26)*.5+r.normal(size=K)[ix]*.45
ust=((ix+iy)%2==0);h=np.where(ust,np.cos(u*np.pi*.92)*(1+.10*dik),np.cos(v*np.pi*.92)*(1+.13*yat));boy=np.where(ust,np.cos(v*np.pi*.7),np.cos(u*np.pi*.7))
t=.56+.36*h*(.6+.4*boy)+.035*np.where(ust,dik,yat)+.012*gur(1,1);t=np.clip(t,0,1);t=(t-t.mean())*.62+.9
Image.fromarray(np.clip(t*255,0,255).astype('u1')).convert('RGB').save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../media/perde/dokuma.webp'),quality=62,method=6);print(t.min(),t.max(),t.mean())
