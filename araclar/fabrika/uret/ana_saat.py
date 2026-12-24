"""Anaokulu: ahşap duvar saati. python uret/ana_saat.py <saat|akrep|yelkovan> <px> <spp> -> /tmp/ey/yp/ana/<ad>.png (saydam)"""
import bpy,sys,math,numpy as np
from mathutils import Vector
K='/tmp/ey/yp/ana/';ad=sys.argv[1];PX=int(sys.argv[2]);SPP=int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
RK=dict(kir=(.60,.05,.03),mav=(.045,.155,.42),yes=(.06,.235,.10),tur=(.74,.17,.03),sar=(.82,.42,.03))
def mal(renk,r=.42,doku=0,ton=(1,1,1)):
    M=bpy.data.materials.new('m');M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=r;N=M.node_tree;L=N.links.new
    if doku:
        g=N.nodes.new('ShaderNodeTexCoord');m=N.nodes.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(doku,)*3;m.inputs['Location'].default_value=(.5,.5,.5);t=N.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(K+'kayin-r.png',check_existing=True);t.projection='BOX';t.projection_blend=.2;c=N.nodes.new('ShaderNodeMix');c.data_type='RGBA';c.blend_type='MULTIPLY';c.inputs[0].default_value=1;c.inputs[7].default_value=(*ton,1);L(g.outputs['Object'],m.inputs[0]);L(m.outputs[0],t.inputs[0]);L(t.outputs[0],c.inputs[6]);L(c.outputs[2],b.inputs['Base Color'])
    return M
def ekle(o,M):o.data.materials.append(M);C.objects.link(o) if o.name not in C.objects else None;return o
def cevir(prof,n=160):
    V=[];F=[];m=len(prof)
    for i in range(n):a=2*math.pi*i/n;V+=[(r*math.cos(a),r*math.sin(a),h) for r,h in prof]
    for i in range(n):
        for j in range(m-1):F.append((i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1))
    me=bpy.data.meshes.new('c');me.from_pydata(V,[],F);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];return bpy.data.objects.new('c',me)
def kol(P,en,M,z):  # ucu yuvarlak düz kol
    cu=bpy.data.curves.new('k','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.022;cu.bevel_depth=.014;cu.bevel_resolution=4;sp=cu.splines.new('POLY');Q=[]
    for (y,w),(a0,a1) in ((P[0],(180,360)),(P[1],(0,180))):
        for a in np.linspace(a0,a1,24):Q.append((w*math.cos(math.radians(a)),y+w*math.sin(math.radians(a))))
    sp.points.add(len(Q)-1);[setattr(sp.points[i],'co',(*q,0,1)) for i,q in enumerate(Q)];sp.use_cyclic_u=True;o=bpy.data.objects.new('k',cu);o.location=(0,0,z);return ekle(o,M)
if ad=='saat':
    ekle(cevir([(0,.10),(.845,.10),(.855,.09),(.86,.05)]),mal((1,1,1),.5,.52));q=np.linspace(math.pi,0,24);ekle(cevir([(.86,.02)]+[(.92+.062*math.cos(a),.13+.062*math.sin(a)) for a in q]+[(.985,0)]),mal(RK['yes'],.36))
    f=bpy.data.fonts.load(K+'yazi.ttf');ks=list(RK)
    for i in range(1,13):  # sarı ahşapta zayıf kalıyor: dört renk
        t=bpy.data.curves.new('t','FONT');t.body=str(i);t.font=f;t.size=.235;t.extrude=.012;t.bevel_depth=.006;t.bevel_resolution=3;t.align_x='CENTER';t.space_character=.88;o=bpy.data.objects.new('t',t);C.objects.link(o);bpy.context.view_layer.update();b=[Vector(c) for c in o.bound_box];cx=(b[0].x+b[6].x)/2;cy=(b[0].y+b[6].y)/2;a=math.radians(90-30*i);o.location=(.655*math.cos(a)-cx,.655*math.sin(a)-cy,.112);ekle(o,mal(RK[ks[i%4]],.4))
    for i in range(60):
        a=math.radians(6*i);r=.016 if i%5==0 else .007;o=cevir([(0,.006),(r*.8,.006),(r,.002),(r,0)],20);o.location=(.808*math.cos(a),.808*math.sin(a),.101);ekle(o,mal((.10,.07,.045),.5))
elif ad=='akrep':kol(((-.10,.046),(.40,.036)),0,mal(RK['kir'],.36),.16)
else:kol(((-.13,.034),(.525,.026)),0,mal(RK['mav'],.36),.21);ekle(cevir([(0,.29),(.035,.29),(.050,.28),(.054,.26),(.054,.16)]),mal((1,1,1),.45,.6,(.9,.8,.7)))
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.97,.90,1);bg.inputs[1].default_value=.55
for p,e,s,c in (((-3.2,3.6,4.2),260,1.6,(1,.93,.80)),((3.5,-1,5),45,4,(.85,.93,1))):
    l=bpy.data.lights.new('l','AREA');l.size=s;l.energy=e;l.color=c;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=Vector(p).to_track_quat('Z','Y').to_euler();C.objects.link(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=2.0;o=bpy.data.objects.new('c',c);o.location=(0,0,5);C.objects.link(o);S.camera=o
r=S.render;r.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;r.film_transparent=True;r.resolution_x=r.resolution_y=PX;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.15;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.filepath=K+ad+'.png';bpy.ops.render.render(write_still=True)
