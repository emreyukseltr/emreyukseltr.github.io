# npy toplamı -> png. python3 ton.py cikti.png poz a.npy b.npy
import sys,cv2,numpy as np
def film(x):x=np.maximum(x,0);return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
def srgb(x):return np.where(x<.0031308,x*12.92,1.055*np.maximum(x,1e-6)**(1/2.4)-.055)
if __name__=='__main__':
    p=float(sys.argv[2]);a=sum(np.load(f).astype('f4') for f in sys.argv[3:])*p
    cv2.imwrite(sys.argv[1],(srgb(film(a))[...,::-1]*255+.5).astype('u1'))
