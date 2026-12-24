"""guvenlik-kamerasi: market sahnesi (Blender, Cycles). Ölçü metre; x 0..12, y 0..9 (y=0 cadde cephesi).
  /tmp/ey/bpyenv/bin/python uret/guvenlik_kamerasi.py ust <genişlik> <örnek>     kuşbakışı + yükseklik haritası
  … harita | kam                                 yükseklik haritası + engel ızgarası | kamera simgesi
  … pano <0-7> <genişlik> <örnek>                                                duvardaki kameranın gördüğü (eş dikdörtgen)
Çıktı /tmp/ey/yp/market; web kopyaları: guvenlik_kamerasi_web.py"""
import bpy,sys,math,random
from mathutils import Vector
R=random.Random(7);S=bpy.context.scene;C=bpy.data.collections
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
OUT='/tmp/ey/yp/market/'
def mat(ad,renk,p=.55,metal=0,isik=0,trans=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=p;b.inputs['Metallic'].default_value=metal
    if trans:b.inputs['Transmission Weight'].default_value=trans
    if isik:b.inputs['Emission Color'].default_value=(*renk,1);b.inputs['Emission Strength'].default_value=isik
    return m
def urunmat(ad,ramp,p=.45,bant=True):
    """nesne başına rastgele renk + açık etiket bandı"""
    m=mat(ad,(1,1,1),p);N=m.node_tree;b=N.nodes['Principled BSDF'];o=N.nodes.new('ShaderNodeObjectInfo');r=N.nodes.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements
    for i,c in enumerate(ramp):
        q=e[0] if i==0 else e[1] if i==1 else e.new(i/len(ramp));q.position=i/len(ramp);q.color=(*c,1)
    N.links.new(o.outputs['Random'],r.inputs[0]);son=r.outputs[0]
    if bant:
        t=N.nodes.new('ShaderNodeTexCoord');s=N.nodes.new('ShaderNodeSeparateXYZ');N.links.new(t.outputs['Generated'],s.inputs[0]);a=N.nodes.new('ShaderNodeMath');a.operation='COMPARE';a.inputs[1].default_value=.52;a.inputs[2].default_value=.17;N.links.new(s.outputs['Z'],a.inputs[0]);x=N.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(.86,.83,.76,1);N.links.new(a.outputs[0],x.inputs[0]);N.links.new(son,x.inputs[6]);son=x.outputs[2]
        # etiketin içinde koyu yazı şeridi
        a2=N.nodes.new('ShaderNodeMath');a2.operation='COMPARE';a2.inputs[1].default_value=.55;a2.inputs[2].default_value=.05;N.links.new(s.outputs['Z'],a2.inputs[0]);x2=N.nodes.new('ShaderNodeMix');x2.data_type='RGBA';N.links.new(a2.outputs[0],x2.inputs[0]);N.links.new(son,x2.inputs[6]);N.links.new(r.outputs[0],x2.inputs[7]);son=x2.outputs[2]
    N.links.new(son,b.inputs['Base Color']);return m
def kur(ad,mesh,m,x,y,z,rz=0,s=(1,1,1),kol=None):
    o=bpy.data.objects.new(ad,mesh);o.location=(x,y,z);o.rotation_euler=(0,0,rz);o.scale=s;(kol or S.collection).objects.link(o)
    if m and not mesh.materials:mesh.materials.append(m)
    return o
def kutumesh(w,d,h,pah=.006):
    import bmesh
    b=bmesh.new();bmesh.ops.create_cube(b,size=1)
    for v in b.verts:v.co=Vector((v.co.x*w,v.co.y*d,(v.co.z+.5)*h))
    if pah:bmesh.ops.bevel(b,geom=b.edges[:],offset=pah,segments=2,affect='EDGES')
    m=bpy.data.meshes.new('k');b.to_mesh(m);b.free();return m
def silmesh(r,h,n=20,boyun=0):
    import bmesh
    b=bmesh.new();P=[(r*.94,0),(r,.01),(r,h*.62 if boyun else h-.008),(r*.94 if not boyun else r*.36,h if not boyun else h*.82)]
    if boyun:P+=[(r*.34,h*.96),(r*.42,h*.96),(r*.42,h)]
    H=[]
    for q,z in P:H.append([b.verts.new((q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n),z)) for i in range(n)])
    for a,c in zip(H,H[1:]):
        for i in range(n):b.faces.new((a[i],a[(i+1)%n],c[(i+1)%n],c[i]))
    b.faces.new(H[-1]);m=bpy.data.meshes.new('s');b.to_mesh(m);b.free()
    for f in m.polygons:f.use_smooth=len(f.vertices)==4
    return m
