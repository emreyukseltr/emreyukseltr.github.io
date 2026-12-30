# etkinlik masası. python masa.py <yemek:tadim|tepsi> <hepsi:0|1> <isik,..> ornek en
import sys
YEM,DZ,ISIK,ORN,EN=sys.argv[1],sys.argv[2],sys.argv[3].split(','),int(sys.argv[4]),int(sys.argv[5])
GUL_,KAD_=DZ[0]=='1',DZ[1]=='1'
K='/tmp/ey/arc/'
kod=open(K+'plan.py').read().split('def yuvarlak(')[0].replace("yon,ISIK,ORN,EN=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]),int(sys.argv[4])","")
exec(kod)
from PIL import Image as PI
import numpy as np
random.seed(9)
for n in('Mapping',):MASA.node_tree.nodes[n].inputs['Scale'].default_value=(1/2.6,1/1.56,1)
b=MASA.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.16;b.inputs['Coat Weight'].default_value=.4;b.inputs['Coat Roughness'].default_value=.05
SER=mat('seramik',(.012,.011,.011),0,.22,kaplama=.7);ALT=mat('altin',(.86,.56,.22),1,.20)
MUM=mat('mum',(.80,.66,.45),0,.5);MUM.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.4
ALEV=mat('alev',(1,.6,.2),0,.5,(1,.55,.17),38 if 'mum' in ISIK else 0);MUMU=mat('mumu',(.80,.62,.38),0,.5,(1,.36,.07),.9 if 'mum' in ISIK else 0)
NEO=mat('neon',(.9,.8,.6),0,.3,(1,.60,.20),9 if 'neon' in ISIK else 0)
CAM_=mat('cam',(1,1,1),0,.0,gecir=1);CAM_.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.45
SIVI=[mat('sv%d'%i,c,0,.05,c,.10 if 'taban' in ISIK else .05,gecir=.45) for i,c in enumerate([(1,.17,.07),(1,.42,.05),(.85,.05,.16)])]
GUL=[mat('g%d'%i,c,0,.55,kadife=.4) for i,c in enumerate([(.33,.003,.010),(.22,.002,.006),(.45,.010,.018)])];CIC=[mat('c%d'%i,c,0,.6,kadife=.3) for i,c in enumerate([(.62,.46,.32),(.55,.25,.20),(.40,.02,.03),(.70,.55,.40)])];YES=mat('yes',(.012,.045,.016),0,.6)
def torna(pr,m,yer,seg=64,olc=1):
    n=len(pr);v=[];f=[]
    for i in range(seg):
        t=i/seg*2*math.pi
        for r,z in pr:v.append((r*olc*math.cos(t),r*olc*math.sin(t),z*olc))
    for i in range(seg):
        j=(i+1)%seg
        for q in range(n-1):f.append((i*n+q,j*n+q,j*n+q+1,i*n+q+1))
    me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);return koy(me,m,yer)
TZ=.76
def tabak(x,y,r=.145):
    torna([(0,.006),(r*.62,.006),(r*.70,.010),(r*.97,.020),(r,.024),(r*.99,.019),(r*.70,.004),(r*.6,0),(0,0)],SER,(x,y,TZ));halka(r*.995,.0016,TZ+.0235,ALT,(x,y))
