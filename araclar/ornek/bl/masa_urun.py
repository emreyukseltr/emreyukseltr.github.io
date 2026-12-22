# masa.py içinden çalışır: öbür ürünler
def birles(L,m,vox=.09,duz=8,fak=.6):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.object;r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;r.use_smooth_shade=True
    if duz:q=o.modifiers.new('y','SMOOTH');q.factor=fak;q.iterations=duz
    o.data.materials.clear();o.data.materials.append(m);return o
def nz(v,k,a,t=0):return Vector(tuple(a*noise.noise(v*k+Vector((i*9.7+t,t*1.3,0))) for i in range(3)))
@urun(12.6,(0,0,2.2))
def espresso():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);tabak(6.1,p,c,1.3);fincan(3.25,5.0,p,c,.56,(0,.1,.30),1,1.45,2.0)
    disk('s',2.98,4.35,mal('e',(1,1,1),.26,coat=.45,dok=dok_krema_('espresso','#c98a45','#8a4a1c','#5c2a0c',51,.5)),f=lambda x,y:.10*max(0,(math.hypot(x,y)/2.98-.86)*7)**2)
    b=gurultu(mal('b',(.46,.22,.08),.8,bump=(3,.6,.10)),(.40,.17,.055),(.56,.29,.11),2.4);kutu('biskuvi',(4.3,2.3,.62),b,(-3.35,-2.7,1.15),(.10,.02,-.72),.2,3,8,lambda v:nz(v,1.8,.05));kasik(8.4,yer=(3.0,-3.3,.92),rot=.72)
@urun(12.8,(0,0,2.2))
def turk():
    p=porselen();a=mal('altin',(.62,.42,.14),.2,met=1);c=mal('cz',KIRMIZI,.25,coat=.6);tabak(6.2,p,a,1.3,kenar=.2);torna('hat',[(4.95,.93),(4.95,1.0),(5.10,1.05),(5.12,1.0)],c,180)
    fincan(3.1,4.6,p,a,.62,(0,.15,.30),1,1.35,2.2);torna('hat2',[(2.93,2.6),(2.98,2.62),(3.02,2.92),(2.97,2.95)],c,140,yer=(0,.15,.30))
    disk('s',2.84,4.05,mal('t',(1,1,1),.5,coat=.12,dok=dok_turk(),bump=('dok',.35,.05)),f=lambda x,y:.08*max(0,(math.hypot(x,y)/2.84-.86)*7)**2)
    l=gurultu(mal('lokum',(.78,.36,.38),.55,sss=.5,so=.5,sr=(1,.4,.4),bump=(9,.35,.05)),(.66,.16,.22),(.86,.60,.60),2.6,poz=(.42,.74));kutu('lokum',(2.2,2.2,1.8),l,(-3.7,-2.35,1.55),(.03,.05,.5),.22,4,4,lambda v:nz(v,1.1,.08))
    f=mal('fistik',(.24,.36,.08),.6)
    for i in range(5):r=random.Random(i);kure('f',(-3.7+r.uniform(-.55,.55),-2.35+r.uniform(-.55,.55),2.37),.17,f,8,6,(1.4,.8,.6),(0,0,r.random()*3))
@urun(12.0,(1.4,-.4,3.4))
def filtre():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);m=gurultu(mal('mantar',(.55,.34,.17),.9,bump=(5,.5,.08)),(.42,.24,.11),(.64,.42,.23),5);torna('altlik',yuvarla([(0,0),(5.3,0),(5.3,.42),(0,.42)],.12),m,128)
    fincan(4.1,9.0,p,c,.93,(0,0,.42),1,2.35,1.3,.32)
    n=512;x,y=koord(n);r=np.hypot(x,y);k=kar(hx('#150703'),hx('#2a1007'),yum(.4,.9,r));k=kar(k,np.broadcast_to(hx('#8a4d22'),k.shape),yum(.94,.985,r));rg=np.random.default_rng(3)
    for i in range(26):
        a=rg.random()*6.283;q=.90+.05*rg.random();cx,cy=q*np.cos(a),q*np.sin(a);R=.012+.018*rg.random();d=np.hypot(x-cx,y-cy);k=kar(k,np.broadcast_to(hx('#a86a38'),k.shape),yum(R,R*.7,d)*yum(R*.4,R*.75,d))
    disk('s',3.78,8.35,mal('f',(1,1,1),.05,coat=.5,dok=kaydet('filtre',k)),f=lambda x,y:.10*max(0,(math.hypot(x,y)/3.78-.88)*8)**2)
@urun(15.6,(0,0,2.5))
def kapucino():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);tabak(7.6,p,c,1.45);fincan(4.7,6.0,p,c,.52,(0,.1,.32),1,1.85,2.1)
    disk('s',4.42,5.75,mal('k',(1,1,1),.62,sss=.1,dok=dok_kapucino(),bump=('dok',.12,.06)),f=lambda x,y:.52*max(0,1-(math.hypot(x,y)/4.42)**2)**.7+.02*noise.noise(Vector((x*2,y*2,0))));kasik(10.4,yer=(.5,-6.0,.98),rot=.12)
# --- bardakta içecekler
def bardak(R,r0,h,g,kal=.2,z0=0):
    D=[(r0+(R-r0)*(i/24)**.9,.5+(h-.5)*i/24) for i in range(25)];torna('bardak',yuvarla([(0,0),(r0*.93,0)]+[(r0,.42)],.2)[:-1]+D+[(R-kal*.3,h+.08),(R-kal*.7,h+.08)]+[(r-kal,z) for r,z in reversed(D[1:])]+[(r0-kal-.4,.95),(0,.9)],g,128,yer=(0,0,z0))
    return lambda z:(r0+(R-r0)*max(0,(z-.5)/(h-.5))**.9)-kal
