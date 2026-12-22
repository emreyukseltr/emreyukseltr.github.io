"""mimar.html girişi: villa fotoğrafından ozalit çizim (media/mimar/ozalit{,-m}.webp). python3 mimar-cizim.py"""
import cv2,numpy as np,pathlib
from PIL import Image,ImageDraw,ImageFont
K=pathlib.Path(__file__).resolve().parents[2]/'media/mimar';S=1.5;KS=(703,547) # kaçış noktası
I=cv2.imread(str(K/'hero.webp'));h,w=I.shape[:2];W,H=int(w*S),int(h*S)
g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY);gb=cv2.bilateralFilter(g,9,40,7)
L=cv2.createLineSegmentDetector(cv2.LSD_REFINE_ADV).detect(gb)[0].reshape(-1,4)
b=np.hypot(L[:,2]-L[:,0],L[:,3]-L[:,1]);A=np.arctan2(L[:,3]-L[:,1],L[:,2]-L[:,0])
SS=2;C=Image.new('L',(W*SS,H*SS),0);d=ImageDraw.Draw(C);q=S*SS
def ciz(x0,y0,x1,y1,v,k,ta=0):
    n=np.hypot(x1-x0,y1-y0)or 1;u,t=(x1-x0)/n*ta,(y1-y0)/n*ta
    T=Image.new('L',C.size,0) if 0 else None;d.line([(x0-u)*q,(y0-t)*q,(x1+u)*q,(y1+t)*q],fill=v,width=max(1,round(k*SS)))
bit=lambda x,y:x<345 and 180<y<640 and not(185<x<270)    # bitkiler
hav=lambda x,y:y>655 and y>650+(x-935)*.4425+4            # havuz yüzeyi
# perspektif yardımcı çizgileri
for x in range(-1200,3000,150):ciz(*KS,KS[0]+(x-KS[0])*3,KS[1]+(-200-KS[1])*3,20,1);ciz(*KS,KS[0]+(x-KS[0])*3,KS[1]+(1100-KS[1])*3,20,1)
for y in range(0,900,150):ciz(*KS,-900,KS[1]+(y-KS[1])*3,20,1);ciz(*KS,2700,KS[1]+(y-KS[1])*3,20,1)
for (x0,y0,x1,y1),n in sorted(zip(L,b),key=lambda t:t[1]):
    mx,my=(x0+x1)/2,(y0+y1)/2
    if hav(mx,my) or bit(mx,my):continue
    if n<(16 if mx>1240 else 34):continue
    if 480<mx<760 and 440<my<585 or 860<mx<950 and 440<my<590:continue
    tavan=(255<mx<1036 and 52<my<174)or(268<mx<995 and 361<my<404)
    ciz(x0,y0,x1,y1,120 if tavan else int(min(255,120+n*1.3)),1.1 if n<60 or tavan else 1.8 if n<160 else 2.4,0 if tavan else min(14,n*.07))
# ahşap tavan: kaçış noktasına giden lambriler
for a,yu,yd,sol,sag in((26,50,176,(257,370),(1035,1035)),(22,359,406,(268,362),(998,948))):
    for i in range(1,a*2):
        x=sol[0]+(sag[0]-sol[0])*i/(a*2);t=(yd-yu)/(KS[1]-yu);X=x+(KS[0]-x)*t
        if X<sag[1]:ciz(x,yu,X,yd,105 if i%2 else 70,1)
# ana kenarlar elle
for p in [(80,302,1002,302),(80,332,980,332),(80,302,80,332),(80,332,187,352),(187,352,960,357),(187,35,187,302),(255,50,255,302),(187,352,187,622),(267,360,267,620),(187,35,95,0),(255,50,1035,50),(1035,50,1035,176),(257,50,370,176),(370,176,1035,176),(270,360,362,406),(362,406,948,406),(1000,357,948,406),(1183,0,1183,640),(1322,0,1322,540),(0,652,935,650),(935,650,1510,900),(1086,178,1168,174),(1086,222,1168,222),(1086,178,1086,222),(1168,174,1168,222),(1002,302,1086,222),(1025,356,1160,262)]:ciz(*p,255,2.6,10)
C=np.asarray(C.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);x=xx/S;y=yy/S
R=np.random.default_rng(5);C3=Image.new('L',(W*SS,H*SS),0);d=ImageDraw.Draw(C3)   # palmiyeler: kalemle yaprak
for cx,cy,bo in((58,372,150),(140,425,120),(8,455,130),(312,452,95),(-10,300,120)):
    ciz(cx,cy,cx+6,640,150,1.4);ciz(cx+7,cy,cx+14,640,110,1.1)
    for a in np.linspace(-200,20,13):
        a=np.radians(a+R.uniform(-6,6));n=bo*R.uniform(.75,1.05);p=[]
        for t in np.linspace(0,1,15):p.append((cx+np.cos(a)*n*t,cy+np.sin(a)*n*t*.8+n*.62*t*t))
        for i in range(14):
            ciz(*p[i],*p[i+1],190,1.2)
            if i>1:
                u=np.arctan2(p[i+1][1]-p[i][1],p[i+1][0]-p[i][0]);k=n*.21*np.sin(np.pi*min(1,(i+1)/14*.86+.1))
                for q_ in(-.75,.75):ciz(*p[i],p[i][0]+np.cos(u+q_)*k,p[i][1]+np.sin(u+q_)*k+k*.25,125,1)
