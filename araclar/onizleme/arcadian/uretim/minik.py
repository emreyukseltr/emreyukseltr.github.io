# alt çubuğun üç minyatürü. python minik.py <kapak|koltuk|pasta> <0 sönük|1 ışıklı> ornek en
import sys
NE,YAN,ORN,EN=sys.argv[1],sys.argv[2]=='1',int(sys.argv[3]),int(sys.argv[4])
K='/tmp/ey/arc/';exec(open(K+'plan.py').read().split('def yuvarlak(')[0].replace("yon,ISIK,ORN,EN=sys.argv[1],sys.argv[2].split(','),int(sys.argv[3]),int(sys.argv[4])","ISIK=[]"))
import numpy as np
random.seed(3)
ALT=mat('altin',(.90,.58,.22),1,.17);ALTM=mat('altinm',(.80,.50,.19),1,.33)
def torna(pr,m,yer=(0,0,0),seg=128,rot=None):
    n=len(pr);v=[(r*math.cos(i/seg*6.28318),r*math.sin(i/seg*6.28318),z) for i in range(seg) for r,z in pr];f=[(i*n+q,((i+1)%seg)*n+q,((i+1)%seg)*n+q+1,i*n+q+1) for i in range(seg) for q in range(n-1)]
    me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);o=koy(me,m,yer)
    if rot:o.rotation_euler=rot
    return o
def top_(r,yer,m,ol=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r,location=yer);o=bpy.context.object;o.scale=ol;o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    return o
def bagla(os_,yer,rot):
    e=bpy.data.objects.new('e',None);C.objects.link(e)
    for o in os_:o.parent=e
    e.location=yer;e.rotation_euler=rot
if NE=='kapak':
    torna([(0,.03),(.44,.03),(.50,.045),(.63,.075),(.655,.075),(.66,.066),(.64,.055),(.50,.02),(.40,0),(0,0)],ALT)
    R=.50;H=.44;P=[(0,H)]+[(R*math.sin(t),H*math.cos(t)) for t in np.linspace(.05,1.42,40)]+[(R*1.0,.045),(R*1.035,.035),(R*1.055,.018),(R*1.04,.0),(R*.99,.0),(R*.97,.03)]
    d=[torna(P,ALT),torna([(0,H+.075+.075),(.035,H+.148),(.062,H+.120),(.068,H+.092),(.052,H+.060),(.026,H+.045),(.022,H+.022),(.040,H+.006),(.052,H-.008)],ALT)]
    d+=[halka(R*.80,.0075,H*.60+.003,ALTM,(0,0)),halka(R*1.045,.012,.018,ALT,(0,0))]
    if YAN:
        bagla(d,(.10,.05,.44),(-.10,.30,0))
        import cv2
        from PIL import Image as PI
        kod=open(K+'masa.py').read();a=kod.index('def yemek(');b=kod.index('def kadeh(');TZ=.022;exec(kod[a:b]);yemek('meat-platter',0,-.02,.80,.3,.16)
        isik('POINT',(0,-.05,.34),2.2,(1,.60,.24),.08)
    else:bagla(d,(0,0,.075),(0,0,0))
    HD=(0,0,.36 if YAN else .30);GEN=1.62
if NE=='koltuk':
    KAD=mat('kad',(.30,.0025,.008),0,.62,kadife=.16);KAD.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.18;NA,NZ=360,26;A=2.05;ns=13
    v=[];f=[];SEC=44
    for i in range(NA+1):
        a=-A+2*A*i/NA;u=abs(a)/A;h=.98-.42*max(0,(u-.18)/.82)**1.5;g=abs(math.sin(math.pi*ns*i/NA))**.6;rr=.52+.05*(1-u);kal=.105
        disa=.10*(1-u*.5)
        h+=.035*g
        for j in range(SEC):# yuvarlak uçlu dilim kesiti
            t=j/SEC
            if t<.42:z=.30+(h-.30-kal/2)*(t/.42);r=rr+kal/2+.022*g
            elif t<.58:q=(t-.42)/.16*math.pi;z=h-kal/2+math.sin(q)*(kal/2+.012*g);r=rr+math.cos(q)*(kal/2+.022*g)
            else:z=h-kal/2-(h-.30-kal/2)*((t-.58)/.42);r=rr-kal/2-.030*g
            r+=disa*max(0,(z-.45)/.5)**1.4
            v.append((r*math.sin(a),r*math.cos(a)*.94,z))
    for i in range(NA):
        for j in range(SEC):f.append((i*SEC+j,i*SEC+(j+1)%SEC,(i+1)*SEC+(j+1)%SEC,(i+1)*SEC+j))
    f.append(tuple(range(SEC))[::-1]);f.append(tuple(NA*SEC+j for j in range(SEC)))
    me=bpy.data.meshes.new('s');me.from_pydata(v,[],f);kb=[koy(me,KAD)]
    ot=kutu(.86,.80,.30,.52,KAD,(0,-.03),pah=.09,r=.34);kb.append(ot);kb.append(kutu(.90,.84,.255,.32,KAD,(0,-.02),pah=.03,r=.36));kb.append(kutu(.905,.845,.235,.262,ALT,(0,-.02),pah=.008,r=.36))
    for x,y in((-.32,-.30),(.32,-.30),(-.32,.27),(.32,.27)):
        o=torna([(0,.25),(.040,.25),(.018,.0),(0,.0)],ALT,(x,y,0));kb.append(o)
    bagla(kb,(0,0,0),(0,0,math.radians(-24)));HD=(0,0,.53);GEN=1.66
