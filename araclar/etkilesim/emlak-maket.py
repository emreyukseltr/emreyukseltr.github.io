"""emlak.html güneş maketi: evi çizer, media/emlak/maket-*.webp ve kutu listesini üretir.
Kullanım: python emlak-maket.py <çıktı> <en> <örnek> [taslak]   (bpy 5.3)"""
import bpy,math,json,sys,os,random
from mathutils import Vector
O=os.path.abspath(sys.argv[1]);W=int(sys.argv[2]);SP=int(sys.argv[3]);TAS=len(sys.argv)>4
os.makedirs(O,exist_ok=True);random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;R=S.render
R.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=SP;C.use_adaptive_sampling=True;C.adaptive_threshold=.02;C.use_denoising=True;C.max_bounces=8
R.threads_mode='FIXED';R.threads=4;R.resolution_x=W;R.resolution_y=int(W*.8);R.image_settings.file_format='PNG';R.film_transparent=True;R.image_settings.color_mode='RGBA'
S.view_settings.view_transform='Standard'
KES=1.5;TAV=2.7   # duvar kesiği, tavan
KUT=[]            # gölge kutuları: x0,y0,z0,x1,y1,z1
UST=[]            # yalnız ışık hesabında duran üst duvarlar
def M(ad,c,rug=.55,met=0,trans=0,dok=None):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree;p=n.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=rug;p.inputs['Metallic'].default_value=met;p.inputs['Specular IOR Level'].default_value=.3
    if dok:
        tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');n.links.new(tc.outputs['Object'],mp.inputs['Vector'])
        if dok=='parke':
            b=n.nodes.new('ShaderNodeTexBrick');b.offset=.37;b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=1.5;b.inputs['Row Height'].default_value=.16;b.inputs['Mortar Size'].default_value=.0035;b.inputs['Color1'].default_value=(.50,.33,.19,1);b.inputs['Color2'].default_value=(.38,.235,.125,1);b.inputs['Mortar'].default_value=(.16,.1,.06,1);b.inputs['Bias'].default_value=-.1
            t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=3;t.inputs['Detail'].default_value=8;m2=n.nodes.new('ShaderNodeMapping');m2.inputs['Scale'].default_value=(.8,14,1);n.links.new(tc.outputs['Object'],m2.inputs['Vector']);n.links.new(m2.outputs['Vector'],t.inputs['Vector'])
            x=n.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='SOFT_LIGHT';x.inputs[0].default_value=.55;n.links.new(mp.outputs['Vector'],b.inputs['Vector']);n.links.new(b.outputs['Color'],x.inputs[6]);n.links.new(t.outputs['Fac'],x.inputs[7]);n.links.new(x.outputs[2],p.inputs['Base Color'])
        elif dok=='karo':
            b=n.nodes.new('ShaderNodeTexBrick');b.offset=0;b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=.6;b.inputs['Row Height'].default_value=.6;b.inputs['Mortar Size'].default_value=.006;b.inputs['Color1'].default_value=(*c,1);b.inputs['Color2'].default_value=(*[v*.94 for v in c],1);b.inputs['Mortar'].default_value=(*[v*.7 for v in c],1);n.links.new(mp.outputs['Vector'],b.inputs['Vector']);n.links.new(b.outputs['Color'],p.inputs['Base Color'])
        elif dok=='ahsap':
            t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=4;t.inputs['Detail'].default_value=7;mp.inputs['Scale'].default_value=(1,9,9);cr=n.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(*[v*.72 for v in c],1);cr.color_ramp.elements[1].color=(*[min(1,v*1.15) for v in c],1);cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.7;n.links.new(mp.outputs['Vector'],t.inputs['Vector']);n.links.new(t.outputs['Fac'],cr.inputs['Fac']);n.links.new(cr.outputs['Color'],p.inputs['Base Color'])
        elif dok=='kumas':
            t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=130;b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.35;b.inputs['Distance'].default_value=.004;n.links.new(tc.outputs['Object'],t.inputs['Vector']);n.links.new(t.outputs['Fac'],b.inputs['Height']);n.links.new(b.outputs['Normal'],p.inputs['Normal']);p.inputs['Sheen Weight'].default_value=.3
    return m