def kutu(x,y,z,w,d,h,m,pah=.004,rz=0,kol=None):
    return kur('k',kutumesh(w,d,h,pah),m,x,y,z,rz,kol=kol)
# ---- malzeme
zemin=mat('zemin',(.62,.61,.58),.22);N=zemin.node_tree;b=N.nodes['Principled BSDF'];t=N.nodes.new('ShaderNodeTexCoord');br=N.nodes.new('ShaderNodeTexBrick');br.offset=0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.6;br.inputs['Row Height'].default_value=.6;br.inputs['Mortar Size'].default_value=.004;br.inputs['Color1'].default_value=(.66,.65,.62,1);br.inputs['Color2'].default_value=(.60,.59,.565,1);br.inputs['Mortar'].default_value=(.28,.275,.26,1);n=N.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=9;x=N.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=.22
N.links.new(t.outputs['Object'],br.inputs[0]);N.links.new(t.outputs['Object'],n.inputs[0]);N.links.new(br.outputs[0],x.inputs[6]);N.links.new(n.outputs[0],x.inputs[7]);N.links.new(x.outputs[2],b.inputs['Base Color'])
duvar=mat('duvar',(.80,.79,.75),.8);ust=mat('ust',(.10,.11,.13),.9);cam=mat('cam',(.92,.97,.96),.02,trans=1);celik=mat('celik',(.72,.73,.74),.35,.9);rafm=mat('raf',(.83,.83,.81),.45);siyah=mat('siyah',(.035,.037,.042),.4);ahsap=mat('ahsap',(.42,.25,.12),.6);karton=urunmat('karton',[(.50,.33,.18),(.45,.29,.15),(.55,.38,.22)],.8,False);etik=mat('etik',(.95,.78,.12),.5);kirmizi=mat('kirmizi',(.62,.03,.03),.4);beton=mat('beton',(.36,.36,.35),.85);led=mat('led',(1,.97,.92),.5,isik=5)
K=[(.84,.80,.70),(.62,.05,.05),(.85,.42,.04),(.93,.72,.08),(.10,.36,.14),(.04,.18,.48),(.30,.09,.33),(.78,.76,.70),(.20,.52,.60),(.48,.18,.07),(.88,.30,.36),(.06,.09,.16),(.52,.62,.13),(.62,.52,.38),(.88,.86,.80)]
kutum=urunmat('kutum',K);konserve=urunmat('konserve',K[::-1],.3);sise=urunmat('sise',[(.05,.22,.07),(.55,.24,.03),(.70,.05,.05),(.80,.80,.78),(.06,.20,.50),(.9,.62,.05)],.15);poset=urunmat('poset',K[3:]+K[:3],.3)
# ---- yapı
ZM=kutumesh(12,9,.1,0);kur('zemin',ZM,zemin,6,4.5,-.1)
T=.16;Hd=3.0
def duv(x0,y0,x1,y1,h=Hd):
    kutu((x0+x1)/2,(y0+y1)/2,0,x1-x0,y1-y0,h-.02,duvar,0);kutu((x0+x1)/2,(y0+y1)/2,h-.02,x1-x0,y1-y0,.02,ust,0)
