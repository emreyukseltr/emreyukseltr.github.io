# salonun üstten planı: her bölgenin ışığı ayrı çıktı.  python plan.py d|m isik[,isik] ornek en
import bpy,math,random,sys,os
from mathutils import Vector,Matrix
yon,ISIK,ORN,EN=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]),int(sys.argv[4])
K='/tmp/ey/arc/';random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=bpy.data.collections.new('x');S.collection.children.link(C)
def mat(ad,renk=(.5,.5,.5),met=0,ruf=.5,emi=None,guc=0,kaplama=0,kadife=0,gecir=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=ruf
    if emi:b.inputs['Emission Color'].default_value=(*emi,1);b.inputs['Emission Strength'].default_value=guc
    if kaplama:b.inputs['Coat Weight'].default_value=kaplama;b.inputs['Coat Roughness'].default_value=.06
    if kadife:b.inputs['Sheen Weight'].default_value=kadife;b.inputs['Sheen Roughness'].default_value=.35;b.inputs['Sheen Tint'].default_value=(min(1,renk[0]*4+.1),min(1,renk[1]*4+.06),min(1,renk[2]*4+.05),1)
    if gecir:b.inputs['Transmission Weight'].default_value=gecir
    return m
def doku(ad,dosya,olcek,ruf=.12,kaplama=.6,coor='Object',bump=0):
    m=mat(ad,ruf=ruf,kaplama=kaplama);t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(dosya,check_existing=True);i.extension='MIRROR'
    c=t.nodes.new('ShaderNodeTexCoord');p=t.nodes.new('ShaderNodeMapping');p.inputs['Scale'].default_value=olcek;t.links.new(c.outputs[coor],p.inputs[0]);t.links.new(p.outputs[0],i.inputs[0]);
    if bump:
        g=t.nodes.new('ShaderNodeMix');g.data_type='RGBA';g.blend_type='MULTIPLY';g.inputs[0].default_value=1;g.clamp_result=False;t.links.new(i.outputs[0],g.inputs[6]);g.inputs[7].default_value=(2.6,2.4,2.2,1);t.links.new(g.outputs[2],b.inputs['Base Color']);b.inputs['Coat Roughness'].default_value=.3
    else:t.links.new(i.outputs[0],b.inputs['Base Color'])
    return m
MER=doku('mermer',K+'is/p-altin.png',(1,1,1),ruf=.42,kaplama=.22,coor='UV',bump=1)
MASA=doku('masa',K+'is/p-altin.png',(1/3.4,1/2.04,1),ruf=.40,kaplama=.15,bump=1)
PIR=mat('pirinc',(.83,.55,.22),1,.22);CIZ=mat('cizgi',(.86,.58,.24),1,.3,(1,.66,.28),.16)
KAD=mat('kadife',(.17,.003,.007),0,.6,kadife=.55);ZUM=mat('zumrut',(.004,.075,.055),0,.6,kadife=1.);KREM=mat('krem',(.52,.42,.32),0,.75,kadife=.5)
SIY=mat('siyah',(.010,.008,.008),0,.35,kaplama=.4);YAP=[mat('y%d'%i,c,0,.6) for i,c in enumerate([(.42,.012,.010),(.60,.03,.016),(.24,.006,.008)])];DAL=mat('dal',(.03,.015,.01),0,.8)
CAM=mat('abajur',(1,.80,.52),0,.4,(1,.50,.16),1.7);CAMK=mat('abajur0',(.55,.45,.34),0,.35,(1,.62,.27),.05);SISE=[mat('s%d'%i,c,0,.1,kaplama=1) for i,c in enumerate([(.30,.10,.02),(.02,.12,.08),(.35,.02,.03),(.5,.35,.12)])]
# zebra: dalga dokusu
def zebra():
    m=mat('zebra',ruf=.7,kadife=.3);t=m.node_tree;b=t.nodes['Principled BSDF'];w=t.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=1.55;w.inputs['Distortion'].default_value=9;w.inputs['Detail'].default_value=2;w.inputs['Detail Scale'].default_value=.7;w.bands_direction='DIAGONAL'
    r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.46;r.color_ramp.elements[1].position=.52;r.color_ramp.elements[0].color=(.012,.009,.008,1);r.color_ramp.elements[1].color=(.62,.52,.38,1)
    c=t.nodes.new('ShaderNodeTexCoord');t.links.new(c.outputs['Object'],w.inputs['Vector']);t.links.new(w.outputs['Fac'] if 'Fac' in w.outputs else w.outputs[1],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color']);return m
ZEB=zebra()
def koy(me,m,yer=(0,0,0),don=0,pah=0,yum=1):
    o=bpy.data.objects.new('o',me);C.objects.link(o);o.location=yer;o.rotation_euler=(0,0,don);me.materials.append(m)
    if yum:
        for p in me.polygons:p.use_smooth=True
    if pah:
        b=o.modifiers.new('b','BEVEL');b.width=pah;b.segments=4;b.limit_method='ANGLE';b.angle_limit=.6
    return o
def profil(nokta,z0,z1,m,yer=(0,0),don=0,pah=.03):
    n=len(nokta);v=[(x,y,z0) for x,y in nokta]+[(x,y,z1) for x,y in nokta];f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);me.validate();o=koy(me,m,(*yer,0),don,pah);
    return o
def daire(r,n=72,a0=0,a1=None):
    a1=a0+2*math.pi if a1 is None else a1;return [(r*math.cos(a0+(a1-a0)*i/n),r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+(abs(a1-a0)<6.28))]
def yay(r0,r1,a0,a1,z0,z1,m,yer,don=0,pah=.05):return profil(daire(r1,48,a0,a1)+daire(r0,48,a0,a1)[::-1],z0,z1,m,yer,don,pah)
def kutu(w,d,z0,z1,m,yer,don=0,pah=.03,r=.0):
    if r:
        p=[]
        for cx,cy,a in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,math.pi/2),(-w/2+r,-d/2+r,math.pi),(w/2-r,-d/2+r,1.5*math.pi)):p+=[(cx+r*math.cos(a+k*math.pi/16),cy+r*math.sin(a+k*math.pi/16)) for k in range(9)]
    else:p=[(w/2,d/2),(-w/2,d/2),(-w/2,-d/2),(w/2,-d/2)]
    return profil(p,z0,z1,m,yer,don,pah)
