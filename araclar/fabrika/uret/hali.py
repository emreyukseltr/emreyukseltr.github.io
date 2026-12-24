"""Halı yıkama sahnesi (tepeden). python uret/hali.py <g|t|cek|rulo> <px> <spp> [iplik] ; bpy 5.3. Desen: hali_desen.py -> /tmp/ey/yp/hali/usak.png"""
import bpy,sys,math,numpy as np
from PIL import Image
K='/tmp/ey/yp/hali/';e=sys.argv[1];PX=int(sys.argv[2]);SPP=int(sys.argv[3]);IP=int(sys.argv[4]) if len(sys.argv)>4 else 7
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection;rng=np.random.default_rng(4)
def mal(ad,renk=(.5,.5,.5),r=.5,m=0,**k):
    M=bpy.data.materials.new(ad);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return M,b
def lin(c):c=np.asarray(c,'f4')/255;return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def tel(ad,P,rad,renk,M):
    """P:(n,k,3) iplik noktaları, rad:(n,k), renk:(n,3)"""
    n,k=P.shape[:2];H=bpy.data.hair_curves.new(ad);H.add_curves([k]*n);H.attributes['position'].data.foreach_set('vector',P.astype('f4').ravel())
    a=H.attributes.get('radius') or H.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',rad.astype('f4').ravel())
    q=H.attributes.new('renk','FLOAT_COLOR','CURVE');q.data.foreach_set('color',np.c_[renk,np.ones(n)].astype('f4').ravel());H.materials.append(M);o=bpy.data.objects.new(ad,H);C.objects.link(o);return o
def yun():
    M,b=mal('yun',r=.85,Specular_IOR_Level=.18);N=M.node_tree;a=N.nodes.new('ShaderNodeAttribute');a.attribute_name='renk';N.links.new(a.outputs['Color'],b.inputs['Base Color']);b.inputs['Sheen Weight'].default_value=.25;b.inputs['Sheen Roughness'].default_value=.5;return M
def hali(png,W,L,ip,boy=.010,cev=0,ox=0,oy=0,sacak=True,ad='h'):
    A=np.asarray(Image.open(K+png).convert('RGB'));h,w=A.shape[:2];M=yun();jj,ii=np.mgrid[0:h,0:w]
    ii=np.repeat(ii.ravel(),ip);jj=np.repeat(jj.ravel(),ip);n=len(ii);cx=W/w;cy=L/h
    x=(ii+rng.random(n))*cx-W/2;y=L/2-(jj+rng.random(n))*cy
    # el işi kenar: hafif dalga
    x+=.006*np.sin(y*2.3+1)*(x/W*2);y+=.007*np.sin(x*2.9)*(y/L*2)
    abr=1+.10*np.sin(y*7+np.sin(y*3.1)*2)[:,None]*.6+.05*np.sin(y*31)[:,None]# abraş: boya farkı
    dug=(rng.random(h*w)*.22+.89)[jj*w+ii][:,None];renk=lin(A[jj,ii])*abr*dug*(rng.random((n,1))*.24+.88)
    b=boy*(rng.random(n)*.25+.85);yat=np.c_[rng.normal(0,.28,n),rng.normal(-.38,.25,n)]*b[:,None]
    P=np.zeros((n,4,3));
    for k,t in enumerate((0,.4,.75,1)):P[:,k,0]=x+yat[:,0]*t**1.6;P[:,k,1]=y+yat[:,1]*t**1.6;P[:,k,2]=.004+b*t*(1-.12*t)
    r=cx*.30;rad=np.tile(np.array([r,r*1.05,r*.95,r*.55]),(n,1));tel(ad,P,rad,renk,M)
    if sacak:# saçak
        ns=int(W/.0085);sx=np.repeat((np.arange(ns)+.5)/ns*W-W/2,9);m=len(sx);sr=np.repeat(rng.normal(0,.35,ns),9);F=[]
        for s in(-1,1):
            P=np.zeros((m,6,3));u=rng.random(m)*.25+.8;ox_=rng.normal(0,.0016,m)
            for k in range(6):
                t=k/5;P[:,k,0]=sx+ox_*(1+t*1.6)+sr*.018*t**2*s+.004*np.sin(t*6+sx*90);P[:,k,1]=s*(L/2+.075*t*u);P[:,k,2]=.006+.004*math.sin(t*3)+rng.random(m)*.002
            tel(ad+f's{s}',P,np.tile(np.array([.0010]*5+[.0005]),(m,1)),np.tile(lin((222,206,172))[None],(m,1))*(rng.random((m,1))*.25+.8),M)
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,0,.004));t=bpy.context.object;t.scale=(W,L,1);t.data.materials.append(mal('dip',(.12,.07,.05),.9)[0]);t.name=ad+'d'
    G=bpy.data.objects.new(ad+'g',None);C.objects.link(G)
    for o in list(C.objects):
        if o.name.startswith(ad) and o is not G and o.parent is None:o.parent=G
    G.rotation_euler=(0,0,cev);G.location=(ox,oy,0);return G
