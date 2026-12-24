# tesisatçı sahnesi: sırlı fayans, bakır boru, pirinç küresel vana, kırmızı kol, sızdıran rakor
# bpyenv/bin/python vana.py t|k|m|p <açı 0..90> cikti.png [örnek] [ölçek] [x0,y0,x1,y1]
#   t: kolsuz sahne   k: kollu sahne   m: yalnız kolun maskesi   p: izdüşüm sayılarını yazar (resim yok)
import bpy,sys,math,random
from mathutils import Vector,Matrix
TUR,ACI,CIK=sys.argv[1],float(sys.argv[2]),sys.argv[3];N=int(sys.argv[4]) if len(sys.argv)>4 else 48;KU=float(sys.argv[5]) if len(sys.argv)>5 else 1
random.seed(7);R=random.uniform;D=bpy.data;bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
MASK=TUR=='m';KZ=4.6 # borunun duvardan uzaklığı
def mal(ad,renk,rg,metal=0,**k):
    m=D.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=rg;b.inputs['Metallic'].default_value=metal
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m,n,l,b
def yay(ad,c):
    m=D.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;n.clear();e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);o=n.new('ShaderNodeOutputMaterial');m.node_tree.links.new(e.outputs[0],o.inputs[0]);return m
KARA=yay('kara',(0,0,0));AK=yay('ak',(1,1,1))
def ekle(ad,v,f,m,duz=True,kol=False):
    q=D.meshes.new(ad);q.from_pydata([tuple(x) for x in v],[],f);q.update();o=D.objects.new(ad,q);S.collection.objects.link(o);q.materials.append((AK if kol else KARA) if MASK else m)
    if duz:q.shade_smooth()
    return o
def pah(o,w,seg=3,aci=.5):
    b=o.modifiers.new('p','BEVEL');b.width=w;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=aci;b.harden_normals=True;return o
def gur(n,l,ol,det=5,ko='Object',s=None):
    g=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=ol;t.inputs['Detail'].default_value=det
    if s:mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=s;l.new(g.outputs[ko],mp.inputs[0]);l.new(mp.outputs[0],t.inputs['Vector'])
    else:l.new(g.outputs[ko],t.inputs['Vector'])
    return t
