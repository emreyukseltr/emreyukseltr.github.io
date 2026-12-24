"""cam-balkon: içeriden dışarı bakan balkon (Blender, Cycles; ölçü metre). Dışarısı saydam: arkaya gerçek fotoğraf, öne cam panelleri tarayıcıda gelir.
  /tmp/ey/bpyenv/bin/python uret/cam_balkon.py <g|t> <kuru|islak|lamba|kor> <genişlik px> <örnek>     g: geniş (5,2 m, 6 cam)  t: telefon (3,0 m, 4 cam)"""
import bpy,bmesh,sys,math,random
from mathutils import Vector
EK,KAT,PX,SP=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);T=EK=='t'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
W=1.5 if T else 2.6;H=2.5;D=3.0;AR=1.22 if T else .60;GEN=3.5 if T else 6.3;KY=-2.6;KZ=1.3;MZ=1.02 if T else 1.12
def mat(ad,renk,p=.6,metal=0,em=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=p;b.inputs['Metallic'].default_value=metal
    if em:b.inputs['Emission Color'].default_value=(*renk,1);b.inputs['Emission Strength'].default_value=em
    return m
def kutu(ad,x0,x1,y0,y1,z0,z1,m,pah=0):
    b=bmesh.new();bmesh.ops.create_cube(b,size=1)
    for v in b.verts:v.co=Vector(((v.co.x+.5)*(x1-x0)+x0,(v.co.y+.5)*(y1-y0)+y0,(v.co.z+.5)*(z1-z0)+z0))
    q=bpy.data.meshes.new(ad);b.to_mesh(q);b.free();o=bpy.data.objects.new(ad,q);S.collection.objects.link(o);q.materials.append(m)
    if pah:w=o.modifiers.new('b','BEVEL');w.width=pah;w.segments=3
    return o
def boru(r0,r1,z0,z1,x,y,m,n=48,yum=True):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r0,radius2=r1,depth=z1-z0,location=(x,y,(z0+z1)/2));o=bpy.context.object;o.data.materials.append(m)
    for f in o.data.polygons:f.use_smooth=yum and len(f.vertices)==4
    return o
siva=mat('siva',(.66,.61,.54),.85);tavan=mat('tavan',(.42,.25,.13),.45);alu=mat('alu',(.30,.32,.33),.32,1);ahsap=mat('ahsap',(.36,.20,.10),.4);saksi=mat('saksi',(.72,.70,.66),.7);toprak=mat('toprak',(.05,.035,.025),.95);korku=mat('korku',(.10,.11,.12),.4,1)
# zemin: 60x60 gri taş, ıslakken koyu ve parlak; su birikintisi gürültüyle
z=mat('zemin',(.30,.29,.27),.5);N=z.node_tree;b=N.nodes['Principled BSDF'];tc=N.nodes.new('ShaderNodeTexCoord');br=N.nodes.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.6;br.inputs['Row Height'].default_value=.6;br.inputs['Mortar Size'].default_value=.0035;br.inputs['Mortar'].default_value=(.10,.10,.095,1)
no=N.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=5;no.inputs['Detail'].default_value=9;cr=N.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.32;cr.color_ramp.elements[1].position=.72;k=.52 if KAT=='islak' else 1
cr.color_ramp.elements[0].color=(.30*k,.285*k,.26*k,1);cr.color_ramp.elements[1].color=(.47*k,.45*k,.41*k,1);L=N.links.new;L(tc.outputs['Object'],br.inputs['Vector']);L(tc.outputs['Object'],no.inputs['Vector']);L(no.outputs[0],cr.inputs[0]);L(cr.outputs[0],br.inputs['Color1']);L(cr.outputs[0],br.inputs['Color2']);L(br.outputs[0],b.inputs['Base Color'])
if KAT=='islak':
    n2=N.nodes.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.7;n2.inputs['Detail'].default_value=3;r2=N.nodes.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].position=.42;r2.color_ramp.elements[1].position=.56;r2.color_ramp.elements[0].color=(.015,)*3+(1,);r2.color_ramp.elements[1].color=(.17,)*3+(1,);L(tc.outputs['Object'],n2.inputs['Vector']);L(n2.outputs[0],r2.inputs[0]);L(r2.outputs[0],b.inputs['Roughness']);b.inputs['Specular IOR Level'].default_value=.9