def buz(x,y,z,b,rot,m):return kutu('buz',(b,b*.95,b*.9),m,(x,y,z),rot,b*.16,4,3,lambda v:nz(v,.9,.10))
def pipet(P,r,m1,m2=None,adim=2.2):
    n=60;A,B=Vector(P[0]),Vector(P[1]);N=[A.lerp(B,i/n) for i in range(n+1)]
    o=boru('pipet',N,r,m1,20,False)
    if m2:
        o.data.materials.append(m2)
        for q in o.data.polygons:
            i=q.index//20;j=q.index%20
            if ((i/n*(B-A).length/adim+j/20)%1)<.42:q.material_index=1
    s=o.modifiers.new('s','SOLIDIFY');s.thickness=.05;return o
def dok_limon(ad='limon',dis='#f2c51d',ic='#f7dd63',zar='#fdf6d2'):
    n=700;x,y=koord(n);r=np.hypot(x,y);a=np.arctan2(y,x);g=gurul(n,30,3,3);k=10;q=np.abs(((a/(2*PI)*k)%1)-.5)*2;c=np.broadcast_to(hx(dis),(n,n,3)).copy();c=kar(c,np.broadcast_to(hx(zar),c.shape),yum(.955,.93,r));et=yum(.86,.835,r)*yum(.93,.86,q+.05/np.maximum(r,.05)*.35)*yum(.06,.10,r)
    e=kar(np.broadcast_to(hx(ic),c.shape),np.broadcast_to(hx('#fbeb9a'),c.shape),np.clip(gurul(n,8,5)*.7+.6*(.5+.5*np.sin(a*90+g*8))*r,0,1)*.8);c=kar(c,e,et);return kaydet(ad,c,.6)
def limon(R,yer,rot,kal=.42):
    m=mal('limon',(1,1,1),.28,sss=.35,so=.25,sr=(1,.8,.3),dok=dok_limon(),coat=.25);uv=lambda x,y,z:(x/R*.5+.5,y/R*.5+.5);o=torna('limon',yuvarla([(0,kal/2),(R*.98,kal/2),(R,0),(R*.98,-kal/2),(0,-kal/2)],.08),m,96,uv=uv);o.location=yer;o.rotation_euler=rot;return o
def nane_dal(x,y,z,s,a,m):
    for i,(d,b) in enumerate(((0,1.0),(2.0,.95),(4.1,.95),(1.0,.62),(3.1,.62),(5.2,.6))):yaprak(x,y,z+(.18 if i>2 else 0),s*b,a+d,m,.56,.42 if i<3 else .9)
def nane_m():return gurultu(mal('nane',(.05,.20,.03),.42,sss=.25,so=.15,bump=(2.2,.55,.12)),(.035,.16,.02),(.10,.30,.05),1.6)
@urun(9.6,(1.6,.6,5.6))
def limonata():
    g=cam();ic=bardak(4.0,3.25,11.6,g,.2);Lz=9.9;m=mal('lim',(.95,.82,.34),.12,ior=1.33,sss=.4,so=1.2,sr=(1,.85,.3));isi(m,(.93,.74,.20),.42)
    D=[(ic(z)+.04,z) for z in [1.0+(Lz-1.0)*i/30 for i in range(31)]];torna('sivi',[(0,.95)]+D+[(ic(Lz)-.12,Lz-.05),(0,Lz-.06)],m,128)
    b=cam('buz',(.97,.99,1),1.31,.08);buz(-1.35,1.0,9.8,2.5,(.3,.2,.4),b);buz(1.45,.95,9.7,2.35,(-.2,.35,1.1),b);buz(.1,-1.6,9.75,2.4,(.25,-.3,.15),b)
    limon(2.75,(-1.0,-1.1,10.65),(.36,-.22,.4));limon(2.6,(3.3,1.35,11.35),(1.12,.25,1.35));nane_dal(.9,1.7,11.3,2.0,.4,nane_m())
    pipet(((.4,.9,1.6),(3.2,4.9,17.2)),.33,mal('pk',(.86,.85,.82),.5),mal('pc',KIRMIZI,.5))
@urun(9.4,(1.6,.4,5.2))
def buzlulatte():
    g=cam();ic=bardak(3.95,3.2,11.4,g,.2);Lz=9.9;sut=np.array([.86,.76,.63]);kah=np.array([.20,.075,.022]);kar_=np.array([.60,.36,.18])
    def rk(x,y,z):
        a=math.atan2(y,x);q=z+1.5*noise.noise(Vector((x*.42,y*.42,z*.30+3)))+.9*noise.noise(Vector((x*.9,y*.9,z*.7)));t=min(1,max(0,(q-3.6)/3.9));t=t*t*(3-2*t);return tuple(sut*(1-t)+(kar_*(1-t)+kah*t)*t)
    D=[(ic(z)+.04,z) for z in [1.0+(Lz-1.0)*i/60 for i in range(61)]];m=renkli(mal('sivi',(1,1,1),.12,coat=.3));isi(m,None,.40);torna('sivi',[(0,.95)]+D+[(ic(Lz)*(1-i/20),Lz-.03) for i in range(1,20)]+[(0,Lz-.04)],m,160,renk=rk)
    b=cam('buz',(.98,.98,.98),1.31,.10);buz(-1.3,.9,10.0,2.5,(.35,.2,.3),b);buz(1.5,.8,9.9,2.4,(-.25,.3,1.0),b);buz(.0,-1.7,9.95,2.4,(.2,-.35,.2),b);pipet(((.3,.6,1.6),(3.0,4.7,17.0)),.34,mal('pk',(.03,.03,.03),.35),None)
