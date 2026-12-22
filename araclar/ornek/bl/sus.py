# süslemeler: çilek, ahududu, yaban mersini, nane, makaron, krema gülü, şeker hamuru gül, rakam mumu, dilim
YS=Vector((0,0,1))
def yonelt(o,yer,yon=(0,0,1),don=0,ol=1):
    q=Vector(yon).normalized().to_track_quat('Z','Y');o.matrix_world=Matrix.Translation(yer)@q.to_matrix().to_4x4()@Matrix.Rotation(don,4,'Z')@Matrix.Scale(ol,4);return o
_K={}
def kop(ad,yap):
    # aynı ağı paylaşan kopya
    if ad not in _K:
        o=yap();_K[ad]=o;return o
    b=_K[ad];o=bpy.data.objects.new(ad,b.data);bpy.context.scene.collection.objects.link(o)
    for m in b.modifiers:
        n=o.modifiers.new(m.name,m.type)
        for p in m.bl_rna.properties:
            if not p.is_readonly and p.identifier not in('name',):
                try:setattr(n,p.identifier,getattr(m,p.identifier))
                except Exception:pass
    return o
def birles(L,ad):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();o=bpy.context.object;o.name=ad;return o
def M_(ad,*a,**k):
    m=bpy.data.materials.get(ad);return m or mal(ad,*a,**k)
def cilek_():
    m=M_('cilek',(.47,.004,.012),.24,.32,(1,.1,.08),.04,coat=.5,spec=.5);t=M_('cekirdek',(.78,.5,.1),.35);y=M_('yaprak',(.09,.24,.03),.5,.15,(.4,1,.2),.02)
    # profil: uç aşağıda (z=0) → tepe
    def pr(u):return .155*math.sin(math.pi*min(1,u*.93+.02)**.62)**.8 if u>0 else 0
    H=.36;N=64;K=48;V=[];F=[];SD=[]
    for r in range(9):
        u=.1+r*.093;n=max(4,round(2*math.pi*pr(u)/.062))
        for j in range(n):SD.append((u,2*math.pi*(j+(r%2)*.5)/n))
    SP=[Vector((pr(u)*math.cos(a),pr(u)*math.sin(a),u*H)) for u,a in SD]
    for i in range(K+1):
        u=i/K
        for j in range(N):
            a=2*math.pi*j/N;p=Vector((pr(u)*math.cos(a)*(1+.05*math.sin(a*2)),pr(u)*math.sin(a),u*H));d=min((p-q).length for q in SP);k=max(0,1-d/.024);p-=Vector((math.cos(a),math.sin(a),0))*.013*k*k*(3-2*k);V.append(p)
    for i in range(K):
        for j in range(N):F.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
    F.append(tuple(K*N+j for j in range(N)));F.append(tuple(reversed(range(N))));L=[obj('c',V,F,m)]
    for (u,a),q in zip(SD,SP):
        e=kure('s',(0,0,0),.0085,t,8,6,(1,.62,1.5));n=Vector((math.cos(a),math.sin(a),-.15));e.location=q-n*.007;e.rotation_euler=(0,0,a)
        L.append(e)
    for j in range(9):
        a=2*math.pi*j/9+.1*math.sin(j*5);V=[];F=[]
        for i in range(9):
            s_=i/8;w=.03*math.sin(math.pi*min(1,s_*.86+.12))**.8;r=.012+s_*.135;z=H-.004+.045*math.sin(s_*2.6)-.05*s_*s_*(1+.5*math.sin(j*3))
            for k in(-1,0,1):V.append((r*math.cos(a)-k*w*math.sin(a),r*math.sin(a)+k*w*math.cos(a),z+(.008 if k else 0)))
        for i in range(8):
            for k in(0,1):F.append((i*3+k,i*3+k+1,i*3+k+4,i*3+k+3))
        L.append(obj('y',V,F,y))
    st=kure('sap',(0,0,H+.03),.011,y,10,8,(1,1,3.4));L.append(st)
    for o in L:o.data.transform(o.matrix_world if o.parent is None else o.matrix_world);o.matrix_world=Matrix()
    return birles(L,'cilek')
