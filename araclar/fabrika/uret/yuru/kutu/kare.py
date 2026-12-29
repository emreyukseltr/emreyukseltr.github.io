# bütün kareler: oda (sofra×2 + ana duvar), tezgâh (T fotoğrafı + gövde), terazi
from tek import *
D4=oku8('d4.png');S2=oku8('s2.png');G4=oku8('g4.png');so=oku('cik/F1t.png')
# --- oda ×2 (kırpma x 224…2016): duvarı ana duvarla değiştir, tezgâhı kaldır
RW,RH=S2.shape[1],S2.shape[0];X,Y=np.meshgrid((np.arange(RW,dtype='f4')+.5)/2+224,(np.arange(RH,dtype='f4')+.5)/2)
d2=cv2.resize(D4,(D4.shape[1]//2,D4.shape[0]//2),interpolation=cv2.INTER_AREA).astype('f4');wx,wy=2*(560-224),2*240;WL=np.zeros((RH,RW,3),'f4');WL[wy:wy+d2.shape[0],wx:wx+d2.shape[1]]=d2
O=S2.astype('f4');lu=O.mean(2);koyu=((lu<128)&(O[...,1]>O[...,0]+4)).astype('u1');koyu=cv2.morphologyEx(koyu,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)));koyu=cv2.morphologyEx(koyu,cv2.MORPH_OPEN,np.ones((9,9),'u1'))
n,L,S,_=cv2.connectedComponentsWithStats(koyu);koyu=np.isin(L,[i for i in range(1,n) if S[i,4]>1500])
dm=((X>571.2)&(X<1700.3)&(Y>259.2)&((Y<812)|koyu&(Y<1010)));tz=(X>751)&(X<1541)&(Y>700)
dm=(dm|(tz&(Y<1009))).astype('f4');dm=cv2.GaussianBlur(dm,(0,0),.9)[...,None];O=O*(1-dm)+WL*dm
# süpürgelik ve zemin: tezgâhın altı iki yandan
def alt_dol(O,x0,x1,y0,y1,p):
    # tezgâhın arkasında kalan süpürgelik+zemin: iki yandaki renkler arasında
    xs=np.arange(x0,x1);a=O[y0:y1,x0-p:x0].mean(1,keepdims=True);b=O[y0:y1,x1:x1+p].mean(1,keepdims=True);t=yum((xs-x0)/(x1-x0))[None,:,None];O[y0:y1,x0:x1]=a*(1-t)+b*t;return O
