"""Sürücü kursu: direksiyon simidi (karşıdan, saydam). python uret/direksiyon.py <px> <spp> -> /tmp/ey/yp/kurs/direksiyon.png"""
import bpy,sys,math,numpy as np
K='/tmp/ey/yp/kurs/';PX,SPP=int(sys.argv[1]),int(sys.argv[2]);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
def mal(n,renk,r=.5,m=0,**k):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return M,b
def puruz(M,b,olc,guc,tip='VORONOI'):
    N=M.node_tree;t=N.nodes.new('ShaderNodeTexVoronoi' if tip=='VORONOI' else 'ShaderNodeTexNoise');t.inputs['Scale'].default_value=olc;c=N.nodes.new('ShaderNodeTexCoord');N.links.new(c.outputs['Object'],t.inputs['Vector']);u=N.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=guc;u.inputs['Distance'].default_value=.002;N.links.new(t.outputs[0],u.inputs['Height']);N.links.new(u.outputs[0],b.inputs['Normal'])
deri,b=mal('deri',(.022,.022,.024),.42,Specular_IOR_Level=.45);puruz(deri,b,420,.35)
pl,b=mal('pl',(.030,.031,.033),.55);puruz(pl,b,900,.25)
gri,_=mal('gri',(.42,.43,.45),.28,1);ip,_=mal('ip',(.55,.03,.035),.8);krm,_=mal('krom',(.75,.76,.78),.12,1)
R=1.0;rr=.088
def ag(V,F,M,ad,puruzsuz=1,sub=0):
    me=bpy.data.meshes.new(ad);me.from_pydata([tuple(v) for v in V],[],F);me.materials.append(M);o=bpy.data.objects.new(ad,me);C.objects.link(o)
    if puruzsuz:me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    if sub:m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=sub
    return o
# simit: iç yanı basık, 10-2 yönünde parmak yeri
n,k=360,40;V=[]
for i in range(n):
    a=2*math.pi*i/n;par=.010*sum(math.exp(-((math.degrees(math.atan2(math.sin(a-q),math.cos(a-q)))/13)**2)) for q in (math.radians(35),math.radians(145)))
    yas=max(0,-math.sin(a)-.93)*.55
    for j in range(k):
        t=2*math.pi*j/k;r=rr+par*(1+.5*math.cos(t+math.pi));x=(R-yas)+r*math.cos(t)*1.0;V.append((x*math.cos(a),x*math.sin(a),r*1.16*math.sin(t)))
F=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)];ag(V,F,deri,'simit')
# iç dikiş
for i in range(300):
    a=2*math.pi*i/300
    if i%2:continue
    x=R-max(0,-math.sin(a)-.93)*.55-rr*.86-.012*sum(math.exp(-((math.degrees(math.atan2(math.sin(a-q),math.cos(a-q)))/13)**2)) for q in (math.radians(35),math.radians(145)));cu=bpy.data.curves.new('d','CURVE');cu.dimensions='3D';cu.bevel_depth=.0052;sp=cu.splines.new('POLY');sp.points.add(2)
    for q,(da,dx,z) in enumerate(((0,-.004,.052),(.008,.004,.062),(.016,.012,.066))):sp.points[q].co=((x+dx)*math.cos(a+da),(x+dx)*math.sin(a+da),z,1)
    cu.materials.append(ip);C.objects.link(bpy.data.objects.new('d',cu))
# göbek + kollar: 2B şekil, kabartılı
import cv2
T=520;g=int(2.1*T);X=(np.arange(g)+.5)/T-1.05;XX,YY=np.meshgrid(X,X);pk=lambda P:np.round(np.array([[(x+1.05)*T,(y+1.05)*T] for x,y in P])*16).astype('i4')
def sek(P,y):
    M=np.zeros((g,g),'u1')
    for p in P:cv2.fillPoly(M,[pk(p)],255,cv2.LINE_AA,4)
    s=y*T;M=np.clip((cv2.GaussianBlur(M.astype('f4')/255,(0,0),s)-.5)*s*1.2+.5,0,1);return M