kutu('zemin',-W-.1,W+.1,-4.5,D+.18,-.1,0,z);kutu('tavan',-W-.1,W+.1,-4.5,D+.18,H+.02,H+.12,korku)
Nt=tavan.node_tree;tt=Nt.nodes.new('ShaderNodeTexCoord');tm=Nt.nodes.new('ShaderNodeMapping');tm.inputs['Scale'].default_value=(26,1.1,26);tn=Nt.nodes.new('ShaderNodeTexNoise');tn.inputs['Scale'].default_value=1;tn.inputs['Detail'].default_value=7;tr=Nt.nodes.new('ShaderNodeValToRGB');tr.color_ramp.elements[0].position=.3;tr.color_ramp.elements[1].position=.72;tr.color_ramp.elements[0].color=(.20,.105,.045,1);tr.color_ramp.elements[1].color=(.50,.30,.155,1)
oi=Nt.nodes.new('ShaderNodeObjectInfo');va=Nt.nodes.new('ShaderNodeVectorMath');Nt.links.new(tt.outputs['Object'],tm.inputs[0]);Nt.links.new(tm.outputs[0],va.inputs[0]);Nt.links.new(oi.outputs['Random'],va.inputs[1]);va.operation='MULTIPLY_ADD';va.inputs[1].default_value=(1,1,1);Nt.links.new(oi.outputs['Random'],va.inputs[2]);[Nt.links.remove(l) for l in list(Nt.links) if l.to_socket==va.inputs[1]];Nt.links.new(va.outputs[0],tn.inputs['Vector']);Nt.links.new(tn.outputs[0],tr.inputs[0]);Nt.links.new(tr.outputs[0],Nt.nodes['Principled BSDF'].inputs['Base Color'])
nt=round(W*2/.13)
for i in range(nt):kutu('lat',-W+i*2*W/nt+.007,-W+(i+1)*2*W/nt-.007,-4.5,D+.12,H,H+.03,tavan,.003)
kutu('sol',-W-.12,-W,-4.5,D+.18,0,H,siva);kutu('sag',W,W+.12,-4.5,D+.18,0,H,siva);kutu('arka',-W-.1,W+.1,-4.6,-4.5,0,H,siva)
# ray: alt ve üst alüminyum; dış korkuluk (camın önünde değil, dışında)
kutu('ralt',-W,W,D-.045,D+.045,0,.05,alu,.004);kutu('rust',-W,W,D-.045,D+.045,H-.075,H,alu,.004)
kutu('kup',-W,W,D+.13,D+.18,1.02,1.055,korku,.006)
n=int(W*2/.11)
for i in range(n+1):boru(.006,.006,0,1.03,-W+i*2*W/n,D+.155,korku,12)
def glb(f,gen,x,y,rot):
    once=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath='/tmp/ey/yp/glb/'+f);yeni=[o for o in bpy.data.objects if o not in once]
    e=bpy.data.objects.new('e',None);S.collection.objects.link(e);bpy.context.view_layer.update();P=[o.matrix_world@Vector(c) for o in yeni if o.type=='MESH' for c in o.bound_box];mn=[min(p[i] for p in P) for i in range(3)];mx=[max(p[i] for p in P) for i in range(3)];s=gen/max(mx[0]-mn[0],mx[1]-mn[1])
    for o in yeni:
        if o.parent is None:o.parent=e
    print(f,[round(b-a,2) for a,b in zip(mn,mx)]);c=Vector(((mn[0]+mx[0])/2,(mn[1]+mx[1])/2,mn[2]));import mathutils
    e.matrix_world=mathutils.Matrix.Translation((x,y,0))@mathutils.Matrix.Rotation(math.radians(rot),4,'Z')@mathutils.Matrix.Scale(s,4)@mathutils.Matrix.Translation(-c)