duv=M('duvar',(.80,.775,.73),.8);kap=M('kapak',(.055,.062,.058),.7);par=M('parke',(1,1,1),.42,dok='parke');kar=M('karo',(.62,.60,.56),.3,dok='karo');krb=M('karob',(.36,.40,.38),.3,dok='karo');dsk=M('dis',(.50,.47,.42),.7,dok='karo')
yes=M('yesil',(.035,.115,.085),.9,dok='kumas');krm=M('krem',(.72,.67,.58),.9,dok='kumas');byz=M('beyaz',(.82,.81,.78),.55);mes=M('mese',(.52,.35,.20),.5,dok='ahsap');cev=M('ceviz',(.20,.115,.065),.45,dok='ahsap');pir=M('pirinc',(.62,.42,.17),.3,1);siy=M('siyah',(.025,.027,.026),.4);hal=M('hali',(.62,.55,.45),.95,dok='kumas');hal2=M('hali2',(.30,.36,.34),.95,dok='kumas');toz=M('tozpembe',(.56,.30,.23),.9,dok='kumas');mav=M('mavi',(.13,.21,.29),.9,dok='kumas');yap=M('yaprak',(.05,.14,.045),.6);mrm=M('mermer',(.78,.77,.75),.2);dog=M('dograma',(.04,.045,.043),.4)
cam=bpy.data.materials.new('cam');cam.use_nodes=True;n=cam.node_tree;n.nodes.clear();o_=n.nodes.new('ShaderNodeOutputMaterial');a=n.nodes.new('ShaderNodeBsdfTransparent');a.inputs[0].default_value=(.93,.97,.96,1);g=n.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.05;x=n.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.07;n.links.new(a.outputs[0],x.inputs[1]);n.links.new(g.outputs[0],x.inputs[2]);n.links.new(x.outputs[0],o_.inputs[0])
def kutu(b,m,yuv=0,golge=0,ic=.02,bol=3):
    x0,y0,z0,x1,y1,z1=b;bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=True,rotation=False,scale=True);o.data.materials.append(m)
    if yuv:
        q=o.modifiers.new('b','BEVEL');q.width=min(yuv,(x1-x0)*.49,(y1-y0)*.49,(z1-z0)*.49);q.segments=bol
        for f in o.data.polygons:f.use_smooth=True
        o.modifiers.new('n','WEIGHTED_NORMAL')
    if golge:KUT.append([x0+ic,y0+ic,z0,x1-ic,y1-ic,z1-ic])
    return o
def yastik(x,y,z,w,d,h,m,rz=0,rx=0,g=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(w,d,h);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);q=o.modifiers.new('b','BEVEL');q.width=min(w,d,h)*.45;q.segments=2;s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=2;o.rotation_euler=(rx,0,rz);o.data.materials.append(m)
    for f in o.data.polygons:f.use_smooth=True
    if g:KUT.append([x-w/2+.04,y-d/2+.04,z-h/2,x+w/2-.04,y+d/2-.04,z+h/2-.04])
    return o
def sil(x,y,z0,z1,r,m,r2=None,g=0):
    bpy.ops.mesh.primitive_cone_add(vertices=40,radius1=r,radius2=r if r2 is None else r2,depth=z1-z0,location=(x,y,(z0+z1)/2));o=bpy.context.object;o.data.materials.append(m)
    for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
    if g:KUT.append([x-r*.8,y-r*.8,z0,x+r*.8,y+r*.8,z1-.01])
    return o
def bitki(x,y,h,r):
    sil(x,y,0,.3,.13,byz,.17)
    for i in range(34):
        a=i*2.4;t=.25+.75*random.random();bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=6,radius=1,location=(x+math.cos(a)*r*t*.8,y+math.sin(a)*r*t*.8,.35+(h-.35)*(1-t*.55)+random.uniform(-.1,.08)));o=bpy.context.object;o.scale=(.17,.055,.012);o.rotation_euler=(random.uniform(-.4,.4),random.uniform(-.2,.7),a);o.data.materials.append(yap)
        for f in o.data.polygons:f.use_smooth=True
    KUT.append([x-r*.55,y-r*.55,.35,x+r*.55,y+r*.55,h-.1])
