"""Durgun kareler: içeriden şehre bakış. python dur.py cikti W H ornek ad,ad"""
import bpy,sys,math,time,os,json;sys.path.insert(0,'/tmp/ey/kule')
from mathutils import Vector,Quaternion
O,W,H,SP,KR=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];M=H>W;os.makedirs(O,exist_ok=True)
t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);import kule;G=kule.kur();print('kurulum',round(time.time()-t0,1),len(bpy.data.objects))
S=bpy.context.scene;R=S.render;R.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=SP;C.use_adaptive_sampling=True;C.adaptive_threshold=.02;C.use_denoising=True;C.max_bounces=7;C.transparent_max_bounces=24;C.sample_clamp_indirect=4;C.caustics_reflective=C.caustics_refractive=False
R.threads_mode='FIXED';R.threads=4;R.use_persistent_data=True;R.resolution_x=W;R.resolution_y=H;R.image_settings.file_format='PNG';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35
# gök: alacakaranlık geçişi (ışık ve yansıma) + uzakta gerçek şehir fotoğrafı
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree;bg=n.nodes['Background'];tc=n.nodes.new('ShaderNodeTexCoord');sx=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(tc.outputs['Generated'],sx.inputs[0]);mr=n.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-.25;mr.inputs['From Max'].default_value=.8;n.links.new(sx.outputs[2],mr.inputs['Value']);cr=n.nodes.new('ShaderNodeValToRGB');n.links.new(mr.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements
e[0].position=0;e[0].color=(.010,.012,.020,1);e[1].position=1;e[1].color=(.030,.070,.19,1)
for p,c in ((.20,(.035,.035,.05,1)),(.245,(.62,.30,.14,1)),(.32,(.36,.27,.27,1)),(.46,(.13,.19,.32,1)),(.68,(.06,.12,.27,1))):q=e.new(p);q.color=c
n.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=1.5
def fon(yon=1):
    im=bpy.data.images.load('/tmp/ey/kule/fon.jpg');m=bpy.data.materials.new('fon');m.use_nodes=True;t=m.node_tree;t.nodes.clear();i=t.nodes.new('ShaderNodeTexImage');i.image=im;i.extension='MIRROR';em=t.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=1.5;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(i.outputs[0],em.inputs[0]);t.links.new(em.outputs[0],o.inputs[0])
    # tamamı kameraya bakan yay: merkez kule, yarıçap 900 m
    r=900;N=48;a0,a1=math.radians(90-62),math.radians(90+62);hh=(a1-a0)*r*im.size[1]/im.size[0];uf=.47;V=[];F=[];U=[]
    for j in range(-30,N+31):
        a=a1+(a0-a1)*j/N;x,y=5.6+r*math.cos(a),yon*r*math.sin(a);V+=[(x,y,8-hh*(1.6-uf)),(x,y,8+hh*(.7+uf))];U+=[(j/N,-.6),(j/N,1.7)]
    F=[(2*j,2*j+2,2*j+3,2*j+1) for j in range(N+60)];o=kule.mesh('fon',V,F,m,False);uv=o.data.uv_layers.new()
    for l in o.data.loops:uv.data[l.index].uv=U[l.vertex_index]
    o.visible_diffuse=False;o.visible_shadow=False
fon(-1)
KM={'salon':((1.0,5.35,1.45),(4.9,-1.0,1.15),20),'balkon':((.6,-.75,1.6),(9.0,-4.2,1.05),21),'masa':((5.9,5.2,1.35),(1.2,1.0,.85),22),'yatak':((7.0,4.3,1.5),(10.4,-.6,.9),19),'koltuk':((4.6,5.0,1.3),(1.2,-1.5,1.0),24)}
k=bpy.data.cameras.new('k');k.clip_end=3000;k.clip_start=.05;k.sensor_fit='HORIZONTAL';ko=bpy.data.objects.new('k',k);S.collection.objects.link(ko);S.camera=ko
for a in KR.split(','):
    P,T,l=KM[a];P=Vector(P);T=Vector(T);k.lens=l*(1 if not M else 1.0);ko.location=P;ko.rotation_euler=(T-P).to_track_quat('-Z','Y').to_euler();R.filepath=f'{O}/{a}.png';t=time.time();bpy.ops.render.render(write_still=True);print('kare',a,round(time.time()-t,1),flush=True)
