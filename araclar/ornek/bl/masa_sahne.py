# v/bin/python masa_sahne.py <px> <örnek> <masa|tabure|minder|dantel> …  → masa_s/<ad>.png + _m.png
# Aynı kamera ve ışıkla masa, tabure (ahşap / kırmızı minderli) ve orta dantel
from masa_ortak import *
PX=int(sys.argv[1]);SP=int(sys.argv[2]);LIS=sys.argv[3:];KLS=os.environ.get('KLS','masa_s');os.makedirs(KLS,exist_ok=True);EG=30
def zemin(z):
    for o in bpy.data.objects:
        if o.type=='MESH' and o.is_shadow_catcher:o.location.z=z
def ahsap(ad,a,b,ol=(.30,4.5,1),olc=.5,rug=.5):
    m=gurultu(mal(ad,a,rug,coat=.18),a,b,olc);n=m.node_tree
    for q in n.nodes:
        if q.type=='TEX_NOISE':
            mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=ol;tc=[z for z in n.nodes if z.type=='TEX_COORD'][0];n.links.new(tc.outputs['Object'],mp.inputs['Vector']);n.links.new(mp.outputs['Vector'],q.inputs['Vector'])
    return m
def masa():
    R=35;zemin(-46)
    # zeytin yeşili sac masa: ince dudaklı, boyalı
    y=gurultu(mal('sac',(.118,.137,.026),.46,coat=.14,bump=(.9,.05,.05)),(.113,.131,.025),(.125,.145,.029),.12);y.node_tree.nodes['Principled BSDF'].inputs['Coat Roughness'].default_value=.22
    P=[(0,0),(R-1.9,0),(R-1.55,.05),(R-1.2,.42),(R-.75,.78),(R-.25,.62),(R,.15),(R,-1.5),(R-.2,-1.9),(R-1.2,-2.0),(0,-2.0)];torna('tabla',yuvarla(P,.22,5),y,360)
    k=mal('ayak',(.092,.106,.021),.46,coat=.15);torna('kolon',[(2.2,-2),(1.9,-4),(1.7,-20),(1.9,-38),(3.4,-42),(9,-43.6),(17.4,-44.7),(18,-45.2),(18,-46)],k,180)
def tabure(minder=False):
    R=15.5;zemin(-31);a=ahsap('kayin',(.50,.33,.17),(.60,.42,.24),rug=.5);b=ahsap('bacak',(.42,.26,.13),(.52,.34,.18),(4,4,.4),rug=.5)
    P=[(0,-.35),(R*.55,-.22),(R*.86,.10),(R*.95,.16),(R,-.3),(R,-1.9),(R-.5,-2.4),(0,-2.4)];torna('otur',yuvarla(P,.5,6),a,220)
    for i in range(4):
        t=PI/4+i*PI/2;boru('bacak',[(R*.60*math.cos(t),R*.60*math.sin(t),-2),(R*.95*math.cos(t),R*.95*math.sin(t),-31)],[1.35,1.0],b,20)
    torna('halka',[(R*.84,-19.4),(R*.88,-19.8),(R*.92,-19.4),(R*.88,-19.0),(R*.84,-19.4)],mal('celik',(.60,.59,.56),.25,met=1),160)
    if minder:
        r=mal('deri',(.40,.026,.012),.46,coat=.10,bump=(3.2,.16,.03));N=200
        torna('minder',yuvarla([(0,3.55),(R*.45,3.5),(R*.80,3.05),(R*.97,1.9),(R*1.01,1.0),(R*.97,.2),(R*.80,-.1),(0,-.1)],1.3,8),r,N)
        torna('biye',[(R*1.005+.34*math.cos(2*PI*i/12),1.15+.34*math.sin(2*PI*i/12)) for i in range(13)],mal('biye',(.36,.020,.010),.4,coat=.3),N)
