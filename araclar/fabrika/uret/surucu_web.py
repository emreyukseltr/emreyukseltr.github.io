"""surucu_kursu/zemin/direksiyon çizimleri -> media/surucu-kursu. python3 uret/surucu_web.py"""
from PIL import Image,ImageFilter
import numpy as np,os,cv2
K='/tmp/ey/yp/kurs/';M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../media/surucu-kursu/');os.makedirs(M,exist_ok=True)
def y(a,ad,q,**k):a.save(M+ad+'.webp',quality=q,method=6,**k);print(ad,a.size,os.path.getsize(M+ad+'.webp')//1024)
AD=('okul','hatch','sedan','van');B=Image.new('RGBA',(1024,2048));V=np.zeros((1024,512,3),'u1')
for i,a in enumerate(AD):
    im=np.array(Image.open(K+a+'.png')).astype('f4');al=im[...,3:]/255;pm=im[...,:3]*al;pm=cv2.resize(pm,(1024,512),interpolation=cv2.INTER_CUBIC);al=cv2.resize(al,(1024,512),interpolation=cv2.INTER_CUBIC)[...,None].clip(0,1)
    # saydam kenara komşu renk taşsın (sıkıştırma halesi olmasın)
    dol=pm.copy();w=al.copy()
    for s in(3,9,27):bl=cv2.GaussianBlur(dol,(0,0),s);bw=cv2.GaussianBlur(w,(0,0),s)[...,None] if w.ndim==3 and w.shape[2]==1 else cv2.GaussianBlur(w,(0,0),s);bw=bw.reshape(512,1024,1);dol=dol+(1-w)*bl/np.maximum(bw,.02)*np.minimum(1,bw*50);w=np.minimum(1,w+(1-w)*np.minimum(1,bw*50))
    B.paste(Image.fromarray(np.dstack([dol.clip(0,255),al*255]).round().astype('u1'),'RGBA'),(0,i*512))
    d=np.load(K+a+'-veri.npy');d=np.dstack([cv2.medianBlur(d[...,j].astype('f4'),5) for j in range(3)]);d[...,:2]=cv2.GaussianBlur(d[...,:2],(0,0),1.1);d=cv2.resize(d,(512,256),interpolation=cv2.INTER_AREA)
    V[i*256:i*256+256]=(np.dstack([d[...,0]*.5+.5,d[...,1]*.5+.5,d[...,2]/2]).clip(0,1)*255).round()
y(B,'araba-g',86,alpha_quality=95,exact=True);y(B.resize((512,1024),1),'araba-t',88,alpha_quality=95,exact=True);y(Image.fromarray(V),'veri',95)
Z=Image.open(K+'zemin.png').convert('RGB');pm=Z.width/28.5;y(Z.resize((2048,1024),1),'zemin-g',66);y(Z.crop((round(7*pm),0,round(25*pm),Z.height)).resize((1024,1024),1),'zemin-t',62)
y(Image.open(K+'golge.png').convert('L').resize((1024,512),1),'golge',62)
A=Image.open(K+'agac.png');pm=A.width/28.5;y(A.crop((round(21.9*pm),0,A.width,A.height)).resize((512,1024),1),'agac',74,alpha_quality=80)
y(Image.open(K+'direksiyon.png').resize((600,600),1),'direksiyon',84,alpha_quality=92)
pm=Z.width/28.5;y(Z.crop((round(1*pm),round(1*pm),round(10.5*pm),round(10.5*pm))).resize((760,760),1),'asfalt',58)
# takvimdeki araba: burnu yukarı, güneşli
o=Image.open(K+'okul.png');n=np.load(K+'okul-veri.npy');im=np.array(o).astype('f4')/255;S=np.array([.36,-.62,.70]);S/=np.linalg.norm(S);nz=np.sqrt((1-n[...,0]**2-n[...,1]**2).clip(0));nl=(n[...,0]*S[0]+n[...,1]*S[1]+nz*S[2]).clip(0);c=im[...,:3]**2.2*(.62+1.75*nl[...,None]);c=(1-np.exp(-c*1.55))**(1/2.2);o=Image.fromarray((np.dstack([c,im[...,3]])*255).round().astype('u1'),'RGBA').rotate(90,expand=True);w,h=o.size;o=o.crop((round(w*.5-1.18*w/2.4),round(h*.5-2.2*h/4.8),round(w*.5+1.18*w/2.4),round(h*.5+2.1*h/4.8)));o=o.resize((150,round(150*o.height/o.width)),1);y(o,'araba',84,alpha_quality=90)
