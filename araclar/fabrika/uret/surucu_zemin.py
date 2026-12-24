"""Sürücü kursu: tepeden sokak. python uret/surucu_zemin.py <zemin|golge|agac> <px/m> <spp> -> /tmp/ey/yp/kurs/<ad>.png
Dünya: x sağa, y yukarı; bordür x=0; kaldırım x>0. Alan x -21.5..7, y -7.5..7.5. Güneş yönü motorla aynı (GN)."""
import bpy,sys,math,numpy as np,cv2
K='/tmp/ey/yp/kurs/';ad=sys.argv[1];PM=int(sys.argv[2]);SPP=int(sys.argv[3]);X0,X1,Y1=-21.5,7.,7.5;GN=np.array([.62,.36,.70]);GN/=np.linalg.norm(GN)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection;rng=np.random.default_rng(11)
def mal(n,renk=(.5,.5,.5),r=.5,m=0,**k):
    M=bpy.data.materials.new(n);M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return M,b
def ag(n,V,F,renk,M):
    """V (n,k,3) parçalar, F (m,3|4) ortak yüz dizini, renk (n,3)"""
    n_,k=V.shape[:2];q=(np.arange(n_)[:,None,None]*k+np.array(F)[None]).reshape(-1,len(F[0]));me=bpy.data.meshes.new(n);me.vertices.add(n_*k);me.vertices.foreach_set('co',V.astype('f4').ravel());me.loops.add(q.size);me.loops.foreach_set('vertex_index',q.ravel().astype('i4'));me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(0,q.size,q.shape[1],dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(q),q.shape[1],'i4'));me.update();me.validate()
    a=me.attributes.new('renk','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.repeat(np.c_[renk,np.ones(n_)],k,0).astype('f4').ravel());me.materials.append(M);o=bpy.data.objects.new(n,me);C.objects.link(o);return o
def rmal(n,r,**k):
    M,b=mal(n,r=r,**k);a=M.node_tree.nodes.new('ShaderNodeAttribute');a.attribute_name='renk';M.node_tree.links.new(a.outputs['Color'],b.inputs['Base Color']);return M,b
YA=np.array([(0,-.5,0),(.10,-.44,.01),(.46,-.30,.05),(.26,-.12,.03),(.50,.14,.07),(.20,.16,.03),(0,.52,.0),(-.20,.16,.03),(-.50,.14,.07),(-.26,-.12,.03),(-.46,-.30,.05),(-.10,-.44,.01),(0,-.05,-.03)]);YF=[(12,i,(i+1)%12) for i in range(12)]
def yaprak(n,P,boy,egim,renk,M,ad_='y'):
    a=rng.random(n)*2*np.pi;ca,sa=np.cos(a),np.sin(a);b=boy*(.7+.6*rng.random(n));v=YA[None]*b[:,None,None]
    v=np.stack([v[...,0]*ca[:,None]-v[...,1]*sa[:,None],v[...,0]*sa[:,None]+v[...,1]*ca[:,None],v[...,2]],-1)
    n1=rng.normal(0,egim,(n,2));v[...,2]+=v[...,0]*n1[:,:1]+v[...,1]*n1[:,1:];return ag(ad_,v+P[:,None],YF,renk,M)
def gur(h,w,s,t):r=np.random.default_rng(t);a=cv2.GaussianBlur(cv2.resize(r.random((max(2,int(h/s)+3),max(2,int(w/s)+3))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC),(0,0),s*.12+.1);return (a-a.mean())/a.std()
def agaclar():
    M,b=rmal('yaprak',.55,Specular_IOR_Level=.35);b.inputs['Transmission Weight'].default_value=0
    N=M.node_tree;tr=N.nodes.new('ShaderNodeBsdfTranslucent');a=[x for x in N.nodes if x.type=='ATTRIBUTE'][0];N.links.new(a.outputs['Color'],tr.inputs[0]);mx=N.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.32;N.links.new(b.outputs[0],mx.inputs[1]);N.links.new(tr.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],N.nodes['Material Output'].inputs[0])
    dl,_=mal('dal',(.20,.17,.13),.9)
    for (tx,ty,R,H) in ((3.55,6.9,2.75,6.2),(3.75,-.35,2.45,5.8),(3.5,-7.2,2.75,6.3)):
        nd=26;th=np.arange(nd)*2.39996+rng.random(nd)*.5;ro=R*np.sqrt((np.arange(nd)+.6)/nd)*(.72+.28*rng.random(nd));uc=np.c_[tx+ro*np.cos(th),ty+ro*np.sin(th),H-1.0*(ro/R)**2-rng.random(nd)*.7]
        for q in uc:
            cu=bpy.data.curves.new('d','CURVE');cu.dimensions='3D';cu.bevel_depth=1;sp=cu.splines.new('NURBS');sp.points.add(4);sp.use_endpoint_u=True
            for i,t in enumerate(np.linspace(0,1,5)):
                p=np.array([tx,ty,2.2])*(1-t)+q*t;p[2]+=1.3*t*(1-t);p[:2]+=rng.normal(0,.08,2)*t;sp.points[i].co=(*p,1);sp.points[i].radius=.10*(1-t)**1.3+.010
            cu.materials.append(dl);C.objects.link(bpy.data.objects.new('d',cu))
        n=520*nd;k=rng.integers(0,nd,n);r_=np.abs(rng.normal(0,.42,n));a=rng.random(n)*2*np.pi;P=uc[k]+np.c_[np.cos(a)*r_,np.sin(a)*r_,rng.normal(0,.24,n)-.35*r_]
        t=rng.random(n);ton=np.where((rng.random(n)<.10)[:,None],np.array([.46,.30,.035]),np.array([.085,.155,.028])*(1-t[:,None])+np.array([.165,.235,.045])*t[:,None])*(.75+.5*rng.random((n,1)));yaprak(n,P,.165,.42,ton,M)
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background']
def gunes(g,aci=.55,renk=(1,.92,.80)):
    l=bpy.data.lights.new('g','SUN');l.energy=g;l.angle=math.radians(aci);l.color=renk;o=bpy.data.objects.new('g',l);from mathutils import Vector;o.rotation_euler=Vector(GN).to_track_quat('Z','Y').to_euler();C.objects.link(o)
if ad=='zemin':
    bg.inputs[0].default_value=(.60,.67,.80,1);bg.inputs[1].default_value=.60;gunes(3.0)
    T=110;w,h=int((X1-X0)*T),int(2*Y1*T);xx=X0+(np.arange(w)+.5)/T;yy=Y1-(np.arange(h)+.5)/T;XX,YY=np.meshgrid(xx,yy)
    a=.112+.008*gur(h,w,260,1)+.008*gur(h,w,60,2)+.010*gur(h,w,9,3)+.022*rng.normal(0,1,(h,w))  # ince taneli asfalt
    ta=rng.random((h,w));a=np.where(ta>.985,a+.11,a);a=np.where(ta<.02,a*.55,a)
    for x,s_ in((-2.6,.16),(-4.35,.16),(-6.9,.2),(-8.5,.2)):a-=.018*np.exp(-((XX-x-.05*np.sin(YY*.6+x))/s_)**2)*(1+.4*gur(h,w,200,int(-x*9)))  # tekerlek izi
    # yama, çatlak, ek yeri
    ym=(np.abs(XX+12.4)<-1);a=a;ke=np.minimum(np.abs(np.abs(XX+12.4)-.85),9)*(np.abs(YY-1.1)<2.32)+9*(np.abs(YY-1.1)>=2.32);ke=np.minimum(ke,np.abs(np.abs(YY-1.1)-2.3)*(np.abs(XX+12.4)<.87)+9*(np.abs(XX+12.4)>=.87));
    ct=np.zeros((h,w),'f4')
    for (x,y,yon,L) in ((-10.4,-6.8,1.2,5.5),(-3.1,2.8,2.0,2.4),(-16.8,-3.0,.5,4.5),(-7.6,5.2,-.6,3.0),(-19.5,5.8,-1.0,4.0),(-5.6,-7.4,1.7,4.2)):
        P=[(x,y)];
        for i in range(int(L/.09)):yon+=rng.normal(0,.22);x+=.09*math.cos(yon);y+=.09*math.sin(yon);P.append((x,y));
        cv2.polylines(ct,[np.round(np.array([[(p-X0)*T,(Y1-q)*T] for p,q in P])*16).astype('i4')],False,1.,1,cv2.LINE_AA,4)
    a*=1-.62*cv2.GaussianBlur(ct,(0,0),.9).clip(0,.5)*2
    for i in range(9):x,y,r=rng.uniform(-16,-1),rng.uniform(-7,7),rng.uniform(.08,.28);a*=1-.35*np.exp(-(np.hypot((XX-x)*1.2,YY-y)/r)**2)*(1+.3*gur(h,w,14,40+i)).clip(0,2)
    a-=.030*np.exp(-((XX+.10)/.16)**2)*(1+.5*gur(h,w,70,8))  # bordür dibi kir
    a=a.clip(.025,.6);IM=np.dstack([a*1.0,a*1.005,a*1.02,np.ones_like(a)])[::-1].astype('f4');ig=bpy.data.images.new('as',w,h,float_buffer=True,alpha=False);ig.colorspace_settings.name='Non-Color';ig.pixels.foreach_set(IM.ravel());ig.pack()
    M,b=mal('asfalt',r=.88,Specular_IOR_Level=.3);tx=M.node_tree.nodes.new('ShaderNodeTexImage');tx.image=ig;M.node_tree.links.new(tx.outputs[0],b.inputs['Base Color']);bm=M.node_tree.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.45;bm.inputs['Distance'].default_value=.02;M.node_tree.links.new(tx.outputs[0],bm.inputs['Height']);M.node_tree.links.new(bm.outputs[0],b.inputs['Normal'])
    me=bpy.data.meshes.new('z');me.from_pydata([(X0,-Y1,0),(X1,-Y1,0),(X1,Y1,0),(X0,Y1,0)],[],[(0,1,2,3)]);u=me.uv_layers.new();[setattr(u.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))];me.materials.append(M);C.objects.link(bpy.data.objects.new('z',me))
    bt,_=rmal('beton',.9,Specular_IOR_Level=.25);N=bt.node_tree;nz=N.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=26;nz.inputs['Detail'].default_value=8;bm=N.nodes.new('ShaderNodeBump');bm.inputs['Strength'].default_value=.35;bm.inputs['Distance'].default_value=.012;gc=N.nodes.new('ShaderNodeNewGeometry');N.links.new(gc.outputs['Position'],nz.inputs['Vector']);N.links.new(nz.outputs[0],bm.inputs['Height']);N.links.new(bm.outputs[0],N.nodes['Principled BSDF'].inputs['Normal'])
    KF=[(0,1,2,3),(4,5,6,7),(0,4,7,3),(1,5,6,2),(0,1,5,4),(3,2,6,7),(8,9,10,11),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11)]
    def tas(cx,cy,a,b_,z,p=.012,eg=None):
        n=len(cx);V=np.zeros((n,12,3))
        for i,(sx,sy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
            for j,(zz,k) in enumerate(((-.05,0),(z-p,0),(z,p))):V[:,j*4+i,0]=cx+sx*(a/2-k);V[:,j*4+i,1]=cy+sy*(b_/2-k);V[:,j*4+i,2]=zz
        if eg is not None:V[:,4:,2]+=eg[:,None]+(V[:,4:,0]-cx[:,None])*rng.normal(0,.012,n)[:,None]+(V[:,4:,1]-cy[:,None])*rng.normal(0,.012,n)[:,None]
        return V
    y=np.arange(-9,9,.80)+.4;n=len(y);ag('bordur',tas(np.full(n,.09)+rng.normal(0,.004,n),y,.18,.785,.13,.022,rng.normal(0,.003,n)),KF,np.array([[.44,.43,.41]])*(.85+.25*rng.random((n,1))),bt)
    # kaldırım: 20x10 parke, dizili; ağaç dibinde boşluk
    gx,gy=[],[];
    for j,yy_ in enumerate(np.arange(-8,8,.102)):
        for x in np.arange(.29+(j%2)*.10,7.4,.204):gx.append(x);gy.append(yy_)
    gx,gy=np.array(gx),np.array(gy);AG=((3.55,6.9),(3.75,-.35),(3.5,-7.2));bos=np.zeros(len(gx),bool)
    for x,y_ in AG:bos|=(np.abs(gx-x)<.68)&(np.abs(gy-y_)<.68)
    gx,gy=gx[~bos],gy[~bos];n=len(gx);kz=((gx>1.02)&(gx<1.42));renk=np.where(kz[:,None],np.array([[.36,.13,.085]]),np.array([[.36,.345,.325]]))*(.78+.36*rng.random((n,1)))*(1+.10*np.sin(gx*1.7)[:,None]*np.cos(gy*1.1)[:,None]);ag('parke',tas(gx,gy,.197,.096,.12,.006,rng.normal(0,.0035,n)),KF,renk,bt)
    dr,_=mal('derz',(.13,.12,.10),.95);me=bpy.data.meshes.new('d');me.from_pydata([(.18,-9,.104),(8,-9,.104),(8,9,.104),(.18,9,.104)],[],[(0,1,2,3)]);me.materials.append(dr);C.objects.link(bpy.data.objects.new('d',me))
    for x,y_ in AG:
        for ox,oy,a_,b_ in((-.68,0,.10,1.46),(.68,0,.10,1.46),(0,-.68,1.26,.10),(0,.68,1.26,.10)):ag('c',tas(np.array([x+ox]),np.array([y_+oy]),a_,b_,.17,.012),KF,np.array([[.40,.39,.37]]),bt)
        tp,_=mal('toprak',(.075,.050,.033),.95);me=bpy.data.meshes.new('t');me.from_pydata([(x-.65,y_-.65,.125),(x+.65,y_-.65,.125),(x+.65,y_+.65,.125),(x-.65,y_+.65,.125)],[],[(0,1,2,3)]);me.materials.append(tp);C.objects.link(bpy.data.objects.new('t',me))
        n=900;P=np.c_[x+rng.uniform(-.62,.62,n),y_+rng.uniform(-.62,.62,n),np.full(n,.13)];ot,_=rmal('ot',.8);v=np.zeros((n,3,3));yn=rng.random(n)*6.28;v[:,0]=P-np.c_[np.sin(yn),-np.cos(yn),yn*0]*.006;v[:,1]=P+np.c_[np.sin(yn),-np.cos(yn),yn*0]*.006;v[:,2]=P+np.c_[np.cos(yn)*.06,np.sin(yn)*.06,.06+.05*rng.random(n)];ag('ot',v,[(0,1,2)],np.array([[.09,.16,.03]])*(.7+.7*rng.random((n,1))),ot)
        bpy.ops.mesh.primitive_cylinder_add(radius=.15,depth=3,location=(x,y_,1.4));bpy.context.object.data.materials.append(mal('gv',(.27,.24,.18),.9)[0])
    # rögar kapağı + yağmur ızgarası
    dm,_=mal('dokme',(.10,.095,.09),.45,.8);
    def silindir(x,y_,r,z):bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=.02,location=(x,y_,z),vertices=96);bpy.context.object.data.materials.append(dm)
    silindir(-9.9,-2.6,.33,.0);
    for i in range(-3,4):
        for j in range(-3,4):
            if math.hypot(i,j)<3.3:ag('k',tas(np.array([-9.9+i*.082]),np.array([-2.6+j*.082]),.05,.05,.018,.004),KF,np.array([[.12,.115,.11]]),dm)
    n=9;ag('iz',tas(np.full(n,-.22),4.62+np.arange(n)*.055,.30,.032,.012,.004),KF,np.tile([[.10,.10,.10]],(n,1)),dm);kr,_=mal('kara',(.006,.006,.006),1);me=bpy.data.meshes.new('kr');me.from_pydata([(-.38,4.57,.002),(-.06,4.57,.002),(-.06,5.11,.002),(-.38,5.11,.002)],[],[(0,1,2,3)]);me.materials.append(kr);C.objects.link(bpy.data.objects.new('kr',me))
    # dökülen yapraklar
    n=620;x=np.where(rng.random(n)<.45,-.12-np.abs(rng.normal(0,.22,n)),rng.normal(1.2,2.6,n));y=rng.uniform(-7.5,7.5,n);u=x<6.9;x,y=x[u],y[u];n=len(x);yM,_=rmal('dy',.75);t=rng.random((n,1));yaprak(n,np.c_[x,y,np.where(x>.18,.135,np.where(x>0,.15,.012))+rng.random(n)*.01],.125,.16,(np.array([[.42,.24,.045]])*(1-t)+np.array([[.23,.115,.035]])*t)*(.7+.6*rng.random((n,1))),yM)
