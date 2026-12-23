# Bant Suşi: tabaklar (üstten ve yandan) ile bant dilimi. /tmp/ey/bpyenv/bin/python susi_tabak.py <çıktı klasörü> [ornekleme] [ad…]
import bpy,math,sys,os
C=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 64;SEC=sys.argv[3:]
R={'beyaz':(.80,.78,.73),'yesil':(.30,.46,.055),'mavi':(.022,.13,.42),'sari':(.86,.44,.02),'mercan':(.74,.062,.022)}
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=N;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.render.threads_mode='FIXED';s.render.threads=3
s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
def mal(ad):
    m=bpy.data.materials.new(ad);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def tabakmal(ad,c):
    m,n,l,b=mal(ad);t=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');l.new(t.outputs['Object'],sp.inputs[0])
    cb=n.new('ShaderNodeCombineXYZ');l.new(sp.outputs[0],cb.inputs[0]);l.new(sp.outputs[1],cb.inputs[1]);u=n.new('ShaderNodeVectorMath');u.operation='LENGTH';l.new(cb.outputs[0],u.inputs[0])
    nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=3.2;nz.inputs['Detail'].default_value=4;l.new(t.outputs['Object'],nz.inputs['Vector'])
    ad_=n.new('ShaderNodeMath');ad_.operation='MULTIPLY_ADD';l.new(nz.outputs['Fac'],ad_.inputs[0]);ad_.inputs[1].default_value=.035;l.new(u.outputs['Value'],ad_.inputs[2])
    r=n.new('ShaderNodeValToRGB');l.new(ad_.outputs[0],r.inputs[0]);e=r.color_ramp.elements;krem=(.80,.765,.70,1);k=c+(1,)
    e[0].position=0;e[0].color=krem;e[1].position=1;e[1].color=k
    for p,q in ((.690,krem),(.700,k),(.712,k),(.722,krem),(.752,krem),(.764,k)):
        x=e.new(p);x.color=q
    be=n.new('ShaderNodeTexNoise');be.inputs['Scale'].default_value=46;l.new(t.outputs['Object'],be.inputs['Vector']);br=n.new('ShaderNodeValToRGB');l.new(be.outputs['Fac'],br.inputs[0]);br.color_ramp.elements[0].position=.70;br.color_ramp.elements[1].position=.76;br.color_ramp.elements[0].color=(0,0,0,1);br.color_ramp.elements[1].color=(.55,.55,.55,1)
    mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(br.outputs[0],mx.inputs[0]);l.new(r.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.23,.15,.09,1);l.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.2;b.inputs['Coat Weight'].default_value=.6;b.inputs['Coat Roughness'].default_value=.08
    bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.05;l.new(nz.outputs['Fac'],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal']);return m
def donel(ad,pr,m,seg=160):
    v=[];f=[]
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in pr:v.append((r*math.cos(a),r*math.sin(a),z))
    k=len(pr)
    for i in range(seg):
        for j in range(k-1):f.append((i*k+j,((i+1)%seg)*k+j,((i+1)%seg)*k+j+1,i*k+j+1))
    me=bpy.data.meshes.new(ad);me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new(ad,me);s.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    return o
# tabak yarıçapı 1, yükseklik .2 (ayak halkalı)
PR=[(0.0001,.075),(.30,.075),(.52,.078),(.64,.092),(.74,.122),(.86,.165),(.95,.196),(.985,.203),(1.0,.198),(.998,.186),(.96,.166),(.86,.128),(.74,.088),(.64,.058),(.56,.044),(.52,.036),(.51,.004),(.46,0),(.45,.03),(.2,.04),(.0001,.04)]
T=donel('tabak',PR,tabakmal('beyaz',R['beyaz']));sm=T.modifiers.new('s','SUBSURF');sm.levels=2;sm.render_levels=2
def isik(ad,yer,boy,g,c=(1,1,1)):
    d=bpy.data.lights.new(ad,'AREA');d.size=boy;d.energy=g;d.color=c;o=bpy.data.objects.new(ad,d);s.collection.objects.link(o);o.location=yer
    k=o.constraints.new('TRACK_TO');k.target=T;k.track_axis='TRACK_NEGATIVE_Z';k.up_axis='UP_Y';return o
isik('ana',(-4.2,4.6,6.5),2.2,520,(1,.96,.9));isik('dolgu',(5,-3,6),6,210,(.9,.95,1))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.42
cd=bpy.data.cameras.new('k');cam=bpy.data.objects.new('k',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO'
def cek(ad,W,H,o):
    s.render.resolution_x=W;s.render.resolution_y=H;cd.ortho_scale=o;s.render.filepath=os.path.join(C,ad+'.png');bpy.ops.render.render(write_still=True)
for k,c in R.items():
    if SEC and k not in SEC:continue
    T.data.materials[0]=tabakmal(k,c)
    cam.location=(0,0,8);cam.rotation_euler=(0,0,0);cek('u-'+k,560,560,2.06)
    a=math.radians(80);cam.location=(0,-8*math.sin(a),8*math.cos(a)+.1);cam.rotation_euler=(a,0,0);cek('y-'+k,560,200,2.06)
if not SEC or 'dilim' in SEC:
    T.hide_render=True
    # hilal dilim: +x yönünde ilerler; yarıçap 1.0 daire eksi arkadaki daire
    pts=[];n=60;W=1.0;r=1.06
    for i in range(n+1):
        a=-math.asin(W/r)+2*math.asin(W/r)*i/n;pts.append((r*math.cos(a),r*math.sin(a)))
    on=pts;adim=.56;ar=[(x-adim-.36,y) for x,y in reversed(pts)]
    me=bpy.data.meshes.new('d');v=[(x,y,0) for x,y in on+ar];K=len(on);f=[(i,i+1,2*K-2-i,2*K-1-i) for i in range(K-1)];me.from_pydata(v,[],f);o=bpy.data.objects.new('d',me);s.collection.objects.link(o)
    so=o.modifiers.new('k','SOLIDIFY');so.thickness=.05;be=o.modifiers.new('b','BEVEL');be.width=.018;be.segments=3
    for ad,re,me_,ro in (('celik',(.52,.53,.54),1,.34),('koyu',(.045,.058,.055),0,.46)):
        m,nn,l,b=mal(ad);b.inputs['Base Color'].default_value=re+(1,);b.inputs['Metallic'].default_value=me_;b.inputs['Roughness'].default_value=ro
        t=nn.new('ShaderNodeTexCoord');mp=nn.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(90,1.2,1);l.new(t.outputs['Object'],mp.inputs[0]);z=nn.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=3;z.inputs['Detail'].default_value=5;l.new(mp.outputs[0],z.inputs['Vector']);bu=nn.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.09 if me_ else .05;l.new(z.outputs['Fac'],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal'])
        o.data.materials.clear();o.data.materials.append(m);cam.location=(.35,0,8);cam.rotation_euler=(0,0,0);cek('d-'+ad,420,560,2.08)