@urun(13.6,(1.2,.4,4.8))
def soda():
    g=cam();q=(-2.9,-1.5,0);L0=set(bpy.data.objects);ic=bardak(3.3,2.75,10.2,g,.18);Lz=8.2
    D=[(ic(z)+.04,z) for z in [1.0+(Lz-1.0)*i/20 for i in range(21)]];torna('su',[(0,.95)]+D+[(ic(Lz)-.1,Lz-.05),(0,Lz-.06)],sivi('su',(.85,.95,.93),.05),128)
    b=cam('buz',(.98,.99,1),1.31,.06);buz(-1.0,.8,8.1,2.1,(.3,.2,.4),b);buz(1.15,.55,8.0,2.0,(-.2,.35,1.1),b);buz(.0,-1.2,8.05,2.05,(.25,-.3,.15),b);kb=cam('kab',(1,1,1),1.0);rg=random.Random(3)
    k=mal('kabarcik',(.95,.97,.97),.05,trans=.6,ior=1.1)
    for i in range(70):
        z=rg.uniform(1.3,7.9);r=ic(z)*rg.uniform(.6,.97);a=rg.uniform(3.6,5.9) if i%3 else rg.random()*6.28;kure('k',(r*math.cos(a),r*math.sin(a),z),rg.uniform(.04,.10),k,8,6)
    limon(2.2,(.3,-.2,8.95),(.30,-.15,.4),.36);tasi([o for o in bpy.data.objects if o not in L0],q)
    # yeşil cam şişe, taç kapak, etiket
    y=cam('ycam',(.30,.66,.36),1.5);R=2.75;P=[(0,.25),(1.9,.0),(R*.95,.05),(R,.5)]+[(R,.5+8.3*i/20) for i in range(1,21)]+[(R-(R-1.25)*(.5-.5*math.cos(PI*i/14)),8.8+3.6*i/14) for i in range(1,15)]+[(1.2,13.0),(1.22,14.6),(1.42,14.7),(1.42,15.2),(1.25,15.3)]
    e=torna('sise',yuvarla(P,.1,3),y,128);torna('icsu',[(0,.6)]+[(r-.22,z) for r,z in P[3:32]]+[(0,11.6)],sivi('su2',(.62,.86,.66),.10),96)
    n=600;yy,xx=np.mgrid[0:n,0:n]/n;c=np.broadcast_to(np.array([.86,.85,.80]),(n,n,3)).copy();s=np.abs(((xx*8)%1)-.5);c[(yy>.70)&(yy<.80)]=[.52,.045,.02];c[(yy>.18)&(yy<.225)]=[.52,.045,.02];d=np.hypot((xx*4%1-.5)*1.15,(yy-.46)*1.02);c[(d<.155)&(d>.125)]=[.52,.045,.02];c[d<.07]=[.10,.22,.07]
    et=[(R+.02,3.0),(R+.05,3.03),(R+.05,7.4),(R+.02,7.43)];torna('etiket',et,mal('et',(1,1,1),.5,dok=kaydet('etiket',c)),160,uv=lambda x,y,z:((math.atan2(y,x)/(2*PI))%1,(z-3)/4.4))
    kp=mal('kapak',(.80,.80,.78),.25,met=1);torna('kapak',[(0,15.75),(1.1,15.72),(1.45,15.5),(1.62,14.9)],kp,126,f=lambda t,i,r,z:(r*(1+(.06*math.cos(t*21) if i==3 else .02*math.cos(t*21) if i==2 else 0)),z))
    kp2=mal('kapak2',KIRMIZI,.3,coat=.5);torna('kapak3',[(0,15.79),(.85,15.77),(.9,15.73)],kp2,90)
    tasi([o for o in bpy.data.objects if o.name.split('.')[0] in('sise','icsu','etiket','kapak','kapak3')],(3.3,1.9,0),-1.35)
# --- tatlılar
@urun(18.6,(0,0,1.9))
def tiramisu():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);tabak(9.1,p,c,1.6)
    kek=gurultu(mal('kek',(.40,.20,.07),.85,bump=(3.2,.95,.25)),(.24,.09,.03),(.60,.36,.16),1.6);kr=gurultu(mal('kr',(.90,.83,.68),.45,sss=.4,so=.5,sr=(1,.8,.55),bump=(2,.22,.12)),(.88,.80,.64),(.93,.87,.74),1);kk=gurultu(mal('kakao',(.10,.035,.012),.95,bump=(22,1,.10)),(.055,.018,.006),(.17,.07,.028),9)
    B=[];L0=set(bpy.data.objects);z=0
    for m,h,ez in ((kek,1.15,0),(kr,1.2,.12),(kek,1.05,.0),(kr,1.25,.14),(kk,.22,.16)):
        kutu('k',(8.6+ez,6.4+ez,h+.1),m,(0,0,z+h/2),(0,0,0),.10 if m is not kk else .09,3,14,lambda v,m=m:nz(v,(.8 if m is kr else 2.2),(.12 if m is kr else .10),z));z+=h
    tasi([o for o in bpy.data.objects if o not in L0],(-.3,.9,.36),-.16)
    rg=random.Random(4)
    for i in range(150):
        a=rg.gauss(-1.15,.75);r=rg.uniform(4.4,7.9);q=rg.uniform(.02,.055);kure('t',(r*math.cos(a),r*math.sin(a),.36+max(0,(r-5.2))*.30),q,kk,6,5,(1,1,.6))
    cek_=mal('cekirdek',(.075,.025,.010),.28,coat=.3)
    def cekirdek(x,y,z,a,s=.62):
        o=kure('c',(x,y,z),s,cek_,32,18,(1.28,.92,.62),(0,0,a),lambda q:1-.16*math.exp(-(q.y*6)**2)*(1 if q.z>0 else 0));return o
    cekirdek(-1.9,1.6,5.55,.5);cekirdek(-.75,2.05,5.55,-.7);cekirdek(-1.0,.9,5.55,1.7);cekirdek(4.7,-3.2,1.05,.3);cekirdek(5.6,-2.2,1.15,1.6)
    yaprak(-.9,1.2,5.6,1.9,.2,nane_m());yaprak(-1.2,1.4,5.6,1.6,2.1,nane_m());catal(15,yer=(-1.6,-5.4,1.05),rot=.12)
