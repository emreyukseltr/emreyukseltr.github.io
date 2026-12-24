"""cilingir: katmanlar → media/cilingir (python3 uret/cilingir_web.py). Dönüş kareleri tek uzun şeritte değil, ayrı dosya: ilk doğru anahtarda iner."""
import os
import numpy as np
from PIL import Image
G='/tmp/ey/yp/kilit/';M=os.path.abspath(os.path.dirname(__file__)+'/../../..')+'/media/cilingir/';os.makedirs(M,exist_ok=True)
def parlat(a):
    """Anahtarın düz yüzüne çapraz ışık: yalnız pirinç rengi, silindire girince söner. Ölçü mm (x -29..37, z 23..-13), dönüş karelerinde de aynı yer."""
    A=np.asarray(a).astype('f4');h,w=A.shape[:2];X=np.linspace(-29,37,w)[None,:];Z=np.linspace(23,-13,h)[:,None];u=X*.80+Z*.60
    g=.16+.62*np.exp(-((u+13)/3.4)**2)+.34*np.exp(-((u+20.5)/1.3)**2)+.30*np.exp(-((u+3)/2.2)**2);sol=np.clip((3.2-X)/3,0,1)
    r,b=A[...,0],A[...,2];pir=np.clip((r-b-24)/40,0,1);k=1+g*sol*pir;C=A[...,:3]/255;C=C*k[...,None];C=C+np.clip(k-1.2,0,1)[...,None]*np.array([.16,.13,.06]);C=np.where(C>.8,.8+.2*np.tanh((C-.8)/.2),C)
    A[...,:3]=np.clip(C,0,1)*255;return Image.fromarray(A.astype('u1'),'RGBA')
def yaz(ad,o,q=84,w=None):
    a=Image.open(G+ad+'.png').convert('RGBA')
    if ad[:3]in('ana','don'):a=parlat(a)
    for son,k in(('',1),('-m',.56)):
        b=a if k==1 else a.resize((round(a.width*k),round(a.height*k)),Image.LANCZOS);b.save(M+o+son+'.webp',quality=q,method=6,alpha_quality=92)
for k in('govde','on','anahtar0','anahtar1'):yaz(k,k)
# küçük parçalar tek resimde: pim0-4, sürücü, yay (her biri 4 mm geniş, 9 mm yüksek hücre)
P=[Image.open(G+f'pim{i}.png').convert('RGBA') for i in range(5)]+[Image.open(G+'surucu.png').convert('RGBA'),Image.open(G+'yay.png').convert('RGBA')]
w,h=P[0].size;S=Image.new('RGBA',(w*7,h))
for i,p in enumerate(P):S.paste(p,(i*w,h-p.height))
S.save(G+'parca.png');yaz('parca','parca',90)
for k in(0,1):
    for i in range(1,14):
        if os.path.exists(G+f'don{i}-{k}.png'):yaz(f'don{i}-{k}',f'd{k}-{i}',74)
print({f:os.path.getsize(M+f)//1024 for f in sorted(os.listdir(M))})