# --- duvarlar: eksen boyunca, boşluk listesi (başı, sonu, alt, üst, tür)
T=.24;I=.12
def duvar(yon,sab,a,b,kal,bos=[],dis=False):
    ks=[];p=a
    for (u,v,al,us,tr) in sorted(bos):
        ks.append((p,u,0,TAV));
        if al>0:ks.append((u,v,0,al))
        ks.append((u,v,us,TAV));p=v
        if tr:pencere(yon,sab,u,v,al,us,kal)
    ks.append((p,b,0,TAV))
    for (u,v,z0,z1) in ks:
        if v-u<.005:continue
        B=[u,sab,z0,v,sab+kal,z1] if yon=='x' else [sab,u,z0,sab+kal,v,z1];KUT.append(B)
        if z0<KES:
            k=B[:];k[5]=min(z1,KES);kutu(k,duv)
            if z1>KES:kutu([k[0],k[1],KES,k[3],k[4],KES+.012],kap)
        if z1>KES:k=B[:];k[2]=max(z0,KES+.012);o=kutu(k,duv);o.visible_camera=False;UST.append(o)
def pencere(yon,sab,u,v,al,us,kal):
    c=sab+kal*.5;d=.03;f=.05;us=min(us,KES);n=max(1,round((v-u)/1.15));g=(v-u)/n
    def k(a0,a1,z0,z1,m,e=d):return kutu([a0,c-e,z0,a1,c+e,z1] if yon=='x' else [c-e,a0,z0,c+e,a1,z1],m)
    k(u,v,al,al+f,dog)
    for i in range(n+1):
        q=u+g*i;q0=max(u,q-f/2);q1=min(v,q+f/2);k(q0 if i else u,q1 if i<n else v,al,us+.012,dog);KUT.append([q0,c-d,al,q1,c+d,TAV] if yon=='x' else [c-d,q0,al,c+d,q1,TAV])
    k(u+f/2,v-f/2,al+f,us-.01,cam,.006)
    if al>.3:kutu([u-.04,sab-.05,al-.03,v+.04,sab+.02,al] if yon=='x' and sab<1 else ([u-.04,sab+kal-.02,al-.03,v+.04,sab+kal+.05,al] if yon=='x' else [0,0,-9,.01,.01,-8.9]),mrm)
