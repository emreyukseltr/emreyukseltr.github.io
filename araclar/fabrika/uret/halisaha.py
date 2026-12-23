"""hali-saha: ca141697 gece sahası -> acik/koyu çifti (projektör yanıyor/sönük, bilgisayar ve telefon), d70c99b8 kuş bakışı -> ortadaki sahanın oyunculardan temizlenmiş hali, forma parçaları (kumaş ışığıyla üretilir), çim boyası maskesi"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,numpy as np,cv2
from PIL import Image
O=foto.R+'media/hali-saha/';os.makedirs(O,exist_ok=True);G='/tmp/ey/fab/g/'
def kay(a,ad,q=72,**k):Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+ad+'.webp',quality=q,method=6,**k)
A=np.asarray(foto.ac('ca141697').convert('RGB')).astype('f4');H,W=A.shape[:2]
def sonuk(a,L,uf,ol):
    """a: aydınlık kare, L: projektör yerleri, uf: ufuk satırı, ol: projektör yarıçapı"""
    h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype('f4');g=a.mean(2)
    # gökyüzü: yıldız ve ışık halelerini yerel gökyüzü rengiyle ört
    s=a.copy();sk=np.median(a[:int(uf*.45),int(w*.35):int(w*.65)].reshape(-1,3),0)
    m=np.zeros((h,w),'f4')
    for lx,ly in L:m=np.maximum(m,np.clip(1.25-np.hypot(x-lx,y-ly)/(ol*4.2),0,1))
    kn=np.clip(np.maximum(1-x/(w*.11),1-(w-x)/(w*.06)),0,1)*(y<uf*.75);m=np.maximum(m,kn*1.6).clip(0,1);m=(m*m*(3-2*m))[...,None]
    s=s*(1-m)+sk*m
    # direğin ucunda sönük armatür
    for lx,ly in L:cv2.rectangle(s,(int(lx-ol*.24),int(ly-ol*.1)),(int(lx+ol*.24),int(ly+ol*.1)),(62,56,78),-1)
    d=np.clip((y-uf+6)/26,0,1)[...,None];l=s.mean(2,keepdims=True)
    cim=(l*.62+s*.38)*np.array([.15,.21,.27]);gok=s*np.array([.52,.5,.62])
    o=gok*(1-d)+cim*d;return o
k=1800/W;D=cv2.resize(A,(1800,round(H*k)),interpolation=cv2.INTER_AREA);Ld=[(636*k,784*k),(2430*k,784*k)]
kay(D,'acik',58);kay(sonuk(D,Ld,1219*k,62*k*1.6),'koyu',56)
# telefon: 900x1700; gökyüzü yukarı uzar, çim aşağı yaklaşır
w,h=900,1700;s=1380/W;P=cv2.resize(A,(1380,round(H*s)),interpolation=cv2.INTER_AREA);P=P[:,240:1140];ph=P.shape[0];ust=250
C=np.zeros((h,w,3),'f4');C[ust:ust+ph]=P
seri=P[:40].mean(0);seri=cv2.GaussianBlur(seri[None],(0,0),40)[0];C[:ust]=seri[None]
r=np.random.default_rng(3);C[:ust]+=cv2.GaussianBlur(r.normal(0,6,(ust,w,1)).astype('f4'),(0,0),.8)[...,None]
b=np.linspace(0,1,120)[:,None,None];C[ust:ust+120]=C[ust:ust+120]*b+(seri[None]+0)*(1-b)
al=h-(ust+ph)+140;yk=int(al/.92);q=A[H-yk if yk<760 else H-760:];q=q[:, (W-int(w/.92))//2:(W+int(w/.92))//2];q=cv2.resize(q,(w,al),interpolation=cv2.INTER_AREA)
b=np.linspace(0,1,140)[:,None,None];t=C[ust+ph-140:ust+ph].copy();q*=(t.reshape(-1,3).mean(0)/q[:140].reshape(-1,3).mean(0));C[h-al:]=q;C[ust+ph-140:ust+ph]=t*(1-b)+q[:140]*b
Lm=[(636*s-240,784*s+ust),(2430*s-240,784*s+ust)];kay(C,'acik-m',56);kay(sonuk(C,Lm,1219*s+ust,62*s*1.6),'koyu-m',54);print('telefon lamba',[(round(a/w,3),round(b/h,3)) for a,b in Lm],'ufuk',round((1219*s+ust)/h,3),'| bilg lamba',[(round(a/1800,3),round(b/D.shape[0],3)) for a,b in Ld])
# kuş bakışı orta saha
S=np.asarray(foto.ac('d70c99b8').convert('RGB'));z=3596/1800;x0,x1,y0,y1=[int(v*z) for v in(664,1142,75,904)];S=S[y0:y1,x0:x1].copy();kx=lambda v:int(v*z)-x0;ky=lambda v:int(v*z)-y0
m=np.zeros(S.shape[:2],'u1')
for px,py,pr in((903,194,15),(819,238,13),(832,308,15),(956,313,12),(1022,377,13),(879,463,13),(821,474,15),(932,660,13),(980,692,15),(897,829,14),(937,915,20),(680,562,14),(688,632,12),(671,502,9),(656,592,10),(664,662,9),(660,712,14),(1108,944,1),(694,97,9),(700,63,13),(780,861,1)):cv2.circle(m,(kx(px),ky(py)),int(pr*z),255,-1)
# sarı çizgi: orta düşey + üst ve alt yatay -> komşu çimden kopya
f=S.astype('f4')
def ort(c0,c1,kay_):
    global f
    f[:,c0:c1]=f[:,c0+kay_:c1+kay_]
c=kx(902);ort(c-9,c+10,24)
f=cv2.inpaint(np.clip(f,0,255).astype('u1'),m,7,cv2.INPAINT_TELEA).astype('f4')
# yamalara çim dokusu
gr=S.astype('f4')-cv2.GaussianBlur(S.astype('f4'),(0,0),4);kr=np.roll(gr,(150,97),(0,1));mm=cv2.GaussianBlur(m.astype('f4')/255,(0,0),2)[...,None];f+=np.clip(kr,-22,22)*mm
r0=ky(487);f[r0-14:r0+15,kx(808):kx(834)]=f[r0-14:r0+15,kx(770):kx(770)+kx(834)-kx(808)]
f=np.clip(f*np.array([1.02,1.1,1.02])+np.array([0,4,0]),0,255);kay(f,'saha',70);print('saha',f.shape)
# forma
def forma(renk,seri,ad):
    n=560;m=np.zeros((n,n),'u1');p=np.array([[196,60],[232,78],[280,88],[328,78],[364,60],[420,84],[520,196],[442,262],[408,226],[404,300],[412,498],[280,508],[148,498],[156,300],[152,226],[118,262],[40,196],[140,84]],'i4');cv2.fillPoly(m,[p],255);m=cv2.GaussianBlur(m,(0,0),7);m=(m>127).astype('u1')
    d=cv2.GaussianBlur(cv2.distanceTransform(m,cv2.DIST_L2,cv2.DIST_MASK_PRECISE),(0,0),4);hgt=np.minimum(d/34,1);hgt=1-(1-hgt)**2;hgt*=17;y,x=np.mgrid[0:n,0:n].astype('f4');r=np.random.default_rng(5)
    for cx,cy,an,ln,amp in((190,300,.62,120,6),(380,300,-.62,120,6),(215,430,1.4,140,4),(350,440,1.75,140,5),(120,170,-.75,80,4),(440,170,.75,80,4)):
        u=(x-cx)*np.cos(an)+(y-cy)*np.sin(an);v=-(x-cx)*np.sin(an)+(y-cy)*np.cos(an)+10*np.sin(u/46+cx);hgt+=amp*np.exp(-(u/ln)**2*2)*np.exp(-(v/16)**2)
    hgt+=cv2.GaussianBlur(r.normal(0,1,(n,n)).astype('f4'),(0,0),22)*46;gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=5)/64;gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=5)/64
    N=np.dstack([-gx,-gy,np.full_like(gx,1.)]);N/=np.linalg.norm(N,axis=2,keepdims=True);L=np.array([-.45,-.62,.64]);L/=np.linalg.norm(L);l=np.clip(N@L,0,1);sh=.42+.86*l;sh*=1+.035*np.sin(x*1.9)*np.sin(y*1.9)
    c=np.array(renk,'f4')[None,None]*np.ones((n,n,1));q=np.array(seri,'f4');kol=(((x<96)|(x>464))&(y>150))|0>0
    e=((np.abs((x-40)*.70+(y-196)*-.0)<0));yan=(d<200)&(((np.abs(x-280)>104)&(y>236)&(np.abs(x-280)<116)));yk=(np.hypot(x-280,(y-46)*1.5)<74)&(np.hypot(x-280,(y-40)*1.5)>0)
    # kol ağzı şeridi: kol ucuna uzaklık
    a1=np.abs((x-40)*(262-196)-(y-196)*(118-40))/np.hypot(66,78);a2=np.abs((x-520)*(262-196)-(y-196)*(442-520))/np.hypot(66,78);sr=((a1<20)&(x<150))|((a2<20)&(x>410))|yan|yk;c=np.where(sr[...,None],q,c)
    o=np.clip(c*sh[...,None],0,255);al=cv2.GaussianBlur(m.astype('f4')*255,(0,0),1.1);im=Image.fromarray(np.dstack([o,al]).astype('u1'),'RGBA').resize((224,224),Image.LANCZOS);im.save(O+ad+'.webp',quality=82,method=6);return im
a=forma((255,112,38),(255,238,224),'forma-a');b=forma((236,238,246),(74,40,116),'forma-b');t=Image.fromarray(f[600:900,200:760].astype('u1')).convert('RGBA');t.alpha_composite(a,(20,30));t.alpha_composite(b,(290,30));t.convert('RGB').save(G+'f.png')
# çim boyası: saydamlık dokusu
T=A[1560:1960,900:1700].mean(2);T=T-cv2.GaussianBlur(T,(0,0),10);v=np.clip(.86+T/70,.18,1);v=cv2.resize(v,(400,200),interpolation=cv2.INTER_AREA);y=np.dstack([np.full((200,400,3),255.),v*255]).astype('u1');Image.fromarray(y,'RGBA').save(O+'boya.webp',quality=50,alpha_quality=50,method=6)
for n in('acik','koyu','acik-m','koyu-m','saha'):Image.open(O+n+'.webp').save(G+'h-'+n+'.png')
print({f:os.path.getsize(O+f)//1024 for f in os.listdir(O)})
