"""cilingir: katmanlar → media/cilingir (python3 uret/cilingir_web.py). Dönüş kareleri tek uzun şeritte değil, ayrı dosya: ilk doğru anahtarda iner."""
import os
from PIL import Image
G='/tmp/ey/yp/kilit/';M=os.path.abspath(os.path.dirname(__file__)+'/../../..')+'/media/cilingir/';os.makedirs(M,exist_ok=True)
def yaz(ad,o,q=84,w=None):
    a=Image.open(G+ad+'.png').convert('RGBA')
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
