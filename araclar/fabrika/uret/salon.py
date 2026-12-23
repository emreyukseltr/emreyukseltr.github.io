"""is-hukuku: fabrika salonu. Her çatı makası bir çalışma yılı. Çıktı: gun(-m).webp (aydınlık), harita(-m).webp (hangi piksel kaçıncı yıl, 8 = bir yıl), ilk(-m).webp (lambalar kapalı, ilk kare).
python3 uret/salon.py   (ölçüler 1000 piksel genişliğe göre; kaçış noktası 490,460)"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,zk,numpy as np
from PIL import Image,ImageFilter
M=foto.R+'/media/is-hukuku/' if not str(foto.R).endswith('/') else foto.R+'media/is-hukuku/'
o=foto.ac('df22d77b').convert('RGB');k=o.copy();k.thumbnail((2400,2400),Image.LANCZOS)
d=np.asarray(zk.derin(k).convert('L').resize((1000,667),Image.LANCZOS)).astype('f4');H,W=d.shape;y,x=np.mgrid[0:H,0:W].astype('f4')
hm=(d+11.7)/.214;hb=np.maximum.reduce([460-y,6.2*(y-470),.753*(490-x),.88*(x-490),np.full_like(d,17)])
a=np.clip((hm-62)/30,0,1);h=hm*a+np.minimum(hb,75)*(1-a)
t=np.clip((335/np.maximum(h,1)-1)/.525+1,0,31.8)
DENE=[int(v) for v in sys.argv[1:]]
def isik(f,T,Y):
    b=np.clip(Y+.95-T,0,1);b=b*b*(3-2*b)*(Y>0);b=np.maximum(b,.2*np.exp(-np.maximum(T-Y-.6,0)*.6)*(Y>0));p=.86+.14*np.cos((T-.45)*6.283)
    L=(f*[.3,.59,.11]).sum(-1,keepdims=True);n=(f*.35+L*.65)**1.25*[.2,.27,.4];w=f**1.35*[1.12,1.,.8]*p[...,None]
    return n+(w-n)*b[...,None]
def cikti(ku,ek,w):
    g=o.crop([round(v*6) for v in ku]);r=(w,round(w*g.height/g.width));g=g.resize(r,Image.LANCZOS)
    f=np.asarray(g).astype('f4')/255;yy=np.mgrid[0:r[1],0:r[0]][0]/r[1]*(ku[3]-ku[1])+ku[1]
    z=1-np.clip((yy-478)/150,0,1)**.8*.9;f=f*z[...,None];g=Image.fromarray((f*255).astype('u1'));g.save(M+f'gun{ek}.webp',quality=62,method=6)
    q=Image.fromarray(t).crop(ku);q=q.resize((round(q.width*(1 if ek=='' else 1.4)),round(q.height*(1 if ek=='' else 1.4))),Image.BICUBIC);q8=Image.fromarray(np.clip(np.asarray(q)*8,0,255).astype('u1'));q8.save(M+f'harita{ek}.webp',lossless=True,method=6)
    c=isik(f,np.asarray(q8.resize(r,Image.BICUBIC)).astype('f4')/8,0)
    Image.fromarray((np.clip(c,0,1)*255).astype('u1')).save(M+f'ilk{ek}.webp',quality=68,method=6)
    for Y in DENE:Image.fromarray((np.clip(isik(f,np.asarray(q8.resize(r,Image.BICUBIC)).astype('f4')/8,Y),0,1)*255).astype('u1')).save(f'/tmp/ey/fab/g/sal{ek}{Y}.png')
cikti((0,0,1000,666),'',2000);cikti((262,40,722,666),'-m',900)
print({f:os.path.getsize(M+f)//1024 for f in os.listdir(M)})