def ara(n,l,k,a,b,c,d):r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=a;r.inputs[2].default_value=b;r.inputs[3].default_value=c;r.inputs[4].default_value=d;l.new(k,r.inputs[0]);return r.outputs[0]
def kar(n,l,f,a,b):x=n.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*a,1);x.inputs[7].default_value=(*b,1);l.new(f,x.inputs[0]);return x
def kabar(n,l,b,h,g,u):x=n.new('ShaderNodeBump');x.inputs['Strength'].default_value=g;x.inputs['Distance'].default_value=u;l.new(h,x.inputs['Height']);l.new(x.outputs[0],b.inputs['Normal']);return x
# bakır: ışıltılı ama kullanılmış
bk,n,l,b=mal('bakir',(.80,.36,.20),.2,1);a=gur(n,l,.55,7,s=(.35,1,1));c=gur(n,l,3.2,8,s=(.12,1,1));x=kar(n,l,ara(n,l,a.outputs[0],.42,.72,0,1),(.86,.40,.235),(.40,.135,.075));l.new(x.outputs[2],b.inputs['Base Color']);l.new(ara(n,l,c.outputs[0],.3,.75,.13,.36),b.inputs['Roughness']);kabar(n,l,b,c.outputs[0],.10,.02)
pr,n,l,b=mal('pirinc',(.83,.60,.27),.24,1);a=gur(n,l,.9,8);c=gur(n,l,9,4);x=kar(n,l,ara(n,l,a.outputs[0],.45,.75,0,1),(.88,.66,.31),(.46,.27,.09));l.new(x.outputs[2],b.inputs['Base Color']);l.new(ara(n,l,a.outputs[0],.3,.7,.17,.42),b.inputs['Roughness']);kabar(n,l,b,c.outputs[0],.10,.02)
ce,n,l,b=mal('celik',(.62,.62,.63),.26,1);c=gur(n,l,6,6,s=(.1,1,1));l.new(ara(n,l,c.outputs[0],.3,.7,.18,.40),b.inputs['Roughness'])
kz,n,l,b=mal('kol',(.62,.018,.012),.34,Coat_Weight=.35,Coat_Roughness=.18);c=gur(n,l,14,3);kabar(n,l,b,c.outputs[0],.10,.02);l.new(ara(n,l,c.outputs[0],.3,.7,.28,.42),b.inputs['Roughness'])
ks,n,l,b=mal('kaucuk',(.02,.02,.022),.6)
# fayans: elde kesilmiş gibi, her karo biraz ayrı eğimde ve tonda
fy=D.materials.new('fayans');fy.use_nodes=True;n=fy.node_tree.nodes;l=fy.node_tree.links;b=n['Principled BSDF'];at=n.new('ShaderNodeAttribute');at.attribute_name='ton';nz=gur(n,l,.13,9);mx=kar(n,l,at.outputs['Fac'],(.034,.0085,.026),(.092,.026,.066));m2=n.new('ShaderNodeMix');m2.data_type='RGBA';m2.blend_type='MULTIPLY';m2.inputs[0].default_value=.8;l.new(mx.outputs[2],m2.inputs[6]);rr=kar(n,l,ara(n,l,nz.outputs[0],.30,.70,0,1),(.72,.68,.74),(1.22,1.16,1.14));l.new(rr.outputs[2],m2.inputs[7]);l.new(m2.outputs[2],b.inputs['Base Color'])
b.inputs['Roughness'].default_value=.07;b.inputs['Specular IOR Level'].default_value=.6;w1=gur(n,l,.22,3);w2=gur(n,l,2.2,3);ad=n.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.06;l.new(w2.outputs[0],ad.inputs[0]);l.new(w1.outputs[0],ad.inputs[2]);kabar(n,l,b,ad.outputs[0],.55,.55)
KA=10;G=.17;v=[];f=[];tn=[];K=15
for i in range(-8,8):
    for j in range(-7,8):
        cx,cy=i*KA+3.4,j*KA-2.2;tx,ty=R(-.010,.010),R(-.010,.010);t=min(1,max(0,random.gauss(.42,.25)));b0=len(v);h=(KA-G)/2;dz=R(-.03,.03)
        for q in range(K):
            for p in range(K):
                # köşelerde sıklaşan ızgara
                e=lambda s:(lambda z:math.copysign(1-(1-abs(z))**2.1,z))(s/(K-1)*2-1)
                x_,y_=e(p)*h,e(q)*h;d=min(h-abs(x_),h-abs(y_));z=dz+x_*tx+y_*ty-.16*math.exp(-d/.13)
                kr=max(0,(abs(x_)+abs(y_))-(2*h-.35));s_=1-kr*.05;v.append((cx+x_*s_,cy+y_*s_,z));tn.append(t)
        for q in range(K-1):
            for p in range(K-1):a=b0+q*K+p;f.append((a,a+1,a+K+1,a+K))
o=ekle('karo',v,f,fy);
if not MASK:at=o.data.attributes.new('ton','FLOAT','POINT');at.data.foreach_set('value',tn)
dg,nn,ll,bb=mal('derz',(.020,.014,.018),.9);ekle('derz',[(-90,-80,-.13),(80,-80,-.13),(80,80,-.13),(-90,80,-.13)],[(0,1,2,3)],dg)
O=Vector((0,0,KZ))
def donel(P,m,ad,seg=96,ek='x',o0=O):
    v=[];f=[]
    for r,x in P:
        for i in range(seg):
            a=2*math.pi*i/seg;v.append(o0+(Vector((x,r*math.cos(a),r*math.sin(a))) if ek=='x' else Vector((r*math.cos(a),r*math.sin(a),x))))
    for j in range(len(P)-1):
        for i in range(seg):f.append((j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i))
    return ekle(ad,v,f,m)