@urun(18.8,(0,0,2.0))
def brownie():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);tabak(9.2,p,c,1.6)
    ici=gurultu(mal('ici',(.085,.028,.010),.62,bump=(2.6,.95,.22),coat=.1),(.045,.013,.005),(.16,.062,.024),2.2);kb=gurultu(mal('kabuk',(.21,.085,.032),.58,bump=(1.4,1,.20),coat=.06,spec=.3),(.10,.034,.012),(.30,.145,.065),1.6)
    def dilim(x,y,z,a,rx=0):
        L0=set(bpy.data.objects);kutu('b',(6.3,6.0,2.9),ici,(0,0,1.45),(0,0,0),.22,3,14,lambda v:nz(v,1.5,.16));kutu('k',(6.36,6.06,.34),kb,(0,0,2.98),(0,0,0),.12,3,26,lambda v:Vector((0,0,.13*noise.noise(v*1.2)+.10*abs(noise.noise(v*2.6)))))
        L=[o for o in bpy.data.objects if o not in L0];M=Matrix.Translation((x,y,z))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(rx,4,'X')
        for o in L:o.matrix_world=M@Matrix.Translation(o.location)
    dilim(-1.9,.9,.36,.22);dilim(2.3,-.9,.62,-.42,.0)
    cv=gurultu(mal('ceviz',(.46,.26,.11),.6,bump=(3,.8,.14)),(.34,.17,.06),(.60,.38,.18),2)
    def ceviz(x,y,z,a,s=.95,e=0):kure('cv',(x,y,z),s,cv,40,26,(1.2,.95,.55),(e,.1,a),lambda q:1+.20*noise.noise(q*3.1)+.16*math.sin(q.x*7+math.sin(q.y*5)*1.2)*(1-abs(q.y))-.20*math.exp(-(q.y*7)**2))
    ceviz(-3.0,1.9,3.85,.4);ceviz(-1.2,2.6,3.85,1.7,.85);ceviz(3.0,-.4,4.1,2.3,.9);ceviz(-5.2,-3.9,1.2,.9,.9);ceviz(6.6,2.3,1.35,.2,.8)
    dn=gurultu(mal('dondurma',(.92,.86,.70),.55,sss=.4,so=.5,sr=(1,.85,.6),bump=(3.2,.8,.22)),(.90,.82,.64),(.95,.90,.77),1.5);kure('d',(.4,.6,5.35),2.35,dn,64,44,(1,1,.93),(0,0,.3),lambda q:1+.045*noise.noise(q*3)+(.10*noise.noise(q*4.5) if q.z<-.45 else 0))
    # çikolata sosu: topun üstünü örten, kenarı damla damla inen ince tabaka
    sos=mal('sos',(.060,.017,.006),.10,coat=.8);V=[(.4,.6,5.35+.93*(2.35+.20))];F=[];NF=240;NT=46
    # kenar: yuvarlak uçlu, geniş damlalar (açı, yarı genişlik, uzunluk), hafif yumuşatılmış
    DM=((-2.75,.30,.30),(-2.05,.26,.52),(-1.35,.30,.26),(-.72,.25,.44),(-.05,.30,.22),(.70,.27,.36),(1.45,.30,.24),(2.15,.26,.40),(2.85,.24,.20))
    fa=np.arange(NF)*2*PI/NF;dd=np.zeros(NF)
    for q,w,A in DM:
        uu=np.abs((fa-q+PI)%(2*PI)-PI)/w;dd=np.maximum(dd,A*np.clip(1-uu**2.6,0,None)**(1/2.6))
    ck=np.exp(-((np.arange(-9,10))/3.2)**2);ck/=ck.sum();dd=np.convolve(np.concatenate([dd[-9:],dd,dd[:9]]),ck,'valid')
    for i in range(1,NT+1):
        t=i/NT
        for j in range(NF):
            f=fa[j];d=dd[j];T=.88+.03*math.sin(3*f+1)+d;th=T*t;k=2.35+.20*(1-t**9)-.05*t**9+.10*min(1,d*2.4)*math.exp(-((t-.91)/.07)**2);V.append((.4+k*math.sin(th)*math.cos(f),.6+k*math.sin(th)*math.sin(f),5.35+.93*k*math.cos(th)))
    for j in range(NF):F.append((0,1+j,1+(j+1)%NF))
    for i in range(NT-1):
        for j in range(NF):F.append((1+i*NF+j,1+(i+1)*NF+j,1+(i+1)*NF+(j+1)%NF,1+i*NF+(j+1)%NF))
    obj('sos',V,F,sos);catal(14.6,yer=(-2.0,-6.2,1.05),rot=.08)