def bitki(x,y,h,r,tohum):
    random.seed(tohum);boru(r*.74,r,0,r*1.7,x,y,saksi);boru(r*.93,r*.93,r*1.62,r*1.66,x,y,toprak)
    y1=mat('yap',(.035,.10,.035),.42);y2=mat('yap2',(.10,.19,.07),.42)
    for i in range(15):
        a=random.random()*6.28;q=random.random()**.6*r*.55;bo=h*(.55+random.random()*.45);eg=(random.random()*.16+.04)*bo;w=.030+random.random()*.016;bm=bmesh.new();on=None;d=a+random.random()-.5;yv=d+1.57;bur=random.random()*1.2-.6
        for j in range(13):
            t=j/12;g=w*(.62+.55*math.sin(min(1,t*1.5)*1.57))*(1-t**5)**.8+.001;cx=x+math.cos(a)*q+math.cos(d)*eg*t*t;cy=y+math.sin(a)*q+math.sin(d)*eg*t*t;zz=r*1.6+bo*t;f=yv+bur*t;A=[bm.verts.new((cx+math.cos(f)*g*s+math.cos(d)*abs(s)*g*.35,cy+math.sin(f)*g*s+math.sin(d)*abs(s)*g*.35,zz)) for s in(-1,0,1)]
            if on:
                for m in(0,1):bm.faces.new((on[m],on[m+1],A[m+1],A[m]))
            on=A
        q2=bpy.data.meshes.new('y');bm.to_mesh(q2);bm.free();o=bpy.data.objects.new('y',q2);S.collection.objects.link(o);q2.materials.append(y1 if i%3 else y2)
        for f in q2.polygons:f.use_smooth=True
        so=o.modifiers.new('s','SOLIDIFY');so.thickness=.004
def sehpa(x,y):
    boru(.30,.30,.42,.445,x,y,ahsap,96);boru(.018,.018,.02,.42,x,y,korku);boru(.19,.17,0,.018,x,y,korku,96)
    cam=mat('cam',(1,1,1),.02);cam.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1;cam.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.45;cay=mat('cay',(.42,.07,.012),.05);cay.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.75;por=mat('por',(.85,.85,.83),.2)
    for dx,dy in((-.10,-.08),(.11,.05)):
        boru(.052,.060,.446,.453,x+dx,y+dy,por)
        PR=[(.021,0),(.026,.012),(.0265,.028),(.021,.05),(.024,.075),(.029,.088)]
        for m,ek,ust in((cam,0,6),(cay,-.0022,5)):
            bm=bmesh.new();sir=[]
            for r,h in PR[:ust]:sir.append([bm.verts.new((x+dx+(r+ek)*math.cos(i*math.pi/20),y+dy+(r+ek)*math.sin(i*math.pi/20),.4545+(h if ek==0 else max(.003,h)))) for i in range(40)])
            for A,B in zip(sir,sir[1:]):
                for i in range(40):bm.faces.new((A[i],A[(i+1)%40],B[(i+1)%40],B[i]))
            bm.faces.new(sir[0][::-1])
            if ek:bm.faces.new(sir[-1])
            q=bpy.data.meshes.new('b');bm.to_mesh(q);bm.free();o=bpy.data.objects.new('b',q);S.collection.objects.link(o);q.materials.append(m)
            for f in q.polygons:f.use_smooth=len(f.vertices)==4
