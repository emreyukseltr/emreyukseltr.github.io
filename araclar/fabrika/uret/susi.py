"""susi: kesilmiş parçalar (susi_kes.py) + tabaklar (susi_tabak.py) -> media/susi/*.webp"""
import sys,os,math;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,numpy as np,cv2
from PIL import Image,ImageFilter
O=foto.R+'media/susi/';os.makedirs(O,exist_ok=True);C='/tmp/ey/fab/su/t-';TB='/tmp/ey/fab/sub/'
N=560
def par(ad,boy,don=0,isik=1.0):
    a=Image.open(C+ad+'.png').convert('RGBA');k=boy*BUY/max(a.size);a=a.resize((max(1,round(a.width*k)),max(1,round(a.height*k))),Image.LANCZOS)
    if don:
        # saydam kenarda renk bozulmasın
        a=a.convert('RGBa').rotate(don,Image.BICUBIC,expand=True).convert('RGBA')
    if ad[:3]=='gyo':
        x=np.asarray(a).astype('f4');x[...,:3]*=np.array([1.09,.99,.93]);a=Image.fromarray(x.clip(0,255).astype('u1'),'RGBA')
    if isik!=1:
        x=np.asarray(a).astype('f4');x[...,:3]=np.clip(255*(x[...,:3]/255)**(1/isik),0,255);a=Image.fromarray(x.astype('u1'),'RGBA')
    return a
def koy(t,a,x,y,yuk=1.0):
    """t üstüne a'yı merkez (x,y)'ye gölgesiyle koyar; ışık sol üstten"""
    al=np.zeros((N,N),'f4');x0,y0=round(x-a.width/2),round(y-a.height/2);m=np.asarray(a.getchannel('A')).astype('f4')/255
    X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(N,x0+a.width),min(N,y0+a.height);al[Y0:Y1,X0:X1]=m[Y0-y0:Y1-y0,X0-x0:X1-x0]
    def g(dx,dy,s,k):
        return cv2.GaussianBlur(cv2.warpAffine(al,np.float32([[1,0,dx],[0,1,dy]]),(N,N)),(0,0),s)*k
    G=1-(1-g(3*yuk,4*yuk,4.5,.62))*(1-g(9*yuk,12*yuk,13,.42));b=np.asarray(t).astype('f4');b[...,:3]*=(1-G[...,None])+G[...,None]*np.array([.20,.13,.10]);t=Image.fromarray(b.clip(0,255).astype('u1'),'RGBA');t.alpha_composite(a,(max(0,x0),max(0,y0)),(max(0,-x0),max(0,-y0)));return t
