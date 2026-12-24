"""saatci: saatin katmanları, dik izdüşüm (orto). python uret/saat.py <katman,…> <px/birim> <spp> -> /tmp/ey/yp/saat/<ad>.png
eğik katmanlar (34°): kapak conta kasa kopru levha kadran cam milu mila ; tepeden dokular: carkA..carkF akrep yelkovan saniye"""
import bpy,sys,math
from mathutils import Vector
K='/tmp/ey/yp/saat/';ADLAR=sys.argv[1].split(',');BR=float(sys.argv[2]);SPP=int(sys.argv[3]);EL=math.radians(34);PI=math.pi
def sifir():
    global S,C;bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
def nod(M):M.use_nodes=True;return M.node_tree,M.node_tree.links.new,M.node_tree.nodes['Principled BSDF']
def metal(renk,r=.22,an=0,dalga=0):
    M=bpy.data.materials.new('m');N,L,b=nod(M);b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=r
    if an:
        t=N.nodes.new('ShaderNodeTangent');t.direction_type='RADIAL';t.axis='Z';L(t.outputs[0],b.inputs['Tangent']);b.inputs['Anisotropic'].default_value=an
    if dalga:# ince fırça izi
        g=N.nodes.new('ShaderNodeTexCoord');m=N.nodes.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(dalga,1.2,1);n=N.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=14;n.inputs['Detail'].default_value=6;B=N.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=.10;B.inputs['Distance'].default_value=.004;L(g.outputs['Object'],m.inputs[0]);L(m.outputs[0],n.inputs['Vector']);L(n.outputs['Fac'],B.inputs['Height']);L(B.outputs[0],b.inputs['Normal'])
    return M
def duz(renk,r=.5,**k):
    M=bpy.data.materials.new('d');N,L,b=nod(M);b.inputs['Base Color'].default_value=(*renk,1);b.inputs['Roughness'].default_value=r
    for a,v in k.items():b.inputs[a].default_value=v
    return M
CELIK=(.80,.81,.84);PIRINC=(.88,.60,.24);MAVI=(.035,.075,.42)
def cevir(prof,M,n=192,loc=(0,0,0)):
    V=[];F=[];m=len(prof)
    for i in range(n):a=2*PI*i/n;V+=[(r*math.cos(a),r*math.sin(a),h) for r,h in prof]
    for i in range(n):
        for j in range(m-1):F.append((i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1))
    me=bpy.data.meshes.new('c');me.from_pydata(V,[],F);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];me.materials.append(M);o=bpy.data.objects.new('c',me);o.location=loc;C.objects.link(o);e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=math.radians(32);return o
def kutu(p,M,loc):# köşesi kırık disk/halka profili: [(r,z)…] keskin köşeleri .012 kır
    return cevir(p,M,loc=loc)
