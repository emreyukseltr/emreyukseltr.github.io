import cv2,numpy as np
from PIL import Image,ImageEnhance
R='/home/user/emreyukseltr.github.io/media/'
im=cv2.imread('n/gulsap.png');ox,oy=400,2000
fon=cv2.GaussianBlur(im,(0,0),3).astype(np.float32)
lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2Lab)
bg=np.median(lab[2000:2300,600:1200].reshape(-1,3),0);uz=np.sqrt(((lab-bg)*[.55,1.3,1.3])**2@np.ones(3))
al=np.clip((uz-11)/12,0,1)
def yesil(L,a,b,k,kon):
    m=L.mean();n=np.dstack([np.clip(k+(L-m)*kon,2,97),np.full_like(L,a),np.full_like(L,b)]).astype(np.float32)
    d=np.clip(n[...,0:1]/50,.4,1.05);n[...,1:]*=d;return np.clip(cv2.cvtColor(n,cv2.COLOR_Lab2BGR)*255,0,255)
# sap: her satırı ortala
half=68;Y0,Y1=oy+332*4,oy+684*4;yy=np.arange(Y0,Y1);c=[]
for y in yy:
    m=int(ox+(396.5+(y-Y0)/4*(12/352))*4);w=al[y,m-64:m+64];ii=np.where(w>.55)[0];l=r_=64
    c.append(m-64+(np.median(ii) if len(ii)>30 else 64))
c=np.polyval(np.polyfit(yy,c,3),yy)
S=np.stack([lab[y,int(q)-half:int(q)+half,0] for y,q in zip(yy,c)]);A=np.stack([al[y,int(q)-half:int(q)+half] for y,q in zip(yy,c)])
g=np.clip((62-np.abs(np.arange(2*half)-half))/6,0,1);A=A*g
S=S.T[::-1].copy();A=A.T[::-1].copy();S=np.hstack([S,S[:,::-1]]);A=np.hstack([A,A[:,::-1]])
# ışık yönü bütün sapta aynı: satır ortalamasına yaklaştır
rm=(S*A).sum(1,keepdims=True)/np.maximum(A.sum(1,keepdims=True),1);S=rm*.75+ (S-S.mean())*.42+S.mean()*.25
B=yesil(S,-20,31,50,.75)
t=np.dstack([B,A*255]).astype(np.uint8);h=30;t=cv2.resize(t,(int(t.shape[1]*h/t.shape[0]),h),interpolation=cv2.INTER_AREA)
Image.fromarray(cv2.cvtColor(t,cv2.COLOR_BGRA2RGBA)).save(R+'cicekci/dal/sap.webp',quality=86,method=6);print('sap',t.shape)
# yaprak
P=(np.array([(492,866),(494,848),(504,822),(505,796),(516,765),(545,722),(566,698),(596,662),(640,654),(698,646),(706,668),(713,700),(713,724),(706,760),(692,792),(655,818),(600,840),(560,853),(530,850),(512,846),(500,862)],float)*4+[ox,oy]).astype(np.int32)
q=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(q,[P],255);x,y,w,h=cv2.boundingRect(P);q=cv2.GaussianBlur(q,(0,0),2.5)[y:y+h,x:x+w]/255.
a=np.minimum(q,al[y:y+h,x:x+w]);B=yesil(lab[y:y+h,x:x+w,0],-22,29,44,.95)
Y=cv2.resize(np.dstack([B,a*255]).astype(np.uint8),(150,int(150*h/w)),interpolation=cv2.INTER_AREA)
Y=Image.fromarray(cv2.cvtColor(Y,cv2.COLOR_BGRA2RGBA));Y.save(R+'cicekci/dal/yaprak.webp',quality=86,method=6);print('yaprak',Y.size)
s=Image.open('n/silecek.png');al2=s.getchannel('A');r=s.convert('RGB');n=np.asarray(r).astype(np.float32)/255;n=np.clip((n-.13)/.80,0,1)**1.12;r=Image.fromarray((n*255).astype(np.uint8));r=ImageEnhance.Color(r).enhance(1.18);r.putalpha(al2);r=r.crop(s.getbbox());print(r.size);r=r.resize((450,round(450*r.height/r.width)),Image.LANCZOS);r.save(R+'temizlik/silecek.webp',quality=88,method=6);print(r.size)
o=Image.new('RGB',(1500,520),(212,172,120));t=Image.open(R+'cicekci/dal/sap.webp');o.paste(t,(0,120),t);o.paste(t.resize((t.width*2,60)),(0,20),t.resize((t.width*2,60)));o.paste(Y,(200,0),Y);o.paste(r,(1000,20),r);o.save('sp.png')
