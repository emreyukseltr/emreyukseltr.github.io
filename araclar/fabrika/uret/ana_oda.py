"""Anaokulu: güneş alan oyun köşesi. python uret/ana_oda.py <ort|gun|dol|sonda> <px/birim> <spp> -> /tmp/ey/yp/ana/<ad>.npy (doğrusal)
Motor dünyası: x sağa, y yukarı, z bize (blok kenarı 1). Blender = (x,-z,y). Göz z=15, y=4; resim düzlemi z=0: u -13..13, v -1.7..8.3.
ort: yalnız ortam ışığı; gun: güneş + sekmeler; dol: yalnız dolaysız güneş; sonda: küpün altı yüzüne düşen ışık."""
import bpy,sys,math,numpy as np,cv2
from mathutils import Vector,Matrix
K='/tmp/ey/yp/ana/';ad=sys.argv[1];PM=float(sys.argv[2]);SPP=int(sys.argv[3]);D,E=15.,4.;U0,U1,V0,V1=-13.,13.,-1.7,8.3
GN=np.array([-.52,.60,.61]);GN/=np.linalg.norm(GN);B=lambda p:(p[0],-p[2],p[1])
GU=np.cross([0,1,0],GN);GU/=np.linalg.norm(GU);GV=np.cross(GN,GU);GM=6.4  # ışık uzayı: s=p·GU, t=p·GV, alan ±GM
if ad=='maske':
    n=1024;q=(np.arange(n)+.5)/n*2*GM-GM;s,t=np.meshgrid(q,-q);rng=np.random.default_rng(5);m=np.zeros((n,n),'f4')
    for i in range(3):
        for j in range(3):m[(np.abs(s-(-2.05+i*2.55))<1.17)&(np.abs(t-(-1.35+j*2.35))<1.07)]=1
    y=np.zeros((n,n),'f4')
    for k in range(150):  # pencerenin dışındaki dal
        c=np.array([3.9,4.6])-np.array([1.0,.72])*rng.random()*5.2+rng.normal(0,.62,2);a=rng.random()*6.3;b=.20+.16*rng.random();P=np.array([(0,-1),(.36,-.45),(.42,.05),(.24,.6),(0,1),(-.24,.6),(-.42,.05),(-.36,-.45)])*b;R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]);P=P@R.T+c
        cv2.fillPoly(y,[np.round(np.c_[(P[:,0]+GM)/(2*GM)*n,(GM-P[:,1])/(2*GM)*n]*16).astype('i4')],1.,cv2.LINE_AA,4)
    m=cv2.GaussianBlur(m,(0,0),2.6)*(1-.72*cv2.GaussianBlur(y,(0,0),6.5).clip(0,1));cv2.imwrite(K+'maske.png',(m*255).round().astype('u1'));print('maske',m.mean());sys.exit()
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection;rng=np.random.default_rng(3)
def mal(n,renk=(.5,.5,.5),r=.5,**k):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=r
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return M,b
def koy(o,M,p=(0,0,0),d=None):
    o.data.materials.append(M);o.location=B(p)
    if d:o.rotation_euler=d
    C.objects.link(o);return o
def orgu(n,V,F,yum=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in V],[],[tuple(f) for f in F]);me.update()
    if yum:[setattr(p,'use_smooth',True) for p in me.polygons]
    return bpy.data.objects.new(n,me)
def pah(o,w,s=3):m=o.modifiers.new('p','BEVEL');m.width=w;m.segments=s;m.limit_method='ANGLE';m.angle_limit=math.radians(40);m.harden_normals=True;return o
def boya(renk,r=.42):  # boyalı ahşap: ince damar kabartısı
    M,b=mal('b',renk,r,Specular_IOR_Level=.4);N=M.node_tree;g=N.nodes.new('ShaderNodeTexCoord');m=N.nodes.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(2,2,22);z=N.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=5;z.inputs['Detail'].default_value=5;u=N.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.16;u.inputs['Distance'].default_value=.02;L=N.links.new;L(g.outputs['Object'],m.inputs[0]);L(m.outputs[0],z.inputs['Vector']);L(z.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal']);return M
def ahsap(ton=(1,1,1),ol=.35):
    M,b=mal('a',r=.5,Specular_IOR_Level=.35);N=M.node_tree;L=N.links.new;g=N.nodes.new('ShaderNodeTexCoord');m=N.nodes.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(ol,ol,ol);m.inputs['Rotation'].default_value=(0,0,0);t=N.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'kayin-r.png',check_existing=True);t.projection='BOX';t.projection_blend=.2;c=N.nodes.new('ShaderNodeMix');c.data_type='RGBA';c.blend_type='MULTIPLY';c.inputs[0].default_value=1;c.inputs[7].default_value=(*ton,1);L(g.outputs['Object'],m.inputs[0]);L(m.outputs[0],t.inputs[0]);L(t.outputs[0],c.inputs[6]);L(c.outputs[2],b.inputs['Base Color']);return M
