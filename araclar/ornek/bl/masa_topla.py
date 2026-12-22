# python3 masa_topla.py <hedef> : son görselleri (yoksa taslakları) tek klasörde toplar, bilgi.json'u kaynak koddan yazar
import re,json,os,sys,shutil
import numpy as np
from PIL import Image
H=sys.argv[1];os.makedirs(H,exist_ok=True)
KARE={'filtre':20,'limonata':23,'buzlulatte':22.5,'soda':24,'cay':19};B={}
for f in('masa.py','masa_urun.py'):
    for m in re.finditer(r'@urun\(([\d.]+),\(([^)]*)\)\)\ndef (\w+)',open(f).read()):B[m[3]]=[float(m[1]),KARE.get(m[3],float(m[1])*1.42),*[float(x) for x in m[2].split(',')]]
taslak=['masa_f','masa_d5','masa_d4','masa_d3','masa_d2','masa_d1'];say={}
for ad in B:
    for k in taslak:
        if os.path.exists(f'{k}/{ad}.png') and (k!='masa_f' or os.path.exists(f'{k}/{ad}_m.png')):
            shutil.copy(f'{k}/{ad}.png',f'{H}/{ad}.png')
            if os.path.exists(f'{k}/{ad}_m.png'):shutil.copy(f'{k}/{ad}_m.png',f'{H}/{ad}_m.png')
            else:
                a=np.asarray(Image.open(f'{k}/{ad}.png').convert('RGBA')).copy();a[...,3]=np.where(a[...,3]>235,a[...,3],0);Image.fromarray(a).save(f'{H}/{ad}_m.png')
            say[ad]=k;break
json.dump(B,open(f'{H}/bilgi.json','w'));print(len(B),say)