X,Y=11.2,8.8
# ön cephe (y=0): salon balkon kapısı, yatak odası; arka cephe (y=Y): mutfak, banyo, çocuk
duvar('x',0,0,X,T,[(1.0,5.0,0,2.3,1),(7.5,10.2,.85,2.3,1)]);duvar('x',Y-T,0,X,T,[(.9,2.9,.95,2.3,1),(4.75,5.55,1.15,2.2,1),(7.7,10.0,.85,2.3,1)])
duvar('y',0,T,Y-T,T);duvar('y',X-T,T,Y-T,T)
duvar('y',6.3,T,4.5,I,[(3.35,4.25,0,2.1,0)]);duvar('x',4.5,3.9,X-T,I,[(4.55,5.75,0,2.4,0)])          # salon | yatak ; koridorun ön duvarı
duvar('x',5.75,T,X-T,I,[(2.6,3.5,0,2.1,0),(4.5,5.3,0,2.1,0),(7.2,8.1,0,2.1,0)])
duvar('y',3.75,5.75+I,Y-T,I);duvar('y',6.5,5.75+I,Y-T,I)
# zeminler
kutu([0,0,-.22,X,Y,-.02],kap);kutu([T/2,T/2,-.02,X-T/2,5.8,0],par);kutu([T/2,5.8,-.02,3.8,Y-T/2,0],kar);kutu([3.8,5.8,-.02,6.55,Y-T/2,0],krb);kutu([6.55,5.8,-.02,X-T/2,Y-T/2,0],par)
kutu([.4,-1.65,-.22,6.0,0,-.03],kap);kutu([.4,-1.65,-.03,6.0,T/2,-.004],dsk)
for q in ([.4,-1.65,0,6.0,-1.62,1.0],[.4,-1.65,0,.43,0,1.0],[5.97,-1.65,0,6.0,0,1.0]):kutu(q,cam)
for q in ([.4,-1.66,1.0,6.0,-1.61,1.04],[.39,-1.65,1.0,.44,0,1.04],[5.96,-1.65,1.0,6.01,0,1.04]):kutu(q,dog)
KUT.append([.4,-1.65,TAV,6.0,0,TAV+.2])     # üst balkon döşemesi
# süpürgelik hissi yok; mobilya
# salon
kutu([1.35,1.35,0,4.75,3.55,.018],hal,.008)
kutu([.55,1.15,.12,1.5,3.75,.42],yes,.07,1);kutu([.42,1.15,.12,.74,3.75,.82],yes,.09,1);kutu([.42,.98,.12,1.5,1.22,.62],yes,.08,1);kutu([.42,3.68,.12,1.5,3.92,.62],yes,.08,1)
for i in range(3):yastik(1.13,1.64+i*.81,.47,.8,.8,.2,yes)
yastik(.9,1.5,.72,.2,.46,.44,krm,.2);yastik(.95,3.35,.72,.2,.46,.44,pir if 0 else toz,-.25);yastik(.88,2.9,.7,.18,.42,.4,krm,.1)
sil(2.65,2.45,.36,.41,.52,mrm,g=1);sil(2.65,2.45,0,.36,.05,pir);sil(2.65,2.45,0,.02,.26,pir);sil(2.5,2.6,.41,.55,.05,krm,.035);kutu([2.72,2.25,.41,2.98,2.44,.44],yes,.004);kutu([2.74,2.27,.44,2.96,2.42,.465],byz,.004)
kutu([3.75,1.55,.13,4.5,2.35,.4],krm,.1,1);kutu([4.35,1.5,.13,4.62,2.4,.78],krm,.11,1);yastik(4.08,1.95,.46,.6,.66,.16,krm)
kutu([5.88,1.1,.18,6.28,3.1,.5],mes,.012,1);kutu([6.24,1.35,.72,6.29,2.85,1.48],siy,.008)
bitki(.72,.72,1.35,.5);bitki(5.75,.7,1.05,.42)
# yemek köşesi
kutu([2.0,4.3,.71,3.6,5.2,.75],mes,.02,1);[kutu([a,b,0,a+.06,b+.06,.71],mes,.01) for a in (2.08,3.46) for b in (4.38,5.06)]
for a in (2.4,3.2):
    for b,s in ((4.12,-1),(5.38,1)):kutu([a-.22,b-.2,.42,a+.22,b+.2,.47],krm,.03,1);kutu([a-.22,b+s*.2-.025,.42,a+.22,b+s*.2+.025,.85],mes,.02,1);[kutu([a+c-.015,b+d-.015,0,a+c+.015,b+d+.015,.42],mes) for c in(-.19,.19) for d in(-.17,.17)]