duv(-T,-T,0,9+T);duv(12,-T,12+T,9+T);duv(0,9,12,9+T)
duv(0,-T,1.0,0);duv(5.2,-T,8.0,0);duv(9.9,-T,12,0)            # cephe: vitrin 1.0-5.2, kapı 8.0-9.9
kutu(3.1,-T/2,0,4.2,T*.9,.5,duvar,0);kutu(3.1,-T/2,.5,4.2,.02,2.3,cam,0)
for xx in(1.0,2.4,3.8,5.2):kutu(xx,-T/2,.5,.05,.08,2.3,siyah,0)
for xx in(8.0,9.9):kutu(xx,-T/2,0,.06,T,2.5,siyah,0)
kutu(8.3,-.03,.02,.62,.02,2.3,cam,0);kutu(9.6,-.03,.02,.62,.02,2.3,cam,0)
kutu(8.95,.55,0,1.7,1.0,.012,siyah,.004)                        # paspas
# depo (sol arka) ve WC
duv(3.2,6.3,3.2+T,7.0);duv(3.2,7.95,3.2+T,9);duv(0,6.3,3.2,6.3+T)
duv(4.75,7.5,4.75+T,9);duv(3.36,7.5,3.75,7.5+T);duv(4.55,7.5,4.75,7.5+T)
kutu(3.28,7.0+.45,0,.04,.9,2.05,ahsap,.003,rz=math.radians(0)).hide_render=True
kutu(3.74,7.9,0,.04,.78,2.05,ahsap,.003)                          # açık WC kapısı
wc=mat('por',(.9,.9,.89),.15);kutu(4.2,8.72,0,.38,.5,.42,wc,.05);kutu(4.2,8.93,.42,.4,.12,.36,wc,.02);kutu(4.62,8.1,.75,.24,.4,.12,wc,.03)
# ---- ürün örgüleri
KM=[kutumesh(w,d,h,.004) for w,d,h in((.19,.07,.27),(.13,.06,.19),(.16,.11,.12),(.24,.09,.3),(.11,.11,.15))];CM=[silmesh(.038,.11),silmesh(.05,.12),silmesh(.043,.16)];SM=[silmesh(.04,.29,18,1),silmesh(.046,.33,18,1),silmesh(.034,.24,18,1)]
for q in KM:q.materials.append(kutum)
for q in CM:q.materials.append(konserve)
for q in SM:q.materials.append(sise)
KR=[kutumesh(w,d,h,.006) for w,d,h in((.48,.36,.32),(.58,.4,.4),(.4,.3,.26))]
for q in KR:q.materials.append(karton)
def dizi(x0,x1,y,z,derin,bak,tur=None,eks='x'):
    """bir raf gözü: x0..x1 boyunca ürün; bak=+1/-1 ürünlerin baktığı yön"""
    p=x0+.03
    while p<x1-.06:
        A,g=R.choice([(KM[0],.2),(KM[1],.14),(KM[2],.17),(KM[3],.25),(KM[4],.12),(CM[0],.085),(CM[1],.11),(CM[2],.095),(SM[0],.09),(SM[1],.1),(SM[2],.08)] if not tur else tur);n=R.randint(2,6);
        rs=R.random()
        for _ in range(n):
            if p+g>x1-.02:p=x1;break
            for k in range(2 if derin>.3 else 1):
                if R.random()<.04:continue
                yy=y+bak*(derin/2-.075-k*.15);a=(p+g/2,yy) if eks=='x' else (yy,p+g/2)
                o=kur('u',A,None,a[0],a[1],z,(0 if eks=='x' else math.pi/2)+R.uniform(-.03,.03));o.pass_index=1
                o['r']=rs
            p+=g
        p+=R.choice([0,0,.015])
def gondol(x0,x1,y,h=1.7,d=.9):
    kutu((x0+x1)/2,y,0,x1-x0,.05,h,rafm);kutu((x0+x1)/2,y,0,x1-x0,d,.14,siyah)
    Z=[.14,.52,.88,1.22,1.5]
    for i,z in enumerate(Z):
        dd=d if i<2 else d*.86 if i<4 else d*.7
        if i:kutu((x0+x1)/2,y,z-.025,x1-x0,dd,.025,rafm)
        for bk in(1,-1):
            kutu((x0+x1)/2,y+bk*(dd/2+.004),z-.05,x1-x0,.008,.05,etik if (i+int(y))%2 else rafm,0)
            dizi(x0,x1,y+bk*dd/4,z,dd/2,bk)
    for xx in(x0-.02,x1+.02):kutu(xx,y,0,.04,d,h+.04,rafm)
for y in(1.75,3.5,5.2):gondol(1.7,6.7,y)
# gondol başı: koli yığını
for y in(1.75,3.5,5.2):
    for i in range(3):
        for j in range(2):kur('ko',KR[2],None,7.0,y-.22+j*.42,i*.27,R.uniform(-.06,.06))
