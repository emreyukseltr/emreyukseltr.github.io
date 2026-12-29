# cik/*.png → media/<sayfa>/ (yatay 1920, dikey 896x1280)
import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *
os.chdir('/tmp/ey/yr/v');M='/home/user/emreyukseltr.github.io/media/'
D={'S2':('butik-otel','sokak2',80),'A2':('butik-otel','avlu2',80),'A3':('butik-otel','avlu3',80),'R1':('butik-otel','oda',80),'R1o':('butik-otel','aksam',62),'D1':('butik-otel','sabah',80),'D2':('butik-otel','sabah2',80),'D3':('butik-otel','sabah3',80),'I2':('balikci','iskele2',80),'I3':('balikci','iskele3',80),'F1':('balikci','sofra',80),'F2k':('balikci','tezgah2',84),'Tk':('balikci','tezgah',84),'F2w':('balikci','duvar2',78),'Tw':('balikci','duvar',78),'Tz':('balikci','terazi',84)}
def sak(i,f,q):i.save(f,quality=q,method=6,alpha_quality=80);print(f[len(M):],i.size,os.path.getsize(f)//1024,flush=True)
for a in sys.argv[1:]:
    i=Image.open(f"cik/{dict(D3='D3b',I2='I2b',F1='F1t').get(a,a)}.png")
    if a=='R0':sak(i.convert('RGB').resize((1600,round(1600*i.height/i.width)),Image.LANCZOS),M+'butik-otel/odag.webp',78);continue
    if a=='T0':sak(i.convert('RGB').resize((1920,round(1920*i.height/i.width)),Image.LANCZOS),M+'butik-otel/terasg.webp',80);continue
    p,n,q=D[a];w=1200 if a=='R1o' else 1920
    sak(i.resize((w,round(w*i.height/i.width)),Image.LANCZOS),f'{M}{p}/{n}.webp',q);
    if a=='Tz':continue
    x=(i.width-896)//2;c=i.crop((x,0,x+896,i.height));sak(c if a!='R1o' else c.resize((672,960),Image.LANCZOS),f'{M}{p}/{n}-m.webp',q)

def bal_():
    for n,q in(('sofra',80),('duvar2',80),('duvar3',80),('tezgah1',84),('tezgah2',84),('tezgah3',84),('terazi1',84),('terazi2',84),('terazi3',84)):
        i=Image.open(f'y/{n}.png');sak(i.resize((1920,1097),Image.LANCZOS),f'{M}balikci/{n}.webp',q)
        if n=='tezgah1':i=Image.open('y/tezgah1m.png')
        sak(i.crop((672,0,1568,1280)),f'{M}balikci/{n}-m.webp',q)
    i=Image.open('y/salon.png');sak(i,M+'balikci/salon.webp',84);sak(i.crop((504,0,1176,960)),M+'balikci/salon-m.webp',84)
if not sys.argv[1:]:bal_()