def alti(x0,x1,r,m,ad,ek='x',o0=O,don=0,kol=False,ic=None):
    # pahlı altıgen somun: altıgen ile koninin kesişimi
    S_=72;v=[];f=[];hb=(x1-x0);pk=.16*r
    def ry(a,k):h=r*math.cos(math.pi/6)/math.cos(((a+don)%(math.pi/3))-math.pi/6);return min(h,k)
    PR=[(x0,ic or .3,1),(x0,r*.80,1),(x0,r*.88,0),(x0+pk*.55,r*1.0,0),(x1-pk*.55,r*1.0,0),(x1,r*.88,0),(x1,r*.80,1),(x1,ic or .3,1)]
    PR=[];
    for t,k in((0,.86),(.10,.91),(.3,.96),(.62,.99),(1,1.02)):PR.append((x0+pk*t,r*k))
    PR+=[(x1-(p[0]-x0),p[1]) for p in reversed(PR)];PR=[(x0,ic or .02)]+PR+[(x1,ic or .02)]
    for x,k in PR:
        for i in range(S_):
            a=2*math.pi*i/S_;q=ry(a,k) if k>.5*r else k;v.append(o0+(Vector((x,q*math.cos(a),q*math.sin(a))) if ek=='x' else Vector((q*math.cos(a),q*math.sin(a),x))))
    for j in range(len(PR)-1):
        for i in range(S_):f.append((j*S_+i,j*S_+(i+1)%S_,(j+1)*S_+(i+1)%S_,(j+1)*S_+i))
    o=ekle(ad,v,f,m,kol=kol);e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=.42;return o
RB=1.1
for a,c in((-80,-3),(3,8.6),(9.6,70)):donel([(RB,a),(RB,c)],bk,'boru')
# vana gövdesi
donel([(1.55,-3.2),(1.62,-2.6),(1.75,-2.3),(2.05,-1.7),(2.28,-1.0),(2.36,0),(2.28,1.0),(2.05,1.7),(1.75,2.3),(1.62,2.6),(1.55,3.2)],pr,'govde')
for s in(-1,1):
    a,c=(2.55,4.05);alti(min(s*a,s*c),max(s*a,s*c),2.12,pr,'uc',don=.12*s)
    donel([(1.42,s*4.0),(1.42,s*4.28)],pr,'boyun');a,c=(4.25,5.85);alti(min(s*a,s*c),max(s*a,s*c),1.92,pr,'somun',don=.3+.2*s);donel([(1.5,s*5.8),(1.22,s*6.02),(1.10,s*6.05)],pr,'agiz')
# rakor: sızan yer
alti(7.75,9.55,2.18,pr,'rakor',don=.42);donel([(1.75,9.5),(1.78,9.7),(1.62,9.95),(1.62,10.3)],pr,'rk');alti(10.25,11.55,1.86,pr,'rk2',don=.1);donel([(1.36,7.8),(1.22,7.52),(1.1,7.5)],pr,'agiz2');donel([(1.45,11.5),(1.18,11.72),(1.1,11.74)],pr,'agiz3')
# mil
MZ=KZ+2.2;donel([(1.25,2.0),(1.25,2.75),(1.12,2.86),(.02,2.86)],pr,'mil',ek='z');alti(2.8,3.35,1.10,pr,'salmastra',ek='z')
# kelepçeler
for x in(-17.5,-37,24):
    o1=O+Vector((x,0,0));donel([(1.12,-.75),(1.32,-.75),(1.32,.75),(1.12,.75)],ks,'lastik',o0=o1);k_=donel([(1.33,-.62),(1.47,-.62),(1.47,.62),(1.33,.62)],ce,'halka',o0=o1);k_.modifiers.new('e','EDGE_SPLIT')
    for s in(-1,1):
        w=.62;yy=s*2.05;V=[(x+a*w,yy+c*.62,KZ+e*.16) for a in(-1,1) for c in(-1,1) for e in(-1,1)];pah(ekle('kulak',V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],ce,False),.06);alti(.16,.52,.36,ce,'vida',ek='z',o0=Vector((x,yy+s*.12,KZ)))
    donel([(.42,-KZ),(.42,-1.3)],ce,'ayak',ek='z',o0=o1);donel([(1.15,-KZ),(1.15,-KZ+.22),(1.0,-KZ+.34),(.42,-KZ+.36)],ce,'taban',ek='z',o0=o1)
