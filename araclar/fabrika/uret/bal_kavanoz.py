"""bal: üç kavanoz bal (çiçek, ıhlamur, kestane). python uret/bal_kavanoz.py <g|t> <en px> <spp> -> /tmp/ey/yp/bal/kavanoz-<g|t>.png"""
import bpy,sys,math
from mathutils import Vector
K='/tmp/ey/yp/bal/';AD=sys.argv[1];PX=int(sys.argv[2]);SPP=int(sys.argv[3]);dar=AD=='t'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
def cevir(prof,n=128,ad='c'):
    V=[];F=[];m=len(prof)
    for i in range(n):a=2*math.pi*i/n;V+=[(r*math.cos(a),r*math.sin(a),h) for r,h in prof]
    for i in range(n):
        for j in range(m-1):F.append((i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1))
    me=bpy.data.meshes.new(ad);me.from_pydata(V,[],F);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];o=bpy.data.objects.new(ad,me);C.objects.link(o);return o
def yum(P,k=6):# köşeleri yuvarla (Chaikin)
    for _ in range(3):
        Q=[P[0]]
        for a,b in zip(P,P[1:]):Q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
        P=Q+[P[-1]]
    return P
def cam(ad,renk=None,yog=0,ior=1.5,golge=(1,1,1),sac=None):
    M=bpy.data.materials.new(ad);M.use_nodes=True;N=M.node_tree;L=N.links.new;b=N.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(1,1,1,1);b.inputs['Roughness'].default_value=.0;b.inputs['IOR'].default_value=ior;b.inputs['Transmission Weight'].default_value=1;o=N.nodes['Material Output']
    lp=N.nodes.new('ShaderNodeLightPath');t=N.nodes.new('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(*golge,1);m=N.nodes.new('ShaderNodeMixShader');L(lp.outputs['Is Shadow Ray'],m.inputs[0]);L(b.outputs[0],m.inputs[1]);L(t.outputs[0],m.inputs[2]);L(m.outputs[0],o.inputs['Surface'])
    if renk:
        v=N.nodes.new('ShaderNodeVolumeAbsorption');v.inputs['Color'].default_value=(*renk,1);v.inputs['Density'].default_value=yog
        if sac:
            sc=N.nodes.new('ShaderNodeVolumeScatter');sc.inputs['Color'].default_value=(*sac,1);sc.inputs['Density'].default_value=.55;ad2=N.nodes.new('ShaderNodeAddShader');L(v.outputs[0],ad2.inputs[0]);L(sc.outputs[0],ad2.inputs[1]);L(ad2.outputs[0],o.inputs['Volume'])
        else:L(v.outputs[0],o.inputs['Volume'])
    return M
CAM=cam('cam')
MT=bpy.data.materials.new('kapak');MT.use_nodes=True;b=MT.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.02,.045,.17,1);b.inputs['Roughness'].default_value=.32;b.inputs['Metallic'].default_value=.0;b.inputs['Coat Weight'].default_value=.6
BAL=[((.99,.70,.0),4.0,(1,.60,.05),None),((.99,.78,.0),1.7,(1,.76,.40),None),((.86,.56,0),7.0,(.46,.19,.02),None)]
ara=1.42 if dar else 1.72
for i,(rk,yg,gl,sc) in enumerate(BAL):
    x=(i-1)*ara;y=[.0,.0,.0][i]
    dis=yum([(0,0),(.40,0),(.52,.0),(.54,.08),(.54,1.02),(.53,1.16),(.40,1.24),(.40,1.30)]);ic=yum([(.355,1.30),(.355,1.23),(.49,1.13),(.495,1.0),(.495,.12),(.48,.07),(.36,.065),(0,.065)])
    g=cevir(dis+ic);g.data.materials.append(CAM);g.location=(x,y,0)
    bl=cevir(yum([(0,.0645),(.365,.0645),(.486,.071),(.4985,.12),(.4985,1.0),(.495,1.09),(.45,1.118)])+[(.40,1.112),(0,1.110)]);bl.data.materials.append(cam('bal%d'%i,rk,yg*1.0,1.49,gl,sc));bl.location=(x,y,0);bl.scale=(.9985,.9985,1)
    k=cevir(yum([(0,1.40),(.36,1.40),(.445,1.40),(.45,1.36),(.45,1.21)])+[(.425,1.21),(.425,1.33),(0,1.33)]);k.data.materials.append(MT);k.location=(x,y,0)
    for z in (1.235,1.275,1.315):
        bpy.ops.mesh.primitive_torus_add(major_radius=.449,minor_radius=.007,major_segments=96,minor_segments=8,location=(x,y,z));o=bpy.context.object;o.data.materials.append(MT);[setattr(p,'use_smooth',True) for p in o.data.polygons]
