"""Pergel kareli kâğıda daire çizer; kamera yakından tepeye çıkar. python pergel.py cikti W H ornek kareler   (0..71; 1 birim = 1 cm)"""
import bpy,sys,math,time,os
from mathutils import Vector,Matrix
O,W,H,SP,KR=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];M=H>W;os.makedirs(O,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;R=S.render;C=S.cycles;R.engine='CYCLES';C.device='CPU'
LK=S.collection.objects.link;RD=4.2;BOY=11.6     # daire yarıçapı, bacak boyu
def mat(ad,c,r=.4,met=0,**k):
    m=bpy.data.materials.new(ad);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=met
    for a,v in k.items():p.inputs[a.replace('_',' ')].default_value=v
    return m
krom=mat('krom',(.78,.79,.81),.16,1);saten=mat('saten',(.44,.46,.50),.27,1);pirinc=mat('pirinc',(.80,.56,.25),.24,1);mavi=mat('mavi',(.012,.05,.26),.28,0,Coat_Weight=.6,Coat_Roughness=.08);uc=mat('uc',(.03,.03,.035),.45);tahta=mat('tahta',(.62,.40,.20),.6)
def torna(P,m,n=48,ad='t'):
    """profil [(yarıçap,z)] → dönel gövde"""
    V=[];F=[]
    for r,z in P:V+=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n)]
    for j in range(len(P)-1):F+=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for i in range(n)]
    F+=[tuple(reversed(range(n))),tuple(range((len(P)-1)*n,len(P)*n))]
    me=bpy.data.meshes.new(ad);me.from_pydata(V,[],F);me.update();me.materials.append(m);o=bpy.data.objects.new(ad,me);LK(o)
    for f in me.polygons:f.use_smooth=True
    e=o.modifiers.new('k','EDGE_SPLIT');e.split_angle=math.radians(38);return o
def kutu(x,y,z,m,r=.08):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(x,y,z);bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=r;b.segments=4
    for f in o.data.polygons:f.use_smooth=True
    return o
def bag(o,p,loc=(0,0,0),rot=(0,0,0)):
    o.parent=p;o.location=loc;o.rotation_euler=rot;return o
bos=lambda ad:(lambda o:(LK(o),o)[1])(bpy.data.objects.new(ad,None))
kok=bos('kok');ust=bos('ust');ust.parent=kok     # kok: iğnenin battığı nokta (z ekseninde döner)
yar=math.asin(RD/2/BOY);tz=BOY*math.cos(yar);ust.location=(RD/2,0,tz)
# baş: tırtıllı sap ve menteşe
bag(torna([(.0,0),(.30,0),(.34,.05),(.34,.22),(.24,.32),(.20,.42)],krom),ust,(0,0,.52))
sp=torna([(.21,0),(.25,.05),(.25,1.55),(.22,1.62),(.0,1.64)],saten,72);bag(sp,ust,(0,0,.94))
for i in range(13):bag(torna([(.262,0),(.285,.02),(.285,.05),(.262,.07)],krom,60),ust,(0,0,1.05+i*.105))
gov=kutu(1.25,.62,1.0,krom,.16);bag(gov,ust,(0,0,.12))
for s in(-1,1):
    bag(torna([(.0,0),(.24,0),(.27,.03),(.27,.07),(.20,.10),(.0,.10)],pirinc),ust,(0,-.31,.12) if s<0 else (0,.31,.12),(math.pi/2 if s<0 else -math.pi/2,0,0))
def bacak(s):
    b=bos('b%d'%s);b.parent=ust;b.rotation_euler=(0,-s*yar,0)
    L=kutu(.50,.34,6.6,krom,.12);bag(L,b,(0,0,-3.35))
    bag(kutu(.26,.36,4.6,mavi,.05),b,(0,0,-3.5))
    bag(torna([(.0,0),(.17,0),(.19,.04),(.19,.10),(.0,.12)],pirinc),b,(0,-.17,-6.1),(math.pi/2,0,0))
    return b
