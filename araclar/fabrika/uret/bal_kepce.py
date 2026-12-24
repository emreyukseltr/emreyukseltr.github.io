"""bal: ballı ahşap bal kepçesi (tepeden, saydam). python uret/bal_kepce.py <0|1|2 bal türü> <px> <spp> -> /tmp/ey/yp/bal/kepce-<n>.png ; ucu resmin sol altında"""
import bpy,sys,math,random
from mathutils import Vector,Matrix
K='/tmp/ey/yp/bal/';T=int(sys.argv[1]);PX=int(sys.argv[2]);SPP=int(sys.argv[3]);random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
def cevir(prof,n=128,dalga=None):
    V=[];F=[];m=len(prof)
    for i in range(n):
        a=2*math.pi*i/n
        for j,(r,h) in enumerate(prof):R=r*(1+(dalga(a,h) if dalga else 0));V.append((R*math.cos(a),R*math.sin(a),h))
    for i in range(n):
        for j in range(m-1):F.append((i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1))
    me=bpy.data.meshes.new('c');me.from_pydata(V,[],F);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=bpy.data.objects.new('c',me);C.objects.link(o);return o
# ahşap
M=bpy.data.materials.new('ah');M.use_nodes=True;N=M.node_tree;L=N.links.new;b=N.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.42
g=N.nodes.new('ShaderNodeTexCoord');m=N.nodes.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(13,13,.55);w=N.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=2.2;w.inputs['Detail'].default_value=8;r=N.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[0].color=(.40,.17,.055,1);r.color_ramp.elements[1].position=.72;r.color_ramp.elements[1].color=(.74,.42,.18,1)
L(g.outputs['Object'],m.inputs[0]);L(m.outputs[0],w.inputs['Vector']);L(w.outputs['Fac'],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color'])
# bal: renkli kırılgan, içi emici
B=bpy.data.materials.new('bal');B.use_nodes=True;N=B.node_tree;b=N.nodes['Principled BSDF'];rn=[(1,.50,.030),(1,.78,.30),(.40,.10,.012)][T]
b.inputs['Base Color'].default_value=(*[1,1,1],1);b.inputs['Roughness'].default_value=.02;b.inputs['IOR'].default_value=1.49;b.inputs['Transmission Weight'].default_value=1
v=N.nodes.new('ShaderNodeVolumeAbsorption');v.inputs['Color'].default_value=(*[(.98,.62,.05),(.99,.86,.45),(.72,.26,.03)][T],1);v.inputs['Density'].default_value=[7,5,9][T];sc=N.nodes.new('ShaderNodeVolumeScatter');sc.inputs['Color'].default_value=(*rn,1);sc.inputs['Density'].default_value=1.6;ad=N.nodes.new('ShaderNodeAddShader');N.links.new(v.outputs[0],ad.inputs[0]);N.links.new(sc.outputs[0],ad.inputs[1]);N.links.new(ad.outputs[0],N.nodes['Material Output'].inputs['Volume'])
# kepçe ekseni z; baş 0..1.5, sap 1.5..6
def zarf(z):x=(z-.74)/.80;return .56*math.sqrt(max(0,1-x*x))
P=[(0,0)];n=8
for i in range(n):
    z0=.05+i*.176;z1=z0+.10;P+=[(max(.16,zarf(z0)-.03),z0),(max(.18,zarf(z0+.02)),z0+.02),(max(.18,zarf(z1-.02)),z1-.02),(max(.16,zarf(z1)-.03),z1),(.17,z1+.004),(.17,z0+.172)]
P+=[(.17,1.5),(.125,1.62),(.10,1.9),(.095,3.2),(.115,4.9),(.135,6.9),(.135,7.3),(.12,7.42),(.08,7.48),(0,7.5)]
o1=cevir(P);o1.data.materials.append(M)
# bal kılıfı: oluklara dolmuş, dalgalı; uçta damla
Q=[(0,-.13),(.05,-.125),(.11,-.10),(.17,-.055)];k=40
for i in range(k+1):z=.0+1.46*i/k;Q.append((max(.19,zarf(z)+.035-.028*math.cos(z/.176*2*math.pi-1.2)*(1 if .1<z<1.35 else 0)),z))
Q+=[(.20,1.50),(.155,1.58),(.128,1.68),(.108,1.80),(.094,1.88)]
o2=cevir(Q,160,lambda a,h:.030*math.sin(3*a+2.1*h)+.018*math.sin(5*a-4*h) if h>-.05 else 0);o2.data.materials.append(B)
bo=o1.modifiers.new('b','BEVEL');bo.width=.012;bo.segments=3;bo.limit_method='ANGLE'
s=o2.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1
R=Matrix.Rotation(math.radians(-38),4,'Z')@Matrix.Rotation(math.radians(64),4,'X')  # sap sağ üste, kameraya doğru yükselir
R=Matrix.Rotation(math.radians(-42),4,'Z')@Matrix.Rotation(math.radians(-62),4,'X')
for o in (o1,o2):o.matrix_world=R
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(.62,.80,.88,1);bg.inputs[1].default_value=.42
N=W.node_tree;lp=N.nodes.new('ShaderNodeLightPath');mx=N.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.62,.80,.88,1);mx.inputs[7].default_value=(1.25,.62,.22,1);N.links.new(lp.outputs['Is Transmission Ray'],mx.inputs[0]);N.links.new(mx.outputs[2],bg.inputs[0])  # balın içinden sıcak krep rengi görünür
for p,e,s,c in (((5,-3.4,6),620,2.6,(1,.96,.90)),((-5,4,5),150,3.5,(.75,.88,1)),((0,0,-4),170,5,(1,.80,.55))):
    l=bpy.data.lights.new('l','AREA');l.size=s;l.energy=e;l.color=c;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=Vector(p).to_track_quat('Z','Y').to_euler();C.objects.link(o)
c=bpy.data.cameras.new('c');c.type='PERSP';c.lens=56;c.sensor_width=36;o=bpy.data.objects.new('c',c);o.location=(2.15,2.2,12);C.objects.link(o);S.camera=o
r=S.render;r.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=14;S.cycles.transmission_bounces=12;S.cycles.volume_bounces=2;r.film_transparent=True;S.cycles.film_transparent_glass=False;r.resolution_x=r.resolution_y=PX;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.1;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.filepath=K+f'kepce-{T}.png';bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update();from bpy_extras.object_utils import world_to_camera_view as wv;q=wv(S,S.camera,R@Vector((0,0,-.10)));print('UC',round(q.x,4),round(1-q.y,4))