def dantel():
    # masanın ortasındaki dantel örtü: ince, delikli
    zemin(0);n=1400;y,x=np.mgrid[0:n,0:n];x=(x+.5)/n*2-1;y=1-(y+.5)/n*2;r=np.hypot(x,y);a=np.arctan2(y,x);k=16;q=((a/(2*PI)*k)%1)-.5
    dis=.90+.055*np.sqrt(np.clip(1-(q*2.0)**2,0,1));A=(r<dis)*1.0
    def del_(rr,aci,R,ol=1.0):
        # her dilimde bir delik
        t=(q-aci)*2*PI/k;u=r*np.cos(t)-rr;v=r*np.sin(t)*ol;return np.hypot(u,v)<R
    for rr,ac,R,ol in ((.895,0,.022,1),(.80,.0,.036,1),(.80,.5,.026,1),(.80,-.5,.026,1),(.70,.25,.030,1),(.70,-.25,.030,1),(.595,0,.040,.75),(.595,.5,.022,1),(.595,-.5,.022,1)):A=np.where(del_(rr,ac,R,ol),0,A)
    im=Image.fromarray((A*255).astype('uint8')).resize((n,n));p=f'{DOK}/dantel.png';im.filter(ImageFilter.GaussianBlur(1.2)).save(p)
    m=mal('dnt',(.86,.85,.81),.85,bump=(7,.45,.05));nn=m.node_tree;t=nn.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(p);t.image.colorspace_settings.name='Non-Color';t.extension='CLIP';nn.links.new(t.outputs['Color'],nn.nodes['Principled BSDF'].inputs['Alpha'])
    R=11.5;disk('dantel',R*1.0,.10,m,8,96,f=lambda x,y:.05*noise.noise(Vector((x*.3,y*.3,0))))
def zil():
    # tezgâh zili: parlak çan, koyu taban
    zemin(0);c=mal('can',(.86,.62,.26),.13,met=1);t=mal('taban',(.030,.032,.018),.4,coat=.4)
    torna('taban',yuvarla([(0,0),(4.1,0),(4.1,.55),(3.8,.9),(0,.9)],.18),t,160);torna('can',yuvarla([(3.75,1.15),(3.85,1.05),(3.95,1.2),(3.6,2.2),(2.7,3.1),(1.5,3.55),(.5,3.68),(0,3.70)],.5,8),c,200)
    torna('dugme',yuvarla([(.62,3.5),(.62,4.0),(.95,4.15),(.95,4.5),(.6,4.72),(0,4.76)],.18),mal('dgm',(.80,.79,.76),.18,met=1),96)
def kart():
    # 45 derece eğik yüzlü ahşap ayak, önünde beyaz kart (yazısı sayfada)
    zemin(0);a=ahsap('ceviz',(.20,.10,.045),(.30,.17,.08),(.5,5,5),rug=.45);k=mal('kagit',(.66,.655,.63),.55,spec=.3)
    G=10.4;d=6.0;h=1.1;V=[];F=[]
    kutu('ayak',(G+1.0,5.2,1.5),a,(0,.9,.75),(0,0,0),.28,4);q=math.radians(45);b=11.2
    kutu('kart',(G,b,.16),k,(0,.75+b*.5*math.cos(q)-1.9,1.45+b*.5*math.sin(q)-.55),(q,0,0),.07,2)
T={'masa':(124,(11.5,-27.7,0),masa),'tabure':(70,(9,-20.2,0),tabure),'minder':(70,(9,-20.2,0),lambda:tabure(True)),'dantel':(26,(0,0,0),dantel),'zil':(17,(1,0,1.6),zil),'kart':(22,(1.6,0,3),kart)}
import json,time;BIL={}
for ad in LIS:
    t=time.time();kr,mrk,f=T[ad];random.seed(7);sifirla(PX,SP,kr,EG,mrk);f();cek(f'{KLS}/{ad}.png');sc=bpy.context.scene
    for o in bpy.data.objects:
        if o.type=='MESH' and o.is_shadow_catcher:o.hide_render=True
    sc.cycles.samples=24;sc.cycles.use_denoising=False;sc.cycles.use_adaptive_sampling=False;cek(f'{KLS}/{ad}_m.png');BIL[ad]=[kr/1.42,kr,*mrk];print(ad,round(time.time()-t),'sn',flush=True)
p=f'{KLS}/bilgi.json';o=json.load(open(p)) if os.path.exists(p) else {};o.update(BIL);json.dump(o,open(p,'w'))
