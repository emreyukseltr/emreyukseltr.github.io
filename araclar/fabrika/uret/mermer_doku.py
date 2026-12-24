"""mermer: 3,0 x 1,8 m plaka dokuları (yöntemsel; damarlar yürüyen çatlak, breş taşlar bükülmüş hücre).
python3 uret/mermer_doku.py [en] [taş,…] -> /tmp/ey/yp/mermer/p-<taş>.png"""
import numpy as np,cv2,sys
K='/tmp/ey/yp/mermer/';W=int(sys.argv[1]) if len(sys.argv)>1 else 2400;H=W*3//5;M=W/3   # M: piksel/metre
Y,X=np.mgrid[0:H,0:W].astype('f4');X/=M;Y/=M
def gur(x,y,s):
    r=np.random.default_rng(s);T=r.random((256,256),'f4')*2-1;xi=np.floor(x);yi=np.floor(y);fx=x-xi;fy=y-yi;fx=fx*fx*fx*(fx*(fx*6-15)+10);fy=fy*fy*fy*(fy*(fy*6-15)+10);a=xi.astype(int)&255;b=yi.astype(int)&255;a1=(a+1)&255;b1=(b+1)&255
    return (T[b,a]*(1-fx)+T[b,a1]*fx)*(1-fy)+(T[b1,a]*(1-fx)+T[b1,a1]*fx)*fy
def fbm(x,y,s,o=6,g=.5):
    t=0;k=1;n=0;x,y=.866*x-.5*y+s*.37,.5*x+.866*y+s*.21
    for i in range(o):t=t+k*gur(x,y,s+i);n+=k;k*=g;x,y=(.8*x-.6*y)*2.03+11.7,(.6*x+.8*y)*2.03+5.3
    return t/n*1.6
