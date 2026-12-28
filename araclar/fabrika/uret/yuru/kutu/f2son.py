import sys;sys.path.insert(0,'/tmp/ey/yr/v')
from hazir import *;from kutu2 import bak
from son import buyut
os.chdir('/tmp/ey/yr/v')
a=oku('kF2.png');g=oku('gF2.png');h,w=a.shape[:2]
def pol(P,s):
    m=np.zeros((h,w),'u1');cv2.fillPoly(m,[np.array(P,'i4')],255);return cv2.GaussianBlur(m.astype('f4')/255,(0,0),s)[...,None]
m=np.maximum(pol([(0,0),(96,0),(96,470),(0,470)],5),pol([(1064,0),(1120,0),(1120,470),(1064,470)],5));gk=cv2.addWeighted(g,1.5,cv2.GaussianBlur(g,(0,0),1.5),-.5,0);a=a*(1-m)+gk*m
# tezgâhın iki yanındaki fazlalık → iki karo yukarıdan fayans
s=65;yk=np.roll(a,s,0)
for P in([(200,378),(306,378),(258,446),(200,446)],[]):
    if not P:continue
    m=pol(P,.8);a=a*(1-m)+yk*m
m=pol([(862,378),(924,378),(924,446),(873,446)],.8);ay=np.roll(a[:,::-1],1145-1119,1);a=a*(1-m)+ay*m
yaz(a,'m1.png')
b=buyut(renk(a,g,1/14,.6,1.3,.7),'F2');H,W=b.shape[:2];T=oku('cik/T.png')
TEZ=[[1/1.15,0,0],[1.176-3.438*.64,0,3.438]]
L,d=bak(cv2.GaussianBlur(T,(0,0),.9),TEZ,-.437,-.0163,W,H)
Y,X=np.mgrid[:H,:W];ust=np.interp(np.arange(W)/2,[0,100,185,290,420,470,555,640,700,800,900,1000,1060,1120],[438,430,395,372,350,315,292,312,322,352,385,395,438,445])*2
al=np.clip((Y-ust[None]-6)/10,0,1)*np.clip((.862*H-Y)/20,0,1)*np.clip((X-150)/60,0,1)*np.clip((2060-X)/60,0,1)
al=al.astype('f4');A,_=bak(al,TEZ,-.437,-.0163,W,H);A=np.where(d,0,A)[...,None];L=renk(L,b,1/9,.8,1.25,.7);yaz(b*(1-A)+L*A,'cik/F2.png')
