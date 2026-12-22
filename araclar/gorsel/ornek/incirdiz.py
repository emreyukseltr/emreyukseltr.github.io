import numpy as np
from PIL import Image,ImageFilter,ImageEnhance
Y=lambda k:Image.open('st/icu/'+k+'.png')
N=280
def don(im,a,w):
    im=im.rotate(a,Image.BICUBIC,expand=True);b=im.getbbox();im=im.crop(b);k=w/max(im.size);return im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
def koy(o,im,cx,cy,g=.5,d=(5,8),bl=7):
    x,y=int(cx-im.width/2),int(cy-im.height/2)
    s=Image.new('L',o.size,0);s.paste(im.getchannel('A'),(x+d[0],y+d[1]));s=s.filter(ImageFilter.GaussianBlur(bl)).point(lambda v:int(v*g))
    o.alpha_composite(Image.merge('RGBA',[Image.new('L',o.size,v) for v in(40,16,6)]+[s]));l=Image.new('RGBA',o.size,(0,0,0,0));l.paste(im,(x,y));o.alpha_composite(l)
def bos():return Image.new('RGBA',(N,N),(0,0,0,0))
def cik(im,s):
    p=Image.new('RGBA',(im.width+20,im.height+20),(0,0,0,0));p.paste(im,(10,10));im=p
    im.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(6)).point(lambda v:max(0,min(255,int((v-128)*6+128)))))
    a=np.asarray(im).astype(float);L=a[...,:3]@[.3,.59,.11]/255;ic=a[...,3]>200
    B=lambda z:np.asarray(Image.fromarray((np.where(ic,L,L[ic].mean())*255).astype('uint8')).filter(ImageFilter.GaussianBlur(z))).astype(float)/255
    Lb=B(2.6);G=B(14);n=(Lb-G)/.22
    h,w=L.shape;yy,xx=np.mgrid[:h,:w];kub=np.clip(1-((xx-w*.40)/(w*.52))**2-((yy-h*.46)/(h*.62))**2,0,1)
    t=np.clip(.22+.42*kub+n*.34,0,1);c=np.array([34,15,8])+t[...,None]*np.array([92,50,30])
    c+=(np.clip((n-.26)/.4,0,1)**1.5*np.clip(kub*1.6,0,1))[...,None]*np.array([96,82,72])
    pr=np.exp(-(((xx-w*.33)/(w*.13))**2+((yy-h*.55)/(h*.035))**2));c+=pr[...,None]*np.array([90,78,70])
    e=yy-(h*.40+np.sin(xx/w*7+s)*h*.035+np.sin(xx/w*15+s*2)*h*.014);m=np.clip(e/2.2,0,1);g=np.clip(1-np.abs(e+4)/7,0,1)*(e<0)
    a[...,:3]*=(1-g[...,None]*.45);a[...,:3]=a[...,:3]*(1-m[...,None])+c*m[...,None];a[...,:3]+=np.clip(1-np.abs(e-5)/4,0,1)[...,None]*30
    return Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
def tint(im,r,g,b,c=1.05):
    a=np.asarray(ImageEnhance.Contrast(im).enhance(c)).astype(float);a[...,0]*=r;a[...,1]*=g;a[...,2]*=b;x=np.asarray(im)[...,3];a[...,3]=x;return Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
def rec(im):
    import colorsys
    h=im.convert('RGB').convert('HSV');a=np.asarray(h).astype(float);H,S,V=a[...,0],a[...,1],a[...,2];m=((H>225)|(H<18))&(S>70)
    H=np.where(m,7+((H+30)%256-30)*.12,H);S=np.where(m,np.clip(S*1.05+18,0,255),S*.45);V=np.where(m,V*.66,V)
    o=Image.fromarray(np.dstack([H%256,S,V]).astype('uint8'),'HSV').convert('RGB').convert('RGBA');o.putalpha(im.getchannel('A'));return o
