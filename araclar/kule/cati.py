"""Tavan erir, kamera yükselir, gün ağarır; son kare güneş maketiyle aynı yerden bakar. python cati.py cikti W H ornek kareler"""
import bpy,sys,math,time,os,json;sys.path.insert(0,'/tmp/ey/kule')
from mathutils import Vector
O,W,H,SP,KR=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];M=H>W;os.makedirs(O,exist_ok=True)
import kule
SON=102;HD=Vector((5.6,2.45,.3));eg=math.radians(33);DS=24.5;KS=HD+Vector((0,-math.sin(eg)*DS,math.cos(eg)*DS))
# son kare: maket görüntüsü (5:4, odak 62) film karesinin neresinde? (sx,sy: maket genişliği / kare genişliği ve merkez kayması)
ORAN=json.load(open('/tmp/ey/kule/son.json'))['m' if M else 'd']
if M:D=[(74,(5.4,.85,1.62),(2.2,4.4,.8),26),(81,(5.4,.9,2.35),(3.6,3.6,.1),27),(87,(5.6,-.3,5.2),(5.0,3.0,.1),30),(95,(5.6,-5.6,13),(5.6,2.6,.2),44),(102,KS,HD,58*ORAN[0])]
else:D=[(74,(5.45,.75,1.62),(1.8,4.6,.9),19),(81,(5.5,.7,2.35),(3.2,3.8,.1),20),(87,(5.6,-.5,5.2),(4.8,3.2,.1),23),(95,(5.6,-5.6,13),(5.6,2.6,.2),34),(102,KS,HD,58*ORAN[0])]
def hz(p0,p1,p2,p3,t0,t1,t2,t3,u):
    m1=(p2-p0)/(t2-t0)*(t2-t1);m2=(p3-p1)/(t3-t1)*(t2-t1);return (2*u**3-3*u*u+1)*p1+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*p2+(u**3-u*u)*m2
def ara(f):
    i=max(j for j in range(len(D)-1) if D[j][0]<=f);g=lambda j:D[max(0,min(len(D)-1,j))];A=[g(i-1),D[i],D[i+1],g(i+2)];T=[q[0] for q in A];t=(f-T[1])/(T[2]-T[1])
    return Vector([hz(*[q[1][c] for q in A],*T,t) for c in range(3)]),Vector([hz(*[q[2][c] for q in A],*T,t) for c in range(3)]),hz(*[q[3] for q in A],*T,t)
yum=lambda a,b,x:(lambda u:u*u*(3-2*u))(max(0,min(1,(x-a)/(b-a))))
def gunes(dk,N=80,A=180):
    r=math.pi/180;d=23.44*r*math.sin(2*math.pi*(284+N)/365);B=2*math.pi*(N-81)/364;e=9.87*math.sin(2*B)-7.53*math.cos(B)-1.5*math.sin(B);h=((dk+e)/60-3+27.84/15-12)*15*r;f=37.85*r
    al=math.asin(math.sin(f)*math.sin(d)+math.cos(f)*math.cos(d)*math.cos(h));az=math.atan2(math.sin(h),math.cos(h)*math.sin(f)-math.tan(d)*math.cos(f))+math.pi;q=az-A*r
    return Vector((-math.sin(q)*math.cos(al),-math.cos(q)*math.cos(al),math.sin(al)))
L=[]
for p in KR.split(','):
    if '-' in p:a,b=p.split('-');L+=range(int(a),int(b)+1)
    else:L.append(int(p))
for f in L:
    if os.path.exists(f'{O}/{f:03}.png') and len(L)>4:continue
    t0=time.time();bpy.ops.wm.read_factory_settings(use_empty=True);import importlib;importlib.reload(kule)
    er=yum(78,86,f);kes=2.7-1.2*yum(84,95,f);gn=yum(78,97,f)
    G=kule.kur(False,kes,'hepsi' if er<1 else False);S=bpy.context.scene;R=S.render;R.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=SP;C.use_adaptive_sampling=True;C.adaptive_threshold=.02;C.use_denoising=True;C.max_bounces=7;C.transparent_max_bounces=24;C.sample_clamp_indirect=4;C.caustics_reflective=C.caustics_refractive=False
    R.threads_mode='FIXED';R.threads=4;R.resolution_x=W;R.resolution_y=H;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';R.film_transparent=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35+.25*gn
    for o in G['EK']:
        if o.type=='LIGHT':o.data.energy*=1-gn if er<1 else 0;continue
        for i,m in enumerate(o.data.materials):
            p=m.node_tree.nodes.get('Principled BSDF')
            if p:
                m=m.copy();o.data.materials[i]=m;m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=1-er
            else:
                m=m.copy();o.data.materials[i]=m;n=m.node_tree;out=[q for q in n.nodes if q.type=='OUTPUT_MATERIAL'][0];x=n.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=er;tr=n.nodes.new('ShaderNodeBsdfTransparent');n.links.new(out.inputs[0].links[0].from_socket,x.inputs[1]);n.links.new(tr.outputs[0],x.inputs[2]);n.links.new(x.outputs[0],out.inputs[0])
        if er>=1:o.hide_render=True
    # tavan yokken içerideki lambalar yerinde kalır, gün ağardıkça söner
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];a=(.10,.14,.26);b=(.80,.87,1.0);bg.inputs[0].default_value=(*[x*(1-gn)+y*gn for x,y in zip(a,b)],1);bg.inputs[1].default_value=.55+.35*gn
    s=bpy.data.lights.new('g','SUN');s.angle=.012;s.energy=4.6*yum(86,101,f);s.color=(1,.80,.60);so=bpy.data.objects.new('g',s);S.collection.objects.link(so);so.rotation_euler=gunes(540).to_track_quat('Z','Y').to_euler()
    P,T,l=ara(f);k=bpy.data.cameras.new('k');k.clip_start=.05;k.sensor_fit='HORIZONTAL';ko=bpy.data.objects.new('k',k);S.collection.objects.link(ko);S.camera=ko;k.lens=l;v=yum(87,102,f);k.shift_x=ORAN[1]*v;k.shift_y=ORAN[2]*v
    ko.location=P;ko.rotation_euler=(T-P).to_track_quat('-Z','Y').to_euler();R.filepath=f'{O}/{f:03}.png';t=time.time();bpy.ops.render.render(write_still=True);print('kare',f,round(t-t0,1),round(time.time()-t,1),flush=True)
