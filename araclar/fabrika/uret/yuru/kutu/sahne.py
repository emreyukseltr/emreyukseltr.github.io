# yeni sahne listeleri → araclar/fabrika/s/{butik-otel,balikci}.sahne.json
import sys,json;sys.path.insert(0,'/tmp/ey/yr/v')
from kutu import *
R='/home/user/emreyukseltr.github.io/araclar/fabrika/s/'
rn=lambda Y:[[round(v,4) for v in y] for y in Y]
def tc(Y,dz,dy=0):
    o=tasi([y[:3] for y in Y],dz,dy);return [q+([1/(1/y[3]-dz)] if len(y)>3 else []) for q,y in zip(o,Y)]
def dk(Y,k):return [[a+c*(1-k)/2,b,c*k]+r for a,b,c,*r in Y]
def dikc(Y):return [[a+b*.3,b*.4,c]+r for a,b,c,*r in Y]
# kapı/tabela dikdörtgeni: ileri taşınmış kamerada
def rt(q,z,dz,dy):
    s=z/(z-dz);o=dy/(2*F*(z-dz));return [round(.5+(q[0]-.5)*s,4),round(.5+(q[1]-.5)*s+o,4),round(.5+(q[2]-.5)*s,4),round(.5+(q[3]-.5)*s+o,4)]
mx=lambda q:[round(.5+(q[0]-.5)/.4,4),q[1],round(.5+(q[2]-.5)/.4,4),q[3]]
def pay(yol,c):
    for a,b in zip(yol,yol[1:]):
        if a[1]<=c<=b[1]:return a[0]+(b[0]-a[0])*(c-a[1])/(b[1]-a[1])
def yuk(yol,u):
    for a,b in zip(yol,yol[1:]):
        if a[0]<=u<=b[0]:
            k=(u-a[0])/(b[0]-a[0]);k=k*k*(3-2*k);return a[2]+(b[2]-a[2])*k
# ---- otel
k0,k1=1/10.2,1/2.98;T0=[[k0,0,0],[-.902*.383,0,.902],[k0-.555*(k1-k0)/.031,0,(k1-k0)/.031,k1]]
tk0,tk1=1/9,1/1.78;TER=[[tk0,0,0],[-1.355*.385,0,1.355],[tk0-.58*(tk1-tk0)/.035,0,(tk1-tk0)/.035,tk1]]
KD,TB=[.4068,.4043,.6105,.8145],[.434,.288,.584,.386]
YD=[[0,0,0],[.08,.12,-.015],[.21,1.2,-.15],[.42,3.35,-.15],[.5,4.06,-.15],[.61,4.27,-.15],[.8,6.1,-.15],[.87,6.32,-.15],[1,6.45,-.15]]
YM=YD[:7]+[[.87,6.2,-.15],[1,6.22,-.36]]
def otel(m,yol):
    e='-m' if m else '';q=(lambda Y:rn(dikc(Y))) if m else rn;g=mx if m else (lambda r:r);s2=round(pay(yol,.85),3);dy=yuk(yol,pay(yol,.85));or_=.7 if m else 1.75;S=[]
    a=lambda r,Y,of,**k:S.append(dict(r=r+e+'.webp',yuz=q(Y),of=of,kir=0,**k));gn=lambda r,Y,of,G,**k:S.append(dict(r=r+'.webp',yuz=rn(Y),of=of,genis=G,oran=or_,kir=0,**k))
    u=lambda c:round(pay(yol,c),3)
    a('sokak2',tc(SOKAK,.85,dy),.85,oy=round(dy,4),a=s2,b=.32,gir=.02,yak=1,kapi=dict(y=g(rt(KD,1.97,.85,dy)),z=1.12,ac=[.07,.17]),tab=dict(y=g(rt(TB,1.94,.85,dy)),z=1.09,en=1024,boy=385))
    a('sokak',SOKAK,0,a=0,b=round(s2+.03,3),yak=1,kapi=dict(y=g(KD),z=1.97,ac=[.07,.17]),tab=dict(y=g(TB),z=1.94,en=1024,boy=385))
    a('avlu3',tc(AVLU,1.8),3.0,oy=-.15,a=u(3.0),b=.5,gir=.02);a('avlu2',tc(AVLU,1.0),2.2,oy=-.15,a=u(2.2),b=round(u(3.0)+.03,3),gir=.02);a('avlu',AVLU,1.2,oy=-.15,a=0,b=round(u(2.2)+.03,3))
    a('sabah3',tc(ODA2,1.4),5.4,oy=-.15,a=u(5.4),b=.86,gir=.016);a('sabah2',tc(ODA2,.7),4.7,oy=-.15,a=u(4.7),b=round(u(5.4)+.025,3),gir=.016);a('sabah',ODA2,4.0,oy=-.15,a=.57,b=round(u(4.7)+.025,3),gir=.06)
    a('oda',ODA2,4.0,oy=-.15,a=u(4.0),b=.65,gir=.022);a('teras',TER,6.1,oy=-.15,a=.8,b=1,gir=.025);gn('terasg',dk(T0,1.25),4.9,1.025,oy=-.15,a=.555,b=.84,gir=.05)
    a('aksam',ODA2,4.0,oy=-.15,a=u(4.0),b=.62,gir=.022);gn('odag',dk(genis(tc(ODA2,-1.4),.7),1+2*276/1280),2.6,.7*(1+2*276/1280),oy=-.15,a=0,b=.53)
    return dict(yol=yol,s=S)