elif ad=='golge':
    bg.inputs[1].default_value=0;gunes(3.14159/GN[2],.55,(1,1,1));agaclar();M,_=mal('ak',(1,1,1),1,Specular_IOR_Level=0);me=bpy.data.meshes.new('z');me.from_pydata([(-40,-30,0),(20,-30,0),(20,30,0),(-40,30,0)],[],[(0,1,2,3)]);me.materials.append(M);C.objects.link(bpy.data.objects.new('z',me))
    for o in C.objects:
        if o.name[0] in 'yd':o.visible_camera=False;o.visible_diffuse=False
    S.cycles.max_bounces=0
else:
    bg.inputs[0].default_value=(.60,.67,.80,1);bg.inputs[1].default_value=.60;gunes(3.0);agaclar();S.render.film_transparent=True
ca=bpy.data.cameras.new('c');ca.type='ORTHO';ca.ortho_scale=X1-X0;o=bpy.data.objects.new('c',ca);o.location=((X0+X1)/2,0,20);C.objects.link(o);S.camera=o
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=ad!='zemin' or SPP<200;S.render.resolution_x=int((X1-X0)*PM);S.render.resolution_y=int(2*Y1*PM);S.view_settings.view_transform='Standard' if ad=='golge' else 'AgX';S.view_settings.look='None' if ad=='golge' else 'AgX - Medium High Contrast'
S.render.image_settings.color_mode='RGBA' if ad=='agac' else 'RGB';S.render.filepath=K+ad+'.png';bpy.ops.render.render(write_still=True);print('tamam',ad)
