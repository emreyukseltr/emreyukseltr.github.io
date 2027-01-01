# kuyumcu.html'deki ürün görselleri (Blender/Cycles, işlemciyle): gerçek ışık hesabı, çizim değil.
#   python3 -m venv v && v/bin/pip install bpy==5.1.2
#   v/bin/python urun.py <ad> [ölçek 1] [örnek 64]      → cikti/u-<ad>.png  (alyans tektas set bilezik ceyrek altin vitrin olcu gravur zincir parilti)
#   v/bin/python video.py <ad> 1 <örnek> <kare> <en> <boy> <ışık açısı> → cikti/v-<ad>/NNN.png (gezen ışık; ileri geri oynatılıp mp4 yapılır: paketle.py)
#   python3 paketle.py                                   → media/kuyumcu/urun/*.webp, *.mp4
# geo.json.gz: sayfadaki 3B yüzüğün kendi ağı (bant, yuva, boncuk, taş, omuz taşları). Taşlar üç ayrı kırılma indisiyle çekilip renk kanalları birleştirilir (pırlanta ateşi).
import sys,time,math,random;import os,gzip;BURA=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,BURA)
from sahne import *
from sahne import H as HH
AD=sys.argv[1];OLC=float(sys.argv[2]) if len(sys.argv)>2 else .4;SPP=int(sys.argv[3]) if len(sys.argv)>3 else 48
GEO=json.load(gzip.open(BURA+'/geo.json.gz'));C=bpy.context
temiz()
# ---- malzeme
SARI=altin((1.0,.66,.27),.07,'sari');BEYAZ=altin((.92,.91,.89),.07,'beyaz');ROSE=altin((1.0,.60,.45),.07,'rose');MAT=altin((1.0,.68,.30),.34,'mat')
def kabart(m,img,guc,uv='UV',olc=1):
    t=m.node_tree;n=t.nodes;b=n.get('Principled BSDF');i=n.new('ShaderNodeTexImage');i.image=img;i.image.colorspace_settings.name='Non-Color';i.interpolation='Cubic';bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=1;bu.inputs['Distance'].default_value=guc
    t.links.new(i.outputs['Color'],bu.inputs['Height']);t.links.new(bu.outputs['Normal'],b.inputs['Normal'])
# fırçalı mat yüzey
n=MAT.node_tree.nodes;t=MAT.node_tree;no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=60;mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,30);tc=n.new('ShaderNodeTexCoord');bu=n.new('ShaderNodeBump');bu.inputs['Distance'].default_value=.002;bu.inputs['Strength'].default_value=.5
t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],no.inputs['Vector']);t.links.new(no.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],n['Principled BSDF'].inputs['Normal'])
PIR=bpy.data.materials.new('pirlanta');PIR.use_nodes=True;_t=PIR.node_tree;_t.nodes.clear();_o=_t.nodes.new('ShaderNodeOutputMaterial');CAM=_t.nodes.new('ShaderNodeBsdfGlass');CAM.inputs['Roughness'].default_value=0;CAM.inputs['IOR'].default_value=2.42;_t.links.new(CAM.outputs[0],_o.inputs['Surface'])
def zemin(renk=(.016,.0135,.011),puruz=.30,y=0,tur='parlak'):
    bpy.ops.mesh.primitive_plane_add(size=900);o=C.object;o.rotation_euler=(-math.pi/2,0,0);o.location=(0,y,0);m=bpy.data.materials.new('zemin');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=puruz;b.inputs['Specular IOR Level'].default_value=.3;b.inputs['Specular Tint'].default_value=(1,.88,.72,1)
    if tur=='kadife':b.inputs['Sheen Weight'].default_value=.5;b.inputs['Sheen Tint'].default_value=(.5,.4,.3,1);b.inputs['Specular IOR Level'].default_value=.1
    o.data.materials.append(m);return o