if NE=='pasta':
    KR=mat('kr',(.62,.46,.32),0,.42,kaplama=.25);KR.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=.15;SIR=mat('sir',(.20,.003,.009),0,.22,kaplama=.35)
    torna([(0,.05),(.60,.05),(.64,.058),(.65,.048),(.63,.036),(.12,.030),(.10,0),(0,0)],ALT)
    def kat(R,z0,z1,m):torna([(0,z1),(R-.05,z1),(R-.02,z1-.006),(R-.004,z1-.024),(R,z1-.055),(R,z0),(0,z0)],m)
    kat(.50,.05,.36,KR);kat(.325,.36,.64,KR)
    halka(.505,.020,.066,ALT,(0,0));halka(.33,.017,.376,ALT,(0,0))
    # kızıl ayna glazür, akan kenar
    def akan(R,z,s,ta):
        N=240;pv=[];rs=random.Random(ta);D=[rs.uniform(.03,.13) for _ in range(s)]
        rows=9
        for i in range(N):
            t=i/N*s;k=int(t)%s;fr=t-int(t);w=max(0,math.cos((fr-.5)*math.pi))**.8;dd=.022+D[k]*w**2.2
            a=i/N*6.28318
            for j in range(rows):
                q=j/(rows-1)
                if q<.3:r=(R-.03)*(.0+q/.3) if j else 0;zz=z+.012
                elif q<.5:e=(q-.3)/.2*math.pi/2;r=R-.03+math.sin(e)*.044;zz=z-.03+math.cos(e)*.042
                else:r=R+.014-(.012 if j==rows-1 else 0);zz=z-.03-dd*(q-.5)/.5
                pv.append((r*math.cos(a),r*math.sin(a),zz))
        F=[(i*rows+j,((i+1)%N)*rows+j,((i+1)%N)*rows+j+1,i*rows+j+1) for i in range(N) for j in range(rows-1)]
        me=bpy.data.meshes.new('a');me.from_pydata(pv,[],F);koy(me,SIR)
    akan(.50,.36,17,2);akan(.325,.64,12,5)
    AL=mat('alev',(1,.6,.2),0,.5,(1,.42,.09),7);MU=mat('mu',(.85,.62,.34),1,.25)
    for x,y,h in((-.15,-.03,.24),(0,-.10,.30),(.15,-.03,.24),(-.08,.12,.27),(.08,.12,.27)):
        torna([(0,h),(.018,h),(.021,h-.004),(.021,0),(0,0)],MU,(x,y,.64),seg=24)
        if YAN:
            top_(.030,(x,y,.64+h+.055),AL,(1,1,2.1));isik('POINT',(x,y,.64+h+.13),2.2,(1,.52,.19),.02)
    for i in range(26):
        a=i/26*6.283;top_(.026,(.43*math.cos(a),.43*math.sin(a),.385),ALT)
    HD=(0,0,.52);GEN=1.62
# --- ışık
if YAN:
    isik('AREA',(-.7,-1.9,2.7),34,(1,.76,.50),1.6,hedef=(0,0,.35));isik('AREA',(2.2,-1.0,1.6),14,(1,.60,.36),1.4,hedef=(0,0,.4));isik('AREA',(-2.0,1.6,1.6),46,(1,.72,.45),.5,hedef=(0,0,.5));isik('AREA',(1.8,1.7,1.9),46,(1,.55,.32),.5,hedef=(0,0,.5))
else:
    isik('AREA',(-2.0,1.5,1.5),22,(1,.72,.45),.4,hedef=(0,0,.5));isik('AREA',(1.9,1.6,1.7),20,(1,.62,.36),.4,hedef=(0,0,.5));isik('AREA',(-.8,-2.2,2.6),7,(1,.80,.58),1.6,hedef=(0,0,.35))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];bg.inputs[1].default_value=(1.0 if YAN else .42)
tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],sp.inputs[0]);mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;t.links.new(sp.outputs[2],mr.inputs[0]);ra=t.nodes.new('ShaderNodeValToRGB');t.links.new(mr.outputs[0],ra.inputs[0]);t.links.new(ra.outputs[0],bg.inputs[0])
e=ra.color_ramp.elements;e[0].position=.0;e[0].color=(.02,.006,.004,1);e[1].position=1;e[1].color=(.05,.03,.02,1)
for p_,c_ in((.44,(.035,.010,.006,1)),(.50,(.30,.15,.07,1)),(.57,(.62,.36,.18,1)),(.66,(.20,.10,.05,1)),(.80,(.04,.02,.014,1)),(.90,(.34,.23,.14,1))):
    q=e.new(p_);q.color=c_
c=bpy.data.cameras.new('k');k=bpy.data.objects.new('k',c);C.objects.link(k);S.camera=k;c.type='ORTHO';c.ortho_scale=GEN;al=math.radians(15);k.location=Vector(HD)+Vector((0,-6*math.cos(al),6*math.sin(al)));k.rotation_euler=(Vector(HD)-k.location).to_track_quat('-Z','Y').to_euler()
S.render.resolution_x=S.render.resolution_y=EN;S.render.film_transparent=True;S.render.engine='CYCLES';Q=S.cycles;Q.device='CPU';Q.samples=ORN;Q.use_denoising=True;Q.denoiser='OPENIMAGEDENOISE';Q.max_bounces=8;Q.sample_clamp_indirect=4
S.view_settings.view_transform='Standard';S.view_settings.look='None';S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
S.render.filepath=K+f'is/mk-{NE}{int(YAN)}.png';bpy.ops.render.render(write_still=True)