def ahu_():
    m=M_('ahu',(.5,.008,.05),.3,.6,(1,.12,.2),.035,coat=.35,spec=.5);L=[]
    for r in range(6):
        u=r/5;z=.02+.17*u;R=.082*math.sqrt(max(.05,1-(.62*u+.0)**2*1.5));n=max(3,round(2*math.pi*R/.046))
        for j in range(n):
            a=2*math.pi*(j+(r%2)*.5)/n;L.append(kure('d',(R*math.cos(a),R*math.sin(a),z),.0285,m,14,10))
    L.append(kure('d',(0,0,.205),.028,m,14,10));L.append(kure('d',(0,0,.1),.075,m,16,12,(1,1,1.2)))
    for o in L:o.data.transform(Matrix.Translation(o.location)@Matrix.Diagonal((*o.scale,1)));o.location=(0,0,0);o.scale=(1,1,1)
    return birles(L,'ahu')
def mersin_():
    m=M_('mersin',(.028,.04,.15),.5,.12,(.4,.4,1),.02,spec=.35)
    n=m.node_tree;p=n.nodes['Principled BSDF']
    if not n.nodes.get('lk'):
        t=n.nodes.new('ShaderNodeTexNoise');t.name='lk';t.inputs['Scale'].default_value=9;t.inputs['Detail'].default_value=5;r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.36;r.color_ramp.elements[1].position=.66;r.color_ramp.elements[0].color=(.012,.018,.075,1);r.color_ramp.elements[1].color=(.12,.16,.36,1);c=n.nodes.new('ShaderNodeTexCoord');n.links.new(c.outputs['Object'],t.inputs['Vector']);n.links.new(t.outputs['Fac'],r.inputs['Fac']);n.links.new(r.outputs['Color'],p.inputs['Base Color'])
    V=[];F=[];N=40;K=28;R=.075
    for i in range(K+1):
        a=math.pi*i/K
        for j in range(N):
            t=2*math.pi*j/N;r=R*math.sin(a);z=-R*.9*math.cos(a)+R*.9
            if i>K-6:q=(i-(K-6))/6;tac=max(0,math.cos(t*2.5))**2;r=R*math.sin(math.pi*(K-6)/K)*(1-.75*q);z=R*.9-R*.9*math.cos(math.pi*(K-6)/K)+(.016*tac*math.sin(math.pi*min(1,q*1.6))-.02*q)
            V.append((r*math.cos(t),r*math.sin(t),z))
    for i in range(K):
        for j in range(N):F.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
    F.append(tuple(K*N+j for j in range(N)));return obj('mersin',V,F,m)
def nane_():
    y=M_('nane',(.1,.33,.05),.42,.25,(.5,1,.2),.02,spec=.4);V=[];F=[];N=16;K=10
    for i in range(N+1):
        s_=i/N;w=.062*math.sin(math.pi*s_**.8)**.75*(1+.09*math.sin(s_*42))
        for k in range(K+1):
            q=k/K*2-1;V.append((q*w,s_*.22,.05*math.sin(s_*2.4)+abs(q)*w*.42-.006*math.cos(s_*30+abs(q)*7)*abs(q)))
    for i in range(N):
        for k in range(K):F.append((i*(K+1)+k,i*(K+1)+k+1,(i+1)*(K+1)+k+1,(i+1)*(K+1)+k))
    o=obj('nane',V,F,y);sl=o.modifiers.new('k','SOLIDIFY');sl.thickness=.005;return o
def makaron_(ad,renk,ic):
    m=M_('mk'+ad,renk,.62,.25,(1,.8,.6),.03,spec=.3,bump=(70,.12,.004));d=M_('mi'+ad,ic,.5,.3,(1,.8,.6),.03);R=.15;L=[]
    for yon in(1,-1):
        P=[(0,.028),(R*.93,.028),(R*.985,.034),(R*1.0,.05),(R*.97,.062),(R*.985,.07)]+[(R*.985*math.cos(a)**.55 if a<1.57 else 0,.07+.062*math.sin(a)) for a in [math.pi/2*i/16 for i in range(1,17)]]
        sd=3.1 if yon>0 else 8.7
        def f(t,i,r,z,sd=sd):
            if 1<=i<=4:r+=.0095*noise.noise(Vector((math.cos(t)*9+sd,math.sin(t)*9,z*60)))+.004*noise.noise(Vector((math.cos(t)*26,math.sin(t)*26,z*90+sd)))
            return r,z
        o=torna('mk',P,m,140,f)
        if yon<0:o.data.transform(Matrix.Scale(-1,4,(0,0,1)));o.data.flip_normals()
        L.append(o)
    P=[(0,-.032),(R*.86,-.032),(R*.93,0),(R*.86,.032),(0,.032)];L.append(torna('mi',P,d,64));return birles(L,'mk'+ad)
