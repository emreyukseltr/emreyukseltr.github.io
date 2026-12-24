"""Sürücü kursu: tepeden görünen arabalar (yükseklik alanından). python uret/surucu_kursu.py <okul|hatch|sedan|van> <px/m> <spp>
Çıktı /tmp/ey/yp/kurs/<ad>.png (gökyüzü ışığı, güneşsiz) ve <ad>-veri.npy (normal xy, yükseklik). Güneşi sayfadaki motor (park.js) ekler. bpy 5.3"""
import bpy,sys,math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
K='/tmp/ey/yp/kurs/';ad=sys.argv[1];PM=int(sys.argv[2]);SPP=int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection;rng=np.random.default_rng(3)
G,B=4.8,2.4;c=.005;nx,ny=int(G/c),int(B/c)  # x ileri, y sol
X=(np.arange(nx)+.5)*c-G/2;Y=(np.arange(ny)+.5)*c-B/2;XX,YY=np.meshgrid(X,Y);AY=np.abs(YY)
def pk(p):return np.round(np.array([[(x+G/2)/c,(y+B/2)/c] for x,y in p])*16).astype('i4')
def egri(P,n=24):
    P=np.array(P,float);T=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];o=[]
    m=np.zeros_like(P);m[1:-1]=(P[2:]-P[:-2])/(T[2:]-T[:-2])[:,None];m[0]=(P[1]-P[0])/(T[1]-T[0]);m[-1]=(P[-1]-P[-2])/(T[-1]-T[-2])
    for i in range(len(P)-1):
        h=T[i+1]-T[i];t=np.linspace(0,1,n,endpoint=False)[:,None];o.append((2*t**3-3*t**2+1)*P[i]+(t**3-2*t**2+t)*h*m[i]+(-2*t**3+3*t**2)*P[i+1]+(t**3-t**2)*h*m[i+1])
    return np.r_[np.concatenate(o),P[-1:]]
def alan(p,iki=0,y=0):
    """çokgen maskesi 0..1; iki: y ekseninde aynalı; y: köşe yuvarlama (m)"""
    M=np.zeros((ny,nx),'u1');q=[list(p)]+([[(a,-b) for a,b in p]] if iki else [])
    for r in q:cv2.fillPoly(M,[pk(r)],255,cv2.LINE_AA,4)
    M=M.astype('f4')/255
    if y:s=y/c;M=np.clip((cv2.GaussianBlur(M,(0,0),s)-.5)*s*1.6+.5,0,1)
    return M
def ici(M):return cv2.GaussianBlur(cv2.distanceTransform((M>.5).astype('u1'),cv2.DIST_L2,0),(0,0),2.2)*c
def cizgi(P,iki=1,en=.0055):
    """panel aralığı: çizgiye uzaklık -> derinlik"""
    M=np.full((ny,nx),255,'u1')
    for s in (1,-1) if iki else (1,):cv2.polylines(M,[pk([(a,b*s) for a,b in P])],False,0,1,cv2.LINE_8,4)
    d=cv2.distanceTransform(M,cv2.DIST_L2,5)*c;return np.clip(1.35-d/en,0,1)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
RENK={'okul':(.80,.81,.80),'hatch':(.42,.016,.014),'sedan':(.040,.085,.15),'van':(.62,.60,.54)}[ad]
tip={'okul':'h','hatch':'h','sedan':'s','van':'v'}[ad]
# --- gövde dış çizgisi
on=[(2.08,0),(2.072,.30),(2.02,.56),(1.90,.74),(1.66,.835),(1.30,.872),(.70,.858)]
if tip=='s':on=[(2.16,0),(2.15,.30),(2.10,.55),(1.98,.73),(1.72,.84),(1.32,.882),(.70,.868)]
if tip=='v':on=[(1.98,0),(1.97,.36),(1.93,.62),(1.80,.79),(1.58,.86),(1.25,.895),(.70,.885)]
ar={'h':[(-.3,.862),(-1.27,.880),(-1.62,.852),(-1.86,.765),(-1.95,.60),(-1.975,.30),(-1.98,0)],
    's':[(-.3,.872),(-1.30,.885),(-1.80,.855),(-2.12,.765),(-2.24,.58),(-2.27,.30),(-2.275,0)],
    'v':[(-.3,.888),(-1.40,.902),(-1.90,.892),(-2.18,.855),(-2.27,.72),(-2.29,.35),(-2.295,0)]}[tip]