f=lambda k,a,w=214:don(Y(k),a,w)
C=[]
o=[]
for k,a in(('f2',20),('f4',0)):b=bos();koy(b,f(k,a),140,138);o.append(b)
C.append(o);o=[]
for k,a,c,ca in(('f3',40,'c1',15),('f1',90,'c2',55)):b=bos();koy(b,f(k,a,220),140,138);koy(b,don(Y(c),ca,136 if c=='c1' else 150),140,134,.75,(3,6),5);o.append(b)
C.append(o);o=[]
for k,a,L in(('f4',120,(('b1',20,108,136),('b4',-14,172,140))),('f2',200,(('b2',10,142,108),('b3',50,138,164)))):
    b=bos();koy(b,f(k,a,220),140,138)
    for q,ca,x,y in L:koy(b,don(Y(q),ca,122),x,y,.75,(3,6),5)
    o.append(b)
C.append(o);o=[]
for k,a,s in(('f1',-60,0.4),('f2',-10,2.6)):b=bos();koy(b,cik(f(k,a,218),s),140,138);o.append(b)
C.append(o);o=[]
for k,a in(('e1',0),('e3',0)):b=bos();koy(b,tint(f(k,a,206),1.02,.84,.7,1.12),140,138);o.append(b)
C.append(o);o=[]
for a in(0,140):b=bos();koy(b,rec(f('j',a,222)),140,138);o.append(b)
C.append(o);o=[]
for L in((('c1',0,94,98),('c2',70,188,112),('c1',160,136,190)),(('c2',-20,100,104),('c1',80,184,126),('c2',120,122,190))):
    b=bos()
    for q,a,x,y in L:koy(b,don(Y(q),a,116 if q=='c1' else 124),x,y,.6,(4,6),5)
    o.append(b)
C.append(o)
S=Image.new('RGBA',(N*7,N*2),(0,0,0,0))
for i,v in enumerate(C):
    for j,x in enumerate(v):S.paste(x,(i*N,j*N))
D='/home/user/emreyukseltr.github.io/media/incir/'
S.save(D+'urun.webp',quality=82,method=6)
# plise kagit kalip, ustten
M=600;yy,xx=np.mgrid[:M,:M].astype(float);X=(xx-M/2)/(M/2);Yy=(yy-M/2)/(M/2);r=np.hypot(X,Yy);t=np.arctan2(Yy,X);n=44
rng=np.random.default_rng(3);j=np.interp(t,np.linspace(-np.pi,np.pi,n+1),np.r_[rng.normal(0,.5,n),[0]])
w=np.cos(t*n+j);R=.955+.018*w
isik=-(X*.55+Yy*.83)/np.maximum(r,.01)
duv=np.clip((r-.70)/.25,0,1)
v=.80+.0*r
taban=.77-.14*np.clip((r-.45)/.25,0,1)
yan=.74+.2*duv+.085*w*np.clip(duv*2,0,1)-.10*isik*(1-duv*.4)
v=np.where(r<.70,taban-.05*isik*np.clip(r-.4,0,1),yan)
v=v-.12*np.exp(-((r-.70)/.02)**2);v+=.10*np.exp(-((r-R+.015)/.012)**2)
v+=rng.normal(0,.008,v.shape);v=np.clip(v,0,1.05)
al=np.clip((R-r)*M/2/1.5,0,1)
c=np.stack([v*252,v*226,v*222],-1);A=np.dstack([np.clip(c,0,255),al*255]).astype('uint8')
K=Image.fromarray(A,'RGBA').resize((280,280),Image.LANCZOS);K.save(D+'kap.webp',quality=84,method=6)
o=Image.new('RGB',(N*7,N*2),(90,35,72))
for i in range(7):
    for q in range(2):o.paste(K,(i*N,q*N),K)
o.paste(S,(0,0),S);o.save('st/k19.png')
import os;print(os.path.getsize(D+'urun.webp'),os.path.getsize(D+'kap.webp'))