def sik_(m=None,uc=9,boy=.2,R=.125):
    # krema gülü: yıldız uçlu sıkma, yukarı daralan sarmal
    V=[];F=[];N=108;K=60
    for i in range(K+1):
        u=i/K;r=R*(1-u)**.62*(1+.2*math.sin(min(1,u*3.2)*math.pi))+.0015;z=boy*u**1.08;dn=u*3.3
        for j in range(N):
            t=2*math.pi*j/N;y=abs(math.sin((t+dn)*uc/2))**.75;rr=r*(.76+.27*y)*(1+.05*math.sin(t-u*13));V.append((rr*math.cos(t),rr*math.sin(t),z+.007*math.sin(t-u*13)*(1-u)))
    for i in range(K):
        for j in range(N):F.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
    F.append(tuple(K*N+j for j in range(N)));return obj('sik',V,F,m)
def gul_(ad,renk):
    m=M_('gl'+ad,renk,.5,.4,(1,.7,.55),.035,spec=.35);L=[];rnd=random.Random(5);al=2.39996;n=21
    for p in range(n):
        q=p/(n-1);V=[];F=[];A=14;B=12;a0=p*al+rnd.uniform(-.15,.15);R0=.02+.108*q**.9;W=(.055+.125*q**.8);H=.13+.035*math.sin(q*2.6)-.04*q;eg=(-.16+1.12*q**1.35)
        for i in range(B+1):
            s_=i/B
            for k in range(A+1):
                h=k/A*2-1;gen=W*(.42+.62*math.sin(math.pi*min(1,s_*.72+.1)))*(1-.32*s_**5*abs(h)**1.5);yay=h*gen/max(.028,R0*.72+.02);rr=R0*.35+(R0*.65)*s_**.7+eg*.075*s_**2+(.03*q*s_**7);z=.012+H*s_*(1-.1*abs(h)**2.2)-(.028*q*s_**8)+.004*math.sin(h*5+p*2)*s_**3*q
                V.append((rr*math.cos(a0+yay*.55),rr*math.sin(a0+yay*.55),z))
        for i in range(B):
            for k in range(A):F.append((i*(A+1)+k,i*(A+1)+k+1,(i+1)*(A+1)+k+1,(i+1)*(A+1)+k))
        L.append(obj('p',V,F,m))
    L.append(kure('t',(0,0,.06),.03,m,14,10,(1,1,2)))
    L[-1].data.transform(Matrix.Translation((0,0,.06))@Matrix.Diagonal((1,1,2,1)));L[-1].location=(0,0,0);L[-1].scale=(1,1,1)
    o=birles(L,'gul'+ad);s_=o.modifiers.new('k','SOLIDIFY');s_.thickness=.0065;s_.offset=0;u=o.modifiers.new('u','SUBSURF');u.levels=u.render_levels=1;return o
