# foto bölümü satırları:  ad  kimlik  en:boy  genişlik  [x,y[,ölçek]]  [q=70] [kes] [m=en:boy,genişlik,x,y,ölçek]
# kimlik: arşiv numarasının başı ya da /mutlak/yol ; ölçek<1 yakın kırpım ; kes: arka planı siler ; m: telefon kırpımı (ad-m)
import os,glob,json,hashlib,sys
from PIL import Image,ImageOps
B=os.path.dirname(os.path.abspath(__file__))+'/';R=os.path.abspath(B+'../..')+'/';HAM='/tmp/ey/foto/ham/';KEY='/tmp/ey/fab/onbellek.json'
def bul(k):
    if k[0]=='/':return k
    f=[x for x in glob.glob(HAM+'*.jpg') if os.path.basename(x)[3:].startswith(k)]
    if not f:
        sys.path.insert(0,'/tmp/ey/foto');import al
        z=[x for x in al.Z if x[3:].startswith(k)];assert len(z)==1,(k,len(z));return al.get(z[0])
    assert len(f)==1,(k,f);return f[0]
def ac(k):
    im=ImageOps.exif_transpose(Image.open(bul(k)));return im if im.mode=='RGBA' else im.convert('RGB')
def kirp(im,o,x=.5,y=.5,s=1.0):
    W,H=im.size;r=o[0]/o[1];w,h=(W,W/r) if W/r<=H else (H*r,H);w*=s;h*=s;a=min(max(x*W-w/2,0),W-w);b=min(max(y*H-h/2,0),H-h);return im.crop((round(a),round(b),round(a+w),round(b+h)))
def yaz(im,p,ad,g,q):
    if im.width>g:im=im.resize((g,round(im.height*g/im.width)),Image.LANCZOS)
    d=R+'media/'+p;os.makedirs(d,exist_ok=True);im.save(f'{d}/{ad}.webp',quality=q,method=6,alpha_quality=85);return im
def yap(p,t):
    C=json.load(open(KEY)) if os.path.exists(KEY) else {}
    for l in t.split('\n'):
        l=l.split('#')[0].split()
        if len(l)<4:continue
        ad,k,o,g=l[:4];an=p+'/'+ad;h=hashlib.md5(' '.join(l).encode()).hexdigest()
        if C.get(an)==h and os.path.exists(R+f'media/{p}/{ad}.webp'):continue
        q=76;m=None;ks=False;c=[.5,.5]
        for x in l[4:]:
            if x[:2]=='q=':q=int(x[2:])
            elif x=='kes':ks=True
            elif x[:2]=='m=':m=x[2:].split(',')
            else:c=[float(v) for v in x.split(',')]
        im=ac(k);O=lambda s:[float(v) for v in s.split(':')]
        if ks:
            import zk;im.thumbnail((2400,2400),Image.LANCZOS)
            a=im if o=='-' else kirp(im,O(o),*c);a=zk.kes(a)
        else:a=im if o=='-' else kirp(im,O(o),*c)
        a=yaz(a,p,ad,int(g),q);print('  foto',an,a.size,os.path.getsize(R+f'media/{p}/{ad}.webp')//1024,'KB',flush=True)
        if m:
            b=yaz(kirp(im,O(m[0]),*[float(v) for v in m[2:]]),p,ad+'-m',int(m[1]),max(60,q-4));print('  foto',an+'-m',b.size,os.path.getsize(R+f'media/{p}/{ad}-m.webp')//1024,'KB',flush=True)
        C[an]=h;json.dump(C,open(KEY,'w'))
