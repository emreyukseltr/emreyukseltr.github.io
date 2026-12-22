# v/bin/python pasta.py <olcek> <ornek> <gecis> [...]  → c/<gecis>.png  (Cycles, saydam zemin)
import bpy,bmesh,math,random,sys,os
from mathutils import Vector,Matrix,noise
OL=float(sys.argv[1]);SP=int(sys.argv[2]);GEC=sys.argv[3:]
KAT={'A':(1.0,.5,.95),'B':(.68,1.45,.78),'C':(.42,2.23,.62)}   # yarıçap, taban z, boy
GEN,YUK=1320,1320;EL=math.radians(15);UZ=16;MRK=Vector((.5,0,1.46));CER=4.4   # kare: 4.13 x 4.0 birim
KLS=os.environ.get('KLS','c');os.makedirs(KLS,exist_ok=True)
def sifirla():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
    s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=SP;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.use_denoising=True;c.max_bounces=8;c.transmission_bounces=4;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4
    s.render.film_transparent=True;s.render.resolution_x=GEN;s.render.resolution_y=YUK;s.render.resolution_percentage=int(OL*100);s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    s.view_settings.view_transform='Standard';s.view_settings.look='None';s.render.threads_mode='FIXED';s.render.threads=4
    k=bpy.data.cameras.new('k');k.type='PERSP';k.sensor_fit='VERTICAL';k.angle=2*math.atan(CER/2/UZ);o=bpy.data.objects.new('k',k);s.collection.objects.link(o)
    o.location=MRK+Vector((0,-math.cos(EL)*UZ,math.sin(EL)*UZ));o.rotation_euler=(MRK-o.location).to_track_quat('-Z','Y').to_euler();s.camera=o
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.97,.95,1);w.node_tree.nodes['Background'].inputs[1].default_value=.42
    wn=w.node_tree;lp=wn.nodes.new('ShaderNodeLightPath');mr=wn.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.36;mr.inputs['To Max'].default_value=.07;wn.links.new(lp.outputs['Is Glossy Ray'],mr.inputs['Value']);wn.links.new(mr.outputs['Result'],wn.nodes['Background'].inputs[1])
    def isik(ad,yer,bak,guc,boy,renk):
        l=bpy.data.lights.new(ad,'AREA');l.energy=guc;l.size=boy;l.color=renk;q=bpy.data.objects.new(ad,l);s.collection.objects.link(q);q.location=yer;q.rotation_euler=(Vector(bak)-Vector(yer)).to_track_quat('-Z','Y').to_euler();q.visible_camera=False
    isik('ana',(-4.6,-3.6,5.6),(0,0,1),455,2.2,(1,.965,.92));isik('dolgu',(5,-5,3),(0,0,1),62,5,(.93,.96,1));isik('arka',(2.5,5,5.5),(0,0,1.6),210,2.5,(1,.98,.96))
    return s