def zemin(B=9):
    bpy.ops.mesh.primitive_plane_add(size=B);o=bpy.context.object;M,b=mal('beton',(.36,.37,.37),.5);N=M.node_tree;L=N.links;n=N.nodes
    tc=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=3.4;a.inputs['Detail'].default_value=9;a.inputs['Roughness'].default_value=.62;c=n.new('ShaderNodeTexNoise');c.inputs['Scale'].default_value=120;c.inputs['Detail'].default_value=6
    for q in(a,c):L.new(tc.outputs['Object'],q.inputs['Vector'])
    r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[0].color=(.30,.315,.32,1);r.color_ramp.elements[1].position=.7;r.color_ramp.elements[1].color=(.385,.40,.405,1);L.new(a.outputs['Fac'],r.inputs['Fac'])
    mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs['Factor'].default_value=.35;L.new(r.outputs['Color'],mx.inputs['A']);L.new(c.outputs['Color'],mx.inputs['B']);L.new(mx.outputs['Result'],b.inputs['Base Color'])
    rr=n.new('ShaderNodeMapRange');rr.inputs['From Min'].default_value=.42;rr.inputs['From Max'].default_value=.6;rr.inputs['To Min'].default_value=.12;rr.inputs['To Max'].default_value=.55;L.new(a.outputs['Fac'],rr.inputs['Value']);L.new(rr.outputs['Result'],b.inputs['Roughness'])
    bm=n.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.18;bm.inputs['Distance'].default_value=.004;L.new(c.outputs['Fac'],bm.inputs['Height']);L.new(bm.outputs['Normal'],b.inputs['Normal']);o.data.materials.append(M)
    D=mal('derz',(.10,.11,.115),.6)[0]
    for k in range(-2,3):# derz çizgileri
        for v in(0,1):
            bpy.ops.mesh.primitive_plane_add(size=1,location=((k*1.9-.62,0,.0006) if v else (0,k*1.9+1.31,.0006)));q=bpy.context.object;q.scale=(.007,B,1) if v else (B,.007,1);q.data.materials.append(D)
    return o
def isik(x,y,z,en,boy,w,renk=(1,1,1)):
    L=bpy.data.lights.new('a','AREA');L.shape='RECTANGLE';L.size=en;L.size_y=boy;L.energy=w;L.color=renk;o=bpy.data.objects.new('a',L);C.objects.link(o);o.location=(x,y,z);o.rotation_euler=(-__import__('mathutils').Vector((x,y,z))).to_track_quat('-Z','Y').to_euler();return o