def isiklar(g=1):
    w=bpy.data.worlds.new('w');C.scene.world=w;w.use_nodes=True;t=w.node_tree;n=t.nodes;n.clear();o=n.new('ShaderNodeOutputWorld');a=n.new('ShaderNodeBackground');a.inputs['Color'].default_value=(.045,.038,.031,1);b=n.new('ShaderNodeBackground');lp=n.new('ShaderNodeLightPath');mx=n.new('ShaderNodeMixShader')
    # taşın içinden çıkan ışın parçalı bir stüdyo görür: pırlanta canlı durur
    tc=n.new('ShaderNodeTexCoord');v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=1.9;r=n.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';e=r.color_ramp.elements;e[0].position=0;e[0].color=(.02,.02,.025,1);e[1].position=.30;e[1].color=(1.5,1.52,1.6,1);q=e.new(.55);q.color=(.10,.10,.11,1);q=e.new(.68);q.color=(3.2,3.15,3.0,1);q=e.new(.9);q.color=(.5,.5,.52,1)
    sep=n.new('ShaderNodeSeparateColor');t.links.new(tc.outputs['Generated'],v.inputs['Vector']);t.links.new(v.outputs['Color'],sep.inputs[0]);t.links.new(sep.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Color']);b.inputs['Strength'].default_value=.95
    t.links.new(lp.outputs['Is Transmission Ray'],mx.inputs[0]);t.links.new(a.outputs[0],mx.inputs[1]);t.links.new(b.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],o.inputs[0])
    kutu(18,10,0,13,2,(1,.985,.96),3.6*g,.6);kutu(7,11,-12,7,5,(1,.97,.92),2.6*g,.7);kutu(3,11,12.5,7,0,(.97,.985,1),3.4*g,.7);kutu(1.2,14,8,4,10,(1,.97,.93),3*g,.8);kutu(13,6,-4,8.5,-13,(1,.80,.56),1.25*g,.95);kutu(16,5,1,2.5,13,(1,.95,.88),.8*g,.9)
    for p in ((-7,10,8.5),(9,7,-7),(5,11,6)):kutu(1.1,1.1,*p,(1,.98,.95),30*g,.9)
def bak(yer,hedef,mm=70,f=None,netlik=None):
    c=bpy.data.cameras.new('k');c.lens=mm;o=bpy.data.objects.new('k',c);C.scene.collection.objects.link(o);o.location=yer;zz=(Vector(yer)-Vector(hedef)).normalized();xx=Vector((0,1,0)).cross(zz).normalized();yy=zz.cross(xx);o.matrix_world=Matrix.Translation(Vector(yer))@Matrix((xx,yy,zz)).transposed().to_4x4();C.scene.camera=o
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(netlik or hedef)-Vector(yer)).length
def orta(W,Hh,exp=0):
    ayar(64,SPP,seffaf=False);s=C.scene;s.render.resolution_x=round(W*OLC);s.render.resolution_y=round(Hh*OLC);s.view_settings.view_transform='AgX';s.view_settings.look='AgX - High Contrast';s.view_settings.exposure=exp+.65
def bant(r,ht,hw,us,mat,mat2=None,seg=220,prof=64,kenar=.72):
    P=[];I=[];M=[]
    for i in range(seg):
        a=i/seg*2*math.pi
        for j in range(prof):
            t=j/prof*2*math.pi;c,s=math.cos(t),math.sin(t);e=2/us;x=ht*math.copysign(abs(c)**e,c);z=hw*math.copysign(abs(s)**e,s);P+=[((r+ht+x)*math.cos(a)),((r+ht+x)*math.sin(a)),z]
    for i in range(seg):
        for j in range(prof):
            a=i*prof+j;b=i*prof+(j+1)%prof;c=((i+1)%seg)*prof+j;d=((i+1)%seg)*prof+(j+1)%prof;I+=[(a,c,b),(b,c,d)];t=(j+.5)/prof*2*math.pi;k=1 if mat2 and math.cos(t)>0 and abs(math.sin(t))**(2/us)<kenar else 0;M+=[k,k]
    me=bpy.data.meshes.new('bant');me.from_pydata([tuple(P[i:i+3]) for i in range(0,len(P),3)],[],I);me.update();me.shade_smooth();me.materials.append(mat)
    if mat2:me.materials.append(mat2);me.polygons.foreach_set('material_index',M)
    o=bpy.data.objects.new('bant',me);C.scene.collection.objects.link(o);return o
