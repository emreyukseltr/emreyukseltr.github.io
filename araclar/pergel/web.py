# python3 web.py d|m <klasör> : pergel karelerini siteye çevirir (EYR depo, Q nitelik)
import sys,os,json
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as T
k,kl=sys.argv[1:3];R=os.path.dirname(os.path.abspath(__file__))+'/../../';Q=int(os.environ.get('Q','62'));W=(1600,900) if k=='d' else (720,1280)
# film biterken kâğıt sayfanın kâğıt rengine açılır: geçiş görünmez
import numpy as np
HD=np.array([247,249,252],'f4')/255;SN=np.asarray(Image.open(f'{kl}/071.png').convert('RGB').resize((160,90) if k=='d' else (90,160),Image.LANCZOS),'f4')/255;KZ=np.asarray(Image.fromarray((np.clip(HD/np.maximum(np.stack([np.percentile(SN[...,c],82)*np.ones(SN.shape[:2]) for c in range(3)],-1),.2)/2,0,1)*255).astype('u1')),'f4')/255*2
def ac(im,i):
    u=min(1,max(0,(i-46)/22));u=u*u*(3-2*u)
    if not u:return im
    a=np.asarray(im,'f4')/255;b=np.clip(a*KZ[0,0],0,1);e=np.clip((a-.72)/.12,0,1);b=b+(np.maximum(b,HD)-b)*0;return Image.fromarray(((a*(1-u)+b*u)*255).round().clip(0,255).astype('u1'))
O=R+f'media/kurs/film/{k}/';os.makedirs(O,exist_ok=True)
def yap(i):
    im=Image.open(f'{kl}/{i:03}.png').convert('RGB')
    if im.size!=W:im=im.resize(W,Image.LANCZOS)
    im=ac(im,i);im.save(O+f'{i:03}.webp',quality=Q+(8 if i==0 else 0),method=6);return os.path.getsize(O+f'{i:03}.webp')
with T(4) as h:s=sum(h.map(yap,range(72)))
p=R+'araclar/fabrika/s/kurs.film.json';J=json.load(open(p)) if os.path.exists(p) else {}
J[k]={'n':72,'w':W[0],'h':W[1],'ayna':[.5,.16,.2,.21],'o':[.67,.5,.307]} if k=='d' else {'n':72,'w':W[0],'h':W[1],'o': [.5,.59,.5692],'ayna':[.2,.2,.35,.23]};json.dump(J,open(p,'w'),separators=(',',':'));print(k,s//1024,'KB')
