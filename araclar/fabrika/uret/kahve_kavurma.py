"""kahve-kavurma görselleri: çekirdek fotoğrafı (8653101d), kimlik haritası (her çekirdeğe bir sayı) ve yumuşak maske.
Kimlik haritası SAM 2.1 ile çıkarıldı (44 px ızgara nokta + elle 27 nokta), birleşmiş hâli: /tmp/ey/yp/kahve/id2.npy → media'daki kimlik.webp'den de okunabilir.
python3 -I araclar/fabrika/uret/kahve_kavurma.py"""
import sys,os,json
H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H+'..');M=H+'../../../media/kahve-kavurma/'
import numpy as np,cv2,foto
from PIL import Image
W,Y=1600,1060;im=foto.ac('8653101d').convert('RGB').resize((W,Y),Image.LANCZOS);a=np.asarray(im).astype('f4')
f='/tmp/ey/yp/kahve/id2.npy'
if os.path.exists(f):
    I=np.load(f)
    # ortadaki iki büyük çekirdek ikişer parça çıkmıştı: birleştir
    for P in(((620,520),(760,520),(660,620),(700,600),(740,590),(600,560),(640,480+60),(790,500)),((600,800),(670,850),(585,740),(690,760),(650,930),(610,900))):
        s={int(I[y,x]) for x,y in P if I[y,x]};k=np.isin(I,list(s)).astype('u1');n,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((9,9),'u1')));k=(l==1+np.argmax(st[1:,4])).astype('u1')
        c,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);k[:]=0;cv2.fillPoly(k,[cv2.convexHull(max(c,key=cv2.contourArea))],1);print(s,k.sum());I[k>0]=min(s)
else:I=np.asarray(Image.open(M+'kimlik.webp').convert('RGB'))[...,0]
# sıkı numara ver, çok küçük parçaları komşuya kat
G0=np.array([143,92,58.]);OR=lambda q,t:np.maximum(np.median(q,0)*min(1,t/4000)+G0*.8*(1-min(1,t/4000)),G0*.62)   # küçük parçada genel renk
u=[i for i in np.unique(I) if i and (I==i).sum()>200];J=np.zeros_like(I);B=[]
for n,i in enumerate(u,1):
    k=I==i;J[k]=n;y,x=np.nonzero(k);t=k.sum();h=x.min()<2 or y.min()<2 or x.max()>W-3 or y.max()>Y-3
    q=a[k];B.append([round(float(x.mean())/W,4),round(float(y.mean())/Y,4),round(float(max(x.max()-x.min(),y.max()-y.min()))/2/W*1.25,4),*[round(float(v)/255,3) for v in OR(q,t)],int(t>9000 and not h)])
m=cv2.GaussianBlur((J>0).astype('f4'),(0,0),1.1);e=np.zeros((Y,W,3),'u1');e[...,0]=J
Image.fromarray(e).save(M+'kimlik.webp',lossless=True,method=6,quality=100);im.save(M+'cekirdek.webp',quality=80,method=6);Image.fromarray((m*255).astype('u1')).resize((W//2,Y//2),Image.LANCZOS).save(M+'maske.webp',quality=70)
open(H+'../s/kahve-kavurma.cekirdek.json','w').write(json.dumps(B,separators=(',',':')))
for x in sorted(os.listdir(M)):print(x,os.path.getsize(M+x)//1024,'KB')
print(len(B),'çekirdek',sum(b[6] for b in B),'sıçrayan')