# sol duvar rafı
for i,z in enumerate((.12,.5,.85,1.2,1.55,1.88)):
    kutu(.22,3.2,z-.025,.44,5.4,.025,rafm);kutu(.446,3.2,z-.05,.008,5.4,.05,etik if i%2 else rafm,0)
    dizi(.55,5.85,.22,z,.42,1,eks='y')
kutu(.02,3.2,0,.03,5.4,2.1,rafm)
# buzdolapları (arka duvar)
for i in range(6):
    xx=5.55+i*1.05;kutu(xx,8.62,0,1.02,.72,.22,siyah);kutu(xx,8.95,.2,1.02,.06,1.95,rafm);kutu(xx,8.62,2.1,1.02,.72,.18,siyah);kutu(xx,8.3,2.03,.9,.05,.04,led,0)
    for s in(-1,1):kutu(xx+s*.5,8.62,.2,.03,.7,1.92,rafm)
    for z in(.24,.64,1.02,1.38,1.7):
        kutu(xx,8.65,z-.02,.98,.6,.018,celik);dizi(xx-.48,xx+.48,8.65,z,.55,-1,[(SM[0],.09),(SM[1],.1),(SM[2],.08),(CM[0],.085),(CM[2],.095),(KM[4],.12)])
    kutu(xx,8.27,.24,.98,.012,1.85,cam,0);kutu(xx+.42,8.25,.9,.02,.03,.5,celik)
# manav
def kasa(x,y,z,renk,r,n=46,egim=0):
    m=urunmat('m'+str(len(bpy.data.materials)),renk,.35,False);me=bpy.data.meshes.new('t');import bmesh
    b=bmesh.new();bmesh.ops.create_uvsphere(b,u_segments=18,v_segments=12,radius=r);b.to_mesh(me);b.free();me.materials.append(m)
    for f in me.polygons:f.use_smooth=True
    w,d=.62,.46
    for a in((0,d/2,w,.018),(0,-d/2,w,.018),(w/2,0,.018,d),(-w/2,0,.018,d)):kutu(x+a[0],y+a[1],z,a[2],a[3],.15,ahsap,.002)
    kutu(x,y,z,w,d,.015,ahsap,0)
    for kt in range(2):
        nx=int((w-.04)/(2*r*1.0));ny=int((d-.04)/(2*r*1.0))
        for i in range(nx-kt):
            for j in range(ny-kt):
                o=kur('mv',me,None,x-w/2+.02+r+(i+kt*.5)*2*r+R.uniform(-.006,.006),y-d/2+.02+r+(j+kt*.5)*2*r+R.uniform(-.006,.006),z+.02+r+kt*r*1.5+R.uniform(-.004,.006));o.rotation_euler=(R.random()*6,R.random()*6,R.random()*6);s=R.uniform(.9,1.05);o.scale=(s,s,s*R.uniform(.92,1.04))
MV=[([(.88,.33,.02),(.92,.40,.03)],.042),([(.55,.03,.03),(.62,.08,.05),(.50,.12,.05)],.04),([(.92,.72,.05),(.90,.66,.03)],.034),([(.62,.02,.01),(.70,.05,.02)],.036),([(.30,.46,.08),(.38,.55,.12)],.04),([(.46,.30,.14),(.52,.36,.19)],.037),([(.12,.03,.10),(.17,.04,.14)],.038),([(.80,.45,.20),(.85,.36,.12)],.041)]
for (cx,cy) in((9.6,3.55),(9.6,5.85)):
    kutu(cx,cy,0,2.1,1.0,.72,ahsap,.01)
    for i in range(3):
        for j in range(2):
            q=MV[(i+j*3+(0 if cy<5 else 5))%8];kasa(cx-.68+i*.68,cy-.25+j*.5,.72,q[0],q[1])
# sağ duvar: ekmek/atıştırmalık rafı
for i,z in enumerate((.12,.5,.88,1.25,1.6)):
    kutu(11.79,4.7,z-.025,.42,3.6,.025,ahsap);dizi(2.95,6.45,11.79,z,.4,-1,[(KM[0],.2),(KM[3],.25),(KM[2],.17),(CM[1],.11)],eks='y')
