# zeytinyağı örneğinin sahnesi: boyalı tahtada zeytin dalı ve bir tabak yağ.
# bpyenv/bin/python zeytin.py d|m k|w|c|i tahta.png cikti.png [örnek] [ölçek] [x0,y0,x1,y1]   k: kara zeytin + yeşil yağ, w: ak zeytin + altın yağ, c: zeytin koordinatı, i: kimlik ve yağ maskesi
import bpy,sys,math,random
from mathutils import Vector,Matrix
MO,GE,TA,CIK=sys.argv[1:5];N=int(sys.argv[5]) if len(sys.argv)>5 else 64;KU=float(sys.argv[6]) if len(sys.argv)>6 else 1
random.seed(11);R=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data;W=GE=='w';VERI=GE in 'ci'
def mal(ad,renk=(.5,.5,.5),puruz=.5,**k):
    m=D.materials.new(ad);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=puruz
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree.nodes,m.node_tree.links,b
def yay(ad,renk):
    m=D.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;n.clear();e=n.new('ShaderNodeEmission');o=n.new('ShaderNodeOutputMaterial');m.node_tree.links.new(e.outputs[0],o.inputs[0]);e.inputs[0].default_value=(*renk,1);return m,n,m.node_tree.links,e
def ekle(ad,v,f,m,uv=None):
    q=D.meshes.new(ad);q.from_pydata(v,[],f);q.materials.append(m);o=D.objects.new(ad,q);S.collection.objects.link(o)
    for p in q.polygons:p.use_smooth=True
    if uv:
        l=q.uv_layers.new(name='UVMap')
        for i,a in enumerate(q.loops):l.data[i].uv=uv[a.vertex_index]
    return o
