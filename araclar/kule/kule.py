"""Menderes kulesi: dalgalı döşemeli kule + içi döşeli daire. python kule.py mod=... (bpy 5.3)"""
import bpy,math,random,sys,os,time
sys.path.insert(0,'/tmp/ey/kule');import daire
from mathutils import Vector,Matrix
HK=3.05;KAT=14;TOP=13;X,Y,DER=11.2,8.8,20.0   # kat yüksekliği, kahraman kat, üstündeki kat sayısı
LINK=lambda o:bpy.context.collection.objects.link(o)
def mesh(ad,V,F,m,uz=True):
    me=bpy.data.meshes.new(ad);me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new(ad,me);LINK(o);[me.materials.append(x) for x in (m if isinstance(m,list) else [m])]
    if uz:
        for f in me.polygons:f.use_smooth=True
    return o
def mat(ad,c,r=.5,met=0,em=None,es=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=met
    if em:p.inputs['Emission Color'].default_value=(*em,1);p.inputs['Emission Strength'].default_value=es
    return m
# --- döşeme kıvrımı: çevre boyunca dışarı taşma (metre)
def tasma(s,k):
    return 2.0+1.22*math.sin(2*math.pi*s/22.4+.30*k+1.1*math.sin(k*.21)+.72)+.34*math.sin(2*math.pi*s/11.2-.25*k+.6)
XA,XB,YA,YB,RK=-X,2*X,0.,DER,3.2
def cevre(n=260):
    """yuvarlatılmış dikdörtgen: (x,y,nx,ny,s) ; s=x ön cephede"""
    P=[];dx=XB-XA;dy=YB-YA
    def kose(cx,cy,a0):
        return [(cx+0*math.cos(a),cy+0*math.sin(a),math.cos(a),math.sin(a)) for a in [a0+math.pi/2*i/14 for i in range(15)]]
    N=lambda a,b,m:[a+(b-a)*i/m for i in range(m)]
    P+=[(x,YA,0,-1) for x in N(XA,XB,150)]+kose(XB,YA,-math.pi/2)+[(XB,y,1,0) for y in N(YA,YB,70)]+kose(XB,YB,0)+[(x,YB,0,1) for x in N(XB,XA,60)]+kose(XA,YB,math.pi/2)+[(XA,y,-1,0) for y in N(YB,YA,70)]+kose(XA,YA,math.pi)
    s=0;R=[];p=None
    for q in P:
        if p:s+=math.hypot(q[0]-p[0],q[1]-p[1])+.0
        R.append((*q,s+XA));p=q
    # köşelerde s ilerlesin
    s2=XA;O=[];p=None
    for q in R:
        if p:
            d=math.hypot(q[0]-p[0],q[1]-p[1]);da=abs(math.atan2(q[3]*p[2]-q[2]*p[3],q[2]*p[2]+q[3]*p[3]));s2+=d+da*1.6
        O.append((q[0],q[1],q[2],q[3],s2));p=q
    return O,s2-XA
CV,CL=cevre()
def egri(k,ic=0.):
    # çevre kapanırken dalga da kapansın
    f=round(CL/22.4)*22.4/CL;return [(x+nx*(tasma((s-XA)*f+XA,k)-ic),y+ny*(tasma((s-XA)*f+XA,k)-ic)) for x,y,nx,ny,s in CV]
def serit(ad,L,m):
    """L: [(eğri, z)] ardışık halkalar"""
    n=len(L[0][0]);V=[(x,y,z) for e,z in L for x,y in e];F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(L)-1) for j in range(n)];return mesh(ad,V,F,m)
def doseme(k,ust,mB,mL,mZ,acik=None):
    """ust: katın zemin yüksekliği"""
    a=egri(k);b=egri(k,.05);c=egri(k,.34);d=egri(k,.42);z=ust
    o=serit('dos',[(c,z-.006),(b,z-.006),(a,z-.05),(a,z-.27),(b,z-.31),(c,z-.31)],mB)
    serit('led',[(c,z-.309),(d,z-.309)],mL)
    n=len(d)
    ic=[(XA+.02,YA+.02),(XB-.02,YA+.02),(XB-.02,YB-.02),(XA+.02,YB-.02)]
    # üst (balkon karosu) ve alt yüz: tek çokgen
    for e,zz,m in ((c,z-.006,mZ),(d,z-.311,mB)):
        V=[(x,y,zz) for x,y in e];mesh('yuz',V,[tuple(range(n)) if zz>z-.1 else tuple(reversed(range(n)))],m,False)
