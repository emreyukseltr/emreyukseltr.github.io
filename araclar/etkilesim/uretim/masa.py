import bpy,math,random,sys,mathutils
tur,isik,px,smp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);random.seed(5)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=smp;S.cycles.use_denoising=True;S.render.film_transparent=True;S.view_settings.view_transform='AgX'
S.cycles.max_bounces=6
def mat(n,c,r=.5,m=0,**k):
  q=bpy.data.materials.new(n);q.use_nodes=True;b=q.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
  for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
  return q
ortu=mat('ortu',(.86,.83,.78),.85);tabak=mat('tabak',(.95,.94,.92),.15);altin=mat('altin',(.80,.55,.25),.28,1);cam=mat('cam',(1,1,1),.02,0,Transmission_Weight=1.0);minder=mat('minder',(.90,.86,.79),.8);pecete=mat('pec',(.42,.47,.38),.85)
gul=[mat('g%d'%i,c,.7,0,Subsurface_Weight=.15) for i,c in enumerate([(.93,.80,.74),(.95,.90,.84),(.86,.58,.52),(.90,.72,.62)])];yap=[mat('y%d'%i,c,.55) for i,c in enumerate([(.16,.24,.13),(.26,.34,.22),(.36,.42,.32)])];mum=mat('mum',(.95,.9,.78),.4,0,Subsurface_Weight=.4)
alev=mat('alev',(1,.6,.2));alev.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.55,.18,1);alev.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=30 if isik=='mum' else 6
def ekle(m,ad='m',loc=(0,0,0),rot=(0,0,0),s=(1,1,1)):
  o=bpy.data.objects.new(ad,m);o.location=loc;o.rotation_euler=rot;o.scale=s;S.collection.objects.link(o);return o
def don(prof,n,mt,sar=None):
  v=[];f=[]
  for (r,z) in prof:
    for i in range(n):
      a=2*math.pi*i/n;q=r*(1+(sar(a,z) if sar else 0));v.append((q*math.cos(a),q*math.sin(a),z))
  for j in range(len(prof)-1):
    for i in range(n):f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
  m=bpy.data.meshes.new('d');m.from_pydata(v,[],f);m.shade_smooth();m.materials.append(mt);return m
def kutu(x,y,z,mt,bv=.01):
  import bmesh;b=bmesh.new();bmesh.ops.create_cube(b,size=1);bmesh.ops.scale(b,vec=(x,y,z),verts=b.verts)
  if bv:bmesh.ops.bevel(b,geom=b.edges[:],offset=bv,segments=3,affect='EDGES',profile=.5)
  m=bpy.data.meshes.new('k');b.to_mesh(m);b.free();m.shade_smooth();m.materials.append(mt);return m
Z=.76
T1=don([(0.001,.012),(.075,.012),(.085,.014),(.128,.024),(.135,.026),(.137,.024),(.12,.0)],64,tabak);T2=don([(.132,.0262),(.1375,.0262),(.139,.024)],64,altin);T3=don([(0.001,.030),(.055,.030),(.062,.032),(.09,.040),(.094,.040),(.09,.036)],56,tabak)
G=don([(.03,0),(.032,.003),(.004,.008),(.004,.09),(.02,.105),(.038,.14),(.036,.19),(.0345,.19),(.036,.14),(.018,.109),(0.001,.102)],32,cam)
CB=kutu(.018,.17,.003,altin,.001);PC=kutu(.055,.15,.012,pecete,.005);OT=kutu(.40,.40,.05,minder,.02);AY=kutu(.022,.022,.44,altin,.004);AR=kutu(.38,.022,.022,altin,.005);DK=kutu(.016,.016,.42,altin,.003)
def yer(x,y,a,z=Z):
  R=mathutils.Matrix.Rotation(a,3,'Z')
  def w(p):q=R@mathutils.Vector(p);return(q.x+x,q.y+y,z+q.z)
  for m in(T1,T2,T3):ekle(m,loc=w((0,0,.001)))
  ekle(PC,loc=w((0,0,.047)),rot=(0,0,a+.2));ekle(CB,loc=w((-.165,0,.004)),rot=(0,0,a));ekle(CB,loc=w((-.19,0,.004)),rot=(0,0,a));ekle(CB,loc=w((.165,0,.004)),rot=(0,0,a))
  ekle(G,loc=w((.16,.17,.002)));ekle(G,loc=w((.08,.21,.002)),s=(.85,.85,.9))
  d=random.uniform(-.04,.04);aa=a+random.uniform(-.06,.06);zz=0
  ekle(OT,loc=w((d,-.47,-Z+.46)),rot=(0,0,aa))
  for sx in(-.18,.18):
    for sy in(-.65,-.29):ekle(AY,loc=w((sx+d,sy,-Z+.22)),rot=(0,0,a))
  for k,h in enumerate((.52,.68,.90)):ekle(AR,loc=w((d,-.675-.02*k,-Z+h)),rot=(0,0,aa))
  for sx in(-.18,-.09,0,.09,.18):ekle(DK,loc=w((sx+d,-.69,-Z+.69)),rot=(.06,0,aa))