def kabart(M,h,yv,z0,mt,ad,cukur=0):
    d=cv2.GaussianBlur(cv2.distanceTransform((M>.5).astype('u1'),cv2.DIST_L2,0),(0,0),2)/T;t=np.clip(1-d/yv,0,1);Z=z0+h*np.sqrt(np.clip(1-t*t,0,1))-cukur*np.clip(d-.0,0,.5)
    st=1;Mk=(M>.5)[::st,::st];ix=-np.ones(Mk.shape,'i8');ix[Mk]=np.arange(Mk.sum());V=np.c_[XX[::st,::st][Mk],YY[::st,::st][Mk],Z[::st,::st][Mk]]
    q=np.stack([ix[:-1,:-1],ix[:-1,1:],ix[1:,1:],ix[1:,:-1]],-1).reshape(-1,4);q=q[(q>=0).all(1)];ag(V,[tuple(map(int,a)) for a in q],mt,ad)
kol=[[(-.99,.135),(-.40,.19),(.40,.19),(.99,.135),(.99,-.105),(.42,-.20),(-.42,-.20),(-.99,-.105)],[(-.17,-.20),(.17,-.20),(.095,-.99),(-.095,-.99)]]
kabart(sek(kol,.035),.075,.07,-.10,pl,'kol')
gumus=[[(-.93,.075),(-.52,.118),(-.52,-.085),(-.93,-.050)],[(.93,.075),(.52,.118),(.52,-.085),(.93,-.050)],[(-.055,-.50),(.055,-.50),(.040,-.93),(-.040,-.93)]];kabart(sek(gumus,.018),.030,.022,-.035,gri,'gumus')
gob=[[(-.40,.24),(-.30,.335),(.30,.335),(.40,.24),(.415,-.10),(.30,-.33),(.13,-.43),(-.13,-.43),(-.30,-.33),(-.415,-.10)]];kabart(sek(gob,.05),.105,.10,-.055,pl,'gobek',.06)
# düğmeler
for s_ in (-1,1):
    for (x,y,a,c) in ((.63,.035,.062,.030),(.63,-.035,.062,.030),(.78,0,.042,.046)):
        d_=[[(s_*x-a,y-c),(s_*x+a,y-c),(s_*x+a,y+c),(s_*x-a,y+c)]];kabart(sek(d_,.010),.022,.012,-.012,deri,'dg')
# amblem: yol (sade)
o=[];bpy.ops.mesh.primitive_torus_add(location=(0,-.03,.050),major_radius=.098,minor_radius=.008,major_segments=96);bpy.context.object.data.materials.append(krm);bpy.ops.object.shade_smooth()
kabart(sek([[(-.052,-.092),(-.016,-.092),(-.008,.032),(-.022,.032)],[(.052,-.092),(.016,-.092),(.008,.032),(.022,.032)]],.003),.010,.006,.050,krm,'yol')
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,.92,1);W.node_tree.nodes['Background'].inputs[1].default_value=.55
def isik(x,y,z,e,b_,renk=(1,1,1)):
    l=bpy.data.lights.new('i','AREA');l.energy=e;l.size=b_;l.color=renk;o=bpy.data.objects.new('i',l);o.location=(x,y,z);from mathutils import Vector;o.rotation_euler=Vector((x,y,z)).to_track_quat('Z','Y').to_euler();C.objects.link(o)
isik(0,3.2,2.6,170,2.2);isik(-3,.5,3,45,2,(.9,.95,1))
ca=bpy.data.cameras.new('c');ca.type='ORTHO';ca.ortho_scale=2.24;o=bpy.data.objects.new('c',ca);o.location=(0,0,6);C.objects.link(o);S.camera=o
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.render.film_transparent=True;S.render.resolution_x=S.render.resolution_y=PX;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.5;S.render.image_settings.color_mode='RGBA';S.render.filepath=K+'direksiyon.png';bpy.ops.render.render(write_still=True);print('tamam')