KARA=yay('kara',(0,0,0))[0]
# tahta
mt,n,l,b=mal('tahta',puruz=.62);t=n.new('ShaderNodeTexImage');t.image=D.images.load(TA);tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],t.inputs[0])
mp.inputs['Scale'].default_value=(1/81,1/54,1) if MO=='d' else (1/120,1/80,1);mp.inputs['Location'].default_value=(.42,.315,0) if MO=='d' else (.55,.297,0)
hs=n.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=1.75;hs.inputs['Value'].default_value=.92;l.new(t.outputs[0],hs.inputs['Color'])
mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;mx.inputs[7].default_value=(.62,.86,1,1);l.new(hs.outputs[0],mx.inputs[6]);l.new(mx.outputs[2],b.inputs['Base Color'])
bw=n.new('ShaderNodeRGBToBW');l.new(t.outputs[0],bw.inputs[0]);u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=.55;u.inputs['Distance'].default_value=.12;l.new(bw.outputs[0],u.inputs['Height']);l.new(u.outputs[0],b.inputs['Normal'])
ekle('masa',[(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],KARA if VERI else mt)
# yaprak
my,n,l,b=mal('yaprak',puruz=.42,Specular_IOR_Level=.45,Transmission_Weight=0.);uv=n.new('ShaderNodeUVMap');sx=n.new('ShaderNodeSeparateXYZ');l.new(uv.outputs[0],sx.inputs[0])
ab=n.new('ShaderNodeMath');ab.operation='ABSOLUTE';l.new(sx.outputs[0],ab.inputs[0]);cr=n.new('ShaderNodeValToRGB');l.new(ab.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(.30,.34,.14,1);e[0].position=.03;e[1].color=(.050,.088,.030,1);e[1].position=.10
no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.6;no.inputs['Detail'].default_value=5;oi=n.new('ShaderNodeObjectInfo');g=n.new('ShaderNodeTexCoord');l.new(g.outputs['Object'],no.inputs['Vector']);h=n.new('ShaderNodeHueSaturation');l.new(cr.outputs[0],h.inputs['Color']);mr=n.new('ShaderNodeMapRange');mr.inputs[3].default_value=.65;mr.inputs[4].default_value=1.5;l.new(oi.outputs['Random'],mr.inputs[0]);l.new(mr.outputs[0],h.inputs['Value'])
bf=n.new('ShaderNodeNewGeometry');mm=n.new('ShaderNodeMix');mm.data_type='RGBA';l.new(bf.outputs['Backfacing'],mm.inputs[0]);l.new(h.outputs[0],mm.inputs[6]);mm.inputs[7].default_value=(.30,.35,.25,1);l.new(mm.outputs[2],b.inputs['Base Color'])
bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.12;bu.inputs['Distance'].default_value=.05;l.new(no.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal'])
tr=n.new('ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=(.30,.42,.06,1);ms=n.new('ShaderNodeMixShader');ms.inputs[0].default_value=.16;o=n['Material Output'];l.new(b.outputs[0],ms.inputs[1]);l.new(tr.outputs[0],ms.inputs[2]);l.new(ms.outputs[0],o.inputs[0])
md=mal('dal',(.23,.19,.12),.75)[0];ms_=mal('sap',(.20,.26,.09),.5)[0]
def yaprak(P,yon,boy,en,yat,kal,ters=0):
    v=[];f=[];u=[];nx,ny=22,8;bk=R(-.35,.35);kv=R(.06,.22)
    for i in range(nx+1):
        a=i/nx;w=en*.5*(abs(math.sin(math.pi*a**.86))**.80)*(1-.25*a)+.03*(1-a)
        for j in range(ny+1):
            s=j/ny*2-1;v.append((a*boy,s*w+bk*math.sin(a*2.2)*.9,abs(s)**1.6*w*.38+kal*math.sin(a*math.pi*.9)-kv*boy*a*a+.05*math.sin(a*9+bk*20)*s));u.append((s,a))
    for i in range(nx):
        for j in range(ny):a=i*(ny+1)+j;f.append((a,a+ny+1,a+ny+2,a+1))
    M=Matrix.Translation(P)@Matrix.Rotation(yon,4,'Z')@Matrix.Rotation(-yat,4,'Y')@Matrix.Rotation(R(-.45,.45)+(math.pi if ters else 0),4,'X')
    if sum(any(((M@Vector(q)).xy-c.xy).length<e*.86 for c,e in ZE) for q in v)>len(v)*ORT[0]:return None
    for q in v:
        q=M@Vector(q)
        if q.z<.06 or any((q-c).length<e*1.32 for c,e in ZE) or (Vector((q.x-TB[0],q.y-TB[1])).length<TR+.25 and q.z<2.2):return None
    o=ekle('y',v,f,KARA if VERI else my,u);o.matrix_world=M
    so=o.modifiers.new('s','SOLIDIFY');so.thickness=.03;sb=o.modifiers.new('b','SUBSURF');sb.levels=sb.render_levels=1
    return o
def boru(P,r0,r1,m):
    c=D.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=5;p=c.splines.new('NURBS');p.points.add(len(P)-1);p.use_endpoint_u=True;p.order_u=3
    for i,q in enumerate(P):p.points[i].co=(*q,1);p.points[i].radius=r0+(r1-r0)*i/(len(P)-1)
    c.materials.append(KARA if VERI else m);o=D.objects.new('c',c);S.collection.objects.link(o)
# zeytin
mz,n,l,b=mal('zeytin',(.8,.8,.8) if W else (0,0,0),.30,Specular_IOR_Level=.5,Coat_Weight=.25,Coat_Roughness=.12);no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.7;no.inputs['Detail'].default_value=7;no.inputs['Roughness'].default_value=.62;g=n.new('ShaderNodeTexCoord');l.new(g.outputs['Object'],no.inputs['Vector'])
bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.20;bu.inputs['Distance'].default_value=.05;l.new(no.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal']);rr=n.new('ShaderNodeMapRange');rr.inputs[1].default_value=.35;rr.inputs[2].default_value=.68;rr.inputs[3].default_value=.20;rr.inputs[4].default_value=.46;l.new(no.outputs[0],rr.inputs[0]);l.new(rr.outputs[0],b.inputs['Roughness'])
sayac=[0];ZE=[];ORT=[.05]
def zeytin(P,yon,yat,r):
    sayac[0]+=1;k=sayac[0];v=[];f=[];A,B=40,26
    for j in range(B+1):
        a=math.pi*j/B;x=-math.cos(a)
        for i in range(A):
            t=2*math.pi*i/A;q=abs(math.sin(a))**.94*(1-.07*x)*(1+.012*math.sin(3*t+k));v.append((x*1.36+(.10*max(0,x)**9),math.cos(t)*q,math.sin(t)*q))
    for j in range(B):
        for i in range(A):f.append((j*A+i,j*A+(i+1)%A,(j+1)*A+(i+1)%A,(j+1)*A+i))
    ZE.extend((Vector(P)+Matrix.Rotation(yon,4,'Z')@Vector((x*r,0,0)),r) for x in(-.45,0,.45))
    if GE=='c':
        m,n,l,e=yay('kz',(0,0,0));g=n.new('ShaderNodeTexCoord');q=n.new('ShaderNodeVectorMath');q.operation='MULTIPLY_ADD';q.inputs[1].default_value=(1/3.2,1/3.2,1/3.2);q.inputs[2].default_value=(.5,.5,.5);l.new(g.outputs['Object'],q.inputs[0]);l.new(q.outputs[0],e.inputs[0])
    elif GE=='i':m=yay('iz',(k/16,0,1))[0]
    else:m=mz
    o=ekle('z',v,f,m);o.matrix_world=Matrix.Translation(P)@Matrix.Rotation(yon,4,'Z')@Matrix.Rotation(yat,4,'Y')@Matrix.Rotation(R(0,6),4,'X')@Matrix.Scale(r,4)
# dal: kök noktalarından geçen eğri
if MO=='d':KOK=[(23,12.5,2.2),(18,9.4,2.0),(13.5,6.6,1.6),(9.5,3.5,1.25),(6.2,-.3,1.0),(3.6,-3.6,.8)];TB=(14.2,-5.4);TR=4.7;SER=[(5.7,-7.4,.4),(7.9,-8.5,2.4),(3.2,-10.4,1.3),(20.6,-9.6,2.7)]
else:KOK=[(12,8.6,2.2),(8.4,6.6,2.0),(4.9,4.0,1.6),(1.6,1.6,1.25),(-1.4,-1.2,1.0),(-3.6,-4.2,.8)];TB=(3.9,-6.6);TR=4.1;SER=[(-3.4,-8.6,.4),(-1.5,-10.1,2.4),(-6.4,-8.2,1.2)]
KV=[Vector(p) for p in KOK]
def nokta(t):
    s=t*(len(KV)-1);i=min(len(KV)-2,int(s));f=s-i;p=[KV[max(0,i-1)],KV[i],KV[i+1],KV[min(len(KV)-1,i+2)]]
    return .5*((2*p[1])+(p[2]-p[0])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(3*p[1]-p[0]-3*p[2]+p[3])*f**3)
boru([tuple(nokta(i/24)) for i in range(25)],.30,.10,md)
Z=[]
for t,s,uz in ((.27,1,2.2),(.38,-1,2.2),(.45,1,2.6),(.52,-1,2.5),(.60,1,2.4),(.67,-1,2.2),(.74,1,2.5),(.82,-1,2.1),(.90,1,1.9),(.99,-1,1.5),(1.0,1,1.8)):
    p=nokta(t);d=(nokta(min(1,t+.02))-nokta(t-.02));y=math.atan2(d.y,d.x);a=y+s*R(.75,1.1);r=R(.88,1.05);Z.append([p,Vector((p.x+math.cos(a)*uz,p.y+math.sin(a)*uz)),a,r])
for _ in range(80):
    for i in range(len(Z)):
        for j in range(i):
            d=Z[i][1]-Z[j][1];m=(Z[i][3]+Z[j][3])*1.14
            if 0<d.length<m:d=d.normalized()*(m-d.length)*.5;Z[i][1]+=d;Z[j][1]-=d
        d=Z[i][1]-Vector(TB)
        if d.length<TR+1.5:Z[i][1]+=d.normalized()*(TR+1.5-d.length)
for p,q,a,r in Z:
    yat=R(.05,.22);z=r*1.0+.12;zeytin((q.x,q.y,z),a,yat,r);u=Vector((q.x-math.cos(a)*r*1.34,q.y-math.sin(a)*r*1.34,z+math.sin(yat)*r*1.3));boru([tuple(p),((p.x*.55+u.x*.45),(p.y*.55+u.y*.45),max(p.z,u.z)+.25),tuple(u)],.075,.06,ms_)
for x,y,a in SER:zeytin((x,y,1.0),a,.04,R(1.0,1.12))
def cift(p,y,t,boy=1):
    for s in (1,-1):
        for _ in range(90):
            ORT[0]=.02 if _<60 else .12
            if yaprak(p+Vector((0,0,.10)),y+s*R(.40,1.15),R(4.9,7.1)*(1-.25*t)*boy,R(1.0,1.36),R(-.05,.95),R(.2,.6),R(0,1)<.36):break
t=.06
while t<1.0:
    p=nokta(t);d=(nokta(min(1,t+.02))-nokta(max(0,t-.02)));cift(p,math.atan2(d.y,d.x),t);t+=R(.050,.066)
for t0,s,bo in ((.18,-1,5.2),(.34,1,5.0),(.60,1,3.6)): # yan sürgünler
    p=nokta(t0);d=(nokta(t0+.02)-nokta(t0-.02));y=math.atan2(d.y,d.x)+s*.75;P=[p+Vector((math.cos(y+s*.05*i)*bo*i/5,math.sin(y+s*.05*i)*bo*i/5,.5*math.sin(i/5*2.6)+.9*i/5)) for i in range(6)];boru([tuple(q) for q in P],.13,.05,md)
    for i in (1.5,2.6,3.6,4.5):q=P[int(i)].lerp(P[min(5,int(i)+1)],i%1);cift(q,y+s*.05*i,.5+i*.08,.85)
    for a in(-.3,.3):yaprak(P[5],y+s*.25+a,R(3.2,4.2),.95,R(.05,.35),.3)
for s in (-.35,.05,.4):
    for _ in range(20):
        if yaprak(nokta(1),math.atan2(-3.3,-2.6)+s+R(-.1,.1),R(3.6,4.8),1.0,R(.0,.6),.3,s>.3):break
# tabak ve yağ
def donel(prof,m,ad,ort,seg=160):
    v=[];f=[]
    for r,z in prof:
        for i in range(seg):a=2*math.pi*i/seg;v.append((ort[0]+r*math.cos(a),ort[1]+r*math.sin(a),z))
    for j in range(len(prof)-1):
        for i in range(seg):f.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    return ekle(ad,v,f,m)
T=TR;ic=[(.001,.42),(.35*T,.44),(.58*T,.55),(.76*T,.82),(.90*T,1.24),(.975*T,1.60),(1.0*T,1.70)];dis=[(1.015*T,1.68),(1.0*T,1.55),(.90*T,1.05),(.74*T,.58),(.58*T,.26),(.52*T,.02),(.50*T,.0),(.46*T,.10),(.001,.12)]
def yumus(P,k=8):
    P=[Vector(p) for p in P];o=[]
    for i in range(len(P)-1):
        p=[P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]]
        for j in range(k):f=j/k;q=.5*((2*p[1])+(p[2]-p[0])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(3*p[1]-p[0]-3*p[2]+p[3])*f**3);o.append((max(.001,q.x),q.y))
    return o+[tuple(P[-1])]
mk,n,l,b=mal('tabak',(.78,.75,.68),.26,Coat_Weight=.4,Coat_Roughness=.08);no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.2;no.inputs['Detail'].default_value=8;g=n.new('ShaderNodeTexCoord');l.new(g.outputs['Object'],no.inputs['Vector']);sp=n.new('ShaderNodeTexVoronoi');sp.inputs['Scale'].default_value=3.2;l.new(g.outputs['Object'],sp.inputs['Vector'])
be=n.new('ShaderNodeMapRange');be.inputs[1].default_value=.035;be.inputs[2].default_value=.06;l.new(sp.outputs['Distance'],be.inputs[0]);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.20,.12,.06,1);mx.inputs[7].default_value=(.78,.75,.68,1);l.new(be.outputs[0],mx.inputs[0]);l.new(mx.outputs[2],b.inputs['Base Color'])
bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.15;bu.inputs['Distance'].default_value=.08;l.new(no.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal'])
donel(yumus(ic)+yumus(dis),KARA if VERI else mk,'tabak',TB)
YZ=1.13;yr=.868*T
if VERI:donel([(.001,YZ+.01),(yr,YZ+.01)],yay('ym',(0,1,0) if GE=='i' else (0,0,0))[0],'yag',TB)
else: # yağ: kapalı hacim, soğurmalı
    mo=D.materials.new('yag');mo.use_nodes=True;n=mo.node_tree.nodes;l=mo.node_tree.links;n.clear();g=n.new('ShaderNodeBsdfPrincipled');g.inputs['Transmission Weight'].default_value=1;g.inputs['Roughness'].default_value=.0;g.inputs['IOR'].default_value=1.467;g.inputs['Base Color'].default_value=(1,1,1,1);va=n.new('ShaderNodeVolumeAbsorption');va.inputs[0].default_value=(.99,.875,0,1) if W else (.80,.915,0,1);va.inputs[1].default_value=2.3;o=n.new('ShaderNodeOutputMaterial');l.new(g.outputs[0],o.inputs[0]);l.new(va.outputs[0],o.inputs[1])
    donel([(.001,YZ),(yr*.5,YZ),(yr*.94,YZ+.004),(yr*.985,YZ+.02),(yr,YZ+.05)]+[(x,z-.012) for x,z in reversed(yumus(ic)) if x<yr*.995],mo,'yag',TB)
    import bmesh;q=D.objects['yag'].data;B=bmesh.new();B.from_mesh(q);bmesh.ops.recalc_face_normals(B,faces=B.faces);B.to_mesh(q)
# ışık
WO=D.worlds.new('w');S.world=WO;WO.use_nodes=True;bg=WO.node_tree.nodes['Background'];bg.inputs[0].default_value=(.62,.78,1,1);bg.inputs[1].default_value=0 if VERI else .42
if not VERI:
    su=D.lights.new('g','SUN');su.energy=3.6;su.angle=.045;su.color=(1,.90,.74);o=D.objects.new('g',su);S.collection.objects.link(o);o.rotation_euler=Vector((.75,-.52,-.86)).to_track_quat('-Z','Y').to_euler()
    a=D.lights.new('p','AREA');a.energy=900;a.size=9;a.color=(1,.97,.92);o=D.objects.new('p',a);S.collection.objects.link(o);o.location=(-6,20,17);o.rotation_euler=(Vector((8,-3,0))-o.location).to_track_quat('-Z','Y').to_euler()
c=D.cameras.new('c');o=D.objects.new('c',c);S.collection.objects.link(o);S.camera=o;c.lens=70
if MO=='d':h=Vector((3.4,-1.2,0));u=66;c.sensor_width=36
else:h=Vector((-.1,-1.4,0));u=84;c.sensor_fit='HORIZONTAL';c.sensor_width=15.6
el=math.radians(63);o.location=h+Vector((0,-math.cos(el)*u,math.sin(el)*u));o.rotation_euler=(h-o.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';S.cycles.samples=1 if VERI else N;S.cycles.use_denoising=not VERI;S.cycles.max_bounces=10;S.cycles.transmission_bounces=8;S.cycles.caustics_refractive=True;S.cycles.blur_glossy=.5;S.cycles.sample_clamp_indirect=6
if VERI:S.cycles.pixel_filter_type='BOX' if False else 'BLACKMAN_HARRIS';S.cycles.filter_width=.01
S.view_settings.view_transform='Raw';S.render.resolution_x,S.render.resolution_y=(1920,1200) if MO=='d' else (900,1800);S.render.resolution_percentage=int(100*KU);S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='16';S.render.filepath=CIK;S.render.threads_mode='AUTO'
if len(sys.argv)>7: # yalnız bir bölge: x0,y0,x1,y1 (0..1, üstten)
    x0,y0,x1,y1=map(float,sys.argv[7].split(','));r=S.render;r.use_border=r.use_crop_to_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,1-y1,1-y0
bpy.ops.render.render(write_still=True)
