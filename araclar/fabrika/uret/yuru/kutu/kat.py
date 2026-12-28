# tezgâhı, teraziyi ve fayans duvarı ayrı katmanlara böler (T: 3.837'den, F2: 3.4'ten)
import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *;from kutu2 import bak;from terazi import bm
os.chdir('/tmp/ey/yr/v');W,H=2240,1280;Y,X=np.mgrid[:H,:W].astype('f4')
T=oku('cik/T.png');F2=oku('cik/F2.png')
def pol(P,s=1.):
    m=np.zeros((H,W),'u1');cv2.fillPoly(m,[np.array(P,'i4')],255,cv2.LINE_AA);return cv2.GaussianBlur(m.astype('f4')/255,(0,0),s)
gen=lambda m,r:cv2.dilate(m.astype('f4'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
def per(sat,lo,hi):
    # çizgi aralığı (kesirli) ve fazı
    p=sat-cv2.GaussianBlur(sat[:,None].astype('f4'),(0,0),25)[:,0];n=np.arange(len(p));P=max(((abs((p*np.exp(-2j*np.pi*n/q)).sum()+0)+abs((p*np.exp(-4j*np.pi*n/q)).sum())),q) for q in np.arange(lo,hi,.05))[1];return P
def yatay(a,m,P,k=8):
    # maskeyi aynı satırın P aralıklı komşularından doldurur (derz çizgileri tutar)
    S=np.zeros_like(a);A=np.zeros((H,W),'f4');mk=(m<.02).astype('f4')
    for q in range(1,k+1):
        for s in(-1,1):
            M=np.float32([[1,0,s*q*P],[0,1,0]]);w=cv2.warpAffine(mk,M,(W,H),flags=cv2.INTER_LINEAR);w=(w>.99)*.35**q;S+=cv2.warpAffine(a,M,(W,H))*w[...,None];A+=w
    o=S/np.maximum(A,1e-9)[...,None];m=cv2.GaussianBlur(m,(0,0),1.5)[...,None];ok=(A>0)[...,None];return np.where(ok,a*(1-m)+o*m,a)
def dusey(a,ust,P):
    # her sütunda ust(x) altını üstteki fayans sırasıyla sürdürür
    k=np.ceil(np.maximum(Y-ust[None],0)/P);return cv2.remap(a,X,(Y-k*P).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
sc=lambda x,xs,ys:np.interp(x,xs,ys).astype('f4');x=np.arange(W)
lum=lambda a:a.mean(2)
# ---- T
def lamba(a,P):
    # lambaların çevresindeki eski derzleri komşu fayanslarla değiştirir
    m=np.zeros((H,W),'f4')
    for x0,x1 in((440,760),(960,1290),(1500,1800)):
        b=(lum(a)[:330,x0:x1]>118).astype('u1');b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((11,11),'u1'));n,L,S_,_=cv2.connectedComponentsWithStats(b);k=1+np.argmax(S_[1:,4]);l=(L==k).astype('u1');cx=S_[k,0]+S_[k,2]//2;print('lamba',x0+S_[k,0],S_[k])
        for r in range(330):
            i=np.flatnonzero(l[r])
            if len(i):l[r,i[0]:i[-1]+1]=1
        l=cv2.dilate(l,np.ones((9,9),'u1'));l[:S_[k,1]+14,cx-26:cx+27]=1;q=1-l.astype('f4');q[:,:12]=0;q[:,-12:]=0;q[-20:]=0;m[:330,x0:x1]=q
    kap=np.zeros((H,W),'f4')
    for x0,x1 in((440,760),(960,1290),(1500,1800)):kap[:330,x0:x1]=1
    S=np.zeros_like(a);A=np.zeros((H,W),'f4')
    for q in range(1,9):
        for s in(-1,1):
            M=np.float32([[1,0,s*q*P],[0,1,0]]);w=(cv2.warpAffine(1-kap,M,(W,H))>.99)*.35**q;S+=cv2.warpAffine(a,M,(W,H))*w[...,None];A+=w
    m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]*(A>0)[...,None];return a*(1-m)+S/np.maximum(A,1e-9)[...,None]*m
PT=per(lum(T)[40:700,30:420].mean(1),80,96);PTx=per(lum(T)[440:560,300:1500].mean(0),80,96);print('T aralık',PT,PTx)
T=lamba(T,PTx)
ust=np.array([[0,999],[342,795],[420,795],[495,781],[601,757],[755,715],[860,689],[943,666],[990,640],[1026,611],[1060,595],[1120,587],[1165,607],[1226,638],[1297,647],[1400,677],[1533,715],[1640,751],[1745,785],[1800,797],[1900,797],[1993,837],[2240,999]],'f4')
aT=pol(np.vstack([ust,[[2240,1280],[0,1280]]]),1.3)
r_,g_,b_=[cv2.GaussianBlur(T[...,k],(0,0),1) for k in range(3)];renkli=((r_-b_>20)&(r_-g_>-1)&(X>1660)&(X<2150)&(Y>180)&(Y<610)&((Y>258)|(X>1885))).astype('f4')
b2=np.maximum(bm,0);dz_=((X>2048)&(X<2098)&(Y>300)&(Y<600)).astype('f4');bg=np.clip(np.maximum(np.maximum(gen(renkli,7),dz_),gen(b2,6)),0,1);kg=gen((b2*(Y>700)).astype('f4'),3)
kT=cv2.inpaint(T.clip(0,255).astype('u1'),((kg>.1)&(aT>.02)).astype('u1')*255,5,cv2.INPAINT_TELEA).astype('f4');kT=np.where((kg>.1)[...,None]&(aT>.02)[...,None],kT,T)
yaz(kT,'cik/Tk.png',aT*255)
wT=yatay(T,bg*(aT<.5),PTx);sin=sc(x,[0,342,1900,2240],[868,780,770,868]);sin=np.minimum(sin,sc(x,ust[:,0],ust[:,1])-6);wT=dusey(wT,sin,PT);ic_=lambda m:(1-cv2.GaussianBlur(cv2.erode((m>.5).astype('f4'),np.ones((151,151),'u1'),borderType=cv2.BORDER_CONSTANT,borderValue=1),(0,0),6))*255
yaz(wT,'cik/Tw.png',ic_(aT))
P2=per(lum(F2)[90:560,290:560].mean(1),58,72);P2x=per(lum(F2)[90:200,290:640].mean(0),58,72);print('F2 aralık',P2,P2x)
zm,d=bak(np.maximum(np.maximum(b2,gen(renkli,3)),dz_*(Y<520)).astype('f4'),[[1/.95,0,0]],-.437,-.0163,W,H);zm=np.where(d,0,zm);zg=np.clip(gen(zm,15),0,1)
c=np.clip((F2[...,0]-F2[...,1]-6)/14,0,1)*(X>1500)*(X<1880)*(Y>270)*(Y<790)*(1-np.clip((X<1540)*1.,0,1));zg=np.maximum(zg,gen(cv2.morphologyEx(c.astype('f4'),cv2.MORPH_OPEN,np.ones((3,3))),7))
def pr(p):
    y=p[1]/H;q=max(1/1.15,1.176-3.438*.64+3.438*y);z=1/q;s=z/(z+.437);return [W/2+(p[0]-W/2)*s,H/2+(p[1]-H/2)*s+.0163/(2*F*(z+.437))*H]
u2=np.array([pr(p) for p in ust[1:-2]],'f4');print('köşeler',u2[0].round(),u2[-1].round())
zg=zg*(1-((X<1566)&(Y>350)))
a2=pol(np.vstack([[[515,890]],u2,[[1745,890],[1745,1280],[574,1280],[574,954],[515,954]]]),1.2)
kz=np.where(d,0,bak((b2*(Y>700)).astype('f4'),[[1/.95,0,0]],-.437,-.0163,W,H)[0]);m=((gen(kz,5)>.1)&(a2>.02));k2=cv2.inpaint(F2.clip(0,255).astype('u1'),m.astype('u1')*255,5,cv2.INPAINT_TELEA).astype('f4');k2=np.where(m[...,None],k2,F2);lk=np.hypot(X-1142,Y-866)<20 # leke
k2=cv2.inpaint(k2.clip(0,255).astype('u1'),lk.astype('u1')*255,5,cv2.INPAINT_TELEA).astype('f4');yaz(k2,'cik/F2k.png',a2*255)
w2=yatay(F2,zg*(a2<.5),P2x)
# temiz fayans: tavanın altındaki sıralar aşağı doğru
n0=np.arange(95,95+2*P2);y0=95+np.argmax(cv2.GaussianBlur(lum(F2)[95:95+int(P2)+1,300:620].mean(1)[:,None],(0,0),1)[:,0]);D=y0+np.mod(Y-y0,2*P2);t=cv2.remap(F2,X,D.astype('f4'),cv2.INTER_LINEAR);print('derz',y0)
g=np.median(F2[912:950,290:500].reshape(-1,3),0)/np.median(t[912:950,290:500].reshape(-1,3),0);print('ton',g);t=t*(1+(g-1)*np.clip((Y-560)/300,0,1)[...,None])
in_=((X>276)&(X<2006)).astype('f4')
# sağdaki yansımayı soldan aynala (eski terazi izleri gider), tezgâhın üstünü yukarıdaki sıralarla kapat
pc=lum(w2)[100:200].mean(0);pc=pc-cv2.GaussianBlur(pc[None],(0,0),25)[0];de=min((np.abs(pc[1720:2000]-pc[(2292+e-np.arange(1720,2000))]).mean(),e) for e in range(-40,41))[1];print('ayna',de)
ay=cv2.remap(w2,(2292+de-X).astype('f4'),Y,cv2.INTER_LINEAR);q=((X>1700)&(X<2004)&(Y>200)|(X>1562)&(X<2004)&(Y>328)|(X>1486)&(X<2004)&(Y>326)&(Y<354))
P_=y0+round((690-y0)/P2)*P2;q=(((X>1700)&(Y>200))|((X>1562)&(Y>328))|((X>1486)&(Y>326)&(Y<354)))&(X<2006)&(Y<P_+4);q=cv2.GaussianBlur(q.astype('f4'),(0,0),1.5)[...,None];w2=w2*(1-q)+ay*q
sn=np.where((x>600)&(x<1640),np.minimum(sc(x,u2[:,0],u2[:,1])-80,P_-2),P_-2);sn=np.where((x<276)|(x>2006),5000,sn).astype('f4');pk=P_+round((905-P_)/P2)*P2;yn=dusey(w2,sn,P2);k_=((Y<pk+1)|((X>578)&(X<1740))).astype('f4')*in_*(a2*0+1);k_=cv2.GaussianBlur(k_,(0,0),.8)[...,None];k_=np.where((Y>sn[None])[...,None],k_,0);w2=w2*(1-k_)+yn*k_
yaz(w2,'cik/F2w.png',ic_(a2))