# --- yiyecekler
def dok_tost():
    n=800;x,y=koord(n);g=gurul(n,5,61);h=gurul(n,26,62,3);c=kar(hx('#e0a552'),hx('#a8611f'),yum(.25,.8,g*.7+h*.3));u=(x-y)*.7071;s=np.abs(((u*3.7)%1)-.5)*2;iz=yum(.60,.86,s+(g-.5)*.32)*yum(.12,.42,h+.25);c=kar(c,np.broadcast_to(hx('#4a210a'),c.shape),iz*.86);k=np.maximum(np.abs(x),np.abs(y));c=kar(c,np.broadcast_to(hx('#8c4a17'),c.shape),yum(.84,.99,k)*.7);return kaydet('tost',c,.8)
@urun(21.4,(0,0,1.6))
def tost():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);tabak(10.5,p,c,1.7);T=dok_tost();H=4.75
    ust=mal('ust',(1,1,1),.62,dok=T,bump=('dok',.55,.12));alt=gurultu(mal('alt',(.70,.42,.16),.8,bump=(3,.8,.14)),(.52,.27,.08),(.82,.58,.29),2);ic=gurultu(mal('ic',(.90,.80,.58),.85,bump=(4,.9,.12)),(.82,.68,.42),(.94,.86,.67),3);ks=mal('kasar',(.90,.60,.12),.30,sss=.4,so=.5,sr=(1,.7,.2),coat=.3)
    def yarim(x,y,z,a,rx=0):
        # köşegenden kesilmiş yarım tost; kesik kenar öne bakar
        P=[(-H,-H+.0),(H,-H),(H,H)];P=[(-H*.98,-H*.98),(H*.86,-H),(H,-H*.86),(H*.98,H*.98)];uv=lambda x,y,z:(x/H*.5+.5,y/H*.5+.5);L0=set(bpy.data.objects);dz=lambda k,t:(lambda v:nz(v,1.2,k,t))
        uzat('a1',P,1.0,alt,.16,3,0,alt=1,bol=.6,f=dz(.10,1));uzat('i1',[(u*.985-.03,w*.985+.03) for u,w in P],.35,ic,.05,2,.88,bol=.6,f=dz(.09,2))
        K=[(u*1.012-.10,w*1.012+.10) for u,w in P];uzat('k',K,.52,ks,.20,4,1.12,alt=1,bol=.5,f=lambda v:(-.16*max(0,noise.noise(v*.9+Vector((3,0,0))))-.05,.20*max(0,noise.noise(v*.9+Vector((3,0,0))))+.05,-.26*max(0,noise.noise(Vector((v.x*.8,v.y*.8,7))))))
        uzat('i2',[(u*.985-.03,w*.985+.03) for u,w in P],.35,ic,.05,2,1.55,bol=.6,f=dz(.09,3));uzat('u',P,1.0,ust,.20,4,1.80,uv=uv,alt=1,bol=.6,f=lambda v:tuple(nz(v,1.0,.10,4)+Vector((0,0,-.10*(1 if math.sin((v.x-v.y)*.7071/H*3.7*PI*2+0)>.6 else 0) if v.z>.5 else 0))))
        M=Matrix.Translation((x,y,z))@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(a,4,'Z')
        for o in [o for o in bpy.data.objects if o not in L0]:o.matrix_world=M@Matrix.Translation(o.location)@o.rotation_euler.to_matrix().to_4x4()
    # iki üçgen: biri tabakta, öbürü üstüne yaslanmış
    yarim(-1.1,.1,.50,PI*.75+.10);yarim(-.3,-5.0,.95,PI*.75-.07,.34)
    dm=mal('domates',(.60,.035,.014),.16,sss=.4,so=.4,sr=(1,.25,.12),coat=.6);sp=mal('sap',(.10,.24,.03),.6)
    kure('d',(6.5,-.2,1.75),1.22,dm,32,22,(1,1,.94));kure('d',(7.9,1.9,2.1),1.14,dm,32,22,(1,1,.94));kure('d',(5.2,2.0,1.7),1.12,dm,32,22,(1,1,.94))
    for x,y,z in ((6.55,-.1,2.86),(7.9,2.0,3.15),(5.2,2.1,2.72)):
        for i in range(5):yaprak(x,y,z,.62,i*1.257,sp,.28,.1)
    marul_(3.6,3.2,1.2,4.6,.75,1);marul_(4.6,2.2,1.1,4.4,.25,2);marul_(2.9,4.4,1.3,3.8,1.25,3)
def marul_m(k=0):
    m=mal('marul',(.20,.42,.06),.42,sss=.3,so=.2,sr=(.7,1,.2),coat=.12,bump=(1.6,.5,.10));return renkli(m)
def marul_(x,y,z,b,a,toh=0,en=.95,kiv=.9,koyu=0,egim=0):
    # kıvırcık marul yaprağı
    V=[];F=[];C=[];n=26;k=27
    for i in range(n+1):
        t=i/n;w=b*en*.5*math.sin(PI*min(1,.10+t*.86))**.7
        for j in range(k):
            u=-1+2*j/(k-1);kn=max(abs(u),t)**3;d=kn*kiv*b*.13*(math.sin(u*9+toh*2+t*4)+.6*math.sin(t*17+u*5+toh)+.8*noise.noise(Vector((u*4+toh*3,t*5,toh))));V.append((b*t*(1+.04*math.sin(u*13)),w*u*(1+.10*math.sin(t*19+toh)),d+b*.20*u*u+b*.22*t*t*egim+b*.10*math.sin(PI*t)))
            q=min(1,.25+.9*kn);dmr=math.exp(-(u*7*(1+t))**2)*(1-t*.8);r=np.array([.42,.58,.17])*(1-q)+np.array([.085,.27,.025] if not koyu else [.10,.03,.05])*q;r=r*(1-dmr)+np.array([.72,.78,.48])*dmr;C.append(tuple(r))
    for i in range(n):
        for j in range(k-1):F.append((i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1))
    o=obj('marul',V,F,marul_m(),renk=C);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.045;s.offset=0;u=o.modifiers.new('u','SUBSURF');u.levels=u.render_levels=1;o.location=(x,y,z);o.rotation_euler=(0,0,a);return o