# fotoğrafçı kartı: kavanozun arkasında, yalnız camın içinden görünür
KR=bpy.data.materials.new('kart');KR.use_nodes=True;N=KR.node_tree;N.nodes.remove(N.nodes['Principled BSDF']);em=N.nodes.new('ShaderNodeEmission');g=N.nodes.new('ShaderNodeTexCoord');sp=N.nodes.new('ShaderNodeSeparateXYZ');mr=N.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=0;mr.inputs[2].default_value=1;mr.inputs[3].default_value=.30;mr.inputs[4].default_value=1.35;N.links.new(g.outputs['Generated'],sp.inputs[0]);N.links.new(sp.outputs['X'],mr.inputs[0]);N.links.new(mr.outputs[0],em.inputs[1]);em.inputs[0].default_value=(1,.95,.86,1);N.links.new(em.outputs[0],N.nodes['Material Output'].inputs['Surface'])
for i in range(3):
    x=(i-1)*ara;me=bpy.data.meshes.new('kr');me.from_pydata([(-.50,0,.05),(.50,0,.05),(.50,0,1.09),(-.50,0,1.09)],[],[(0,1,2,3)]);o=bpy.data.objects.new('kr',me);o.location=(x*1.08,.72,0);C.objects.link(o);me.materials.append(KR);o.visible_camera=False;o.visible_diffuse=False;o.visible_shadow=False;o.visible_glossy=False
# zemin + duvar tek parça
Z=bpy.data.materials.new('z');Z.use_nodes=True;N=Z.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.27,.45,.50,1);b.inputs['Roughness'].default_value=.62
V=[];F=[];pr=[(-9,0),(2.6,0)]+[(2.6+1.6*math.sin(a*math.pi/40),1.6-1.6*math.cos(a*math.pi/40)) for a in range(1,21)]+[(4.2,9)]
for y,z in pr:V+=[(-14,y,z),(14,y,z)]
for j in range(len(pr)-1):F.append((2*j,2*j+1,2*j+3,2*j+2))
me=bpy.data.meshes.new('z');me.from_pydata(V,[],F);[setattr(p,'use_smooth',True) for p in me.polygons];o=bpy.data.objects.new('z',me);C.objects.link(o);o.data.materials.append(Z)
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];bg.inputs[0].default_value=(.80,.90,.95,1);bg.inputs[1].default_value=.55
def isik(p,h,e,s,c,s2=None):
    l=bpy.data.lights.new('l','AREA');l.size=s;l.energy=e;l.color=c
    if s2:l.shape='RECTANGLE';l.size_y=s2
    o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=(Vector(p)-Vector(h)).to_track_quat('Z','Y').to_euler();C.objects.link(o);return o
isik((4.6,3.0,3.6),(0,0,.4),470,.75,(1,.93,.82));isik((-4,-3.6,3.4),(0,0,.6),80,2.2,(.86,.94,1),3)
isik((3.2,-4.2,2.2),(0,0,.7),45,.9,(1,.98,.95),2.4)
c=bpy.data.cameras.new('c');c.lens=62 if not dar else 66;o=bpy.data.objects.new('c',c);C.objects.link(o);S.camera=o
o.location=(0,-9.2 if not dar else -8.9,2.35);o.rotation_euler=(Vector((0,0,.86 if not dar else .66))-o.location).to_track_quat('-Z','Y').to_euler()
r=S.render;r.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=18;S.cycles.transmission_bounces=16;S.cycles.transparent_max_bounces=16;S.cycles.volume_bounces=1;S.cycles.sample_clamp_indirect=6;r.resolution_x=PX;r.resolution_y=int(PX*(.47 if not dar else .60));S.view_settings.view_transform='Khronos PBR Neutral';S.view_settings.exposure=-.35;r.image_settings.file_format='PNG';r.filepath=K+f'kavanoz-{AD}.png';bpy.ops.render.render(write_still=True)
