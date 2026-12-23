"""parke görselleri: salon fotoğrafı (c94c27ae), zemin maskesi + ışık haritası, altı ahşap (her biri 6 tahtalık dikey şerit).
python3 -I araclar/fabrika/uret/parke.py [oda] [ahsap]"""
import sys,os
H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H+'..');M=H+'../../../media/parke/'
import numpy as np,cv2,foto
from PIL import Image
def yaz(a,ad,q=82):Image.fromarray(a.clip(0,255).astype('u1')).save(M+ad,quality=q,method=6);print(ad,a.shape[1],a.shape[0],os.path.getsize(M+ad)//1024,'KB',flush=True)
G='/tmp/ey/yp/parke/'
if 'oda' in sys.argv[1:] or len(sys.argv)<2:
    import zk
    im=foto.ac('c94c27ae').convert('RGB').resize((1920,1080),Image.LANCZOS);n=lambda *p:[(x/1920,y/1080) for x,y in p]
    m=np.asarray(zk.maske(im,n((1000,820),(1250,1010),(700,1030),(960,690),(1500,760),(1720,715),(400,1040)),n((300,820),(600,680),(1150,600),(1750,860),(1530,620),(1720,620),(1880,560),(570,900)))).astype('f4')/255
    # yalnız zeminin olabileceği yer: duvar dibinin altı
    P=np.array([(0,1080),(0,1012),(372,848),(560,845),(860,700),(858,626),(712,611),(706,585),(800,592),(885,597),(900,628),(1420,694),(1440,668),(1600,684),(1780,705),(1800,735),(1920,752),(1920,1080)],'i4');k=np.zeros((1080,1920),'f4');cv2.fillPoly(k,[P],1);m=np.maximum(m,cv2.morphologyEx((m>.5).astype('f4'),cv2.MORPH_CLOSE,np.ones((1,13),'u1'))*(np.arange(1920)>1560));m=m*k   # sağdaki derz çizgisi maskede yarık bırakıyordu
    im=np.asarray(im).astype('f4');y=im.mean(2)
    # ışık haritası: derz çizgilerini sil, dokuyu yumuşat, gölgeleri koru
    s=cv2.inpaint(cv2.medianBlur(y.astype('u1'),21),(m<.5).astype('u1')*255,9,cv2.INPAINT_TELEA) if 0 else cv2.medianBlur(cv2.medianBlur(y.astype('u1'),15),21).astype('f4');s=cv2.bilateralFilter(s.astype('f4'),0,14,9)
    np.save(G+'m.npy',m);yaz(im,'oda.webp',80);r=float(np.median(s[m>.9]));print('zemin ortası',r)
    e=np.zeros((1080,1920,3),'f4');e[...,0]=m*255;e[...,1]=s*(128/r);e[...,2]=0;e=e[540:];yaz(e,'zemin.webp',88)   # yalnız alt yarı
    d=im.copy();d[...,0]=d[...,0]*(1-m*.6)+m*.6*255;Image.fromarray(d.astype('u1')).save(G+'mk.jpg');Image.fromarray(e[...,1].clip(0,255).astype('u1')).save(G+'sk.jpg')
if 'ahsap' in sys.argv[1:] or len(sys.argv)<2:
    def tahta(ad,L,don,renk,ko,q=78):
        """L: tahta kutuları (0-1), don: damar düşeyse 1; renk: hedef ortalama; ko: damar karşıtlığı"""
        O=[]
        for f,k in L:
            i=foto.ac(f).convert('RGB');w,h=i.size;i=i.crop([round(v*(w if j%2==0 else h)) for j,v in enumerate(k)])
            if don:i=i.transpose(Image.ROTATE_90)
            a=np.asarray(i.resize((1024,160),Image.LANCZOS)).astype('f4');lo=cv2.GaussianBlur(a,(0,0),120);ton=a.mean((0,1));a=a/np.maximum(lo,1)
            a=1+(a-1)*ko;g=ton.mean()/ (ton.mean()+1e-6)
            O.append(np.clip(a*np.array(renk,'f4')*TON[len(O)%6],0,255))
        yaz(np.vstack(O),ad+'.webp',q);return np.vstack(O)
    TON=[1,.95,1.05,.985,1.025,.92]
    A=[('7a2354e1',(.125+i*.085,.02,.125+i*.085+.083,.98)) for i in range(6)];B=[('7bc10754',(.02+i*.16,.3,.02+i*.16+.1,.99)) for i in range(6)]
    C=[('4560553a',(a,.01,b,.99)) for a,b in((.137,.300),(.320,.468),(.490,.645),(.660,.808),(.828,.968),(.137,.300))];E=[('73e4249d',(.02,.03+i*.155,.9,.03+i*.155+.15)) for i in range(6)]
    F=[('8eb83260',(.03,.04+i*.155,.97,.04+i*.155+.15)) for i in range(6)]
    K=[tahta('mese',A,1,(206,170,128),1.05),tahta('kum',B,1,(186,172,154),.95),tahta('akca',E,0,(226,202,166),1.25),tahta('ceviz',C,1,(112,76,53),1.0),tahta('merbau',C,1,(150,82,48),1.0),tahta('fume',F,0,(92,78,68),.9)]
    Image.fromarray(np.hstack([k[:,:600] for k in K]).astype('u1')).resize((1800,480)).save(G+'ah.jpg')