def dok_domates():
    n=600;x,y=koord(n);r=np.hypot(x,y);a=np.arctan2(y,x);k=5;q=np.abs(((a/(2*PI)*k+.1)%1)-.5)*2;c=kar(hx('#d8351c'),hx('#c0210f'),yum(.5,1,r));oda=yum(.80,.72,r)*yum(.26,.34,r)*yum(.86,.70,q);c=kar(c,np.broadcast_to(hx('#e2632b'),c.shape),oda*.85);rg=np.random.default_rng(7)
    for i in range(46):
        aa=(rg.integers(0,5)+.4+rg.normal()*.17)/5*6.283;qq=.42+.26*rg.random();cx,cy=qq*np.cos(aa),qq*np.sin(aa);d=np.hypot((x-cx),(y-cy));c=kar(c,np.broadcast_to(hx('#f3cf7a'),c.shape),yum(.034,.022,d)*oda)
    c=kar(c,np.broadcast_to(hx('#a5140a'),c.shape),yum(.95,.985,r));return kaydet('domates',c,.7)
def domates_d(R,yer,rot,kal=.42):
    m=mal('dom',(1,1,1),.18,sss=.35,so=.3,sr=(1,.3,.15),coat=.5,dok=dok_domates());o=torna('dom',yuvarla([(0,kal/2),(R*.98,kal/2),(R,0),(R*.98,-kal/2),(0,-kal/2)],.10),m,80,uv=lambda x,y,z:(x/R*.5+.5,y/R*.5+.5));o.location=yer;o.rotation_euler=rot;return o
def dok_salatalik():
    n=500;x,y=koord(n);r=np.hypot(x,y);a=np.arctan2(y,x);c=kar(hx('#e6efb4'),hx('#cfe08a'),yum(.35,.9,r));k=np.abs(((a/(2*PI)*3+.2)%1)-.5)*2;c=kar(c,np.broadcast_to(hx('#dbe79a'),c.shape),yum(.62,.5,r)*yum(.9,.6,k)*.8);rg=np.random.default_rng(8)
    for i in range(30):
        aa=rg.random()*6.283;qq=.25+.28*rg.random();cx,cy=qq*np.cos(aa),qq*np.sin(aa);u=(x-cx)*np.cos(aa)+(y-cy)*np.sin(aa);v=-(x-cx)*np.sin(aa)+(y-cy)*np.cos(aa);c=kar(c,np.broadcast_to(hx('#f7f6d8'),c.shape),yum(1.1,.7,np.hypot(u/.075,v/.03)))
    c=kar(c,np.broadcast_to(hx('#2f6a1c'),c.shape),yum(.925,.955,r));return kaydet('salatalik',c,.5)
def salatalik(R,yer,rot,kal=.34):
    m=mal('sal',(1,1,1),.25,sss=.3,so=.3,sr=(.8,1,.4),coat=.35,dok=dok_salatalik());o=torna('sal',yuvarla([(0,kal/2),(R*.98,kal/2),(R,0),(R*.98,-kal/2),(0,-kal/2)],.06),m,72,uv=lambda x,y,z:(x/R*.5+.5,y/R*.5+.5));o.location=yer;o.rotation_euler=rot;return o
