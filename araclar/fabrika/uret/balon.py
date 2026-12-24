# balon örneğinin sıcak hava balonu, üç ışık katmanı (safak / gunes / alev), saydam zemin: bpyenv/bin/python balon.py safak|gunes|alev cikti.png [örnek] [boy px]
import bpy,sys,math
from mathutils import Vector
ISIK,CIK=sys.argv[1:3];N=int(sys.argv[3]) if len(sys.argv)>3 else 48;PX=int(sys.argv[4]) if len(sys.argv)>4 else 1500
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data
G=24;ALT=12;YK=96 # dilim, dilim içi bölüm, dikey bölüm
# profil: r(z) ağızdan tepeye, z 0..19 m
P=[(0,1.55),(.6,1.9),(2,3.0),(4,4.7),(6,6.2),(8,7.4),(10,8.15),(12,8.4),(14,8.0),(16,6.7),(17.5,4.9),(18.5,2.9),(19,.9),(19.05,.02)]
def kat(z):
    for i in range(len(P)-1):
        if P[i][0]<=z<=P[i+1][0]:
            a,b=P[i],P[i+1];p0=P[max(0,i-1)];p3=P[min(len(P)-1,i+2)];t=(z-a[0])/(b[0]-a[0]);d=b[0]-a[0]
            m1=(b[1]-p0[1])/(b[0]-p0[0])*d;m2=(p3[1]-a[1])/(p3[0]-a[0])*d;return (2*t**3-3*t**2+1)*a[1]+(t**3-2*t*t+t)*m1+(-2*t**3+3*t*t)*b[1]+(t**3-t*t)*m2
    return P[-1][1]
# renkler
C={'l':(.018,.026,.110),'k':(.78,.20,.045),'s':(.86,.55,.17),'b':(.80,.72,.58),'t':(.035,.23,.26),'r':(.40,.035,.020)}
def renk(g,k): # g dilim, k sıra (0 alt)
    zz=[0,1,2,3,2,1][g%6]
    y=k-zz
    if k<6:return 'r'
    if y<8:return 'k'
    if y<11:return 's'
    if y<14:return 'b'
    if y<17:return 't'
    if y<21:return 'b' if (g+k)%2 else 'l'
    if y<24:return 's'
    if y<28:return 'k'
    return 'l'
SR=36 # yatay panel sırası
zs=[];
for j in range(YK+1):
    u=j/YK;zs.append(19.05*(1-math.cos(math.pi*(.04+.96*u)))/2 if u>0 else 0)
zs[0]=0;v=[];f=[];mi=[];ad=list(C)
nx=G*ALT
for j,z in enumerate(zs):
    r=kat(z)
    for i in range(nx):
        t=i/ALT;k=(i%ALT)/ALT;kab=math.sin(math.pi*k);sis=1+.030*kab*min(1,z/2.5)*(1-.4*(z/19)**3) - .010*(1-min(1,min(k,1-k)*9))*min(1,z/3)
        a=2*math.pi*(i/nx);w=1+.0035*math.sin(z*2.6+i*.9)*(z<6);v.append((r*sis*w*math.cos(a),r*sis*w*math.sin(a),z))