kutu(11.985,4.7,0,.03,3.6,1.95,ahsap)
# kasa bankosu
kutu(10.9,1.95,0,1.9,.62,.86,siyah,.01);kutu(10.9,1.95,.86,1.96,.68,.04,ahsap,.006);kutu(10.45,1.95,.9,.95,.42,.012,siyah,.002)
kutu(11.45,2.0,.9,.36,.3,.06,siyah);kutu(11.45,2.06,.96,.05,.05,.14,siyah);o=kutu(11.45,2.08,1.08,.4,.03,.28,siyah);o.rotation_euler=(.25,0,0)
kutu(11.68,1.2,0,.5,1.0,2.0,siyah,.01)
for z in(.95,1.25,1.55,1.85):dizi(.75,1.65,11.52,z,.24,-1,[(KM[1],.14),(KM[4],.12)],eks='y')
kr=mat('koltuk',(.05,.06,.08),.6);kutu(10.9,1.12,.45,.42,.42,.08,kr,.03);kutu(10.9,1.12,.1,.05,.05,.36,celik);kutu(10.9,1.12,0,.44,.44,.05,siyah,.02)
# sepetler
for i in range(9):kutu(7.45,.45,i*.055,.44,.31,.05,kirmizi,.012,rz=R.uniform(-.03,.03))
# depo: metal raf + koliler + palet
for yy in(8.68,):
    for z in(.12,.75,1.4,2.0):
        kutu(1.5,yy,z-.03,2.6,.5,.03,celik)
        if z<2.0:
            p=.3
            while p<2.6:
                q=R.choice(KR);w=q.dimensions[0] if hasattr(q,'dimensions') else .5
                kur('ko',q,None,p+.25,yy,z,R.uniform(-.05,.05));p+=.58
    for xx in(.22,2.78):
        for dy in(-.23,.23):kutu(xx,yy+dy,0,.04,.04,2.1,celik,0)
for i in range(4):kutu(.75,6.98+i*.0+.0,0,.0001,.0001,.0001,ahsap,0)
for i in range(7):kutu(1.05,6.85+i*.15,.1,1.1,.1,.02,ahsap,.002)
for i in range(3):kutu(.55+i*.5,7.3,0,.09,1.0,.1,ahsap,.002)
for i in range(2):
    for j in range(2):
        for k in range(3):kur('ko',KR[1],None,.75+i*.6,7.08+j*.42,.12+k*.405,R.uniform(-.03,.03))