def cevir(prof,n=72):  # y ekseninde döndürülmüş gövde (blender z)
    V=[];F=[];m=len(prof)
    for i in range(n):
        a=2*math.pi*i/n;V+=[(r*math.cos(a),r*math.sin(a),h) for r,h in prof]
    for i in range(n):
        for j in range(m-1):F.append((i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1))
    return orgu('c',V,F)
RK=dict(kir=(.60,.055,.035),sar=(.80,.40,.035),yes=(.075,.26,.115),mav=(.055,.17,.43),tur=(.74,.17,.035),mor=(.24,.10,.30),aci=(.23,.46,.52))
def oda():
    w,h=2600,1000;u=np.linspace(-20,20,w);v=np.linspace(12,-2,h);X,Y=np.meshgrid(u,v)  # duvar boyası: üstte açık, altta iki tepe
    t1=3.35+1.0*np.sin(X*.30+.9)+.35*np.sin(X*.71+2.2);t2=2.05+.75*np.sin(X*.36-1.7)+.22*np.sin(X*.9)
    ust=np.array([.70,.77,.68]);o1=np.array([.50,.64,.50]);o2=np.array([.335,.50,.36]);a=((t1-Y)*70+.5).clip(0,1)[...,None];b_=((t2-Y)*70+.5).clip(0,1)[...,None];c=(ust*(1-a)+o1*a)*(1-b_)+o2*b_;c*=1+.012*cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype('f4'),(0,0),30)[...,None]*30
    im=bpy.data.images.new('d',w,h,float_buffer=True);im.colorspace_settings.name='Non-Color';im.pixels.foreach_set(np.dstack([c,np.ones((h,w))])[::-1].astype('f4').ravel());im.pack()
    M,b=mal('duvar',r=.92,Specular_IOR_Level=.2);N=M.node_tree;t=N.nodes.new('ShaderNodeTexImage');t.image=im;N.links.new(t.outputs[0],b.inputs['Base Color']);z=N.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=9;z.inputs['Detail'].default_value=6;bm=N.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.10;bm.inputs['Distance'].default_value=.03;N.links.new(N.nodes.new('ShaderNodeNewGeometry').outputs['Position'],z.inputs['Vector']);N.links.new(z.outputs[0],bm.inputs['Height']);N.links.new(bm.outputs[0],b.inputs['Normal'])
    o=orgu('dv',[B((-20,-2,-2.2)),B((20,-2,-2.2)),B((20,12,-2.2)),B((-20,12,-2.2))],[(0,1,2,3)],False);uv=o.data.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];koy(o,M)
    S_,_=mal('sup',(.80,.80,.75),.45);bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;C.objects.unlink(o) if o.name in C.objects else None;o.scale=(40,.14,.46);koy(o,S_,(0,.23,-2.13));pah(o,.03)
    M,b=mal('zem',r=.36,Specular_IOR_Level=.45);N=M.node_tree;L=N.links.new;t=N.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'zem-r.png');L(t.outputs[0],b.inputs['Base Color']);bm=N.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.12;bm.inputs['Distance'].default_value=.02;L(t.outputs[0],bm.inputs['Height']);L(bm.outputs[0],b.inputs['Normal'])
    o=orgu('ze',[B((-20,0,9)),B((20,0,9)),B((20,0,-2.2)),B((-20,0,-2.2))],[(0,1,2,3)],False);uv=o.data.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(4,0),(4,1.68),(0,1.68)))];koy(o,M)
def oyuncak():
    R=1.62;x0=5.05;z0=-1.25  # gökkuşağı
    for i,k in enumerate(('kir','tur','sar','yes','aci','mor')):
        r1=R-i*.245;r0=r1-.225;n=64;dz=.30;V=[];F=[]
        for j in range(n+1):a=math.pi*j/n;V+=[(r*math.cos(a),s*dz,r*math.sin(a)) for r,s in ((r0,-1),(r1,-1),(r1,1),(r0,1))]
        for j in range(n):F+=[(j*4+q,j*4+(q+1)%4,j*4+4+(q+1)%4,j*4+4+q) for q in range(4)]
        F+=[(3,2,1,0),(n*4,n*4+1,n*4+2,n*4+3)];o=orgu('g',V,F,False);pah(o,.035,4);koy(o,boya(RK[k]),(x0+.02*i,0,z0+.03*(i%2)))
    ah=ahsap()
    for x,z,b,k in ((-4.55,-1.0,1.18,'mav'),(-3.92,-1.35,1.0,'kir'),(-5.2,-1.45,1.32,'sar'),(7.35,-.55,1.22,'yes'),(8.0,-1.05,1.05,'tur')):  # tahta bebekler
        pr=[(0,0),(.27,0),(.30,.03),(.305,.12)]+[(.305-.115*t**1.5,.12+.60*t) for t in np.linspace(.1,1,9)]+[(.16,.745),(0,.76)];koy(cevir([(r*b,h*b) for r,h in pr]),boya(RK[k]),(x,0,z))
        a=np.linspace(0,math.pi,28);koy(cevir([(max(1e-4,.225*b*math.sin(q)),.945*b-.225*b*math.cos(q)) for q in a]),ah,(x,0,z))
    a=np.linspace(0,math.pi,40);koy(cevir([(max(1e-4,.40*math.sin(q)),.40-.40*math.cos(q)) for q in a],96),boya(RK['sar'],.3),(8.9,0,.35))
    x,z=10.2,-1.0;koy(cevir([(0,0),(.95,0),(1,.04),(1,.2),(.95,.24),(0,.24)]),ah,(x,0,z));h=.24
    for r,k in ((.86,'mav'),(.74,'yes'),(.62,'sar'),(.50,'tur'),(.39,'kir')):
        q=np.linspace(-math.pi/2,1.5*math.pi,33);rr=.2;koy(cevir([(r-rr+rr*math.cos(t),h+rr+rr*math.sin(t)) for t in q]),boya(RK[k],.32),(x,0,z));h+=2*rr
    koy(cevir([(0,h+.0),(.12,h),(.14,h+.2),(.24,h+.26)]+[(.26*math.cos(t),h+.42+.26*math.sin(t)) for t in np.linspace(-.5,math.pi/2,12)]),ah,(x,0,z))
