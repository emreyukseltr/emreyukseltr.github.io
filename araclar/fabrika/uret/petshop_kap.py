# cam ölçü kabı: iki kat (arka, ön), dik bakış
import bpy,math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';S.cycles.samples=44;S.cycles.use_denoising=True;S.render.film_transparent=True;S.cycles.film_transparent_glass=True;S.view_settings.view_transform='Standard';S.cycles.max_bounces=16;S.cycles.transmission_bounces=16
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;N=W.node_tree.nodes;N['Background'].inputs[0].default_value=(.92,.97,.86,1);N['Background'].inputs[1].default_value=.35
def isik(p,h,g,bx,by):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.energy=g;l.size=bx;l.size_y=by;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(h)-Vector(p)).to_track_quat('-Z','Y').to_euler()
isik((-6,-5,3),(0,0,1.6),420,1.1,5);isik((6.5,-3,3.4),(0,0,1.6),240,.7,4.5);isik((0,-2,8),(0,0,2),160,4,3)
m=bpy.data.materials.new('cam');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.93,.985,.96,1);b.inputs['Roughness'].default_value=.02;b.inputs['IOR'].default_value=1.45;b.inputs['Transmission Weight'].default_value=1
# profil: dış yüz alttan üste, iç yüz üstten alta
P=[(0,0),(1.36,0),(1.46,.03),(1.5,.12),(1.5,3.86),(1.53,3.95),(1.52,4.0),(1.46,4.0),(1.43,3.94),(1.42,.26),(1.36,.17),(1.24,.14),(0,.14)]
n=160;V=[];F=[]
for i in range(n):
    a=2*math.pi*i/n
    for r,z in P:V.append((r*math.cos(a),r*math.sin(a),z))
k=len(P)
for i in range(n):
    j=(i+1)%n
    for q in range(k-1):F.append((i*k+q,j*k+q,j*k+q+1,i*k+q+1))
me=bpy.data.meshes.new('k');me.from_pydata(V,[],F);me.validate();o=bpy.data.objects.new('k',me);S.collection.objects.link(o);me.materials.append(m)
bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.remove_doubles(threshold=.0005);bpy.ops.mesh.normals_make_consistent(inside=False);bpy.ops.object.mode_set(mode='OBJECT')
for p in me.polygons:p.use_smooth=True
o.modifiers.new('s','EDGE_SPLIT').split_angle=math.radians(50)
# kulp
cu=bpy.data.curves.new('q','CURVE');cu.dimensions='3D';cu.bevel_depth=.13;cu.bevel_resolution=8;s=cu.splines.new('BEZIER');K=[(-1.45,3.35),(-2.18,3.05),(-2.2,1.35),(-1.45,.95)];s.bezier_points.add(3)
for t,(x,z) in zip(s.bezier_points,K):t.co=(x,0,z);t.handle_left_type=t.handle_right_type='AUTO'
q=bpy.data.objects.new('q',cu);S.collection.objects.link(q);cu.materials.append(m)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=4.6;ko=bpy.data.objects.new('c',c);S.collection.objects.link(ko);e=math.radians(5);ko.location=(-.5,-12*math.cos(e),2+12*math.sin(e));ko.rotation_euler=(math.pi/2-e,0,0);S.camera=ko
S.render.resolution_x=800;S.render.resolution_y=920;S.render.filepath='/tmp/ey/yp/pet/kap.png';bpy.ops.render.render(write_still=True)
