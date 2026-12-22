# python3 masa_isle.py <kaynak klasör> <hedef klasör> <uzun kenar px> [ürün…]  : gölgeyi yumuşatır, kırpar, webp yapar, ölçüleri olcu.json'a yazar
import sys,json,os,math
import numpy as np
from PIL import Image
K,H,MX=sys.argv[1],sys.argv[2],float(sys.argv[3]);os.makedirs(H,exist_ok=True);B=json.load(open(f'{K}/bilgi.json'));L=sys.argv[4:] or list(B)
GOLGE=float(os.environ.get('GOLGE','.62'));KAL=int(os.environ.get('KAL','82'));EG=math.radians(30)
O=json.load(open(f'{H}/olcu.json')) if os.path.exists(f'{H}/olcu.json') else {}
for ad in L:
    cap,kr,mx,my,mz=B[ad]
    a=np.asarray(Image.open(f'{K}/{ad}.png').convert('RGBA')).astype('float32')/255;m=np.asarray(Image.open(f'{K}/{ad}_m.png').convert('RGBA')).astype('float32')[...,3]/255
    al=a[...,3];M=np.minimum(m,al);pre=a[...,:3]*al[...,None];S=(al-M)*GOLGE;t=np.clip((S-.012)/.11,0,1);yeni=M+S*t*t*(3-2*t)
    # çok silik gölgeyi sıfırla ki kırpma sıkı olsun
    yeni=np.where(yeni<.012,0,yeni);rgb=np.where(yeni[...,None]>0,pre/np.maximum(yeni[...,None],1e-4),0)
    n=a.shape[0];pc=n/kr
    # sınır: örtü + görünür gölge (alfa>.05)
    g=yeni>.012;ys=np.where(g.any(1))[0];xs=np.where(g.any(0))[0];p=3;y0,y1,x0,x1=max(0,ys[0]-p),min(n,ys[-1]+p+1),max(0,xs[0]-p),min(n,xs[-1]+p+1)
    im=Image.fromarray((np.dstack([np.clip(rgb,0,1),yeni])*255+.5).astype('uint8'),'RGBA')
    # premultiplied küçültme: kenarda koyu iz kalmasın
    PC=min(MX/max(x1-x0,y1-y0)*pc,pc*float(os.environ.get('BUYUT','1')))
    # çerçeve kenarına dayanan gölge yumuşakça sönsün
    if os.environ.get('SON'):
        q=int(n*float(os.environ['SON']));e=np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/q,0,1);e=e*e*(3-2*e);e2=np.minimum(e[:,None],e[None,:]);yeni=M+(yeni-M)*e2;pre=pre*np.where(M>.02,1,e2)[...,None]
        g=yeni>.012;ys=np.where(g.any(1))[0];xs=np.where(g.any(0))[0];y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1;PC=min(MX/max(x1-x0,y1-y0)*pc,pc)
    P=np.dstack([pre,yeni])[y0:y1,x0:x1].astype('float32');w=round((x1-x0)/pc*PC);h=round((y1-y0)/pc*PC)
    k=[np.asarray(Image.fromarray(P[...,i],'F').resize((w,h),Image.LANCZOS)) for i in range(4)];A=np.clip(k[3],0,1);C=np.dstack([np.clip(k[i]/np.maximum(A,1e-3),0,1) for i in range(3)])
    im=Image.fromarray((np.dstack([C,A])*255+.5).astype('uint8'),'RGBA');im.save(f'{H}/{ad}.webp',quality=KAL,method=6,alpha_quality=80)
    # taban noktası (masaya değdiği yer) kırpılmış resimde
    bx=(n/2-mx*pc-x0)/pc;by=(n/2+(my*math.cos(EG)+mz*math.sin(EG))*pc-y0)/pc
    # nesnenin gölgesiz kutusu (ox,oy sol üst; ow,oh boyut), cm
    mv=M[y0:y1,x0:x1]>.12;my_=np.where(mv.any(1))[0];mx_=np.where(mv.any(0))[0]
    O[ad]={k:round(float(v),2) for k,v in dict(w=(x1-x0)/pc,h=(y1-y0)/pc,x=bx,y=by,r=cap/2,ox=mx_[0]/pc,oy=my_[0]/pc,ow=(mx_[-1]+1-mx_[0])/pc,oh=(my_[-1]+1-my_[0])/pc).items()};print(ad,w,h,os.path.getsize(f'{H}/{ad}.webp')//1024,'KB',O[ad])
json.dump(O,open(f'{H}/olcu.json','w'),indent=0)
