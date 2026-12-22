# python3 -I al.py <klasör> <id> <id> ... : fotoğrafları arşivden indir (HTTP Range) ; --sheet ad  -> önizleme tablosu
import pickle,sys,os,struct,zlib,io,urllib.request,ssl,hashlib
from concurrent.futures import ThreadPoolExecutor
B=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,'/usr/local/lib/python3.13/site-packages')
from PIL import Image,ImageDraw
Z=pickle.load(open(B+'dizin.pkl','rb'))
CTX=ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
def get(k):
    f=B+'ham/'+k.replace('/','_')+'.jpg'
    if os.path.exists(f):return f
    zn,off,cs,sz,me=Z[k]
    u='https://huggingface.co/datasets/opendiffusionai/pexels-photos-janpf/resolve/main/'+zn
    for d in range(6):
        try:
            r=urllib.request.Request(u,headers={'Range':f'bytes={off}-{off+30+400+cs}'})
            b=urllib.request.urlopen(r,context=CTX,timeout=40).read()
            assert b[:4]==b'PK\x03\x04';nl,xl=struct.unpack('<HH',b[26:30]);p=b[30+nl+xl:30+nl+xl+cs]
            if me==8:p=zlib.decompress(p,-15)
            open(f,'wb').write(p);return f
        except Exception as e:
            er=e;import time;time.sleep(1.5*(d+1))
    print('HATA',k,er);return None
def sheet(ks,ad,kol=6,W=300,H=220):
    os.makedirs(B+'ham',exist_ok=True)
    with ThreadPoolExecutor(8) as x:F=list(x.map(get,ks))
    n=len(ks);S=Image.new('RGB',(kol*(W+4),((n+kol-1)//kol)*(H+4)),'#fff');d=ImageDraw.Draw(S)
    for i,(k,f) in enumerate(zip(ks,F)):
        x,y=i%kol*(W+4),i//kol*(H+4)
        if f:
            try:
                im=Image.open(f);sz=im.size;im.draft('RGB',(W*2,H*2));im=im.convert('RGB');im.thumbnail((W,H),Image.LANCZOS);S.paste(im,(x,y));d.rectangle((x,y,x+118,y+12),fill='#000');d.text((x+2,y),f'{i} {k[3:11]} {sz[0]}x{sz[1]}',fill='#fff')
            except Exception as e:d.text((x,y),'bozuk '+k,fill='red')
    S.save(B+ad+'.jpg',quality=82);print(ad,n,'foto')
if __name__=='__main__':
    os.makedirs(B+'ham',exist_ok=True)
    a=sys.argv[1:];sheet(a[1:],a[0])
