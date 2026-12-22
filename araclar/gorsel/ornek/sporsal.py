import cv2,numpy as np,glob,colorsys
from PIL import Image,ImageFilter,ImageDraw
D='/home/user/emreyukseltr.github.io/media/spor/'
F=cv2.imread(glob.glob('foto/ham/*35c300ee*')[0]);k=F.shape[1]/900
q=np.float32([(262,84),(638,84),(900,485),(0,485)])*k
W,H=1400,1120;PH=375
P=cv2.warpPerspective(F,cv2.getPerspectiveTransform(q,np.float32([(0,0),(W,0),(W,PH),(0,PH)])),(W,PH),flags=cv2.INTER_AREA)

# dokular: aydınlatmayı düzle, üç parça üst üste (aynalı)
def duz(p):
    f=p.astype(float);b=cv2.GaussianBlur(f,(0,0),90);return np.clip(f/b*b.mean((0,1)),0,255)
P=duz(P);Z=np.zeros((H,W,3));y=0;i=0
for t in(P,P[:,::-1],P[::-1]):
    h=min(PH,H-y);Z[y:y+h]=t[:h];
    if y:Z[y-1:y+1]*=.72
    y+=h
Z=Z[:,:,::-1]
Z=Z.mean(2,keepdims=True)*.35+Z*.65;Z=Z/Z.mean((0,1))*np.array([205,178,146]);Z=Z
yy,xx=np.mgrid[:H,:W];v=1-.16*np.clip(np.hypot((xx/W-.5)/.75,(yy/H-.5)/.75),0,1)**2;Z*=v[...,None]
im=Image.fromarray(np.clip(Z,0,255).astype('uint8')).convert('RGBA')
def golge(o,a,x,y,dx,dy,bl,g):
    s=Image.new('L',o.size,0);s.paste(a.getchannel('A'),(int(x+dx),int(y+dy)));s=s.filter(ImageFilter.GaussianBlur(bl)).point(lambda v:int(v*g));o.alpha_composite(Image.merge('RGBA',[Image.new('L',o.size,v) for v in(38,20,14)]+[s]));l=Image.new('RGBA',o.size,(0,0,0,0));l.paste(a,(int(x),int(y)));o.alpha_composite(l)
# saksı
S=Image.open('st/spk/sak.jpg').convert('RGB');q=1130/500;cx,cy,r=(1609-1350)*q,171*q,143*q
a=Image.new('L',(S.width*2,S.height*2),0);ImageDraw.Draw(a).ellipse([(cx-r)*2,(cy-r)*2,(cx+r)*2,(cy+r)*2],fill=255);a=a.resize(S.size,Image.LANCZOS);S.putalpha(a);S=S.crop((int(cx-r-2),int(cy-r-2),int(cx+r+2),int(cy+r+2)))
S2=S.copy();px=np.asarray(S2).astype(float);px[...,:3]=np.clip(px[...,:3]*1.25+8,0,255);S=Image.fromarray(px.astype('uint8'),'RGBA')
for x,y,b,ro in((26,24,150,0),(1400-26-150,24,150,130)):
    t=S.rotate(ro,Image.BICUBIC).resize((b,b),Image.LANCZOS);golge(im,t,x,y,8,12,10,.5)
im=im.convert('RGB');im.save(D+'salon.webp',quality=70,method=6);im.resize((800,640),Image.LANCZOS).save(D+'salon-m.webp',quality=74,method=6)
rng=np.random.default_rng(1)
def mat(ad,c,w=160,h=368):
    n=rng.normal(0,1,(h*2,w*2));n=cv2.GaussianBlur(n,(0,0),1.2)*7;yy,xx=np.mgrid[:h*2,:w*2]
    d=(np.sin(xx*np.pi/3)*np.sin(yy*np.pi/3))*5;L=1.03-.09*(xx/(w*2))-.05*(yy/(h*2))
    b=np.array(c,float)[None,None]*L[...,None]+(n+d)[...,None]
    e=np.minimum(np.minimum(xx,w*2-1-xx),np.minimum(yy,h*2-1-yy));b*= (1-.22*np.clip(1-e/7,0,1))[...,None]
    m=Image.fromarray(np.clip(b,0,255).astype('uint8'));a=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(a).rounded_rectangle([0,0,w*2-1,h*2-1],22,fill=255);m.putalpha(a);m=m.resize((w,h),Image.LANCZOS)
    o=Image.new('RGBA',(w+40,h+40),(0,0,0,0));golge(o,m,20,20,3,5,5,.5);o.save(D+'mat-'+ad+'.webp',quality=80,method=6);return o
M={k:mat(k,c) for k,c in dict(bos=(236,226,212),sec=(212,72,24),a=(96,70,150),b=(62,104,140),c=(138,84,128),d=(78,120,112)).items()}
def ton(im,dh,ds=1,dv=1,mask=None):
    a=np.asarray(im);hsv=np.asarray(im.convert('RGB').convert('HSV')).astype(float);o=hsv.copy();o[...,0]=(hsv[...,0]+dh)%256;o[...,1]=np.clip(hsv[...,1]*ds,0,255);o[...,2]=np.clip(hsv[...,2]*dv,0,255)
    r=np.asarray(Image.fromarray(o.astype('uint8'),'HSV').convert('RGB')).astype(float);w=mask(hsv)[...,None];x=a.copy().astype(float);x[...,:3]=x[...,:3]*(1-w)+r*w;return Image.fromarray(x.astype('uint8'),'RGBA')
Y=Image.open('st/spk/yatan.png')
mor=lambda h:((h[...,0]>195)&(h[...,0]<250)&(h[...,1]>45)&(np.arange(h.shape[0])[:,None]<h.shape[0]*.64)).astype(float)
Y=ton(Y,0,.12,.75,mor)
gri=lambda h:((h[...,0]>120)&(h[...,0]<190)&(h[...,1]>18)&(np.arange(h.shape[0])[:,None]>h.shape[0]*.4)).astype(float)
def kisi(ad,im,w=None,h=None):
    k=(w/im.width) if w else h/im.height;im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS);o=Image.new('RGBA',(im.width+30,im.height+30),(0,0,0,0));golge(o,im,15,15,4,6,6,.55);o.save(D+'k-'+ad+'.webp',quality=82,method=6);print(ad,o.size);return o
A=Image.open('st/spk/adam.png');Sr=Image.open('st/spk/sari.png')
K=[kisi('1',Y,h=392),kisi('2',ton(Y,95,1.9,1,gri).transpose(Image.FLIP_LEFT_RIGHT),h=392),kisi('3',A,w=216),kisi('4',Sr,w=200)]
o=im.convert('RGBA');q=1.4
for i,(x,y) in enumerate([(x,y) for y in(272,466,660) for x in(140,380,620,860)]):
    t=M[['a','bos','c','b','bos','d','bos','a','sec','b','c','bos'][i]];o.alpha_composite(t.resize((int(200/200*140),int(408/200*140)),Image.LANCZOS),(int(x*q-70),int(y*q-143)))
    if i in(0,2,3,5,7,9,10):
        p=K[(i*3)%4].rotate(180 if (i*3)%4>1 else 0).resize([int(v*.7) for v in K[(i*3)%4].size],Image.LANCZOS);o.alpha_composite(p,(int(x*q-p.width/2),int(y*q-p.height/2)))
o.convert('RGB').save('st/k21.png')