def levhaE(sekiller,h,M,z=0,pah=.010,loc=(0,0)):# 2B ana hat + delikler
    cu=bpy.data.curves.new('k','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=max(.0005,h/2-pah);cu.bevel_depth=pah;cu.bevel_resolution=2;cu.resolution_u=1
    for P in sekiller:
        sp=cu.splines.new('POLY');sp.points.add(len(P)-1);sp.use_cyclic_u=True
        for i,q in enumerate(P):sp.points[i].co=(q[0],q[1],0,1)
    o=bpy.data.objects.new('k',cu);o.location=(loc[0],loc[1],z);cu.materials.append(M);C.objects.link(o);return o
def daire(r,x=0,y=0,n=96):return [(x+r*math.cos(2*PI*i/n),y+r*math.sin(2*PI*i/n)) for i in range(n)]
def disli(r,n,d,sivri=0):
    P=[]
    for i in range(n):
        a=2*PI*i/n;w=2*PI/n
        P+=[(r*math.cos(a+w*q),r*math.sin(a+w*q)) if k==0 else ((r+d*k)*math.cos(a+w*q),(r+d*k)*math.sin(a+w*q)) for q,k in ([(0,0),(.30,0),(.36,.55),(.50,1),(.64,.55),(.70,0)] if not sivri else [(0,0),(.25,.1),(.80,1),(.86,1),(.70,.1),(.75,0)])]
    return P
def kollar(ri,ro,n,g):# kollar arası boşluklar
    H=[]
    for i in range(n):
        a0=2*PI*i/n;a1=2*PI*(i+1)/n;gi=math.asin(min(.9,g/2/ri));go=math.asin(g/2/ro);k=26
        H.append([(ro*math.cos(a0+go+(a1-a0-2*go)*t/k),ro*math.sin(a0+go+(a1-a0-2*go)*t/k)) for t in range(k+1)]+[(ri*math.cos(a1-gi-(a1-a0-2*gi)*t/k),ri*math.sin(a1-gi-(a1-a0-2*gi)*t/k)) for t in range(k+1)])
    return H
def yakut(x,y,z,r=.075):
    A=metal(PIRINC,.14);cevir([(r*1.75,-.05),(r*1.75,.006),(r*1.62,.016),(r*1.12,.012),(r*1.06,-.01)],A,48,(x,y,z));R=duz((.62,.008,.06),.04,**{'Coat Weight':1,'Specular IOR Level':.9});cevir([(r*1.07,-.02),(r*1.07,.004),(r*.86,.012),(r*.40,-.006),(r*.26,-.012),(r*.26,-.05)],R,48,(x,y,z));cevir([(0,.016),(r*.16,.014),(r*.22,.004),(r*.22,-.05)],metal(CELIK,.12),32,(x,y,z))
def vida(x,y,z,r=.085,a=.6,M=None):
    M=M or metal(MAVI,.16);cevir([(r*1.18,-.02),(r*1.18,.002),(r*1.03,-.012)],metal(CELIK,.2),40,(x,y,z));cevir([(0,.030),(r*.86,.030),(r*.98,.022),(r,.010),(r,-.03)],M,40,(x,y,z))
    me=bpy.data.meshes.new('y');w=r*.13;l=r*.9;c,s=math.cos(a),math.sin(a);me.from_pydata([(c*u-s*v,s*u+c*v,.0315) for u,v in ((-l,-w),(l,-w),(l,w),(-l,w))],[],[(0,1,2,3)]);me.materials.append(duz((.004,.005,.012),.6));o=bpy.data.objects.new('y',me);o.location=(x,y,z);C.objects.link(o)
def perla(M):# iç içe daire (perlaj) cilası
    N,L,b=nod(M);g=N.nodes.new('ShaderNodeTexCoord');m=N.nodes.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(5.2,5.2,5.2);v=N.nodes.new('ShaderNodeTexVoronoi');v.feature='F1';v.voronoi_dimensions='2D';v.inputs['Randomness'].default_value=.12;v.inputs['Scale'].default_value=1;w=N.nodes.new('ShaderNodeMath');w.operation='SINE';k=N.nodes.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=70;B=N.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=.32;B.inputs['Distance'].default_value=.004;L(g.outputs['Object'],m.inputs[0]);L(m.outputs[0],v.inputs['Vector']);L(v.outputs['Distance'],k.inputs[0]);L(k.outputs[0],w.inputs[0]);L(w.outputs[0],B.inputs['Height']);L(B.outputs[0],b.inputs['Normal']);return M
# çark yerleri: ad: (x, y, r, diş)  — hepsi iç yarıçap 1.6 içinde
CK=dict(A=(-.70,.62,.70,72),B=(.0,.0,.56,64),C=(.60,.50,.40,56),D=(.92,-.12,.36,50),E=(.62,-.72,.22,15),F=(-.28,-.96,.56,0))
def kur(ad):
    if ad=='kapak':
        kutu([(0,.10),(1.30,.10),(1.32,.085),(1.60,.085),(1.62,.10),(1.74,.10),(1.78,.07),(1.78,0),(1.72,-.03),(0,-.03)],metal(CELIK,.30,.75),(0,0,0))
        for i in range(6):a=PI/6+i*PI/3;me=levhaE([[(-.09,-.11),(.09,-.11),(.09,.11),(-.09,.11)]],.02,duz((.02,.02,.03),.5),.094);me.location=(1.62*math.cos(a),1.62*math.sin(a),.094);me.rotation_euler.z=a
    elif ad=='conta':
        bpy.ops.mesh.primitive_torus_add(major_radius=1.66,minor_radius=.052,major_segments=192,minor_segments=20);o=bpy.context.object;[setattr(p,'use_smooth',True) for p in o.data.polygons];o.data.materials.append(duz((.62,.02,.05),.36,**{'Coat Weight':.3}))
    elif ad=='kasa':
        P=metal(CELIK,.10);F=metal(CELIK,.27,.7)
        cevir([(1.68,-.30),(1.68,.24),(1.74,.26),(1.74,.30),(1.80,.30)],P);cevir([(1.80,.30),(1.90,.30),(1.95,.27)],F);cevir([(1.95,.27),(2.0,.20),(2.02,.08),(2.02,-.12),(1.97,-.26),(1.90,-.30),(1.68,-.30)],F)
        for sx in (-1,1):
            for sy in (-1,1):
                # boynuz: yandan eğri, üstten dar
                V=[];n=14
                for i in range(n+1):
                    t=i/n;y=1.50+.90*t;z=.20-.44*t*t;h=.20-.07*t;xo=1.36-.30*t**.55;w=(xo-.81)/2;x=.81+w
                    V+=[(sx*(x-w),sy*y,z-h),(sx*(x-w),sy*y,z-.02),(sx*(x-w+.03),sy*y,z),(sx*(x+w-.05),sy*y,z),(sx*(x+w),sy*y,z-.05),(sx*(x+w),sy*y,z-h)]
                Fc=[]
                for i in range(n):
                    for j in range(5):a=i*6+j;Fc.append((a,a+1,a+7,a+6))
                    Fc.append((i*6+5,i*6,i*6+6,i*6+11))
                Fc+=[tuple(range(n*6,n*6+6)),tuple(range(5,-1,-1))]
                me=bpy.data.meshes.new('b');me.from_pydata(V,[],Fc);me.update();me.materials.append(metal(CELIK,.20));me.materials.append(P);o=bpy.data.objects.new('b',me);C.objects.link(o);bm=o.modifiers.new('b','BEVEL');bm.width=.022;bm.segments=3;bm.limit_method='ANGLE';[setattr(p,'use_smooth',True) for p in me.polygons];o.modifiers.new('w','WEIGHTED_NORMAL')
                import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
        t=levhaE([disli(.235,34,.022)],.26,P,0,.008);t.rotation_euler=(0,PI/2,0);t.location=(2.21,0,-.01);k=cevir([(0,.0),(.17,0),(.215,-.02)],P,64);k.rotation_euler=(0,PI/2,0);k.location=(2.345,0,-.01);k=cevir([(.10,-.14),(.10,.1)],P,48);k.rotation_euler=(0,PI/2,0);k.location=(2.08,0,-.01)
    elif ad=='kopru':
        G=metal((.86,.86,.88),.24,0,60)
        # üç köprü: dış hat yay + iç oyuk
        def yay(r,a0,a1,k=40):return [(r*math.cos(math.radians(a0+(a1-a0)*i/k)),r*math.sin(math.radians(a0+(a1-a0)*i/k))) for i in range(k+1)]
        levhaE([yay(1.60,62,196)+[(-.62,-.12),(.02,.12),(.22,.62)]],.13,perla(G),0,.018)
        levhaE([yay(1.60,-62,56)+[(.40,.70),(.16,.06),(.28,-.52)]],.13,perla(metal((.86,.86,.88),.24)),0,.018)
        levhaE([yay(1.60,204,252)+[(-.40,-1.16),(-.12,-.98),(-.18,-.76),(-.46,-.76),(-.80,-.50)]],.13,perla(metal((.86,.86,.88),.24)),0,.018)
        for k in 'ABCDE':x,y,_,_=CK[k];yakut(x,y,.068)
        yakut(CK['F'][0],CK['F'][1],.068,.085)
        for x,y in ((-1.30,.40),(-.20,1.36),(1.18,.78),(1.36,-.40),(.82,-1.18),(-1.02,-1.02)):vida(x,y,.066,.10,x*3)
    elif ad=='levha':
        M=perla(metal((.84,.80,.72),.26));H=[daire(.30,-.98,-.84),daire(.20,1.24,.74,48),daire(.16,.02,1.30,48)]
        levhaE([daire(1.655,0,0,192)]+H,.12,M,0,.014)
        for k in 'ABCDEF':
            x,y,_,_=CK[k]
            if math.hypot(x+.98,y+.84)>.4:yakut(x,y,.062)
        for x,y in ((-1.36,.10),(1.42,-.02),(-.52,1.36),(.86,1.12),(.98,-1.12),(-.62,-1.36)):vida(x,y,.060,.085,y*2,metal(CELIK,.16))
        levhaE([disli(.30,30,.045)],.05,metal(PIRINC,.25),.092,.006,(-.02,-.0));levhaE([disli(.16,18,.04)],.05,metal(CELIK,.2),.092,.006,(.47,.20))
    elif ad=='kadran':
        M=metal((.82,.36,.22),.31,.84);cevir([(0,0),(1.665,0),(1.67,-.02),(1.67,-.06)],M);I=metal(CELIK,.08);W=duz((.10,.045,.035),.5)
        cevir([(0,.001),(0,.001)],M,8)
        for i in range(60):
            a=PI*i/30
            if i%5:
                o=levhaE([[(-.0055,-.045),(.0055,-.045),(.0055,.045),(-.0055,.045)]],.003,W,.002,.0006);o.location=(1.50*math.sin(a),1.50*math.cos(a),.002);o.rotation_euler.z=-a
            else:
                n=2 if i==0 else 1
                for s in ((-.052,.052) if n==2 else (0,)):
                    w=.034;l0=.205;P=[(-w,-l0),(w,-l0),(w,l0),(-w,l0)];o=levhaE([P],.06,I,.034,.016);o.location=(1.27*math.sin(a)+s*math.cos(a),1.27*math.cos(a)-s*math.sin(a),.034);o.rotation_euler.z=-a
        cevir([(.06,.0),(.06,.004)],I,32)
    elif ad=='cam':
        P=metal(CELIK,.07);cevir([(1.70,-.10),(1.70,.02),(1.735,.055),(1.80,.075),(1.93,.02),(1.985,-.06),(1.985,-.12),(1.70,-.12)],P)
        g=bpy.data.materials.new('g');N,L,b=nod(g);b.inputs['Base Color'].default_value=(1,1,1,1);b.inputs['Roughness'].default_value=0;b.inputs['IOR'].default_value=1.55;b.inputs['Transmission Weight'].default_value=1
        R=6.4;pr=[(1.70*i/24,math.sqrt(R*R-(1.70*i/24)**2)-math.sqrt(R*R-1.7**2)+.045) for i in range(25)];cevir(pr,g)
    elif ad in('milu','mila'):
        for k in 'ABCDEF':
            x,y,_,_=CK[k];cevir([(0,.24),(.022,.24),(.030,.225),(.030,.12),(.055,.10),(.055,0)] if ad=='milu' else [(.055,.02),(.055,-.09),(.030,-.10),(.030,-.22),(.02,-.24),(0,-.24)],metal(CELIK,.14),32,(x,y,0))
    elif ad=='ust':
        kur('kasa');n=len(C.objects);kur('kadran');[setattr(o.location,'z',o.location.z+.10) for o in list(C.objects)[n:]]
    elif ad=='ustcam':kur('cam')
    elif ad.startswith('kay'):# kay-<renk>-u|a : kayışın üst ya da alt yarısı
        _,rk,yr=ad.split('-');sg=1 if yr=='u' else -1;Z=lambda y:-.10-.022*(y-2.05)**2;W2=lambda y:.78-.13*min(1,(y-2.05)/3.6)
        if rk=='celik':
            y=2.44;i=0;A=[(x/20*.79,math.sqrt(2.05**2-(x/20*.79)**2)+.012) for x in range(-20,21)];levhaE([[(a,sg*b) for a,b in A]+[(.79,sg*2.27),(-.79,sg*2.27)]],.17,metal(CELIK,.28,0,40),Z(2.1),.03)
            while y<6.5:
                w=W2(y)
                for x0,x1,M in ((-w,-w*.52,metal(CELIK,.30,0,40)),(-w*.49,w*.49,metal(CELIK,.12)),(w*.52,w,metal(CELIK,.30,0,40))):
                    o=levhaE([[(x0+.03,-.125),(x1-.03,-.125),(x1-.03,.125),(x0+.03,.125)]],.17,M,0,.072);o.location=(0,sg*(y+(.0 if x0>-w*.5 and x0<0 else 0)),Z(y));o.rotation_euler.x=-sg*math.atan(.044*(y-2.05))
                y+=.335
            return
        R=dict(taba=((.36,.135,.045),(.85,.74,.55),.42),siyah=((.012,.012,.014),(.06,.06,.065),.40),lacivert=((.016,.034,.11),(.72,.66,.54),.44),kum=((.46,.33,.20),(.20,.10,.05),.85))[rk]
        V=[];nx,ny=48,170
        for j in range(ny+1):
            y=2.05+4.5*j/ny;w=W2(y)
            for i in range(nx+1):
                u=-1+2*i/nx;kp=(1-abs(u)**9)**.5 if abs(u)<1 else 0;y0=math.sqrt(2.05**2-(u*.78)**2)+.015;yy=y+(y0-2.05)*max(0,1-(y-2.05)/.5)**2;V.append((u*w,sg*yy,Z(y)-.09+.15*kp+.055*max(0,1-(u/.72)**2)**.7*max(0,1-(y-2.05)/2.6)-.020*math.exp(-((abs(u)*w-(w-.105))/.022)**2)))
        F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
        if sg<0:F=[f[::-1] for f in F]
        me=bpy.data.meshes.new('k');me.from_pydata(V,[],F);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];M=bpy.data.materials.new('deri');N,L,b=nod(M);b.inputs['Roughness'].default_value=R[2]
        g=N.nodes.new('ShaderNodeTexCoord');v=N.nodes.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=17 if rk!='kum' else 60;n=N.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=9;n.inputs['Detail'].default_value=10;L(g.outputs['Object'],v.inputs['Vector']);L(g.outputs['Object'],n.inputs['Vector'])
        B=N.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=.22;B.inputs['Distance'].default_value=.012;q=N.nodes.new('ShaderNodeMath');q.operation='MINIMUM';q.inputs[1].default_value=.14;L(v.outputs[0],q.inputs[0]);L(q.outputs[0],B.inputs['Height']);L(B.outputs[0],b.inputs['Normal'])
        c=N.nodes.new('ShaderNodeValToRGB');e=c.color_ramp.elements;e[0].position=.32;e[1].position=.70;e[0].color=(*[x*.84 for x in R[0]],1);e[1].color=(*[x*1.12 for x in R[0]],1);L(n.outputs['Fac'],c.inputs[0]);L(c.outputs[0],b.inputs['Base Color'])
        me.materials.append(M);o=bpy.data.objects.new('k',me);C.objects.link(o);T=duz(R[1],.7);y=2.02
        while y<6.5:
            for sx in (-1,1):bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1,location=(sx*(W2(y)-.105),sg*y,Z(y)+.052),scale=(.016,.052,.014));q=bpy.context.object;q.data.materials.append(T);[setattr(p,'use_smooth',True) for p in q.data.polygons]
            y+=.150
    elif ad.startswith('cark'):
        k=ad[4];x,y,r,n=CK[k];B=metal(PIRINC,.27);G=metal((.93,.72,.34),.2)
        if k=='A':levhaE([disli(r,n,.045),daire(.07)],.10,B,0,.010);cevir([(.52,.052),(.52,.075),(.50,.080),(.12,.080),(.11,.05)],metal(PIRINC,.22,.8));vida(0,0,.080,.15,.5)
        elif k in 'BCD':levhaE([disli(r,n,.042),daire(.045)]+kollar(.13,r-.10,5 if k=='B' else 4,.075),.045,B,0,.007);cevir([(.12,.022),(.12,.034),(.05,.036),(.045,.0)],G,48)
        elif k=='E':levhaE([disli(r-.05,15,.085,1),daire(.03)]+kollar(.07,r-.095,4,.035),.03,metal(CELIK,.2),0,.004)
        else:# balans + kıl yay
            levhaE([daire(r,0,0,160),daire(r-.085,0,0,160)],.07,B,0,.010);[levhaE([[(-r+.05,-.03),(r-.05,-.03),(r-.05,.03),(-r+.05,.03)]],.035,B,0,.006).__setattr__('rotation_euler',(0,0,i*PI/2)) for i in range(2)]
            for i in range(12):
                if i%3==0:continue
                a=PI*i/6;v=cevir([(0,.055),(.030,.055),(.034,.045),(.034,-.02)],G,24);v.rotation_euler=(0,PI/2,a);v.location=((r-.015)*math.cos(a),(r-.015)*math.sin(a),0)
            cu=bpy.data.curves.new('s','CURVE');cu.dimensions='3D';cu.bevel_depth=.0062;cu.bevel_resolution=2;sp=cu.splines.new('POLY');q=[(( .055+.0245*t)*math.cos(t*2*PI),(.055+.0245*t)*math.sin(t*2*PI)) for t in [i/60 for i in range(int(60*11.5))]];sp.points.add(len(q)-1);[setattr(sp.points[i],'co',(*p,.06,1)) for i,p in enumerate(q)];o=bpy.data.objects.new('s',cu);cu.materials.append(metal(MAVI,.18));C.objects.link(o);cevir([(0,.10),(.05,.10),(.055,.09),(.055,0)],metal(CELIK,.14),32)
    else:
        M=metal((.020,.050,.36),.13)
        if ad=='akrep':levhaE([[(-.050,-.22),(.050,-.22),(.078,.62),(0,.90),(-.078,.62)]],.040,M,0,.017);cevir([(0,.028),(.09,.028),(.10,.018),(.10,-.02)],M,48)
        elif ad=='yelkovan':levhaE([[(-.040,-.26),(.040,-.26),(.058,1.10),(0,1.40),(-.058,1.10)]],.036,M,0,.015);cevir([(0,.028),(.08,.028),(.09,.018),(.09,-.02)],M,48)
        else:R=metal(CELIK,.12);levhaE([[(-.013,-.42),(.013,-.42),(.007,1.46),(-.007,1.46)]],.018,R,0,.004);cevir([(0,.030),(.05,.030),(.06,.02),(.06,-.02)],R,40);levhaE([daire(.055,0,-.42,40)],.02,R,0,.006)
