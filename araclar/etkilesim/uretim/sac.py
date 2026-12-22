import bpy,numpy as np,sys,math
out=sys.argv[1]; W,H=1200,800
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=int(sys.argv[2]);S.cycles.use_denoising=False
S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
try:S.cycles.use_denoising=True
except:pass
rng=np.random.default_rng(3)
# saç derisi: hafif bombeli, birim=cm
R=14.0
def z(x,y):return np.sqrt(np.maximum(0,R*R-x*x*.6-y*y))-R
n=80;xs=np.linspace(-11,11,n);ys=np.linspace(-9,9,n)
v=[(x,y,float(z(x,y))) for y in ys for x in xs];f=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]
m=bpy.data.meshes.new('d');m.from_pydata(v,[],f);m.shade_smooth();o=bpy.data.objects.new('d',m);S.collection.objects.link(o)
mt=bpy.data.materials.new('deri');mt.use_nodes=True;nt=mt.node_tree;b=nt.nodes['Principled BSDF']
b.inputs['Base Color'].default_value=(.42,.235,.165,1);b.inputs['Roughness'].default_value=.55;b.inputs['Subsurface Weight'].default_value=.25;b.inputs['Subsurface Radius'].default_value=(.12,.05,.03)
nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=9;bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.05
nt.links.new(nz.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal']);m.materials.append(mt)
# kıllar
N=78000;K=8
x=rng.uniform(-10.5,10.5,N);y=rng.uniform(-8,8,N)
def nois(x,y,s,k):
  r=np.random.default_rng(k);t=0
  for i in range(6):
    a,b_,c=r.uniform(-1,1,3);t=t+np.sin(x*a*s+y*b_*s+c*9)
  return t/3
ang=-math.pi/2+.35*np.sin(x*.18+.4)+.28*nois(x,y,.55,1)+rng.normal(0,.13,N)
lift=np.clip(.62+.12*nois(x,y,.9,2)+rng.normal(0,.09,N),.25,1.2) # dikliği
cl=.35*nois(x,y,2.6,5)
L0=rng.uniform(.82,1.12,N)
def kil(boy):
  P=np.zeros((N,K,3));P[:,0]=np.c_[x,y,z(x,y)-.02];h=boy*L0/(K-1);a=ang.copy();e=lift.copy()+np.interp(boy,[.1,.6,1.3,2.5],[.75,.62,.4,0])
  e=np.clip(e,0,1.35)
  for k in range(1,K):
    s=k/(K-1);ek=np.maximum(.03,e*(1-.85*s*min(1,boy/2)));ak=a+cl*s*min(1.2,boy/2)
    P[:,k]=P[:,k-1]+np.c_[np.cos(ak)*np.cos(ek),np.sin(ak)*np.cos(ek),np.sin(ek)]*h[:,None]
  return P
hm=bpy.data.materials.new('sac');hm.use_nodes=True;nt=hm.node_tree;nt.nodes.remove(nt.nodes['Principled BSDF'])
hb=nt.nodes.new('ShaderNodeBsdfHairPrincipled');hb.parametrization='MELANIN';hb.inputs['Melanin'].default_value=.93;hb.inputs['Melanin Redness'].default_value=.35;hb.inputs['Roughness'].default_value=.28;hb.inputs['Radial Roughness'].default_value=.35
hb.inputs['Random Color'].default_value=.25;nt.links.new(hb.outputs[0],nt.nodes['Material Output'].inputs[0])
def isik(loc,e,sz,c):
  l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz;l.color=c;q=bpy.data.objects.new('l',l);q.location=loc;S.collection.objects.link(q)
  import mathutils;q.rotation_euler=(mathutils.Vector((0,0,0))-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
isik((-14,15,18),15000,7,(1,.93,.82));isik((17,3,12),4200,9,(.75,.85,1));isik((2,-16,16),1800,12,(1,.9,.8))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.045,.04,1)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=15;co=bpy.data.objects.new('c',c);co.location=(0,-4,30);co.rotation_euler=(math.atan2(4,30),0,0);S.collection.objects.link(co);S.camera=co
boy={'0':.09,'1':.3,'2':.6,'3':.95,'4':1.3,'u':3.6}
for ad in sys.argv[3].split(','):
  P=kil(boy[ad]);h=bpy.data.hair_curves.new('h');h.add_curves([K]*N)
  h.attributes['position'].data.foreach_set('vector',P.reshape(-1).astype(np.float32))
  r=h.attributes.new('radius','FLOAT','POINT');t=np.tile(np.linspace(1,.45 if boy[ad]>1 else .8,K),N)*.0072;r.data.foreach_set('value',t.astype(np.float32))
  h.materials.append(hm);ho=bpy.data.objects.new('h',h);S.collection.objects.link(ho)
  S.render.filepath=f'{out}/sac-{ad}.png';bpy.ops.render.render(write_still=True);bpy.data.objects.remove(ho);print('bitti',ad,flush=True)