bi,bk=bacak(-1),bacak(1)
# iğne bacağı
bag(torna([(.0,0),(.018,.02),(.055,.55),(.055,1.1)],krom,24),bi,(0,0,-BOY));bag(torna([(.10,0),(.17,.12),(.19,.5),(.19,2.6),(.24,2.7),(.24,3.5),(.20,3.55),(.20,4.6)],saten),bi,(0,0,-BOY+1.0));bag(torna([(.0,0),(.13,0),(.15,.03),(.15,.30),(.0,.32)],pirinc),bi,(0,-.18,-BOY+3.1),(math.pi/2,0,0))
# uç bacağı
bag(torna([(.0,0),(.02,.01),(.10,.34),(.10,1.0)],uc,32),bk,(0,0,-BOY));bag(torna([(.12,0),(.19,.14),(.21,.5),(.21,2.7),(.25,2.8),(.25,3.7),(.20,3.75),(.20,4.8)],saten),bk,(0,0,-BOY+.8));bag(torna([(.0,0),(.13,0),(.15,.03),(.15,.32),(.0,.34)],pirinc),bk,(0,-.2,-BOY+2.9),(math.pi/2,0,0))
# ayar mili ve tekeri
z=-3.9;g=2*3.9*math.tan(yar);bag(torna([(.0,0),(.075,0),(.075,g+1.4),(.0,g+1.4)],krom,24),ust,(-(g+1.4)/2,0,z),(0,math.pi/2,0));tk=torna([(.10,0),(.52,0),(.56,.04),(.56,.26),(.52,.30),(.10,.30)],pirinc,90);bag(tk,ust,(-.15,0,z),(0,math.pi/2,0))
for i in range(60):
    a=2*math.pi*i/60;q=kutu(.022,.03,.25,pirinc,.004);bag(q,tk,(.565*math.cos(a),.565*math.sin(a),.15),(0,0,a))
