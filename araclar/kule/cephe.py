"""Daire seçici: cephenin düz görünüşü, bütün ışıklar açık / kapalı. python cephe.py cikti W ornek"""
import bpy,sys,math;sys.path.insert(0,'/tmp/ey/kule')
from mathutils import Vector
O,W,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);import kule
bpy.ops.wm.read_factory_settings(use_empty=True);kule.kur(hepsi=True)
S=bpy.context.scene;R=S.render;R.engine='CYCLES';C=S.cycles;C.samples=SP;C.use_adaptive_sampling=True;C.adaptive_threshold=.02;C.use_denoising=True;C.max_bounces=6;C.transparent_max_bounces=24;C.sample_clamp_indirect=4
R.threads_mode='FIXED';R.threads=4;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.35;R.film_transparent=True;R.image_settings.color_mode='RGBA';R.use_persistent_data=True
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.17,.21,.33,1);b.inputs[1].default_value=1.1
k=bpy.data.cameras.new('k');k.type='ORTHO';ko=bpy.data.objects.new('k',k);S.collection.objects.link(ko);S.camera=ko
# kat 1..28 = k -14..13 ; görünüş genişliği 42 m, taban ilk katın döşemesi
G=42.;Z0=-14*3.05-1.0;Z1=14*3.05+3.8;k.ortho_scale=max(G,Z1-Z0);R.resolution_x=W;R.resolution_y=round(W*(Z1-Z0)/G)
eg=math.radians(12);c=Vector((5.6,0,(Z0+Z1)/2));ko.location=c+Vector((0,-160*math.cos(eg),-160*math.sin(eg)));ko.rotation_euler=(c-ko.location).to_track_quat('-Z','Y').to_euler()
print('olcu',R.resolution_x,R.resolution_y,G,Z0,Z1)
for ad in('acik','kapali'):
    for o in bpy.data.objects:
        if 'isik' in o:o['isik']=(.62 if o['ton']<.5 else .5) if ad=='acik' else .012;o['ton']=.35;o.update_tag()
    if ad=='kapali':
        for o in bpy.data.objects:
            if o.type=='LIGHT':o.hide_render=True
        for m in bpy.data.materials:
            p=m.node_tree and m.node_tree.nodes.get('Principled BSDF')
            if p and not p.inputs['Emission Strength'].is_linked and p.inputs['Emission Strength'].default_value>1 and m.name!='led':p.inputs['Emission Strength'].default_value=.02
    R.filepath=f'{O}/{ad}.png';bpy.ops.render.render(write_still=True);print(ad,flush=True)
