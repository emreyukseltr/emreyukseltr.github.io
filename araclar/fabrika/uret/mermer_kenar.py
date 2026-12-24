"""mermer: kenar biçimleri (her taş için 4 parça). bpy ile: python uret/mermer_kenar.py <taş,…|hepsi> [en] [spp] -> /tmp/ey/yp/mermer/k-<taş>-<biçim>.png"""
import bpy,sys,math,os
K='/tmp/ey/yp/mermer/';A='leylak siyah visne yesil bej afyon'.split();a=sys.argv[1];A=A if a=='hepsi' else a.split(',');W=int(sys.argv[2]) if len(sys.argv)>2 else 560;N=int(sys.argv[3]) if len(sys.argv)>3 else 48
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=N;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.render.resolution_x=W;sc.render.resolution_y=int(W*.6);sc.view_settings.view_transform='Khronos PBR Neutral' if 'Khronos PBR Neutral' in [i.identifier for i in type(sc.view_settings).bl_rna.properties['view_transform'].enum_items] else 'Standard'
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.79,.84,1);w.node_tree.nodes['Background'].inputs[1].default_value=.42
def isik(p,h,g,s,r=(1,1,1)):
    d=bpy.data.lights.new('l','AREA');d.energy=g;d.shape='RECTANGLE';d.size=s[0];d.size_y=s[1];d.color=r;o=bpy.data.objects.new('l',d);o.location=p;sc.collection.objects.link(o);import mathutils;o.rotation_euler=(mathutils.Vector(h)-mathutils.Vector(p)).to_track_quat('-Z','Y').to_euler()
isik((.6,4.6,2.6),(0,0,0),210,(1.2,3.0),(1,.97,.93));isik((-2.6,-1.2,4.2),(0,0,0),120,(2.4,2.4));isik((3.4,-3.8,1.7),(0,0,0),120,(.5,3),(.93,.97,1));isik((0,-4.6,.4),(0,0,0),34,(5,.35))
T=.34;D=1.5;X=1.75   # birim 10 cm: kalınlık, derinlik, yarı uzunluk
def yay(cx,cy,r,a0,a1,n=14):return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
# profil: (y,z), y=0 ön yüz, arkaya doğru +; üstten başlayıp öne ve alta
def pro(b):
    if b=='duz':return [(D,0)]+yay(.012,-.012,.012,90,180,6)+yay(.012,-T+.012,.012,180,270,6)+[(D,-T)]
    if b=='yarim':return [(D,0)]+yay(.21,-.21,.21,90,180,20)+yay(.012,-T+.012,.012,180,270,6)+[(D,-T)]
    if b=='tam':return [(D,0)]+yay(T/2,-T/2,T/2,90,270,30)+[(D,-T)]
    return [(D,0)]+yay(.012,-.012,.012,90,180,6)+yay(.012,-.62+.012,.012,180,270,6)+[(T,-.62),(T,-T),(D,-T)]
m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];im=n.nodes.new('ShaderNodeTexImage');n.links.new(im.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.13;b.inputs['IOR'].default_value=1.5;b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.05
c=bpy.data.cameras.new('c');c.lens=58;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;import mathutils
co.location=(-3.9,-3.7,1.95);co.rotation_euler=(mathutils.Vector((-.08,.62,-.22))-co.location).to_track_quat('-Z','Y').to_euler()
def parca(bi):
    p=pro(bi);L=[0]
    for i in range(1,len(p)):L.append(L[-1]+math.dist(p[i],p[i-1]))
    V=[];F=[];UV=[];k=len(p)
    for x in(-X*.62,X*.62):V+=[(x,y,z) for y,z in p]
    for i in range(k-1):F.append((i,i+1,k+i+1,k+i));UV.append([(0,L[i]),(0,L[i+1]),(1,L[i+1]),(1,L[i])])
    F.append(tuple(range(k))[::-1]);UV.append([(-p[i][0]*.15+.0,L[0]+D-p[i][0]) for i in range(k)][::-1]);F.append(tuple(range(k,2*k)));UV.append([(1,D-p[i][0]) for i in range(k)])
    e=bpy.data.meshes.new('p');e.from_pydata(V,[],F);u=e.uv_layers.new();j=0
    for f,q in zip(e.polygons,UV):
        for x,(s,t) in zip(f.loop_indices,q):
            on=f.index==k-1;uu=(.36+.34*s) if not on else .36+(p[(k-1)-(f.loop_indices.index(x) if 0 else list(f.loop_indices).index(x))][1])*.105;u.data[x].uv=(uu,.86-t*.175)
    for f in e.polygons:f.use_smooth=len(f.vertices)==4 and bi!='kalin' or False
    o=bpy.data.objects.new('p',e);sc.collection.objects.link(o);e.materials.append(m);return o
for t in A:
    im.image=bpy.data.images.load(K+f'p-{t}.png',check_existing=True)
    for bi in('duz','yarim','tam','kalin'):
        o=parca(bi);sc.render.filepath=K+f'k-{t}-{bi}.png';bpy.ops.render.render(write_still=True);bpy.data.objects.remove(o,do_unlink=True)
