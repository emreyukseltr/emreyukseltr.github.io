"""cilingir: pencereli (kesitli) silindir kilit, katman katman (Blender, Cycles; ölçü: 1 birim = 10 mm, önden dik izdüşüm).
  /tmp/ey/bpyenv/bin/python uret/cilingir.py <katman> <px/mm> <örnek>
  katman: govde | on | anahtar0 | anahtar1 | pim0..pim9 (uzunluk sırası) | surucu | yay | don0..don15 (anahtar + tambur dönüşü, 0-90°)"""
import bpy,bmesh,sys,math
from mathutils import Vector
KAT,PX,SP=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);OUT='/tmp/ey/yp/kilit/'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
# ölçüler (mm): x anahtar yönü (yüz x=0, kilit 0..34), z yukarı; tambur ekseni z=0, yarıçap 6.5; kesit düzlemi y=0, izleyen -y yönünde
R=6.5;L=34.0;PIMX=[7.0,12.0,17.0,22.0,27.0];PR=1.45;UST=20.0
BOY=[4.6,5.3,6.0,6.7,7.4]            # anahtar pimi boyları; diş yüksekliği = R - boy
SIFRE=[[2,0,3,1,4],[0,3,1,4,2]]      # iki anahtarın şifresi (BOY sırası)
def mat(ad,renk,p,metal=1,fir=0,sc=60,ax=0,bump=.02):
    m=bpy.data.materials.new(ad);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=p;b.inputs['Metallic'].default_value=metal
    if fir:
        t=N.nodes.new('ShaderNodeTexCoord');q=N.nodes.new('ShaderNodeMapping');v=[sc]*3;v[ax]=sc*.02;q.inputs['Scale'].default_value=v;n=N.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=5
        N.links.new(t.outputs['Object'],q.inputs[0]);N.links.new(q.outputs[0],n.inputs[0]);r=N.nodes.new('ShaderNodeMapRange');r.inputs[3].default_value=max(.05,p-fir);r.inputs[4].default_value=p+fir;N.links.new(n.outputs[0],r.inputs[0]);N.links.new(r.outputs[0],b.inputs['Roughness']);u=N.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump*10;u.inputs['Distance'].default_value=.01;N.links.new(n.outputs[0],u.inputs['Height']);N.links.new(u.outputs[0],b.inputs['Normal'])
    return m
pirinc=mat('pirinc',(.78,.52,.16),.26,1,.10,30,0);celik=mat('celik',(.62,.63,.65),.30,1,.12,26,0);kesit=mat('kesit',(.70,.71,.73),.42,1,.10,22,2);kesitp=mat('kesitp',(.83,.57,.20),.40,1,.10,22,2);nikel=mat('nikel',(.80,.78,.74),.20,1,.06,40,0);yaym=mat('yaym',(.55,.56,.58),.22);ic=mat('ic',(.20,.20,.21),.5,1);bakir=mat('bakir',(.86,.60,.24),.16,1,.04,50,0)
def nesne(ad,bm,ms,yumus=True,pah=0):
    m=bpy.data.meshes.new(ad);bm.normal_update();bm.to_mesh(m);bm.free();o=bpy.data.objects.new(ad,m);S.collection.objects.link(o)
    for q in ms:m.materials.append(q)
    if pah:
        w=o.modifiers.new('b','BEVEL');w.width=pah;w.segments=3;w.limit_method='ANGLE';w.angle_limit=math.radians(35);w.harden_normals=False
    for f in m.polygons:f.use_smooth=yumus
    if yumus:
        w=o.modifiers.new('n','WEIGHTED_NORMAL') if pah else None
    return o
def silindirX(r,x0,x1,n=128):
    b=bmesh.new();bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r,radius2=r,depth=x1-x0)
    for v in b.verts:v.co=Vector((v.co.z+(x0+x1)/2,v.co.x,v.co.y))
    return b
def silindirZ(r,z0,z1,x,n=64,y=0):
    b=bmesh.new();bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r,radius2=r,depth=z1-z0)
    for v in b.verts:v.co=Vector((v.co.x+x,v.co.y+y,v.co.z+(z0+z1)/2))
    return b
def kutu(x0,x1,y0,y1,z0,z1):
    b=bmesh.new();bmesh.ops.create_cube(b,size=1)
    for v in b.verts:v.co=Vector(((v.co.x+.5)*(x1-x0)+x0,(v.co.y+.5)*(y1-y0)+y0,(v.co.z+.5)*(z1-z0)+z0))
    return b
def kes(o,*al):
    for k in al:
        m=o.modifiers.new('x','BOOLEAN');m.operation='DIFFERENCE';m.object=k;m.solver='EXACT';k.hide_render=True;k.display_type='WIRE'
        try:m.material_mode='TRANSFER'
        except Exception:pass
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me;return o
def pahla(o,w=.12):
    m=o.modifiers.new('b','BEVEL');m.width=w;m.segments=2;m.limit_method='ANGLE';m.angle_limit=math.radians(40);m.use_clamp_overlap=True
    for f in o.data.polygons:f.use_smooth=True
    m=o.modifiers.new('n','WEIGHTED_NORMAL');m.keep_sharp=True
    return o