@urun(20.0,(0,0,2.2))
def sandvic():
    # ahşap servis tahtası, iki parça baget
    ah=gurultu(mal('ahsap',(.42,.24,.11),.55,coat=.15),(.33,.17,.07),(.52,.32,.16),.5);n=ah.node_tree
    for q in n.nodes:
        if q.type=='TEX_NOISE':
            mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.35,5,1);tc=[z for z in n.nodes if z.type=='TEX_COORD'][0];n.links.new(tc.outputs['Object'],mp.inputs['Vector']);n.links.new(mp.outputs['Vector'],q.inputs['Vector'])
    R=9.8;torna('tahta',yuvarla([(0,0),(R-.2,0),(R,.3),(R,1.15),(R-.35,1.5),(0,1.5)],.25,4),ah,180)
    ka=gurultu(mal('kabuk',(.62,.31,.09),.42,coat=.25,bump=(1.4,.55,.12)),(.44,.18,.04),(.80,.50,.20),.85);ic=gurultu(mal('ic',(.92,.84,.66),.9,bump=(3.2,1,.18)),(.84,.72,.48),(.95,.89,.74),2);ks=mal('kasar',(.90,.66,.20),.34,sss=.4,so=.5,sr=(1,.75,.25),coat=.2)
    def parca(x,y,a,toh):
        L0=set(bpy.data.objects);b,w=9.4,3.35
        def ekmek(z,h,ters):
            V=[];F=[];N=54;K=22
            for i in range(N+1):
                t=i/N;X=-b/2+b*t;s=min(1,((1-(2*t-1)**10)))**.5*(.94+.06*math.cos((t-.5)*3))
                for j in range(K):
                    q=PI*j/(K-1);Y=w*math.cos(q)*s;Z=h*math.sin(q)**.72*s*(1-(.10*max(0,math.cos((X+Y*.55+toh)*1.9))**6 if not ters else 0));p=Vector((X,Y,Z));p+=nz(p,.7,.12,toh);V.append((p.x,p.y,(z+p.z) if not ters else (z-p.z*.62)))
            for i in range(N):
                for j in range(K-1):f=(i*K+j,(i+1)*K+j,(i+1)*K+j+1,i*K+j+1);F.append(f if not ters else f[::-1])
            F.append(tuple(range(K)));F.append(tuple(N*K+j for j in reversed(range(K))));o=obj('ekmek',V,F,ka);uzat('icek',[(X,Y) for X,Y in [(-b/2*.95,-w*.93),(b/2*.95,-w*.93),(b/2*.95,w*.93),(-b/2*.95,w*.93)]],.28,ic,.1,2,z-(.28 if not ters else 0),bol=.6,f=lambda v:nz(v,1.5,.10));return o
        ekmek(3.0-.0,0+2.0,True)
        rg=random.Random(toh)
        for i in range(7):marul_(-4.4+1.45*i,-1.2,3.05,3.5,-PI/2+rg.uniform(-.3,.3),toh+i,1.0,1.3)
        for i in range(5):marul_(-3.6+1.8*i,1.0,3.05,3.4,PI/2+rg.uniform(-.3,.3),toh+i+9,1.0,1.3)
        for i in range(3):kutu('ks',(3.5,6.9,.22),ks,(-3.0+3.0*i,-.25,3.72+.03*i),(.05,0,rg.uniform(-.12,.12)),.06,2,6,lambda v:Vector((0,0,-.10*max(0,abs(v.y)-2.6)**2)))
        for i in range(4):domates_d(2.05,(-3.5+2.3*i,-1.75+.25*(i%2),4.05+.04*i),(.16,.05,i),.46)
        for i in range(4):salatalik(1.7,(-2.6+2.1*i,-2.15,4.42),(.22,.0,i),.24)
        ekmek(4.62,2.75,False)
        su=mal('susam',(.90,.80,.58),.5)
        for i in range(64):
            X=rg.uniform(-4.0,4.0);q=rg.uniform(.55,2.6);Y=w*math.cos(q)*.95;Z=4.62+2.75*math.sin(q)**.72*.97;kure('su',(X,Y,Z+.03),.10,su,8,6,(1.7,1,.6),(q-PI/2,0,rg.random()*3))
        tasi([o for o in bpy.data.objects if o not in L0],(x,y,-.30),a)
    parca(.35,3.2,.09,1);parca(-.35,-3.75,.02,5)
@urun(22.8,(0,0,1.9))
def makarna():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);R=11.2
    P=[(0,.45),(5.2,.45),(6.6,.8),(7.6,2.0),(8.1,2.95),(8.6,3.2),(R-.1,3.55),(R,3.55),(R,3.40),(8.6,2.95),(8.2,2.4),(7.4,1.0),(6.4,.15),(5.6,0),(0,0)];torna('kase',yuvarla(P,.35,5),p,200);torna('cizgi',[(10.35,3.45),(10.36,3.51),(10.60,3.545),(10.62,3.50)],c,200)
    mk=gurultu(mal('mk',(.88,.66,.27),.34,sss=.4,so=.3,sr=(1,.75,.35),coat=.25),(.84,.60,.22),(.92,.73,.36),.8);rg=random.Random(11)
    for i in range(210):
        r0=rg.uniform(.8,6.7);a0=rg.random()*6.283;L=rg.uniform(2.2,4.6);N=[];cx,cy=rg.gauss(0,.9),rg.gauss(0,.9);t0=rg.random()*9;kat_=rg.uniform(0,1)
        for k in range(26):
            q=k/25;a=a0+L*q;r=r0+1.3*noise.noise(Vector((q*2.2,t0,i)));x,y=cx+r*math.cos(a),cy+r*math.sin(a);d=math.hypot(x,y);tep=.95+3.4*max(0,1-(d/7.9)**2)*(.35+.65*kat_)+.55*noise.noise(Vector((q*3,t0+4,i)));N.append((x,y,max(.85+max(0,d-5.9)*.95,tep)))
        boru('m',N,.155,mk,8)
    sos=gurultu(mal('sos',(.50,.045,.012),.24,sss=.3,so=.3,sr=(1,.25,.1),coat=.55,bump=(1.8,.7,.18)),(.36,.022,.008),(.66,.10,.025),1.3);L=[]
    for i in range(110):a=rg.random()*6.283;r=4.3*rg.random()**.6;L.append(kure('s',(r*math.cos(a),r*math.sin(a),4.50-.075*r*r+rg.uniform(-.1,.18)),rg.uniform(.45,.9),None,12,9,(1,1,.55)))
    for a,u in ((.4,5.9),(1.7,5.5),(2.9,5.9),(4.1,5.6),(5.2,6.0)):
        for k in range(7):r=3.2+(u-3.2)*k/6;L.append(kure('s',(r*math.cos(a+.05*k),r*math.sin(a+.05*k),4.5-.078*r*r-.04*k),.52-.03*k,None,10,8,(1,1,.6)))
    birles(L,sos,.12,3,.5);fs=mal('fes',(.035,.17,.018),.34,sss=.2,so=.15,coat=.2,bump=(1.4,.6,.14))
    for a,s,z in ((.5,3.0,5.10),(2.5,2.8,5.10),(4.4,2.7,5.10),(1.5,2.0,5.40)):yaprak(.15*math.cos(a),.15*math.sin(a)+.2,z,s,a,fs,.62,.40)
    pm=mal('pm',(.93,.84,.58),.6,sss=.3,so=.3)
    for i in range(30):a=rg.random()*6.283;r=1.8+3.6*rg.random();kutu('p',(rg.uniform(.5,1.1),rg.uniform(.22,.42),.06),pm,(r*math.cos(a),r*math.sin(a),5.12-.078*r*r),(rg.uniform(-.4,.4),rg.uniform(-.4,.4),rg.random()*3),.02,1)
    catal(17.5,yer=(-8.7,-4.6,3.9),rot=1.95,z=.1)
