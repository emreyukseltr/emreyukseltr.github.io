"""saatci: katmanları kırpar, küçültür -> media/saatci + s/saatci.kat.json (ad:[x0,y0,en,boy] birim, görüntü ortasına göre). python3 uret/saat_web.py [klasör]"""
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import foto
from PIL import Image
import numpy as np,math
K='/tmp/ey/yp/saat/'+(sys.argv[1]+'/' if len(sys.argv)>1 else '');M=foto.R+'media/saatci/';os.makedirs(M,exist_ok=True);T={};top=[0,0]
E=dict(akrep=2.0,yelkovan=3.2,saniye=3.2,ust=4.9,ustcam=4.9)
def en(a):return E.get(a,1.62 if a[:4]=='cark' else 1.8 if a[:3]=='kay' else 5.2)
def ayar(a,im):# camın içi saydam, yalnız parıltısı kalır; arka kapak hafif koyulur
    v=np.asarray(im).astype('f4')/255;H,W=v.shape[:2];B=W/en(a)
    if a in('cam','ustcam'):
        y,x=np.mgrid[0:H,0:W];s=1 if a=='ustcam' else math.sin(math.radians(34));r=np.hypot((x-W/2)/B,((y-H/2)/B+(0 if s==1 else .10))/s);l=v[...,:3].max(2);p=np.clip((l-(.55 if a=='cam' else .86))/(.4 if a=='cam' else .14),0,1)*(1 if a=='cam' else .55);p=p*p*(3-2*p);ic=np.clip((1.70-r)/.05,0,1);al=v[...,3]*(1-ic)+ic*np.round((.03+.44*p)*64)/64;v[...,3]=al
        v[...,:3]=v[...,:3]*(1-ic[...,None])+ic[...,None]*np.array([.94,.98,1.],'f4')
    if a=='kapak':v[...,:3]=np.clip(v[...,:3],0,1)**1.35*.93
    return Image.fromarray((v*255+.5).astype('u1'),'RGBA')
def yaz(im,ad,q):im.save(M+ad+'.webp',quality=q,method=6,alpha_quality=88);return os.path.getsize(M+ad+'.webp')//1024
for a in 'kapak conta kasa kopru levha kadran cam milu mila carkA carkB carkC carkD carkE carkF akrep yelkovan saniye'.split():
    if not os.path.exists(K+a+'.png'):print('yok',a);continue
    im=Image.open(K+a+'.png').convert('RGBA');B=im.width/en(a);b=im.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox();b=(max(0,b[0]-2),max(0,b[1]-2),min(im.width,b[2]+2),min(im.height,b[3]+2));k=ayar(a,im).crop(b);T[a]=[round(v,4) for v in ((b[0]-im.width/2)/B,(b[1]-im.height/2)/B,k.width/B,k.height/B)]
    for i,(s,px) in enumerate((('g',290),('t',190))):
        o=min(1,px/B);w=k.resize((max(1,round(k.width*o)),max(1,round(k.height*o))),Image.LANCZOS) if o<1 else k;top[i]+=yaz(w,f'{a}-{s}',86)
for a in ['ust','ustcam']+[f'kay-{r}-{y}' for r in 'taba siyah lacivert kum celik'.split() for y in 'ua']:
    if not os.path.exists(K+a+'.png'):print('yok',a);continue
    im=ayar(a,Image.open(K+a+'.png').convert('RGBA'));w=1080 if a=='ust' else 760 if a=='ustcam' else 400;im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(M+a+'.webp',quality=84 if a!="ustcam" else 70,method=6,alpha_quality=88 if a!="ustcam" else 60);print(a,os.path.getsize(M+a+'.webp')//1024,end=' ')
json.dump(T,open(foto.R+'araclar/fabrika/s/saatci.kat.json','w'),separators=(',',':'));print('\ng/t KB',top)
