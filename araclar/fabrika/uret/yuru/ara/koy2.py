import sys;sys.argv=sys.argv[:1]+sys.argv[1:]
src=open('koy.py').read().split("p='steakhouse'")[0];exec(src)
y,u=map(float,sys.argv[1:3]);p='steakhouse';J=json.load(open(R+f'araclar/fabrika/s/{p}.sahne.json'))
shutil.copy('yak2.webp',M+p);z('sBg.png',M+p+'/yak2z.webp');I=lambda t:round(.84+(.62-.84)*(t-.4815)/(.64-.4815),3)
koy(J,'d',dict(r='yak2.webp',z='yak2z.webp',yakin=y,uzak=u,a=.521,b=.64,of=3.5,oy=.133,gir=.016,kenar=.02,isik=[I(.521),.62],ates=[.518,.56,.1,.165]),('ocak.webp',0))
a=next(x for x in J['d']['s'] if x['r']=='yak.webp');a['b']=.55;a['isik']=[.84,I(.55)]
yaz(p,J)
