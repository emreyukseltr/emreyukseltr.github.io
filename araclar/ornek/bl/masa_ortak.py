# Masa ürünleri için ortak Blender araçları. Birim: 1 = 1 cm. Kamera dik değil, eğimli yukarıdan (EG derece), paralel izdüşüm.
import bpy,bmesh,math,random,sys,os
import numpy as np
from mathutils import Vector,Matrix,noise
from PIL import Image,ImageFilter
PI=math.pi
DOK=os.path.abspath('masa_dok');os.makedirs(DOK,exist_ok=True)
def sifirla(px,sp,kare,eg,mrk=(0,0,1.5)):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;r=s.render
    r.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=sp;c.use_adaptive_sampling=True;c.adaptive_threshold=.015;c.use_denoising=True
    c.max_bounces=12;c.transmission_bounces=10;c.transparent_max_bounces=12;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=6
    r.film_transparent=True;c.film_transparent_glass=True;r.resolution_x=r.resolution_y=px;r.resolution_percentage=100;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.threads_mode='FIXED';r.threads=4
    s.view_settings.view_transform='Standard';s.view_settings.look='None'
    k=bpy.data.cameras.new('k');k.type='ORTHO';k.ortho_scale=kare;k.clip_end=500;o=bpy.data.objects.new('k',k);s.collection.objects.link(o)
    e=math.radians(eg);M=Vector(mrk);o.location=M+Vector((0,-math.sin(e)*120,math.cos(e)*120));o.rotation_euler=(M-o.location).to_track_quat('-Z','Y').to_euler();s.camera=o
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree;bg=n.nodes['Background'];bg.inputs[1].default_value=.46
    # gökyüzü: üstten aydınlık, ufka doğru koyulaşan yumuşak bir oda; metal ve cam bunu yansıtır
    g=n.nodes.new('ShaderNodeTexGradient');g.gradient_type='EASING';tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,math.radians(90),0);mp.inputs['Location'].default_value=(.1,0,0)
    cr=n.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.52,.52,.50,1);cr.color_ramp.elements[1].color=(1,.99,.97,1);cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[1].position=.95
    n.links.new(tc.outputs['Generated'],mp.inputs['Vector']);n.links.new(mp.outputs['Vector'],g.inputs['Vector']);n.links.new(g.outputs['Fac'],cr.inputs['Fac']);n.links.new(cr.outputs['Color'],bg.inputs['Color'])
    def isik(ad,yer,bak,guc,boy,renk):
        l=bpy.data.lights.new(ad,'AREA');l.energy=guc;l.shape='DISK';l.size=boy;l.color=renk;q=bpy.data.objects.new(ad,l);s.collection.objects.link(q);q.location=yer;q.rotation_euler=(Vector(bak)-Vector(yer)).to_track_quat('-Z','Y').to_euler();q.visible_camera=False
    isik('ana',(-34,30,82),(0,0,0),98000,34,(1,.975,.94));isik('dolgu',(60,-40,40),(0,0,0),15000,55,(.95,.97,1))
    bpy.ops.mesh.primitive_plane_add(size=400);y=bpy.context.object;y.is_shadow_catcher=True
    return s
def cek(yol):
    s=bpy.context.scene;s.render.filepath=os.path.abspath(yol);bpy.ops.render.render(write_still=True)
