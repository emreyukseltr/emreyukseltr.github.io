# mali-musavir örneğinin masası (üstten, deri altlık + ceviz): bpyenv/bin/python musavir_masa.py d|m cikti.png [örnek sayısı]
import bpy,sys,math
B,CIK=sys.argv[1:3];N=int(sys.argv[3]) if len(sys.argv)>3 else 48
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data
W,H=(1.28,.72) if B=='d' else (.60,.984)
def mat(ad,renk,met=0,pur=.5):
    m=D.materials.new(ad);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*renk,1);p.inputs['Metallic'].default_value=met;p.inputs['Roughness'].default_value=pur;return m
def dug(m):return m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
# ceviz
cv=mat('ceviz',(.1,.05,.03),0,.34);n,l,p=dug(cv);t=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,22,1);z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=3.2;z.inputs['Detail'].default_value=9;z.inputs['Distortion'].default_value=1.4;r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.32;e[0].color=(.030,.013,.006,1);e[1].position=.70;e[1].color=(.150,.072,.034,1)
l.new(t.outputs['Object'],mp.inputs['Vector']);l.new(mp.outputs['Vector'],z.inputs['Vector']);l.new(z.outputs['Fac'],r.inputs['Fac']);l.new(r.outputs['Color'],p.inputs['Base Color']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.001;l.new(z.outputs['Fac'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal'])
# deri
dr=mat('deri',(.012,.050,.038),0,.46);n,l,p=dug(dr);t=n.new('ShaderNodeTexCoord');v=n.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=430;zz=n.new('ShaderNodeTexNoise');zz.inputs['Scale'].default_value=7;zz.inputs['Detail'].default_value=5
q=n.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=160;mx=n.new('ShaderNodeMixRGB');mx.inputs['Fac'].default_value=.006;l.new(t.outputs['Object'],q.inputs['Vector']);l.new(t.outputs['Object'],mx.inputs['Color1']);l.new(q.outputs['Color'],mx.inputs['Color2']);l.new(mx.outputs['Color'],v.inputs['Vector']);l.new(t.outputs['Object'],zz.inputs['Vector'])
mr=n.new('ShaderNodeMapRange');mr.inputs['From Max'].default_value=.12;l.new(v.outputs['Distance'],mr.inputs['Value']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.32;b.inputs['Distance'].default_value=.0006;l.new(mr.outputs['Result'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal'])
rr=n.new('ShaderNodeValToRGB');e=rr.color_ramp.elements;e[0].color=(.010,.040,.031,1);e[1].color=(.020,.074,.056,1);e[0].position=.3;e[1].position=.7;l.new(zz.outputs['Fac'],rr.inputs['Fac']);l.new(rr.outputs['Color'],p.inputs['Base Color']);m2=n.new('ShaderNodeMapRange');m2.inputs['To Min'].default_value=.36;m2.inputs['To Max'].default_value=.58;l.new(zz.outputs['Fac'],m2.inputs['Value']);l.new(m2.outputs['Result'],p.inputs['Roughness'])
ip=mat('iplik',(.55,.42,.24),0,.7);pr=mat('pirinc',(.72,.49,.22),1,.22);sy=mat('siyah',(.010,.010,.011),0,.09);cl=mat('celik',(.7,.7,.7),1,.2)
def kut(x0,x1,y0,y1,z0,z1,m,pah):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=pah;b.segments=5;bpy.ops.object.shade_smooth();return o
kut(-1.2,1.2,-1.2,1.2,-.03,0,cv,.001)
mx0,mx1,my0,my1=(-1,.575,-.7,.292) if B=='d' else (-.5,.262,-.8,.424)
kut(mx0,mx1,my0,my1,0,.004,dr,.0028)
def dik(x0,y0,x1,y1): # dikiş
    L=math.hypot(x1-x0,y1-y0);k=int(L/.0062)
    for i in range(k):
        u=(i+.5)/k;x=x0+(x1-x0)*u;y=y0+(y1-y0)*u
        if abs(x)>W/2+.02 or abs(y)>H/2+.02:continue
        bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=6,radius=1,location=(x,y,.0043));o=bpy.context.object;o.scale=(.0021,.00055,.0006) if y0==y1 else (.00055,.0021,.0006);o.data.materials.append(ip)
d=.009;dik(mx0+d,my1-d,mx1-d,my1-d);dik(mx1-d,my0+d,mx1-d,my1-d)
# dolma kalem
def silindir(r0,r1,x0,x1,m,g):
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=r0,radius2=r1,depth=x1-x0,location=((x0+x1)/2,0,0),rotation=(0,math.pi/2,0));o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') else bpy.ops.object.shade_smooth();g.append(o)
g=[];silindir(.0058,.0062,-.068,.0,sy,g);silindir(.0068,.0068,-.001,.003,pr,g);silindir(.0068,.0060,.003,.062,sy,g);silindir(.0061,.0061,.062,.0645,pr,g);silindir(.0055,.0030,.0645,.070,sy,g);silindir(.0050,.0030,-.074,-.068,pr,g)
kl=kut(.008,.050,-.0014,.0014,.0070,.0084,pr,.0006);g.append(kl)
bpy.ops.object.empty_add();E=bpy.context.object
for o in g:o.parent=E
E.location=(.607,.06,.0070) if B=='d' else (.2815,.13,.0070);E.rotation_euler=(0,0,math.radians(87 if B=='d' else 91))
# ışık: sol üstte sıcak lamba, zayıf pencere
def alan(x,y,z,boy,guc,renk,hx,hy):
    a=D.lights.new('a','AREA');a.size=boy;a.energy=guc;a.color=renk;o=D.objects.new('a',a);S.collection.objects.link(o);o.location=(x,y,z);from mathutils import Vector;o.rotation_euler=(Vector((hx,hy,0))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
if B=='d':alan(-.62,.62,.62,.20,11,(1,.80,.58),-.10,.02);alan(1.3,.9,1.6,1.2,9,(.72,.84,1),.2,0)
else:alan(-.42,.66,.62,.18,8,(1,.80,.58),-.02,.06);alan(.9,.9,1.5,1.0,7,(.72,.84,1),0,0)
w=D.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.030,.031,.034,1)
c=D.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(W,H);o=D.objects.new('c',c);S.collection.objects.link(o);o.location=(0,0,2);S.camera=o
S.render.engine='CYCLES';S.cycles.samples=N;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.resolution_x,S.render.resolution_y=(1920,1080) if B=='d' else (1000,1640)
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast' if B else '';S.view_settings.exposure=.35;S.render.filepath=CIK;S.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
