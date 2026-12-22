# v/bin/python kirp.py : k1/*.png → media/pastane/kur/*.webp + konum listesi (konum.json)
import os,json,glob,re,sys
import numpy as np
from PIL import ImageFilter
from PIL import Image
D='/home/user/emreyukseltr.github.io/media/pastane/kur/';os.makedirs(D,exist_ok=True);K={};top=0
F={}
for l in open('k1/log.txt'):
    m=re.match(r'FITIL (\d) (\S+) (\S+) (\S+) (\S+) gen (\S+)',l)
    if m:F[m[1]]=[round(float(m[i])*1320) for i in(2,3,4,5)]+[round(float(m[6])*300)]
BK={os.path.basename(f) for f in glob.glob('k2/*.png')}   # K2: büyük çizilen dilimler
for f in sorted([x for x in glob.glob('k1/*.png') if os.path.basename(x) not in BK]+glob.glob('k2/*.png')):
    a=os.path.basename(f)[:-4];im=Image.open(f).convert('RGBA')
    if f.startswith('k2/'):
        G=1.75;A_=im.getchannel('A');b=A_.filter(ImageFilter.MedianFilter(5)).point(lambda v:255 if v>5 else 0).getbbox()
        if not b:print('BOŞ',a);continue
        N=im.width;b=(max(0,b[0]-8)//7*7,max(0,b[1]-8)//7*7,min(N,(b[2]+14)//7*7),min(N,(b[3]+14)//7*7));q=np.clip((np.array(A_).astype(np.float32)-3)*255/252,0,255)
        yy,xx=(np.mgrid[0:N,0:N]/G).astype(np.float32);kn=np.clip(np.minimum((1312-xx)/90,(1300-yy)/70),0,1);kn=kn*kn*(3-2*kn);ko=np.clip((95-np.array(im.convert('RGB')).max(axis=2).astype(np.float32))/55,0,1);q*=1-ko*(1-kn)
        im.putalpha(Image.fromarray(q.astype(np.uint8)));c=im.crop(b);o=D+a+'.webp';c.save(o,'WEBP',quality=84,alpha_quality=86,method=6);s=os.path.getsize(o)//1024;top+=s;K[a]=[int(round(b[0]/G)),int(round(b[1]/G)),int(round((b[2]-b[0])/G)),int(round((b[3]-b[1])/G))];print(f'{a}:{K[a]} {s}KB*',end='  ');continue
    if a=='zemin' or a.endswith('_k') or im.size!=(1320,1320):continue
    A_=im.getchannel('A');md=A_.filter(ImageFilter.MedianFilter(5)).point(lambda v:255 if v>5 else 0);b=md.getbbox()
    if b:
        b=(max(0,b[0]-6),max(0,b[1]-6),min(1320,b[2]+6),min(1320,b[3]+6));q=np.array(A_).astype(np.float32);q=np.clip((q-3)*255/252,0,255);z=np.zeros_like(q);z[b[1]:b[3],b[0]:b[2]]=q[b[1]:b[3],b[0]:b[2]]
        if a.split('_')[0] in('ayak','golge','tabak','dilim'):   # KENAR: yalnız gölge (koyu nokta) çerçeve kenarında yumuşakça biter
            yy,xx=np.mgrid[0:1320,0:1320].astype(np.float32);kn=np.clip(np.minimum(np.minimum((xx-94)/170,(1312-xx)/90),(1300-yy)/70),0,1);kn=kn*kn*(3-2*kn)
            ko=np.clip((95-np.array(im.convert('RGB')).max(axis=2).astype(np.float32))/55,0,1);z*=1-ko*(1-kn)
        im.putalpha(Image.fromarray(z.astype(np.uint8)))
    if not b:print('BOŞ',a);continue
    b=(b[0]//2*2,b[1]//2*2,min(1320,b[2]+(b[2]%2)),min(1320,b[3]+(b[3]%2)));c=im.crop(b);o=D+a+'.webp'
    if a.startswith('golge'):c=c.resize((max(1,c.width//2),max(1,c.height//2)),Image.LANCZOS)
    q=dict(golge=70,ayak=86,tabak=86,kat=88).get(a.split('_')[0],86)
    c.save(o,'WEBP',quality=q,alpha_quality=88,method=6);s=os.path.getsize(o)//1024;top+=s;K[a]=[*b[:2],b[2]-b[0],b[3]-b[1]]
    print(f'{a}:{K[a]} {s}KB',end='  ')
json.dump({'k':K,'f':F},open('konum.json','w'));print('\ntoplam',top,'KB',len(K))

# seçenek küçük resimleri (süs) ve açılış resimleri
from PIL import ImageChops
def kat(L,kr,zem=None):
    o=Image.new('RGBA',(1320,1320),(zem+(255,)) if zem else (0,0,0,0))
    for f,t in L:
        a=Image.open(('k2/' if os.path.exists('k2/'+f+'.png') else 'k1/')+f+'.png').convert('RGBA')
        if a.width!=1320:a=a.resize((1320,1320),Image.LANCZOS)
        if t:r=ImageChops.multiply(a.convert('RGB'),Image.new('RGB',a.size,t));r.putalpha(a.getchannel('A'));a=r
        o=Image.alpha_composite(o,a)
    return o
def var(*n):return all(os.path.exists('k1/'+x+'.png') or os.path.exists('k2/'+x+'.png') for x in n)
W=(255,251,244)
for u in('vis','mey','mak','gul'):
    n=[('kat_A1',(250,214,213))]+([('sus_A_kre',W)] if u=='vis' else [])+[('sus_A_'+u,None)]
    if var(*[x[0] for x in n]):
        c=kat(n,None);b=(180,430,840,960);c.crop(b).resize((124,100),Image.LANCZOS).save(D+'m-'+u+'.webp','WEBP',quality=86,method=6)
if var('kat_A1'):kat([('kat_A1',(250,214,213))],None).crop((180,430,840,960)).resize((124,100),Image.LANCZOS).save(D+'m-yok.webp','WEBP',quality=86,method=6)
if var('ayak','tabak','golge_A','kat_A1','dilim_van_cil','dkrem'):
    P=(250,203,202);zem=(165,18,46);A=kat([('ayak',None),('golge_A',None),('kat_A1',P)],None,zem);S=kat([('tabak',None),('dilim_van_cil',None),('dkrem',P)],None)
    for ad,dx,dy,R,g in(('acilis-m',-205,8,(92,372,1112,1296),820),('acilis',0,0,(78,362,1306,1304),1160)):
        o=A.copy();q=Image.new('RGBA',o.size,(0,0,0,0));q.paste(S,(dx,dy));o=Image.alpha_composite(o,q);bg=Image.new('RGBA',(1320,1320),zem+(255,));o=o.crop(R);o=o.resize((g,round(g*(R[3]-R[1])/(R[2]-R[0]))),Image.LANCZOS).convert('RGB');o.save(D+ad+'.webp','WEBP',quality=80,method=6);print(ad,o.size,os.path.getsize(D+ad+'.webp')//1024,'KB')
