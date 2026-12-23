"""dugun-fotografcisi görselleri: odak sahneleri (foto + derinlik haritası) ve objektif halkası kareleri.
python3 -I araclar/fabrika/uret/dugun_fotografcisi.py <d1..d3.png ve d1d..d3d.png klasörü> <halka kareleri klasörü>
Harita iki katlı: üst yarı derinlik (açık = yakın; kişiler SAM ile tek katman yapılır, yoksa el ile yüz ayrı ayrı bulanır), alt yarı ışık kaynakları (alev, kıvılcım)."""
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H+'..');G,K=sys.argv[1]+'/',sys.argv[2]+'/';H+='../../../media/dugun-fotografcisi/'
import numpy as np,cv2,zk
from PIL import Image
def bilgi(p):print(os.path.basename(p),Image.open(p).size,os.path.getsize(p)//1024,'KB',flush=True)
# katmanlar: [noktalar, eksi noktalar, kutu]; ışık: aranacak kutular (x0,y0,x1,y1)
Z={1:([[[(.42,.68),(.45,.55),(.33,.68),(.385,.81)],[(.56,.9)],(.26,.48,.52,1)],[[(.54,.6),(.56,.9),(.53,.75)],[(.42,.66)],(.46,.5,.66,1)]],[(0,0,.45,.5),(.6,.12,.83,.37),(.76,.46,.81,.54),(.96,.33,1,.42),(.65,.6,.7,.67),(.54,.48,.58,.53),(0,.58,.03,.64)]),
 2:([[[(.45,.62),(.47,.54),(.44,.95)],[(.55,.7)],(.32,.48,.52,1)],[[(.55,.55),(.55,.7),(.55,.92)],[(.45,.62)],(.49,.49,.6,1)],[[(.435,.32)],[],(.37,.25,.5,.42)],[[(.755,.36)],[],(.71,.28,.81,.44)]],[]),
 3:([[[(.29,.35),(.31,.2),(.37,.68),(.36,.45)],[(.22,.58)],(.03,.15,.45,.9)],[[(.22,.58),(.2,.78),(.18,.5)],[(.36,.6)],(.1,.44,.31,.92)],[[(.73,.55),(.75,.32),(.76,.15),(.62,.72)],[(.755,.75)],(.49,.08,.91,.88)],[[(.755,.7),(.757,.56)],[],(.73,.42,.78,.88)]],[(.08,.53,.105,.61),(.44,.57,.47,.67),(.74,.42,.77,.52),(.31,.93,.36,.99),(.86,.83,.9,.89),(.96,.83,1,.88)])}
for n in Z:
    i=Image.open(f'{G}d{n}.png').convert('RGB');d=np.asarray(Image.open(f'{G}d{n}d.png').convert('L').resize((900,600),Image.LANCZOS)).astype('f4');q=i.resize((1200,800),Image.LANCZOS);t=np.zeros((600,900),'f4')
    if n==3:d=255*(d/255)**.62  # sofradakiler birbirine yakın: aralarını aç
    for a,e,k in Z[n][0]:
        m=np.asarray(zk.maske(q,a,e,k).resize((900,600),Image.BILINEAR)).astype('f4')/255;ic=m>.5;md=float(np.median(d[ic]));g=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))),(0,0),.8);d=d*(1-g)+g*(md+.3*np.clip(d-md,-30,30));t=np.maximum(t,m);print(n,k,'katman %',round(ic.mean()*100,1),'derinlik',round(md))
    y=np.asarray(i.resize((900,600),Image.LANCZOS)).max(2).astype('f4');s=np.zeros_like(y)
    for a,b,c,e in Z[n][1]:s[int(b*600):int(e*600),int(a*900):int(c*900)]=1
    m=cv2.GaussianBlur(np.clip((y-215)/35,0,1)*s*(1-(t if n<3 else 0)),(0,0),1)
    i.resize((1560,1040),Image.LANCZOS).save(H+f's{n}.webp',quality=80,method=6);bilgi(H+f's{n}.webp')
    Image.fromarray(np.vstack([d,m*255]).clip(0,255).astype('u1')).convert('RGB').save(H+f's{n}d.webp',quality=88,method=6);bilgi(H+f's{n}d.webp')
h=[Image.open(f'{K}h{i}.png') for i in range(8)];h[0].save(H+'halka.webp',quality=86,method=6,alpha_quality=80);bilgi(H+'halka.webp')
o=Image.new('RGBA',(1600,8*116))
for i,x in enumerate(h):o.paste(x.crop((0,190,1600,306)),(0,i*116))
o.save(H+'tirtik.webp',quality=70,method=6,alpha_quality=60);bilgi(H+'tirtik.webp')
