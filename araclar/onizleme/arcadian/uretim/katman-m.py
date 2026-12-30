import numpy as np,os
from katman import yaz,srgb,film
from PIL import Image
E=1.0
g=lambda n:np.load(f'is/masa-{n}.npy').astype('f4')*E
S=lambda L:np.clip(srgb(film(L)),0,1)
def fark(a,t):d=np.clip(1-(1-t)/np.maximum(1-a,1e-3),0,1);return np.where(d<.012,0,d)
ilk={}
for v in('tadim11','tepsi11','tadim01','tepsi00','tepsi10','tepsi01'):
    if not os.path.exists(f'is/masa-{v}-taban_neon.npy'):print('yok',v);continue
    T=g(v+'-taban');a=S(T);yaz(a,f'm-{v}.webp',72);m=fark(a,S(g(v+'-taban_mum')));n=fark(a,S(g(v+'-taban_neon')));yaz(m,f'm-{v}-mum.webp',70);yaz(n,f'm-{v}-neon.webp',70);ilk[v]=1-(1-a)*(1-m)*(1-n)
if os.path.exists('is/masa-tadim11-ev.npy'):
    for y in('dogum','yil','ev'):d=S(g('tadim11-'+y));d=np.where(d<.012,0,d);t=np.clip((np.linspace(0,1,d.shape[0])[:,None,None]-.47)/.05,0,1);yaz(d*(1-t*t*(3-2*t)),f'm-{y}.webp',72)
v=list(ilk)
if v:Image.fromarray((np.hstack([ilk[x] for x in v[:3]])*255).astype('u1')).resize((1500,375)).save('is/mk.jpg')