# kol: açı 0 borunun üstünde (açık), 90 aşağı bakar (kapalı)
if TUR in 'km':
    LZ=KZ+3.42;g=[]
    # çelik şerit
    P=[(-1.35,0),(1.9,0),(2.6,.18),(3.5,1.02),(4.2,1.22),(5.6,1.22)]
    def serit(P,wf,tf,m,ad,ns=28):
        import bisect;U=[0]
        for i in range(1,len(P)):U.append(U[-1]+math.dist(P[i-1],P[i]))
        def cr(u):
            i=min(len(P)-2,max(0,bisect.bisect_right(U,u)-1));f=(u-U[i])/(U[i+1]-U[i]);q=[Vector(P[max(0,min(len(P)-1,i+k))]) for k in(-1,0,1,2)];return .5*((2*q[1])+(q[2]-q[0])*f+(2*q[0]-5*q[1]+4*q[2]-q[3])*f*f+(3*q[1]-q[0]-3*q[2]+q[3])*f**3)
        M_=70;v=[];f=[]
        for i in range(M_+1):
            u=U[-1]*i/M_;c=cr(u);d=(cr(min(U[-1],u+.02))-cr(max(0,u-.02))).normalized();no=Vector((-d.y,d.x));w=wf(i/M_);t=tf(i/M_)
            for k in range(ns):
                a=2*math.pi*k/ns;ca,sa=math.cos(a),math.sin(a);e=.38;yy=math.copysign(abs(ca)**e,ca)*w;tt=math.copysign(abs(sa)**e,sa)*t;v.append(Vector((-(c.x+no.x*tt),yy,LZ+c.y+no.y*tt)))
        for i in range(M_):
            for k in range(ns):f.append((i*ns+k,i*ns+(k+1)%ns,(i+1)*ns+(k+1)%ns,(i+1)*ns+k))
        f.append(tuple(range(ns)));f.append(tuple(M_*ns+k for k in range(ns)));o=ekle(ad,v,f,m,kol=True);g.append(o);return o
    serit(P,lambda u:1.0*min(1,(max(0,1-(1-min(1,u/.10))**2))**.5+.25) if u<.10 else 1.0-.12*min(1,(u-.1)/.3),lambda u:.15,ce,'serit')
    def yv(u,a=.05,b=.10):return min(1,max(.001,1-(1-min(1,u/a))**2.4)**.5,max(.001,1-(1-min(1,(1-u)/b))**2)**.5)
    serit([(3.25,.78),(4.2,1.22),(6,1.24),(8,1.20),(9.9,1.34)],lambda u:max(.05,(1.08+.06*math.sin(u*3.1))*yv(u)),lambda u:max(.04,.40*yv(u,.06,.07)),kz,'tutak')
    g.append(alti(3.55,4.12,.80,ce,'kolsomun',ek='z',o0=Vector((0,0,KZ)),don=.2,kol=True));q=donel([(.36,3.9),(.36,4.42),(.28,4.5),(.01,4.5)],AK if MASK else ce,'uc2',ek='z',seg=48);q.data.materials.clear();q.data.materials.append(AK if MASK else ce);g.append(q)
    q=donel([(1.0,3.52),(1.0,3.60),(.9,3.63),(.3,3.63)],AK if MASK else ce,'pul',ek='z');q.data.materials.clear();q.data.materials.append(AK if MASK else ce);g.append(q)
    r=Matrix.Rotation(math.radians(ACI),4,'Z')
    for o in g:o.matrix_world=r@o.matrix_world
# su damlaları: duvarda ve borunun üstünde
su,n,l,b=mal('su',(1,1,1),.0);b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.333
if not MASK:
    v=[];f=[]
    def damla(c,no,r,uz=1,yas=.42):
        no=Vector(no).normalized();a=Vector((0,-1,0));a=(a-no*a.dot(no)).normalized() if abs(a.dot(no))<.98 else Vector((1,0,0));e=no.cross(a);b0=len(v);U,W=10,18
        for i in range(U+1):
            th=math.pi/2*i/U
            for k in range(W):
                ph=2*math.pi*k/W;ro=math.cos(th);bo=1+(uz-1)*(math.cos(ph)>0)*1;kx=1+.10*math.sin(ph*2+r*90)+.07*math.sin(ph*3+r*50);v.append(Vector(c)+a*(r*ro*math.cos(ph)*bo*kx)+e*(r*ro*math.sin(ph)*kx*.95)+no*(r*yas*2*math.sin(th)*.62-.01))
        for i in range(U):
            for k in range(W):f.append((b0+i*W+k,b0+i*W+(k+1)%W,b0+(i+1)*W+(k+1)%W,b0+(i+1)*W+k))
        f.append(tuple(b0+k for k in reversed(range(W))))
    yer=[]
    for _ in range(1500):
        if len(yer)>520:break
        s=R(0,1);x=random.gauss(9,5.5 if s<.6 else 11);y=random.gauss(5,7) if s<.6 else R(-24,18);r=min(.42,.055*math.exp(random.gauss(.55,.62)))
        if not(-30<x<30 and -28<y<27) or any((x-p)**2+(y-q)**2<(r+w)**2*1.25 for p,q,w in yer):continue
        yer.append((x,y,r));damla((x,y,0.0),(0,0,1),r,1+(r>.2)*R(0,.5))
    for _ in range(9): # yarıda kalmış akıntılar
        x=random.gauss(9.5,5);y=R(-20,1);uz=R(1.2,4);r=R(.17,.27);k=int(uz/.10)
        damla((x,y,0),(0,0,1),r*1.25,1.25);xx=x
        for i in range(1,k):xx+=R(-.012,.012);damla((xx,y+i*.10,0),(0,0,1),r*(.55-.33*i/k)+.03,1,.30)
    for _ in range(150):
        x=random.gauss(7,4);
        if -2.6<x<2.6:continue
        th=random.gauss(.55,.55);rr=2.02 if 7.8<x<9.5 else 1.75 if 2.6<abs(x)<5.8 or 10.3<x<11.5 else 1.1
        if rr>1.1 and R(0,1)<.55:continue
        no=Vector((0,math.sin(th),math.cos(th)));damla(O+Vector((x,0,0))+no*(rr-.015),no,min(.24,.05*math.exp(random.gauss(.5,.5))),1.1)
    o_=ekle('damlalar',v,f,su);o_.visible_shadow=False
