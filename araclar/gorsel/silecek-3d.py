import bpy,math,sys
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=72;S.cycles.use_denoising=True;S.render.film_transparent=True;S.render.resolution_x=640;S.render.resolution_y=760;S.view_settings.view_transform='AgX' if 'AgX' in [i.name for i in S.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
def mat(n,c,r,m=0,coat=0,bump=0,sc=60,stretch=None):
    M=bpy.data.materials.new(n);M.use_nodes=True;N=M.node_tree.nodes;L=M.node_tree.links;b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Coat Weight'].default_value=coat
    if bump:
        t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=6;u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02;co=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping')
        if stretch:mp.inputs['Scale'].default_value=stretch
        L.new(co.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs['Vector'],t.inputs['Vector']);L.new(t.outputs['Fac'],u.inputs['Height']);L.new(u.outputs['Normal'],b.inputs['Normal'])
        rr=N.new('ShaderNodeMapRange');rr.inputs['To Min'].default_value=max(.04,r-.1);rr.inputs['To Max'].default_value=r+.12;L.new(t.outputs['Fac'],rr.inputs['Value']);L.new(rr.outputs['Result'],b.inputs['Roughness'])
    return M
sar=mat('sari',(.95,.55,.005),.34,0,.35,.06,40);kau=mat('kaucuk',(.012,.013,.014),.5,0,0,.12,30);mt=mat('celik',(.72,.74,.76),.24,1,0,.12,8,(1,60,60));ko=mat('siyah',(.015,.03,.034),.62,0,0,.35,120)
def kutu(x,y,z,sx,sy,sz,m,bv=.03,ry=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(0,ry,0));o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(scale=True,location=False,rotation=False);b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=5;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
# z yukarı; bıçak üstte. genişlik 7.1 birim = 142 px
kutu(0,-.02,3.72,7.1,.07,.62,kau,.03)
kutu(0,-.1,3.34,6.6,.26,.4,mt,.09)
kutu(0,-.235,3.34,6.4,.05,.09,mt,.02)
for x in(-3.32,3.32):kutu(x,-.1,3.34,.16,.32,.46,kau,.05)
# boyun: genişten dara
def govde(pr,m,d=.22):
    # pr: (z,yarıgenişlik,yarıkalınlık)
    n=40;v=[];f=[]
    for z,a,b in pr:
        for i in range(n):
            t=2*math.pi*i/n;c,s=math.cos(t),math.sin(t);e=.62
            v.append((math.copysign(abs(c)**e,c)*a,math.copysign(abs(s)**e,s)*b-.12,z))
    for k in range(len(pr)-1):
        for i in range(n):f.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    f.append(tuple(range(n))[::-1]);f.append(tuple((len(pr)-1)*n+i for i in range(n)))
    M=bpy.data.meshes.new('g');M.from_pydata(v,[],f);M.update();o=bpy.data.objects.new('g',M);bpy.context.collection.objects.link(o);o.data.materials.append(m)
    for p in M.polygons:p.use_smooth=True
    s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=2;return o
govde([(3.42,.95,.3),(3.36,1.0,.34),(3.1,1.0,.36),(2.9,.86,.36),(2.5,.6,.35),(2.1,.45,.34),(1.8,.4,.34),(1.7,.4,.34)],sar)
kutu(0,-.44,2.98,1.2,.1,.2,ko,.06)
bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.13,depth=.16,location=(0,-.5,2.62),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mt);b=bpy.context.object.modifiers.new('b','BEVEL');b.width=.03;b.segments=3
govde([(1.76,.42,.36),(1.72,.45,.39),(1.4,.45,.39),(.4,.43,.37),(-1.4,.46,.4),(-2.9,.45,.39),(-3.3,.42,.37),(-3.5,.32,.28),(-3.56,.15,.13)],sar)
for i in range(9):
    z=1.35-i*.33
    govde([(z+.13,.452,.4),(z+.1,.485,.43),(z,.495,.44),(z-.1,.485,.43),(z-.13,.452,.4)],ko)
def isik(l,r,e,s,c=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.shape='RECTANGLE';d.size=s;d.size_y=sy or s;d.color=c;o=bpy.data.objects.new('a',d);o.location=l;o.rotation_euler=r;bpy.context.collection.objects.link(o)
isik((-5,-7,7),(math.radians(48),0,math.radians(-34)),900,4,(1,.96,.9));isik((6,-5,1),(math.radians(80),0,math.radians(52)),260,1.2,(.86,.93,1),7);isik((0,-3,-7),(math.radians(150),0,0),90,5)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.45
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=8.9;o=bpy.data.objects.new('c',c);o.location=(0,-20,3.4);o.rotation_euler=(math.radians(81),0,0);bpy.context.collection.objects.link(o);S.camera=o
S.render.filepath=sys.argv[-1];S.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
