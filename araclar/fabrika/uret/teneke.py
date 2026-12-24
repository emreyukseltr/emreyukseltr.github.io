# zeytinyağı tenekeleri, saydam zemin: bpyenv/bin/python teneke.py 5|2 cikti.png [örnek]   (etiket: teneke_etiket.py)
import bpy,sys,math
from mathutils import Vector
L,YZ,CIK=sys.argv[1:4];N=int(sys.argv[4]) if len(sys.argv)>4 else 64
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data
A,B,H=(1.0,.68,1.72) if L=='5' else (.86,.58,1.36)
def kutu(ad,a,b,h,z,r,m,seg=6):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,0,z+h/2));o=bpy.context.object;o.name=ad;o.scale=(a,b,h);bpy.ops.object.transform_apply(scale=True)
    w=o.modifiers.new('b','BEVEL');w.width=r;w.segments=seg;w.limit_method='NONE';o.data.materials.append(m);bpy.ops.object.shade_smooth();o.modifiers.new('n','WEIGHTED_NORMAL');return o
def mal(ad,renk,puruz,metal=0):
    m=D.materials.new(ad);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=puruz;b.inputs['Metallic'].default_value=metal;return m,m.node_tree.nodes,m.node_tree.links,b
me=mal('metal',(.80,.79,.74),.22,1)[0];sa=mal('kapak',(.055,.02,.035),.35)[0]
bo,n,l,b=mal('boya',(.8,.8,.8),.24);b.inputs['Coat Weight'].default_value=.5;b.inputs['Coat Roughness'].default_value=.08
g=n.new('ShaderNodeNewGeometry');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/A,1,1/H);mp.inputs['Location'].default_value=(.5,0,0);x=n.new('ShaderNodeSeparateXYZ');c=n.new('ShaderNodeCombineXYZ');l.new(g.outputs['Position'],mp.inputs[0]);l.new(mp.outputs[0],x.inputs[0]);l.new(x.outputs[0],c.inputs[0]);l.new(x.outputs[2],c.inputs[1])
t=n.new('ShaderNodeTexImage');t.image=D.images.load(YZ);l.new(c.outputs[0],t.inputs[0]);l.new(t.outputs[0],b.inputs['Base Color'])
no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.4;u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=.12;u.inputs['Distance'].default_value=.05;l.new(no.outputs[0],u.inputs['Height']);l.new(u.outputs[0],b.inputs['Normal'])
kutu('govde',A,B,H,0,.055,bo);kutu('alt',A+.035,B+.035,.05,-.012,.022,me);kutu('ust',A+.035,B+.035,.05,H-.038,.022,me);kutu('iust',A-.09,B-.09,.02,H-.004,.008,me)
def sil(r,h,p,m,b=.012):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=p,vertices=64);o=bpy.context.object;w=o.modifiers.new('b','BEVEL');w.width=b;w.segments=4;o.data.materials.append(m);bpy.ops.object.shade_smooth();o.modifiers.new('n','WEIGHTED_NORMAL')
sil(.115,.05,(-A*.26,0,H+.035),me);sil(.098,.12,(-A*.26,0,H+.11),sa)
k=D.curves.new('sap','CURVE');k.dimensions='3D';k.bevel_depth=.022;k.bevel_resolution=6;p=k.splines.new('BEZIER');P=[(A*.02,0,H+.01),(A*.06,0,H+.15),(A*.36,0,H+.15),(A*.40,0,H+.01)];p.bezier_points.add(3)
for i,q in enumerate(P):p.bezier_points[i].co=q;p.bezier_points[i].handle_left_type=p.bezier_points[i].handle_right_type='AUTO'
k.materials.append(me);S.collection.objects.link(D.objects.new('sap',k))
W=D.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.95,.93,.86,1);W.node_tree.nodes['Background'].inputs[1].default_value=.55
def isik(q,h,e,b,r):
    z=D.lights.new('l','AREA');z.energy=e;z.size=b;z.color=r;o=D.objects.new('l',z);S.collection.objects.link(o);o.location=q;o.rotation_euler=(Vector(h)-Vector(q)).to_track_quat('-Z','Y').to_euler()
isik((-3.2,-3.4,4.2),(0,0,.8),300,1.8,(1,.96,.90));isik((4.4,-3.5,3.2),(0,0,.8),60,1.6,(.85,.93,1))
c=D.cameras.new('c');c.lens=85;o=D.objects.new('c',c);S.collection.objects.link(o);S.camera=o;h=Vector((0,0,H*.545));o.location=h+Vector((1.9,-7.2,1.75));o.rotation_euler=(h-o.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';S.cycles.samples=N;S.cycles.use_denoising=True;S.render.film_transparent=True;S.view_settings.view_transform='Standard';S.render.resolution_x,S.render.resolution_y=720,900;S.render.image_settings.color_mode='RGBA';S.render.filepath=CIK
bpy.ops.render.render(write_still=True)