def halka(R,r,z,m,yer):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=96,minor_segments=10,location=(*yer,z));o=bpy.context.object;o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    return o
def cizgi(p,k=.035,z=.004,kapali=False,m=None):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=k/2;cu.bevel_resolution=2;s=cu.splines.new('POLY');s.points.add(len(p)-1)
    for i,(x,y) in enumerate(p):s.points[i].co=(x,y,z,1)
    s.use_cyclic_u=kapali;cu.materials.append(m or CIZ);o=bpy.data.objects.new('c',cu);C.objects.link(o);o.scale=(1,1,.35);return o
Z={'loca':0,'avize':0,'kose':0,'buyuk':0}
LAMBA=[]
def lamba(x,y,z,b,g=26,r=.09):
    on=b in ISIK
    profil([(p[0]*.6,p[1]*.6) for p in daire(r,24)],z,z+.015,PIR,(x,y),pah=.004);bpy.ops.mesh.primitive_cone_add(vertices=28,radius1=r*1.15,radius2=r*.62,depth=.13,location=(x,y,z+.25));o=bpy.context.object;o.data.materials.append(CAM if on else CAMK)
    for p in o.data.polygons:p.use_smooth=True
    bpy.ops.mesh.primitive_cylinder_add(vertices=10,radius=.012,depth=.2,location=(x,y,z+.1));bpy.context.object.data.materials.append(PIR)
    if on:isik('POINT',(x,y,z+.42),g,(1,.60,.27),.07)
def isik(t,yer,g,renk,b=.1,aci=None,hedef=None):
    l=bpy.data.lights.new('l',t);l.energy=g;l.color=renk
    if t=='AREA':l.size=b
    else:l.shadow_soft_size=b
    if t=='SPOT':l.spot_size=aci or 1.2;l.spot_blend=.9
    o=bpy.data.objects.new('l',l);C.objects.link(o);o.location=yer;o.visible_glossy=t!='POINT';o.visible_camera=False
    if hedef:o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler()
    return o
def yuvarlak(x,y,r,b,lam=True):
    profil(daire(r),.70,.745,MASA,(x,y),random.random()*6,pah=.008);halka(r,.016,.722,PIR,(x,y));profil(daire(.28,40),0,.03,PIR,(x,y),pah=.01);bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.045,depth=.7,location=(x,y,.35));bpy.context.object.data.materials.append(PIR)
    if lam:lamba(x,y,.745,b)