def burma(r,rb,kol,tur,mat,ince=.55,seg=900,prof=14):
    """kol adet telin birbirine sarılmasıyla burma bilezik"""
    V=[];F=[]
    for k in range(kol):
        bas=len(V)
        for i in range(seg):
            a=i/seg*2*math.pi;w=a*tur+k/kol*2*math.pi;cr,cz=(r+rb*(1-ince)*math.cos(w)),rb*(1-ince)*math.sin(w)
            for j in range(prof):
                t=j/prof*2*math.pi;x=cr+rb*ince*math.cos(t);z=cz+rb*ince*math.sin(t);V.append((x*math.cos(a),x*math.sin(a),z))
        for i in range(seg):
            for j in range(prof):F.append((bas+i*prof+j,bas+((i+1)%seg)*prof+j,bas+((i+1)%seg)*prof+(j+1)%prof,bas+i*prof+(j+1)%prof))
    me=bpy.data.meshes.new('burma');me.from_pydata(V,[],F);me.update();me.shade_smooth();me.materials.append(mat);o=bpy.data.objects.new('burma',me);C.scene.collection.objects.link(o);return o
def yuz(mt=None,tas=True):
    k=bpy.data.objects.new('kok',None);C.scene.collection.objects.link(k)
    for a in ('band','head','beads','dia','pave'):
        o=orgu(a,GEO[a]['P'],GEO[a]['I'],mat=PIR if a in('dia','pave') else mt or SARI,duz=a in('dia','pave'));o.parent=k
    return k
def tasim(k,yer,r=(0,0,0),s=1):k.matrix_world=Matrix.Translation(Vector(yer))@Euler(r,'XYZ').to_matrix().to_4x4()@Matrix.Scale(s,4)
def tas(r,mt,yer,egim=(0,0,0),tirnak=4):
    """tek taş ve tırnaklı küçük yuvası (küpe, kolye ucu)"""
    k=bpy.data.objects.new('tas',None);C.scene.collection.objects.link(k);P=np.array(GEO['dia']['P']).reshape(-1,3)-np.array([0,1.5,0]);o=orgu('dia',(P/.39).ravel().tolist(),None,mat=PIR,duz=True);o.parent=k
    for i in range(tirnak):
        a=(i+.5)/tirnak*2*math.pi;cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=.05;cu.bevel_resolution=5;cu.use_fill_caps=True;sp=cu.splines.new('BEZIER');N=[(.25,-.95),(.72,-.38),(1.05,0),(.9,.2)];sp.bezier_points.add(3)
        for q,(x,y) in zip(sp.bezier_points,N):q.co=(x*math.cos(a),y,x*math.sin(a));q.handle_left_type=q.handle_right_type='AUTO'
        c=bpy.data.objects.new('t',cu);cu.materials.append(mt);C.scene.collection.objects.link(c);c.parent=k
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.075,location=(.9*math.cos(a),.2,.9*math.sin(a)),segments=20,ring_count=12);b=C.object;bpy.ops.object.shade_smooth();b.data.materials.append(mt);b.parent=k
    for (rr,y) in ((.72,-.38),(.34,-.82)):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr,minor_radius=.04,major_segments=72,minor_segments=14,rotation=(math.pi/2,0,0),location=(0,y,0));b=C.object;bpy.ops.object.shade_smooth();b.data.materials.append(mt);b.parent=k
    tasim(k,yer,egim,r);return k