def gulm(mt):
  v=[];f=[]
  for k in range(5):
    n=5+k*2;r=.008+.0075*k;h=.034-.0035*k
    for i in range(n):
      a=2*math.pi*(i+k*.4)/n;w=2*math.pi/n*.75;b=len(v)
      for u in range(4):
        for t in range(5):
          A=a+w*(t/4-.5)*1.6;ru=r*(.5+.5*u/3)+(.004*k*(u/3)**2);z=h*(u/3)*(1-.35*abs(t/4-.5)*2*(u/3));v.append((ru*math.cos(A),ru*math.sin(A),z))
      for u in range(3):
        for t in range(4):f.append((b+u*5+t,b+u*5+t+1,b+u*5+t+6,b+u*5+t+5))
  m=bpy.data.meshes.new('g');m.from_pydata(v,[],f);m.shade_smooth();m.materials.append(mt);return m
GM=[gulm(g) for g in gul]
def yapr(mt):
  v=[];f=[];n=7
  for i in range(n):
    t=i/(n-1);w=.017*math.sin(math.pi*min(1,t*.92+.06))**.8;z=.02*math.sin(t*2.4);v+=[(t*.085,-w,z+.004),(t*.085,0,z),(t*.085,w,z+.004)]
  for i in range(n-1):
    for q in(0,1):f.append((i*3+q,i*3+3+q,i*3+4+q,i*3+1+q))
  m=bpy.data.meshes.new('y');m.from_pydata(v,[],f);m.shade_smooth();m.materials.append(mt);return m
YM=[yapr(y) for y in yap];MK=don([(.0,0),(.022,0),(.022,.09),(.018,.093),(0.001,.09)],24,mum);AL=don([(0.001,0),(.007,.012),(.005,.026),(0.001,.04)],14,alev)
def cicek(cx,cy,R1,n,yass=1):
  for i in range(n):
    r=R1*math.sqrt(random.random());a=random.random()*6.283;x=cx+r*math.cos(a);y=cy+r*math.sin(a)*yass;z=Z+.02+.10*math.sqrt(max(0,1-(r/R1)**2));s=random.uniform(1.0,1.7)
    ekle(random.choice(GM),loc=(x,y,z),rot=(random.uniform(-.4,.4),random.uniform(-.4,.4),random.random()*6),s=(s,s,s))
  for i in range(int(n*1.5)):
    a=random.random()*6.283;r=R1*random.uniform(.55,1.0);ekle(random.choice(YM),loc=(cx+r*math.cos(a),cy+r*math.sin(a)*yass,Z+.03+random.random()*.04),rot=(0,random.uniform(-.5,.1),a+random.uniform(-.7,.7)),s=(1.5,1.5,1.5))
def mumk(x,y,h=1):
  ekle(MK,loc=(x,y,Z),s=(1,1,h));ekle(AL,loc=(x,y,Z+.093*h))
  if isik=='mum':
    l=bpy.data.lights.new('m','POINT');l.energy=3.2;l.color=(1,.62,.28);l.shadow_soft_size=.03;ekle(l,loc=(x,y,Z+.093*h+.12))
if tur=='yuvarlak':
  sar=lambda a,z:(0 if z>.74 else (.045*math.sin(a*14)+.02*math.sin(a*23+1))*(1-z/.76))
  ekle(don([(0.001,Z),(.86,Z),(.895,Z-.006),(.905,Z-.03),(.93,.5),(.97,.2),(.99,.02)],240,ortu,sar))
  for i in range(10):a=2*math.pi*i/10;yer(.72*math.sin(a)*-1*-1,-.72*math.cos(a),a)
  cicek(0,0,.23,60)
  for i in range(6):a=i*1.047+.3;mumk(.31*math.cos(a),.31*math.sin(a),[1,.7,1.25][i%3])
  gx=gy=3.3
else:
  ekle(kutu(2.4,1.06,.74,ortu,.02),loc=(0,0,.39))
  for k in range(4):
    x=-.9+.6*k;yer(x,-.36,0);yer(x,.36,math.pi)
  for x in(-.9,-.3,.3,.9):cicek(x,0,.15,20,.6)
  for x in(-1.1,-.6,0,.6,1.1):mumk(x,.02,random.choice([1,.7,1.2]))
  gx,gy=2.4,2.7
if isik=='gun':
  m=bpy.data.meshes.new('z');m.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]);z=ekle(m);z.is_shadow_catcher=True
  l=bpy.data.lights.new('a','AREA');l.energy=900;l.size=3.5;l.color=(1,.93,.84);ekle(l,loc=(-3,4,6.5),rot=mathutils.Vector((3,-4,-6)).to_track_quat('-Z','Y').to_euler())
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1) if isik=='gun' else (0,0,0,1);W.node_tree.nodes['Background'].inputs[1].default_value=.55 if isik=='gun' else 0
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(gx,gy);ekle(c,loc=(0,0,8));S.camera=bpy.data.objects['m'] if 0 else [o for o in S.objects if o.type=='CAMERA'][0]
M=max(gx,gy);S.render.resolution_x=round(px*gx/M);S.render.resolution_y=round(px*gy/M);S.render.filepath=f'son/masa-{tur}-{isik}.png';bpy.ops.render.render(write_still=True)