def koltuk(x,y,yon_,m,s=1.):
    a=math.radians(yon_);w=.30*s
    g=lambda p:p
    profil([(px*1.0,py*1.0) for px,py in daire(w,40)],.16,.44,m,(x,y),a,pah=.07);yay(w*.86,w*1.28,math.radians(68),math.radians(292),.2,.74,m,(x,y),a,pah=.055);yay(w*1.285,w*1.32,math.radians(70),math.radians(290),.14,.18,PIR,(x,y),a,pah=.004)
def etraf(x,y,r,n,m,a0=0,s=1.):
    for i in range(n):
        a=a0+360*i/n;koltuk(x+r*math.cos(math.radians(a)),y+r*math.sin(math.radians(a)),a+180,m,s)
def loca(x,y,don,b):# yarım ay kadife loca, zebra oturma
    a0,a1=math.radians(58),math.radians(302);d=math.radians(don)
    yay(.98,1.62,a0,a1,.12,.45,ZEB,(x,y),d,pah=.06);yay(1.56,1.90,a0-.02,a1+.02,.05,.92,KAD,(x,y),d,pah=.10);yay(1.905,1.925,a0,a1,.05,.10,PIR,(x,y),d,pah=.004)
    for a,m in((-.92,ZUM),(0,KREM),(.95,ZUM)):
        q=math.pi+a+d;kutu(.46,.17,.45,.76,m,(x+1.46*math.cos(q),y+1.46*math.sin(q)),q+math.pi/2,pah=.07)
    yuvarlak(x,y,.66,b)
def agac(x,y,r,n):
    v=[];f=[];mi=[]
    for i in range(n):
        t=random.random()*6.283;q=r*math.sqrt(random.random())*(1+.22*math.sin(t*5+x));z=1.0+1.1*random.random()*(1-.6*(q/r)**2)+.3;s=random.uniform(.035,.075);p=Vector((x+q*math.cos(t),y+q*math.sin(t),z))
        R=Matrix.Rotation(random.random()*6.28,3,'Z')@Matrix.Rotation(random.gauss(0,.6),3,'X')@Matrix.Rotation(random.gauss(0,.6),3,'Y');k=len(v)
        for c in((-1,0,0),(-.3,.55,.12),(.5,.42,.1),(1,0,0),(.5,-.42,.1),(-.3,-.55,.12)):v.append(p+R@(Vector(c)*s))
        f.append(tuple(range(k,k+6)));mi.append(random.choices([0,1,2],[5,3,3])[0])
    me=bpy.data.meshes.new('a');me.from_pydata(v,[],f);o=bpy.data.objects.new('a',me);C.objects.link(o)
    for m in YAP:me.materials.append(m)
    for p,i in zip(me.polygons,mi):p.material_index=i
    for i in range(9):
        t=i/9*6.28;bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=.03,depth=r*1.2,location=(x+math.cos(t)*r*.3,y+math.sin(t)*r*.3,1.),rotation=(1.0,0,t+1.57));bpy.context.object.data.materials.append(DAL)
def avize(x,y,R,b,n=20):
    on=b in ISIK
    for q,z in((R,2.5),(R*.62,2.72),(R*.27,2.9)):
        halka(q,.022,z,PIR,(x,y));k=max(6,int(n*q/R))
        for i in range(k):
            t=i/k*6.283;bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=.034,location=(x+q*math.cos(t),y+q*math.sin(t),z+.045));bpy.context.object.data.materials.append(CAM if on else CAMK)
    for i in range(4):
        t=i/4*6.283+.4;bpy.ops.mesh.primitive_cylinder_add(vertices=6,radius=.006,depth=R,location=(x+R/2*math.cos(t),y+R/2*math.sin(t),2.74),rotation=(0,math.pi/2,t));bpy.context.object.data.materials.append(PIR)
    if on:isik('POINT',(x,y,2.35),200,(1,.63,.31),R*.55)