sil(2.8,4.75,.75,.95,.07,yes,.045);sil(2.4,4.55,.75,.765,.13,byz);sil(3.2,4.55,.75,.765,.13,byz);sil(2.4,4.95,.75,.765,.13,byz);sil(3.2,4.95,.75,.765,.13,byz)
# yatak odası
kutu([7.0,.9,0,10.4,3.6,.018],hal2,.008)
kutu([8.9,1.15,.14,10.9,2.95,.36],mes,.03,1);kutu([10.82,1.0,.14,10.94,3.1,1.12],mav,.05,1);yastik(9.88,2.05,.46,2.0,1.74,.24,byz,g=1);yastik(9.35,2.05,.56,1.35,1.86,.14,krm);yastik(8.98,2.05,.6,.5,1.88,.12,mav)
yastik(10.52,1.62,.66,.36,.66,.2,byz,0,0);yastik(10.52,2.5,.66,.36,.66,.2,byz)
for b in(.55,3.2):kutu([10.45,b,.0,10.92,b+.42,.45],mes,.015,1);sil(10.7,b+.2,.45,.5,.07,pir);sil(10.7,b+.2,.5,.8,.02,pir);sil(10.7,b+.2,.72,.94,.13,krm,.09)
kutu([6.46,.5,0,7.06,2.9,2.3 if 0 else 1.48],byz,.006,1);KUT.append([6.46,.5,1.48,7.06,2.9,2.3]);[kutu([7.055,.5+.6*i-.004,.02,7.064,.5+.6*i+.004,1.46],siy) for i in range(1,4)]
kutu([8.1,3.98,.0,9.6,4.42,.78],mes,.015,1);sil(8.45,4.2,.78,.98,.08,byz,.05);bitki(7.5,4.1,1.1,.33)
# mutfak
for B in([.3,7.92,0,3.7,8.52,.88],[.28,6.3,0,.88,7.95,.88]):kutu(B,yes,.006,1)
kutu([.27,7.9,.88,3.72,8.55,.92],mrm,.006,1);kutu([.27,6.28,.88,.9,7.9,.92],mrm,.006,1);kutu([1.6,8.02,.915,2.25,8.4,.93],siy,.02);sil(1.95,8.45,.92,1.2,.015,pir);kutu([.36,6.7,.92,.82,7.25,.93],siy,.01)
[sil(.47+a*.24,6.83+b*.27,.93,.934,.07,kap) for a in(0,1) for b in(0,1)]
kutu([.28,5.92,0,.92,6.28,1.48],byz,.012,1);sil(1.2,8.2,.92,1.14,.07,toz,.05);sil(3.0,8.2,.92,1.0,.17,mes,.2)
kutu([2.0,6.75,.86,3.1,7.3,.9],mes,.012,1);kutu([2.06,6.8,0,3.04,7.25,.86],krm,.01)
for a in(2.3,2.8):sil(a,6.5,.58,.63,.16,cev,g=1);sil(a,6.5,0,.58,.02,siy)
# banyo
kutu([4.0,8.0-.05,0,5.6,8.5,.56],byz,.07,1);kutu([4.09,8.03,.5,5.51,8.42,.565],M('su',(.55,.66,.66),.1),.05);kutu([5.75,7.35,0,6.47,8.3,.8],mes,.01,1);kutu([5.74,7.33,.8,6.48,8.32,.84],mrm,.01);sil(6.1,7.85,.84,.95,.2,byz,.23);yastik(4.2,6.75,.36,.5,.4,.14,byz,g=1);kutu([3.88,6.55,.1,4.05,6.95,.78],byz,.03);kutu([4.7,6.7,0,5.6,7.4,.02],hal,.008)
# çocuk odası
sil(8.75,7.1,0,.02,1.02,hal)
kutu([9.95,6.15,.12,10.9,8.15,.34],mes,.02,1);kutu([9.95,8.08,.12,10.92,8.18,.85],mes,.02,1);yastik(10.42,7.15,.42,.92,1.9,.2,byz,g=1);yastik(10.42,6.75,.5,.96,1.1,.12,toz);yastik(10.42,7.8,.55,.6,.34,.15,krm)
kutu([6.72,7.0,.7,7.3,8.4,.74],mes,.012,1);[kutu([6.76,b,0,7.26,b+.04,.7],byz) for b in(7.04,8.32)];kutu([7.42,7.45,.4,7.85,7.9,.45],toz,.04,1);kutu([7.82,7.45,.42,7.86,7.9,.8],toz,.02,1);[kutu([a,b,0,a+.03,b+.03,.4],mes) for a in(7.44,7.8) for b in(7.47,7.85)]
kutu([8.4,5.9,0,9.8,6.22,.9],byz,.01,1);[kutu([8.45+i*.45,6.2,.06+.42*j,8.87+i*.45,6.228,.44+.42*j],(toz,krm,yes)[(i+j)%3],.01) for i in range(3) for j in range(2)];yastik(8.5,7.2,.13,.5,.5,.24,yes);sil(8.6,6.05,.9,1.1,.08,toz,.03)
# balkon
sil(3.1,-.85,.68,.71,.34,mes,g=1);sil(3.1,-.85,0,.68,.025,siy)
for a in(2.45,3.75):kutu([a-.2,-1.05,.4,a+.2,-.65,.45],mes,.02,1);kutu([a-.22 if a<3 else a+.18,-1.05,.4,a-.18 if a<3 else a+.22,-.65,.82],mes,.015,1);[kutu([a+c-.012,-.85+d-.012,0,a+c+.012,-.85+d+.012,.4],siy) for c in(-.18,.18) for d in(-.18,.18)]
bitki(.85,-1.2,.95,.34);bitki(5.5,-1.15,.8,.32)
# kapı kanatları (yarı açık) çizilmez, boşluk yeterli
# --- kamera
k=bpy.data.cameras.new('k');k.lens=62;ko=bpy.data.objects.new('k',k);S.collection.objects.link(ko);H=Vector((5.6,3.35,.3));eg=math.radians(33);D=24.5;ko.location=H+Vector((0,-math.sin(eg)*D,math.cos(eg)*D));ko.rotation_euler=(H-ko.location).to_track_quat('-Z','Y').to_euler();S.camera=ko
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.86,.92,1,1);bg.inputs[1].default_value=.8
def cek(ad):R.filepath=O+'/'+ad+'.png';bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update()
# kamera verisi: ışın = merkez + sx*sağ + sy*yukarı (sx,sy -1..1)
m=ko.matrix_world;fr=[Vector(v) for v in k.view_frame(scene=S)];rt=(m.to_3x3()@Vector((abs(fr[0].x),0,0)));up=(m.to_3x3()@Vector((0,abs(fr[0].y),0)));fw=(m.to_3x3()@Vector((0,0,fr[0].z)))
json.dump({'cam':[list(ko.location),list(fw),list(rt),list(up)],'kut':[[round(v,3) for v in b] for b in KUT]},open(O+'/maket.json','w'))
print('kutu',len(KUT))
for o in UST:o.hide_render=True
cek('ortam')
if TAS:sys.exit()
VL=bpy.context.view_layer
def ov(baglanti):
    q=bpy.data.materials.new('ov');q.use_nodes=True;n=q.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');e=n.nodes.new('ShaderNodeEmission');baglanti(n,e);n.links.new(e.outputs[0],o.inputs[0]);return q