# ışık: pencere gibi iki parçalı üst sol ışık, sağdan sıcak kenar ışığı
WO=D.worlds.new('w');S.world=WO;WO.use_nodes=True;bg=WO.node_tree.nodes['Background'];bg.inputs[0].default_value=(.55,.60,.75,1);bg.inputs[1].default_value=0 if MASK else .07
def isik(ko,he,gu,bx,by,re,ad):a=D.lights.new(ad,'AREA');a.shape='RECTANGLE';a.energy=gu;a.size=bx;a.size_y=by;a.color=re;o=D.objects.new(ad,a);S.collection.objects.link(o);o.location=ko;o.rotation_euler=(Vector(he)-o.location).to_track_quat('-Z','Y').to_euler();return o
if not MASK:
    for x in(-88,-56):isik((x,74,84),(-2,0,0),108000,24,52,(.88,.94,1),'pencere')
    isik((66,34,46),(5,0,4),60000,12,60,(1,.72,.46),'sicak');isik((10,-60,70),(4,0,4),5000,60,20,(.75,.85,1),'alt')
c=D.cameras.new('c');o=D.objects.new('c',c);S.collection.objects.link(o);S.camera=o
# kare: duvarda x -38..24, y -26..23 (cm); göz sağ üstte, mercek kaydırmalı
X0,X1,Y0,Y1=-30,20,-26,23;GX,GY,GZ=3,8,105;W_,H_=2108,2066;o.location=(GX,GY,GZ);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=36*GZ/(X1-X0);c.shift_x=((X0+X1)/2-GX)/(X1-X0);c.shift_y=((Y0+Y1)/2-GY)/(X1-X0);c.clip_end=1000
if TUR=='p':
    def iz(p):k=GZ/(GZ-p[2]);x=GX+(p[0]-GX)*k;y=GY+(p[1]-GY)*k;return round((x-X0)/(X1-X0),5),round((Y1-y)/(Y1-Y0),5)
    print('mil',iz((0,0,KZ+3.8)),'tutak ucu',iz((-9.9,0,KZ+4.7)),'kaçak',iz((7.6,1.2,KZ+1)),'boru',iz((0,0,KZ)));sys.exit()
S.render.engine='CYCLES';S.cycles.samples=32 if MASK else N;S.cycles.use_denoising=not MASK;S.cycles.max_bounces=8;S.cycles.transmission_bounces=8;S.cycles.caustics_refractive=False;S.cycles.caustics_reflective=False;S.cycles.sample_clamp_indirect=5;S.cycles.seed=3
V=S.view_settings;V.view_transform='Standard' if MASK else 'AgX'
if not MASK:V.look='AgX - Medium High Contrast';V.exposure=.0
S.render.resolution_x,S.render.resolution_y=W_,H_;S.render.resolution_percentage=int(100*KU);S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='16';S.render.filepath=CIK
if len(sys.argv)>6:
    x0,y0,x1,y1=map(float,sys.argv[6].split(','));r=S.render;r.use_border=r.use_crop_to_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0,x1,1-y1,1-y0
bpy.ops.render.render(write_still=True)
