# asansör örneğinin kabini: bpyenv/bin/python asansor_kabin.py d|m kapali|acik cikti.png [örnek sayısı] [bronz|celik|siyah]
import bpy,sys,math,json
B,DUR,CIK=sys.argv[1:4];N=int(sys.argv[4]) if len(sys.argv)>4 else 96;REN=sys.argv[5] if len(sys.argv)>5 else 'bronz'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data
GEN=1.5;KY=2.1 # kapı açıklığı
W=2.5;TAV=2.72 if B=='d' else 3.75;DER=2.6
C={'bronz':(.50,.335,.20),'celik':(.56,.57,.58),'siyah':(.055,.056,.062)}[REN]
def mat(ad,renk,met=0,pur=.5,firca=0,**k):
    m=D.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n['Principled BSDF'];p.inputs['Base Color'].default_value=(*renk,1);p.inputs['Metallic'].default_value=met;p.inputs['Roughness'].default_value=pur
    if firca:
        t=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(420,420,2.2) if firca==1 else (3,420,420);z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1;z.inputs['Detail'].default_value=3
        l.new(t.outputs['Object'],mp.inputs['Vector']);l.new(mp.outputs['Vector'],z.inputs['Vector'])
        r=n.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=pur-.09;r.inputs['To Max'].default_value=pur+.13;l.new(z.outputs['Fac'],r.inputs['Value']);l.new(r.outputs['Result'],p.inputs['Roughness'])
        b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.055;b.inputs['Distance'].default_value=.002;l.new(z.outputs['Fac'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal'])
        p.inputs['Anisotropic'].default_value=.75
    for a,v in k.items():p.inputs[a.replace('_',' ')].default_value=v
    return m
met=mat('metal',C,1,.27,1);metk=mat('kapi',tuple(c*.96 for c in C),1,.25,1);kr=mat('krom',(.75,.7,.64),1,.12)
pan=mat('panel',(.036,.022,.015),0,.30);esik=mat('esik',(.42,.40,.38),1,.32,2);cam=mat('cam',(.004,.004,.005),0,.06)
zem=mat('zemin',(.05,.045,.042),0,.16);n=zem.node_tree.nodes;l=zem.node_tree.links;v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=46;r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.105,.088,.074,1);r.color_ramp.elements[1].color=(.022,.018,.016,1);r.color_ramp.elements[1].position=.42;t=n.new('ShaderNodeTexCoord');l.new(t.outputs['Object'],v.inputs['Vector']);l.new(v.outputs['Color'],r.inputs['Fac']);l.new(r.outputs['Color'],n['Principled BSDF'].inputs['Base Color'])
def kut(x0,x1,y0,y1,z0,z1,m,pah=.004):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(m)
    if pah:b=o.modifiers.new('b','BEVEL');b.width=pah;b.segments=3
    return o
g=GEN/2;h=W/2
kut(-h,-g,0,.05,0,TAV,met);kut(g,h,0,.05,0,TAV,met);kut(-g,g,0,.05,KY,TAV,met) # ön cephe
kut(-h-.05,-h,-DER,.0,0,TAV,pan,0);kut(h,h+.05,-DER,.0,0,TAV,pan,0);kut(-h,h,-DER-.05,-DER,0,TAV,pan,0)
for s in(-1,1): # yan panolar: dikey derzler, küpeşte
    for i in range(4):
        y1=-.02-i*.645;kut(*(sorted((s*h,s*(h-.022)))),y1-.625,y1,.14,TAV-.1,pan,.006)
    kut(*(sorted((s*h,s*(h-.03)))),-DER,0,0,.12,met)
    bpy.ops.mesh.primitive_cylinder_add(radius=.019,depth=DER-.3,location=(s*(h-.085),-DER/2,.92),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(kr);bpy.ops.object.shade_smooth()
    for y in(-.3,-1.3,-2.3):bpy.ops.mesh.primitive_cylinder_add(radius=.009,depth=.07,location=(s*(h-.05),y,.92),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(kr)
kut(-h,h,-DER,0,-.05,0,zem,0);kut(-h,h,-DER,0,TAV,TAV+.05,mat('tavan',(.6,.57,.53),0,.5),0)
kut(-g,g,.0,.16,-.03,.004,esik,.002) # eşik
for y in(.055,.105):kut(-g,g,y-.006,y+.006,.002,.006,cam,0)
kut(-.17,.17,-.006,.004,KY+.12,KY+.30,cam,.003) # gösterge camı
if DUR=='kapali':kut(-g-.05,-.0012,.07,.10,.006,KY+.03,metk,.002);kut(.0012,g+.05,.07,.10,.006,KY+.03,metk,.002)
kut(-g-.02,-g,.05,.2,0,KY,met,0);kut(g,g+.02,.05,.2,0,KY,met,0);kut(-g,g,.05,.2,KY,KY+.02,met,0)
def isik(ad,yer,rot,en,boy,guc,renk,gor=False):
    L=D.lights.new(ad,'AREA');L.shape='RECTANGLE';L.size=en;L.size_y=boy;L.energy=guc;L.color=renk;o=D.objects.new(ad,L);o.location=yer;o.rotation_euler=rot;S.collection.objects.link(o);o.visible_camera=gor;return o
isik('t1',(-h*.5,-1.25,TAV-.012),(0,0,0),.10,2.1,21,(1,.90,.78),True);isik('t2',(h*.5,-1.25,TAV-.012),(0,0,0),.10,2.1,21,(1,.90,.78),True)
isik('arka',(0,-DER+.1,1.15),(math.radians(90),0,0),1.9,2.1,15,(1,.93,.86))
if DUR=='acik':isik('dis',(0,.9,1.25),(math.radians(-90),0,0),GEN,2.0,20,(1,.97,.93))
w=D.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.018,.016,1)
c=D.cameras.new('k');k=D.objects.new('k',c);S.collection.objects.link(k);S.camera=k
PX,PY=(1920,1080) if B=='d' else (1240,1640)
UZ=2.35;k.location=(0,-UZ,1.42);k.rotation_euler=(math.pi/2,0,0)
GOR=5.0 if B=='d' else 3.39 # ön düzlemde görülen genişlik (m)
c.sensor_width=36;c.sensor_fit='HORIZONTAL';c.lens=36*UZ/GOR
c.shift_x=-.115 if B=='d' else 0 # açıklık sağa kaysın
alt=.962 if B=='d' else .793 # açıklığın alt kenarı resimde nerede dursun
c.shift_y=(alt-.5)*PY/PX-1.42/GOR
S.render.engine='CYCLES';S.cycles.samples=N;S.cycles.use_denoising=True;S.cycles.device='CPU';S.cycles.max_bounces=8;S.render.resolution_x=PX;S.render.resolution_y=PY;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.55
# kapı düzleminde (y=.07) görünen dikdörtgen, yüzde olarak
def iz(x,y,z):
    q=GOR*(y+UZ)/UZ;return((x)/q+.5-c.shift_x,.5-((z-1.42)/q*PX-c.shift_y*PX)/PY)
a=iz(-g,.0,KY);b_=iz(g,.0,0.0);e=iz(-g,.07,KY);f=iz(g,.07,.006);d=iz(-.17,-.006,KY+.30);d2=iz(.17,-.006,KY+.12)
print('ORAN',json.dumps({'ac':[a,b_],'kapi':[e,f],'gos':[d,d2],'sag':[iz(g,0,KY),iz(h,0,0)]}))
S.render.filepath=CIK;S.render.image_settings.file_format='PNG'
import os
if N>1:bpy.ops.render.render(write_still=True)