def zincir(Yol,mt,L=.075,ka=.014):
    """Yol: noktalar; aralarına sırayla 90° dönen oval baklalar"""
    bpy.ops.mesh.primitive_torus_add(major_radius=L*.42,minor_radius=ka,major_segments=28,minor_segments=10);b=C.object;bpy.ops.object.shade_smooth();b.data.materials.append(mt);b.scale=(1.45,.9,1);bpy.ops.object.transform_apply(scale=True);me=b.data;bpy.data.objects.remove(b)
    Yol=[Vector(p) for p in Yol];ui=[0]
    for a,c in zip(Yol,Yol[1:]):ui.append(ui[-1]+(c-a).length)
    n=int(ui[-1]/(L*.92));k=0
    for i in range(n):
        u=(i+.5)*ui[-1]/n
        while ui[k+1]<u:k+=1
        p=Yol[k].lerp(Yol[k+1],(u-ui[k])/(ui[k+1]-ui[k]));d=(Yol[k+1]-Yol[k]).normalized();o=bpy.data.objects.new('b',me);C.scene.collection.objects.link(o)
        X=d;Z=Vector((0,1,0));Y=Z.cross(X).normalized();Z=X.cross(Y);M=Matrix((X,Y,Z)).transposed().to_4x4();o.matrix_world=Matrix.Translation(p)@M@Matrix.Rotation(math.radians(38 if i%2 else -38)+random.uniform(-.08,.08),4,'X')
def sikke(r,h,mt_yuz,mt,yer,egim=(0,0,0)):
    k=bpy.data.objects.new('s',None);C.scene.collection.objects.link(k);N=180;V=[];F=[];U=[]
    # yüzler ve tırtıklı kenar
    me=bpy.data.meshes.new('s');hal=[(0,h/2-.006),(.90,h/2-.006),(.93,h/2+.006),(.985,h/2+.006),(1,h/2-.008),(1,-h/2+.008),(.985,-h/2-.006),(.93,-h/2-.006),(.90,-h/2+.006),(0,-h/2+.006)]
    S=N*2
    for (rr,y) in hal:
        for i in range(S):
            a=i/S*2*math.pi;q=rr-(0.012 if (i%2 and rr==1) else 0);V.append((q*math.cos(a),y/r,q*math.sin(a)))
    for j in range(len(hal)-1):
        for i in range(S):F.append((j*S+i,j*S+(i+1)%S,(j+1)*S+(i+1)%S,(j+1)*S+i))
    me.from_pydata(V,[],F);me.update();uv=me.uv_layers.new()
    for l in me.loops:v=V[l.vertex_index];uv.data[l.index].uv=(.5+v[0]*.5,.5-v[2]*.5)
    me.materials.append(mt_yuz);me.materials.append(mt)
    for p in me.polygons:p.material_index=0 if p.index<S or p.index>=(len(hal)-2)*S else 1
    me.shade_smooth();me.set_sharp_from_angle(angle=math.radians(35));o=bpy.data.objects.new('s',me);C.scene.collection.objects.link(o);o.parent=k;tasim(k,yer,egim,r);return k
def resim_yukle(f):return bpy.data.images.load(f)
def kulce(w,hh,dd,mt_yuz,mt,yer,egim=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1);o=C.object;o.scale=(w,dd,hh);bpy.ops.object.transform_apply(scale=True);m=o.modifiers.new('b','BEVEL');m.width=min(w,hh)*.07;m.segments=6;m.limit_method='ANGLE';o.data.materials.append(mt_yuz)
    bpy.ops.object.shade_smooth();me=o.data;uv=me.uv_layers.active
    for l in me.loops:v=me.vertices[l.vertex_index].co;uv.data[l.index].uv=(.5+v.x/w,.5-v.z/hh)
    k=bpy.data.objects.new('kk',None);C.scene.collection.objects.link(k);o.parent=k;tasim(k,yer,egim);return k
def egri(P,n=300):
    """noktalardan geçen yumuşak eğri (Catmull-Rom)"""
    P=[Vector(p) for p in P];P=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];R=[];m=len(P)-3
    for i in range(n+1):
        u=min(i/n*m,m-1e-6);k=int(u);t=u-k;a,b,c,d=P[k:k+4];R.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return R