C3=np.asarray(C3.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
C=np.maximum(C,C3*((y<640)&(((x<186)&((x<79)|(y>334+(x-80)*.19)))|((x>268)&(x<348)&(y>362+(x-268)*.45)))))
C2=Image.new('L',(W*SS,H*SS),0);d=ImageDraw.Draw(C2)
for x0,x1 in((0,187),(268,348)):                             # yatay korkuluk
    for i in range(9):ciz(x0,(526 if x0<9 else 541)+i*(12.4 if x0<9 else 8.4),x1,(538 if x0<9 else 546)+i*(9.6 if x0<9 else 7.6),190,1.3)
# havuz: kaçış noktasına giden karo ızgarası, kenarlara doğru sönen
for i in range(-60,80):ciz(KS[0]+(i*42)*(652-KS[1])/400,652,KS[0]+i*42*(910-KS[1])/400*1.0,910,88,1)
for i in range(40):
    z=1/(1/105-i*.000178)
    if 0<z<400:ciz(0,KS[1]+z,1600,KS[1]+z,88,1)
C2=np.asarray(C2.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
hv=((y>653)&(y>653+(x-935)*.4425));C=np.maximum(C,C2*np.where(y<640,1,hv))
# kâğıt
r=np.random.default_rng(3);kg=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),1.2)*2.2+cv2.resize(cv2.GaussianBlur(r.normal(0,1,(90,160)).astype(np.float32),(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC)*26
P=np.array([28,56,104],np.float32)+(kg*.55)[...,None];M=np.array([232,241,252],np.float32);C=(C*(.86+.14*np.clip(r.normal(1,.5,(H,W)),0,1)))[...,None]
o=Image.fromarray((P*(1-C)+M*C).clip(0,255).astype(np.uint8));d=ImageDraw.Draw(o)
# ölçüler
F=ImageFont.truetype(str(pathlib.Path(__file__).with_name('_yazi.ttf')) if pathlib.Path(__file__).with_name('_yazi.ttf').exists() else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',int(17*S));B=(255,214,140)
def olcu(a,b,t,dik=0):
    a,b=[(p[0]*S,p[1]*S)for p in(a,b)];d.line([a,b],fill=B,width=2)
    for p in(a,b):d.line([p[0]-9,p[1]+9,p[0]+9,p[1]-9],fill=B,width=3);d.line([p[0]-(14 if dik else 0),p[1]-(0 if dik else 14),p[0]+(14 if dik else 0),p[1]+(0 if dik else 14)],fill=B,width=2)
    c=((a[0]+b[0])/2,(a[1]+b[1])/2);T=Image.new('RGBA',(200,60),(0,0,0,0));td=ImageDraw.Draw(T);q=td.textbbox((0,0),t,font=F);n=q[2]-q[0]+16;T=Image.new('RGBA',(n,q[3]+12),(28,56,104,235));ImageDraw.Draw(T).text((8,4),t,font=F,fill=B)
    if dik:T=T.rotate(90,expand=1)
    o.paste(T,(int(c[0]-T.width/2),int(c[1]-T.height/2)),T)
olcu((370,512),(950,512),'9,60 m');olcu((222,366),(222,614),'3,10 m',1);olcu((257,113),(1035,113),'12,80 m');olcu((1252,60),(1252,520),'7,20 m',1)
o.save(K/'ozalit.webp',quality=80,method=6);o.resize((1400,788),Image.LANCZOS).save(K/'ozalit-m.webp',quality=78,method=6);o.save('/tmp/claude-0/s/317149020415/scratchpad/a/oz.png') if pathlib.Path('/tmp/claude-0/s/317149020415/scratchpad/a').exists() else 0
m=Image.open(K/'hero-m.webp');print(o.size,m.size,(K/'ozalit.webp').stat().st_size//1024)