WX0,WX1=3.6,30.6     # pencere
# ---- gövde: silindir + üst blok (profil), pencere y<0 yarısında
def govde():
    b=silindirX(8.6,0,L);g=nesne('g',b,[celik]);u=nesne('u',kutu(0,L,-5,5,3,UST),[celik]);m=g.modifiers.new('b','BOOLEAN');m.operation='UNION';m.object=u;m.solver='EXACT';u.hide_render=True;bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();g.data=bpy.data.meshes.new_from_object(g.evaluated_get(dg));g.modifiers.clear()
    A=[nesne('t',silindirX(R+.06,-1,L+1),[ic]),nesne('p',kutu(WX0,WX1,-12,0,-5.4,UST-1.5),[kesit])]
    for x in PIMX:A.append(nesne('d',silindirZ(PR+.08,R-3,UST-2.2,x),[ic]))
    kes(g,*A);pahla(g,.18);return g
def tambur():
    t=nesne('t',silindirX(R,-1.2,L-.6),[pirinc]);A=[nesne('p',kutu(WX0,WX1,-12,0,-4.6,12),[kesitp]),nesne('y',kutu(-3,L-2.2,-1.15,1.15,-4.6,2.6),[ic])]
    A.append(nesne('y2',kutu(-3,L-2.2,-1.15,2.0,-2.2,-1.2),[ic]))
    for x in PIMX:A.append(nesne('d',silindirZ(PR+.08,-1.2,R+2,x),[ic]))
    kes(t,*A);pahla(t,.10);return t
# ---- anahtar: uç x=0 anahtar uzayında 30.5'te; omuz x=-1.2'ye dayanır
AL=30.0
def profil(k):
    """dişli üst kenar: her pimin altında düz, arada 45°ye yakın geçiş"""
    H=[R-BOY[i] for i in SIFRE[k]];P=[(-1.2,2.35)];W=.75
    P.append((PIMX[0]-W-(2.35-H[0])*.85,2.35))
    for i,(x,h) in enumerate(zip(PIMX,H)):
        P+=[(x-W,h),(x+W,h)]
        if i<4:
            n=H[i+1];d=5-2*W;s=1.15;t=(h+n+d/s)/2   # ara tepe
            t=min(t,2.35);a=x+W+(t-h)*s;b=PIMX[i+1]-W-(t-n)*s
            if b>a:P+=[(a,t),(b,t)]
            else:P+=[((a+b)/2,t)]
    P+=[(PIMX[4]+W+.9,min(2.35,H[4]+.9)),(AL,-2.6)]
    return P
def anahtar(k):
    P=profil(k)+[(AL-1.6,-4.35),(-1.2,-4.35)]
    b=bmesh.new();V=[b.verts.new((x,-1.0,z)) for x,z in P];f=b.faces.new(V);r=bmesh.ops.extrude_face_region(b,geom=[f]);[setattr(v.co,'y',1.0) for v in r['geom'] if isinstance(v,bmesh.types.BMVert)];bmesh.ops.recalc_face_normals(b,faces=b.faces[:])
    m=bakir if k==0 else nikel;o=nesne('a',b,[m]);kes(o,nesne('ol',kutu(-6,AL+2,-2,-.55,-2.05,-1.35),[m]),nesne('ol2',kutu(-6,AL+2,-2,-.6,-3.6,-3.2),[m]));pahla(o,.10)
    # baş: yuvarlatılmış, delikli, ortası çukur, numaralı
    def levha(P,y0,y1,ad):
        b=bmesh.new();V=[b.verts.new((x,y0,z)) for x,z in P];f=b.faces.new(V);r=bmesh.ops.extrude_face_region(b,geom=[f]);[setattr(v.co,'y',y1) for v in r['geom'] if isinstance(v,bmesh.types.BMVert)];bmesh.ops.recalc_face_normals(b,faces=b.faces[:]);return nesne(ad,b,[m])
    def cember(cx,cz,rx,rz,e,n=96):
        q=lambda v:math.copysign(abs(v)**(2/e),v);return [(cx+q(math.cos(2*math.pi*i/n))*rx,cz+q(math.sin(2*math.pi*i/n))*rz) for i in range(n)]
    rx,rz,e=(11.6,11.0,2.5) if k==0 else (11.4,9.8,4.6);cx=-4.2-rx;h=levha(cember(cx,-1,rx,rz,e),-1.25,1.25,'b')
    kes(h,levha(cember(cx-6.6,-1,2.5,2.5,2,64),-6,6,'d'),levha(cember(cx+2.6,-1,6.0,rz-3.2,e),-6,-.85,'i'));pahla(h,.3)
    bo=levha([(-6.4,-5.5),(-1.25,-5.5),(-1.25,3.3),(-6.4,3.3)],-1.1,1.1,'bo');pahla(bo,.25)
    c=bpy.data.curves.new('y','FONT');c.body='27' if k==0 else '94';c.size=7;c.extrude=.14;c.bevel_depth=.05;c.align_x='CENTER';c.align_y='CENTER';y=bpy.data.objects.new('y',c);S.collection.objects.link(y);y.location=(cx+2.6,-.95,-1.0);y.rotation_euler=(math.pi/2,0,0);c.materials.append(m)
    return [o,h,bo,y]