def yemek(ad,x,y,g,don=0,yuk=.03):
    f=K+f'k/c-{ad}.png';im=PI.open(f);A=np.asarray(im.resize((90,round(90*im.height/im.width)),PI.LANCZOS)).astype('f4')/255;al=A[...,3];L=(A[...,:3]@np.array([.3,.59,.11]))
    import cv2
    h=cv2.GaussianBlur((cv2.distanceTransform((al>.5).astype('u1'),cv2.DIST_L2,5)/90*3.2).clip(0,1)**.6,(0,0),1.6)*yuk+cv2.GaussianBlur(L,(0,0),1.)*al*yuk*.35
    H,W=al.shape;s=g/W;v=[((i-W/2)*s,(H/2-j)*s,h[j,i]) for j in range(H) for i in range(W)];fa=[(j*W+i,(j+1)*W+i,(j+1)*W+i+1,j*W+i+1) for j in range(H-1) for i in range(W-1) if al[j:j+2,i:i+2].max()>.03]
    me=bpy.data.meshes.new('y');me.from_pydata(v,[],fa);uv=me.uv_layers.new()
    for lo in me.loops:
        q=lo.vertex_index;uv.data[lo.index].uv=((q%W+.5)/W,1-(q//W+.5)/H)
    m=bpy.data.materials.get('ye-'+ad)
    if not m:
        m=mat('ye-'+ad,ruf=.38);t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f);t.links.new(i.outputs[0],b.inputs['Base Color']);t.links.new(i.outputs[1],b.inputs['Alpha'])
        g_=t.nodes.new('ShaderNodeGamma');g_.inputs[1].default_value=1.35;t.links.new(i.outputs[0],g_.inputs[0]);t.links.new(g_.outputs[0],b.inputs['Base Color'])
    koy(me,m,(x,y,TZ+.008),don)
def kadeh(x,y,i):# geniş ağızlı mocktail kadehi
    torna([(0,.004),(.034,.004),(.036,.002),(.036,0),(0,0)],CAM_,(x,y,TZ),olc=1.45);torna([(.0042,.003),(.0035,.03),(.0035,.075),(.006,.083),(.030,.098),(.044,.120),(.047,.140),(.045,.158),(.0438,.158),(.0457,.140),(.0425,.121),(.029,.1005),(0,.0925)],CAM_,(x,y,TZ),olc=1.45)
    torna([(0,.0935),(.0285,.1015),(.0418,.122),(.0447,.139),(.0445,.146),(0,.146)],SIVI[i%3],(x,y,TZ),olc=1.45);halka(.0444*1.45,.0016,TZ+.158*1.45,ALT,(x,y))
    for k in range(4):
        t=random.random()*6.28;o=kutu(.026,.026,0,.026,CAM_,(x+.026*math.cos(t+k*1.6),y+.026*math.sin(t+k*1.6)),random.random(),pah=.002);o.location.z=TZ+.196;o.rotation_euler=(random.random()*.6,random.random()*.6,random.random())
def catal(x,y,don):
    for dx in(-.185,.178,.200):
        o=kutu(.011,.19,0,.0035,ALT,(x+dx*math.cos(don),y+dx*math.sin(don)),don,pah=.0012,r=.004);o.location.z=TZ+.0005
def mum(x,y,h,r=.034):
    torna([(0,0),(r*1.5,0),(r*1.6,.004),(r*1.5,.009),(0,.009)],ALT,(x,y,TZ));torna([(0,h-.012),(r*.55,h-.010),(r*.86,h),(r,h-.003),(r,.009),(0,.009)],MUMU,(x,y,TZ))
    if 'mum' in ISIK:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=12,radius=.0085,location=(x,y,TZ+h+.013));o=bpy.context.object;o.scale=(1,1,2.3);o.data.materials.append(ALEV);isik('POINT',(x,y,TZ+h+.05),3.4,(1,.52,.19),.012)
def yaprak_(m_,o_,s,n=5):
    pass