@urun(18.4,(0,0,3.2))
def salata():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);R=10.0
    P=[(0,.5),(3.4,.5),(5.7,1.6),(7.7,4.0),(8.55,6.5),(8.88,6.75),(9.0,6.6),(8.2,3.9),(6.1,1.1),(3.9,.12),(3.4,0),(0,0)];torna('kase',yuvarla(P,.4,5),p,200);torna('cizgi',[(8.50,6.05),(8.55,6.06),(8.66,6.40),(8.62,6.45)],c,200);rg=random.Random(21)
    for kt,(n,r,z,b) in enumerate(((12,6.4,5.0,5.0),(10,4.0,5.6,4.8),(7,1.8,6.2,4.4))):
        for i in range(n):
            a=2*PI*(i+.5*kt)/n+rg.uniform(-.2,.2);marul_(r*.35*math.cos(a),r*.35*math.sin(a),z+rg.uniform(-.2,.3),b*rg.uniform(.85,1.1)*(1.0+(.16 if kt==0 else 0)),a+rg.uniform(-.4,.4),i+kt*20,rg.uniform(.8,1.05),1.25,koyu=1 if (i+kt)%5==2 else 0,egim=.35)
    # yapraklar kâsenin duvarını delmesin: ağız çizgisinin altında iç yüzeye kadar
    bpy.context.view_layer.update();IZ,IR=(.5,1.6,4.0,6.5,6.75),(3.4,5.7,7.7,8.5,8.75)
    for o in [o for o in bpy.data.objects if o.type=='MESH' and o.name.split('.')[0] not in('kase','cizgi') and not o.is_shadow_catcher]:
        MW=o.matrix_world.copy();MT=MW.inverted()
        for v in o.data.vertices:
            q=MW@v.co;r=math.hypot(q.x,q.y);en=float(np.interp(q.z,IZ,IR))-.30 if q.z<6.95 else 9.3
            if r>en:k=en/r;v.co=MT@Vector((q.x*k,q.y*k,max(q.z,.8)))
    dm=mal('kiraz',(.62,.035,.014),.14,sss=.4,so=.4,sr=(1,.25,.12),coat=.7)
    for x,y in ((3.6,2.6),(-2.6,3.7),(-4.4,-1.2),(1.0,-4.4),(4.9,-1.7)):
        L0=set(bpy.data.objects);domates_d(1.42,(0,0,0),(0,0,rg.random()*6),.5);kure('alt',(0,0,-.05),1.40,dm,28,16,(1,1,.9),f=lambda q:1 if q.z<0 else .02+.98*(1-q.z*0) if q.z<.02 else math.sqrt(max(1e-4,1-q.z*q.z))*.999);M=Matrix.Translation((x,y,7.55+rg.uniform(-.1,.2)))@Matrix.Rotation(rg.random()*6,4,'Z')@Matrix.Rotation(rg.uniform(-.45,.45),4,'X')
        for o in [o for o in bpy.data.objects if o not in L0]:
            if o.name.startswith('alt'):bpy.data.objects.remove(o)
            else:o.matrix_world=M@o.matrix_basis
        kure('kd',(x,y,7.05),1.36,dm,28,16,(1,1,.55))
    for x,y in ((.2,1.2),(1.9,.2),(-1.6,.6),(-.6,-2.3),(2.8,-3.6),(-4.8,1.7),(5.3,.9)):salatalik(1.55,(x,y,7.75+rg.uniform(-.1,.25)),(rg.uniform(-.5,.5),rg.uniform(-.5,.5),rg.random()*6))
    so=renkli(mal('sogan',(.55,.10,.28),.3,sss=.4,so=.2,coat=.3))
    for x,y,s in ((-.6,2.9,1.7),(2.7,1.3,1.5),(-2.9,-1.6,1.6),(3.5,-2.4,1.4)):
        o=torna('sog',[(s,0),(s+.10,.14),(s+.2,0),(s+.1,-.14),(s,0)],so,64,renk=lambda x,y,z,s=s:((.42,.05,.20) if math.hypot(x,y)>s+.11 else (.86,.72,.80)));o.location=(x,y,8.05);o.rotation_euler=(rg.uniform(-.5,.5),rg.uniform(-.5,.5),0)
    cv=gurultu(mal('ceviz',(.46,.26,.11),.6,bump=(3,.8,.14)),(.34,.17,.06),(.60,.38,.18),2)
    for x,y,a in ((.9,3.6,.3),(-3.4,1.4,1.5),(1.7,-1.6,2.2),(-1.8,-3.9,.8),(4.4,.0,2.8)):kure('cv',(x,y,8.15),.95,cv,36,22,(1.2,.92,.55),(.2,.1,a),lambda q:1+.20*noise.noise(q*3.1)+.16*math.sin(q.x*7+math.sin(q.y*5)*1.2)*(1-abs(q.y))-.20*math.exp(-(q.y*7)**2))
