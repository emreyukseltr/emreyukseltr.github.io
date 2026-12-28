import json,re,shutil,sys
from PIL import Image
R='/home/user/emreyukseltr.github.io/';M=R+'media/'
def z(src,dst):Image.open(src).convert('RGB').save(dst,lossless=True,method=6)
def yaz(p,J):
    f=R+f'araclar/fabrika/s/{p}.sahne.json';t=open(f).read();json.dump(J,open(f,'w'),ensure_ascii=False,**({'indent':1} if '\n ' in t else {}))
def koy(J,k,s,yer):
    L=[x for x in J[k]['s'] if x['r']!=s['r']];i=next(i for i,x in enumerate(L) if x['r']==yer[0])+yer[1];L.insert(i,s);J[k]['s']=L
p='steakhouse';J=json.load(open(R+f'araclar/fabrika/s/{p}.sahne.json'))
shutil.copy('yak.webp',M+p);shutil.copy('yak-m.webp',M+p);z('sAg.png',M+p+'/yakz.webp');z('sSg.png',M+p+'/yak-mz.webp')
koy(J,'d',dict(r='yak.webp',z='yakz.webp',yakin=.707,uzak=3.263,a=.4815,b=.64,of=3.1,oy=.08,gir=.016,kenar=.02,isik=[.84,.62],ates=[.516,.55,.08,.135]),('ocak.webp',0))
koy(J,'m',dict(r='yak-m.webp',z='yak-mz.webp',yakin=1.483,uzak=5.228,a=.494,b=.64,of=6.2,oy=.095,gir=.016,kenar=.02,isik=[.688,.42],ates=[.54,.54,.17,.072]),('ocak-m.webp',0))
for k,e in(('d',.52),('m',.535)):
    x=next(x for x in J[k]['s'] if x['r'].startswith('ic'));o=x['isik'];b0=x['b']
    if b0==.64:u=(e-x['a'])/(b0-x['a']);x['isik']=[o[0],round(o[0]+(o[1]-o[0])*u,3)];x['b']=e
yaz(p,J)
for n in('ic','ic-m'):z(f'n-{p}-{n}z.png',M+f'{p}/{n}z.webp')
p='balikci';J=json.load(open(R+f'araclar/fabrika/s/{p}.sahne.json'))
shutil.copy('sofra.webp',M+p);z('sDg.png',M+p+'/sofraz.webp')
koy(J,'d',dict(r='sofra.webp',z='sofraz.webp',yakin=.483,uzak=1.971,a=.458,b=.72,of=2.9,oy=0,gir=.016,kenar=.02,kir=0),('salon.webp',0))
if len(sys.argv)>1:
    shutil.copy('sofra-m.webp',M+p);z('sMg.png',M+p+'/sofra-mz.webp');y,u=map(float,sys.argv[1:3])
    koy(J,'m',dict(r='sofra-m.webp',z='sofra-mz.webp',yakin=y,uzak=u,a=.486,b=.72,of=3.0,oy=.007,gir=.016,kenar=.02,kir=0),('salon-m.webp',0));next(x for x in J['m']['s'] if x['r']=='salon-m.webp')['b']=.53
next(x for x in J['d']['s'] if x['r']=='salon.webp')['b']=.5
yaz(p,J)
for n in('salon','salong','salon-m'):z(f'n-{p}-{n}z.png',M+f'{p}/{n}z.webp')
p='butik-otel'
for n in('avlu','avlu-m','oda','oda-m','odag'):z(f'n-{p}-{n}z.png',M+f'{p}/{n}z.webp')