def kamera(gen,w,h,x=0,y=0,z=6):
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(gen,gen*h/w);o=bpy.data.objects.new('c',c);C.objects.link(o);o.location=(x,y,z);S.camera=o;S.render.resolution_x=w;S.render.resolution_y=h
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.75,.84,.95,1);W.node_tree.nodes['Background'].inputs[1].default_value=.55
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=False;S.cycles.max_bounces=5;S.cycles.use_adaptive_sampling=False;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.image_settings.file_format='PNG'
if e in'gt':
    zemin();isik(-2.6,2.2,3.0,2.2,1.6,150,(1,.96,.9));isik(3,-2.4,4,3,3,38,(.8,.9,1))
    if e=='g':hali('usak.png',2,3,IP,cev=math.pi/2,ox=1.12);kamera(5.6,PX,round(PX*.53))
    else:hali('usak.png',2,3,IP);kamera(2.72,PX,round(PX*1.19))
    if len(sys.argv)>5:# maske
        for o in list(C.objects):
            if o.type=='LIGHT':bpy.data.objects.remove(o)
        S.view_settings.view_transform='Raw';S.view_settings.look='None';W.node_tree.nodes['Background'].inputs[1].default_value=0
        def dolu(v):
            M=bpy.data.materials.new('m');M.use_nodes=True;N=M.node_tree;N.nodes.clear();E=N.nodes.new('ShaderNodeEmission');E.inputs[0].default_value=(v,v,v,1);O=N.nodes.new('ShaderNodeOutputMaterial');N.links.new(E.outputs[0],O.inputs[0]);return M
        a,b=dolu(1),dolu(0)
        for o in C.objects:
            if o.type in('MESH','CURVES') and o.data.materials:o.data.materials[0]=b if o.data.name.startswith('Plane') and o.scale.x==1 and o.parent is None else a
        e+='-maske'