for j in range(YK):
    for i in range(nx):
        a=j*nx+i;b=j*nx+(i+1)%nx;f.append((a,b,b+nx,a+nx));mi.append(ad.index(renk(i//ALT,int((zs[j]+zs[j+1])/2/19.05*SR))))
me=D.meshes.new('zarf');me.from_pydata(v,[],f);o=D.objects.new('zarf',me);S.collection.objects.link(o)
for k in ad:
    m=D.materials.new(k);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear();out=n.new('ShaderNodeOutputMaterial');d=n.new('ShaderNodeBsdfDiffuse');tr=n.new('ShaderNodeBsdfTranslucent');gl=n.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.42;gl.inputs['Color'].default_value=(.9,.9,.9,1)
    c=C[k];d.inputs['Color'].default_value=(*c,1);cc=tuple(min(1,x**.62*1.05) for x in c);tr.inputs['Color'].default_value=(*cc,1)
    mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=.40;l.new(d.outputs[0],mx.inputs[1]);l.new(tr.outputs[0],mx.inputs[2]);m2=n.new('ShaderNodeMixShader');m2.inputs[0].default_value=.045;l.new(mx.outputs[0],m2.inputs[1]);l.new(gl.outputs[0],m2.inputs[2]);l.new(m2.outputs[0],out.inputs[0])
    t=n.new('ShaderNodeTexCoord');z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1.1;z.inputs['Detail'].default_value=5;b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.22;b.inputs['Distance'].default_value=.25;l.new(t.outputs['Object'],z.inputs['Vector']);l.new(z.outputs['Fac'],b.inputs['Height'])
    for q in(d,tr,gl):l.new(b.outputs['Normal'],q.inputs['Normal'])
    me.materials.append(m)
for p,i in zip(me.polygons,mi):p.material_index=i;p.use_smooth=True
def mat(ad,c,met=0,pur=.6):
    m=D.materials.new(ad);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=met;p.inputs['Roughness'].default_value=pur;return m
hal=mat('halat',(.12,.10,.085),0,.8);cel=mat('celik',(.5,.5,.5),1,.3);der=mat('deri',(.05,.022,.012),0,.5);has=mat('hasir',(.32,.17,.07),0,.7)
n=has.node_tree.nodes;l=has.node_tree.links;t=n.new('ShaderNodeTexCoord');w=n.new('ShaderNodeTexBrick');w.inputs['Scale'].default_value=5.2;w.inputs['Color1'].default_value=(.44,.25,.10,1);w.inputs['Color2'].default_value=(.30,.155,.06,1);w.inputs['Mortar'].default_value=(.045,.02,.009,1);w.inputs['Mortar Size'].default_value=.018;w.inputs['Brick Width'].default_value=.36;w.inputs['Row Height'].default_value=.16
sp=n.new('ShaderNodeSeparateXYZ');co=n.new('ShaderNodeCombineXYZ');ma=n.new('ShaderNodeMath');ma.operation='ADD';l.new(t.outputs['Object'],sp.inputs[0]);l.new(sp.outputs['X'],ma.inputs[0]);l.new(sp.outputs['Y'],ma.inputs[1]);l.new(ma.outputs[0],co.inputs['X']);l.new(sp.outputs['Z'],co.inputs['Y']);l.new(co.outputs[0],w.inputs['Vector']);l.new(w.outputs['Color'],n['Principled BSDF'].inputs['Base Color']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.6;b.inputs['Distance'].default_value=.03;l.new(w.outputs['Fac'],b.inputs['Height']);b.invert=True;l.new(b.outputs['Normal'],n['Principled BSDF'].inputs['Normal'])
def cub(a,b,r,m):
    a=Vector(a);b=Vector(b);d=b-a;bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=r,depth=d.length,location=(a+b)/2,rotation=d.to_track_quat('Z','Y').to_euler());bpy.context.object.data.materials.append(m)
def kut(x0,x1,y0,y1,z0,z1,m,pah=.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=pah;b.segments=3
SX,SY,SU,SA=1.35,.85,-2.55,-3.75 # sepet yarı en, boy, üst, alt
for s in(-1,1):kut(s*SX-.05,s*SX+.05,-SY,SY,SA,SU,has);kut(-SX,SX,s*SY-.05,s*SY+.05,SA,SU,has)
kut(-SX,SX,-SY,SY,SA-.03,SA+.05,der);
for s in(-1,1):kut(s*SX-.10,s*SX+.10,-SY-.1,SY+.1,SU-.05,SU+.12,der,.07);kut(-SX-.1,SX+.1,s*SY-.10,s*SY+.10,SU-.05,SU+.12,der,.07)
for i,(x,y,c) in enumerate([(-1.05,-.45,(.30,.03,.03)),(-.62,-.5,(.03,.05,.12)),(-.18,-.48,(.62,.42,.10)),(.28,-.5,(.05,.12,.10)),(.70,-.46,(.55,.52,.46)),(1.08,-.42,(.05,.04,.05)),(-.4,.4,(.2,.2,.24)),(.5,.4,(.32,.10,.04))]): # yolcular (üst gövde + baş)
    mc=mat('mont%d'%i,c,0,.8);tn=mat('ten%d'%i,(.42,.25,.17),0,.6);sc=mat('sac%d'%i,[(.02,.012,.008),(.09,.045,.02),(.25,.15,.06)][i%3],0,.7);h=SU+.42+.07*((i*37)%5)/4
    for r,z,m,e in((.27,h-.18,mc,(1,.62,1.25)),(.105,h+.27,tn,(.9,1,1.18)),(.115,h+.31,sc,(.96,1,1.02))):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=r,location=(x,y+(.035 if m==sc else 0),z));q=bpy.context.object;q.scale=e;q.data.materials.append(m);bpy.ops.object.shade_smooth()
KZ=-.62 # ocak çerçevesi
for x in(-1,1):
    for y in(-1,1):cub((x*SX,y*SY,SU),(x*.62,y*.42,KZ),.035,cel)
for x in(-1,1):cub((x*.62,-.42,KZ),(x*.62,.42,KZ),.04,cel);cub((-.62,x*.42,KZ),(.62,x*.42,KZ),.04,cel)
for x in(-.28,.28):bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.17,depth=.34,location=(x,0,KZ+.2));bpy.context.object.data.materials.append(cel)
for i in range(16):
    a=2*math.pi*(i+.5)/16;x,y=math.cos(a),math.sin(a);cub((1.56*x,1.56*y,.02),(.62*(1 if x>0 else -1),.42*(1 if y>0 else -1),KZ),.012,hal)
# ışık katmanları
w=D.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background']
def gun(yon,guc,c,aci):
    a=D.lights.new('g','SUN');a.energy=guc;a.color=c;a.angle=math.radians(aci);o=D.objects.new('g',a);S.collection.objects.link(o);o.rotation_euler=(-Vector(yon)).to_track_quat('-Z','Y').to_euler()
if ISIK=='safak':
    bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=.62
    n=w.node_tree.nodes;l=w.node_tree.links;t=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[0].color=(.20,.17,.16,1);r.color_ramp.elements[1].position=.8;r.color_ramp.elements[1].color=(.95,1.0,1.1,1);mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;l.new(t.outputs['Generated'],sp.inputs[0]);l.new(sp.outputs['Z'],mr.inputs['Value']);l.new(mr.outputs[0],r.inputs[0]);l.new(r.outputs[0],bg.inputs[0])
elif ISIK=='gunes':
    bg.inputs[1].default_value=0;gun((.86,-.30,.26),4.2,(1,.93,.82),1.5)
else:
    bg.inputs[1].default_value=0
    for z,g in((.3,900),(1.6,1500),(3.0,900)):
        a=D.lights.new('a','POINT');a.energy=g;a.color=(1,.62,.28);a.shadow_soft_size=.35;o=D.objects.new('a',a);S.collection.objects.link(o);o.location=(0,0,z)
    a=D.lights.new('a','POINT');a.energy=90;a.color=(1,.62,.28);a.shadow_soft_size=.2;o=D.objects.new('a',a);S.collection.objects.link(o);o.location=(0,0,KZ+.75)
c=D.cameras.new('c');c.lens=85;c.sensor_width=36;c.sensor_fit='VERTICAL';c.sensor_height=36;o=D.objects.new('c',c);S.collection.objects.link(o)
UZ=60;o.location=(0,-UZ,1.5);H=(Vector((0,0,7.55))-o.location);o.rotation_euler=H.to_track_quat('-Z','Y').to_euler();S.camera=o
S.render.engine='CYCLES';S.cycles.samples=N;S.cycles.use_denoising=True;S.cycles.max_bounces=8;S.cycles.transmission_bounces=6;S.render.film_transparent=True;S.render.resolution_x,S.render.resolution_y=int(PX*.74),PX
S.view_settings.view_transform='Standard';S.view_settings.exposure=0;S.render.filepath=CIK;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.image_settings.color_depth='16';bpy.ops.render.render(write_still=True)