def mal(ad,renk,rug=.5,sss=0,sr=(1,.5,.35),so=.4,coat=0,spec=.5,met=0,trans=0,ior=1.45,bump=None,dok=None,sheen=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree;p=n.nodes['Principled BSDF'];I=p.inputs
    I['Base Color'].default_value=(*renk,1);I['Roughness'].default_value=rug;I['Metallic'].default_value=met;I['Specular IOR Level'].default_value=spec;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.06;I['Transmission Weight'].default_value=trans;I['IOR'].default_value=ior
    if sheen:I['Sheen Weight'].default_value=sheen
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=sr;I['Subsurface Scale'].default_value=so
    if dok:
        t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(dok);t.extension='EXTEND';n.links.new(t.outputs['Color'],I['Base Color'])
        if bump and bump[0]=='dok':
            b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump[1];b.inputs['Distance'].default_value=bump[2];n.links.new(t.outputs['Color'],b.inputs['Height']);n.links.new(b.outputs['Normal'],I['Normal'])
    if bump and bump[0]!='dok':
        t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bump[0];t.inputs['Detail'].default_value=7;t.inputs['Roughness'].default_value=.62;c=n.nodes.new('ShaderNodeTexCoord');b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump[1];b.inputs['Distance'].default_value=bump[2];n.links.new(c.outputs['Object'],t.inputs['Vector']);n.links.new(t.outputs['Fac'],b.inputs['Height']);n.links.new(b.outputs['Normal'],I['Normal'])
    return m
def gurultu(m,r1,r2,olcek,det=6,poz=(.35,.65),esas='Base Color'):
    # malzemenin rengini iki renk arasında gürültüyle karıştırır
    n=m.node_tree;p=n.nodes['Principled BSDF'];t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=olcek;t.inputs['Detail'].default_value=det;t.inputs['Roughness'].default_value=.6;c=n.nodes.new('ShaderNodeTexCoord');cr=n.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].color=(*r1,1);cr.color_ramp.elements[1].color=(*r2,1);cr.color_ramp.elements[0].position=poz[0];cr.color_ramp.elements[1].position=poz[1]
    n.links.new(c.outputs['Object'],t.inputs['Vector']);n.links.new(t.outputs['Fac'],cr.inputs['Fac']);n.links.new(cr.outputs['Color'],p.inputs[esas]);return m
def renkli(m):
    # köşe rengi 'r' katmanını kullan
    n=m.node_tree;p=n.nodes['Principled BSDF'];a=n.nodes.new('ShaderNodeVertexColor');a.layer_name='r';n.links.new(a.outputs['Color'],p.inputs['Base Color']);return m
def isi(m,renk,guc):
    # malzeme kendi renginde hafifçe ışır; renk None ise köşe rengiyle
    n=m.node_tree;I=n.nodes['Principled BSDF'].inputs;I['Emission Strength'].default_value=guc
    if renk:I['Emission Color'].default_value=(*renk,1)
    else:n.links.new([q for q in n.nodes if q.type=='VERTEX_COLOR'][0].outputs['Color'],I['Emission Color'])
    return m
def cam(ad='cam',renk=(1,1,1),ior=1.45,rug=0):
    # gölgesi koyu olmayan cam
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');g=n.nodes.new('ShaderNodeBsdfGlass');g.inputs['Color'].default_value=(*renk,1);g.inputs['IOR'].default_value=ior;g.inputs['Roughness'].default_value=rug
    t=n.nodes.new('ShaderNodeBsdfTransparent');t.inputs['Color'].default_value=(*[.86*x for x in renk],1);lp=n.nodes.new('ShaderNodeLightPath');x=n.nodes.new('ShaderNodeMixShader');n.links.new(lp.outputs['Is Shadow Ray'],x.inputs[0]);n.links.new(g.outputs[0],x.inputs[1]);n.links.new(t.outputs[0],x.inputs[2]);n.links.new(x.outputs[0],o.inputs[0]);return m
def sivi(ad,renk,yogun,ior=1.33):
    # hacim soğurmalı sıvı
    m=cam(ad,(1,1,1),ior);n=m.node_tree;v=n.nodes.new('ShaderNodeVolumeAbsorption');v.inputs['Color'].default_value=(*renk,1);v.inputs['Density'].default_value=yogun;n.links.new(v.outputs[0],[q for q in n.nodes if q.type=='OUTPUT_MATERIAL'][0].inputs['Volume']);return m
def obj(ad,V,F,m=None,duz=True,uv=None,renk=None):
    me=bpy.data.meshes.new(ad);me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new(ad,me);bpy.context.scene.collection.objects.link(o)
    if m:me.materials.append(m)
    if duz:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if uv:
        u=me.uv_layers.new(name='u');
        for l in me.loops:u.data[l.index].uv=uv(*V[l.vertex_index]) if callable(uv) else uv[l.vertex_index]
    if renk is not None:
        a=me.color_attributes.new('r','FLOAT_COLOR','POINT')
        for i in range(len(V)):a.data[i].color=(*(renk(*V[i]) if callable(renk) else renk[i]),1)
    return o
