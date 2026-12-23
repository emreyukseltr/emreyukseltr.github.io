"""tabak: beslenme tabağı. Tabak fotoğrafı daireye açılır, makarna ve fesleğen silinir (tabak.webp); yemek dokuları kare kesilir (<ad>.webp); ilk kare (ilk.webp) sayfanın kendisinden çekilir: node uret/tabak-ilk.js && python3 kur.py tabak.
python3 uret/tabak.py"""
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[B+'/..']
import foto,numpy as np,cv2
from PIL import Image,ImageFilter
M=str(foto.R).rstrip('/')+'/media/tabak/';os.makedirs(M,exist_ok=True)
a=np.asarray(foto.ac('1c8b0632').convert('RGB').resize((3360,2240),Image.LANCZOS))
N=1400;e=((1590.6,1190.1),(2381.3,2417.9),76.467)
# elipsi birim daireye oturt
t=np.deg2rad(e[2]);y,x=np.mgrid[0:N,0:N].astype('f4');u=(x-N/2)/(N/2)*.992;v=(y-N/2)/(N/2)*.992
U=u*np.cos(t)+v*np.sin(t);V=-u*np.sin(t)+v*np.cos(t);sx,sy=U*e[1][0]/2,V*e[1][1]/2
X=e[0][0]+sx*np.cos(t)-sy*np.sin(t);Y=e[0][1]+sx*np.sin(t)+sy*np.cos(t)
p=cv2.remap(a,X.astype('f4'),Y.astype('f4'),cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT);r=np.hypot(u,v)
h=cv2.cvtColor(p,cv2.COLOR_RGB2HSV);k=((h[...,1]>50)|(h[...,2]<112))&(r<.965)|(r<.70);k=cv2.morphologyEx(k.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5)));k=cv2.dilate(k,np.ones((45,45)));k|=((Y>2225)|((r>.9)&(np.abs(np.arctan2(v,u)+.45)<.4))).astype('u1')
# kutupsal açılım: silinen yerleri aynı yarıçapta komşu açılardan doldur
A,Rn=2048,900;pol=cv2.warpPolar(p,(Rn,A),(N/2,N/2),N/2/.992,cv2.INTER_LINEAR).astype('f4');pk=cv2.warpPolar(k,(Rn,A),(N/2,N/2),N/2/.992,cv2.INTER_NEAREST)>0
an=np.arange(A)
for j in range(Rn):
    d=~pk[:,j]
    if d.sum()<120:continue
    I=an[d]
    for c in range(3):pol[~d,j,c]=np.interp(an[~d],I,pol[d,j,c],period=A)
ic=next(j for j in range(Rn) if (~pk[:,j]).sum()>=120);pol[:,:ic]=pol[:,ic:ic+6].mean((0,1))
yum=cv2.GaussianBlur(np.vstack([pol[-60:],pol,pol[:60]]),(0,0),9)[60:-60];w=pk[...,None].astype('f4');w=cv2.GaussianBlur(w[...,0],(0,0),5)[...,None];pol=pol*(1-w)+yum*w
g=cv2.warpPolar(pol,(N,N),(N/2,N/2),N/2/.992,cv2.WARP_INVERSE_MAP|cv2.INTER_LINEAR);
q=np.hypot(x-N/2,y-N/2)/(N/2);al=np.clip((.997-q)*N/2/1.6+.5,0,1);T=np.dstack([np.clip((g/255.)**.82*[262,259,254],0,255),al*255]).astype('u1');Image.fromarray(T).save(M+'tabak.webp',quality=80,method=6)
def kare(id,cx,cy,q,n=1000):
    o=foto.ac(id).convert('RGB');x0,y0=int(cx*o.width-q/2),int(cy*o.height-q/2);return o.crop((x0,y0,x0+q,y0+q)).resize((n,n),Image.LANCZOS)
def yaz(im,ad,q=70):im.convert('RGB').resize((1000,1000),Image.LANCZOS).save(M+ad+'.webp',quality=q,method=6)
def doseme(im,n=2,f=.12):
    """küçük dokuyu n×n, her karo döndürülmüş ve kenarları yumuşak geçişli"""
    k=-(-1000//n);b=int(k*f);im=im.resize((k+2*b,k+2*b),Image.LANCZOS);W=np.zeros((n*k+2*b,n*k+2*b,3),'f4');ag=np.zeros(W.shape[:2]+(1,),'f4');g=np.minimum(np.arange(k+2*b)+1,np.arange(k+2*b)[::-1]+1);g=np.clip(g/(2*b),0,1);m=(g[:,None]*g[None])[...,None]+1e-4
    for i in range(n):
        for j in range(n):q=np.asarray(im.rotate(90*((i*2+j)%4))).astype('f4');W[i*k:i*k+k+2*b,j*k:j*k+k+2*b]+=q*m;ag[i*k:i*k+k+2*b,j*k:j*k+k+2*b]+=m
    return Image.fromarray((W/ag)[b:b+1000,b:b+1000].astype('u1'))
S=sys.argv[1:] or ['salata','roka','nohut','pilav','makarna','tavuk','et']
if 'salata' in S:yaz(kare('ccc5d48f',.292,.555,1960),'salata')
if 'roka' in S:yaz(kare('c5d4b78b',.5,.42,2700),'roka',66)
if 'nohut' in S:yaz(kare('fe82b8ba',.56,.50,2500),'nohut')
if 'makarna' in S:yaz(kare('1c8b0632',.47,.55,2050),'makarna')
if 'pilav' in S:yaz(Image.fromarray(np.clip(np.asarray(doseme(kare('4965a150',.297,.185,1080),3)).astype('f4')*[1.045,1.0,.925],0,255).astype('u1')),'pilav',78)
if 'tavuk' in S:yaz(foto.ac('4965a150').convert('RGB').crop((2750,1050,4750,3050)).rotate(-27,resample=Image.BICUBIC).crop((560,560,1460,1460)),'tavuk')
if 'et' in S:yaz(kare('984a1270',.372,.178,1200),'et')
W=Image.new('RGB',(7*120,120))
for i,f in enumerate(['salata','roka','tavuk','et','nohut','pilav','makarna']):W.paste(Image.open(M+f+'.webp').crop((120,120,880,880)).resize((120,120),Image.LANCZOS),(i*120,0))
W.save(M+'kucuk.webp',quality=80,method=6)
print({f:os.path.getsize(M+f)//1024 for f in os.listdir(M)})
