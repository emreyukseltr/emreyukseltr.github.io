import cv2,numpy as np,glob,sys
sys.argv=['x'];from PIL import Image,ImageFilter
ham=lambda k:cv2.imread(glob.glob('foto/ham/*'+k+'*')[0])
def bit(c,M,ad,it=6,er=1):
    b=np.zeros((1,65));f=np.zeros((1,65));cv2.grabCut(c,M,None,b,f,it,cv2.GC_INIT_WITH_MASK)
    a=((M==1)|(M==3)).astype(np.uint8)*255;a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,l,s,_=cv2.connectedComponentsWithStats(a);a=np.isin(l,[i for i in range(1,n) if s[i,4]>400]).astype(np.uint8)*255
    a=cv2.erode(a,np.ones((3,3),np.uint8),iterations=er);a=cv2.GaussianBlur(a,(0,0),1.1)
    y,x=np.where(a>20);Image.fromarray(np.dstack([c[:,:,::-1],a])[y.min():y.max()+1,x.min():x.max()+1]).save('st/spk/'+ad+'.png')
def poly(c,P,k,dis=16,ic=16):
    P=(np.array(P,float)*k).astype(int);m=np.zeros(c.shape[:2],np.uint8);cv2.fillPoly(m,[P],1)
    M=np.full(m.shape,0,np.uint8);M[cv2.dilate(m,np.ones((dis,dis),np.uint8))>0]=2;M[m>0]=3;M[cv2.erode(m,np.ones((ic,ic),np.uint8))>0]=1;return M
R=ham('89584d16');k=895/R.shape[1];c=cv2.resize(R,None,fx=k*1.2,fy=k*1.2,interpolation=cv2.INTER_AREA)
P=[(x-900,y) for x,y in [(1348,20),(1380,30),(1398,60),(1398,100),(1440,125),(1465,165),(1470,225),(1490,290),(1510,350),(1526,372),(1522,412),(1495,412),(1482,396),(1440,396),(1348,350),(1250,390),(1215,390),(1205,408),(1168,405),(1163,360),(1188,325),(1205,290),(1225,240),(1230,160),(1258,122),(1303,100),(1299,60),(1318,30)]]
bit(c,poly(c,P,1.2,14,18),'adam')
R=ham('4a1a4109');H,W=R.shape[:2];c=R[:,int(W*.2):int(W*.8)];c=cv2.resize(c,(809,900),interpolation=cv2.INTER_AREA)
P=[(400,16),(460,28),(500,90),(530,155),(548,200),(554,300),(580,450),(600,500),(630,575),(612,584),(585,552),(560,564),(520,552),(405,468),(330,530),(278,572),(245,565),(224,600),(188,600),(183,530),(218,470),(248,340),(260,200),(262,170),(300,130),(320,60),(355,25)]
bit(c,poly(c,P,1,14,18),'sari')
R=ham('2e4fe3f3');k=895/R.shape[1];s=2
src=np.float32([(785,405),(543,567),(110,138),(312,60)])/k;w,h=int(305*s),int(865*s);px,py=260,260
Hm=cv2.getPerspectiveTransform(src,np.float32([(px,py),(px+w,py),(px+w,py+h),(px,py+h)]))
c=cv2.warpPerspective(R,Hm,(w+2*px,h+2*py),flags=cv2.INTER_AREA)
P=np.float32([(385,82),(435,100),(440,150),(530,258),(620,312),(700,352),(752,425),(799,465),(794,497),(750,494),(712,440),(665,460),(600,462),(560,430),(500,378),(522,440),(600,505),(662,528),(676,572),(650,580),(598,552),(468,452),(398,320),(370,272),(250,264),(158,215),(163,172),(300,163)])/k
P=cv2.perspectiveTransform(P[None],Hm)[0]
M=poly(c,P,1,24,30);b=cv2.GaussianBlur(c,(0,0),5).astype(int);pem=(b[...,2]>185)&(b[...,0]>130)&(b[...,2]-b[...,1]>50)&(b[...,0]-b[...,1]>18)
T=np.float32([(158,215),(163,172),(300,160),(330,150),(385,80),(437,98),(442,152),(400,140),(330,165),(380,268),(250,266)])/k;T=cv2.perspectiveTransform(T[None],Hm)[0].astype(int);tm=np.zeros(M.shape,np.uint8);cv2.fillPoly(tm,[T],1);tm=cv2.erode(tm,np.ones((25,25),np.uint8));M[pem&(tm==0)]=0;M[(tm>0)&(M>0)]=1;c2=cv2.resize(c,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA);M=cv2.resize(M,(c2.shape[1],c2.shape[0]),interpolation=cv2.INTER_NEAREST);bit(c2,M,'yatan',6,3)
R=ham('e8832bca');W=R.shape[1];q=W/226;x0,y0,r=(1496-1380)*q if 0 else (1499-1380)*q,0,0
H=R.shape[0];cv2.imwrite('st/spk/sak.jpg',cv2.resize(R,(1130,int(H*1130/W))))
o=Image.new('RGB',(1900,900),(190,160,120));x=0
for f in('adam','sari','yatan'):
    a=Image.open('st/spk/'+f+'.png');print(f,a.size);a.thumbnail((440,880));o.paste(a,(x,0),a);x+=450
a=Image.open('st/spk/sak.jpg');a.thumbnail((500,500));o.paste(a,(x,0));o.save('st/k21.png')