def gulyap_(renk=(.16,.3,.12)):
    m=M_('gy',renk,.5,.2,(.5,1,.3),.02);V=[];F=[];N=14;K=8
    for i in range(N+1):
        s_=i/N;w=.07*math.sin(math.pi*s_**.7)**.85
        for k in range(K+1):
            q=k/K*2-1;V.append((q*w,s_*.21,.045*math.sin(s_*2.7)+abs(q)*w*.35-(.012 if k==K//2 else 0)))
    for i in range(N):
        for k in range(K):F.append((i*(K+1)+k,i*(K+1)+k+1,(i+1)*(K+1)+k+1,(i+1)*(K+1)+k))
    o=obj('gy',V,F,m);s_=o.modifiers.new('k','SOLIDIFY');s_.thickness=.007;u=o.modifiers.new('u','SUBSURF');u.levels=u.render_levels=1;return o
def visne_():
    m=M_('visne',(.3,.0,.012),.07,.35,(1,.05,.05),.05,coat=.9,spec=.6);y=M_('sapv',(.2,.22,.04),.45);V=[];F=[];N=40;K=26;R=.088
    for i in range(K+1):
        a=math.pi*i/K
        for j in range(N):
            t=2*math.pi*j/N;q=max(0,1-a/.42);V.append((R*math.sin(a)*math.cos(t),R*math.sin(a)*math.sin(t),R*(math.cos(a)-.42*q*q)+R*.95))
    for i in range(K):
        for j in range(N):F.append((i*N+j,(i+1)*N+j,(i+1)*N+(j+1)%N,i*N+(j+1)%N))
    L=[obj('v',V,F,m)];V=[];F=[];n=14;M=8
    for i in range(n+1):
        s_=i/n;x=.1*s_*s_;z=R*1.45+s_*.27;r=.0062+(.005*max(0,s_-.88)/.12)
        for j in range(M):
            t=2*math.pi*j/M;V.append((x+r*math.cos(t),r*math.sin(t),z))
    for i in range(n):
        for j in range(M):F.append((i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j))
    F.append(tuple(n*M+j for j in range(M)));L.append(obj('s',V,F,y));return birles(L,'visne')
MK=[('p',(.86,.4,.46),(.97,.86,.82)),('f',(.47,.6,.25),(.93,.92,.76)),('l',(.93,.76,.3),(.98,.94,.8)),('v',(.62,.5,.78),(.95,.9,.95)),('k',(.2,.085,.045),(.42,.2,.1))]
def yer_ver(k,tur):
    R,z0,h=KAT[k];T=z0+h;rnd=random.Random({'A':11,'B':23,'C':5}[k]+len(tur)*7);bas,son=math.radians(28),math.radians(262)
    if tur=='mey':
        n={'A':9,'B':6,'C':3}[k];ic=.7 if k!='C' else .5
        for j in range(n):
            a=bas+(son-bas)*(j+.5)/n;r=R*ic*(1+rnd.uniform(-.05,.06));yat=j%3!=1
            if k=='C' and j==1:yat=False
            if yat:yo=a+rnd.uniform(-.7,.7)+math.pi*.5*(1 if j%2 else -1);yonelt(kop('ck',cilek_),(r*math.cos(a)-.16*math.cos(yo),r*math.sin(a)-.16*math.sin(yo),T+.135),(math.cos(yo),math.sin(yo),.08),rnd.uniform(0,6),rnd.uniform(.92,1.06))
            else:yonelt(kop('ck',cilek_),(r*math.cos(a),r*math.sin(a),T+.345),(.12*math.cos(a),.12*math.sin(a),-1),rnd.uniform(0,6),1.0)
        m={'A':13,'B':9,'C':4}[k]
        for j in range(m):
            a=bas-.1+(son-bas+.25)*(j+.5)/m;ii=j%2;r=R*(ic+(.2 if ii else -.235))*(1+rnd.uniform(-.03,.03))
            if k=='C':r=R*(.72 if ii else .1)
            if ii:yonelt(kop('ah',ahu_),(r*math.cos(a),r*math.sin(a),T),(rnd.uniform(-.2,.2),rnd.uniform(-.3,.1),1),rnd.uniform(0,6),1)
            else:
                yo=rnd.uniform(0,6.28);yonelt(kop('ah',ahu_),(r*math.cos(a)-.1*math.cos(yo),r*math.sin(a)-.1*math.sin(yo),T+.085),(math.cos(yo),math.sin(yo),.05),rnd.uniform(0,6),.98)
        m={'A':17,'B':10,'C':5}[k]
        for j in range(m):
            a=bas-.2+(son-bas+.42)*(j+.5)/m;r=R*(ic+rnd.choice([.03,.215,-.13,-.3]))
            if k=='C':r=R*rnd.uniform(.3,.8)
            yonelt(kop('ym',mersin_),(r*math.cos(a),r*math.sin(a),T),(rnd.uniform(-.7,.7),-rnd.uniform(.1,.9),1),rnd.uniform(0,6),rnd.uniform(.86,1.08))
        m={'A':7,'B':5,'C':3}[k]
        for j in range(m):
            a=bas+(son-bas)*(j+.8)/m;r=R*(ic+(.13 if j%2 else -.08));y=a+rnd.uniform(-1,1);yonelt(kop('nn',nane_),(r*math.cos(a),r*math.sin(a),T+.13),(-.55*math.cos(y),-.55*math.sin(y),1),rnd.uniform(0,6),rnd.uniform(.9,1.15))
    elif tur=='mak':
        m={'A':7,'B':5,'C':3}[k];ol={'A':1.12,'B':.98,'C':.82}[k];K=krema()
        for j in range(m):
            a=bas+(son-bas)*(j+.5)/m;r=R*.7;ad=MK[(j*2+{'A':0,'B':1,'C':3}[k])%5]
            egim=.42;yonelt(kop('mk'+ad[0],lambda ad=ad:makaron_(*ad)),(r*math.cos(a),r*math.sin(a),T+.142*ol),(math.cos(a)*.75+rnd.uniform(-.1,.1),math.sin(a)*.4-.72,egim),rnd.uniform(0,6),ol)
        for j in range(m+1):
            a=bas+(son-bas)*(j)/m;r=R*(.72 if k!='C' else .66);yonelt(kop('sk',lambda:sik_(K)),(r*math.cos(a),r*math.sin(a),T-.01),(0,0,1),j*1.7,ol*(.98 if k!='C' else .8))
        for j in range({'A':14,'B':9,'C':5}[k]):
            a=bas-.15+(son-bas+.3)*rnd.random();r=R*rnd.uniform(.3,.5);kure('i',(r*math.cos(a),r*math.sin(a),T+.018),rnd.uniform(.016,.026),M_('inci',(.93,.86,.74),.18,coat=.6,spec=.7,met=.35),16,10)
    elif tur=='gul':
        G=[('a',(.9,.5,.5)),('b',(.93,.84,.74)),('c',(.72,.13,.22))]
        L={'A':[(118,.62,1.9,0),(158,.66,2.15,1),(200,.64,2.35,2),(236,.72,1.95,0),(262,.8,1.35,1),(82,.68,1.55,2),(182,.24,1.6,0)],'B':[(125,.6,1.55,1),(172,.6,1.85,2),(222,.66,1.65,0),(80,.62,1.25,0),(258,.74,1.1,1)],'C':[(110,.45,1.15,2),(178,.5,1.4,0),(240,.56,1.15,1)]}[k]
        for j,(d,rr,ol,g_) in enumerate(L):
            a=math.radians(d);r=R*rr;yonelt(kop('gl'+G[g_][0],lambda g_=g_:gul_(*G[g_])),(r*math.cos(a),r*math.sin(a),T+.015),(.3*math.cos(a),.3*math.sin(a)-.5,1),j*2.1,ol)
            for q in(-1,1):
                b=a+q*(.55*ol/2)/max(.35,rr);yonelt(kop('gy',gulyap_),(r*1.0*math.cos(b),r*1.0*math.sin(b),T+.03),(math.cos(b)*.2,-.35,1),b-1.57+q*.7,ol*.62)
        for j in range({'A':11,'B':8,'C':5}[k]):
            a=math.radians(rnd.uniform(60,285));r=R*rnd.uniform(.35,.9);kure('i',(r*math.cos(a),r*math.sin(a),T+.02),rnd.uniform(.018,.03),M_('inci2',(.95,.93,.9),.16,.2,coat=.7,spec=.6),18,12)
    elif tur in('kre','vis'):
        n={'A':15,'B':11,'C':7}[k];ol={'A':1.2,'B':1.1,'C':.95}[k];r=R*{'A':.815,'B':.77,'C':.66}[k];K=krema()
        for j in range(n):
            a=2*math.pi*(j+.25)/n;o=yonelt(kop('sk',lambda:sik_(K)),(r*math.cos(a),r*math.sin(a),T-.012),(0,0,1),j*1.31,ol)
            if tur=='vis':o.is_holdout=True
            if j%2==0 and not(n%2 and j==n-1):
                v=yonelt(kop('vs',visne_),(r*math.cos(a),r*math.sin(a),T+.125*ol),(.1*math.cos(a),.1*math.sin(a),1),a+rnd.uniform(-.8,.8),1)
                if tur=='kre':v.visible_camera=False   # gölgesi krema katmanında, kendisi ayrı katmanda
    return T
def kabuk_(n,c,p,r,KEK,kek):
    # katların alt ve üst kenarında ince pişme çizgisi + küçük gözenekler
    N=n.nodes;Y=n.links.new
    def mt(op,a=None,b=None):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,b)):
            if v is None:continue
            if isinstance(v,(int,float)):q.inputs[i].default_value=v
            else:Y(v,q.inputs[i])
        return q.outputs[0]
    def kar_(f,a,b):
        q=N.new('ShaderNodeMix');q.data_type='RGBA';Y(f,q.inputs[0])
        for i,v in((6,a),(7,b)):
            if isinstance(v,tuple):q.inputs[i].default_value=(*v,1)
            else:Y(v,q.inputs[i])
        return q.outputs[2]
    x=N.new('ShaderNodeSeparateXYZ');Y(c.outputs['Object'],x.inputs[0]);t2=N.new('ShaderNodeTexNoise');t2.inputs['Scale'].default_value=16;t2.inputs['Detail'].default_value=4;Y(c.outputs['Object'],t2.inputs['Vector'])
    z=mt('ADD',x.outputs[2],mt('MULTIPLY',mt('SUBTRACT',t2.outputs['Fac'],.5),.022));e=None
    for s_ in(0,.19,.265,.455,.53,.72):
        d=mt('ABSOLUTE',mt('SUBTRACT',z,s_));e=d if e is None else mt('MINIMUM',e,d)
    kb=mt('SUBTRACT',1,mt('DIVIDE',e,.017));kb=mt('MAXIMUM',kb,0);kb=mt('MULTIPLY',mt('POWER',kb,.7),.8)
    v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=62;Y(c.outputs['Object'],v.inputs['Vector']);g=mt('MULTIPLY',mt('LESS_THAN',v.outputs['Distance'],.17),mt('GREATER_THAN',t2.outputs['Fac'],.47))
    v2=N.new('ShaderNodeTexVoronoi');v2.inputs['Scale'].default_value=128;Y(c.outputs['Object'],v2.inputs['Vector']);g2=mt('MULTIPLY',mt('LESS_THAN',v2.outputs['Distance'],.2),.6);g=mt('MAXIMUM',g,g2)
    k1=kar_(mt('MULTIPLY',g,.62),r.outputs['Color'],tuple(x_*.3 for x_ in KEK));k2=kar_(kb,k1,{'van':(.42,.17,.035),'kak':(.035,.012,.006),'kad':(.13,.006,.008)}[kek]);Y(k2,p.inputs['Base Color'])
def meyve_(ad,D):
    # kesit: ortası açık, kenarı koyu (yerel birim küre)
    m=bpy.data.materials.get(ad)
    if m:return m
    m=mal(ad,(.5,.01,.02),.2,.25,(1,.2,.15),.02,coat=.55);n=m.node_tree;N=n.nodes;Y=n.links.new;p=N['Principled BSDF'];c=N.new('ShaderNodeTexCoord');x=N.new('ShaderNodeSeparateXYZ');Y(c.outputs['Object'],x.inputs[0]);cb=N.new('ShaderNodeCombineXYZ');Y(x.outputs[0],cb.inputs[0]);Y(x.outputs[2],cb.inputs[1])
    u=N.new('ShaderNodeVectorMath');u.operation='LENGTH';Y(cb.outputs[0],u.inputs[0]);t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=5;t.inputs['Detail'].default_value=5;Y(c.outputs['Object'],t.inputs['Vector']);a=N.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.42;Y(t.outputs['Fac'],a.inputs[0]);b=N.new('ShaderNodeMath');b.operation='SUBTRACT';Y(u.outputs['Value'],b.inputs[0]);b.inputs[1].default_value=.21;Y(b.outputs[0],a.inputs[2])
    r=N.new('ShaderNodeValToRGB');E=r.color_ramp.elements
    while len(E)<len(D):E.new(.5)
    for e,(q,k) in zip(E,D):e.position=q;e.color=(*k,1)
    Y(a.outputs[0],r.inputs['Fac']);Y(r.outputs['Color'],p.inputs['Base Color']);return m
CKES=[(0,(.95,.66,.56)),(.24,(.94,.5,.4)),(.46,(.87,.22,.15)),(.72,(.66,.035,.03)),(.95,(.42,.006,.012))]
def dilim_(kek,ic,krem=True,akit_=None,sadece=None):
    # ucu solda, kesik yüzü bize bakan dilim; yerel: uç (0,0), x boyunca uzar
    OL_=.86;AC=math.radians(34);B=[];KEK={'van':(.97,.72,.35),'kak':(.1,.034,.014),'kad':(.36,.012,.018)}[kek];RL=1.0
    kk=M_('kek'+kek,KEK,.92,.12,(1,.7,.4),.02,spec=.12)
    n=kk.node_tree;p=n.nodes['Principled BSDF']
    if not n.nodes.get('gz'):
        c=n.nodes.new('ShaderNodeTexCoord');t=n.nodes.new('ShaderNodeTexNoise');t.name='gz';t.inputs['Scale'].default_value=30;t.inputs['Detail'].default_value=9;t.inputs['Roughness'].default_value=.72;v=n.nodes.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=34;r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.33;r.color_ramp.elements[1].position=.64;r.color_ramp.elements[0].color=(*[x*.8 for x in KEK],1);r.color_ramp.elements[1].color=(*[min(1,x*1.1) for x in KEK],1);b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.85;b.inputs['Distance'].default_value=.02;mx=n.nodes.new('ShaderNodeMath');mx.operation='MULTIPLY_ADD';mx.inputs[1].default_value=1.0;mt=n.nodes.new('ShaderNodeMath');mt.operation='MINIMUM';mt.inputs[1].default_value=.32
        n.links.new(c.outputs['Object'],t.inputs['Vector']);n.links.new(c.outputs['Object'],v.inputs['Vector']);n.links.new(t.outputs['Fac'],r.inputs['Fac']);n.links.new(r.outputs['Color'],p.inputs['Base Color']);n.links.new(v.outputs['Distance'],mt.inputs[0]);n.links.new(mt.outputs[0],mx.inputs[0]);n.links.new(t.outputs['Fac'],mx.inputs[2]);n.links.new(mx.outputs[0],b.inputs['Height']);n.links.new(b.outputs['Normal'],p.inputs['Normal'])
        kabuk_(n,c,p,r,KEK,kek)
    IC={'cil':(.95,.9,.84),'cik':(.1,.032,.014),'fis':(.42,.5,.16),'fra':(.5,.02,.11)}[ic];im=M_('ic'+ic,IC,.34,.3,(1,.7,.5),.03,coat=.15)
    KATM=[('k',.0,.19),('i',.19,.265),('k',.265,.455),('i',.455,.53),('k',.53,.72)];L=[]
    def yuz(yon,z0,z1,m,dal,siskin,ad):
        # yon -1: ön yüz (açı -AC/2), +1: arka yüz
        V=[];F=[];U=150;W=max(6,int((z1-z0)*110));a=yon*AC/2;nx,ny=(math.sin(a),-math.cos(a)) if yon<0 else(-math.sin(a),math.cos(a))
        for i in range(W+1):
            q=i/W;z=z0+(z1-z0)*q
            for k in range(U+1):
                r=.0+RL*k/U*.955;d=noise.noise(Vector((r*9+z0*40,z*16,yon)))*dal+noise.noise(Vector((r*34,z*46,yon+3)))*dal*.6+siskin*math.sin(math.pi*q)
                V.append((r*math.cos(a)+nx*d,r*math.sin(a)+ny*d,z+(noise.noise(Vector((r*6+z0*9,yon*2,1)))*.012 if 0<z<.71 else 0)))
        for i in range(W):
            for k in range(U):
                f=(i*(U+1)+k,i*(U+1)+k+1,(i+1)*(U+1)+k+1,(i+1)*(U+1)+k);F.append(f if yon<0 else f[::-1])
        o=obj(ad,V,F,m);L.append(o);return nx,ny,a
    rnd=random.Random(3)
    for t,z0,z1 in KATM:
        for yon in(-1,1):
            nx,ny,a=yuz(yon,z0,z1,kk if t=='k' else im,.013 if t=='k' else .006,-.004 if t=='k' else .016,t)
            if t=='i' and yon<0:
                n_={'cil':8,'fra':9,'fis':70,'cik':0}[ic]
                for j in range(n_):
                    r=.09+.84*(j+rnd.uniform(.3,.7))/n_;z=(z0+z1)/2+rnd.uniform(-.004,.004)
                    if ic=='cil':
                        o=kure('cl',(0,0,0),1,meyve_('clk',CKES),40,24);ters=rnd.choice((-1,1));q=rnd.uniform(.22,.42)
                        for v_ in o.data.vertices:
                            v_.co.z*=(1-q*v_.co.x*ters)*(1 if v_.co.x*ters>-.75 else 1.02)
                        e=(rnd.uniform(.05,.066),.013,rnd.uniform(.0275,.0325))
                    elif ic=='fra':
                        o=kop('fr',ahu_);k_=rnd.uniform(.36,.41);yo=rnd.choice((-1,1));b_=rnd.uniform(-.25,.25)
                        L.append(yonelt(o,(r*math.cos(a)+nx*.004-yo*.034*math.cos(a),r*math.sin(a)+ny*.004-yo*.034*math.sin(a),z-.002),(yo*math.cos(a),yo*math.sin(a),b_*.3),rnd.uniform(0,6),k_));continue
                    else:o=kure('fs',(0,0,0),1,M_('fsk',(.2,.34,.05),.6) if j%4 else M_('fsk2',(.36,.2,.07),.6),7,5);s_=rnd.uniform(.006,.0135);e=(s_,s_*.8,s_*.8);z=rnd.uniform(z0+.008,z1-.008);r=rnd.uniform(.05,.94)
                    o.scale=e;o.location=(r*math.cos(a)+nx*.0175,r*math.sin(a)+ny*.0175,z);o.rotation_euler=(rnd.uniform(-.06,.06),rnd.uniform(-.22,.22),a);L.append(o)
    # krema kabuğu: üst ve dış yay
    K=krema();S=[];U=60;ust=.725;kal=.05
    def dilimkati(z0,z1,r0,r1,m,ad,tas=0.0,yuv=.022,gur=.004):
        V=[];F=[];P=[]
        kn=[(r0,z0),(r1,z0)]+[(r1,z0+(z1-yuv-z0)*i/12) for i in range(1,13)]+[(r1-yuv+yuv*math.cos(b),z1-yuv+yuv*math.sin(b)) for b in [math.pi/2*i/6 for i in range(1,7)]]+[(r0+(r1-yuv-r0)*(1-i/24),z1) for i in range(1,25)]
        for j in range(U+1):
            a=-AC/2-tas/max(.3,r1)+(AC+2*tas/max(.3,r1))*j/U
            for (r,z) in kn:V.append((r*math.cos(a)*(1+.004*noise.noise(Vector((r*5,z*9,a*6)))),r*math.sin(a),z+(gur*noise.noise(Vector((r*math.cos(a)*4,r*math.sin(a)*4,2)))*min(1,r*3)if z>z1-.001 else 0)))
        n_=len(kn)
        for j in range(U):
            for i in range(n_):F.append((j*n_+i,j*n_+(i+1)%n_,(j+1)*n_+(i+1)%n_,(j+1)*n_+i))
        F.append(tuple(range(n_-1,-1,-1)));F.append(tuple(U*n_+i for i in range(n_)));o=obj(ad,V,F,m);return o
    S.append(dilimkati(.718,.775,0.0,1.0,K,'ustk'));S.append(dilimkati(0,.775,.95,1.0,K,'yan'));AK=[]
    if akit_:
        m=M_('akt',{'cik':(.045,.014,.006),'kar':(.52,.2,.03),'ahu':(.5,.012,.045)}[akit_],.13,0 if akit_=='cik' else .25,(1,.4,.2),.05,coat=.7);AK.append(dilimkati(.772,.806,0.0,1.022,m,'ak',.004,.016,0))
        for j,(d,u) in enumerate([(-15,.3),(-8.5,.16),(-1.5,.38),(5.5,.2),(12.5,.28)]):
            a=math.radians(d);w=.036+.006*(j%2);V=[];F=[];M=16;n_=14
            for i in range(n_+1):
                q=i/n_;z=.8-u*q;ww=w*(1.25-.4*min(1,q*2.2))*(1 if q<.86 else math.sqrt(max(0,1-((q-.86)/.145)**2)))*(1+.22*max(0,q-.5)*2)
                for b in range(M):
                    t=2*math.pi*b/M;V.append(((1.012+ww*.55*math.cos(t))*math.cos(a)-ww*math.sin(t)*math.sin(a),(1.012+ww*.55*math.cos(t))*math.sin(a)+ww*math.sin(t)*math.cos(a),z))
            for i in range(n_):
                for b in range(M):F.append((i*M+b,i*M+(b+1)%M,(i+1)*M+(b+1)%M,(i+1)*M+b))
            AK.append(obj('dm',V,F,m))
    MT=Matrix.Translation((1.62-.40,-1.15-.03,.042))@Matrix.Rotation(math.radians(6),4,'Z')@Matrix.Scale(OL_,4)
    bpy.context.view_layer.update()
    for o in L+S+AK:o.matrix_world=MT@o.matrix_world.copy() if o.name[:2] in('cl','fr','fs') else MT
    return L,S,AK