yar=egri(on+ar);DIS=alan(np.r_[yar,(yar*[1,-1])[::-1]]);dd=ici(DIS)
xo,xa=on[0][0],ar[-1][0]
# --- gövde yüksekliği (bel çizgisi)
zp={'h':[(-1.98,.62),(-1.90,.80),(-1.6,.97),(-.5,.985),(.9,.965),(1.35,.915),(1.75,.815),(1.95,.70),(2.08,.56)],
    's':[(-2.28,.66),(-2.17,.90),(-1.9,.985),(-1.3,1.0),(-.5,.975),(.95,.945),(1.4,.90),(1.8,.80),(2.02,.69),(2.16,.55)],
    'v':[(-2.3,.70),(-2.2,1.0),(-1.6,1.03),(-.5,1.03),(1.0,1.06),(1.35,1.0),(1.7,.88),(1.86,.74),(1.98,.60)]}[tip]
zc=np.interp(XX,*np.array(zp).T);zc=cv2.GaussianBlur(zc.astype('f4'),(0,0),14)
hw=np.interp(X,yar[::-1,0],yar[::-1,1])[None,:].clip(.05)
Z=zc-.050*(AY/hw)**2.4
R=.13;t=np.clip(1-dd/R,0,1);Z-=.40*(1-np.sqrt(np.clip(1-t**2.2,0,1)))
# kaput: iki kıvrım + çamurluk omuzu
kv=np.exp(-((AY-(.40-.07*(XX-.95)))/.030)**2)*ss(.95,1.15,XX)*ss(1.98,1.70,XX);Z+=.010*kv
ic=(AY<.40-.07*(XX-.95))*ss(.95,1.10,XX)*ss(1.98,1.75,XX);Z+=.008*cv2.GaussianBlur(ic.astype('f4'),(0,0),5)
Z+=.014*np.exp(-((AY-.80)/.030)**2)*ss(1.5,.9,XX)*ss(xa+.35,xa+.75,XX)
# --- kabin
kab={'h':dict(b=[(1.00,0),(.985,.35),(.90,.60),(.74,.715),(.30,.742),(-.9,.735),(-1.45,.705),(-1.76,.62),(-1.88,.42),(-1.905,0)],r=[(.26,0),(.245,.30),(.19,.49),(.06,.555),(-.4,.575),(-1.0,.560),(-1.40,.525),(-1.56,.40),(-1.60,0)],h=1.47),
     's':dict(b=[(1.05,0),(1.035,.35),(.94,.61),(.78,.72),(.30,.748),(-.7,.735),(-1.15,.690),(-1.45,.58),(-1.56,.35),(-1.58,0)],r=[(.22,0),(.205,.30),(.15,.48),(.02,.545),(-.35,.560),(-.72,.535),(-.93,.45),(-1.0,.25),(-1.01,0)],h=1.44),
     'v':dict(b=[(1.12,0),(1.105,.40),(1.02,.66),(.84,.775),(.30,.80),(-1.2,.80),(-1.95,.79),(-2.12,.74),(-2.17,.45),(-2.18,0)],r=[(.52,0),(.505,.36),(.44,.56),(.30,.655),(-.3,.68),(-1.3,.68),(-1.90,.665),(-2.02,.60),(-2.06,.35),(-2.065,0)],h=1.80)}[tip]