def motif(f,tur):
    from PIL import Image,ImageDraw,ImageFilter,ImageFont
    import os
    W=1024;im=Image.new('L',(W,W),90);d=ImageDraw.Draw(im);c=W/2
    if tur=='sikke':
        for i in range(72):
            a=i/72*2*math.pi;x,y=c+445*math.cos(a),c+445*math.sin(a);d.ellipse((x-10,y-10,x+10,y+10),fill=215)
        d.ellipse((c-415,c-415,c+415,c+415),outline=170,width=6)
        for yn in (-1,1):   # iki dal yaprak
            for i in range(11):
                a=math.pi/2+yn*(.28+i*.235);x,y=c+345*math.cos(a),c+345*math.sin(a)
                for q in (-1,1):
                    L=Image.new('L',(140,140),0);e=ImageDraw.Draw(L);e.ellipse((22,52,118,88),fill=230);L=L.rotate(-math.degrees(a)-90*yn+q*38,resample=3);im.paste(L.point(lambda v:v),(int(x-70+q*14*math.cos(a)),int(y-70+q*14*math.sin(a))),L)
        for k in range(2):  # sekiz köşeli yıldız
            p=[(c+205*math.cos(k*math.pi/4+j*math.pi/2),c+205*math.sin(k*math.pi/4+j*math.pi/2)) for j in range(4)];d.line(p+[p[0],p[1]],fill=230,width=20,joint='curve')
        for j in range(8):
            a=j*math.pi/4+math.pi/8;x,y=c+92*math.cos(a),c+92*math.sin(a);d.ellipse((x-30,y-30,x+30,y+30),fill=205)
        d.ellipse((c-44,c-44,c+44,c+44),fill=235)
    else:
        d.rounded_rectangle((70,46,W-70,W-46),40,outline=40,width=12);F=next(x for x in ('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(x))
        for t,y,b in tur:
            fo=ImageFont.truetype(F,b);w=d.textlength(t,font=fo);d.text((c-w/2,y),t,font=fo,fill=25)
    im=im.filter(ImageFilter.GaussianBlur(3.2));im.save(f);return f
random.seed(3)
W,Hh=900,660
if AD=='alyans':
    zemin();isiklar();a=bant(1,.075,.25,2.7,SARI);a.matrix_world=Matrix.Translation((-.75,.25,0))@Matrix.Rotation(math.pi/2,4,'X')
    b=bant(.93,.075,.27,3.4,SARI,MAT,kenar=.80);e=math.radians(17.8);b.matrix_world=Matrix.Translation((0,0,.12))@Matrix.Translation((.72,.583,0))@Matrix.Rotation(-e,4,'Z')@Matrix.Rotation(math.pi/2,4,'X')
    bak((-.6,5.6,10.6),(.05,.42,.05),88,8,(.3,.6,1.0));orta(W,Hh,.25)
elif AD=='tektas':
    zemin();isiklar();k=yuz();tasim(k,(0,1.02,0),(-.16,-.72,.0));bak((0,4.6,11.5),(0,1.42,0),92,8,(0,2.3,.3));orta(W,Hh,.25)
elif AD=='set':
    zemin(tur='kadife',puruz=.6,renk=(.013,.011,.0095));isiklar(1.05)
    Y=egri([(-2.7,.03,-5.4),(-2.6,.03,-3.4),(-2.25,.03,-1.9),(-1.55,.03,-.75),(-.75,.03,-.02),(0,.03,.30),(.75,.03,-.02),(1.55,.03,-.75),(2.25,.03,-1.9),(2.6,.03,-3.4),(2.7,.03,-5.4)],640);zincir(Y,SARI,.085,.014)
    tas(.34,SARI,(0,.32,.72),(.12,.3,0),6);bpy.ops.mesh.primitive_torus_add(major_radius=.085,minor_radius=.022,location=(0,.10,.36),rotation=(0,math.pi/2,0));C.object.data.materials.append(SARI);bpy.ops.object.shade_smooth()
    tas(.215,SARI,(-1.25,.205,1.18),(.16,.5,-.14),4);tas(.215,SARI,(1.25,.205,1.18),(.16,.2,.14),4)
    k=yuz();tasim(k,(0,.56,-1.35),(-.50,-.5,0),.55);bak((0,8.6,7.4),(0,.25,-.42),80,8,(0,.3,.5));orta(W,Hh,.3)
elif AD=='bilezik':
    zemin();isiklar()
    for q in range(3):a=burma(1.55,.115,3,26,SARI);a.matrix_world=Matrix.Translation((-.6+(q%2)*.03,.12+q*.226,(q%2)*.02))@Matrix.Rotation(q*.7,4,'Y')@Matrix.Rotation(math.pi/2,4,'X')
    c=burma(1.55,.16,4,17,SARI,.46);e=math.radians(17.6);c.matrix_world=Matrix.Translation((.75,.64,.1))@Matrix.Rotation(-e,4,'Z')@Matrix.Rotation(math.pi/2,4,'X')
    bak((-.9,7.6,13.2),(.08,.42,.1),80,8,(.1,.6,1.4));orta(W,Hh,.2)
elif AD in('ceyrek','altin'):
    zemin();isiklar();SY=altin((1.0,.66,.27),.13,'sy');kabart(SY,resim_yukle(motif(HH+'m-sikke.png','sikke')),.035);K1=altin((1.0,.68,.28),.12,'k1');kabart(K1,resim_yukle(motif(HH+'m-k1.png',[('1',150,330),('GRAM',500,120),('24 AYAR',690,92)])),.02);K2=altin((1.0,.68,.28),.12,'k2');kabart(K2,resim_yukle(motif(HH+'m-k2.png',[('10',150,330),('GRAM',500,120),('24 AYAR',690,92)])),.03)
    if AD=='ceyrek':
        for X,Z,n in ((-.85,-.35,4),(.95,-.77,7)):
            for i in range(n):sikke(.82,.085,SY,SARI,(X+random.uniform(-.025,.025),.05+i*.096,Z+random.uniform(-.02,.02)),(0,random.uniform(0,6),0))
        sikke(.82,.085,SY,SARI,(.95,.795,.07),(math.radians(68),0,0));kulce(.62,1.0,.07,K1,SARI,(-.38,.045,1.25),(0,.42,0));sikke(.82,.085,SY,SARI,(1.45,.05,1.62),(0,.4,0))
        bak((-.3,6.2,10.8),(.33,.50,.30),80,8,(.3,.5,.6));orta(W,Hh,.2)
    else:
        W,Hh=1400,1100
        for x,z,n in ((-1.80,-1.0,9),(0,-1.7,6),(1.80,-1.0,4)):
            for i in range(n):sikke(.82,.085,SY,SARI,(x+random.uniform(-.04,.04),.05+i*.096,z+random.uniform(-.04,.04)),(0,random.uniform(0,6),0))
        sikke(.82,.085,SY,SARI,(0,.795,-.88),(math.radians(68),0,0));kulce(1.05,1.7,.17,K2,SARI,(-.95,.095,1.12),(0,.34,0));kulce(.62,1.0,.07,K1,SARI,(-.84,.215,1.05),(0,-.22,0));kulce(.62,1.0,.07,K1,SARI,(.62,.045,1.45),(0,-.30,0));sikke(.82,.085,SY,SARI,(2.0,.05,1.15),(0,.4,0))
        bak((-.4,6.4,12.0),(.12,.50,-.02),80,5.6,(0,.5,.7));orta(W,Hh,.2)
elif AD=='olcu':
    zemin();isiklar();W,Hh=900,640
    n=9
    for i in range(n):   # yelpaze gibi açılmış ölçü halkaları: her biri bir numara büyük
        r=.46+i*.052;a=math.radians(-74+i*148/(n-1));o=bant(r,.035,.10,5,SARI if i==4 else BEYAZ);d=.62+r;o.matrix_world=Matrix.Translation((math.sin(a)*(d+.25),.10+.012*i+abs(i-4)*.004,-1.45+math.cos(a)*(d+.10)))@Matrix.Rotation(math.pi/2,4,'X')
    bak((-.5,7.0,7.6),(.12,.1,-.62),80,8,(0,.1,.1));orta(W,Hh,.1)
elif AD=='gravur':
    zemin();isiklar();W,Hh=900,640
    from PIL import Image,ImageDraw,ImageFont,ImageFilter
    import glob
    im=Image.new('L',(3000,520),255);d=ImageDraw.Draw(im);f=ImageFont.truetype(BURA+'/yazi.ttf',206);t='Elif & Can  \u2022  14.06.2025';w=d.textlength(t,font=f);d.text((1500-w/2,125),t,font=f,fill=0);im=im.filter(ImageFilter.GaussianBlur(2.2)).transpose(Image.FLIP_LEFT_RIGHT);im.save(HH+'m-yazi.png')
    YZ=altin((1.0,.66,.27),.10,'yz');kabart(YZ,resim_yukle(HH+'m-yazi.png'),.035);_n=YZ.node_tree;_r=_n.nodes.new('ShaderNodeValToRGB');_r.color_ramp.elements[0].color=(.16,.075,.018,1);_r.color_ramp.elements[1].color=(1,.66,.27,1);_r.color_ramp.elements[1].position=.8;_n.links.new(_n.nodes['Image Texture'].outputs[0],_r.inputs[0]);_n.links.new(_r.outputs[0],_n.nodes['Principled BSDF'].inputs['Base Color'])
    seg,prof=360,64;o=bant(1,.065,.27,3.4,SARI,seg=seg,prof=prof);me=o.data;me.materials.append(YZ);uv=me.uv_layers.new(name='UV')
    for p in me.polygons:
        c=p.center;rr=math.hypot(c.x,c.y)
        ic=rr<1.012 and abs(c.z)<.235
        if ic:p.material_index=1
        for l in p.loop_indices:
            v=me.vertices[me.loops[l].vertex_index].co;a=math.atan2(v.y,v.x)
            if c.x<0 and abs(c.y)<.05 and a<0 and c.y>0:a+=2*math.pi
            uv.data[l].uv=(.5+(a-math.radians(90))/math.radians(150),.5+v.z/.48)
    # yazı yalnız arka iç yüzde: dışındaki yerlerde resim beyaz kenarını uzatır
    YZ.node_tree.nodes['Image Texture'].extension='EXTEND'
    o.matrix_world=Matrix.Translation((0,1.055,0))@Matrix.Rotation(math.radians(0),4,'X');o.matrix_world=Matrix.Translation((0,.27,0))@Matrix.Rotation(-math.pi/2,4,'X')
    bak((0,2.9,5.2),(0,.27,-.45),98,3.2,(0,.3,-1.0));orta(W,Hh,.1)
elif AD=='zincir':
    zemin(tur='kadife',puruz=.6,renk=(.013,.011,.0095));isiklar();W,Hh=900,640
    P=[];
    for i in range(150):
        u=i/149;a=u*4.6*math.pi;r=.30+1.15*u;P.append((r*math.cos(a)*1.15,.05+.004*math.sin(a*3),r*math.sin(a)*.95))
    P+=[(1.95,.05,.55),(2.5,.05,1.2)];zincir(egri(P,1600),SARI,.17,.030)
    bpy.ops.mesh.primitive_torus_add(major_radius=.20,minor_radius=.032,major_segments=72,minor_segments=16,rotation=(math.pi/2,0,0),location=(-.02,.05,.10));C.object.data.materials.append(SARI);bpy.ops.object.shade_smooth()
    bak((-.8,4.0,5.4),(.05,.02,.10),92,3.2,(0,.05,.5));orta(W,Hh,.1)
elif AD=='parilti':
    zemin();isiklar();W,Hh=900,640;k=yuz();tasim(k,(0,0,0),(.62,.35,.03));bak((0,6.2,8.6),(.02,1.10,.80),132,8,(0,1.3,1.0));orta(W,Hh,-.25)
elif AD=='vitrin':
    W,Hh=1700,1000;zemin(tur='kadife',puruz=.7,renk=(.012,.010,.009));isiklar(1.05)
    km=bpy.data.materials.new('kadife');km.use_nodes=True;b=km.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.030,.022,.017,1);b.inputs['Roughness'].default_value=.85;b.inputs['Sheen Weight'].default_value=.8;b.inputs['Sheen Tint'].default_value=(.75,.58,.42,1);b.inputs['Sheen Roughness'].default_value=.35;b.inputs['Specular IOR Level'].default_value=.08
    for r in range(5):   # yuvarlak kadife sıralar
        bpy.ops.mesh.primitive_cylinder_add(radius=.52,depth=15,vertices=96,rotation=(0,math.pi/2,0),location=(0,.10,2.1-r*1.12));bpy.ops.object.shade_smooth();C.object.data.materials.append(km)
    M=[SARI,BEYAZ,ROSE,SARI,SARI,BEYAZ]
    for r in range(4):
        for q in range(-4,5):
            z=1.54-r*1.12;x=q*1.55+(.77 if r%2 else 0);t=(r*3+q*5)%6;mt=M[(r*2+q)%6];rz=random.uniform(-.05,.05)
            if t in(0,2,3):k=yuz(mt);tasim(k,(x,.60,z),(-.10,rz+random.uniform(-.12,.12),0),.62)
            elif t==1:o=bant(1,.07,.24,2.8,mt);o.matrix_world=Matrix.Translation((x,.60,z))@Matrix.Rotation(rz,4,'Y')@Matrix.Rotation(-.10,4,'X')@Matrix.Scale(.60,4)
            elif t==4:o=bant(1,.07,.26,3.4,mt,MAT if mt==SARI else None,kenar=.8);o.matrix_world=Matrix.Translation((x,.60,z))@Matrix.Rotation(rz,4,'Y')@Matrix.Rotation(-.10,4,'X')@Matrix.Scale(.60,4)
            else:o=burma(1,.085,3,20,mt);o.matrix_world=Matrix.Translation((x,.60,z))@Matrix.Rotation(-.10,4,'X')@Matrix.Scale(.60,4)
    bak((-2.2,4.6,7.4),(.25,.75,-.25),62,2.0,(-.3,1.3,1.0));orta(W,Hh,.15)
import os
KARE=int(sys.argv[4]);OW,OH=int(sys.argv[5]),int(sys.argv[6]);GENLIK=math.radians(float(sys.argv[7]));R=C.scene.render;R.resolution_x=OW;R.resolution_y=OH;R.image_settings.color_mode='RGB'
KU=[o for o in bpy.data.objects if o.name.startswith('kutu')];KM0=[o.matrix_world.copy() for o in KU];D=HH+'v-'+AD;os.makedirs(D,exist_ok=True)
IORS=(2.408,2.42,2.436) if AD=='vitrin' else (2.42,)
for f in range(KARE):
    son='%s/%03d.png'%(D,f)
    if os.path.exists(son):continue
    q=-math.cos(f/(KARE-1)*math.pi);Rm=Matrix.Rotation(GENLIK*q,4,'Y')
    for o,m in zip(KU,KM0):o.matrix_world=Rm@m
    R.image_settings.file_format='OPEN_EXR';R.image_settings.color_depth='32';G=None
    for k,i in enumerate(IORS):
        CAM.inputs['IOR'].default_value=i;R.filepath=HH+'gv-%s.exr'%AD;bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(R.filepath);a=np.empty(len(im.pixels),'f');im.pixels.foreach_get(a);a=a.reshape(-1,4);bpy.data.images.remove(im)
        if G is None:G=a.copy()
        else:G[:,k]=a[:,k]
    im=bpy.data.images.new('son',OW,OH,float_buffer=True);im.colorspace_settings.name='Linear Rec.709';im.pixels.foreach_set(G.ravel());R.image_settings.file_format='PNG';R.image_settings.color_depth='8';im.save_render(son,scene=C.scene);bpy.data.images.remove(im)
print('SURE video',AD)