# --- oda 16 x 10 ---
W,D=16,10
v=[];f=[];uv=[];T=1.46;rr=random.Random(11)
for i in range(-9,9):
    for j in range(-6,6):
        x,y=i*T-.35,j*T+.2;k=len(v);e=.006;v+=[(x+e,y+e,0),(x+T-e,y+e,0),(x+T-e,y+T-e,0),(x+e,y+T-e,0)];f.append((k,k+1,k+2,k+3))
        su=.19;sv=su*5/3;u0,v0=rr.uniform(0,1-su),rr.uniform(0,1-sv);q=[(u0,v0),(u0+su,v0),(u0+su,v0+sv),(u0,v0+sv)];d=rr.randrange(4);uv+=q[d:]+q[:d]
me=bpy.data.meshes.new('yer');me.from_pydata(v,[],f);u=me.uv_layers.new()
for n,c_ in enumerate(uv):u.data[n].uv=c_
MER.node_tree.nodes['Mapping'].inputs['Scale'].default_value=(1,1,1);koy(me,MER,yum=0)
bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,-.004));bpy.context.object.data.materials.append(SIY)
def duvar(x0,y0,x1,y1,k=.24):
    kutu(abs(x1-x0)+k if x1!=x0 else k,abs(y1-y0)+k if y1!=y0 else k,0,2.6 if 0 else 1.25,SIY,((x0+x1)/2,(y0+y1)/2),pah=.012)
    dx,dy=(1,0) if x1!=x0 else (0,1);
    for s in(-.075,.075):cizgi([(x0-dx*.1+dy*s,y0-dy*.1+dx*s),(x1+dx*.1+dy*s,y1+dy*.1+dx*s)],.022,1.262)
X0,X1,Y0,Y1=-W/2,W/2,-D/2,D/2
duvar(X0,Y0,X0,Y1);duvar(X1,Y0,X1,Y1);duvar(X0,Y1,X1,Y1);duvar(X0,Y0,-1.35,Y0);duvar(.95,Y0,X1,Y0)
# zeminde pirinç çizgiler: bölge çerçeveleri
def cerceve(x0,y0,x1,y1,r=.55,ic=.12):
    for e,k in((0,.05),(ic,.018)):
        p=[];a,b,c,d,q=x0+e,y0+e,x1-e,y1-e,r-e*.6
        for cx,cy,t in((c-q,d-q,0),(a+q,d-q,.5*math.pi),(a+q,b+q,math.pi),(c-q,b+q,1.5*math.pi)):p+=[(cx+q*math.cos(t+k_*math.pi/24),cy+q*math.sin(t+k_*math.pi/24)) for k_ in range(13)]
        cizgi(p,k,kapali=True)
cerceve(-7.55,-4.55,-3.35,4.55);cerceve(3.35,.75,7.55,4.55);cerceve(1.75,-4.55,7.55,-.45)
for r,k in((2.42,.05),(2.28,.018),(1.02,.018)):cizgi([(q[0]-.62,q[1]+.95) for q in daire(r,140)],k,kapali=True)
for i in range(16):
    t=i/16*6.283+.196;cizgi([(-.62+1.02*math.cos(t),.95+1.02*math.sin(t)),(-.62+(2.28 if i%2 else 1.5)*math.cos(t),.95+(2.28 if i%2 else 1.5)*math.sin(t))],.012)
# loca
loca(-5.45,2.35,0,'loca');loca(-5.45,-2.15,0,'loca')
# avize altı
for a in(90,210,330):
    x,y=-.62+1.42*math.cos(math.radians(a)),.95+1.42*math.sin(math.radians(a));yuvarlak(x,y,.44,'avize',True);[koltuk(x+.80*math.cos(math.radians(a+s_)),y+.80*math.sin(math.radians(a+s_)),a+s_+180,KREM,.82) for s_ in(-62,62)]
avize(-.62,.95,.80,'avize')
# sessiz köşe
for x,y in((4.55,3.55),(4.55,1.75),(6.45,2.65)):
    yuvarlak(x,y,.38,'kose');koltuk(x-.72,y,0,ZUM,.95);koltuk(x+.72,y,180,ZUM,.95)
agac(7.0,4.05,.72,5200);agac(-7.25,4.35,.62,4200);agac(-7.2,-4.2,.55,3800)
# büyük masa
kutu(4.1,1.12,.70,.75,MASA,(4.65,-2.5),pah=.01,r=.5);cizgi([(4.65+a,-2.5+b) for a,b in [(x*1.0,y*1.0) for x,y in [((4.1/2-.5)*(1 if i<9 or i>=27 else -1)+.5*math.cos(i*math.pi/18),(1.12/2-.5)*(1 if i<18 else -1)+.5*math.sin(i*math.pi/18)) for i in range(36)]]],.03,.735,True,PIR)
for i in range(5):
    x=3.05+i*.8;koltuk(x,-1.52,270,ZUM if i%2==0 else KREM,.92);koltuk(x,-3.48,90,ZUM if i%2 else KREM,.92)