O=alt_dol(O,int((763-224)*2),int((1527-224)*2),1009*2,int(1142.5*2),6)
O=O.clip(0,255).astype('u1');Image.fromarray(O).save('o2.png')
OG=S2.astype('f4')
# --- tezgâh ana dokusu: T iki yana uzatılmış, sınırı temiz
T=np.asarray(Image.open('cik/Tk.png'),'f4');PAD=300;H,W=1280,2240
ust=np.array([[-266,1150],[0,999],[342,795],[420,792],[495,781],[601,757],[755,715],[860,689],[943,666],[985,644],[1024,614],[1058,597],[1090,590],[1122,591],[1138,603],[1150,628],[1226,632],[1297,650],[1400,679],[1533,717],[1640,753],[1745,787],[1800,800],[1900,800],[2240,999],[2506,1150]],'f4')
P=np.vstack([ust,[[2506,1223],[-266,1223]]])+[PAD,0]
# terazi tabanının altı: temiz mermer
T0=oku('cik/T.png');tb=pol([(1808,792),(1810,819),(1823,827),(1837,842),(1870,859),(1915,869),(1966,868),(2013,855),(2016,828),(1995,812),(1960,790)],W,H,.8)[...,None];c1=T0[797:805,1775:1803].mean((0,1));c2=T0[872:890,1985:2025].mean((0,1));yy=np.clip((np.arange(H)-798)/66,0,1)[:,None,None];mer=(c1*(1-yy)+c2*yy)+cv2.GaussianBlur(rng.normal(size=(H,W)).astype('f4'),(0,0),1.2)[...,None]*2
T3=np.where((np.arange(W)[None]>1700)[...,None]&(np.arange(H)<900)[:,None,None],T0,T[...,:3]);T3=T3*(1-tb)+mer*tb
# iki yana uzatma: üst yüzey kaçış noktasına (1120,355) giden ışınlar boyunca, alın ayna
rgb=cv2.copyMakeBorder(T3,0,0,PAD,PAD,cv2.BORDER_REFLECT).astype('f4');xe,ye=np.meshgrid(np.arange(-PAD,W+PAD,dtype='f4'),np.arange(H,dtype='f4'))
dt=np.where(xe<4,4-xe,np.where(xe>W-5,xe-(W-5),0));xh=np.where(xe<4,4+.3*dt,np.where(xe>W-5,W-5-.3*dt,xe));k_=(xh-1120)/np.where(np.abs(xe-1120)<1,1,xe-1120);uz=cv2.remap(T3.astype('f4'),xh.astype('f4'),(355+(ye-355)*k_).astype('f4'),cv2.INTER_LINEAR);q=((dt>0)&(ye<1146)).astype('f4')[...,None];rgb=rgb*(1-q)+uz*q
# yeşil duvar kalıntısı: sınıra bağlı koyu/yeşil pikseller dışarı
r_,g_,b_=[cv2.GaussianBlur(rgb[...,k],(0,0),1) for k in range(3)];ic=pol(P,W+2*PAD,H,.6);dis=cv2.dilate((ic<.5).astype('u1'),np.ones((3,3),'u1'))
aday=(((g_>r_+3)&((r_+g_+b_)<420))|((r_+g_+b_)<150)).astype('u1');xx=np.arange(W+2*PAD)[None]-PAD;yy=np.arange(H)[:,None];kenar_=cv2.dilate(dis,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(141,141)));aday=aday*kenar_*(yy<800);n,L,S,_=cv2.connectedComponentsWithStats(np.maximum(aday,dis));k=set(np.unique(L[dis>0]))-{0};ku=np.isin(L,list(k)).astype('u1')
ku=cv2.morphologyEx(ku,cv2.MORPH_OPEN,np.ones((5,5),'u1'));ku=np.maximum(ku,dis)
TA=cv2.GaussianBlur(1-cv2.dilate(ku,np.ones((3,3),'u1')).astype('f4'),(0,0),1.1);TA=np.minimum(TA,ic)
sil=((TA<.97)&(ic>.02)).astype('u1');TT=cv2.inpaint(rgb.clip(0,255).astype('u1'),cv2.dilate(sil,np.ones((5,5),'u1')),4,cv2.INPAINT_TELEA) # kenar rengi içeriden
TT=np.where((TA<.97)[...,None],TT,rgb.clip(0,255).astype('u1')).astype('u1')
TZ=np.asarray(Image.open('cik/Tz.png'),'f4');ZT=CT[0]+.95*OL
def tezgah(cam,W,H,g=1,ss=2):
    dx,dy=isin(cam,W*ss,H*ss,g);w,h=W*ss,H*ss
    # üst: T, eğik düzlem + arka düzlem ; ön alın + gövde: z=ZF
    m=izd(dx,dy,[p[:3] for p in TEZT],cam,CT,2240,1280,-PAD);yal=((1/(.483*OL)-TEZT[1][0])/TEZT[1][2])*1280-.5
    m2=duzlem(dx,dy,ZF,cam,CT,2240,1280,-PAD);al2=m2[1]>yal;mx=np.where(al2,m2[0],m[0]);my=np.where(al2,m2[1],m[1])
    im=al(np.dstack([TT.astype('f4'),TA*255]),(mx,my),cv2.BORDER_CONSTANT);A1=im[...,3:]/255;im=im[...,:3]
    # gövde: sofra karesinden (×4 kırpma)
    mb=duzlem(dx,dy,ZF,cam,CS,2240*4,1280*4,752*4,760*4);gv=al(G4,mb).astype('f4');bx,by=mb[0]/4+752,mb[1]/4+760
    mb2=duzlem(dx,dy,ZF,cam,CS,2240*2,1280*2,448,0);gv2=al(S2,mb2).astype('f4');gv=np.where((by>1106)[...,None],gv2,gv)
    f=2240*4/1.;yu=lambda v,e,s:np.clip((v-e)*s+.5,0,1);pk=1.42*0+W*ss/2240*(ZF-CS[0])/(ZF-cam[0])/g
    gA=(yu(bx,766.4,pk)*yu(1523,bx,pk)*(by<1097)+yu(bx,772,pk)*yu(1515,bx,pk)*(by>=1097))*yu(1142.5,by,pk)*(by>772)
    gölge=1-.34*np.exp(-np.maximum(by-776.5,0)/3.2);gv=gv*gölge[...,None]
    A2=gA[...,None];a=A1+A2*(1-A1);o=(im*A1+gv*A2*(1-A1))/np.maximum(a,1e-4)
    # küçült (alfa çarpılmış)
    q=cv2.resize(np.dstack([o*a,a]),(W,H),interpolation=cv2.INTER_AREA);a=q[...,3:];return np.dstack([q[...,:3]/np.maximum(a,1e-4),a*255])