def korkuluk(k,z,cm,mt):
    a=egri(k,.10);b=egri(k,.115);serit('cam',[(a,z+.02),(a,z+1.0)],cm)
    p=egri(k,.075);q=egri(k,.14);serit('ray',[(q,z+1.0),(p,z+1.0),(p,z+1.035),(q,z+1.035),(q,z+1.0)],mt)
def oznit(n,ad):
    a=n.nodes.new('ShaderNodeAttribute');a.attribute_type='OBJECT';a.attribute_name=ad;return a.outputs['Fac']
def pisir(m0):
    """uzaktan görünen daireler: malzemeye pencere ışığı kadar kendi ışığı eklenir (gürültüsüz)"""
    m=m0.copy();n=m.node_tree;p=n.nodes.get('Principled BSDF')
    if not p:return m0
    g=n.nodes.new('ShaderNodeNewGeometry');t=n.nodes.new('ShaderNodeTexCoord');s=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(t.outputs['Object'],s.inputs[0])
    r=n.nodes.new('ShaderNodeMapRange');r.inputs['From Min'].default_value=0;r.inputs['From Max'].default_value=2.7;r.inputs['To Min'].default_value=.45;r.inputs['To Max'].default_value=1.25;n.links.new(s.outputs[2],r.inputs['Value'])
    a=n.nodes.new('ShaderNodeMath');a.operation='MULTIPLY';n.links.new(r.outputs['Result'],a.inputs[0]);n.links.new(oznit(n,'isik'),a.inputs[1])
    c=n.nodes.new('ShaderNodeMix');c.data_type='RGBA';c.blend_type='MULTIPLY';c.inputs[0].default_value=1
    i=p.inputs['Base Color']
    if i.is_linked:n.links.new(i.links[0].from_socket,c.inputs[6])
    else:c.inputs[6].default_value=i.default_value
    w=n.nodes.new('ShaderNodeMix');w.data_type='RGBA';w.inputs[6].default_value=(1,.50,.20,1);w.inputs[7].default_value=(1,.70,.44,1);n.links.new(oznit(n,'ton'),w.inputs[0]);n.links.new(w.outputs[2],c.inputs[7])
    n.links.new(c.outputs[2],p.inputs['Emission Color']);n.links.new(a.outputs[0],p.inputs['Emission Strength']);return m
def perde(x0,x1,z1,m,y=.42,g=.09,ad='perde'):
    n=int((x1-x0)/.018);V=[];F=[]
    for i in range(n+1):
        x=x0+(x1-x0)*i/n;d=math.sin(i*.42)*.045+math.sin(i*.17+1)*.02;V+=[(x,y+d,.015),(x,y+d*.8,z1)]
    F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)];return mesh(ad,V,F,m)