c=N/2;BUY=1.13
# ad:(tabak rengi,[(parça,boy,dönüş,x,y,ışık)])
U={
'yumurta':('beyaz',[('tam1',268,8,c-6,c-54,1.02),('tam2',268,4,c+2,c+58,1.02)]),
'avokado':('beyaz',[('avo1',240,24,c-22,c-52,1.18),('avo2',236,-38,c+18,c+62,1.18)]),
'yengec-maki':('beyaz',[('hos1',132,0,c-74,c-34,1.05),('hos2',132,10,c+74,c-40,1.05),('hos1',132,130,c+2,c+80,1.05)]),
'maki':('yesil',[('mak1',134,0,c-70,c-70,1.05),('mak2',130,0,c+70,c-66,1.05),('mak3',134,0,c-68,c+72,1.05),('mak4',130,0,c+72,c+72,1.05)]),
'futomaki':('yesil',[('fut1',178,-8,c-84,c-26,1.04),('fut2',178,12,c+84,c+30,1.04)]),
'manti':('yesil',[('gyo1',232,14,c+10,c-86,1.12),('gyo2',232,14,c-4,c+4,1.12),('gyo3',232,14,c-14,c+94,1.12)]),
'karides':('mavi',[('ebi1',262,14,c-4,c-62,1.14),('ebi2',262,-14,c+2,c+58,1.14)]),
'kaliforniya':('mavi',[('cal1',184,0,c-86,c-22,1.04),('cal2',184,0,c+86,c+26,1.04)]),
'yengec-roll':('mavi',[('tur1',196,0,c-88,c-20,1.0),('tur2',196,0,c+88,c+24,1.0)]),
'somon':('mavi',[('sake1',262,20,c-18,c-54,1.16),('sake2',262,-6,c+16,c+58,1.16)]),
'havyar':('sari',[('gun1',190,0,c-84,c-14,1.0),('gun2',190,-4,c+84,c+16,1.0)]),
'ton-roll':('sari',[('yes1',192,0,c-86,c-20,1.02),('yes2',192,0,c+88,c+22,1.02)]),
'ton':('mercan',[('mag1',250,12,c-16,c-58,1.16),('mag2',250,-12,c+14,c+56,1.16)]),
'yilan':('mercan',[('una3',268,16,c-4,c-60,1.12),('una3',268,196,c+4,c+62,1.12)]),
'zencefil':('beyaz',[('zen',250,0,c-44,c-6,1.02),('vas',128,0,c+104,c+60,1.0)]),
}
def yap(ad):
    r,p=U[ad];t=Image.open(TB+'u-'+r+'.png').convert('RGBA')
    for q in p:
        a=par(q[0],q[1],q[2],q[5]);t=koy(t,a,c+(q[3]-c)*BUY,c+(q[4]-c)*BUY,1.15 if q[0][:3] in('mak','fut','hos','cal','tur','yes','gun') else 1)
    t=t.filter(ImageFilter.UnsharpMask(1.1,40,2));t.resize((400,400),Image.LANCZOS).save(O+ad+'.webp',quality=80,alpha_quality=88,method=6)
if __name__=='__main__':
    for ad in (sys.argv[1:] or U):yap(ad)
    if not sys.argv[1:]:
        for r in ('beyaz','yesil','mavi','sari','mercan'):
            a=Image.open(TB+'y-'+r+'.png');print(r,a.getchannel('A').getbbox());a=a.crop((0,30,560,150)).resize((280,60),Image.LANCZOS);a.save(O+'y-'+r+'.webp',quality=82,method=6)
            Image.open(TB+'u-'+r+'.png').resize((120,120),Image.LANCZOS).save(O+'u-'+r+'.webp',quality=80,method=6)
        # tezgâh: açık renk ahşap (fotoğrafın ek yeri olmayan alt yarısı, damar yumuşatılır)
        w=foto.ac('c8b31907').convert('RGB').crop((880,846,2005,1596)).resize((1500,1000),Image.LANCZOS);x=np.asarray(w).astype('f4')/255;g=cv2.GaussianBlur(x,(0,0),70);y=x/g;q=cv2.bilateralFilter(y,9,.09,4);y=1+(q-1)*.62;y=y*np.array([.93,.835,.69])
        Image.fromarray((y.clip(0,1)*255).astype('u1')).save(O+'tezgah.webp',quality=46,method=6)
        # bant dilimi: dışbükey kenarda ışık çizgisi ve alttakine düşen gölge
        a=np.asarray(Image.open(TB+'d-koyu.png').convert('RGBA')).astype('f4');al=a[...,3]/255;H,W=al.shape
        kay=lambda m,dx,s:np.roll(cv2.GaussianBlur(m,(0,0),s) if s else m,dx,1);ic=np.clip(al-np.roll(al,-6,1),0,1);ic[:,:W//2-60]=0;ic=cv2.GaussianBlur(ic,(0,0),1.3)
        c=a[...,:3]*.86+ic[...,None]*np.array([92,102,97]);go=np.zeros((H,W+26),'f4');go[:,:W]=al;go=np.roll(cv2.GaussianBlur(go,(0,0),7),9,1);go[:,:W//2]=0;A=np.zeros((H,W+26),'f4');A[:,:W]=al;C2=np.zeros((H,W+26,3),'f4');C2[:,:W]=c
        T_=A+(1-A)*go*.8;C2=C2*(A/np.maximum(T_,1e-3))[...,None];Image.fromarray(np.dstack([C2.clip(0,255),T_*255]).astype('u1'),'RGBA').resize((224,281),Image.LANCZOS).save(O+'dilim.webp',quality=86,method=6)