def torna(ad,P,m,N=160,f=None,uv=None,renk=None,yer=(0,0,0)):
    V=[];F=[];n=len(P)
    for i,(r,z) in enumerate(P):
        for j in range(N):
            t=2*PI*j/N;rr,zz=(f(t,i,r,z) if f else (r,z));V.append((rr*math.cos(t),rr*math.sin(t),zz))
    for i in range(n-1):
        for j in range(N):F.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
    o=obj(ad,V,F,m,True,uv,renk);o.location=yer;return o
def yuvarla(P,r=.12,n=5):
    # kırık çizginin köşelerini yuvarlar (r,z listesi)
    O=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        A=Vector(a);B=Vector(b);C=Vector(c);d1=(A-B);d2=(C-B);q=min(r,d1.length*.45,d2.length*.45);p1=B+d1.normalized()*q;p2=B+d2.normalized()*q
        for i in range(n+1):
            t=i/n;O.append(tuple((1-t)**2*p1+2*t*(1-t)*B+t*t*p2))
    O.append(P[-1]);return O
def kure(ad,yer,r,m,u=32,v=20,ol=(1,1,1),rot=(0,0,0),f=None,renk=None):
    V=[];F=[]
    for i in range(v+1):
        p=PI*i/v
        for j in range(u):
            t=2*PI*j/u;q=Vector((math.sin(p)*math.cos(t),math.sin(p)*math.sin(t),math.cos(p)));k=r*(f(q) if f else 1);V.append(tuple(q*k))
    for i in range(v):
        for j in range(u):F.append((i*u+j,(i+1)*u+j,(i+1)*u+(j+1)%u,i*u+(j+1)%u))
    o=obj(ad,V,F,m,True,None,renk);o.location=yer;o.scale=ol;o.rotation_euler=rot;return o
def disk(ad,R,z,m,n=48,N=128,f=None,uvr=None):
    # yüzeyi dokulu disk; f(x,y)->z eklemesi
    P=[(R*i/n,0) for i in range(n+1)];V=[(0,0,z+(f(0,0) if f else 0))];F=[]
    for i in range(1,n+1):
        for j in range(N):
            t=2*PI*j/N;x,y=R*i/n*math.cos(t),R*i/n*math.sin(t);V.append((x,y,z+(f(x,y) if f else 0)))
    for j in range(N):F.append((0,1+j,1+(j+1)%N))
    for i in range(n-1):
        for j in range(N):a=1+i*N;F.append((a+j,a+N+j,a+N+(j+1)%N,a+(j+1)%N))
    q=uvr or R;return obj(ad,V,F,m,True,lambda x,y,z:(x/q*.5+.5,y/q*.5+.5))
def boru(ad,N_,r,m,kes=12,kapa=True,ez=1):
    # noktalar boyunca boru; r sayı ya da liste; ez: dikey ezme
    V=[];F=[];P=[Vector(p) for p in N_];n=len(P)
    for i,p in enumerate(P):
        t=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized();y=Vector((0,0,1)) if abs(t.z)<.95 else Vector((0,1,0));a=t.cross(y).normalized();b=a.cross(t).normalized();q=r[i] if isinstance(r,(list,tuple)) else r
        for j in range(kes):
            u=2*PI*j/kes;V.append(tuple(p+a*q*math.cos(u)+b*q*ez*math.sin(u)))
    for i in range(n-1):
        for j in range(kes):F.append((i*kes+j,i*kes+(j+1)%kes,(i+1)*kes+(j+1)%kes,(i+1)*kes+j))
    if kapa:F.append(tuple(reversed(range(kes))));F.append(tuple((n-1)*kes+j for j in range(kes)))
    return obj(ad,V,F,m)
def kutu(ad,b,m,yer=(0,0,0),rot=(0,0,0),pah=.12,seg=4,bol=0,f=None,uv=None):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=Vector((v.co.x*b[0],v.co.y*b[1],v.co.z*b[2]))
    if pah:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=pah,segments=seg,profile=.5,affect='EDGES')
    if bol:bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>max(b)/bol],cuts=bol,use_grid_fill=True)
    if f:
        for v in bm.verts:v.co=v.co+Vector(f(v.co))
    me=bpy.data.meshes.new(ad);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(ad,me);bpy.context.scene.collection.objects.link(o);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o.location=yer;o.rotation_euler=rot
    if uv:
        u=me.uv_layers.new(name='u')
        for l in me.loops:u.data[l.index].uv=uv(*me.vertices[l.vertex_index].co)
    return o