def petal(yerler,mats,s0,s1):
    v=[];f=[];mi=[]
    for (x,y,z,a,b,c) in yerler:
        s=random.uniform(s0,s1);R=Matrix.Rotation(a,3,'Z')@Matrix.Rotation(b,3,'X')@Matrix.Rotation(c,3,'Y');k=len(v);N=5
        for j in range(N):
            for i in range(N):
                u=i/(N-1)*2-1;w=j/(N-1);g=math.sin(math.pi*min(1,.18+w*.86))**.6*(.75+.25*w);v.append(Vector((x,y,z))+R@Vector((u*g*s*.62,(w-.5)*s*1.15,s*(.30*u*u*g+.22*(w-.4)**2))))
        for j in range(N-1):
            for i in range(N-1):f.append((k+j*N+i,k+j*N+i+1,k+(j+1)*N+i+1,k+(j+1)*N+i))
        mi+=[random.randrange(len(mats))]*((N-1)**2)
    me=bpy.data.meshes.new('pt');me.from_pydata(v,[],f)
    for m in mats:me.materials.append(m)
    me.polygons.foreach_set('material_index',mi)
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new('pt',me);C.objects.link(o);return o
# --- masa: baştan bakış ---
MW,MD=1.30,3.3
o=kutu(MW,MD,TZ-.045,TZ,MASA,(0,.55),pah=.006,r=.05)
kutu(MW+.004,MD+.004,TZ-.030,TZ-.018,ALT,(0,.55),pah=.002,r=.05);kutu(.5,2.2,0,TZ-.05,SIY,(0,.6))
OT=[(-.43,-.52),(-.43,.42),(-.43,1.36),(.43,-.52),(.43,.42),(.43,1.36)];ANA=['steak-lobster','lamb-chops','parmesan-chicken','seafood-pasta','beef-short-ribs','rose-pasta'];rs=random.Random(3)
for i,(x,y) in enumerate(OT):
    d=math.pi/2 if x>0 else -math.pi/2;tabak(x,y,.165);sg=1 if x>0 else -1
    for dy in(-.205,.195,.220):
        o=kutu(.20,.011,0,.0035,ALT,(x+sg*.01,y+dy*sg),0,pah=.0012,r=.004);o.location.z=TZ+.0005
    if YEM=='tadim':
        yemek(ANA[i],x,y,.255 if ANA[i]!='lamb-chops' else .265,d+rs.uniform(-.3,.3));tabak(x-sg*.22,y+.255,.088);yemek('chocolate-lava-cake' if i%2 else 'peri-peri-shrimps',x-sg*.22,y+.255,.125,rs.random()*6,.018)
    if KAD_:kadeh(x-sg*.20,y-.235,i)
if YEM=='tepsi':
    for y,ad in((-.12,'meat-platter'),(.98,'meat-platter')):
        tabak(0,y,.245);yemek(ad,0,y,.385,rs.random()*6,.045)
for x,y,h in((-.075,-.62,.10),(.06,-.56,.16),(-.05,.42,.15),(.07,.50,.09),(.0,.36,.06),(-.06,1.50,.17),(.06,1.56,.11)):
    if 'mum' in ISIK:mum(x,y,h)
if GUL_:
    P=[]
    for i in range(330):
        y=random.uniform(-.95,2.05);x=random.gauss(0,.17);
        if YEM=='tepsi' and min(math.hypot(x,y+.12),math.hypot(x,y-.98))<.27:continue
        if any(math.hypot(x-a,y-b)<.19 for a,b in OT) or abs(x)>.60:continue
        P.append((x,y,TZ+random.uniform(.006,.012),random.random()*6.28,random.gauss(0,.28),random.gauss(0,.28)))
    petal(P,GUL,.030,.050)
def kapi(m,yer,don,n=13):
    a0,a1=-1.35,1.35;N=n*10;w=lambda i:.016*abs(math.sin(math.pi*i/10))**.7
    p=[((.355+w(i))*math.cos(a0+(a1-a0)*i/N),(.355+w(i))*math.sin(a0+(a1-a0)*i/N)) for i in range(N+1)]+[((.285-w(i))*math.cos(a0+(a1-a0)*i/N),(.285-w(i))*math.sin(a0+(a1-a0)*i/N)) for i in range(N,-1,-1)]
    profil(p,.38,.885,m,yer,don,pah=.012)
for m_ in(KAD,ZUM):
    b=m_.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.85;b.inputs['Sheen Weight'].default_value=.35;b.inputs['Specular IOR Level'].default_value=.15
KAD.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.13,.0025,.006,1);ZUM.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.003,.045,.034,1)
# sandalyeler
for i,(x,y) in enumerate(OT):
    s=1 if x>0 else -1;X_=x+s*.62;m=KAD if i%2==0 else ZUM
    kutu(.52,.56,.30,.47,m,(X_,y),pah=.05,r=.12);kapi(m,(X_-s*.03,y),0 if s>0 else math.pi);yay(.265,.375,-1.35,1.35,.885,.892,ALT,(X_-s*.03,y),0 if s>0 else math.pi,pah=.002)