def zengin(G,KES,isik=True):
    """yalnız filmde görünen ayrıntılar"""
    k=G['kutu'];s=G['sil'];mes,cev,siy,pir,krm,byz,mrm=[G[q] for q in('mes','cev','siy','pir','krm','byz','mrm')]
    tul=bpy.data.materials.new('tul');tul.use_nodes=True;n=tul.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');t=n.nodes.new('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(.9,.86,.8,1);d=n.nodes.new('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=(.85,.81,.75,1);a=n.nodes.new('ShaderNodeBsdfTransparent');x=n.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.5;y=n.nodes.new('ShaderNodeMixShader');y.inputs[0].default_value=.62;n.links.new(t.outputs[0],x.inputs[1]);n.links.new(d.outputs[0],x.inputs[2]);n.links.new(a.outputs[0],y.inputs[1]);n.links.new(x.outputs[0],y.inputs[2]);n.links.new(y.outputs[0],o.inputs[0])
    kum=mat('kumperde',(.33,.29,.24),.95)
    P=[]
    if KES>2.6 or isik=='hepsi':
        P+=[perde(.42,1.25,2.66,kum,.36),perde(5.3,6.1,2.66,kum,.36),perde(1.2,1.9,2.66,tul,.46),perde(6.55,7.35,2.66,kum,.36),perde(10.4,10.9,2.66,kum,.36),perde(7.2,8.6,2.66,tul,.46)]
        k([.35,.3,2.64,6.2,.55,2.7],byz)
        # televizyon duvarı: ahşap çıta
        for i in range(44):k([6.262,.55+i*.075,.02,6.292,.55+i*.075+.045,2.68],cev)
        k([6.29,.55,.0,6.3,3.88,2.7],siy)
        # tablo ve ayna
        k([.27,1.75,1.2,.30,3.2,2.15],mes);k([.302,1.79,1.24,.306,3.16,2.11],mat('tablo',(.42,.30,.20),.8))
        k([.306,2.1,1.24,.309,2.75,1.75],mat('tablo2',(.05,.14,.11),.8));k([.306,1.95,1.5,.3085,2.35,1.9],mat('tablo3',(.62,.40,.24),.8))
        k([2.0-.35,5.70,1.15,2.45,5.745,2.0],mes);k([1.69,5.69,1.19,2.41,5.70,1.96],mat('tablo4',(.55,.50,.42),.8));k([1.85,5.685,1.35,2.15,5.69,1.8],mat('t5',(.10,.13,.12),.8))
        # sarkıt
        for i,xx in enumerate((2.35,2.8,3.25)):
            s(xx,4.75,1.86,2.7,.004,siy);s(xx,4.75,1.62,1.86,.15,pir,.035);bpy.ops.mesh.primitive_uv_sphere_add(radius=.055,location=(xx,4.75,1.64));bpy.context.object.data.materials.append(mat('ampul%d'%i,(1,1,1),.5,0,(1,.72,.42),22))
        # yer lambası
        s(5.1,3.95,0,.02,.16,siy);s(5.1,3.95,.02,1.5,.012,siy);q=s(5.1,3.95,1.45,1.78,.21,mat('abajur',(.8,.72,.6),.9,0,(1,.68,.38),2.6),.15)
        # tavan: gizli ışık bandı ve spotlar
        for a,b in ((1.0,1.6),(3.1,1.6),(5.0,1.6),(1.0,3.6),(3.1,3.6),(5.0,3.6),(5.0,5.1),(8.0,1.4),(9.9,1.4),(8.0,3.6),(9.9,3.6)):
            s(a,b,2.688,2.699,.055,siy);s(a,b,2.684,2.6895,.038,mat('spot',(1,1,1),.5,0,(1,.76,.5),9))
        k([.24,.02,2.7,10.96,8.56,2.72],G['duv'])   # tavan
        k([.24,.26,.0,.262,5.75,.08],byz);k([.26,5.728,.0,2.6,5.75,.08],byz)
        # raf ve kitap
    if isik:
        def al(x,y,z,w,h,e,c=(1,.70,.42)):
            l=bpy.data.lights.new('i','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=e;l.color=c;q=bpy.data.objects.new('i',l);LINK(q);q.location=(x,y,z);q.visible_camera=False;q.visible_glossy=False;return q
        P+=[al(a,b,2.68,.16,.16,e) for a,b,e in ((1.0,1.6,13),(3.1,1.6,13),(5.0,1.6,13),(1.0,3.6,13),(3.1,3.6,13),(5.0,3.6,13),(5.0,5.1,18),(9.0,2.2,42))]+[al(2.8,4.75,1.6,.9,.2,26),al(1.9,7.2,2.68,1.6,.4,70,(1,.78,.55)),al(8.8,7.2,2.68,1,.4,30),al(5,7.2,2.68,.4,.4,24)]
    return P
def tekbalkon(G):
    N=120;L=[(X*i/N,-tasma(X*i/N,0)) for i in range(N+1)];f=round(CL/22.4)*22.4/CL;L=[(x,-tasma((x-XA)*f+XA,0)) for x,_ in L]
    bey=mat('dalga',(.66,.64,.61),.5);bro=mat('bronz',(.10,.065,.04),.38,.85)
    V=[(x,y,-.03) for x,y in L]+[(X,Y,-.03),(0,Y,-.03)];n=len(V);V+=[(x,y,-.27) for x,y,_ in V];mesh('taban',V,[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],bey,False)
    m=len(L);V=[(x,y+.1,-.004) for x,y in L]+[(X,.1,-.004),(0,.1,-.004)];mesh('karo',V,[tuple(range(m+2))],G['dsk'],False)
    P=[(0.03,.0)]+[(min(max(x,.03),X-.03),y+.11) for x,y in L]+[(X-.03,.0)];q=len(P)
    mesh('kcam',[(x,y,z) for z in(.02,1.0) for x,y in P],[(i,i+1,i+1+q,i+q) for i in range(q-1)],bpy.data.materials['cam'])
    V=[];F=[]
    for i,(x,y) in enumerate(P):
        a=P[max(0,i-1)];b=P[min(q-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];h=math.hypot(dx,dy) or 1;nx,ny=-dy/h*.025,dx/h*.025
        V+=[(x+nx,y+ny,1.0),(x+nx,y+ny,1.04),(x-nx,y-ny,1.04),(x-nx,y-ny,1.0)]
        if i:
            for c in range(4):F.append((4*i-4+c,4*i-4+(c+1)%4,4*i+(c+1)%4,4*i+c))
    mesh('kray',V,F,bro,False)
def kur(cevreli=True,KES=2.7,isikli=True,hepsi=False):
    G=daire.kur(KES);BAL=[o for o in bpy.data.objects]
    # düz balkonu kaldır: kıvrımlı döşeme gelecek
    for o in list(bpy.data.objects):
        if o.type=='MESH' and len(o.data.vertices)==8:
            ys=[(o.matrix_world@v.co).y for v in o.data.vertices];zs=[(o.matrix_world@v.co).z for v in o.data.vertices];xs=[(o.matrix_world@v.co).x for v in o.data.vertices]
            if (min(ys)<-1.55 and max(xs)-min(xs)>4) or (abs(min(ys)+1.65)<.02 and max(ys)-min(ys)>1.5 and max(xs)-min(xs)<.1) or max(zs)<-.015 and min(ys)<.01:bpy.data.objects.remove(o)
    kopya=[o for o in bpy.data.objects if o.type=='MESH']
    if not cevreli:tekbalkon(G);ES=set(bpy.data.objects);zengin(G,KES,isikli);G['EK']=[o for o in bpy.data.objects if o not in ES];return G
    dep=bpy.context.evaluated_depsgraph_get()
    # öbür daireler: birleşik ağ, kendi ışığıyla
    import bmesh
    M={};V=[];F=[];FM=[];ML=[]
    for o in kopya:
        if len(o.data.polygons)>400 or o.location.y<-.3 and len(o.data.vertices)!=8:continue
        me=o.data;w=o.matrix_world;b=len(V);V+=[tuple(w@v.co) for v in me.vertices];m0=o.data.materials[0]
        if m0.name not in M:M[m0.name]=len(ML);ML.append(pisir(m0))
        for f in me.polygons:F.append(tuple(b+i for i in f.vertices));FM.append(M[m0.name])
    kp=pisir(mat('kperde',(.55,.5,.43),.95))
    me=bpy.data.meshes.new('daireB');me.from_pydata(V,[],F);[me.materials.append(m) for m in ML];me.polygons.foreach_set('material_index',FM);me.update()
    KP=[]
    for a,b in ((.42,1.5),(4.4,6.1),(6.55,8.3),(9.4,10.9),(.42,6.1),(6.55,10.9)):
        p=perde(a,b,2.66,kp,.36);KP.append(p.data);bpy.data.objects.remove(p)
    tv=pisir(mat('btavan',(.8,.77,.72),.8));t=bpy.data.meshes.new('tav');t.from_pydata([(.0,.0,2.69),(X,.0,2.69),(X,Y,2.69),(0,Y,2.69)],[],[(0,1,2,3)]);t.materials.append(tv)
    tas=mat('traverten',(.16,.125,.10),.55);bro=mat('bronz',(.10,.065,.04),.38,.85);bey=mat('dalga',(.66,.64,.61),.5);led=mat('led',(1,1,1),.5,0,(1,.56,.24),9)
    cm=bpy.data.materials['cam'];zem=G['dsk']
    # dış kaplama (açıklıklar aynı): dikey traverten
    def kapla(mx,my,mz,ayna):
        for a,b,z0,z1 in ((0,.74,0,2.74),(5.66,7.14,0,2.74),(10.56,X,0,2.74),(.74,5.66,2.5,2.74),(7.14,10.56,2.5,2.74),(7.14,10.56,0,.12)):
            u,v=(X-b,X-a) if ayna else (a,b);PV.extend([(mx+u,-.05,mz+z0),(mx+v,-.05,mz+z0),(mx+v,-.05,mz+z1),(mx+u,-.05,mz+z1)]);n=len(PV);PF.append((n-4,n-3,n-2,n-1))
    PV=[];PF=[];random.seed(11)
    for k in range(-KAT,TOP+1):
        z=k*HK;doseme(k,z,bey,led,zem);korkuluk(k,z,cm,bro)
        for c in(-1,0,1):
            ay=c!=0;kapla(c*X,0,z,ay)
            if k==0 and c==0 and not hepsi:continue
            r=random.random();on=.0 if r<.36 else random.choice((.22,.35,.5,.7,1.0))*random.uniform(.8,1.2);
            if abs(k)<=1 and abs(c)<=1:on=random.uniform(.5,.9)
            ton=random.random();L=[me,t]+[KP[i] for i in random.choice([(0,1,2,3),(4,2),(0,1,5),(0,2),(1,3),(4,5),(2,),(0,1,2,3)])]
            for d in L:
                o=bpy.data.objects.new('kom',d);LINK(o);o.location=(c*X+(X if ay else 0),0,z);o.scale=(-1 if ay else 1,1,1);o['isik']=on if on else .012;o['ton']=ton
    mesh('kaplama',PV,PF,tas,False)
    # yan ve arka cepheler: cam + ışıklı oda derinliği
    YV=[];YF=[];fm=[]
    ode=mat('oda',(.5,.45,.4),.9);od2=pisir(ode)
    def yan(x,yon):
        for k in range(-KAT,TOP+1):
            z=k*HK
            for j in range(4):
                y0=.6+j*4.8;y1=y0+4.0;d=-yon*2.6
                V=[(x,y0,z+.12),(x,y1,z+.12),(x,y1,z+2.5),(x,y0,z+2.5)];VI=[(x+d,*v[1:]) for v in V]
                o=mesh('yoda',V+VI,[(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)],od2,False);o['isik']=0.015 if random.random()<.35 else random.uniform(.2,.9);o['ton']=random.random()
                mesh('ycam',[(x+yon*.0,*v[1:]) for v in V],[(0,1,2,3)],cm,False)
                for yy in (y0,(y0+y1)/2,y1):G['kutu']([x-.04,yy-.03,z+.1,x+.04,yy+.03,z+2.52],bro)
            for j in range(5):
                a=max(0,.6+j*4.8-.8);b=.6+j*4.8 if j<4 else DER;mesh('ykap',[(x,a,z),(x,b,z),(x,b,z+2.74),(x,a,z+2.74)],[(0,1,2,3)],tas,False)
            mesh('ykap2',[(x,0,z+2.5),(x,DER,z+2.5),(x,DER,z+2.74),(x,0,z+2.74)],[(0,1,2,3)],tas,False)
    yan(XA,-1);yan(XB,1)
    # çatı
    z=(TOP+1)*HK;doseme(TOP+1,z,bey,led,zem);G['kutu']([-4,3,z,15,17,z+2.3],bro)
    if hepsi:
        for o in kopya:o.hide_render=True
        return G
    zengin(G,KES,isikli);return G
