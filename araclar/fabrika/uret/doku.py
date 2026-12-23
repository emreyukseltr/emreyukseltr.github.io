"""Fotoğraftan dikişsiz, nötr kumaş dokusu: python3 doku.py <kimlik> x,y,en,boy <çıktı> [en] [güç] [ortalama]"""
import sys,os,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import foto
from PIL import Image
k,b,o=sys.argv[1:4];G=int(sys.argv[4]) if len(sys.argv)>4 else 420;gc=float(sys.argv[5]) if len(sys.argv)>5 else 1;ort=float(sys.argv[6]) if len(sys.argv)>6 else 228
x,y,w,h=map(int,b.split(','));p=int(min(w,h)*.22);a=np.asarray(foto.ac(k).crop((x,y,x+w+p,y+h+p)).convert('L'),'f4');a-=cv2.GaussianBlur(a,(0,0),min(w,h)*.06)
def dik(a,n,p):   # sağ taşmayı sola yumuşatarak bindir (güç korunumlu)
    t=np.linspace(0,1,p,dtype='f4')[None];r=a[:,:n].copy();r[:,:p]=a[:,:p]*np.sqrt(t)+a[:,n:n+p]*np.sqrt(1-t);return r
a=dik(a,w,p);a=dik(a.T,h,p).T;a*=14/a.std()*gc;a=np.clip(ort+a,0,255).astype('u1')
im=Image.fromarray(a).resize((G,round(G*h/w)),Image.LANCZOS).convert('RGB');im.save(o,quality=66,method=6);print(im.size,os.path.getsize(o)//1024,'KB')
t=Image.new('RGB',(im.width*2,im.height*2));[t.paste(im,(i*im.width,j*im.height)) for i in(0,1) for j in(0,1)];t.save('/tmp/ey/fab/doku.png')
