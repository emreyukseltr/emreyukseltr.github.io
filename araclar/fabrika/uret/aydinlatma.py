"""aydinlatma: fa1f34c5 (kır evi odası) → gündüz ışığı çıkarılmış oda + 2x2 atlas (sol üst nx, sağ üst ny, sol alt yakınlık, sağ alt cam); lambalar"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,zk,numpy as np,cv2,json
from PIL import Image,ImageDraw
O=foto.R+'media/aydinlatma/';os.makedirs(O,exist_ok=True);Lz=Image.LANCZOS;f,r=.62,.70
def oda():
    im=foto.ac('fa1f34c5').convert('RGB').resize((1920,1280),Lz);W,H=im.size;A=np.asarray(im).astype('f4')/255
    s=1036/W;w0,h0=[max(14,round(v*s/14)*14) for v in im.size];d=zk.S('derin/model.onnx').run(None,{'pixel_values':zk.X(im,w0,h0)})[0][0];d=(d-d.min())/(d.max()-d.min());D=cv2.resize(d.astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
    q=Image.new('L',(W*2,H*2));dr=ImageDraw.Draw(q);k=W*2/1100
    for p in [[(609,128),(714,126),(713,209),(606,208)],[(606,214),(713,214),(711,296),(604,290)],[(604,298),(710,303),(708,383),(603,373)],[(602,380),(707,389),(701,463),(599,450)],[(756,126),(878,124),(874,213),(755,212)],[(754,219),(874,220),(870,304),(752,301)],[(751,307),(869,313),(863,396),(748,387)],[(746,394),(861,403),(852,478),(741,466)],[(100,96),(297,121),(299,302),(119,326)]]:dr.polygon([(x*k,y*k) for x,y in p],fill=255)
    C=np.asarray(q.resize((W,H),Lz)).astype('f4')/255;x=np.arange(W)[None];y=np.arange(H)[:,None];sd=-1.917*(x/W-.5)-.171*((y-H/2)/W)-.225;C*=1-np.clip((D-sd-.045)/.025,0,1)*(x<620)*(y>480);C*=1-np.clip((D-.30)/.03,0,1)*(x>1200)
    C=cv2.GaussianBlur(C,(0,0),.8)
    b=np.asarray(zk.maske(im,[(.281,.8125),(.333,.828),(.245,.805)])).astype('f4')/255;b=cv2.dilate(b,np.ones((9,9)));hs=cv2.cvtColor(A,cv2.COLOR_RGB2HSV);yb=np.zeros((H,W),'f4');yb[940:1180,390:900]=1
    m=cv2.GaussianBlur(np.maximum(b*(hs[...,1]>.25),((hs[...,0]>315)&(hs[...,1]>.35)).astype('f4')*yb),(0,0),1.5)[...,None];L=A@np.array([.3,.55,.15],'f4');A=A*(1-m)+L[...,None]*np.array([1.2,.86,.56],'f4')*m
    # yukarı uzat: köşenin iki yanı ayrı yumuşatılır
    U0=round(H*.24);t=A[2:30].mean(0);kx=722;t=np.concatenate([cv2.GaussianBlur(t[None,140:kx-6],(0,0),40)[0],t[kx-6:kx+6],cv2.GaussianBlur(t[None,kx+6:],(0,0),40)[0]]);t=np.concatenate([np.repeat(t[:1],140,0),t])
    rng=np.random.default_rng(3);g=np.linspace(.8,1,U0)[:,None,None];gr=lambda n:cv2.GaussianBlur(rng.normal(0,1,(n,W,1)).astype('f4'),(0,0),.9)[...,None]*.010
    A2=np.concatenate([t[None]*g+gr(U0),A]);kk=(np.linspace(0,1,34)**1.5)[:,None,None];A2[U0:U0+34]=A[:34]*kk+(t[None]+gr(34))*(1-kk);A2=np.clip(A2,0,1)
    HM=H+U0;cy=(U0+H/2)/HM;u=(np.arange(W)+.5)/W-.5;v=((np.arange(HM)+.5)/HM-cy)*HM/W;UU,VV=np.meshgrid(u.astype('f4'),v.astype('f4'))
    sol=lambda:-1.917*UU-.171*VV-.225;ark=lambda:.4653*UU-.24*VV+.0696;ds=cv2.bilateralFilter(D,9,.03,5);kn=np.maximum(sol(),ark());fk=(ds[8:26]-kn[U0+8:U0+26]).mean(0);fk=cv2.GaussianBlur(fk[None],(0,0),60)[0]
    D2=np.concatenate([kn[:U0]+fk[None],ds]);kk=np.linspace(0,1,40)[:,None];D2[U0:U0+40]=ds[:40]*kk+(kn[U0:U0+40]+fk)*(1-kk);D2=np.clip(D2,0,1).astype('f4');C2=np.concatenate([np.zeros((U0,W),'f4'),C])
    # eğim ve yüzey yönü
    w=800;h=round(w*HM/W);S=lambda a:cv2.resize(a.astype('f4'),(w,h),interpolation=cv2.INTER_AREA);dk,ck=S(D2),S(C2);uk,vk=S(UU),S(VV);q=dk+r;gx=cv2.Sobel(dk,cv2.CV_32F,1,0,ksize=5,scale=1/128)*w;gy=cv2.Sobel(dk,cv2.CV_32F,0,1,ksize=5,scale=1/128)*w
    N=np.dstack([gx*f,gy*f,q-uk*gx-vk*gy]);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-6;N=np.dstack([cv2.bilateralFilter(N[...,i],7,.35,2.2) for i in range(3)]);N/=np.linalg.norm(N,axis=2,keepdims=True);P=np.dstack([uk/q/f,vk/q/f,1/q]);N*=-np.sign((N*P).sum(2,keepdims=True))
    at=np.zeros((h*2,w*2),'f4');at[:h,:w]=N[...,0]*.5+.5;at[:h,w:]=N[...,1]*.5+.5;at[h:,:w]=dk;at[h:,w:]=ck
    # gündüz ışığını al
    L=A2@np.array([.3,.55,.15],'f4');bl=cv2.GaussianBlur(cv2.resize(L,(480,round(480*HM/W))),(0,0),26);bl=cv2.resize(bl,(W,HM));la=L**1.45/(bl**.95+.05)*.62;col=A2/(L[...,None]+.02);col=1+(col-1)*.72;al=np.clip(la[...,None]*col,0,1)
    dis=A2*(1-0)*.9;res=al**(1/1.6)*(1-C2[...,None])+dis*C2[...,None]
    T=lambda a,s:Image.fromarray(np.clip(a*255,0,255).astype('u1')).resize(s,Lz)
    for ad,x0,x1,s,qa in(('',0,1920,(1920,HM),68),('-m',0,1130,(900,round(900*HM/1130)),64)):
        T(res[:,x0:x1],s).save(O+f'oda{ad}.webp',quality=qa,method=6);a=np.concatenate([np.concatenate([at[:h,round(x0/W*w):round(x1/W*w)],at[:h,w+round(x0/W*w):w+round(x1/W*w)]],1),np.concatenate([at[h:,round(x0/W*w):round(x1/W*w)],at[h:,w+round(x0/W*w):w+round(x1/W*w)]],1)]);Image.fromarray(np.clip(a*255,0,255).astype('u1')).convert('RGB').save(O+f'atlas{ad}.webp',quality=90,method=6)
        print(ad,s,a.shape,os.path.getsize(O+f'oda{ad}.webp')//1024,os.path.getsize(O+f'atlas{ad}.webp')//1024)
    print(json.dumps({'cy':round(cy,4),'oran':round(HM/W,4)}))
def kesit(im):
    y=zk.S('kes/model.onnx').run(None,{'input_image':zk.X(im,1024,1024)})[0][0,0]
    if y.min()<-.01 or y.max()>1.01:y=1/(1+np.exp(-y))
    return np.clip(cv2.resize(y.astype('f4'),im.size,interpolation=cv2.INTER_CUBIC),0,1)
def lamba():
    """her dosya: sol yarı renk ve saydamlık, sağ yarı ışıma (kaç kat parlar). Bağlantı noktası üst ortada."""
    def yaz(ad,rgb,al,em,q=84):
        h,w=al.shape;k=560/h if h>w*.8 else 560/w;s=(round(w*k/2)*2,round(h*k));t=lambda a:cv2.resize(a.astype('f4'),s,interpolation=cv2.INTER_AREA);rgb,al,em=t(rgb),t(al),t(em)
        o=np.zeros((s[1],s[0]*2,4),'f4');o[:,:s[0],:3]=rgb;o[:,:s[0],3]=al;o[:,s[0]:,:3]=em[...,None];o[:,s[0]:,3]=1;Image.fromarray(np.clip(o*255,0,255).astype('u1'),'RGBA').save(O+ad+'.webp',quality=q,method=6,exact=True);print(ad,s,os.path.getsize(O+ad+'.webp')//1024)
    if 'hasir' in sys.argv:
     im=foto.ac('c7bc97a4').convert('RGB').crop((820,700,2860,3330));im=im.resize((1020,1315),Lz);A=np.asarray(im).astype('f4')/255;al=kesit(im);L=A.mean(2)
     kb=(np.abs(np.arange(1020)[None]-492)<14)&(np.arange(1315)[:,None]<150);al=np.maximum(al,cv2.GaussianBlur(((L<.45)&kb).astype('f4'),(0,0),1));y,x=np.mgrid[0:1315,0:1020].astype('f4')
     y0,x0,y1,x1=0,40,1315,1000;em=(.30+1.15*np.exp(-((x-500)/300)**2-((y-690)/330)**2))*np.clip((L-.25)/.65,0,1)**1.6*(y>70);sic=A*np.array([.98,.90,.80],'f4');yaz('hasir',(sic**1.25)[y0:y1,x0:x1],al[y0:y1,x0:x1],(em/1.5)[y0:y1,x0:x1])
    if 'porselen' in sys.argv:
     im=foto.ac('777f2ab1').convert('RGB').crop((2360,820,4400,2800)).resize((1020,990),Lz);A=np.asarray(im).astype('f4')/255;al=kesit(im);y,x=np.mgrid[0:990,0:1020].astype('f4');L=A.mean(2)
     amp=np.exp(-(((x-487)/120)**4)-(((y-790)/150)**4));em=np.clip(amp*1.1*(y>640),0,1)+(y>490)*(y<760)*(.22+.35*np.clip((y-520)/160,0,1))*np.exp(-((x-487)/330)**2);yaz('porselen',(A*np.array([.97,.96,.93],'f4'))**1.6,al,np.clip(em,0,1)*np.clip(L*1.1,0,1))
    if 'tel' in sys.argv:
     im=foto.ac('d8e279e4').convert('RGB').crop((1600,2140,2400,3040));A=np.asarray(im).astype('f4')/255;h,w=A.shape[:2];y,x=np.mgrid[0:h,0:w].astype('f4');x=x/w-.5;y=y/h-.5;G=np.dstack([np.ones_like(x),x,y,x*x,y*y,x*y]).reshape(-1,6);S0=A.mean(2).ravel();g=np.ones(len(S0));alt=slice(None,None,7);disi=(np.abs(x.ravel()+.02)>.14)
     bl=np.zeros_like(A)
     for i in range(3):
        g=disi.astype('f4');Y=A[...,i].ravel()
        for _ in range(10):c=np.linalg.lstsq(G[alt]*g[alt,None],Y[alt]*g[alt],rcond=None)[0];g=disi/(1+((G@c-Y)/.03)**2)
        bl[...,i]=(G@c).reshape(h,w)
     Lb,La=bl.mean(2),A.mean(2)
     tel=np.clip((Lb-La)/Lb*1.9-.22,0,1);amp=np.clip((La-Lb*1.18)/.30,0,1)*(np.abs(x+.02)<.2)*(y>-.30);al=np.maximum(tel,amp);yaz('tel',np.where(amp[...,None]>tel[...,None],np.ones(3,'f4')*La[...,None]**.8,np.array([.05,.05,.05],'f4')),al,amp)
def ampul():
    im=foto.ac('3a60e4d9').convert('RGB').resize((1152,1728),Lz);a=zk.kes(im);print(a.size);a=a.crop((0,0,a.width,round(a.height*.385)));a=a.crop(a.getchannel('A').point(lambda v:255*(v>40)).getbbox());a=a.resize((round(a.width*300/a.height),300),Lz);a.save(O+'ampul.webp',quality=84,method=6);a.save('/tmp/ey/fab/g/c2.png')
if __name__=='__main__':(ampul if 'ampul' in sys.argv else lamba if len(sys.argv)>1 else oda)()
