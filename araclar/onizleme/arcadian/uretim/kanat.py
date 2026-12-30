# kapı kanadı (sol): siyah lake, altın işleme, pirinç kol
K='/tmp/ey/arc/';import sys
kod=open(K+'plan.py').read().split('def yuvarlak(')[0].replace("yon,ISIK,ORN,EN=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]),int(sys.argv[4])","ISIK=['x']")
exec(kod)
import numpy as np,os
LAK=mat('lak',(.010,.0065,.006),0,.24,kaplama=.6);ALT=mat('altin2',(.83,.53,.20),1,.24);IC=mat('ic',(.020,.006,.006),0,.42,kadife=.2)
W,H=1.0,2.25
# kanat: x-y düzleminde yatık, z yukarı = kameraya
kutu(W,H,-.05,0,LAK,(0,0),pah=.006)
def cer(x0,x1,y0,y1,k=.010,z=.004):
    kutu(x1-x0+k,k,0,z,ALT,((x0+x1)/2,y0),pah=.002);kutu(x1-x0+k,k,0,z,ALT,((x0+x1)/2,y1),pah=.002);kutu(k,y1-y0,0,z,ALT,(x0,(y0+y1)/2),pah=.002);kutu(k,y1-y0,0,z,ALT,(x1,(y0+y1)/2),pah=.002)
cer(-.43,.43,-1.055,1.055,.012,.007);cer(-.395,.395,-1.02,1.02,.004,.003)
def cizgi(a,b,k=.0055,z=.005):
    a,b=Vector((*a,0)),Vector((*b,0));d=b-a;o=kutu(d.length,k,0,z,ALT,tuple(((a+b)/2)[:2]),math.atan2(d.y,d.x),pah=.0015)
# sağ kenardan (iki kanadın birleştiği yer) açılan yelpaze: güneş ışınları
mx,my=.395,.18
for i in range(17):
    t=math.pi/2+math.pi*i/16;c,s=math.cos(t),math.sin(t);R=9
    for sinir in((-.395-mx)/c if c<-1e-6 else 9,((1.02-my)/s if s>1e-6 else 9),((-1.02-my)/s if s<-1e-6 else 9)):R=min(R,sinir)
    r0=.30 if i%2==0 else .42;R=min(R,.80 if i%2==0 else .66) if False else R
    if i in(0,16):continue
    cizgi((mx+c*r0,my+s*r0),(mx+c*R,my+s*R),.0065 if i%2==0 else .0035)
for r,k in((.30,.006),(.27,.003),(.42,.003)):
    halka(r,k,.002,ALT,(mx,my))
# kol
bpy.ops.mesh.primitive_cylinder_add(radius=.016,depth=.86,location=(.345,-.10,.075),rotation=(math.pi/2,0,0),vertices=40);o=bpy.context.object;o.data.materials.append(ALT);bpy.ops.object.shade_smooth()
for y in(-.44,.24):
    bpy.ops.mesh.primitive_cylinder_add(radius=.011,depth=.075,location=(.345,y,.037),vertices=30);bpy.context.object.data.materials.append(ALT);bpy.ops.object.shade_smooth()
# yelpaze halkalarının sağdan taşan kısmını kes: kamera sınırı
isik('AREA',(-.5,1.9,1.5),34,(1,.74,.46),.5,hedef=(0,.2,0));isik('AREA',(1.6,-.2,1.6),9,(1,.62,.34),.9,hedef=(0,-.4,0));isik('AREA',(-1.8,-1.4,1.8),6,(.65,.75,1),1.2,hedef=(0,0,0));isik('AREA',(.1,.2,3.2),5,(1,.8,.6),2.2,hedef=(0,0,0))
[setattr(o,'visible_glossy',False) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='AREA' and o.data.size>1]
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=.02
c=bpy.data.cameras.new('k');k=bpy.data.objects.new('k',c);C.objects.link(k);S.camera=k;k.location=(0,0,9);c.type='ORTHO';c.ortho_scale=H
S.render.resolution_x=480;S.render.resolution_y=1080;S.render.engine='CYCLES';Q=S.cycles;Q.device='CPU';Q.samples=32;Q.use_denoising=True;Q.denoiser='OPENIMAGEDENOISE'
S.view_settings.view_transform='Standard';S.render.image_settings.file_format='OPEN_EXR';S.render.filepath=K+'is/kanat.exr';bpy.ops.render.render(write_still=True)
i=bpy.data.images.load(S.render.filepath);a=np.empty(len(i.pixels),'f4');i.pixels.foreach_get(a);np.save(K+'is/kanat.npy',a.reshape(i.size[1],i.size[0],4)[::-1,:,:3].astype('f2'));os.remove(S.render.filepath);print('BITTI')
