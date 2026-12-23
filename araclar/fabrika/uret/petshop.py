"""petshop görselleri: hayvanlar (zk.kes ile kesilmiş png'ler), cam kap ve mama taneleri. Kaynak klasör: argv[1]. python3 -I araclar/fabrika/uret/petshop.py /tmp/ey/yp/pet"""
import sys,os
import numpy as np,cv2
from PIL import Image,ImageFilter
G=sys.argv[1]+'/';H=os.path.dirname(os.path.abspath(__file__))+'/../../../media/petshop/'
def kenar(i,ic=1.5,mavi=0):
    a=np.asarray(i).astype('f4');al=a[...,3]/255
    m=Image.fromarray(np.uint8(al*255)).filter(ImageFilter.GaussianBlur(ic));m=np.asarray(m,'f4')/255;al2=np.clip((np.minimum(al,m)-.38)/.55,0,1)
    if mavi:# koyu mavi arka plandan kalan kenar rengi
        r,g,b=a[...,0],a[...,1],a[...,2];gr=.45*r+.45*g+.1*b;k=np.clip((np.maximum(g,b)-r-14)/40,0,1)*np.clip(1.25-m,0,1)**.4
        for c in range(3):a[...,c]=a[...,c]*(1-k)+gr*.8*k
    n,e,st,_=cv2.connectedComponentsWithStats((al2>.25).astype('u1'));al2*=(e==1+np.argmax(st[1:,4]))|(al2<=.25)*(cv2.dilate((e==1+np.argmax(st[1:,4])).astype('u1'),np.ones((5,5)))>0) # kopuk bıyık parçaları
    a[...,3]=al2*255;return Image.fromarray(a.clip(0,255).astype('u1'))
def yaz(ad,i,h,q=82):
    i=i.crop(i.getchannel('A').point(lambda v:255*(v>40)).getbbox());w=round(i.width*h/i.height);i=i.resize((w,h),Image.LANCZOS);i.save(H+ad+'.webp',quality=q,method=6,alpha_quality=90);print(ad,i.size,os.path.getsize(H+ad+'.webp')//1024,'KB')
yaz('kopek',kenar(Image.open(G+'kopek.png')),1000);yaz('yavru',kenar(Image.open(G+'yavru.png')),1000);yaz('kedi',kenar(Image.open(G+'kedi.png'),1.2,1),860);yaz('yavruk',kenar(Image.open(G+'yavruk.png'),1.2),860)
k=np.asarray(Image.open(G+'kap.png')).astype('f4');k[...,:3]*=k[...,3:]/255;b=np.dstack([cv2.bilateralFilter(cv2.medianBlur(k[...,c].astype('u1'),3).astype('f4'),9,16,5) for c in range(4)]);b[...,:3]=np.where(b[...,3:]>.5,b[...,:3]*255/np.maximum(b[...,3:],.5),0) # çizimin kumlanması
k=Image.fromarray(b.clip(0,255).astype('u1'));k.save(H+'kap.webp',quality=70,method=6,alpha_quality=70);print('kap',k.size,os.path.getsize(H+'kap.webp')//1024,'KB')
m=Image.open(G+'mama.png').resize((512,384),Image.LANCZOS);m.save(H+'tane.webp',quality=86,method=6);print('tane',os.path.getsize(H+'tane.webp')//1024,'KB')