# arka duvar ve panolar
PER=mat('per',(.105,.0045,.009),0,.8);b_=PER.node_tree.nodes['Principled BSDF'];b_.inputs['Sheen Weight'].default_value=.22;b_.inputs['Specular IOR Level'].default_value=.12
rp=random.Random(5);nx,nz=1500,14;fz=[rp.uniform(-.9,.9) for _ in range(60)]
def dalga(x,z):
    q=x/.27;i=int(q+30)%60;f=q-math.floor(q);k=fz[i]*(1-f)+fz[(i+1)%60]*f
    return .085*math.sin(6.283*q+k*1.5+.10*math.sin(z*1.7+i))*(1+.35*k)+.02*math.sin(12.57*q+k*3)
v=[(-6.5+13*i/nx,4.22+dalga(-6.5+13*i/nx,3.9*j/nz),3.9*j/nz) for j in range(nz+1) for i in range(nx+1)]
me=bpy.data.meshes.new('perde');me.from_pydata(v,[],[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]);me.materials.append(PER)
for p in me.polygons:p.use_smooth=True
C.objects.link(bpy.data.objects.new('perde',me))

def cer(x0,x1,z0,z1,y=4.28):
    for a,b,c,d in((x0,z0,x1,z0),(x1,z0,x1,z1),(x1,z1,x0,z1),(x0,z1,x0,z0)):
        w_=max(abs(c-a),.022)+ (.022 if a!=c else 0);kutu(w_,.02,min(b,d)-.011,max(b,d)+.011,ALT,((a+c)/2,y),pah=.004)
bpy.ops.mesh.primitive_plane_add(size=20);bpy.context.object.data.materials.append(MER);MER.node_tree.nodes['Mapping'].inputs['Scale'].default_value=(4,4,1)
# neon kemer
AY,AZ,AR=3.35,1.50,1.10
def dik(o):o.rotation_euler=(math.pi/2,0,0);return o
def kemer():
    for r,m,k in((AR,ALT,.022),(AR-.085,NEO,.011)):
        o=halka(r,k,AZ,m,(0,AY));dik(o)
    F=[];G=[]
    for i in range(150):
        t=random.choice([random.gauss(2.75,.36),random.gauss(5.75,.38),random.gauss(2.75,.36)]);r=AR+random.gauss(.02,.10);x,z=r*math.cos(t),AZ+r*math.sin(t);y=AY-random.uniform(.02,.16);R_=random.uniform(.045,.085);ci=random.randrange(1)
        for l,(n,q,eg) in enumerate(((5,.25,.5),(6,.55,.9),(7,.9,1.25))):
            for j in range(n):
                a=j/n*6.283+l*.5+random.uniform(-.2,.2);F.append((x+R_*q*.55*math.cos(a),y-R_*(.5-.2*l),z+R_*q*.55*math.sin(a),0,0,0,a,eg,R_,l))
    v=[];f=[];mi=[];ren=0
    for q,(x,y,z,_,_,_,a,eg,R_,l) in enumerate(F):
        if q%18==0:ren=random.choices(range(4),[4,3,2,4])[0]
        k=len(v);N=4;ex=Vector((math.cos(a),0,math.sin(a)));up=Vector((0,-1,0));yan=ex.cross(up)
        for j in range(N):
            for i in range(N):
                u=i/(N-1)*2-1;w=j/(N-1);e=eg*w*1.05;v.append(Vector((x,y,z))+ex*(R_*.62*math.sin(e)*(1-.15*u*u))+up*(R_*.62*(math.cos(e)-.5)*(1-.2*u*u))+yan*(u*R_*.46*(1-.35*w*w)))
        for j in range(N-1):
            for i in range(N-1):f.append((k+j*N+i,k+j*N+i+1,k+(j+1)*N+i+1,k+(j+1)*N+i))
        mi+=[ren]*((N-1)**2)
    me=bpy.data.meshes.new('ck');me.from_pydata(v,[],f)
    for m in CIC:me.materials.append(m)
    me.polygons.foreach_set('material_index',mi)
    for p in me.polygons:p.use_smooth=True
    C.objects.link(bpy.data.objects.new('ck',me))
    petal([(( AR+random.gauss(.02,.14))*math.cos(t),AY-.02+random.uniform(-.06,.05),AZ+(AR+random.gauss(.02,.14))*math.sin(t),random.random()*6.3,1.57+random.gauss(0,.5),random.gauss(0,.6)) for t in [random.choice([random.gauss(2.75,.44),random.gauss(5.75,.46)]) for _ in range(420)]],[YES],.07,.13)
