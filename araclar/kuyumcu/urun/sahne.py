# ortak Blender sahnesi: yüzük geometrisi + stüdyo. Eksenler three.js ile aynı (Y yukarı, kamera -Z'ye bakar)
import bpy,json,math,numpy as np
from mathutils import Matrix,Vector,Euler
import os
H=os.environ.get('CIKTI',os.path.join(os.path.dirname(os.path.abspath(__file__)),'cikti'))+'/';os.makedirs(H,exist_ok=True)
def temiz():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def orgu(ad,P,I,N=None,mat=None,duz=False):
    P=np.array(P,dtype=np.float32).reshape(-1,3);I=np.arange(len(P)).reshape(-1,3) if I is None else np.array(I).reshape(-1,3)
    # yinelenen noktaları birleştir
    K,ix=np.unique(np.round(P,5),axis=0,return_inverse=True);ix=ix.reshape(-1);F=ix[I];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
    m=bpy.data.meshes.new(ad);m.from_pydata(K.tolist(),[],F.tolist());m.update();o=bpy.data.objects.new(ad,m);bpy.context.scene.collection.objects.link(o)
    if not duz: m.shade_smooth()
    if mat:m.materials.append(mat)
    return o
def altin(renk=(1.0,.70,.32),puruz=.09,ad='altin'):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;b=n.get('Principled BSDF')
    b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=puruz;return m
def pirlanta(ad='pirlanta',guc=1):
    m=bpy.data.materials.new(ad);m.use_nodes=True;t=m.node_tree;n=t.nodes;n.clear();o=n.new('ShaderNodeOutputMaterial');ek=None
    for c,i in (((1,0,0,1),2.38),((0,1,0,1),2.42),((0,0,1,1),2.47)):
        g=n.new('ShaderNodeBsdfGlass');g.inputs['Color'].default_value=c;g.inputs['Roughness'].default_value=0;g.inputs['IOR'].default_value=i
        if ek is None:ek=g
        else:
            a=n.new('ShaderNodeAddShader');t.links.new(ek.outputs[0],a.inputs[0]);t.links.new(g.outputs[0],a.inputs[1]);ek=a
    t.links.new(ek.outputs[0],o.inputs['Surface']);return m
def kutu(w,h,x,y,z,renk,guc,yum=.45):
    """kenarı yumuşayan ışık kutusu; kamerada görünmez"""
    m=bpy.data.meshes.new('kutu');m.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]);u=m.uv_layers.new();
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):u.data[i].uv=c
    o=bpy.data.objects.new('kutu',m);bpy.context.scene.collection.objects.link(o);p=Vector((x,y,z));o.matrix_world=Matrix.Translation(p)@(-p).to_track_quat('Z','Y').to_matrix().to_4x4();o.visible_camera=False
    a=bpy.data.materials.new('kutu');a.use_nodes=True;t=a.node_tree;n=t.nodes;n.clear();out=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');e.inputs['Color'].default_value=(*renk,1)
    tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['UV'],sp.inputs[0]);son=None
    for k in ('X','Y'):
        a1=n.new('ShaderNodeMath');a1.operation='PINGPONG';a1.inputs[1].default_value=.5;t.links.new(sp.outputs[k],a1.inputs[0])
        mr=n.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';mr.inputs['From Max'].default_value=yum/2;t.links.new(a1.outputs[0],mr.inputs[0])
        if son is None:son=mr
        else:
            c=n.new('ShaderNodeMath');c.operation='MULTIPLY';t.links.new(son.outputs[0],c.inputs[0]);t.links.new(mr.outputs[0],c.inputs[1]);son=c
    g=n.new('ShaderNodeMath');g.operation='MULTIPLY';g.inputs[1].default_value=guc;t.links.new(son.outputs[0],g.inputs[0]);t.links.new(g.outputs[0],e.inputs['Strength']);t.links.new(e.outputs[0],out.inputs['Surface']);m.materials.append(a);return o
def studyo():
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');b.inputs['Color'].default_value=(.030,.026,.022,1);b.inputs['Strength'].default_value=1
    kutu(20,11,0,13,2,(1,.985,.96),4.2,.5);kutu(5.5,17,-12,1.5,4,(1,.97,.92),3.0,.6);kutu(3.2,16,12.5,2,-1,(.97,.98,1),2.9,.6);kutu(1.1,15,9,1,9.5,(1,.97,.92),2.4,.7)
    kutu(13,5,1,5.5,13,(1,.95,.87),1.5,.8);kutu(13,6,-4,-2,-13,(1,.84,.62),1.5,.8);kutu(16,6,0,-12,4,(1,.84,.64),1.15,.9)
def yuzuk(metal=None):
    g=json.load(open(H+'geo.json'));mt=metal or altin();pm=pirlanta();k=bpy.data.objects.new('kok',None);bpy.context.scene.collection.objects.link(k);O={}
    for a in ('band','head','beads'):O[a]=orgu(a,g[a]['P'],g[a]['I'],mat=mt)
    for a in ('dia','pave'):O[a]=orgu(a,g[a]['P'],g[a]['I'],mat=pm,duz=True)
    for o in O.values():o.parent=k
    return k,O
def durus(k,rx,rz,f,r,sz,CH):
    """sayfadaki rig/spin/focus zinciri (sz: yüzüğün ekrandaki boyu, CH: ekran boyu)"""
    VIS=2*12*math.tan(math.radians(13));s=sz/CH*VIS/2.36
    k.matrix_world=Euler((rx,0,rz),'XYZ').to_matrix().to_4x4()@Matrix.Rotation(0,4,'X')
    R=Matrix.Rotation(rx,4,'X')@Matrix.Rotation(0,4,'Y')@Matrix.Rotation(rz,4,'Z')
    k.matrix_world=Matrix.Scale(s,4)@R@Matrix.Rotation(r,4,'Y')@Matrix.Translation((0,-(.25+f*1.25),0))
def kamera(W,cx,cy,CH):
    c=bpy.data.cameras.new('k');c.sensor_fit='VERTICAL';c.angle=math.radians(26);o=bpy.data.objects.new('k',c);o.location=(0,0,12);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o
    c.shift_x=(CH/2-cx)/CH;c.shift_y=-(CH/2-cy)/CH;return o
def ayar(W,spp,den=True,seffaf=True):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.use_denoising=den
    if den:c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=14;c.transmission_bounces=12;c.glossy_bounces=6;c.diffuse_bounces=2;c.caustics_refractive=True;c.caustics_reflective=True;c.sample_clamp_indirect=12
    s.render.film_transparent=seffaf;c.film_transparent_glass=False;s.render.resolution_x=s.render.resolution_y=W;s.render.threads_mode='AUTO';s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if seffaf else 'RGB'
