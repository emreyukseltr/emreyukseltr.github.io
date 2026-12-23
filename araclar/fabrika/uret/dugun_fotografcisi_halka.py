# objektif diyafram halkası: 8 kare (tırtık bir diş boyu döner), 1600x340. bpyenv ile: python halka.py <çıktı klasörü>
import bpy,math,sys,time
from mathutils import Vector
G=sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.render.engine='CYCLES';S.cycles.samples=28;S.cycles.use_denoising=True;S.render.film_transparent=True;S.view_settings.view_transform='Standard';S.cycles.max_bounces=5
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;N=W.node_tree.nodes['Background'];N.inputs[0].default_value=(.62,.64,.66,1);N.inputs[1].default_value=.28
def isik(p,h,g,bx,by,rk=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.energy=g;l.size=bx;l.size_y=by;l.color=rk;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(h)-Vector(p)).to_track_quat('-Z','Y').to_euler()
isik((-9,-22,13),(0,-6,1.7),5200,5,9);isik((15,-17,6),(3,-6,1.7),1900,2.2,12,(.92,.96,1));isik((0,-26,-9),(0,-6,1.7),900,20,3)
def mat(ad,c,m,r):
    q=bpy.data.materials.new(ad);q.use_nodes=True;b=q.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=m;b.inputs['Roughness'].default_value=r;return q
met=mat('m',(.055,.056,.06),.75,.34);las=mat('l',(.022,.022,.024),0,.46);cer=mat('c',(.62,.62,.6),1,.22)
def don(P,m,n=720,dis=None):
    V=[];F=[];k=len(P)
    for i in range(n):
        a=2*math.pi*i/n
        for j,(r,z) in enumerate(P):
            q=r-(dis(i) if dis and 0<j<k-1 else 0);V.append((q*math.cos(a),q*math.sin(a),z))
    for i in range(n):
        j=(i+1)%n
        for q in range(k-1):F.append((i*k+q,j*k+q,j*k+q+1,i*k+q+1))
    me=bpy.data.meshes.new('k');me.from_pydata(V,[],F);o=bpy.data.objects.new('k',me);S.collection.objects.link(o);me.materials.append(m)
    for p in me.polygons:p.use_smooth=not dis
    if not dis:o.modifiers.new('s','EDGE_SPLIT').split_angle=math.radians(30)
    return o
don([(7.0,-.1),(7.72,0),(7.86,.12),(7.86,.3),(7.6,.34)],met)
don([(7.6,.33),(7.9,.36),(7.9,.42),(7.6,.44)],cer)
D=[0,0,.02,.13,.2,.2,.2,.13,.02,0]  # bir dişin kesiti
tir=don([(7.6,.46),(7.98,.5),(8.02,.56),(8.02,1.5),(7.98,1.56),(7.6,1.6)],las,120*10,lambda i:D[i%10])
don([(7.5,1.6),(7.62,1.62),(7.62,1.7),(7.86,1.76),(7.9,1.82),(7.9,2.78),(7.86,2.84),(7.62,2.9),(7.62,2.97),(7.96,3.03),(8.0,3.1),(8.0,3.42),(7.9,3.5),(7.0,3.55)],met)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=16.2;k=bpy.data.objects.new('c',c);S.collection.objects.link(k);k.location=(0,-30,1.72);k.rotation_euler=(math.pi/2,0,0);S.camera=k
S.render.resolution_x=1600;S.render.resolution_y=360
for i in range(8):
    t=time.time();tir.rotation_euler=(0,0,math.radians(3*i/8));S.render.filepath=f'{G}/h{i}.png';bpy.ops.render.render(write_still=True);print('KARE',i,round(time.time()-t,1),flush=True)
