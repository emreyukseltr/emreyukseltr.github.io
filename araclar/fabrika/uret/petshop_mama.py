import bpy,math,random,sys
from mathutils import Vector,noise
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';S.cycles.samples=48;S.cycles.use_denoising=True;S.render.film_transparent=True;S.view_settings.view_transform='Standard'
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(1,.97,.9,1);W.node_tree.nodes['Background'].inputs[1].default_value=.55
def isik(p,g,b,r=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.energy=g;l.size=b;l.color=r;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector((0,0,0))-Vector(p)).to_track_quat('-Z','Y').to_euler()
isik((-6,7,9),900,5,(1,.95,.86));isik((7,-3,6),180,6,(.9,.95,1))
def malz(r1,r2):
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=.72
    t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=5;t.inputs['Detail'].default_value=8;c=n.new('ShaderNodeValToRGB');c.color_ramp.elements[0].color=(*r1,1);c.color_ramp.elements[1].color=(*r2,1);c.color_ramp.elements[0].position=.36;c.color_ramp.elements[1].position=.66
    k=n.new('ShaderNodeTexNoise');k.inputs['Scale'].default_value=16;k.inputs['Detail'].default_value=6;bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.12
    L.new(t.outputs['Fac'],c.inputs[0]);L.new(c.outputs[0],b.inputs['Base Color']);L.new(k.outputs['Fac'],bu.inputs['Height']);L.new(bu.outputs[0],b.inputs['Normal']);return m
R=[malz((.20,.075,.022),(.42,.20,.07)),malz((.26,.11,.035),(.52,.28,.11)),malz((.145,.05,.018),(.32,.135,.045)),malz((.33,.12,.03),(.56,.25,.075))]
random.seed(7)
def pisir(o,s):
    for v in o.data.vertices:
        q=v.co*1.6+Vector((s*7.3,s*3.1,s));v.co+=v.co.normalized()*(noise.noise(q)*.13+noise.noise(q*3)*.045)
    for p in o.data.polygons:p.use_smooth=True
for i in range(12):
    x=(i%4-1.5)*2.5;y=(1-i//4)*2.5;t=i%4
    if t==0:bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=1);o=bpy.context.object;[setattr(v,'co',Vector((v.co.x,v.co.y,v.co.z*.55))) for v in o.data.vertices]
    elif t==1:bpy.ops.mesh.primitive_torus_add(major_segments=72,minor_segments=32,major_radius=.62,minor_radius=.38);o=bpy.context.object
    elif t==2:# üç loplu
        bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=1);o=bpy.context.object
        for v in o.data.vertices:
            a=math.atan2(v.co.y,v.co.x);k=.82+.18*math.cos(3*a);v.co=Vector((v.co.x*k,v.co.y*k,v.co.z*.5))
    else:# yastık
        bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=1);o=bpy.context.object
        for v in o.data.vertices:
            f=lambda c:math.copysign(abs(c)**.62,c);v.co=Vector((f(v.co.x)*.84,f(v.co.y)*.84,f(v.co.z)*.42))
    pisir(o,i+1);o.data.materials.append(R[(i*5+i//4)%4]);o.location=(x,y,0);o.rotation_euler=(random.uniform(-.55,.55),random.uniform(-.55,.55),random.uniform(0,6.28))
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=10;k=bpy.data.objects.new('c',c);S.collection.objects.link(k);k.location=(0,0,12);S.camera=k
S.render.resolution_x=768;S.render.resolution_y=576;S.render.filepath='/tmp/ey/yp/pet/mama.png';bpy.ops.render.render(write_still=True)
