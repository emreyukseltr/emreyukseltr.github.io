import cv2,numpy as np
im=cv2.imread('n/sac.png');k=im.shape[1]/680
P=(np.array([(200,95),(400,92),(490,150),(520,260),(545,400),(585,520),(640,640),(640,740),(600,890),(420,925),(280,915),(80,860),(82,720),(120,600),(118,470),(150,300),(150,220)])*k).astype(np.int32)
bol=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(bol,[P],1)
h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);H,Sa,V=[h[...,i].astype(int) for i in range(3)]
s=((H<24)&(H>2)&(Sa>75)&(V>35)&(bol>0))
gc=np.full(im.shape[:2],cv2.GC_BGD,np.uint8);gc[bol>0]=cv2.GC_PR_BGD;gc[s]=cv2.GC_PR_FGD
ic=np.zeros_like(bol);cv2.fillPoly(ic,[(np.array([(220,120),(400,120),(470,220),(500,420),(530,600),(480,800),(300,830),(170,760),(180,500),(180,260)])*k).astype(np.int32)],1);gc[(ic>0)&(V>40)]=cv2.GC_FGD
f=2;a=cv2.resize(im,None,fx=1/f,fy=1/f,interpolation=cv2.INTER_AREA);g=cv2.resize(gc,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_NEAREST)
cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
m=((g==1)|(g==3)).astype(np.float32);m=cv2.resize(m,(im.shape[1],im.shape[0]));m=np.maximum(cv2.GaussianBlur(m,(0,0),2.2),0)
yu=np.clip((Sa-45)/50,0,1)*((H<26)|(H>176))   # siyah kumas ve acik fon boyanmasin
m=m*cv2.GaussianBlur(yu.astype(np.float32),(0,0),1.0);m=np.clip(m*1.15,0,1)
ince=(cv2.dilate(m,np.ones((25,25)))>.5)&s;m=np.maximum(m,cv2.GaussianBlur(ince.astype(np.float32),(0,0),1.0)*.9)[...,None]
lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2Lab);w=m[...,0]>.6;mu=lab[w].mean(0);print('ort',mu,w.mean())
T=['#E6E2DA','#C8C0AE','#D8B88A','#C8924F','#A86B3C','#B5532C','#7A2436','#4E3124']
res=[]
for i,t in enumerate(T):
    b=np.array([[[int(t[j:j+2],16)/255 for j in(5,3,1)]]],np.float32);q=cv2.cvtColor(b,cv2.COLOR_BGR2Lab)[0,0]
    L=lab[...,0]-mu[0];Lt=q[0]*.80+3 if i<6 else q[0]*.86+2;kn=[.95,.95,.98,1.02,.98,.98,.86,.72][i]
    n=np.dstack([np.clip(Lt+L*kn,1,99),q[1]*(1.12 if i>2 else .95)+(lab[...,1]-mu[1])*.35,q[2]*(1.12 if i>2 else .95)+(lab[...,2]-mu[2])*.35]).astype(np.float32)
    # koyu yerlerde renk azalsin
    d=np.clip(n[...,0:1]/45,.35,1);n[...,1:]*=d
    o=cv2.cvtColor(n,cv2.COLOR_Lab2BGR)*255;o=im*(1-m)+o*m
    o=np.clip(o,0,255).astype(np.uint8)[int(40*k):int(1000*k)];cv2.imwrite('c/kua/ton%d.png'%i,o);res.append(cv2.resize(o,(470,int(470*o.shape[0]/o.shape[1]))))
cv2.imwrite('c/s.png',np.vstack([np.hstack(res[:4]),np.hstack(res[4:])]))
for ad,p,(x,y,w_) in(('ece','6d164249',(.27,.155,.46)),('mert','608adee4',(.06,.055,.80)),('selin','3e3ed50a',(.33,.16,.40))):
    q=cv2.imread('n/p-%s.png'%p);Hh,Ww=q.shape[:2];s_=int(w_*Ww);x0=int(x*Ww);y0=int(y*Hh);c=q[y0:y0+int(s_*1.15),x0:x0+s_];cv2.imwrite('c/kua/%s.png'%ad,cv2.resize(c,(520,598),interpolation=cv2.INTER_AREA))
cv2.imwrite('c/pr.png',np.hstack([cv2.imread('c/kua/%s.png'%a) for a in('ece','mert','selin')]))
