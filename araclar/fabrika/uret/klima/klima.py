"""Klima: duvar tipi iç ünite. oda: fotoğrafın çözülmüş perspektifinden, gölgesiyle; urun: stüdyo.
Çalıştırma: /tmp/ey/bpyenv/bin/python klima.py oda|urun <çıktı.png> <ölçek/genişlik> <örnek>"""
import bpy,sys,math,os
from mathutils import Vector,Matrix
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import geo
MOD,OUT,OL,SP=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;R=S.render;R.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=SP;C.use_denoising=True;C.max_bounces=6
R.threads_mode='FIXED';R.threads=4;S.view_settings.view_transform='Standard';R.film_transparent=True;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';R.filepath=OUT
def srgb(h):return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5))
def mat(ad,renk,ro=.4,coat=0,cr=.05,em=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;I=m.node_tree.nodes['Principled BSDF'].inputs
    I['Base Color'].default_value=(*renk,1);I['Roughness'].default_value=ro;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=cr
    if em:I['Emission Color'].default_value=(*renk,1);I['Emission Strength'].default_value=em
    return m
BE=mat('beyaz',srgb('#F6F5F2'),.34,.45,.12);GR=mat('gri',srgb('#8E9195'),.5);KA=mat('kara',(.018,.019,.022),.6);MT=mat('metal',srgb('#B9BCC0'),.32);IS=mat('isik',(1,1,1),.5,em=1.6)
G=.88                                            # genişlik (m); profil: d = duvardan uzaklık, z = yükseklik
def egri(P,n=8):                                  # köşeleri yuvarlatılmış çokgen: (d,z,yarıçap)
    Q=[]
    for i,(x,y,r) in enumerate(P):
        p=Vector((x,y));a=Vector(P[i-1][:2])-p;b=Vector(P[(i+1)%len(P)][:2])-p
        if r==0:Q.append(p);continue
        a.normalize();b.normalize();t=r;p0=p+a*t;p1=p+b*t
        for k in range(n+1):
            u=k/n;Q.append(p0*(1-u)**2+p*2*u*(1-u)+p1*u*u)
    return Q
def cek(ad,P,x0,x1,m,bv=0,seg=3,ic=None,icm=None):
    n=len(P);v=[(x,-p.x,p.y) for x in(x0,x1) for p in P];f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
    me=bpy.data.meshes.new(ad);me.from_pydata(v,[],f);me.materials.append(m)
    if icm:me.materials.append(icm)
    o=bpy.data.objects.new(ad,me);S.collection.objects.link(o);import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    for q in me.polygons:q.use_smooth=len(q.vertices)==4
    if ic:
        for i in ic:me.polygons[i].material_index=1
    if bv:b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=math.radians(50);o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
dis=[(0,.012,.01),(0,.292,.006),(.150,.292,.031),(.206,.262,.031),(.206,.088,.030),(.150,.010,.030)]
P=egri(dis);parca=[]
def loft(ad,P,L,m):                               # uçları yuvarlatılmış yan kapak: (x, ölçek) kesitleri
    c=Vector((.09,.152));n=len(P);v=[(x,-(c.x+(p.x-c.x)*t),c.y+(p.y-c.y)*t) for x,t in L for p in P];f=[]
    for k in range(len(L)-1):f+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
    f+=[tuple(range(n)),tuple(range((len(L)-1)*n,len(L)*n))];me=bpy.data.meshes.new(ad);me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new(ad,me);S.collection.objects.link(o)
    import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    for q in me.polygons:q.use_smooth=len(q.vertices)==4
    return o
r=.012;K=[(r*(1-math.sin(t*math.pi/12)),1-(r*(1-math.cos(t*math.pi/12)))/.11) for t in range(7)]
for sg in(-1,1):parca.append(loft('yan',P,[(sg*(G/2-.034),.996),(sg*(G/2-.035),1)]+[(sg*(G/2-x),t) for x,t in K],BE))
# orta gövde: ağız kısmı içeri girintili
Q=egri([(0,.012,0),(0,.292,.006),(.150,.292,.031),(.206,.262,.031),(.206,.094,.006),(.188,.092,0),(.150,.112,.02),(.075,.050,.02),(.098,.012,0)]);n0=len(Q)
o=cek('govde',Q,-G/2+.0325,G/2-.0325,BE);o.data.materials.append(KA)
for p in o.data.polygons:
    c=p.center
    if len(p.vertices)==4 and -c.y<.1885 and -c.y>.06 and c.z<.125 and c.z>.013:p.material_index=1
parca.append(o)
# ağız içi dikey kanatçıklar ve açık yatay kanat
for i in range(17):
    x=-G/2+.07+i*(G-.14)/16;parca.append(cek('kan',[Vector((.105,.056)),Vector((.168,.098)),Vector((.172,.072)),Vector((.125,.034))],x-.0008,x+.0008,GR))
a=math.radians(-33);hx,hz=.112,.014;L=.092;kp=[]
for k in range(9):
    u=k/8*L;kp.append(Vector((hx+u*math.cos(a)+math.sin(k/8*math.pi)*.006,hz+u*math.sin(a)-.0*k+ .0)))
kp=kp+[Vector((p.x+.0018,p.y+.0042)) for p in kp[::-1]]
parca.append(cek('kanat',kp,-G/2+.038,G/2-.038,BE,.0016,2))
parca.append(cek('serit',[Vector((.205,.1085)),Vector((.205,.1105)),Vector((.2064,.1105)),Vector((.2064,.1085))],-G/2+.034,G/2-.034,MT))
def alan(ad,yer,hedef,w,h,guc,renk=(1,1,1)):
    l=bpy.data.lights.new(ad,'AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=guc;l.color=renk;o=bpy.data.objects.new(ad,l);S.collection.objects.link(o);o.location=yer;o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler();return o
cam=bpy.data.objects.new('k',bpy.data.cameras.new('k'));S.collection.objects.link(cam);S.camera=cam
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'].inputs
if MOD=='oda':
    import numpy as np
    M=np.stack([-geo.e1,geo.e2,geo.up]);Rm=M@np.diag([1,-1,-1]);cam.matrix_world=Matrix(Rm.tolist()).to_4x4()
    cam.data.sensor_width=36;cam.data.lens=geo.f/geo.W*36;R.resolution_x,R.resolution_y=geo.W,geo.H;R.resolution_percentage=int(OL*100)
    q=geo.duvar(1765,235);yer=M@q;print('YER',yer,'taban yük.',yer[2]+geo.h)
    for p in parca:p.location=(yer[0],geo.D-.004,yer[2])
    bpy.ops.mesh.primitive_plane_add(size=1,location=(yer[0],geo.D,yer[2]),rotation=(math.radians(90),0,0));w=bpy.context.object;w.scale=(4,3,1);w.is_shadow_catcher=True
    dv=mat('duvar',srgb('#D8C2A6'),.9);w.data.materials.append(dv)
    bg['Color'].default_value=(*srgb('#EBD9BE'),1);bg['Strength'].default_value=.50
    alan('pencere',(-8.3,2.9,.3),(yer[0],yer[1],yer[2]),4.6,2.2,430,(1,.97,.90));alan('ic',(-1.5,-1.5,1.2),(yer[0],yer[1],yer[2]),3,2,16,(1,.90,.76))
    a0,b0=geo.iz(M.T@np.array([yer[0]-.95,geo.D,yer[2]+.75])),geo.iz(M.T@np.array([yer[0]+1.5,geo.D,yer[2]-.75]))
    x0,x1=a0[0]/geo.W,b0[0]/geo.W;y0,y1=min(a0[1],b0[1])/geo.H-.03,max(a0[1],b0[1])/geo.H+.03
    R.use_border=True;R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=max(0,x0),min(1,x1),max(0,1-y1),min(1,1-y0)
    # ağızın görüntüdeki yeri (gölgelendirici için)
    for ad,x in(('sol',-G/2+.04),('sag',G/2-.04)):print('AGIZ',ad,[round(float(t),1) for t in geo.iz(M.T@np.array([yer[0]+x,geo.D-.17,yer[2]+.05]))])
else:
    R.resolution_x=int(OL);R.resolution_y=int(OL*.42);cam.data.lens=85;cam.location=(-.62,-3.0,.02);cam.rotation_euler=(Vector((0.0,-.09,.142))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.sensor_width=36
    d=cam.location.length;cam.data.lens=36*d/(G*1.10)
    bg['Color'].default_value=(.93,.95,1,1);bg['Strength'].default_value=.42
    alan('ust',(-.5,-.9,1.6),(0,-.1,.15),1.8,.7,26);alan('sol',(-1.9,-1.2,.4),(0,-.1,.15),.6,1.5,16,(1,.97,.93));alan('sag',(1.8,-1.0,.1),(0,-.1,.12),.4,1.3,5,(.86,.92,1))
bpy.ops.render.render(write_still=True);print('TAMAM')