def pim(boy,x=0,z=0,m=None):
    b=bmesh.new();n=48;A=[(0,0),(.55,0),(PR,.95),(PR,boy-.12),(PR-.12,boy),(0,boy)];H=[]
    for r,h in A:H.append([b.verts.new((x+r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z+h)) for i in range(n)] if r else None)
    for a,c in zip(H,H[1:]):
        if a and c:
            for i in range(n):b.faces.new((a[i],a[(i+1)%n],c[(i+1)%n],c[i]))
    b.faces.new(H[1][::-1]);b.faces.new(H[-2]);bmesh.ops.recalc_face_normals(b,faces=b.faces[:]);o=nesne('pim',b,[m or pirinc]);
    for f in o.data.polygons:f.use_smooth=abs(f.normal.z)<.9
    return o
def surucu(x=0,z=0):
    b=silindirZ(PR,z,z+4.2,x,48);o=nesne('s',b,[nikel]);pahla(o,.14);return o
def yay(x=0,z=0,h=7.0):
    c=bpy.data.curves.new('y','CURVE');c.dimensions='3D';c.bevel_depth=.17;c.bevel_resolution=4;s=c.splines.new('POLY');n=7*28;s.points.add(n)
    for i in range(n+1):
        t=i/n;a=t*7*2*math.pi;s.points[i].co=(x+1.05*math.cos(a),1.05*math.sin(a),z+.17+t*(h-.34),1)
    o=bpy.data.objects.new('y',c);S.collection.objects.link(o);c.materials.append(yaym);return o
# ---- kamera (dik), ışık
def kam(x0,x1,z0,z1):
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(x1-x0,z1-z0);o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=((x0+x1)/2,-90,(z0+z1)/2);o.rotation_euler=(math.pi/2,0,0);S.camera=o;c.clip_end=400;S.render.resolution_x=round((x1-x0)*PX);S.render.resolution_y=round((z1-z0)*PX)
def isik(x,y,z,w,h,g,renk=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=g;l.color=renk;o=bpy.data.objects.new('a',l);o.location=(x,y,z);o.rotation_euler=(Vector((14,0,4))-o.location).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
def don(os,a):
    from mathutils import Matrix
    for o in os:o.matrix_world=Matrix.Rotation(a,4,'X')@o.matrix_world
CER=(-29,37,-13,23)
if KAT=='govde':govde();tambur();kam(*CER)
elif KAT=='on':
    # anahtarın önünü örten parça: tamburun kesilmemiş yüzü (x<pencere) ve arkası
    g=govde();t=tambur();a=nesne('m',kutu(WX0,WX1,-20,20,-30,30),[ic]);kes(g,a);b2=nesne('m2',kutu(WX0,WX1,-20,20,-30,30),[ic]);kes(t,b2);kam(*CER)
elif KAT[:7]=='anahtar':anahtar(int(KAT[7:]));kam(-29,31,-13,11)
elif KAT[:3]=='pim':pim(BOY[int(KAT[3:])]);kam(-2,2,-.5,8.5)
elif KAT=='surucu':surucu();kam(-2,2,-.5,5.5)
elif KAT=='yay':yay();kam(-2,2,-.5,7.5)
elif KAT[:3]=='don':
    i=int(KAT[3:].split('-')[0]);k=int(KAT.split('-')[1]) if '-' in KAT else 0;govde();t=tambur();a=anahtar(k);P=[]
    for x,q in zip(PIMX,SIFRE[k]):P.append(pim(BOY[q],x,R-BOY[q]));surucu(x,R+.02);yay(x,R+4.2,UST-2.2-R-4.2)
    bpy.context.view_layer.update();don([t]+a+P,math.radians(90)*(i/15));kam(*CER)
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SP;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=6;S.render.threads_mode='FIXED';S.render.threads=4;S.render.film_transparent=True
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree;bg=N.nodes['Background'];t=N.nodes.new('ShaderNodeTexCoord');q=N.nodes.new('ShaderNodeSeparateXYZ');r=N.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.35;e[0].color=(.10,.09,.09,1);e[1].position=.72;e[1].color=(1,.98,.95,1);k=e.new(.52);k.color=(.32,.30,.29,1);mr=N.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;N.links.new(t.outputs['Generated'],q.inputs[0]);N.links.new(q.outputs['Z'],mr.inputs[0]);N.links.new(mr.outputs[0],r.inputs[0]);N.links.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.9
isik(-30,-70,60,50,14,52000);isik(60,-60,10,14,60,26000,(1,.94,.86));isik(10,-80,-40,70,8,9000,(.9,.95,1));isik(-14,-34,24,16,5,5200);isik(26,-30,22,12,4,3600,(1,.96,.9))
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.filepath=OUT+KAT+'.png';bpy.ops.render.render(write_still=True)