def terazi(cam,W,H,g=1,ss=2):
    dx,dy=isin(cam,W*ss,H*ss,g);m=duzlem(dx,dy,ZT,cam,CT,2240,1280);a=al(TZ[...,3],m,cv2.BORDER_CONSTANT)/255;c=al(TZ[...,:3],m);q=cv2.resize(np.dstack([c*a[...,None],a]),(W,H),interpolation=cv2.INTER_AREA);a=q[...,3:];return np.dstack([q[...,:3]/np.maximum(a,1e-4),a*255])
def oda(cam,W,H,ss=2):
    dx,dy=isin(cam,W*ss,H*ss);m=izd(dx,dy,SAL29,cam,CS,2240*2,1280*2,448,0);o=al(O,m).astype('f4')
    if cam!=CS:# duvar kısmı doğrudan 4 kat duvardan
        w=duzlem(dx,dy,WD,cam,CS,2240*4,1280*4,2240,960);x,y=w[0]/4+560,w[1]/4+240;t=al(D4,w).astype('f4');k=((x>574)&(x<1697)&(y>262)&(y<810)).astype('f4')[...,None];o=o*(1-k)+t*k
    return cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA)
def ust_(alt,*k):
    for i in k:a=i[...,3:]/255;alt=alt*(1-a)+i[...,:3]*a
    return alt
if __name__=='__main__':
    import concurrent.futures as cf
    W,H=2240,1280
    # sofra: tam kare; kırpmanın dışı özgün
    a=oda(K1,W,H);x=np.arange(W);m=np.clip(np.minimum(x-228,2012-x)/12,0,1)[None,:,None];s=so*(1-m)+a*m;yaz(s,'y/sofra.png')
    GK=.8
    for n,cam,g in(('1',K1,GK),('2',K2,1),('3',K3,1)):
        t=tezgah(cam,W,H,g);yaz(t[...,:3],f'y/tezgah{n}.png',t[...,3]);z=terazi(cam,W,H);yaz(z[...,:3],f'y/terazi{n}.png',z[...,3])
        if n!='1':yaz(oda(cam,W,H),f'y/duvar{n}.png')
    t1=tezgah(K1,W,H);z1=terazi(K1,W,H);tam=ust_(s,t1,z1);yaz(tam,'y/tam1.png');yaz(t1[...,:3],'y/tezgah1m.png',t1[...,3])

    # salon (2.35): aynı duvar + sofranın tezgâhı düz izdüşümle
    B0=oku('salon0.png');h,w=B0.shape[:2];q=1.42/1.97;sf=w/2240*q;X=1120+((np.arange(w,dtype='f4')+.5)/w-.5)*2240/q;Y=640+((np.arange(h,dtype='f4')+.5)/h-.5)*1280/q+0.;dyk=(CS[1]-CD[1])/(B*1.42)*1280;Y=Y+dyk;X,Y=np.meshgrid(X,Y)
    D1=cv2.resize(D4,(D4.shape[1]//4,D4.shape[0]//4),interpolation=cv2.INTER_AREA);D1=cv2.GaussianBlur(D1.astype('f4'),(0,0),.45);wl=al(D1,(X-560-.5,Y-240-.5))
    lu=B0.mean(2);k=((lu<128)&(B0[...,1]>B0[...,0]+4)).astype('u1');k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),'u1'));n_,L_,S_,_=cv2.connectedComponentsWithStats(k);k=np.isin(L_,[i for i in range(1,n_) if S_[i,4]>300])
    m=((X>571.2)&(X<1700.3)&(Y>259.2)&((Y<800)|k&(Y<1010)))|((X>749)&(X<1543)&(Y>700)&(Y<1009));m=cv2.GaussianBlur(m.astype('f4'),(0,0),.7)[...,None];C=B0*(1-m)+wl*m
    fx=lambda v:int(round(((v-1120)*q/2240+.5)*w));fy=lambda v:int(round(((v-dyk-640)*q/1280+.5)*h));C=alt_dol(C,fx(763),fx(1527),fy(1009),fy(1143),3)
    for L in(t1,z1):
        r=cv2.GaussianBlur(np.dstack([L[...,:3]*L[...,3:]/255,L[...,3]]).astype('f4'),(0,0),.55);r=al(r,(X-.5,Y-.5),cv2.BORDER_CONSTANT);C=C*(1-r[...,3:]/255)+r[...,:3]
    yaz(C,'y/salon.png')
