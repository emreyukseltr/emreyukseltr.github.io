"""pizza: beş gerçek pizza -> aynı çapta, dilim çizgileri 45 dereceye oturtulmuş yuvarlaklar; tahta; ekose örtü"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,zk,numpy as np,cv2
from PIL import Image
O=foto.R+'media/pizza/';os.makedirs(O,exist_ok=True);G='/tmp/ey/fab/pz/'
# ad: foto, kutu (0-1), olumlu noktalar, olumsuzlar
P={'bahce':('454d9fda',(.27,.15,.90,.86),[(.55,.5),(.33,.45),(.8,.6)],[(.1,.4),(.95,.9)]),
'mahalle':('c2c0bdf9',(.095,.02,.69,.89),[(.4,.45),(.13,.5),(.66,.4),(.4,.84)],[(.095,.75),(.68,.8),(.8,.5)]),
'sahil':('94adbf83',(.15,.14,.68,.85),[(.4,.5),(.2,.5),(.64,.5)],[(.16,.75),(.67,.8),(.9,.5)]),
'karisik':('47c3e26e',(.22,.06,.88,.97),[(.55,.5),(.3,.35),(.8,.55),(.5,.93)],[(.17,.6),(.9,.7),(.3,.1)]),
'liman':('f69a7bf1',None,None,None)}
KES={}
def yukle(ad):
    f='%s%s.npz'%(G,ad)
    if os.path.exists(f):z=np.load(f);return z['A'],z['m']
    im=foto.ac(P[ad][0]).convert('RGB');k=2200/max(im.size);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS);A=np.asarray(im);H,W=A.shape[:2]
    if ad=='liman':m=np.zeros((H,W),'f4')
    else:m=np.asarray(zk.maske(im,P[ad][2],P[ad][3],kutu=P[ad][1])).astype('f4')/255
    np.savez(f,A=A,m=m);return A,m
N=1100;R=530
def daire(ad):
    A,m=yukle(ad);H,W=m.shape
    if ad=='liman':
        k=2200/5760;cx,cy,r=2450*k,3395*k,1985*k;el=((cx,cy),(2*r,2*r),0)
    else:
        b=(m>.5).astype('u1');b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((9,9)));c=max(cv2.findContours(b,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea);el=cv2.fitEllipse(cv2.convexHull(c))
    (cx,cy),(d1,d2),a=el;return A,m,cx,cy,d1/2,d2/2,np.deg2rad(a)
if __name__=='__main__' and sys.argv[1:2]==['bak']:
    L=[]
    for ad in P:
        A,m,cx,cy,r1,r2,a=daire(ad);print(ad,A.shape,round(cx),round(cy),round(r1),round(r2),round(np.rad2deg(a)),m.mean())
        D=A.copy();
        if m.any():D[m<.5]=D[m<.5]//3
        cv2.ellipse(D,(round(cx),round(cy)),(round(r1),round(r2)),np.rad2deg(a),0,360,(0,255,255),4);s=700/D.shape[0];L.append(cv2.resize(D,(round(D.shape[1]*s),700),interpolation=cv2.INTER_AREA))
    Image.fromarray(np.hstack(L)).save(G+'../g/c1.jpg',quality=85)

# kesim açıları (foto) ve kabuk sınırı (kutupsal açılımda okunan: x=4*derece, y; 360 satır = 1,15 yarıçap)
KE={'bahce':[21,63,108,153,198,247,294.5,339],'mahalle':[40.7,86.2,122,170.2,212,259.2,303.2,352.5],'sahil':[4.5,57,96,136,176.5,224.5,268,318],'karisik':[20,62.5,113.7,161,205,250,296,340],'liman':[25,65.7,103.7,152.5,199,246,296,337.5]}
SI={'bahce':[(0,293),(85,290),(195,296),(300,318),(433,312),(557,310),(685,303),(800,310),(930,315),(1050,312),(1178,300),(1307,310),(1405,308)],
'mahalle':[(0,281),(80,290),(163,298),(260,304),(345,306),(420,300),(488,294),(600,305),(681,313),(760,311),(848,300),(950,289),(1037,282),(1120,288),(1213,287),(1300,284),(1410,279)],
'sahil':[(0,313),(120,311),(220,316),(384,315),(545,313),(706,311),(897,315),(1072,316),(1272,315)],
'karisik':[(0,313),(120,307),(250,289),(330,306),(455,317),(560,314),(645,304),(760,313),(870,312),(950,284),(1000,250),(1060,284),(1150,313),(1250,312),(1380,314)],
'liman':[(0,330),(263,335),(415,326),(610,311),(775,298),(860,289),(985,293),(1100,297),(1183,301),(1300,315)]}
RENK={'bahce':(1.,1.02,1.),'mahalle':(.98,1.0,1.),'sahil':(.9,1.12,1.18),'karisik':(.9,1.1,1.1),'liman':(1.04,1.03,1.05)}
def pizza(ad):
    A,m,cx,cy,r1,r2,a=daire(ad);A=A.astype('f4');c,s=np.cos(a),np.sin(a);M=np.array([[c,-s],[s,c]])@np.diag([r1,r2])@np.array([[c,s],[-s,c]])
    y,x=np.mgrid[0:N,0:N].astype('f4');x=x-N/2+.5;y=y-N/2+.5;ro=np.hypot(x,y)/R;th=np.rad2deg(np.arctan2(y,x))%360
    k=(th//45).astype(int);t=th/45-k;K=np.array(KE[ad]+[KE[ad][0]+360]);bas=K[k];son=K[k+1]
    if ad=='liman':  # 5,6,7 numaralı dilimler fotoğrafta eksik: 2,0+1.. aynası
        es={5:(4,0),6:(2,1),7:(1,1),0:(3,1),1:(1,0),2:(2,0),3:(3,0),4:(4,0)}
        # k=0 -> [25,65.7] dışarı taşıyor
        kk=np.vectorize(lambda q:es[q][0])(k);ay=np.vectorize(lambda q:es[q][1])(k);t=np.where(ay==1,1-t,t);
        ek={5:5};kk=np.where(k==5,5,kk);bas=K[kk];son=K[kk+1]
    ts=(bas+t*(son-bas))%360
    sx=np.array([q[0]/4 for q in SI[ad]]);sy=np.array([q[1]/360*1.15 for q in SI[ad]]);sx=np.r_[sx-360,sx,sx+360];sy=np.r_[sy,sy,sy]
    g=np.interp(np.arange(0,360,.5),sx,sy);g=cv2.GaussianBlur(np.r_[g,g,g][None].astype('f4'),(0,0),6)[0][720:1440];rb=np.interp(ts,np.arange(0,360,.5),g,period=360)
    rs=ro*rb;T=np.deg2rad(ts);X=cx+rs*(M[0,0]*np.cos(T)+M[0,1]*np.sin(T));Y=cy+rs*(M[1,0]*np.cos(T)+M[1,1]*np.sin(T))
    Bk=cv2.remap(A,X.astype('f4'),Y.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    rng=np.random.default_rng(len(ad));w=cv2.GaussianBlur(np.tile(rng.normal(0,1,720),3)[None].astype('f4'),(0,0),9)[0][720:1440];w=w/w.std()*.0035
    al=np.clip((.99+np.interp(th,np.arange(0,360,.5),w,period=360)-ro)*R/1.6+.5,0,1)
    par,kon,doy=RENK[ad];V=Bk/255;V=V*np.array({'sahil':[1.03,.985,.8],'bahce':[1.02,1.,.9]}.get(ad,[1,1,1.]),'f4');L=V.mean(2,keepdims=True);V=L+(V-L)*doy;V=(V-.5)*kon+.5;V=V*par;V=V*(1-.22*np.clip((ro-.95)/.05,0,1)[...,None])
    return np.dstack([np.clip(V*255,0,255),al*255]).astype('u1')
if __name__=='__main__' and sys.argv[1:2]==['daire']:
    L=[]
    for ad in P:
        D=pizza(ad);Image.fromarray(D,'RGBA').save(G+ad+'.png');im=Image.new('RGBA',(N,N),(150,110,70,255));im.alpha_composite(Image.fromarray(D,'RGBA'));L.append(np.asarray(im.convert('RGB').resize((620,620),Image.LANCZOS)))
    Image.fromarray(np.vstack([np.hstack(L[:3]),np.hstack(L[3:]+[L[0]*0])])).save(G+'../g/c1.jpg',quality=88)

def tahta():
    """94adbf83'teki gerçek tahtanın oluklu kenarı + düz ahşap iç"""
    A,m=yukle('sahil');A=A.astype('f4');k=2200/4935;cx,cy,r=329/560*3456*k,271/560*3456*k,219/560*3456*k
    n=1300;Rt=640;y,x=np.mgrid[0:n,0:n].astype('f4');x=x-n/2+.5;y=y-n/2+.5;ro=np.hypot(x,y)/Rt
    D=cv2.remap(A,(cx+x/Rt*r).astype('f4'),(cy+y/Rt*r).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    w=np.asarray(foto.ac('c8b31907').convert('RGB').resize((1950,1300),Image.LANCZOS)).astype('f4')[:,300:1600]
    hal=(ro>.93)&(ro<.96);w=w*(D[hal].mean(0)/w.reshape(-1,3).mean(0));w=cv2.GaussianBlur(w,(0,0),1.1);w=(w-w.mean((0,1)))*.95+w.mean((0,1))
    a=np.clip((ro-.905)/.02,0,1)[...,None];V=w*(1-a)+D*a;V=V*np.array([.83,.68,.54],'f4');al=np.clip((.985-ro)*Rt/1.5+.5,0,1)
    return np.dstack([np.clip(V,0,255),al*255]).astype('u1')
def ortu():
    A=np.asarray(foto.ac('395f0180').convert('RGB')).astype('f4')[957:3100,:1500];S=300
    def al(q):return cv2.warpPerspective(A,cv2.getPerspectiveTransform(np.array(q,'f4'),np.array([[0,0],[S,0],[S,S],[0,S]],'f4')),(S,S),flags=cv2.INTER_AREA)
    a=al([(455,500),(1160,500),(1100,915),(345,915)]);b=al([(115,500),(820,500),(725,915),(-5,915)]);b=np.roll(b,-round(S*(455-115)/705.),1)
    c=al([(345,915),(1100,915),(1010,1415),(205,1415)]);c[:, -round(S*.18):]=a[:, -round(S*.18):]
    # dikişsiz: her karonun kenarını ortalama karoya doğru yumuşat
    o=(a+b)/2;w=np.minimum.outer(np.minimum(np.arange(S),np.arange(S)[::-1]),np.full(S,S)).astype('f4');w=np.clip(np.minimum(w,w.T)/18,0,1)[...,None]
    oo=o.copy()
    for i in range(12):
        t=i/12*.5+.5;oo[:,i]=o[:,i]*t+o[:,-1-i]*(1-t);oo[:,-1-i]=o[:,-1-i]*t+o[:,i]*(1-t)
    o2=oo.copy()
    for i in range(12):
        t=i/12*.5+.5;oo[i]=o2[i]*t+o2[-1-i]*(1-t);oo[-1-i]=o2[-1-i]*t+o2[i]*(1-t)
    K=[[t*w+oo*(1-w) for t in r] for r in((a,b),(b,a))];T=np.vstack([np.hstack(r) for r in K]);T=T/255
    # turuncudan domates kırmızısına
    h=T.copy();h[...,1]=T[...,1]-.42*np.clip(T[...,0]-T[...,1],0,1)*.35;h[...,2]=T[...,2]+.16*np.clip(T[...,0]-T[...,2],0,1);h[...,0]=T[...,0]*.94;b=1-np.clip((T[...,0]-T[...,2])*3,0,1);h=h*(1-b[...,None])+h*np.array([1.14,1.06,.985],'f4')*b[...,None]
    return (np.clip(h,0,1)*255).astype('u1')
if __name__=='__main__' and sys.argv[1:2]==['zemin']:
    t=tahta();o=ortu();Image.fromarray(o).save(G+'ortu.png');Image.fromarray(t,'RGBA').save(G+'tahta.png')
    d=Image.new('RGBA',(1500,1400));q=Image.fromarray(o).resize((300,300),Image.LANCZOS).convert('RGBA')
    for i in range(5):
        for j in range(5):d.paste(q,(i*300,j*300))
    d.alpha_composite(Image.fromarray(t,'RGBA'),(100,50));p=Image.open(G+'mahalle.png').crop((0,0,550,1100));e=Image.fromarray(pizza('sahil'),'RGBA').crop((550,0,1100,1100));d.alpha_composite(p,(180,150));d.alpha_composite(e,(770,150));d.convert('RGB').save(G+'../g/c1.jpg',quality=88)
if __name__=='__main__' and len(sys.argv)==1:
    for ad in P:
        D=Image.fromarray(pizza(ad),'RGBA');D.resize((1000,1000),Image.LANCZOS).save(O+ad+'.webp',quality=72,method=6);D.resize((640,640),Image.LANCZOS).save(O+ad+'-m.webp',quality=66,method=6);D.resize((150,150),Image.LANCZOS).save(O+ad+'-k.webp',quality=70,method=6)
    Image.fromarray(tahta(),'RGBA').resize((1100,1100),Image.LANCZOS).save(O+'tahta.webp',quality=58,method=6);Image.fromarray(tahta(),'RGBA').resize((720,720),Image.LANCZOS).save(O+'tahta-m.webp',quality=52,method=6);Image.fromarray(ortu()).resize((400,400),Image.LANCZOS).save(O+'ortu.webp',quality=82,method=6)
    print({f:os.path.getsize(O+f)//1024 for f in sorted(os.listdir(O))})