# kâğıt: 5 mm kareler, mavi mürekkep; çizilen yay kurşun/kırmızı
Y0,RR=17.,20.;PR=[(-70,0,-70)]+[(Y0*q/6,0,Y0*q/6) for q in range(-12,7)]+[(Y0+RR*math.sin(t),RR-RR*math.cos(t),Y0+RR*t) for t in [math.pi/2*q/30 for q in range(1,31)]]+[(Y0+RR,RR+60,Y0+RR*math.pi/2+60)]
V=[(x,y,z) for y,z,_ in PR for x in(-90,90)];F=[(2*q,2*q+1,2*q+3,2*q+2) for q in range(len(PR)-1)];me=bpy.data.meshes.new('kg');me.from_pydata(V,[],F);uv=me.uv_layers.new()
for l in me.loops:uv.data[l.index].uv=(V[l.vertex_index][0],PR[l.vertex_index//2][2])
for f in me.polygons:f.use_smooth=True
k=bpy.data.objects.new('kagit',me);LK(k)
km=bpy.data.materials.new('kagit');km.use_nodes=True;n=km.node_tree;p=n.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.86;L=n.links.new;N=n.nodes.new
def mt(op,a,b=None,c=None):
    q=N('ShaderNodeMath');q.operation=op
    for i,v in enumerate((a,b,c)):
        if v is None:continue
        if isinstance(v,(int,float)):q.inputs[i].default_value=v
        else:L(v,q.inputs[i])
    return q.outputs[0]
tc=N('ShaderNodeTexCoord');sx=N('ShaderNodeSeparateXYZ');L(tc.outputs['UV'],sx.inputs[0]);X,Y=sx.outputs[0],sx.outputs[1]
def cizgi(v,w):
    d=mt('PINGPONG',v,.25);return mt('SMOOTH_MIN',1.0,mt('MAXIMUM',0.0,mt('DIVIDE',mt('SUBTRACT',w,d),.006)),.0)
gr=N('ShaderNodeTexNoise');gr.inputs['Scale'].default_value=26;gr.inputs['Detail'].default_value=6;L(tc.outputs['UV'],gr.inputs['Vector'])
gz=mt('MAXIMUM',cizgi(X,.012),cizgi(Y,.012));gz=mt('MULTIPLY',mt('MINIMUM',gz,1.0),.85)
r_=mt('SQRT',mt('ADD',mt('MULTIPLY',X,X),mt('MULTIPLY',Y,Y)));ac=mt('ARCTAN2',Y,X);ac=mt('MODULO',mt('ADD',ac,2*math.pi+math.radians(90)),2*math.pi)
SONA=N('ShaderNodeValue');SONA.outputs[0].default_value=0
ince=N('ShaderNodeTexNoise');ince.inputs['Scale'].default_value=70;ince.inputs['Detail'].default_value=3;L(tc.outputs['UV'],ince.inputs['Vector'])
en=mt('ADD',.050,mt('MULTIPLY',gr.outputs[0],.028));ci=mt('SUBTRACT',en,mt('ABSOLUTE',mt('SUBTRACT',r_,RD)));ci=mt('MINIMUM',1.0,mt('MAXIMUM',0.0,mt('DIVIDE',ci,.016)))
ci=mt('MULTIPLY',ci,mt('LESS_THAN',ac,SONA.outputs[0]));ci=mt('MULTIPLY',ci,mt('MINIMUM',1.0,mt('ADD',.35,mt('MULTIPLY',ince.outputs[0],1.25))))
nk=mt('LESS_THAN',r_,.045)
m1=N('ShaderNodeMix');m1.data_type='RGBA';m1.inputs[6].default_value=(.80,.82,.83,1);m1.inputs[7].default_value=(.13,.33,.72,1);L(gz,m1.inputs[0])
m2=N('ShaderNodeMix');m2.data_type='RGBA';m2.inputs[7].default_value=(.66,.004,.012,1);L(m1.outputs[2],m2.inputs[6]);L(ci,m2.inputs[0])
m3=N('ShaderNodeMix');m3.data_type='RGBA';m3.inputs[7].default_value=(.05,.05,.06,1);L(m2.outputs[2],m3.inputs[6]);L(nk,m3.inputs[0]);L(m3.outputs[2],p.inputs['Base Color'])
bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.10;bp.inputs['Distance'].default_value=.02;L(gr.outputs[0],bp.inputs['Height']);L(bp.outputs[0],p.inputs['Normal']);k.data.materials.append(km)
# yanındaki eşya: silgi ve kalem (yakın kadrajda bulanık)
sl=kutu(4.2,1.9,1.15,mat('silgi',(.88,.88,.86),.6),.16);sl.location=(-7.4,9.0,.58);sl.rotation_euler=(0,0,.5);sk=kutu(2.7,1.96,1.21,mavi,.05);sk.location=(-6.75,9.35,.61);sk.rotation_euler=(0,0,.5)
kl=torna([(.0,0),(.02,.02),(.10,.45)],uc,6);kt=torna([(.10,.45),(.37,1.7)],tahta,6);kg=torna([(.37,1.7),(.37,15.2)],mat('kalem',(.80,.46,.02),.3,0,Coat_Weight=.5),6);kh=torna([(.38,15.2),(.40,15.3),(.40,16.2),(.36,16.3)],pirinc,48);ks=torna([(.35,16.3),(.36,17.2),(.30,17.4),(.0,17.42)],mat('uclu',(.72,.18,.18),.7),32)
kb=bos('kalem');[bag(o,kb) for o in(kl,kt,kg,kh,ks)];kb.rotation_euler=(math.pi/2,0,-.62 if M else .30);kb.location=(14.6,16.0,.34) if M else (4.4,22.0,.34)
# ışık: soldan pencere, üstten yumuşak
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.62,.72,.90,1);bg.inputs[1].default_value=.30
def alan(loc,hed,b,h,e,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=b;l.size_y=h;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);LK(o);o.location=loc;o.rotation_euler=(Vector(hed)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
alan((-26,20,26),(0,0,0),12,18,30000,(1,.92,.80));alan((20,-6,30),(0,0,4),22,10,6500,(.80,.89,1));alan((-6,-30,14),(0,0,6),24,8,3600,(1,.97,.94))
kara=bpy.data.materials.new('kara');kara.use_nodes=True;kn=kara.node_tree;kn.nodes.clear();ke=kn.nodes.new('ShaderNodeEmission');ke.inputs[0].default_value=(.012,.02,.05,1);kn.links.new(ke.outputs[0],kn.nodes.new('ShaderNodeOutputMaterial').inputs[0])
for x,y,b,ac in((-15,-9,5,.9),(13,-15,4,-.7),(15,6,5,-1.8)):      # yalnız metalin yansımasında görünen koyu levhalar
    bpy.ops.mesh.primitive_plane_add(size=1);q=bpy.context.object;q.scale=(b,40,1);q.rotation_euler=(math.pi/2,0,ac);q.location=(x,y,12);q.data.materials.append(kara);q.visible_camera=q.visible_diffuse=q.visible_shadow=q.visible_transmission=False
C.samples=SP;C.use_adaptive_sampling=True;C.adaptive_threshold=.02;C.use_denoising=True;C.max_bounces=6;C.sample_clamp_indirect=4;C.caustics_reflective=C.caustics_refractive=False
R.threads_mode='FIXED';R.threads=4;R.use_persistent_data=True;R.resolution_x=W;R.resolution_y=H;R.image_settings.file_format='PNG';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.02
cam=bpy.data.cameras.new('k');ko=bpy.data.objects.new('k',cam);LK(ko);S.camera=ko;cam.sensor_fit='HORIZONTAL';cam.dof.use_dof=True;cam.clip_end=500
# kamera: (kare, konum, hedef, odak uzaklığı mm, diyafram)
if M:D=[(0,(5.0,-19.5,6.6),(.3,0,4.6),40,2.2),(26,(8.0,-14,13),(.2,0,2.6),38,4),(54,(0,-2.6,18.6),(0,0,0),46,11),(71,(0,-.02,20.5),(0,0,0),50,16)]
else:D=[(0,(13.5,-34.8,9.6),(.8,0,7.3),40,2.2),(26,(12.0,-17,14),(.4,0,2.6),42,4),(54,(0,-4.6,34),(0,0,0),44,11),(71,(0,-.02,38),(0,0,0),50,16)]
cam.shift_x=0 if M else -.17;cam.shift_y=.16 if M else 0
def ara(f):
    i=max(j for j in range(len(D)-1) if D[j][0]<=f);g=lambda j:D[max(0,min(len(D)-1,j))];A=[g(i-1),D[i],D[i+1],g(i+2)];T=[q[0] for q in A];u=(f-T[1])/(T[2]-T[1])
    def hz(p0,p1,p2,p3):
        t0,t1,t2,t3=T;m1=(p2-p0)/(t2-t0)*(t2-t1);m2=(p3-p1)/(t3-t1)*(t2-t1) if i+2<len(D) else 0;m1=m1 if i else 0;return (2*u**3-3*u*u+1)*p1+(u**3-2*u*u+u)*m1+(-2*u**3+3*u*u)*p2+(u**3-u*u)*m2
    v=lambda s,c:hz(*[q[s][c] for q in A]);return Vector([v(1,c) for c in range(3)]),Vector([v(2,c) for c in range(3)]),hz(*[q[3] for q in A]),math.exp(hz(*[math.log(q[4]) for q in A]))
yum=lambda a,b,x:(lambda u:u*u*(3-2*u))(max(0,min(1,(x-a)/(b-a))))
for f in [int(x) for p in KR.split(',') for x in (range(int(p.split('-')[0]),int(p.split('-')[1])+1) if '-' in p else [p])]:
    if os.path.exists(f'{O}/{f:03}.png') and '-' in KR:continue
    c=40+320*yum(-14,54,f)      # çizilen yay (derece); başta 40° kadar çizilmiş
    c=max(40,min(360,40+(c-40-320*yum(-14,54,0))*320/(320-320*yum(-14,54,0))))
    a=math.radians(c-90);SONA.outputs[0].default_value=math.radians(c)+.002 if c<359.9 else 7
    kal=yum(54,68,f);kok.rotation_euler=(0,0,a);kok.location=(kal*30,kal*20,kal*22) if kal else (0,0,0);kok.rotation_euler=(0,kal*.5,a)
    P,T,l,ap=ara(f);cam.lens=l;ko.location=P;q=(T-P).to_track_quat('-Z','Y');ko.rotation_euler=q.to_euler()
    uz=Vector((RD*math.cos(a),RD*math.sin(a),.5));fw=(T-P).normalized();cam.dof.focus_distance=max(1,(uz-P).dot(fw)*(1-yum(20,50,f))+(T-P).length*yum(20,50,f));cam.dof.aperture_fstop=ap/10*1.0
    R.filepath=f'{O}/{f:03}.png';t=time.time();bpy.ops.render.render(write_still=True);print('kare',f,round(time.time()-t,1),flush=True)