# ---- ışık
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=6;S.cycles.transparent_max_bounces=8;S.cycles.caustics_reflective=False;S.cycles.caustics_refractive=False;S.cycles.sample_clamp_indirect=4;S.render.threads_mode='FIXED';S.render.threads=4
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True
def isik(x,y,z,wx,wy,g,renk=(1,.96,.9)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=wx;l.size_y=wy;l.energy=g;l.color=renk;o=bpy.data.objects.new('a',l);o.location=(x,y,z);S.collection.objects.link(o);o.visible_camera=False;return o
IS=sys.argv[1]
def gorun():
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;return c,o
c,o=gorun()
if IS=='ust':
    W,sp=int(sys.argv[2]),int(sys.argv[3]);Hk=30.0;gen,yuk=13.9,10.6
    w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.85,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.32
    for x_,y_ in((3,2.6),(7,2.6),(3,5.2),(7,5.2),(10.4,4.6),(10.4,1.6),(8,7.6),(1.6,7.7),(4.05,8.3)):isik(x_,y_,3.4,1.2 if x_!=4.05 else .4,.3,62 if x_!=4.05 else 18)
    g=isik(-5,13,12,5,5,1500,(1,.95,.88));g.rotation_euler=(Vector((6,4.5,0))-g.location).to_track_quat('-Z','Y').to_euler()
    o.location=(6,4.5,Hk);c.sensor_width=36;c.lens=36*Hk/gen;S.render.resolution_x=W;S.render.resolution_y=round(W*yuk/gen);S.cycles.samples=sp;S.render.film_transparent=True;S.cycles.film_transparent_glass=True;S.cycles.film_transparent_roughness=.3
    S.view_settings.exposure=.15
    S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.filepath=OUT+'ust.png'
    V=S.view_layers[0];V.use_pass_z=True
    bpy.ops.render.render(write_still=True)
elif IS=='harita':
    Hk=30.0;gen,yuk=13.9,10.6;o.location=(6,4.5,Hk);c.sensor_width=36;c.lens=36*Hk/gen;S.render.resolution_x=1200;S.render.resolution_y=round(1200*yuk/gen);S.cycles.samples=1;S.cycles.use_denoising=False;S.cycles.pixel_filter_type='BOX';S.cycles.filter_width=.01
    m=bpy.data.materials.new('h');m.use_nodes=True;N=m.node_tree;N.nodes.clear();g=N.nodes.new('ShaderNodeNewGeometry');q=N.nodes.new('ShaderNodeSeparateXYZ');d=N.nodes.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=3.2;e=N.nodes.new('ShaderNodeEmission');t=N.nodes.new('ShaderNodeOutputMaterial');N.links.new(g.outputs['Position'],q.inputs[0]);N.links.new(q.outputs['Z'],d.inputs[0]);N.links.new(d.outputs[0],e.inputs[0]);N.links.new(e.outputs[0],t.inputs[0])
    S.view_layers[0].material_override=m;S.view_settings.view_transform='Raw';S.view_settings.look='None';S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='16';S.render.filepath=OUT+'yuk.png';bpy.ops.render.render(write_still=True)
    # engel ızgarası: dik iniş, 5 cm hücre
    o.location=(6,4.5,5);c.type='ORTHO';c.ortho_scale=12;S.render.resolution_x=240;S.render.resolution_y=180;S.render.filepath=OUT+'engel.png';bpy.ops.render.render(write_still=True)
elif IS=='kam':
    # yukarıdan görünen silindir kamera (merkezde, +x yönüne bakar)
    for q in list(S.collection.objects):
        if q!=o:q.hide_render=True
    bz=mat('bz',(.93,.93,.92),.28);gz=mat('gz',(.01,.012,.018),.06)
    def yat(r,h,m,x,z):a=kur('g',silmesh(r,h,48),m,x,0,z);a.rotation_euler=(0,math.pi/2,0)
    yat(.062,.2,bz,-.09,.1);yat(.057,.045,gz,.1,.1);yat(.066,.02,bz,.085,.1);kutu(-.015,0,.158,.25,.1,.012,bz,.005);kutu(-.135,0,.07,.1,.04,.04,bz,.01);yat(.07,.025,bz,-.2,.09)
    w.node_tree.nodes['Background'].inputs[1].default_value=1.1;isik(-.5,.9,1.4,.5,.5,30);o.location=(-.025,0,2);c.type='ORTHO';c.ortho_scale=.42;S.render.resolution_x=S.render.resolution_y=256;S.cycles.samples=128;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA';S.render.filepath=OUT+'kam.png';bpy.ops.render.render(write_still=True)
else:
    k,W,sp=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    P=[(.3,.3,45),(11.72,.3,135),(11.72,8.2,225),(.3,6.0,-45),(6.0,.2,90),(8.1,4.35,180),(7.6,8.0,270),(.3,8.3,-45)]
    x_,y_,a=P[k]
    if len(sys.argv)>5:x_,y_,a=map(float,sys.argv[5].split(','))
    tav=mat('tav',(.86,.86,.84),.9);kutu(6,4.5,Hd,12.4,9.4,.08,tav,0)
    for px in(1.9,4.2,6.5,8.8,11.0):
        for py in(1.0,2.65,4.35,6.0,7.4):
            if px<3.4 and py==6.0:continue
            kutu(px,py,Hd-.015,1.2,.28,.012,led,0)
    kutu(1.6,7.9,Hd-.015,1.2,.28,.012,led,0)
    w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
    kutu(6,-4,-.12,30,8,.1,beton,0)
    c.type='PANO';c.panorama_type='EQUIRECTANGULAR';c.longitude_min=-math.radians(90);c.longitude_max=math.radians(90);c.latitude_min=-math.radians(80);c.latitude_max=math.radians(20)
    o.location=(x_,y_,2.62);o.rotation_euler=(math.radians(90),0,math.radians(a-90));S.render.resolution_x=W;S.render.resolution_y=round(W*100/180);S.cycles.samples=sp;S.view_settings.exposure=1.0
    S.render.image_settings.file_format='PNG';S.render.filepath=OUT+f'p{k}.png';bpy.ops.render.render(write_still=True)
