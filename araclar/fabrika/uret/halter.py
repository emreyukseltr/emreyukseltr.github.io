"""spor-salonu: 7a2c5e44 halter -> plakasız zemin + çubuk (sağa uzatılır), plaka kesimi 6 renkte, yay"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,zk,numpy as np,cv2
from PIL import Image
O=foto.R+'media/spor-salonu/';os.makedirs(O,exist_ok=True);G='/tmp/ey/fab/hl/'
im=foto.ac('7a2c5e44').convert('RGB');k=2000/5184;im=im.resize((2000,round(3456*k)),Image.LANCZOS);A=np.asarray(im)
ac=4.93;M=cv2.getRotationMatrix2D((1400,690),ac,1);M[0,2]+=60;M[1,2]+=40
D=cv2.warpAffine(A,M,(2200,1460),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
X0,Y0,GW,GH=100,130,2500,1160
F=D.astype('f4');rng=np.random.default_rng(4)
# zemin: 1515'ten sağı, soldaki zeminin aynalanmışı
T=np.zeros((1460,2600,3),'f4');T[:,:2200]=F
def ayna(eksen,x):
    a=eksen-(x-1515);lo,hi=845,eksen;L=hi-lo;b=(hi-a)%(2*L);return hi-np.where(b>L,2*L-b,b)
xs=np.arange(1500,2600);s1=ayna(1514,xs).astype(int);s2=ayna(1450,xs).astype(int);w=np.clip((xs-1530)/90,0,1)[None,:,None]
Z=F[:,np.clip(s1,845,1514)]*(1-w)+F[:,np.clip(s2,845,1450)]*w
Zc=F[:,np.clip(s2,845,1450)];Z[600:850]=Zc[600:850]  # bilezik aynalanmasın
# çubuk aynadan silinsin: üstteki zeminden doldur
b0,b1=676,790;h=b1-b0;Z[b0:b1]=(Z[b0-h:b0][::-1]*np.linspace(1,0,h)[:,None,None]+Z[b1:b1+h][::-1]*np.linspace(0,1,h)[:,None,None])*.8
T[:,1514:]=Z[:,14:]
# bilezik kenarı fotoğraftan kalsın
T[630:830,1500:1522]=F[630:830,1500:1522]
# kovan (plakaların geçtiği kalın boru)
pr=F[664:796,1990:2040].mean(1);n=cv2.GaussianBlur(rng.normal(0,1,(132,1090)).astype('f4'),(0,0),sigmaX=26,sigmaY=.7);n/=n.std();ince=cv2.GaussianBlur(rng.normal(0,1,(132,1090)).astype('f4'),(0,0),.8);ince/=ince.std()
kov=pr[:,None,:]*(1+n[...,None]*.05+ince[...,None]*.02);y=np.arange(664,796);a=np.clip(np.minimum((y-672)/4,(787-y)/4),0,1)[:,None,None]
sh=np.ones((1460,1),'f4');yy=np.arange(1460);sh[:,0]=1-.55*np.exp(-np.clip(yy-778,0,None)/38.)*(yy>770);T[770:930,1522:]*=sh[770:930,None]
bol=T[664:796,1510:2600];T[664:796,1510:2600]=bol*(1-a)+kov*a
T[630:830,1500:1518]=F[630:830,1500:1518];T[674:786,1516:1540]*=np.linspace(.3,1,24)[None,:,None]
Z0=np.clip(T[Y0:Y0+GH,X0:X0+GW],0,255).astype('u1');Image.fromarray(Z0).save(G+'zemin.jpg',quality=92)
Zs=cv2.bilateralFilter(Z0,5,26,2);Image.fromarray(Zs).resize((1900,882),Image.LANCZOS).save(O+'zemin.webp',quality=46,method=6)
Image.fromarray(Zs[:,800:]).resize((1000,682),Image.LANCZOS).save(O+'zemin-m.webp',quality=44,method=6)
# plaka
def cok(p,H=1460,W=2200):
    m=np.zeros((H*4,W*4),'u1');cv2.fillPoly(m,[np.round(np.array(p,'f4')*4).astype('i4')],255);return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
pm=cok([(1556,212),(1716,209),(1725,214),(1728,226),(1728,1228),(1722,1240),(1566,1243),(1552,1234),(1541,1205),(1529,1110),(1521,950),(1519,700),(1523,450),(1533,290),(1545,220)]);pm=cv2.GaussianBlur(pm,(0,0),1.1)
x0,x1,y0,y1=1512,1734,200,1252;P=F[y0:y1,x0:x1];pa=pm[y0:y1,x0:x1];L=P.mean(2)/255
# sağ kenardaki karanlık yarık: sağ plakanın temiz kenarını taşı
R=F[y0:y1,1900:1936].mean(2)/255
L=cv2.bilateralFilter(L.astype('f4'),5,.05,2);yk=(1-np.clip((np.arange(y1-y0)-520)/520,0,1)*.0)
def renk(c,ad,en,cap):
    c=np.array(c,'f4');c=c*.9+c.mean()*.1;k=np.clip(L,0,1)**.62;k=k/np.percentile(k[pa>.9],96)
    dik=np.linspace(0,1,y1-y0)[:,None];k=k*(1.04-.2*dik)+rng.normal(0,.022,k.shape);kol=c*np.clip(k,0,1.02)[...,None]*1.04;par=np.clip((k-.86)/.3,0,1)[...,None]**1.4;kol=kol*(1-par*.6)+np.array([255,255,255.])*par*.6
    kol+=c*.03;a=np.dstack([np.clip(kol,0,255),pa*255]).astype('u1');w=round(en);h=round((y1-y0)*cap);im=Image.fromarray(a,'RGBA').resize((w,h),Image.LANCZOS);im.save(O+'p'+ad+'.webp',quality=74,method=6);return im
gol=cv2.GaussianBlur(cv2.copyMakeBorder(cv2.resize(pa,(111,526)),40,40,40,40,cv2.BORDER_CONSTANT),(0,0),13);Image.fromarray(np.dstack([gol*0]*3+[gol*200]).astype('u1'),'RGBA').save(O+'golge.webp',quality=40,method=6);print('golge',gol.shape)
PL=[('25',(196,28,40),208,1.),('20',(30,84,182),182,1.),('15',(240,178,22),150,1.),('10',(28,136,74),118,1.),('5',(226,226,222),74,.52),('2',(196,28,40),56,.42),('1',(120,124,128),44,.34)]
S=[renk(c,a,e,r) for a,c,e,r in PL]
# yay (kilit)
ym=np.asarray(zk.maske(Image.fromarray(D),[(1965/2200,740/1460),(1988/2200,900/1460),(1975/2200,1070/1460),(2030/2200,1000/1460)],[(2060/2200,730/1460),(1900/2200,900/1460),(2010/2200,1150/1460),(1995/2200,1000/1460)],kutu=(1930/2200,655/1460,2042/2200,1084/1460))).astype('f4')/255
yy0,yy1,yx0,yx1=652,1086,1930,2044;q=F[yy0:yy1,yx0:yx1];ql=q.mean(2);ark=cv2.GaussianBlur(ql,(0,0),12);tel=np.clip((ql-52)/45,0,1);tel[:150]=0
ya=np.zeros(ql.shape,'f4');ya[150:]=tel[150:]*cv2.dilate(ym[yy0+150:yy1,yx0:yx1],np.ones((7,7)));ya[:150]=ym[yy0:yy0+150,yx0:yx1]
Image.fromarray(np.dstack([np.clip(q*1.08,0,255),ya*255]).astype('u1'),'RGBA').save(O+'yay.webp',quality=82,method=6)
# bakış: dolu halter
d=Image.open(G+'zemin.jpg').convert('RGBA');x=1521-X0;cy=(212+1241)/2-Y0
for i in(0,1,2,3,4,5):
    im=S[i];d.alpha_composite(im,(round(x-6*im.width/222),round(cy-im.height/2)));x+=im.width*(209/222)
y=Image.open(O+'yay.webp');d.alpha_composite(y,(round(x)-4,yy0-Y0));d.convert('RGB').save(G+'dolu.jpg',quality=90)
print({f:os.path.getsize(O+f)//1024 for f in os.listdir(O)})
