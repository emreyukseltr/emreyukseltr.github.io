# v/bin/python masa.py <px> <örnek> <eğim> <ürün> [...]  → masa_c/<ürün>.png   (QR menü örneğinin ürün görselleri)
from masa_ortak import *
PX=int(sys.argv[1]);SP=int(sys.argv[2]);EG=float(sys.argv[3]);LIS=sys.argv[4:]
KLS=os.environ.get('KLS','masa_c');os.makedirs(KLS,exist_ok=True)
U={}
KARE={'filtre':20,'limonata':23,'buzlulatte':22.5,'soda':24,'cay':19}   # uzun ürünlerin karesi (cm)
def urun(cap,mrk=(0,0,1.5)):
    # cap: masada kapladığı çap (cm); kare = çap*1.28 (gölge payı)
    def d(f):U[f.__name__]=(cap,mrk,f);return f
    return d
# --- dokular
def dok_cay():
    n=512;x,y=koord(n);r=np.hypot(x,y);c=kar(hx('#5a0f02'),hx('#8e2205'),yum(.25,.8,r));c=kar(c,np.broadcast_to(hx('#e2762a'),c.shape),yum(.80,.985,r));return kaydet('cay',c)
def dok_krema_(ad,ic,dis,koyu,toh,cizgi=.35):
    # espresso kreması: kaplan çizgili altın kahve
    n=768;x,y=koord(n);r=np.hypot(x,y);g=gurul(n,3,toh);h=gurul(n,9,toh+1);k=gurul(n,60,toh+2,3);s=.5+.5*np.sin((r*13+g*9+np.arctan2(y,x)*.6))
    c=kar(hx(ic),hx(dis),yum(.2,.85,r+g*.35-.15));c=kar(c,np.broadcast_to(hx(koyu),c.shape),np.clip(cizgi*s*yum(.35,.75,h),0,1));c=kar(c,np.broadcast_to(hx('#e9b878'),c.shape),yum(.72,.92,k)*.45)
    c=kar(c,np.broadcast_to(hx('#6b3512'),c.shape),yum(.93,1,r)*.6);return kaydet(ad,c,.8)
def dok_latte():
    # rozet: iç içe geçmiş yaprak
    n=900;x,y=koord(n);g=gurul(n,4,5);x=x+(g-.5)*.05;y=y+(gurul(n,4,6)-.5)*.05;r=np.hypot(x,y)
    c=kar(hx('#b97a42'),hx('#99602f'),yum(.35,1,r));c=c*(1-.10*gurul(n,40,8,3)[...,None])
    v=y*1.02+.02;ust=.66;alt=-.70;t=np.clip((v-alt)/(ust-alt),0,1);W=.60*np.sin(PI*np.clip(t*.97+.03,0,1))**.72*(1-.22*t)
    ic=yum(1.02,.94,np.abs(x)/np.maximum(W,1e-3))*(v>alt)*(v<ust)
    faz=(v*1.0+.95*np.abs(x)**1.35*(1.1-.15*t))*37;b=yum(-.62,-.28,np.sin(faz+g*1.5));sap=yum(.022,.008,np.abs(x+.012*np.sin(v*9)))*(v>alt-.02)*(v<ust-.02)
    hx_,hy=x/.21,(v-ust+.04)/.19;kalp=((hx_**2+hy**2-.72)**3-hx_**2*hy**3<0)*1.0
    m=np.clip(np.maximum(ic*b*(1-sap*.9),kalp),0,1);m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(4)))/255
    cev=yum(.80,.86,r)*yum(.94,.89,r)*.32*yum(.3,.7,gurul(n,5,12));m=np.maximum(m,cev);c=kar(c,np.broadcast_to(hx('#f7ead6'),c.shape),m);return kaydet('latte',c,1)
def dok_kapucino():
    n=900;x,y=koord(n);g=gurul(n,3,21);r=np.hypot(x,y);c=kar(hx('#f6ebda'),hx('#a96a35'),yum(.60,.84,r+(g-.5)*.12));c=kar(c,np.broadcast_to(hx('#7b431b'),c.shape),yum(.88,1,r))
    k=gurul(n,240,23,2)*.6+gurul(n,60,24,3)*.4;toz=(.35*yum(.30,.75,k)+.65*yum(.50,.66,k))*yum(.60,.12,np.hypot(x*1.0,(y-.02)*1.0))*.85;c=kar(c,np.broadcast_to(hx('#5a2f14'),c.shape),toz);return kaydet('kapucino',c,.6)