if 'neon' in ISIK or any(k in ISIK for k in('dogum','yil','ev')):kemer()
YZ={'dogum':('Happy','Birthday'),'yil':('Happy','Anniversary'),'ev':('Arcadian',)}
for k_,s_ in YZ.items():
    if k_ in ISIK:
        NY=mat('ny',(1,.8,.5),0,.3,(1,.56,.17),6);fo=bpy.data.fonts.load(K+'font/sac.ttf')
        for i,t_ in enumerate(s_):
            cu=bpy.data.curves.new('y','FONT');cu.body=t_;cu.font=fo;cu.align_x='CENTER';cu.size=(.56 if k_=='yil' else .64) if len(s_)>1 else .74;cu.extrude=.005;cu.offset=-.0045;cu.bevel_depth=.0045;cu.materials.append(NY);o=bpy.data.objects.new('y',cu);C.objects.link(o);o.location=(0 if len(s_)==1 else (-.16 if i==0 else .06),AY-.04,AZ+(.17 if i==0 else -.32) if len(s_)>1 else AZ-.10);o.rotation_euler=(math.pi/2,0,0)
if 'taban' in ISIK:
    isik('AREA',(0,.6,3.4),62,(1,.80,.58),1.3,hedef=(0,.6,0));isik('AREA',(-4,-2,3.5),34,(.70,.78,1.),2.5,hedef=(0,.8,.6));isik('AREA',(3.6,3.,3.6),40,(1,.42,.28),1.5,hedef=(0,2,.8))
if 'taban' in ISIK:
    for x_,g_ in((-3.3,15),(-1.75,11),(1.75,11),(3.3,15)):
        o=isik('AREA',(x_,3.72,.05),g_,(1,.47,.24),.22,hedef=(x_,4.35,2.4))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.4,.36,.42,1);w.node_tree.nodes['Background'].inputs[1].default_value=.035 if 'taban' in ISIK else 0
if 'taban' not in ISIK:
    for m in(CIZ,CAMK):m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
c=bpy.data.cameras.new('k');k=bpy.data.objects.new('k',c);C.objects.link(k);S.camera=k;c.sensor_width=36;c.lens=29;k.location=(0,-2.12,2.08);k.rotation_euler=(Vector((0,1.35,1.10))-k.location).to_track_quat('-Z','Y').to_euler()
S.render.resolution_x=EN;S.render.resolution_y=round(EN*.75)
S.render.engine='CYCLES';Q=S.cycles;Q.device='CPU';Q.samples=ORN;Q.use_adaptive_sampling=True;Q.adaptive_threshold=.03;Q.use_denoising=True;Q.denoiser='OPENIMAGEDENOISE';Q.max_bounces=9;Q.transmission_bounces=8;Q.sample_clamp_indirect=3;Q.caustics_reflective=False;Q.caustics_refractive=False
S.view_settings.view_transform='Standard';S.view_settings.look='None';S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16'
S.render.filepath=K+f'is/masa-{YEM}{DZ}-{"_".join(ISIK)}.exr';bpy.ops.render.render(write_still=True);print('BITTI',S.render.filepath)
i=bpy.data.images.load(S.render.filepath);a=np.empty(len(i.pixels),'f4');i.pixels.foreach_get(a);np.save(S.render.filepath[:-4]+'.npy',a.reshape(i.size[1],i.size[0],4)[::-1,:,:3].astype('f2'));os.remove(S.render.filepath)