def lamba(x,y,h):
    boru(.13,.13,0,.02,x,y,korku,64);boru(.009,.009,.02,h,x,y,korku);k=mat('sapka',(1,.62,.28),.9,0,5.5 if KAT=='lamba' else 0)
    if KAT!='lamba':k.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.82,.76,.64,1)
    o=boru(.20,.145,h-.10,h+.17,x,y,k,64)
    if KAT=='lamba':
        l=bpy.data.lights.new('l','POINT');l.energy=42;l.color=(1,.60,.27);l.shadow_soft_size=.12
        for zz in(h-.2,h+.26):q=bpy.data.objects.new('l',l);q.location=(x,y,zz);S.collection.objects.link(q)
if T:
    glb('SheenChair.glb',.78,.62,1.75,-32);sehpa(-.22,1.75);bitki(-1.16,1.95,.95,.17,4);lamba(1.24,2.55,1.5)
else:
    glb('SheenChair.glb',.80,-1.05,1.9,30);glb('SheenChair.glb',.80,1.0,1.75,-34);sehpa(-.02,1.72);bitki(-2.22,1.85,1.05,.19,4);bitki(2.28,2.45,.7,.15,9);lamba(2.2,1.5,1.55)
# korkuluk ayrı katman: ana katmanlarda kameraya görünmez (yansıması ve gölgesi kalır), 'kor' katmanında yalnız o çizilir
bpy.context.view_layer.update();KOR=[o for o in bpy.data.objects if o.type=='MESH' and (o.matrix_world@Vector((0,0,0)) if o.name[:2]!='ku' else Vector((0,D+.15,0))).y>D+.1 and o.name[:3] not in('zem','tav','sol','sag','lat')]
print('korkuluk',len(KOR))
for o in list(bpy.data.objects):
    if KAT=='kor':
        if o.type=='MESH' and o not in KOR:o.hide_render=True
    elif o in KOR:o.visible_camera=False
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;g=w.node_tree.nodes['Background'];g.inputs[0].default_value=(.62,.72,.80,1);g.inputs[1].default_value=0 if KAT=='lamba' else 2.1
if KAT!='lamba':
    l=bpy.data.lights.new('d','AREA');l.shape='RECTANGLE';l.size=W*2;l.size_y=2.4;l.energy=26 if T else 40;l.color=(.86,.93,1);o=bpy.data.objects.new('d',l);o.location=(0,-4.3,1.4);o.rotation_euler=(math.radians(90),0,0);S.collection.objects.link(o)
c=bpy.data.cameras.new('c');k=bpy.data.objects.new('c',c);S.collection.objects.link(k);S.camera=k;k.location=(0,KY,KZ);k.rotation_euler=(math.radians(90),0,0);PY=round(PX*AR);uz=D-KY;c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*uz/GEN;c.shift_y=(MZ-KZ)/GEN
# açıklığın resimdeki yeri (0-1)
yk=GEN*AR;print('YER',EK,[round(v,5) for v in((-W+GEN/2)/GEN,(W+GEN/2)/GEN,(MZ+yk/2-(H-.075))/yk,(MZ+yk/2-.05)/yk)],PX,PY)
R=S.render;R.engine='CYCLES';R.resolution_x=PX;R.resolution_y=PY;R.film_transparent=True;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';R.image_settings.color_depth='16';R.threads_mode='FIXED';R.threads=4
Y=S.cycles;Y.device='CPU';Y.samples=SP;Y.use_adaptive_sampling=True;Y.adaptive_threshold=.02;Y.use_denoising=True;Y.denoiser='OPENIMAGEDENOISE';Y.max_bounces=7;Y.diffuse_bounces=4;Y.transmission_bounces=6;Y.caustics_reflective=False;Y.caustics_refractive=False;Y.sample_clamp_indirect=6
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.2
R.filepath=f'/tmp/ey/yp/balkon/{EK}-{KAT}.png' if PX>600 else f'/tmp/ey/yp/balkon/dene-{EK}-{KAT}.png';bpy.ops.render.render(write_still=True);print('tamam',R.filepath)