def dok_turk():
    n=768;x,y=koord(n);r=np.hypot(x,y);g=gurul(n,3,31);k=gurul(n,46,32,3);c=kar(hx('#5e3319'),hx('#3c1c0b'),yum(.15,.9,r+(g-.5)*.6));c=kar(c,np.broadcast_to(hx('#b07f4e'),c.shape),yum(.46,.80,k)*.6*yum(.35,.75,g+.35*yum(.45,.9,r)));c=kar(c,np.broadcast_to(hx('#33170a'),c.shape),yum(.86,1,r)*.8)
    rg=np.random.default_rng(4)
    for i in range(70):
        a=rg.random()*6.283;q=.45+.47*rg.random()**.5;cx,cy=q*np.cos(a),q*np.sin(a);R=.010+.028*rg.random()**2;d=np.hypot(x-cx,y-cy);c=kar(c,np.broadcast_to(hx('#d9b083'),c.shape),yum(R*1.0,R*.8,d)*yum(R*.45,R*.8,d)*.8)
    return kaydet('turk',c,.7)
def dok_caytabak():
    # kırmızı beyaz çay tabağı: kenarda kırmızı damlalar, altın çizgi
    n=1000;x,y=koord(n);r=np.hypot(x,y);a=np.arctan2(y,x);c=np.ones((n,n,3))*np.array([.90,.885,.85]);k=12;q=np.abs(((a/(2*PI)*k)%1)-.5)*2;w=yum(.60,.92,r)*yum(.955,.93,r)
    m=yum(.86,.80,q+(1-w)*.9)*(r<.955)*(r>.60);c=kar(c,np.broadcast_to(np.array([.72,.055,.03]),c.shape),m);c=kar(c,np.broadcast_to(np.array([.80,.60,.28]),c.shape),yum(.962,.968,r)*yum(.992,.986,r)*.95);c=kar(c,np.broadcast_to(np.array([.72,.055,.03]),c.shape),yum(.545,.55,r)*yum(.575,.57,r));return kaydet('caytabak',c,.5)
# --- ürünler
def kup_seker(x,y,z,d,t=0):
    m=mal('seker',(.88,.87,.84),.55,sss=.25,so=.1,bump=(26,.5,.04));return kutu('seker',(1.5,1.5,1.25),m,(x,y,z+.62),(0,0,d),.14,3)
@urun(12.4,(0,0,2.4))
def cay():
    p=mal('ct',(1,1,1),.16,coat=.7,dok=dok_caytabak());R=5.9;P=[(0,.36),(2.6,.36),(2.75,.42),(3.0,.62),(4.4,.86),(5.5,1.25),(R,1.62),(R+.03,1.56),(5.5,1.0),(4.2,.55),(3,.18),(2.7,0),(0,0)]
    torna('tabak',yuvarla(P,.25,4),p,180,uv=lambda x,y,z:(x/R*.5+.5,y/R*.5+.5))
    # ince belli bardak: dış ve iç yüzey
    D=[(1.75,.46),(2.15,.56),(2.42,1.0),(2.46,1.6),(2.30,2.5),(2.02,3.5),(1.93,4.2),(2.02,4.9),(2.36,6.0),(2.72,7.2),(2.92,8.3)];g=cam()
    def pur(D):
        n=60;A=np.array(D);t=np.r_[0,np.cumsum(np.hypot(*np.diff(A,axis=0).T))];q=np.linspace(0,t[-1],n)
        from numpy import interp
        x,z=interp(q,t,A[:,0]),interp(q,t,A[:,1])
        for _ in range(5):x[1:-1]=(x[:-2]+2*x[1:-1]+x[2:])/4;z[1:-1]=(z[:-2]+2*z[1:-1]+z[2:])/4
        return list(zip(x,z))
    E=pur(D);k=.15;torna('bardak',[(0,.46)]+E+[(2.90,8.40),(2.80,8.40)]+[(r-k,z) for r,z in reversed(E[9:])]+[(0,1.15)],g,128)
    Lz=7.25;S=[(r-k+.045,z) for r,z in E[10:] if z<Lz];rs=S[-1][0]-.01
    torna('cay',[(0,1.18)]+S+[(rs,Lz),(rs-.12,Lz-.05),(0,Lz-.06)],sivi('cayS',(.86,.20,.03),.62),128)
    kup_seker(3.7,2.1,.62,.5);kup_seker(4.35,.55,.75,-.2);kasik(8.8,yer=(-3.55,-2.0,1.05),rot=-.98,z=.15)
