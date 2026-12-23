"""Müzik okulu: gerçek ölçülü piyano klavyesi (C3-C7, 29 beyaz tuş), dik kameradan, 5 geçiş.
Geçiş 0: hiçbir tuş basılı değil; 1-3: beyaz tuşlar üçer atlayarak basılı; 4: siyah tuşların tümü basılı.
Çalıştırma: /tmp/ey/bpyenv/bin/python muzik-okulu.py <çıktı klasörü> <genişlik> <örnek> [geçişler]"""
import bpy,sys,math,json
from mathutils import Vector
OUT,W,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);G=[int(c) for c in (sys.argv[4] if len(sys.argv)>4 else '01234')]
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;R=S.render;R.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=SP;C.use_adaptive_sampling=True;C.adaptive_threshold=.015;C.use_denoising=True;C.max_bounces=8;C.sample_clamp_indirect=5;C.caustics_reflective=C.caustics_refractive=False
R.threads_mode='FIXED';R.threads=4;S.view_settings.view_transform='Standard';S.view_settings.look='None'
B=.0235;TH=math.radians(56)                       # beyaz tuş adımı, bakış eğimi
def mat(ad,renk,ro=.4,coat=0,cr=.03,sp=.5,sss=0):
    m=bpy.data.materials.new(ad);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=(*renk,1);I['Roughness'].default_value=ro;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=cr;I['Specular IOR Level'].default_value=sp
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.004,.003,.002);I['Subsurface Scale'].default_value=1
    return m
def srgb(h):return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in(1,3,5))
LAK=mat('lake',srgb('#FFBE0A'),.45,.75,.05,sp=.3);BE=mat('beyaz',srgb('#F4F0E6'),.28,.6,.06,sss=.15);SI=mat('siyah',(.006,.006,.007),.42,.30,.22,sp=.35);KE=mat('kece',srgb('#C4161C'),.95,0,sp=.1);AH=mat('ahsap',srgb('#C79A5E'),.6);KA=mat('kara',(.004,.004,.004),.8)
def kutu(ad,x0,x1,y0,y1,z0,z1,m,bv=.0006,seg=3,ust=None):
    v=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
    if ust:                                       # siyah tuş: üst yüz daralır, önü eğimli
        dx,dy=ust;v=v[:4]+[(x0+dx,y0+dy,z1-.0012),(x1-dx,y0+dy,z1-.0012),(x0+dx,y1,z1),(x1-dx,y1,z1)]
    f=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]
    me=bpy.data.meshes.new(ad);me.from_pydata(v,[],f);o=bpy.data.objects.new(ad,me);S.collection.objects.link(o);me.materials.append(m)
    if bv:
        b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=seg;b.limit_method='NONE'
        for p in me.polygons:p.use_smooth=True
        w=o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
# tuşlar
BY,SY={},{};SIY={0:.905,1:2.095,3:3.87,4:5.0,5:6.13}
for k in range(-2,32):
    x=k*B;o=kutu(f'b{k}',x+.00055,x+B-.00055,0,.150,-.020,0,BE,.0011,4);BY[k]=o
    a=kutu(f'a{k}',x+.0009,x+B-.0009,.0022,.150,-.034,-.0026,AH,.0004,2);a.parent=o
for o7 in range(-1,5):
    for i,p in SIY.items():
        k=o7*7+i
        if not -2<=k<=31:continue
        c=(o7*7+p)*B;SY[k]=kutu(f's{k}',c-.0057,c+.0057,.052,.150,-.006,.0118,SI,.0013,4,ust=(.0010,.0062))
for o in list(BY.values())+list(SY.values()):     # dönme ekseni arkada
    for v in o.data.vertices:v.co.y-=.235
    o.location.y=.235
    for ch in o.children:
        for v in ch.data.vertices:v.co.y-=.235