def don(a,x=X,y=Y):c,s=np.cos(a),np.sin(a);return c*x+s*y,-s*x+c*y
def sm(a,b,v):t=np.clip((v-a)/(b-a),0,1);return t*t*(3-2*t)
def rgb(h):return np.array([int(h[i:i+2],16) for i in(1,3,5)],'f4')/255
def lerp(a,b,t):return a+(b-a)*np.clip(t,0,1)[...,None]
def bul(m,s):return cv2.GaussianBlur(m,(0,0),max(.3,s*M))
def buk(m,g,f,s):# küçük ölçekli bükme: g metre
    dx=fbm(X*f,Y*f,s,4)*g*M;dy=fbm(X*f+9,Y*f+4,s+7,4)*g*M;yy,xx=np.mgrid[0:H,0:W].astype('f4');return cv2.remap(m,xx+dx,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def catlak(n,aci,yay,kal,s,dal=.012,boy=(1.2,4),kiv=.05,der=2):
    """yürüyen çatlak damarları -> (ince maske, kalın maske)"""
    r=np.random.default_rng(s);S=2;A=np.zeros((H*S,W*S),'u1')
    def yuru(x,y,a0,L,w,d):
        a=a0;v=0;g=0;ad=.006;P=[(x,y,w)];k=0
        while k<L:
            v=v*.965+r.normal(0,kiv*.32);g=g*.6+r.normal(0,.20);a=a0+v*3.2;x+=np.cos(a+g)*ad;y+=np.sin(a+g)*ad;w=np.clip(w*np.exp(r.normal(0,.11)),kal*.12,kal*3.2)*(.985 if w>kal*1.5 else 1.004);k+=ad;q=min(1,k/.15,(L-k)/.3);P.append((x,y,w*max(q,.05)))
            if d and r.random()<dal*(1 if d==der else .5):yuru(x,y,a0+v*3.2+r.choice([-1,1])*r.uniform(.25,.95),L*r.uniform(.12,.5),w*r.uniform(.3,.7),d-1)
        for (x0,y0,w0),(x1,y1,w1) in zip(P,P[1:]):
            t=(w0+w1)*M*S;i=int(max(1,round(t)));c=int(255*min(1,t/i));cv2.line(A,(int(x0*M*S*16),int(y0*M*S*16)),(int(x1*M*S*16),int(y1*M*S*16)),max(c,int(A[min(H*S-1,max(0,int(y0*M*S))),min(W*S-1,max(0,int(x0*M*S)))])) if i<2 else 255,i,cv2.LINE_AA,4)
    for i in range(n):
        q=(i+r.uniform(.15,.85))/n;a=aci+r.normal(0,yay);u=-.35 if r.random()<.75 else r.uniform(0,2.2);g=(q*3.6-1.1);x=1.5+np.cos(aci)*(u-1.5)-np.sin(aci)*(g-.7);y=.9+np.sin(aci)*(u-1.5)+np.cos(aci)*(g-.7);yuru(x,y,a,r.uniform(*boy),kal*r.lognormal(0,.5),der)
    return cv2.resize(A,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
def hucre(aci,ox,oy,s,sap=.8,x=X,y=Y):
    """breş hücreleri: (kenara uzaklık m, hücre no)"""
    r=np.random.default_rng(s);u,v=don(aci,x,y);u=u/ox;v=v/oy;u0,u1,v0,v1=u.min()-1,u.max()+1,v.min()-1,v.max()+1;P=[(i+r.uniform(-.5,.5)*sap,j+r.uniform(-.5,.5)*sap+(i%2)*.5) for i in np.arange(int(u0),int(u1)+1) for j in np.arange(int(v0),int(v1)+1)]
    P=np.array(P,'f4');d1=np.full(u.shape,9e9,'f4');d2=d1.copy();n1=np.zeros(u.shape,'i4');n2=n1.copy()
    for i,(a,b) in enumerate(P):
        d=(u-a)**2+(v-b)**2;k=d<d1;k2=(~k)&(d<d2);d2=np.where(k,d1,np.where(k2,d,d2));n2=np.where(k,n1,np.where(k2,i,n2));d1=np.where(k,d,d1);n1=np.where(k,i,n1)
    q=np.hypot(P[n1,0]-P[n2,0],P[n1,1]-P[n2,1]);return (d2-d1)/(2*q+1e-6)*min(ox,oy),n1
def kenar(e,k,p=1.6):return np.exp(-(np.abs(e)/k)**p)
def kaydet(ad,c,tane=.010):
    r=np.random.default_rng(3);n=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype('f4'),(0,0),.8);n2=cv2.GaussianBlur(r.normal(0,1,(H//3+1,W//3+1)).astype('f4'),(0,0),1.1);n2=cv2.resize(n2,(W,H))*2.2;c=c*(1+(n*tane*1.5+n2*tane)[...,None]);cv2.imwrite(K+f'p-{ad}.png',(np.clip(c,0,1)[...,::-1]*255+.5).astype('u1'));print(ad,flush=True)
def bukulu(g1,f1,g2,f2,s):return X+g1*fbm(X*f1,Y*f1,s,4)+g2*fbm(X*f2,Y*f2,s+20,4),Y+g1*fbm(X*f1+7,Y*f1+3,s+10,4)+g2*fbm(X*f2+7,Y*f2+3,s+30,4)
def leylak():
    bx,by=bukulu(.17,1.5,.022,9,300);e,n=hucre(.62,.62,.30,5,.95,bx,by);r=np.random.default_rng(8);t=r.random(n.max()+1).astype('f4')[n]
    b=lerp(rgb('#F3F0EE'),rgb('#E4DDDE'),sm(-.1,.7,fbm(X*1.8,Y*1.8,3,6))*.8+t*.25);b=lerp(b,rgb('#FBF9F7'),sm(.1,.7,fbm(X*3.6+4,Y*3.6,9,5))*.8)
    kk=sm(-.35,.75,fbm(X*1.15,Y*1.15,61,3));kal=.0015+.017*kk**1.6*(.6+.6*sm(-.3,.5,fbm(X*6,Y*6,66,4)))
    bx2,by2=bukulu(.05,4,.012,16,340);e2,n2=hucre(.55,.17,.085,15,.95,bx2,by2);yak=np.exp(-np.abs(e)/.045)*kk;t2=r.random(n2.max()+1).astype('f4')[n2]
    b=lerp(b,rgb('#CDB7C1'),yak*.85*sm(-.5,.4,fbm(X*5,Y*5,71,5)));s2=kenar(e2,.0012+.0050*yak,1.3)*sm(.12,.5,yak);b=lerp(b,rgb('#743F57'),s2*.85)
    v=kenar(e,kal,1.5);ic=sm(-.2,.6,fbm(X*22,Y*22,81,4));b=lerp(b,rgb('#8A5A70'),np.exp(-np.abs(e)/(kal*2.6))*.55);b=lerp(b,lerp(rgb('#421726'),rgb('#6E3A50'),ic),v*(.55+.45*sm(-.6,.2,fbm(X*4,Y*4,83,4))))
    c=buk(catlak(9,.62,.35,.0010,12,dal=.02,boy=(.5,2.6),kiv=.07),.006,14,90);b=lerp(b,rgb('#8C6275'),c*.75);kaydet('leylak',b,.008)
def siyah():
    b=lerp(rgb('#0D0D10'),rgb('#1D1D22'),sm(-.6,.8,fbm(X*3,Y*3,5,6)));b=lerp(b,rgb('#2B2A30'),sm(.3,.9,fbm(X*7,Y*7,8,5))*.5)
    a=buk(catlak(7,.80,.20,.0040,141,dal=.013,boy=(2.0,4.4),kiv=.06,der=2),.010,12,91);c=buk(catlak(10,.72,.5,.0010,52,dal=.012,boy=(.4,2.4),kiv=.08,der=1),.005,14,95);d=buk(catlak(7,-.5,.3,.0008,63,dal=.004,boy=(.3,1.2),kiv=.05,der=1),.004,14,97)
    g=sm(-.5,.4,fbm(X*5,Y*5,46,5));b=lerp(b,rgb('#6A686E'),np.clip(bul(a,.012)*1.7,0,1)*g*.6);ia=.5+.5*fbm(X*34,Y*34,49,3);b=lerp(b,lerp(rgb('#F6F3EE'),rgb('#A9A6A6'),ia*.8),a*(.35+.65*g));b=lerp(b,rgb('#D6D3CE'),c*.8*sm(-.6,.3,fbm(X*3,Y*3,47,4)));b=lerp(b,rgb('#A5A3A3'),d*.6);kaydet('siyah',b,.02)
def visne():
    bx,by=bukulu(.10,2.4,.030,8,310);e,n=hucre(.4,.26,.17,25,.98,bx,by);r=np.random.default_rng(18);t=r.random(n.max()+1).astype('f4')[n]
    b=lerp(rgb('#4A1216'),rgb('#7C2A28'),sm(.15,.9,t)*.9+.35*fbm(X*6,Y*6,7,5));b=lerp(b,rgb('#A2503F'),sm(.86,.95,t)*.7);b=lerp(b,rgb('#24090C'),sm(.0,.7,fbm(X*2.6+9,Y*2.6,19,6))*.75);b=lerp(b,rgb('#8F3B33'),sm(.25,.8,fbm(X*9,Y*9,23,5))*.5)
    kk=sm(-.25,.8,fbm(X*1.7,Y*1.7,63,3));kal=.0012+.010*kk**1.5;g=sm(-.6,.4,fbm(X*9,Y*9,43,5));b=lerp(b,rgb('#77705F'),np.exp(-np.abs(e)/(kal*3))*.55*g);b=lerp(b,rgb('#EADCD0'),kenar(e,kal,1.4)*(.25+.75*g)*sm(-.55,.25,fbm(X*3,Y*3,44,4)))
    c=buk(catlak(16,.4,.8,.0013,72,dal=.016,boy=(.3,1.8),kiv=.09,der=2),.007,14,99);b=lerp(b,rgb('#E2CDBF'),c*.85);kaydet('visne',b,.018)
def yesil():
    u,v=don(.28);w=v+.13*fbm(u*.8,v*1.8,4,5)+.020*fbm(u*4,v*7,14,4);s1=fbm(u*.5,w*7.5,8,7,.58);s2=fbm(u*.8+5,w*17,48,5,.55);b=lerp(rgb('#B4C6B8'),rgb('#6C8E7F'),sm(-.6,.6,s1));b=lerp(b,rgb('#E6ECE3'),sm(.15,.8,fbm(u*.6+3,w*5.2,18,6))*.9);b=lerp(b,rgb('#3A5E50'),sm(.25,.8,fbm(u*.6+8,w*9,28,7))*.85);b=lerp(b,rgb('#90AB9B'),sm(.1,.7,s2)*.5)
    a=buk(catlak(9,.28,.07,.0022,43,dal=.008,boy=(1.4,4),kiv=.03,der=1),.010,9,93);c=buk(catlak(7,-.75,.3,.0011,54,dal=.008,boy=(.4,1.5),kiv=.06,der=1),.006,12,94);b=lerp(b,rgb('#21403A'),a*.75+np.clip(bul(a,.008)*1.4,0,1)*.35);b=lerp(b,rgb('#F1F4EE'),c*.8);kaydet('yesil',b,.012)
def bej():
    qx,qy=bukulu(.22,1.7,.05,6,330);b=lerp(rgb('#DCCBB0'),rgb('#CAB495'),sm(-.7,.8,fbm(qx*1.9,qy*3.0,6,7)));b=lerp(b,rgb('#EDE3D1'),sm(.0,.95,fbm(qx*2.6+2,qy*4.6,16,7))*.7);b=lerp(b,rgb('#C3A67E'),sm(.35,.9,fbm(qx*5,qy*9,36,6))*.45);bx,by=bukulu(.12,2.2,.03,8,320);e,n=hucre(.3,.42,.30,35,.98,bx,by);kk=sm(-.1,.8,fbm(X*1.6,Y*1.6,65,3));b=lerp(b,rgb('#B7986F'),np.exp(-np.abs(e)/(.004+.02*kk))*.35*kk)
    a=buk(catlak(11,.35,.5,.0013,44,dal=.02,boy=(.8,3),kiv=.08,der=2),.006,12,92);c=buk(catlak(10,-.4,.6,.0010,55,dal=.01,boy=(.4,1.8),kiv=.07,der=1),.005,12,96);b=lerp(b,rgb('#A67D4F'),np.clip(bul(a,.007)*1.8,0,1)*.45);b=lerp(b,rgb('#7E5230'),a*.85);b=lerp(b,rgb('#F8F3E9'),c*.85);kaydet('bej',b,.010)
def afyon():
    u,v=don(.45);b=lerp(rgb('#F4F4F2'),rgb('#E3E5E6'),sm(-.4,.8,fbm(X*1.6,Y*1.6,3,6)));w=v+.16*fbm(u*.9,v*1.4,74,5);b=lerp(b,rgb('#C4C9CD'),sm(.15,.75,fbm(u*.45,w*3.4,38,6))*.62);b=lerp(b,rgb('#9EA6AC'),sm(.40,.85,fbm(u*.5+4,w*4.2,39,7))*.7);b=lerp(b,rgb('#FFFFFE'),sm(.1,.8,fbm(X*3.6,Y*3.6,59,6))*.55)
    a=buk(catlak(9,.45,.12,.0026,45,dal=.007,boy=(1.6,4.2),kiv=.045,der=1),.016,7,98);g=sm(-.6,.5,fbm(X*4,Y*4,50,5));b=lerp(b,rgb('#8D979F'),np.clip(bul(a,.018)*2.4,0,1)*.7*(.3+.7*g));b=lerp(b,rgb('#626D76'),bul(a,.0016)*.9*(.3+.7*g));kaydet('afyon',b,.007)
F=dict(leylak=leylak,siyah=siyah,visne=visne,yesil=yesil,bej=bej,afyon=afyon)
for a in (sys.argv[2].split(',') if len(sys.argv)>2 else F):F[a]()