@urun(16.4,(0,0,2.6))
def latte():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);tabak(8,p,c,1.5);fincan(5.1,6.2,p,c,.50,(0,0,.34),1,2.0,2.2)
    disk('s',4.78,5.75,mal('l',(1,1,1),.34,coat=.35,dok=dok_latte()),f=lambda x,y:.12*max(0,(math.hypot(x,y)/4.78-.9)*10)**2*.6);kasik(11,yer=(.6,-6.35,1.02),rot=.10)
@urun(19.6,(0,0,1.8))
def cheesecake():
    p=porselen();c=mal('cz',KIRMIZI,.25,coat=.6);tabak(9.6,p,c,1.7)
    b=12.2;y=3.55;P=[(-b/2,0)];n=14
    for i in range(n+1):a=-.335+.67*i/n;P.append((-b/2+b*math.cos(a),b*math.sin(a)))
    pey=gurultu(mal('pey',(.86,.74,.50),.5,sss=.35,so=.5,sr=(1,.75,.45),bump=(6,.12,.1)),(.86,.755,.52),(.88,.78,.57),.8);bis=gurultu(mal('bis',(.36,.17,.06),.85,bump=(5,.9,.22)),(.27,.115,.035),(.46,.24,.095),4)
    g=lambda v:tuple(.05*noise.noise(v*.9+Vector((i*9,0,0))) for i in range(3))
    uzat('taban',P,.95,bis,.08,2,.34,0,(0,0),bol=.45,f=lambda v:tuple(.09*noise.noise(v*2.4+Vector((i*9,0,0))) for i in range(3)))
    uzat('govde',P,3.5,pey,.16,4,1.27,0,(0,0),bol=.5,f=g)
    # çilek sosu: üstte damla kenarlı parlak tabaka
    sos=mal('sos',(.42,.012,.012),.06,sss=.12,so=.25,coat=.9);bpy.ops.mesh.primitive_uv_sphere_add
    L=[];rnd=random.Random(5)
    for i in range(70):
        t=rnd.random();x=-b/2+3.6+t*7.0;w=max(.2,(x+b/2)*math.tan(.335)-.35);q=rnd.uniform(-1,1)*w*.93;r=rnd.uniform(.65,1.0);L.append(kure('s',(x,q,4.74),r,None,16,12,(1,1,.30)))
    for x,yy,h in ((-1.6,-1.62,1.5),(.9,-2.48,2.5),(3.0,-3.16,1.3),(5.95,-.9,2.6),(6.05,1.2,1.7)):
        # damla: üstte geniş, ortada ince, ucunda dolgun
        for k in range(30):q=k/29;r=.40-.10*math.sin(PI*min(1,q*1.15))**1.4+.10*math.exp(-(q/.14)**2)+.10*math.exp(-((q-.95)/.13)**2);L.append(kure('s',(x+.05*math.sin(q*4+x),yy+(.05 if abs(yy)>1.2 else 0),4.72-h*q),r,None,14,10,(1,.50,1) if abs(yy)>1.2 else (.50,1,1)))
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.object;r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=.07;r.use_smooth_shade=True;q=o.modifiers.new('y','SMOOTH');q.factor=.6;q.iterations=8;o.data.materials.clear();o.data.materials.append(sos)
    # yan yüzde beyaz tabağın yansıması sosu soldurmasın: parlaklık yalnız üstte
    nt=sos.node_tree;pb=[z for z in nt.nodes if z.type=='BSDF_PRINCIPLED'][0];ge=nt.nodes.new('ShaderNodeNewGeometry');sx=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(ge.outputs['Normal'],sx.inputs[0])
    for ad,z0,z1 in (('Coat Weight',.0,.9),('Specular IOR Level',.10,.5)):
        mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.35;mr.inputs[2].default_value=.85;mr.inputs[3].default_value=z0;mr.inputs[4].default_value=z1;nt.links.new(sx.outputs[2],mr.inputs[0]);nt.links.new(mr.outputs[0],pb.inputs[ad])
    # ahududu
    ah=mal('ah',(.62,.03,.055),.32,sss=.5,so=.3,sr=(1,.2,.15),coat=.25)
    def ahu(x,y,z,s,rx,rz):
        L=[]
        for i in range(7):
            f=i/6;h=1.0*f;rr=.62*math.sin(PI*(.30+.62*(1-f)))**.8 if i<6 else .12;n=max(1,int(9*rr/.62)) if i<6 else 1
            for j in range(n):a=2*PI*(j+.5*(i%2))/n;L.append(kure('a',(rr*math.cos(a)*.92,rr*math.sin(a)*.92,h*1.1),.215,ah,12,8))
        M=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Scale(s,4)
        for o in L:o.matrix_world=M@Matrix.Translation(o.location)
    ahu(1.7,.2,5.05,1.25,.25,0);ahu(3.7,-.95,5.05,1.2,1.1,.8);ahu(3.9,1.35,5.05,1.18,-1.0,.5);ahu(6.0,-4.3,1.15,1.1,1.3,.4)
    # nane
    yap=mal('nane',(.05,.20,.03),.42,sss=.2,so=.15,bump=(3,.4,.1))
    for a,s in ((2.4,1.5),(3.5,1.25),(1.4,1.1)):yaprak(2.2+.2*math.cos(a),.4+.2*math.sin(a),6.35,s*1.15,a,yap)
    catal(14.6,yer=(-1.6,-6.2,1.15),rot=.10)