def kap(p):q=egri(p);return alan(np.r_[q,(q*[1,-1])[::-1]])
Mb,Mr=kap(kab['b']),kap(kab['r']);di=ici(Mb);do=cv2.distanceTransform((Mr<=.5).astype('u1'),cv2.DIST_L2,5)*c
u=np.where(Mr>.5,1,di/(di+do+1e-6));u=cv2.GaussianBlur(u.astype('f4'),(0,0),2.2)
hh=kab['h'];rz=hh-.030*(AY/.56)**2-.018*((XX-(kab['r'][0][0]+kab['r'][-1][0])/2)/.85)**2
kz=zc-.03+(rz-zc+.03)*(1-(1-u)**1.22);kz=cv2.GaussianBlur(kz.astype('f4'),(0,0),2.5);KB=(u>.004)&(Mb>.5)
Z=np.where(KB,np.maximum(Z,kz),Z)
# --- camlar
bx=lambda i:kab['b'][i];rx=lambda i:kab['r'][i];b0,r0,b9,r9=kab['b'][0][0],kab['r'][0][0],kab['b'][-1][0],kab['r'][-1][0]
def ayna(p):return p+[(a,-b) for a,b in p[::-1]]
on_c=alan(ayna(list(map(tuple,egri([(b0-.045,0),(b0-.06,.35),(b0-.125,.585)])))+list(map(tuple,egri([(r0+.0,.478),(r0+.022,.30),(r0+.035,0)])))),0,.022)
ga=.09 if tip=='h' else .05
ar_c=alan(ayna(list(map(tuple,egri([(b9+ga+.05,0),(b9+ga+.07,.32),(b9+ga+.15,.50)])))+list(map(tuple,egri([(r9-.0,.42),(r9-.02,.25),(r9-.03,0)])))),0,.02) if tip!='v' else np.zeros_like(Z)
yb=np.interp(X,np.array(egri(kab['b']))[::-1,0],np.array(egri(kab['b']))[::-1,1]);yr=np.interp(X,np.array(egri(kab['r']))[::-1,0],np.array(egri(kab['r']))[::-1,1])
def yan(x0b,x0r,x1b,x1r):
    f=lambda x,k:float(np.interp(x,X,yb if k else yr))
    alt=[(x,f(x,1)-.022) for x in np.linspace(x0b,x1b,14)];ust=[(x,f(x,0)+.022) for x in np.linspace(x1r,x0r,14)];return alan(alt+ust,1,.014)