koltuk(2.22,-2.5,0,KAD,1.);koltuk(7.08,-2.5,180,KAD,1.)
for x in(3.5,4.65,5.8):lamba(x,-2.5,.75,'buyuk',24)
# bar
kutu(3.0,.55,0,1.05,SIY,(-.62,4.4),pah=.02);kutu(3.1,.62,1.05,1.09,MASA,(-.62,4.4),pah=.008);cizgi([(-2.17,4.09),(.93,4.09)],.03,1.08,m=PIR)
for i in range(13):
    x=-2.0+i*.23;h=random.uniform(.2,.34);bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=random.uniform(.03,.045),depth=h,location=(x,4.6+random.uniform(-.03,.03),1.09+h/2));bpy.context.object.data.materials.append(random.choice(SISE))
# ışıklar
if 'taban' in ISIK:
    isik('AREA',(0,0,9),170,(.80,.80,1.),14);isik('AREA',(-9,6,7),240,(1,.55,.32),4,hedef=(0,0,0));isik('AREA',(-.62,3.2,2.4),14,(1,.62,.3),1.6,hedef=(-.62,4.5,1))
if 'loca' in ISIK:
    for y in(2.35,-2.15):isik('SPOT',(-5.2,y,4.6),430,(1,.62,.38),.7,1.15,hedef=(-5.5,y,0))
if 'avize' in ISIK:isik('SPOT',(-.62,.95,5.2),520,(1,.66,.36),.9,1.1,hedef=(-.62,.95,0))
if 'kose' in ISIK:
    for x,y in((4.55,3.55),(4.55,1.75),(6.45,2.65)):isik('SPOT',(x+.1,y,3.6),150,(1,.62,.34),.5,.95,hedef=(x,y,0))
    isik('SPOT',(6.2,3.2,4),260,(1,.42,.25),.2,.6,hedef=(7.0,4.05,1.2))
if 'buyuk' in ISIK:
    for x in(3.3,4.65,6.0):isik('SPOT',(x,-2.5,3.9),250,(1,.63,.34),.55,1.0,hedef=(x,-2.5,0))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.36,.36,.46,1);w.node_tree.nodes['Background'].inputs[1].default_value=.05 if 'taban' in ISIK else 0
if 'taban' not in ISIK:
    e=CIZ.node_tree.nodes['Principled BSDF'];e.inputs['Emission Strength'].default_value=0;CAMK.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
c=bpy.data.cameras.new('k');k=bpy.data.objects.new('k',c);C.objects.link(k);S.camera=k;c.type='PERSP';c.sensor_fit='HORIZONTAL';H0=24
k.location=(0,-.0,H0)
if yon=='d':c.sensor_width=36;c.lens=36*(H0-.6)/16.55;S.render.resolution_x=EN;S.render.resolution_y=round(EN*10.5/16.55)
else:k.rotation_euler=(0,0,math.pi/2);c.sensor_width=36;c.lens=36*(H0-.6)/10.5;S.render.resolution_x=EN;S.render.resolution_y=round(EN*16.55/10.5)
S.render.engine='CYCLES';Q=S.cycles;Q.device='CPU';Q.samples=ORN;Q.use_adaptive_sampling=True;Q.adaptive_threshold=.03;Q.use_denoising=True;Q.denoiser='OPENIMAGEDENOISE';Q.max_bounces=6;Q.sample_clamp_indirect=4;Q.caustics_reflective=False;Q.caustics_refractive=False
S.view_settings.view_transform='Standard';S.view_settings.look='None';S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16'
S.render.filepath=K+f'is/plan-{yon}-{"_".join(ISIK)}.exr';bpy.ops.render.render(write_still=True);print('BITTI',S.render.filepath)
import numpy as np
def npy(f):
    i=bpy.data.images.load(f);a=np.empty(len(i.pixels),'f4');i.pixels.foreach_get(a);np.save(f[:-4]+'.npy',a.reshape(i.size[1],i.size[0],4)[::-1,:,:3].astype('f2'));os.remove(f)
npy(S.render.filepath)