# aynı adla değişen resimler: eski ziyaretçinin kaydıyla karışmasın
SUR=dict(oda=2,odag=2,salon=3,salong=2,sofra=3,duvar2=2,tezgah2=2)
def sur(J):
    for k in J:
        for s in J[k]['s']:
            n=s['r'][:-5].replace('-m','');s['r']+='?v=%d'%SUR[n] if n in SUR else ''
    return J
json.dump(sur(dict(d=otel(0,YD),m=otel(1,YM))),open(R+'butik-otel.sahne.json','w'),ensure_ascii=False)
# ---- balıkçı
# yerleşim ve ana dokular: tek.py, duvar.py, kare.py
import tek as K
KB,TBB=[.4464,.3252,.5776,.6738],[.4297,.2445,.5922,.3095]
YB=[[0,0,0],[.09,.22,0],[.23,1.55,0],[.36,2.55,0],[.45,2.9,.0078,0],[.62,3.377,.0078,.019],[.73,3.631,.002,.019],[.86,3.655,-.004,.019],[1,3.69,-.012,.019]];YBM=YB[:7]+[[.86,3.65,-.002,.019],[1,3.67,-.006,.019]]
gxy=lambda Y,g,h:[[a+b*(1-g)/2+c*(1-h)/2,b*g,c*h] for a,b,c in Y]
def bal(m,yol):
    e='-m' if m else '';q=(lambda Y:rn(dikc(Y))) if m else rn;g=mx if m else (lambda r:r);S=[];u=lambda c:round(pay(yol,c),3)
    a=lambda r,Y,of,**k:S.append(dict(r=r+e+'.webp',yuz=q(Y),of=round(of,4),kir=0,**k))
    kp=lambda dz:dict(y=g(rt(KB,2.44,dz,0)),z=round(2.44-dz,3),ac=[.07,.17]);tb=lambda dz:dict(y=g(rt(TBB,2.4,dz,0)),z=round(2.4-dz,3),en=1024,boy=234)
    a('iskele3',tc(ISK,1.65),1.65,a=u(1.65),b=.35,gir=.02,yak=1,kapi=kp(1.65),tab=tb(1.65));a('iskele2',tc(ISK,.9),.9,a=u(.9),b=round(u(1.65)+.03,3),gir=.02,yak=1,kapi=kp(.9),tab=tb(.9));a('iskele',ISK,0,a=0,b=round(u(.9)+.03,3),yak=1,kapi=kp(0),tab=tb(0))
    KS=[('3',K.K3),('2',K.K2),('1',K.K1)];U={n:u(c[0]) for n,c in KS};son={'3':1,'2':round(U['3']+.03,3),'1':round(U['2']+.03,3)};ilk=lambda n:{} if n=='1' else dict(gir=.02)
    yer=lambda c:dict(oy=round(c[1],4),ox=round(c[2],4))
    for n,c in KS:a('terazi'+n,[[1/(K.CT[0]+.95*K.OL-c[0]),0,0]],c[0],a=U[n],b=son[n],**yer(c),**ilk(n))
    for n,c in KS:
        Y=K.tasi3(K.TEZT,K.fark(c,K.CT))
        if n=='1' and not m:S.append(dict(r='tezgah1.webp',yuz=rn([y+r for y,r in zip(genis([y[:3] for y in Y],.8),[y[3:] for y in Y])]),of=c[0],genis=.8,oran=1.75,kir=0,a=U[n],b=son[n],**yer(c)))
        else:a('tezgah'+n,Y,c[0],a=U[n],b=son[n],**yer(c),**ilk(n))
    for n,c in KS[:2]:a('duvar'+n,K.tasi3(K.SAL29,K.fark(c,K.CS)),c[0],a=U[n],b=son[n],gir=.02,**yer(c))
    a('sofra',K.SAL29,2.9,oy=.0078,a=U['1'],b=son['1'],gir=.02)
    a('salon',SALON,2.35,a=0,b=round(U['1']+.03,3));S.append(dict(r='salong.webp',yuz=rn(gxy(SALON,2.6212/1.75,2.6212)),of=2.35,genis=2.6212,oran=.7 if m else 1.75,kir=0,a=0,b=.42))
    return dict(yol=yol,s=S)
json.dump(sur(dict(d=bal(0,YB),m=bal(1,YBM))),open(R+'balikci.sahne.json','w'),ensure_ascii=False)
for p in('butik-otel','balikci'):
    J=json.load(open(R+p+'.sahne.json'))
    for k in J:print(p,k,[(s['r'].split('.')[0],s['a'],s['b']) for s in J[k]['s']])