if tip=='h':yc=np.maximum(yan(.60,.12,-.24,-.24),yan(-.31,-.31,-1.12,-1.05));yc=np.maximum(yc,yan(-1.18,-1.12,-1.46,-1.32));kapi=[.80,-.275,-1.13]
if tip=='s':yc=np.maximum(yan(.62,.08,-.26,-.26),yan(-.33,-.33,-1.10,-.80));kapi=[.82,-.295,-1.12]
if tip=='v':yc=yan(.70,.36,-.18,-.18);yc=np.maximum(yc,yan(-.26,-.26,-1.10,-1.10));kapi=[.86,-.22,-1.16]
cam=np.maximum(np.maximum(on_c,ar_c),yc)*(KB)
fit=np.clip(cv2.dilate(cam,np.ones((7,7)))-cam,0,1)*KB  # siyah fitil
Z-=.004*cam
# tavan olukları
ol=np.exp(-((AY-(yr[None,:]-.035))/.008)**2)*ss(r0-.10,r0-.16,XX)*ss(r9+.10,r9+.16,XX)*(Mr>.5);Z-=.006*ol
# --- panel aralıkları
f=lambda x:float(np.interp(x,X,yb));hwf=lambda x:float(np.interp(x,X,hw[0]))
g=cizgi(egri([(b0-.09,.70),(1.30,.715),(xo-.34,.685),(xo-.17,.56),(xo-.115,.30),(xo-.105,0)]))
for x in kapi:g=np.maximum(g,cizgi([(x+.03,f(x)-.0),(x,hwf(x)-.02),(x-.005,hwf(x)+.05)]))
g=np.maximum(g,cizgi([(kapi[0]+.03,f(kapi[0])+.012)]+[(x,f(x)+.012) for x in np.linspace(kapi[0],kapi[2],20)],en=.004)*.6)
if tip=='h':g=np.maximum(g,cizgi(egri([(r9+.055,0),(r9+.05,.40),(r9-.02,.50),(-1.74,.665),(-1.90,.60),(-1.93,0)])))
if tip=='s':g=np.maximum(g,cizgi(egri([(b9-.035,0),(b9-.03,.38),(b9+.03,.58),(-1.80,.70),(-2.12,.60),(-2.17,0)])))
if tip=='v':g=np.maximum(g,cizgi([(r9+.05,0),(-2.24,0)],0));g=np.maximum(g,cizgi([(r9+.05,-.66),(r9+.05,.66)],0))
xt=-1.42 if tip!='v' else -1.6;kd=.062;g=np.maximum(g,cizgi([(xt+a,-.815+b) for a,b in ((-kd,-.045),(kd,-.045),(kd,.040),(-kd,.040),(-kd,-.045))],0,.004))
g*=(DIS>.5)*(1-cam);Z-=.010*g
# --- farlar, stoplar, ızgara
far=alan([(xo-.06,.47),(xo-.115,.665),(xo-.24,.785),(xo-.50,.835),(xo-.42,.745),(xo-.25,.60),(xo-.17,.47)],1,.012)
st={'h':[(-1.945,.50),(-1.915,.68),(-1.80,.800),(-1.55,.862),(-1.60,.775),(-1.76,.690),(-1.86,.50)],'s':[(-2.235,.42),(-2.20,.65),(-2.06,.785),(-1.80,.860),(-1.86,.765),(-2.05,.655),(-2.14,.42)],'v':[(-2.275,.70),(-2.24,.80),(-2.10,.875),(-1.99,.895),(-2.02,.835),(-2.14,.79),(-2.20,.70)]}[tip];sto=alan(st,1,.010)
kb=alan(ayna([(b0+.05,0),(b0+.035,.40),(b0-.055,.665),(b0-.10,.665),(b0-.055,.38),(b0-.035,0)]),0,.008)*(1-cam) # cam altı ızgarası
fit=np.maximum(fit,kb);Z-=.006*kb
A=DIS.copy()
# --- aynalar + kol
def kutu(cx,cy,ax,ay,n=3):return np.clip(1-(np.abs((XX-cx)/ax)**n+np.abs((AY-cy)/ay)**n),0,1)
mx=.70 if tip!='v' else .80;my=hwf(mx)+.085;k=kutu(mx,my,.085,.115,3.2);kol=alan([(mx-.045,f(mx)-.01),(mx+.045,f(mx)-.01),(mx+.03,my),(mx-.03,my)],1)
az=1.02 if tip!='v' else 1.12;Z=np.where(k>0,az-.09+.09*np.sqrt(k.clip(0,1)),np.where((kol>.5),np.maximum(Z,az-.07),Z));ay=(k>0);A=np.maximum(A,np.maximum(ay,kol))
# kapı kolları, yüzgeç anten, arka spoyler
for x in (kapi[1]+.17,kapi[2]+.17):
    q=kutu(x,hwf(x)-.010,.075,.014,4);A=np.maximum(A,q>0);Z=np.where(q>0,np.maximum(Z,.62+.012*q),Z)
fn=np.clip(1-((XX-(r9+.24))/.085)**2-(YY/.021)**2,0,1);Z+=.055*np.sqrt(fn)*ss(r9+.33,r9+.17,XX)
if tip=='h':
    sp=alan(ayna([(r9+.045,0),(r9+.04,.38),(r9-.03,.475),(r9-.085,.43),(r9-.10,0)]),0,.012);Z=np.where(sp>.05,np.maximum(Z,hh-.045-.02*(AY/.5)**2),Z)
    ub=alan(ayna([(r9-.070,0),(r9-.068,.15),(r9-.088,.15),(r9-.091,0)]))