def uzat(ad,P,h,m,pah=.1,seg=4,z=0,rot=0,yer=(0,0),alt=0,uv=None,bol=0,f=None):
    # 2B çokgeni h kadar yükselt, kenarlarını yuvarla
    bm=bmesh.new();V=[bm.verts.new((x,y,0)) for x,y in P];bm.faces.new(V);bm.normal_update()
    q=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]);bmesh.ops.translate(bm,verts=[v for v in q['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,0,h));bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    if pah:
        E=[e for e in bm.edges if (alt or any(v.co.z>h*.5 for v in e.verts))];bmesh.ops.bevel(bm,geom=E,offset=pah,segments=seg,profile=.5,affect='EDGES')
    if bol:
        bmesh.ops.triangulate(bm,faces=bm.faces[:])
        for _ in range(6):
            E=[e for e in bm.edges if e.calc_length()>bol]
            if not E:break
            bmesh.ops.subdivide_edges(bm,edges=E,cuts=1);bmesh.ops.triangulate(bm,faces=bm.faces[:])
    if f:
        for v in bm.verts:v.co=v.co+Vector(f(v.co))
    me=bpy.data.meshes.new(ad);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(ad,me);bpy.context.scene.collection.objects.link(o);me.materials.append(m);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o.location=(yer[0],yer[1],z);o.rotation_euler=(0,0,rot)
    if uv:
        u=me.uv_layers.new(name='u')
        for l in me.loops:u.data[l.index].uv=uv(*me.vertices[l.vertex_index].co)
    try:
        mo=o.modifiers.new('n','WEIGHTED_NORMAL');mo.keep_sharp=True
    except Exception:pass
    return o
def tasi(L,yer=(0,0,0),rot=0,ol=1):
    M=Matrix.Translation(Vector(yer))@Matrix.Rotation(rot,4,'Z')@Matrix.Scale(ol,4)
    for o in L:o.matrix_world=M@(Matrix.Translation(o.location)@o.rotation_euler.to_matrix().to_4x4()@Matrix.Diagonal((*o.scale,1)))
    return L
# --- sofra takımı -------------------------------------------------------------
KIRMIZI=(.52,.045,.02)
def porselen():return mal('porselen',(.70,.694,.675),.16,coat=.7,spec=.5)
def tabak(R,m,cizgi=None,h=1.7,yer=(0,0,0),kenar=.24):
    P=[(0,.32),(R*.56,.32),(R*.60,.34),(R*.66,.52),(R*.80,h*.66),(R*.97,h),(R,h+.06),(R+.03,h-.02),(R*.985,h-.2),(R*.82,h*.42),(R*.66,.12),(R*.6,0),(R*.52,0),(R*.5,.1),(0,.1)]
    L=[torna('tabak',yuvarla(P,.35,5),m,200)]
    if cizgi:
        q=[]
        for k in (.945,):
            r=R*k;z=h*.66+(h-h*.66)*(k-.80)/.17;q+=[(r-kenar/2,z-.035+.012),(r-kenar/2+.03,z+.0),(r+kenar/2-.03,z+.058),(r+kenar/2,z+.03)]
        L.append(torna('cizgi',q,cizgi,200))
    for o in L:o.location=yer
    return L
def fincan(R,h,m,cizgi=None,taban=.62,yer=(0,0,0),kulp=1,kr=None,egri=1.7,kal=.28):
    # R: ağız yarıçapı
    D=[];n=22
    for i in range(n+1):
        t=i/n;r=R*(taban+(1-taban)*(1-(1-t)**egri));D.append((r,.55+(h-.55)*t))
    P=[(0,0),(R*taban*.86,0),(R*taban*.9,.12),(R*taban*.92,.45)]+D+[(R-kal*.35,h+.07),(R-kal,h-.02)]+[(max(r-kal,.05),z+.02) for r,z in reversed(D[3:-1])]+[(R*taban*.6,.95),(0,.9)]
    L=[torna('fincan',P,m,160)]
    if cizgi:
        r=R;L.append(torna('fc',[(r+.012,h-.42),(r+.03,h-.38),(r+.03,h-.16),(r+.012,h-.12)],cizgi,160))
    if kulp:
        k=kr or h*.34;c=Vector((R*.9,0,h*.56));N=[]
        for i in range(25):
            a=-1.32+2.64*i/24;N.append((c.x+k*1.28*math.cos(a)-k*.12,0,c.z+k*math.sin(a)))
        L.append(boru('kulp',N,[.3+.10*abs(i-12)/12 for i in range(25)],m,16,True,.9))
    for o in L:o.location=yer
    return L
def celik():return mal('celik',(.72,.71,.69),.16,met=1)
def kasik(b=12,m=None,yer=(0,0,0),rot=0,z=.2):
    # b: boy; uç +x yönünde
    m=m or celik();K=b*.27;W=b*.095;V=[];F=[];n=26;k=9
    def gen(t):
        if t<.34:
            q=t/.34;return max(.02,W*math.sin(PI*min(1,q*.92+.0))**.62*(1.04-.18*q)+ .0)
        q=(t-.34)/.66;return .19+.34*q**1.7*(1 if q<.97 else 1-(q-.97)*12)
    for i in range(n+1):
        t=i/n;x=-b*.42+0;X=b*.5-b*t;g=gen(t);ck=(math.sin(PI*min(1,t/.36))*.62 if t<.36 else 0);zz=z+(.10 if t<.34 else .10+.55*math.sin(PI*min(1,(t-.34)/.66*.9)))
        for j in range(k):
            u=-1+2*j/(k-1);V.append((X,g*u,zz-ck*(1-u*u)+(.12 if t<.36 else .10*(1-u*u))))
    for i in range(n):
        for j in range(k-1):F.append((i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1))
    o=obj('kasik',V,F,m);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.11;s.offset=0;u=o.modifiers.new('u','SUBSURF');u.levels=u.render_levels=2
    return tasi([o],yer,rot)
def catal(b=15,m=None,yer=(0,0,0),rot=0,z=.2):
    m=m or celik();L=[];W=b*.075
    N=[(b*.5-b*.30-b*.7*i/16,0,z+.12+.75*math.sin(PI*min(1,i/16*.95))) for i in range(17)]
    V=[];F=[];k=5
    for i,(x,y,zz) in enumerate(N):
        q=i/16;g=(W*.98*(1-q/.14)+.2*(q/.14) if q<.14 else .2+.36*((q-.14)/.86)**1.6)
        for j in range(k):u=-1+2*j/(k-1);V.append((x,g*u,zz+.05*(1-u*u)))
    for i in range(16):
        for j in range(k-1):F.append((i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1))
    o=obj('sap',V,F,m);s=o.modifiers.new('s','SOLIDIFY');s.thickness=.13;s.offset=0;u=o.modifiers.new('u','SUBSURF');u.levels=u.render_levels=2;L.append(o)
    for d in range(4):
        y=W*(-.86+.573*d);P=[]
        for i in range(11):q=i/10;P.append((b*.5-b*.30-.05+b*.235*q,y*(1-.05*q),z+.13-.28*math.sin(PI*q*.8)+.34*q*q))
        L.append(boru('dis',P,[.135*(1-.55*(i/10)**4) for i in range(11)],m,10,True,.7))
    return tasi(L,yer,rot)
# --- dokular --------------------------------------------------------------------
def gurul(n,olcek,tohum=0,okt=5):
    # numpy ile yumuşak gürültü 0..1
    g=np.random.default_rng(tohum);T=np.zeros((n,n));a=1;top=0
    for o in range(okt):
        k=max(2,int(olcek*2**o));q=g.random((k+3,k+3));im=Image.fromarray((q*255).astype('uint8')).resize((int(n*(k+3)/k)+2,)*2,Image.BICUBIC);T+=a*np.asarray(im)[:n,:n]/255;top+=a;a*=.52
    T/=top;return (T-T.min())/(T.max()-T.min())
def yum(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def kar(a,b,t):return a[None,None,:]*(1-t[...,None])+b[None,None,:]*t[...,None] if a.ndim==1 and b.ndim==1 else a*(1-t[...,None])+b*t[...,None]
def hx(s):return np.array([int(s[i:i+2],16)/255 for i in (1,3,5)])
def koord(n):
    y,x=np.mgrid[0:n,0:n];return (x+.5)/n*2-1,1-(y+.5)/n*2
def kaydet(ad,A,yumus=0):
    im=Image.fromarray((np.clip(A,0,1)*255).astype('uint8'))
    if yumus:im=im.filter(ImageFilter.GaussianBlur(yumus))
    p=f'{DOK}/{ad}.png';im.save(p);return p