kutu('kece',-.2,.95,.1475,.1545,-.004,.0045,KE,.0016,3)
# tuş kapağı: dik, hafif geriye yatık; altı yuvarlak
kp=kutu('kapak',-.2,.95,0,.02,0,.46,LAK,.003,6);kp.location=(0,.1535,.0035);kp.rotation_euler=(math.radians(-7),0,0)
kutu('on',-.2,.95,-.030,-.0035,-.06,-.0075,LAK,.004,6)
kutu('ic',-.2,.95,-.0035,.152,-.05,-.036,KA,0);kutu('ark',-.2,.95,.1503,.18,-.06,-.0032,KA,0)
# ışık: sol arkadan pencere güneşi (çıtaların gölgesi düşer) + yumuşak gökyüzü dolgusu
def alan(ad,yer,hedef,w,h,guc,renk=(1,1,1)):
    l=bpy.data.lights.new(ad,'AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=guc;l.color=renk;o=bpy.data.objects.new(ad,l);S.collection.objects.link(o);o.location=yer;o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler();return o
X=14.5*B
su=bpy.data.lights.new('gunes','SUN');su.energy=2.85;su.angle=math.radians(1.6);su.color=(1,.93,.80);so=bpy.data.objects.new('gunes',su);S.collection.objects.link(so)
gy=Vector((.62,.34,-.74)).normalized();so.rotation_euler=gy.to_track_quat('-Z','Y').to_euler()
# pencere: güneşe dik düzlemde dört cam bırakan çıtalar
e1=gy.cross(Vector((0,0,1))).normalized();e2=e1.cross(gy).normalized();mr=Vector((X+.02,.06,0))-gy*.9
def cita(u0,u1,v0,v1):
    me=bpy.data.meshes.new('c');me.from_pydata([mr+e1*u+e2*v for u,v in((u0,v0),(u1,v0),(u1,v1),(u0,v1))],[],[(0,1,2,3)]);o=bpy.data.objects.new('c',me);S.collection.objects.link(o);me.materials.append(KA);o.visible_glossy=False;o.visible_camera=False
for u0,u1,v0,v1 in((-2,-.46,-2,2),(.52,2,-2,2),(-.47,.53,.68,2),(-.47,.53,-2,-.40),(-.105,-.091,-.41,.69),(.20,.214,-.41,.69),(-.47,.53,-.075,-.062),(-.47,.53,.29,.303)):cita(u0,u1,v0,v1)
alan('dolgu',(X-.9,-.7,1.1),(X,.08,0),1.1,.7,6.4,(.90,.95,1))
alan('ust',(X+.5,-.35,1.5),(X,.08,0),1.4,.5,3.6,(1,.97,.93))
w=bpy.data.worlds.new('d');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.92,.95,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.42
# kamera: dik izdüşüm, resim tam 29 beyaz tuş genişliğinde
EN=29*B;UST=.330;ALT=-.034                         # resmin düşey aralığı (izdüşüm metre)
H=round(W*(UST-ALT)/EN);R.resolution_x=W;R.resolution_y=H;R.use_border=R.use_crop_to_border=False
cd=bpy.data.cameras.new('k');cd.type='ORTHO';cd.ortho_scale=EN;cam=bpy.data.objects.new('k',cd);S.collection.objects.link(cam);S.camera=cam
yon=Vector((0,math.cos(TH),-math.sin(TH)));yuk=Vector((0,math.sin(TH),math.cos(TH)));cam.location=Vector((X,0,0))+yuk*((UST+ALT)/2)-yon*2;cam.rotation_euler=yon.to_track_quat('-Z','Y').to_euler()
iz=lambda y,z:(UST-(y*yuk.y+z*yuk.z))/(UST-ALT)
json.dump({'oran':W/H,'beyaz':[iz(.150,0),iz(0,-.016)],'siyah':[iz(.150,.0118),iz(.052,-.0)],'kapak':iz(.155,.004),'sx':SIY},open(OUT+'/olcu.json','w'));print(open(OUT+'/olcu.json').read())
bas=math.degrees(math.asin(.0098/.235))
for g in G:
    for k,o in BY.items():o.rotation_euler.x=math.radians(bas) if g in(1,2,3) and k%3==g-1 else 0
    for k,o in SY.items():o.rotation_euler.x=math.radians(2.3) if g==4 else 0
    if g:R.use_border=R.use_crop_to_border=True;R.border_min_x,R.border_max_x=0,1;R.border_min_y,R.border_max_y=0,(.205-ALT)/(UST-ALT)
    R.filepath=f'{OUT}/g{g}.png';R.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True);print('GECIS',g,flush=True)
