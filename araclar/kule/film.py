"""python film.py cikti W H ornek kareler [taslak]  ; kareler: 0,10,20 ya da 0-99"""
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
def fon():
    im=bpy.data.images.load('/tmp/ey/kule/fon.jpg');m=bpy.data.materials.new('fon');m.use_nodes=True;t=m.node_tree;t.nodes.clear();i=t.nodes.new('ShaderNodeTexImage');i.image=im;i.extension='MIRROR';em=t.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=1.5;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(i.outputs[0],em.inputs[0]);t.links.new(em.outputs[0],o.inputs[0])
    # tamamı kameraya bakan yay: merkez kule, yarıçap 900 m
    r=900;N=48;a0,a1=math.radians(90-62),math.radians(90+62);hh=(a1-a0)*r*im.size[1]/im.size[0];uf=.47;V=[];F=[];U=[]
    for j in range(N+1):
        a=a1+(a0-a1)*j/N;x,y=5.6+r*math.cos(a),r*math.sin(a);V+=[(x,y,8-hh*(1.6-uf)),(x,y,8+hh*(.7+uf))];U+=[(j/N,-.6),(j/N,1.7)]
    F=[(2*j,2*j+2,2*j+3,2*j+1) for j in range(N)];o=kule.mesh('fon',V,F,m,False);uv=o.data.uv_layers.new()
    for l in o.data.loops:uv.data[l.index].uv=U[l.vertex_index]
    o.visible_diffuse=False;o.visible_shadow=False
fon()
# --- kamera yolu: düğümler (konum, hedef, odak) ; logaritmik yaklaşma
if M:D=[(0,(-34,-150,14),(5.4,6,21),80),(12,(-20,-76,9),(5.2,4,7.5),60),(28,(-2.5,-21,4.2),(3.7,2,1.6),37),(46,(3.4,-5.6,1.95),(3.5,4,1.45),29),(58,(3.8,-1.1,1.68),(3.4,5,1.2),27),(66,(4.4,.75,1.62),(2.7,5,1.05),26),(74,(5.4,.85,1.62),(2.2,4.4,.8),26)]
else:D=[(0,(-58,-128,16),(-9,4,3.5),36),(12,(-30,-64,9),(1.0,4,2),34),(28,(-4,-20,3.8),(3.6,2,1.5),30),(46,(3.2,-5.6,1.95),(3.6,4,1.45),25),(58,(3.8,-1.1,1.68),(3.4,5,1.3),21.5),(66,(4.4,.7,1.62),(2.6,5,1.15),19.5),(74,(5.45,.75,1.62),(1.8,4.6,.9),19)]
def ara(f):
    # yaklaşma: konum hedef noktaya uzaklık logaritmasıyla, Catmull-Rom
    i=max(j for j in range(len(D)) if D[j][0]<=f) if f<D[-1][0] else len(D)-2;g=lambda j:D[max(0,min(len(D)-1,j))]
    a,b=g(i),g(i+1);t=(f-a[0])/(b[0]-a[0])
    def hz(p0,p1,p2,p3,t0,t1,t2,t3,u):
        m1=(p2-p0)/(t2-t0)*(t2-t1) if t2!=t0 else (p2-p1);m2=(p3-p1)/(t3-t1)*(t2-t1) if t3!=t1 else (p2-p1)
        return (2*u**3-3*u*u+1)*p1+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*p2+(u**3-u*u)*m2
    A=[g(i-1),a,b,g(i+2)];T=[q[0] for q in A];K=Vector((3.3,0,1.5));L=lambda q:math.log(max(.6,(Vector(q[1])-K).length))
    l=hz(*[L(q) for q in A],*T,t);yon=Vector([hz(*[((Vector(q[1])-K).normalized())[c] for q in A],*T,t) for c in range(3)]).normalized()
    P1=K+yon*math.exp(l);P2=Vector([hz(*[q[1][c] for q in A],*T,t) for c in range(3)]);u=max(0,min(1,(f-44)/12));u=u*u*(3-2*u);P=P1*(1-u)+P2*u
    return P,Vector([hz(*[q[2][c] for q in A],*T,t) for c in range(3)]),hz(*[q[3] for q in A],*T,t)
k=bpy.data.cameras.new('k');k.clip_end=3000;k.clip_start=.05;k.sensor_fit='HORIZONTAL';ko=bpy.data.objects.new('k',k);S.collection.objects.link(ko);S.camera=ko
L=[]
for p in KR.split(','):
    if '-' in p:a,b=p.split('-');L+=range(int(a),int(b)+1)
    else:L.append(float(p) if '.' in p else int(p))
for f in L:
    if os.path.exists(f'{O}/{f:03}.png') and len(L)>4:continue
    P,T,l=ara(f);k.lens=l;ko.location=P;ko.rotation_euler=(T-P).to_track_quat('-Z','Y').to_euler();R.filepath=f'{O}/{f:03}.png';t=time.time();bpy.ops.render.render(write_still=True);print('kare',f,round(time.time()-t,1),flush=True)
