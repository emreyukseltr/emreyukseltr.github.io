"""bal: fotoğraf (geniş ve telefon kırpımı) + yükseklik haritası -> media/bal. python3 uret/bal_web.py"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import numpy as np,cv2,foto
from PIL import Image
K='/tmp/ey/yp/bal/';M=foto.R+'media/bal/';os.makedirs(M,exist_ok=True)
def y(a,ad,q,**k):a.save(M+ad+'.webp',quality=q,method=6,**k);print(ad,a.size,os.path.getsize(M+ad+'.webp')//1024)
m=np.asarray(foto.ac('c49ac772').convert('RGB').resize((3000,2000),Image.LANCZOS)).astype('f4')/255
m=((m-.055)/.93).clip(0,1);m=m+.22*(m*m*(3-2*m)-m);l=m.mean(2,keepdims=True);m=(l+(m-l)*1.13)*np.array([1.03,1.0,.985]);m=(m.clip(0,1)*255).astype('u1')
m=cv2.fastNlMeansDenoisingColored(m,None,2,3,5,11);a=Image.fromarray(m)
y(a.crop((320,0,3000,2000)).resize((2010,1500),Image.LANCZOS),'tabak-g',72);y(a.crop((260,0,2000,2000)).resize((1131,1300),Image.LANCZOS),'tabak-t',72)
d=cv2.imread(K+'derin.png',0).astype('f4');d=d[28:982,90:1044];d=cv2.GaussianBlur(d,(0,0),1.6);r=np.hypot(*(np.mgrid[0:954,0:954]-477.))
t=np.percentile(d[(r<420)&(r>330)],8);u=np.percentile(d,99.5);d=((d-t)/(u-t)).clip(0,1)
X=(np.mgrid[0:954,0:954][1]-460)/300.;Y=(np.mgrid[0:954,0:954][0]-450)/300.
ust=d>.62;d=np.where(ust,.90+(d-.90)*.10-(X*X+Y*Y)*.022-X*.028-Y*.050,cv2.GaussianBlur(d,(0,0),7)*.88)  # üst neredeyse düz, hafif kubbe, öne eğik
g=cv2.GaussianBlur(cv2.cvtColor(cv2.resize(m,(1500,1000)),cv2.COLOR_RGB2GRAY)[28:982,90:1044].astype('f4'),(0,0),2);g=g-cv2.GaussianBlur(g,(0,0),14)  # krebin kabartısı akışı bozsun
d=(d*.93+.035+(g/255*.10)*(d>.6)).clip(0,1);y(Image.fromarray((d*255).astype('u1')).resize((400,400),Image.LANCZOS),'yuk',90)
for i in range(3):
    if os.path.exists(K+f'kepce-{i}.png'):y(Image.open(K+f'kepce-{i}.png'),f'kepce-{i}',86,alpha_quality=92)
g=Image.open(K+'kepce-0.png').split()[3].resize((225,225),Image.LANCZOS);g=np.asarray(g).astype('f4');g=cv2.GaussianBlur(g,(0,0),7)*.52;g*=np.clip(np.minimum.outer(np.minimum(np.arange(225),224-np.arange(225)),np.full(225,999))/14.,0,1)*np.clip(np.minimum(np.arange(225),224-np.arange(225))/14.,0,1)[None];z=np.zeros((225,225,4),'u1');z[...,3]=g.clip(0,255);z[...,2]=14;y(Image.fromarray(z,'RGBA'),'golge',60)
for a in 'gt':
    if os.path.exists(K+f'kavanoz-{a}.png'):y(Image.open(K+f'kavanoz-{a}.png').convert('RGB'),'kavanoz-'+a,84)
