# asansör düğmesi (sönük / yanık) ve düğme levhası: bpyenv/bin/python asansor_dugme.py klasor
import bpy,sys,math
K=sys.argv[1]
for ad in('dugme-0','dugme-1','levha'):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;D=bpy.data
    def mat(n0,renk,met,pur,em=None,firca=False):
        m=D.materials.new(n0);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n['Principled BSDF'];p.inputs['Base Color'].default_value=(*renk,1);p.inputs['Metallic'].default_value=met;p.inputs['Roughness'].default_value=pur
        if em:p.inputs['Emission Color'].default_value=(*em[0],1);p.inputs['Emission Strength'].default_value=em[1]
        if firca:
            t=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(90,.6,1);z=n.new('ShaderNodeTexNoise');z.inputs['Detail'].default_value=4;l.new(t.outputs['Object'],mp.inputs['Vector']);l.new(mp.outputs['Vector'],z.inputs['Vector']);r=n.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=pur-.12;r.inputs['To Max'].default_value=pur+.16;l.new(z.outputs['Fac'],r.inputs['Value']);l.new(r.outputs['Result'],p.inputs['Roughness']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.12;b.inputs['Distance'].default_value=.01;l.new(z.outputs['Fac'],b.inputs['Height']);l.new(b.outputs['Normal'],p.inputs['Normal'])
        return m
    def isik(yer,boy,g,renk=(1,.93,.85)):
        L=D.lights.new('a','AREA');L.size=boy;L.energy=g;L.color=renk;o=D.objects.new('a',L);o.location=yer;S.collection.objects.link(o)
        from mathutils import Vector
        o.rotation_euler=(-Vector(yer)).to_track_quat('-Z','Y').to_euler()
    if ad=='levha':
        bpy.ops.mesh.primitive_plane_add(size=6);bpy.context.object.data.materials.append(mat('l',(.30,.20,.12),1,.36,firca=True))
    else:
        def sil(r,h,z,m,p):
            bpy.ops.mesh.primitive_cylinder_add(vertices=160,radius=r,depth=h,location=(0,0,z));o=bpy.context.object;o.data.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=p;b.segments=6;b.limit_method='ANGLE';bpy.ops.object.shade_auto_smooth()
        yan=ad[-1]=='1'
        sil(.96,.12,.06,mat('y',(.52,.40,.28),1,.22),.05);sil(.80,.10,.09,mat('h',(1,.86,.62) if yan else (.10,.085,.07),0,.3,((1,.72,.34),7) if yan else None),.02);sil(.70,.2,.13,mat('g',(.055,.045,.04),0,.24),.06)
    isik((-2.4,2.6,4),2.2,150);isik((2.8,-1.2,3.2),1.2,30);w=D.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.085,.07,1)
    c=D.cameras.new('k');k=D.objects.new('k',c);S.collection.objects.link(k);S.camera=k;k.location=(0,0,6);c.type='ORTHO';c.ortho_scale=2 if ad!='levha' else 3.2
    S.render.engine='CYCLES';S.cycles.samples=160;S.cycles.use_denoising=True;S.render.film_transparent=ad!='levha';S.render.resolution_x=S.render.resolution_y=240 if ad!='levha' else 640;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.filepath=K+'/'+ad+'.png';S.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