camlar=[o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0]==cam]
# yükseklik + normal (kenar yumuşatmasız)
def zn(n,e):
    g=n.nodes.new('ShaderNodeNewGeometry');s=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(g.outputs['Position'],s.inputs[0]);nn=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(g.outputs['Normal'],nn.inputs[0])
    def f(src,a,b):
        m=n.nodes.new('ShaderNodeMath');m.operation='MULTIPLY_ADD';m.inputs[1].default_value=a;m.inputs[2].default_value=b;n.links.new(src,m.inputs[0]);return m.outputs[0]
    c=n.nodes.new('ShaderNodeCombineXYZ');n.links.new(f(s.outputs[2],1/1.8,.25/1.8),c.inputs[0]);n.links.new(f(nn.outputs[0],.5,.5),c.inputs[1]);n.links.new(f(nn.outputs[1],.5,.5),c.inputs[2]);n.links.new(c.outputs[0],e.inputs[0])
for o in camlar:o.hide_render=True
S.view_settings.view_transform='Raw';C.use_denoising=False;C.samples=1;C.use_adaptive_sampling=False;C.pixel_filter_type='BOX';C.filter_width=.01;R.dither_intensity=0
VL.material_override=ov(zn);cek('zn')
# renk (ışıksız)
VL.material_override=None;S.view_settings.view_transform='Standard';C.pixel_filter_type='BLACKMAN_HARRIS';C.filter_width=1.5;C.samples=16
for mt in list(bpy.data.materials):
    if mt==cam or mt.name.startswith('ov'):continue
    n=mt.node_tree;p=n.nodes['Principled BSDF'];e=n.nodes.new('ShaderNodeEmission');i=p.inputs['Base Color']
    if i.is_linked:n.links.new(i.links[0].from_socket,e.inputs[0])
    else:e.inputs[0].default_value=i.default_value
    n.links.new(e.outputs[0],[q for q in n.nodes if q.type=='OUTPUT_MATERIAL'][0].inputs[0])
cek('renk')
# oda oda yansıyan ışık: duvarlar tam boy, oda tavanından yayılan ışık, beyaz yüzey
be=bpy.data.materials.new('ovb');be.use_nodes=True;be.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.72,.72,.72,1);be.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=1;be.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
VL.material_override=be;bg.inputs[1].default_value=0;C.samples=SP;C.use_adaptive_sampling=True;C.use_denoising=True
for o in UST:o.hide_render=False
OD={'salon':(.3,.3,6.2,5.6),'yatak':(6.45,.3,10.9,4.45),'mutfak':(.3,5.95,3.7,8.5),'cocuk':(6.65,5.95,10.9,8.5),'banyo':(3.9,5.95,6.45,8.5)}
for ad,(x0,y0,x1,y1) in OD.items():
    l=bpy.data.lights.new(ad,'AREA');l.shape='RECTANGLE';l.size=x1-x0-.5;l.size_y=y1-y0-.5;l.energy=16*(x1-x0)*(y1-y0);q=bpy.data.objects.new(ad,l);S.collection.objects.link(q);q.location=((x0+x1)/2,(y0+y1)/2,2.6);q.visible_camera=False
    cek('oda-'+ad);bpy.data.objects.remove(q)