else:ub=np.zeros_like(Z)
if tip=='v':# tavan rayları
    ry=np.exp(-((AY-.60)/.018)**2)*ss(.30,.24,XX)*ss(-1.85,-1.78,XX);Z+=.05*ry;ray=ry>.35
    for q in np.linspace(-1.6,0,5):Z+=.006*np.exp(-((AY-.0)/.42)**8)*np.exp(-((XX-q)/.05)**2)
else:ray=np.zeros_like(Z,bool)
# --- malzeme alanları
r_=lambda v:np.full((ny,nx),v,'f4');ren=np.ones((ny,nx,3),'f4')*np.array(RENK,'f4');pur=r_(.38);met=r_(0. if ad in('okul','hatch') else .55);kat=r_(1);cf=cam.astype('f4')
def ko(m,renk,p,me=0,ka=0):
    global ren,pur,met,kat
    m=np.clip(m,0,1);ren=ren*(1-m[...,None])+np.array(renk,'f4')*m[...,None];pur=pur*(1-m)+p*m;met=met*(1-m)+me*m;kat=kat*(1-m)+ka*m
ko(ol*.9,(.012,.012,.013),.6);ko(fit,(.010,.010,.011),.55);ko(kb*(.5+.5*np.sin(YY*2*np.pi/.022)),(.004,.004,.004),.8);ko(g,(.004,.004,.004),.9)
ko(far,(.36,.38,.40),.10,.6,1);ic2=np.clip((ici(far)-.012)/.004,0,1)*far;ko(ic2*.8,(.05,.055,.06),.12,.8,1)
for a,b,rr in ((xo-.20,.665,.034),(xo-.31,.742,.030)):
    q=np.clip((1-np.hypot(XX-a,AY-b)/rr)*6,0,1);ko(q*far,(.75,.77,.80),.05,1,1)