def isik(ust):
    W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;N=W.node_tree;bg=N.nodes['Background'];g=N.nodes.new('ShaderNodeTexCoord');s=N.nodes.new('ShaderNodeSeparateXYZ');r=N.nodes.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=.0;E[0].color=(.045,.075,.070,1);E[1].position=1;E[1].color=(.62,.63,.70,1);m=N.nodes.new('ShaderNodeMapRange');m.inputs[1].default_value=-.5;m.inputs[2].default_value=.9;N.links.new(g.outputs['Generated'],s.inputs[0]);N.links.new(s.outputs['Z'],m.inputs[0]);N.links.new(m.outputs[0],r.inputs[0]);N.links.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.55 if not ust else .85
    for p,h,e,sx,sy,c in (((-5,3.5,6),(0,0,0),250,3.0,4.2,(1,.97,.92)),((5.5,2.0,3.2),(0,0,0),150,1.2,5,(.88,.92,1)),((0,-7,2.4),(0,0,0),60,6,1.2,(1,.96,.95)),((0,6.5,4.5),(0,0,0),120,7,1.2,(.97,.97,1))):
        l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e*(1 if not ust else .7);l.color=c;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=(Vector(p)-Vector(h)).to_track_quat('Z','Y').to_euler();C.objects.link(o)