if e=='cek':# çekçek: çelik lama, kauçuk ağız, ahşap sap (sap +x yönünde)
    S.render.film_transparent=True;isik(-1,1.6,1.4,.8,.8,34);isik(.9,.3,1.6,.25,1.6,26);isik(-.2,-1.5,1.5,1.4,.3,12,(.85,.92,1))
    def kutu(x,y,z,a,b,c,M,r=.004):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(a,b,c);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);q=o.modifiers.new('b','BEVEL');q.width=r;q.segments=4;o.data.materials.append(M);bpy.ops.object.shade_smooth();return o
    ce=mal('celik',(.62,.64,.66),.24,1)[0];ka=mal('kaucuk',(.018,.018,.02),.55)[0];pr=mal('pirinc',(.70,.46,.16),.25,1)[0]
    ah,b=mal('ahsap',(.42,.2,.08),.35,Coat_Weight=.5,Coat_Roughness=.12);N=ah.node_tree;n=N.nodes;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(3,42,42);nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.4;nz.inputs['Detail'].default_value=7;cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[0].color=(.17,.06,.022,1);cr.color_ramp.elements[1].position=.68;cr.color_ramp.elements[1].color=(.55,.27,.10,1)
    for a,c in((tc.outputs['Object'],mp.inputs['Vector']),(mp.outputs['Vector'],nz.inputs['Vector']),(nz.outputs['Fac'],cr.inputs['Fac']),(cr.outputs['Color'],b.inputs['Base Color'])):N.links.new(a,c)
    kutu(-.008,0,.02,.016,.50,.02,ka,.002);kutu(.012,0,.034,.030,.49,.022,ce,.006);kutu(.034,0,.036,.018,.10,.03,ce,.005)
    for y in(-.19,-.095,.095,.19):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.0065,location=(.012,y,.045));bpy.context.object.scale.z=.45;bpy.context.object.data.materials.append(pr);bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(radius=.013,depth=.05,location=(.062,0,.045),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(ce);bpy.ops.object.shade_smooth()
    # sap: döndürme profili
    pr_=[(0,.0135),(.02,.0145),(.05,.0125),(.09,.0155),(.14,.0175),(.18,.0165),(.205,.0125),(.214,.006),(.216,.0005)];v=[];f=[];SG=40
    for a,r in pr_:
        for k in range(SG):v.append((.085+a,r*math.cos(2*math.pi*k/SG),.045+r*math.sin(2*math.pi*k/SG)))
    for i in range(len(pr_)-1):
        for k in range(SG):f.append((i*SG+k,i*SG+(k+1)%SG,(i+1)*SG+(k+1)%SG,(i+1)*SG+k))
    me=bpy.data.meshes.new('sap');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('sap',me);C.objects.link(o);o.data.materials.append(ah);q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=2
    for p_ in me.polygons:p_.use_smooth=True
    kamera(.56,PX,PX,x=.13)
if e[:2]=='k-':# hesap bölümü halıları (tek tek, şeffaf)
    ad=e[2:];S.render.film_transparent=True;isik(-2.6,2.2,3.0,2.2,1.6,150,(1,.96,.9));isik(3,-2.4,4,3,3,38,(.8,.9,1))
    hali(ad+'.png',1.6,2.4,IP,boy=dict(krem=.034,kilim=.0045,yay=.008).get(ad,.01),sacak=ad in('kilim','usak'));kamera(1.76,PX,round(PX*1.53))
if e=='rulo':S.cycles.use_denoising=True
if e=='rulo':
    S.render.film_transparent=False;W.node_tree.nodes['Background'].inputs[1].default_value=.35
    def ruloyap(png,x,z,uz,r0,tur,ka,yy=0,cev=0):
        im=bpy.data.images.load(K+png);M,b=mal('r'+png,r=.9,Sheen_Weight=.4,Specular_IOR_Level=.15);N=M.node_tree;n=N.nodes;t=n.new('ShaderNodeTexImage');t.image=im;t.interpolation='Closest';N.links.new(t.outputs['Color'],b.inputs['Base Color']);nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=420;nz.inputs['Detail'].default_value=3;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.9;bp.inputs['Distance'].default_value=.004;N.links.new(nz.outputs['Fac'],bp.inputs['Height']);N.links.new(bp.outputs['Normal'],b.inputs['Normal'])
        alt=mal('sirt',(.45,.36,.25),.95)[0];n=round(tur*56);V=[];F=[];U=[];uzk=0;P=[]
        for k in range(n+1):
            a=2*math.pi*k/56;r=.022+ka*1.12*a/(2*math.pi);P.append((a,r))
        T=sum(p[1]*2*math.pi/56 for p in P);u=0
        for k,(a,r) in enumerate(P):
            w=1+.02*math.sin(a*2.1)
            for q,rr in enumerate((r+ka*.96,r)):
                for y in(-uz/2,uz/2):
                    yk=y+.012*math.sin(a*.7+(y>0))*(1 if y>0 else -1)+.006*k/n;V.append((x+rr*w*math.cos(a+cev),yy+yk,z+rr*math.sin(a+cev)))
            if k:
                b0=4*(k-1);c=4*k
                F+=[(b0,b0+1,c+1,c),(b0+2,c+2,c+3,b0+3),(b0,c,c+2,b0+2),(b0+1,b0+3,c+3,c+1)];u1=u+r*2*math.pi/56;U+=[(0,u),(1,u),(1,u1),(0,u1)]+[(0,0)]*4+[(0,u),(0,u1),(.03,u1),(.03,u)]+[(1,u),(.97,u),(.97,u1),(1,u1)];u=u1
        b0=4*n;F.append((b0,b0+1,b0+3,b0+2));U+=[(0,u),(1,u),(1,u),(0,u)]
        me=bpy.data.meshes.new('r');me.from_pydata(V,[],F);uv=me.uv_layers.new(name='uv');uv.data.foreach_set('uv',np.array([(a,1-b_/T) for a,b_ in U],'f4').ravel());me.materials.append(M);me.materials.append(alt)
        for i,pl in enumerate(me.polygons):pl.use_smooth=True;pl.material_index=1 if i%4==1 else 0
        me.update();o=bpy.data.objects.new('r',me);C.objects.link(o);es=o.modifiers.new('e','EDGE_SPLIT');es.split_angle=1.0
        return P[-1][1]+ka
    zemin(14);R=ruloyap;x=-1.35
    # alt sıra
    L=[('usak.png',7,.012),('krem.png',4.2,.022),('kilim.png',9,.007),('yay.png',6.5,.0115),('usak.png',6,.013),('kilim.png',8.5,.0072),('krem.png',4,.021),('yay.png',6.8,.0118)]
    cap=lambda t,ka:.022+ka*1.12*t+ka
    x=-sum(cap(t,k)*2+.01 for _,t,k in L)/2;D0=[]
    for k,(p_,t,ka) in enumerate(L):
        r=cap(t,ka);x+=r;yy=.05*math.sin(k*2.3);R(p_,x,r,1.9,0,t,ka,yy=yy,cev=[2.1,.4,1.2,2.8,.9,2.2,1.5,.2][k]);D0.append((x,r,r,yy));x+=r+.01
    def ust(A,L2):
        o=[]
        for i,p_,t,ka,yy,cev in L2:
            r=cap(t,ka);(a,za,ra_,_),(b_,zb,rb_,_)=A[i],A[i+1];ra,rb=ra_+r,rb_+r;D=math.hypot(b_-a,zb-za);q=(ra*ra-rb*rb+D*D)/(2*D);h=math.sqrt(max(0,ra*ra-q*q));ux,uz=(b_-a)/D,(zb-za)/D;X,Z=a+ux*q-uz*h,za+uz*q+ux*h;R(p_,X,Z,1.86,0,t,ka,yy=yy,cev=cev);o.append((X,Z,r,yy))
        return o
    D1=ust(D0,[(0,'yay.png',5.4,.0115,-.05,.7),(1,'usak.png',5.6,.0128,.03,2.6),(3,'kilim.png',8.2,.007,-.03,1.7),(4,'krem.png',3.7,.022,.02,.3),(6,'usak.png',5.4,.013,-.02,2.0)])
    et=mal('etiket',(.62,.45,.27),.9)[0];mu=mal('murekkep',(.03,.04,.09),.8)[0];ip_=mal('ip',(.75,.7,.6),.9)[0]
    for (X,Z,r,yy),no in zip([D0[1],D0[3],D0[5],D1[0],D1[2],D1[4]],(214,216,218,221,223,226)):# numara etiketleri
        y=yy-.985;bpy.ops.mesh.primitive_plane_add(size=1,location=(X+.012,y,Z-.052),rotation=(math.pi/2,0,math.radians(rng.uniform(-9,9))));o=bpy.context.object;o.scale=(.088,.058,1);o.data.materials.append(et);so=o.modifiers.new('k','SOLIDIFY');so.thickness=.0012
        T=bpy.data.curves.new('t','FONT');T.body=str(no);T.size=.046;T.align_x='CENTER';T.align_y='CENTER';T.materials.append(mu);q=bpy.data.objects.new('t',T);C.objects.link(q);q.parent=o;q.matrix_parent_inverse.identity();q.scale=(1/.088,1/.058,1);q.location=(0,-.04,.0016)
        c=bpy.data.curves.new('ip','CURVE');c.dimensions='3D';c.bevel_depth=.0011;sp=c.splines.new('POLY');sp.points.add(2)
        for pp,co in zip(sp.points,((X-.012,y+.05,Z+.004,1),(X+.004,y-.002,Z-.004,1),(X+.012,y-.001,Z-.026,1))):pp.co=co
        c.materials.append(ip_);C.objects.link(bpy.data.objects.new('ip',c))
    bpy.ops.mesh.primitive_plane_add(size=14,location=(0,1.5,0),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mal('duvar',(.62,.66,.67),.8)[0])
    isik(-2.6,-2.6,2.8,1.8,1.8,190,(1,.95,.88));isik(2.8,-1.6,1.8,1.4,1.4,45,(.8,.9,1))
    c=bpy.data.cameras.new('c');c.lens=60;c.dof.use_dof=True;c.dof.focus_distance=1.95;c.dof.aperture_fstop=5.6;o=bpy.data.objects.new('c',c);C.objects.link(o);o.location=(-.42,-2.95,.62);o.rotation_euler=(__import__('mathutils').Vector((.03,-.6,.285))-o.location).to_track_quat('-Z','Y').to_euler();S.camera=o;S.render.resolution_x=PX;S.render.resolution_y=round(PX*.75)
S.render.filepath=K+e+'.png';bpy.ops.render.render(write_still=True);print('tamam',e)