ko(np.clip(1-np.abs(ici(far)-.007)/.004,0,1)*far,(.85,.87,.9),.2,0,1)
ko(sto,(.32,.006,.008),.12,0,1);ko(np.clip(1-np.abs(ici(sto)-.020)/.006,0,1)*sto,(.62,.02,.02),.12,0,1);ko(ub,(.35,.008,.01),.15,0,1)
if tip=='v':ko(ray.astype('f4'),(.02,.02,.022),.4)
ko(fn>0,(.012,.012,.013),.35)
ko(ay*(XX<mx-.055)*(np.abs(AY-my)<.10),(.015,.015,.016),.3)
Z=np.where(A>.5,Z,0.)
# --- ağ
idx=-np.ones((ny,nx),'i8');yer=A>.5;yer&=Z>.05;idx[yer]=np.arange(yer.sum());V=np.c_[XX[yer],YY[yer],Z[yer]].astype('f4')
q=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4);q=q[(q>=0).all(1)]
me=bpy.data.meshes.new('g');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(q.size);me.loops.foreach_set('vertex_index',q.ravel().astype('i4'));me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(0,q.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(q),4,'i4'));me.update();me.validate()
me.polygons.foreach_set('use_smooth',np.ones(len(q),bool))
def ozn(n,v):
    a=me.attributes.new(n,'FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[v,np.ones(len(v))].astype('f4').ravel())
ozn('renk',ren[yer]);ozn('m1',np.c_[pur[yer],met[yer],kat[yer]]);ozn('m2',np.c_[cf[yer],cf[yer]*0,cf[yer]*0])
def mal(n,renk=(.5,.5,.5),r=.5,m=0,**k):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return M,b
M,b=mal('govde');N=M.node_tree;L=N.links;at=lambda n:(lambda a:(setattr(a,'attribute_name',n),a)[1])(N.nodes.new('ShaderNodeAttribute'))
a=at('renk');L.new(a.outputs['Color'],b.inputs['Base Color']);m1=at('m1');s=N.nodes.new('ShaderNodeSeparateColor');L.new(m1.outputs['Color'],s.inputs[0]);L.new(s.outputs[0],b.inputs['Roughness']);L.new(s.outputs[1],b.inputs['Metallic']);L.new(s.outputs[2],b.inputs['Coat Weight']);b.inputs['Coat Roughness'].default_value=.03
T=N.nodes.new('ShaderNodeBsdfTransparent');T.inputs[0].default_value=(.52,.57,.55,1);gl=N.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;fr=N.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.6;mx1=N.nodes.new('ShaderNodeMixShader');L.new(fr.outputs[0],mx1.inputs[0]);L.new(T.outputs[0],mx1.inputs[1]);L.new(gl.outputs[0],mx1.inputs[2])
m2=at('m2');s2=N.nodes.new('ShaderNodeSeparateColor');L.new(m2.outputs['Color'],s2.inputs[0]);mx2=N.nodes.new('ShaderNodeMixShader');L.new(s2.outputs[0],mx2.inputs[0]);L.new(b.outputs[0],mx2.inputs[1]);L.new(mx1.outputs[0],mx2.inputs[2]);L.new(mx2.outputs[0],N.nodes['Material Output'].inputs['Surface'])
me.materials.append(M);C.objects.link(bpy.data.objects.new('g',me))
# --- iç mekân
def kut(x,y,z,a,b_,h,mt,yv=.05,rot=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(0,rot,0));o=bpy.context.object;o.scale=(a,b_,h);bpy.ops.object.transform_apply(location=False,rotation=False);w=o.modifiers.new('b','BEVEL');w.width=yv;w.segments=5;bpy.ops.object.shade_smooth();o.data.materials.append(mt);return o
kum,_=mal('kumas',(.060,.062,.068),.9);pl,_=mal('plastik',(.028,.029,.031),.6);der,_=mal('ac',(.16,.15,.14),.8)
zt=0;kut((b0+r0)/2-.9,0,.32,2.9,1.36,.04,pl,.01);kut(b0-.27,0,.90 if tip!='v' else 1.0,.46,1.28,.16,pl,.06)
for y in(.36,-.36):
    kut(-.05,y,.55,.50,.50,.16,kum);kut(-.36,y,.86,.14,.48,.60,kum,.06,-.20);kut(-.45,y,1.22,.09,.26,.18,kum,.04,-.15)
kut(-.95,0,.56,.46,1.22,.16,kum);kut(-1.22,0,.88,.14,1.22,.52,kum,.06,-.25)
for y in(.38,-.38):kut(-1.31,y,1.16,.08,.24,.14,kum,.035)
kut(r9+.10,0,.93,.42,1.15,.03,pl,.01)
bpy.ops.mesh.primitive_torus_add(location=(b0-.62,.36,1.0 if tip!='v' else 1.1),rotation=(0,-1.05,0),major_radius=.185,minor_radius=.016,major_segments=64);bpy.context.object.data.materials.append(pl);bpy.ops.object.shade_smooth();kut(b0-.58,.36,.97 if tip!='v' else 1.07,.05,.32,.05,pl,.02,-1.05+1.57)
# silecekler
for (x1,y1,x2,y2) in ((b0-.04,.55,b0-.135,-.04),(b0-.03,-.02,b0-.115,-.55)):
    n=24;P=[(x1+(x2-x1)*i/(n-1),y1+(y2-y1)*i/(n-1)) for i in range(n)]
    cu=bpy.data.curves.new('s','CURVE');cu.dimensions='3D';cu.bevel_depth=.0065;sp=cu.splines.new('POLY');sp.points.add(n-1)
    for i,(x,y) in enumerate(P):sp.points[i].co=(x,y,float(Z[int((y+B/2)/c),int((x+G/2)/c)])+.012,1)
    cu.materials.append(pl);C.objects.link(bpy.data.objects.new('s',cu))
# --- okul tabelası
if ad=='okul':
    im=Image.new('RGB',(1200,330),(208,24,30));d=ImageDraw.Draw(im);F=K+'yazi.ttf';ft=ImageFont.truetype(F,150);ft=ImageFont.truetype(F,int(150*1010/d.textlength('SÜRÜCÜ ADAYI',ft)));w=d.textlength('SÜRÜCÜ ADAYI',ft);d.text((600-w/2,165),'SÜRÜCÜ ADAYI',(255,255,255),ft,anchor='lm');im.save(K+'tabela.png')
    ig=bpy.data.images.load(K+'tabela.png');mt,bb=mal('tab',(.8,.8,.8),.35,Coat_Weight=.4);tx=mt.node_tree.nodes.new('ShaderNodeTexImage');tx.image=ig;mt.node_tree.links.new(tx.outputs[0],bb.inputs['Base Color'])
    w,d_,h,x0,z0=.86,.17,.17,-.42,hh-.012;v=[(x0+d_,-w/2,z0),(x0+d_,w/2,z0),(x0,w/2,z0+h),(x0,-w/2,z0+h),(x0-d_,-w/2,z0),(x0-d_,w/2,z0)]
    ms=bpy.data.meshes.new('t');ms.from_pydata(v,[],[(0,1,2,3),(5,4,3,2),(1,5,2),(4,0,3)]);uv=ms.uv_layers.new();
    for i,(p,qq) in enumerate(((0,0),(1,0),(1,1),(0,1),(0,0),(1,0),(1,1),(0,1))):
        uv.data[i].uv=(p,qq)
    ms.materials.append(mt);o=bpy.data.objects.new('t',ms);C.objects.link(o);w_=o.modifiers.new('b','BEVEL');w_.width=.012;w_.segments=3
# --- gök: dönüşten bağımsız halka
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;N=W.node_tree;L=N.links;co=N.nodes.new('ShaderNodeTexCoord');se=N.nodes.new('ShaderNodeSeparateXYZ');L.new(co.outputs['Generated'],se.inputs[0]);ra=N.nodes.new('ShaderNodeValToRGB');L.new(se.outputs[2],ra.inputs[0]);e=ra.color_ramp.elements
e[0].position=0;e[0].color=(.10,.10,.10,1);e[1].position=1;e[1].color=(.40,.47,.58,1)
for p,q in((.02,(.09,.10,.09,1)),(.16,(.10,.12,.10,1)),(.24,(1.05,1.06,1.06,1)),(.5,(.70,.77,.88,1))):x=e.new(p);x.color=q
L.new(ra.outputs[0],N.nodes['Background'].inputs[0]);N.nodes['Background'].inputs[1].default_value=1.0
# --- kamera
ca=bpy.data.cameras.new('c');ca.type='ORTHO';ca.ortho_scale=G;o=bpy.data.objects.new('c',ca);o.location=(0,0,10);C.objects.link(o);S.camera=o
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.render.film_transparent=True;S.render.resolution_x=int(G*PM);S.render.resolution_y=int(B*PM);S.view_settings.view_transform='Standard';S.view_settings.exposure=.0
S.render.image_settings.color_mode='RGBA';S.render.filepath=K+ad+'.png'
vl=S.view_layers[0];vl.use_pass_normal=True;vl.use_pass_position=True
S.render.use_threads if False else None
S.use_nodes=False
bpy.ops.render.render(write_still=True)
# normal + yükseklik: ışın izleyerek (tabela dahil)
dg=bpy.context.evaluated_depsgraph_get();h_,w_=int(B*PM),int(G*PM);D=np.zeros((h_,w_,3),'f4');from mathutils import Vector
for j in range(h_):
    y=B/2-(j+.5)/PM
    for i in range(w_):
        ok,p,n,*_=S.ray_cast(dg,Vector(((i+.5)/PM-G/2,y,5)),Vector((0,0,-1)))
        if ok:
            if n.z<0:n=-n
            D[j,i]=(n.x,n.y,p.z)
np.save(K+ad+'-veri.npy',D);print('tamam',ad)