def isik(gun,ort):
    W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(.80,.88,1,1);bg.inputs[1].default_value=.42 if ort else 0
    if ort:
        l=bpy.data.lights.new('p','AREA');l.shape='RECTANGLE';l.size=9;l.size_y=8;l.energy=2100;l.color=(.93,.97,1);o=bpy.data.objects.new('p',l);p=Vector(B((-13,7.5,11)));o.location=p;o.rotation_euler=(p-Vector(B((0,1.5,-1)))).to_track_quat('Z','Y').to_euler();C.objects.link(o)
    if gun:
        l=bpy.data.lights.new('g','SUN');l.energy=5.2;l.angle=math.radians(.22);l.color=(1,.88,.70);o=bpy.data.objects.new('g',l);o.rotation_euler=Vector(B(GN)).to_track_quat('Z','Y').to_euler();C.objects.link(o)
        c=GN*13;k=60;V=[B(c+GU*a*k+GV*b*k) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))];o=orgu('mk',V,[(0,1,2,3)],False);uv=o.data.uv_layers.new();q=k/(2*GM);[setattr(uv.data[i],'uv',(.5+a*q,.5+b*q)) for i,(a,b) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1)))]
        M=bpy.data.materials.new('mk');M.use_nodes=True;N=M.node_tree;N.nodes.clear();L=N.links.new;t=N.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'maske.png');t.image.colorspace_settings.name='Non-Color';t.extension='CLIP';tr=N.nodes.new('ShaderNodeBsdfTransparent');L(t.outputs[0],tr.inputs[0]);ou=N.nodes.new('ShaderNodeOutputMaterial');L(tr.outputs[0],ou.inputs[0]);o.data.materials.append(M);C.objects.link(o)
        for a in ('camera','diffuse','glossy','transmission','volume_scatter'):setattr(o,'visible_'+a,False)
def cek(yol,w,h,sek):
    S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=SPP;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=sek;c.diffuse_bounces=sek;c.glossy_bounces=min(2,sek);c.transparent_max_bounces=8;c.sample_clamp_indirect=4;S.render.resolution_x=w;S.render.resolution_y=h;S.view_settings.view_transform='Raw';S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='32';S.render.filepath=yol+'.exr';bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(yol+'.exr');im.colorspace_settings.name='Non-Color';a=np.empty(w*h*4,'f4');im.pixels.foreach_get(a);a=a.reshape(h,w,4)[::-1,:,:3];np.save(yol+'.npy',a.astype('f2'));print(yol,a.shape,a.mean((0,1)));return a
def goz(x=0):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);C.objects.link(o);S.camera=o;o.location=B((0,E,D));o.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';W=U1-U0;c.sensor_width=36;c.lens=36*D/W;c.shift_x=((U0+U1)/2)/W;c.shift_y=((V0+V1)/2-E)/W;c.clip_end=200;c.dof.use_dof=True;c.dof.focus_distance=D-.4;c.dof.aperture_fstop=.05
oda();oyuncak()
if ad=='sonda':
    isik(0,1);isik_=None;out=[]
    M,b=mal('gri',(.5,.5,.5),1,Specular_IOR_Level=0);bpy.ops.mesh.primitive_cube_add(size=.9);o=bpy.context.object;[c.objects.unlink(o) for c in list(o.users_collection)];koy(o,M,(0,1.8,0))
    W,H=48,48;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=.7;g=bpy.data.objects.new('c',c);C.objects.link(g);S.camera=g
    for n in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
        n=np.array(n,float);p=np.array([0,1.8,0])+n*.6;g.location=B(p);g.rotation_euler=Vector(B(n)).to_track_quat('Z','Y').to_euler();c.clip_start=.01;c.clip_end=.4;a=cek(K+'s',W,H,4);out.append(a.mean((0,1))/.5)
    np.save(K+'sonda.npy',np.array(out));print(np.array(out).round(3).tolist())
else:
    goz();isik(ad!='ort',ad=='ort');cek(K+ad,round((U1-U0)*PM),round((V1-V0)*PM),0 if ad=='dol' else 4)