def mal(ad,renk,rug=.5,sss=0,sr=(1,.6,.5),so=.05,coat=0,spec=.5,met=0,bump=None,transm=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree;p=n.nodes['Principled BSDF'];I=p.inputs
    I['Base Color'].default_value=(*renk,1);I['Roughness'].default_value=rug;I['Metallic'].default_value=met;I['Specular IOR Level'].default_value=spec;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.08;I['Transmission Weight'].default_value=transm
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=sr;I['Subsurface Scale'].default_value=so
    if bump:
        t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bump[0];t.inputs['Detail'].default_value=6;c=n.nodes.new('ShaderNodeTexCoord');b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump[1];b.inputs['Distance'].default_value=bump[2];n.links.new(c.outputs['Object'],t.inputs['Vector']);n.links.new(t.outputs['Fac'],b.inputs['Height']);n.links.new(b.outputs['Normal'],I['Normal'])
    return m
def obj(ad,V,F,m,duz=True):
    me=bpy.data.meshes.new(ad);me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new(ad,me);bpy.context.scene.collection.objects.link(o)
    if m:me.materials.append(m)
    if duz:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def torna(ad,P,m,N=192,f=None):
    # P: (r,z) profili; f(theta,i,r,z)->(r,z)
    V=[];F=[];n=len(P)
    for i,(r,z) in enumerate(P):
        for j in range(N):
            t=2*math.pi*j/N;rr,zz=(f(t,i,r,z) if f else (r,z));V.append((rr*math.cos(t),rr*math.sin(t),zz))
    for i in range(n-1):
        for j in range(N):F.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
    return obj(ad,V,F,m)
def krema():return mal('krema',(.92,.92,.92),.42,.35,(1,.9,.85),.06,spec=.35)
def kat(k,m,inci=True):
    R,z0,h=KAT[k];P=[(R*.02,z0),(R*.99,z0)];b=.05
    P+=[(R,z0+.01+(h-b-.01)*i/46) for i in range(47)]
    P+=[(R-b+b*math.cos(a),z0+h-b+b*math.sin(a)) for a in [math.pi/2*i/9 for i in range(1,10)]]
    P+=[((R-b)*(1-i/40),z0+h) for i in range(1,41)]
    sd=ord(k)*7.3
    def f(t,i,r,z):
        c,s=math.cos(t),math.sin(t)
        if z<z0+h-.0001 or r>R-b:
            q=noise.noise(Vector((c*1.6+sd,s*1.6,z*7)))*.0075+noise.noise(Vector((c*4+sd,s*4,z*16)))*.0035;return r+q,z
        a=t*1.0+r/R*11;return r,z+.0065*math.sin(a)*min(1,r/R*3)+noise.noise(Vector((r*c*5+sd,r*s*5,3)))*.005
    o=torna('kat'+k,P,m,360,f);L=[o]
    if inci:
        n=round(2*math.pi*R/.105);V=[]
        for j in range(n):
            t=2*math.pi*(j+.5)/n;L.append(kure('inci',(R*1.012*math.cos(t),R*1.012*math.sin(t),z0+.045),.056,m,24,14,(1,1,.92),t))
    return L
def kure(ad,yer,r,m,u=32,v=20,ol=(1,1,1),dz=0,rot=None):
    V=[];F=[]
    for i in range(v+1):
        p=math.pi*i/v
        for j in range(u):t=2*math.pi*j/u;V.append((r*math.sin(p)*math.cos(t),r*math.sin(p)*math.sin(t),r*math.cos(p)))
    for i in range(v):
        for j in range(u):F.append((i*u+j,(i+1)*u+j,(i+1)*u+(j+1)%u,i*u+(j+1)%u))
    o=obj(ad,V,F,m);o.location=yer;o.scale=ol;o.rotation_euler=rot or (0,0,dz);return o
def ayak(m):
    P=[(0,.0),(.62,.0),(.64,.02),(.6,.045),(.3,.075),(.15,.13),(.115,.2),(.13,.3),(.2,.37),(.5,.415),(1.22,.44),(1.3,.47),(1.33,.505),(1.32,.52),(1.29,.51),(1.25,.495),(1.2,.49),(0,.49)]
    return torna('ayak',P,m,256)
def tabak(m,x,y):
    P=[(0,.0),(.4,.0),(.44,.012),(.62,.05),(.76,.085),(.79,.1),(.78,.112),(.74,.105),(.6,.07),(.42,.042),(0,.04)]
    o=torna('tabak',P,m,192);o.location=(x,y,0);return o
def yer_():
    bpy.ops.mesh.primitive_plane_add(size=40);o=bpy.context.object;o.is_shadow_catcher=True;return o
def akit(k,m,tohum):
    R,z0,h=KAT[k];rnd=random.Random(tohum+ord(k));T=z0+h;L=[]
    P=[(0,T-.01),(R-.02,T-.01),(R+.016,T-.03),(R+.028,T-.055),(R+.022,T-.01),(R-.015,T+.022),(R-.06,T+.03),(0,T+.03)]
    L.append(torna('ust',P,None,200));n=max(9,round(2*math.pi*R/.215))
    for j in range(n):
        t=2*math.pi*(j+rnd.uniform(-.22,.22))/n;w=rnd.uniform(.042,.062);u=rnd.uniform(.1,.24) if j%2 else rnd.uniform(.26,.5)*min(1,h/.8);c,s=math.cos(t),math.sin(t)
        L.append(kure('d',((R+.012)*c,(R+.012)*s,T-u),w*1.16,None,20,16,(.6,1,1.25),t))
        V=[];F=[];M=16
        for i in range(9):
            q=i/8;z=T+.0-(u)*q;ww=w*(1.35-.45*q) if q<.35 else w*(1.19-.29*(q-.0))
            for a in range(M):
                b=2*math.pi*a/M;dr=ww*.62*math.cos(b);dt=ww*math.sin(b);V.append(((R+.008+dr)*c-dt*s,(R+.008+dr)*s+dt*c,z))
        for i in range(8):
            for a in range(M):F.append((i*M+a,i*M+(a+1)%M,(i+1)*M+(a+1)%M,(i+1)*M+a))
        F.append(tuple(range(M)));F.append(tuple(8*M+a for a in reversed(range(M))));L.append(obj('g',V,F,None))
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.object
    r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=.0125;r.use_smooth_shade=True;y=o.modifiers.new('y','SMOOTH');y.factor=.6;y.iterations=9
    o.data.materials.clear();o.data.materials.append(m);return[o]
def gizle(L,kam=False,golge=True):
    for o in L:
        o.visible_camera=kam
        if not golge:o.visible_shadow=False
def cek(ad):
    s=bpy.context.scene;b=ad.split('_')[0]
    if b in('dilim','dkrem','dakit') or OL>1.2:r=s.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=.5,1,0,.42
    s.render.filepath=os.path.abspath(KLS+'/'+ad+'.png');bpy.ops.render.render(write_still=True)
exec(open('sus.py').read())
exec(open('gecis.py').read())
