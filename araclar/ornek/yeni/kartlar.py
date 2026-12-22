# python3 kartlar.py [sayfa,…]  : pay/v/*.png → media/vitrin/d-<k>(-s).webp ve media/hero/d-<i>-s.webp; pay/m/<i>.png → media/hero/m-<i>(-s).webp
import os,sys
from PIL import Image
S='/tmp/ey/pay/';R='/home/user/emreyukseltr.github.io/media/'
AD={'dis-klinigi':'inci','restoran-ocakbasi':'ocakbasi'}
HERO=['avukat','doktor','diyetisyen','dis-klinigi','restoran-ocakbasi','kuafor','berber','tirnak','oto','taki','psikolog','davet','hafriyat','mimar','kuyumcu','masa','pide','taksi','kargo','tadilat','emlak','optik','pastane','cicekci','galeri','guzellik','otel']
sec=sys.argv[1].split(',') if len(sys.argv)>1 else sorted(f[:-4] for f in os.listdir(S+'v'))
def yaz(im,yol,w,h,q):
    im.resize((w,h),Image.LANCZOS).save(R+yol,'WEBP',quality=q,method=6);return os.path.getsize(R+yol)
t=0
for p in sec:
    im=Image.open(S+f'v/{p}.png').convert('RGB');k=AD.get(p,p)
    t+=yaz(im,f'vitrin/d-{k}.webp',960,600,82)+yaz(im,f'vitrin/d-{k}-s.webp',520,325,80)
    if p in HERO:t+=yaz(im,f'hero/d-{HERO.index(p)}-s.webp',680,425,80)
for f in (os.listdir(S+'m') if os.path.isdir(S+'m') else []):
    i=f[:-4]
    if HERO[int(i)] in sec:
        im=Image.open(S+'m/'+f).convert('RGB');t+=yaz(im,f'hero/m-{i}.webp',390,844,82)+yaz(im,f'hero/m-{i}-s.webp',240,519,80)
print(len(sec),'sayfa',t//1024,'KB')
