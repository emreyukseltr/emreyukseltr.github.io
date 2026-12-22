import cv2,numpy as np,math
im=cv2.imread('n/kadran.png')[0:2988,432:3632]  # 3200x2988
W,H=1000,934; im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
s=W/800; cx,cy=400*s,420*s
im[:,:,0]=np.minimum(im[:,:,0],im[:,:,1]*.75+4);im[600:684,292:324]=np.minimum(im[600:684,292:324],np.repeat(im[600:684,280:284].mean(1,keepdims=True),32,1)+3)   # mavi leke
tip=np.array([(150-108)*s,340*s]); d=tip-np.array([cx,cy]); L=np.hypot(*d); u=d/L; n=np.array([-u[1],u[0]])
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=xx-cx;Y=yy-cy
t=X*u[0]+Y*u[1]; v=X*n[0]+Y*n[1]   # t: gobekten uca, v: dikey uzaklik
a,b=(-24*s,20*s)
print('n',n)
def al(off):
    mx=(cx+t*u[0]+off*n[0]).astype(np.float32);my=(cy+t*u[1]+off*n[1]).astype(np.float32)
    return cv2.remap(im,mx,my,cv2.INTER_LINEAR)
A=np.median([al(a+o) for o in(-2,0,2)],0);B=np.median([al(b+o) for o in(-2,0,2)],0)
k=np.clip((v-a)/(b-a),0,1)[...,None]; dol=A*(1-k)+B*k; dol=cv2.GaussianBlur(dol,(0,0),3)
m=((t>80*s)&(t<L+16*s)&(v>a)&(v<b)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]
bos=im*(1-m)+dol*m
fark=np.clip(im-bos,0,255)*(m>0.02)*(t>95*s)[...,None]
# igneyi yukari baksin diye dondur
aci=math.degrees(math.atan2(u[0],-u[1])); M=cv2.getRotationMatrix2D((cx,cy),aci,1); M[0,2]+=40-cx; M[1,2]+=(L+20*s)-cy
ig=cv2.warpAffine(fark,M,(80,int(L+20*s-86*s)),flags=cv2.INTER_CUBIC)
ig=np.clip(ig*1.25,0,255); al_=ig.max(2); al_[al_<9]=0; al_=np.clip(al_*1.25,0,255)
yk=np.linspace(0,1,ig.shape[0])[:,None,None];renk=np.array([18,140,255])*(1-yk)+np.array([30,176,255])*yk;ic=np.clip(ig/255,0,1).max(2,keepdims=True);rgb=np.where(al_[...,None]>0,ig/np.maximum(al_[...,None],1)*255,0);rgb=renk*(.55+.55*ic)*np.ones_like(rgb);al_=np.clip(al_*(1.35+2.2*yk[:,:,0]**3),0,255)
cv2.imwrite('c/oto/ibre.png',np.dstack([np.clip(rgb,0,255),al_]).astype(np.uint8))
kn=np.minimum(np.minimum(xx,W-1-xx)/60,np.minimum(yy/20,(H-1-yy)/10)); kn=np.clip(kn,0,1)[...,None]
bos=np.clip(bos-15,0,255)*1.06*kn
cv2.imwrite('c/oto/kadran.png',np.clip(bos,0,255).astype(np.uint8))
print('ibre',ig.shape,'aci',aci,'L',L,'origin y from strip top',L+20*s)
t1=cv2.imread('c/oto/kadran.png');p=np.zeros((H,W+100,3),np.uint8);p[:,:W]=t1;p[:ig.shape[0],W+10:W+90]=np.clip(rgb*al_[...,None]/255,0,255);cv2.imwrite('c/k.png',p)
