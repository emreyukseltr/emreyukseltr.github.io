# dalış okulu örneğinin iskandili (kurşun ağırlık, keten halat, kırmızı bez işaret), saydam zemin: bpyenv/bin/python iskandil.py kursun|halat cikti.png [örnek]
import bpy,sys,math,random
from mathutils import Vector
NE,CIK=sys.argv[1:3];N=int(sys.argv[3]) if len(sys.argv)>3 else 64
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data
def mal(ad,renk,puruz,metal=0,bump=None,ol=8,guc=.2,leke=None):
    m=D.materials.new(ad);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=puruz;b.inputs['Metallic'].default_value=metal
    if bump:
        t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=ol;t.inputs['Detail'].default_value=6;u=n.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=guc;u.inputs['Distance'].default_value=.02;c=n.nodes.new('ShaderNodeTexCoord')
        n.links.new(c.outputs['Object'],t.inputs['Vector']);n.links.new(t.outputs[0],u.inputs['Height']);n.links.new(u.outputs['Normal'],b.inputs['Normal'])
        if leke:
            r=n.nodes.new('ShaderNodeMix');r.data_type='RGBA';r.inputs[6].default_value=(*renk,1);r.inputs[7].default_value=(*leke,1);k=n.nodes.new('ShaderNodeMapRange');k.inputs[1].default_value=.42;k.inputs[2].default_value=.62;n.links.new(t.outputs[0],k.inputs[0]);n.links.new(k.outputs[0],r.inputs[0]);n.links.new(r.outputs[2],b.inputs['Base Color'])
    return m
KUR=mal('kursun',(.30,.32,.35),.38,1,True,5,.55,(.13,.145,.16));HAL=mal('halat',(.62,.47,.28),.9,0,True,60,.5,(.45,.32,.17));BEZ=mal('bez',(.62,.022,.018),.85,0,True,40,.5,(.42,.012,.012))
def donel(prof,m,ad,seg=96):
    v=[];f=[]
    for z,r in prof:
        for i in range(seg):a=2*math.pi*i/seg;v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(seg):f.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    f.append(tuple(range(seg-1,-1,-1)));f.append(tuple((len(prof)-1)*seg+i for i in range(seg)))
    q=D.meshes.new(ad);q.from_pydata(v,[],f);q.materials.append(m);o=D.objects.new(ad,q);S.collection.objects.link(o)
    for p in q.polygons:p.use_smooth=len(p.vertices)==4
    return o
def halat(z0,z1,r=.052,ad='h',tur=9.0,egri=lambda z:0):
    for s in range(3):
        c=D.curves.new(ad,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;p=c.splines.new('POLY');n=int((z1-z0)*60)+2;p.points.add(n-1)
        for i in range(n):
            z=z0+(z1-z0)*i/(n-1);a=tur*z+s*2*math.pi/3;p.points[i].co=(math.cos(a)*r*1.05+egri(z),math.sin(a)*r*1.05,z,1)
        c.materials.append(HAL);o=D.objects.new(ad,c);S.collection.objects.link(o)
if NE=='kursun':
    pr=[(0,.02),(0,.33),(.03,.385),(.09,.405)]+[(.09+1.72*t/14,.405-.215*(t/14)**1.15) for t in range(1,15)]+[(1.88,.17),(1.95,.12),(1.98,.02)]
    k=donel(pr,KUR,'kursun');bv=k.modifiers.new('b','SUBSURF');bv.levels=bv.render_levels=1
    bpy.ops.mesh.primitive_torus_add(location=(0,0,2.02),rotation=(math.pi/2,0,0),major_radius=.115,minor_radius=.034,major_segments=64);bpy.context.object.data.materials.append(KUR);bpy.ops.object.shade_smooth()
    halat(2.16,3.9)
    bpy.ops.mesh.primitive_torus_add(location=(0,0,2.13),rotation=(0,.12,0),major_radius=.075,minor_radius=.052,major_segments=48);bpy.context.object.data.materials.append(HAL);bpy.ops.object.shade_smooth()
    for z in (2.24,2.30,2.36):
        bpy.ops.mesh.primitive_torus_add(location=(0,0,z),rotation=(random.uniform(-.1,.1),.1,0),major_radius=.10,minor_radius=.030,major_segments=48);bpy.context.object.data.materials.append(HAL);bpy.ops.object.shade_smooth()
    Z0,Z1,EN=-.06,3.0,1.0
else: # halat: 9 rad/birim, üç kol -> 2pi/9 = .698 birimde yinelenir; bez işaretli bölüm 1 birim
    halat(-3,6);Z0,Z1,EN=0,2*math.pi/9*3,1.0
    if NE=='isaret':
        bpy.ops.mesh.primitive_torus_add(location=(0,0,1.05),major_radius=.105,minor_radius=.045,major_segments=48);bpy.context.object.data.materials.append(BEZ);bpy.ops.object.shade_smooth()
        for yon,ek in((1,.0),(-1,.05)):
            v=[];f=[];n=24;m=8
            for i in range(n+1):
                t=i/n
                for j in range(m+1):
                    s=j/m-.5;v.append((yon*(.085+math.sin(min(1,t*1.5)*1.5)*.13+t*.05)+yon*s*.17*t,-.10-.045*math.sin(t*5+s*2+ek*30)+s*.03,1.05+s*.12*(1-t*.75)-t**1.25*(.42+ek*2)))
            for i in range(n):
                for j in range(m):a=i*(m+1)+j;f.append((a,a+1,a+m+2,a+m+1))
            q=D.meshes.new('b');q.from_pydata(v,[],f);q.materials.append(BEZ);o=D.objects.new('b',q);S.collection.objects.link(o)
            for p in q.polygons:p.use_smooth=True
            so=o.modifiers.new('s','SOLIDIFY');so.thickness=.012
W=D.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.30,.55,.62,1);W.node_tree.nodes['Background'].inputs[1].default_value=.55
def isik(k,h,g,b,r):
    l=D.lights.new('l','AREA');l.energy=g;l.size=b;l.color=r;o=D.objects.new('l',l);S.collection.objects.link(o);o.location=k;o.rotation_euler=(Vector(h)-Vector(k)).to_track_quat('-Z','Y').to_euler()
isik((-1.8,-2.2,5.5),(0,0,1.4),190,1.6,(1,.98,.92));isik((2.6,-1.0,2.0),(0,0,1.2),60,1.0,(.55,.85,.95));isik((-3,-.4,.6),(0,0,1),26,.7,(1,.8,.6))
c=D.cameras.new('c');c.type='ORTHO';o=D.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=(0,-8,(Z0+Z1)/2);o.rotation_euler=(math.pi/2,0,0);c.ortho_scale=max(Z1-Z0,EN)
S.render.engine='CYCLES';S.cycles.samples=N;S.cycles.use_denoising=True;S.render.film_transparent=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.render.resolution_x=int(260*EN);S.render.resolution_y=int(260*(Z1-Z0));S.render.filepath=CIK;bpy.ops.render.render(write_still=True)