def yaprak(x,y,z,b,a,m,en=.5,kiv=.35):
    V=[];F=[];n=14;k=9
    for i in range(n+1):
        t=i/n;w=b*en*math.sin(PI*min(1,t**.8))**.85*(1-.12*t)
        for j in range(k):
            u=-1+2*j/(k-1);dis=1+.05*math.sin(t*34)*abs(u)**3;V.append((b*t,w*u*dis,b*kiv*(math.sin(PI*t*.8)*.7)+.22*b*u*u*.6-.03*b*math.cos(t*22)*abs(u)*.5))
    for i in range(n):
        for j in range(k-1):F.append((i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1))
    o=obj('yaprak',V,F,m);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.05;o.location=(x,y,z);o.rotation_euler=(0,0,a);return o
if os.path.exists('masa_urun.py'):exec(open('masa_urun.py',encoding='utf-8').read())
if __name__=='__main__':
    import time,json;BIL={}
    for ad in (LIS if LIS!=['hepsi'] else list(U)):
        t=time.time();cap,mrk,f=U[ad];random.seed(7);KR=KARE.get(ad,cap*1.42);sifirla(PX,SP,KR,EG,mrk);BIL[ad]=[cap,KR,*mrk]
        try:
            f();cek(f'{KLS}/{ad}.png')
            if os.environ.get('MASKE','1')=='1':
                sc=bpy.context.scene;[setattr(o,'hide_render',True) for o in bpy.data.objects if o.type=='MESH' and o.is_shadow_catcher];sc.cycles.samples=24;sc.cycles.use_denoising=False;sc.cycles.use_adaptive_sampling=False;sc.cycles.max_bounces=8;cek(f'{KLS}/{ad}_m.png')
            print(ad,cap,round(time.time()-t),'sn',flush=True)
        except Exception as e:
            import traceback;print(ad,'HATA',e,[x.lineno for x in traceback.extract_tb(e.__traceback__)],flush=True)
    p=f'{KLS}/bilgi.json';o=json.load(open(p)) if os.path.exists(p) else {};o.update(BIL);json.dump(o,open(p,'w'))