UST=lambda a:a[:3] in('kay','ust') or a.startswith('cark') or a in('akrep','yelkovan','saniye')
for ad in ADLAR:
    sifir();kur(ad);u=UST(ad);isik(u);c=bpy.data.cameras.new('c');c.type='ORTHO';o=bpy.data.objects.new('c',c);C.objects.link(o);S.camera=o
    if ad[:3]=='ust':en,boy=4.9,5.4;o.location=(0,0,10)
    elif ad[:3]=='kay':en,boy=1.8,4.6;o.location=(0,(4.2 if ad[-1]=='u' else -4.2),10)
    elif u:en=boy=3.2 if ad in('yelkovan','saniye') else (2.0 if ad=='akrep' else 1.62);o.location=(0,0,10)
    else:en,boy=5.2,4.0;o.location=(0,-20*math.cos(EL),20*math.sin(EL));o.rotation_euler=(PI/2-EL,0,0)
    c.ortho_scale=max(en,boy);r=S.render;r.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=10;r.film_transparent=True;S.cycles.film_transparent_glass=True;r.resolution_x=int(en*BR);r.resolution_y=int(boy*BR);S.view_settings.view_transform='Khronos PBR Neutral';S.view_settings.exposure=.0;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.filepath=K+ad+'.png';bpy.ops.render.render(write_still=True)
print('TAMAM')
