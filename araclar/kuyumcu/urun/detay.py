# Küçük çekilen hareketli ışık karelerini (v-<ad>/, 1280 px) aynı açıdan çekilmiş net resmin (u-<ad>.png, 1700 px) ince ayrıntısıyla büyütür; büyük ekranda video resimden bulanık durmaz.
#   CIKTI=<blender çıktıları> python3 detay.py vitrin   → kareler yerinde değişir, ardından paketle.py (sayfadaki <ad>.webp net resim olarak kalmalı: u-<ad>.png'den alınır)
import os,sys,glob
import numpy as np
from PIL import Image
C=os.environ.get('CIKTI',os.path.dirname(os.path.abspath(__file__))+'/cikti')+'/';ad=sys.argv[1]
H=Image.open(C+'u-%s.png'%ad).convert('RGB');S=H.size;F=sorted(glob.glob(C+'v-%s/*.png'%ad));K=Image.open(F[0]).size
if K==S:sys.exit('kareler zaten büyük')
alt=np.asarray(H.resize(K,Image.LANCZOS).resize(S,Image.BICUBIC)).astype(np.float32);D=np.asarray(H).astype(np.float32)-alt
for f in F:
    u=np.asarray(Image.open(f).convert('RGB').resize(S,Image.BICUBIC)).astype(np.float32)
    w=np.clip(1-(np.abs(u-alt).max(2,keepdims=True)-14)/40,0,1)   # ışığı değişen yerde eski ışıltının izi kalmasın
    Image.fromarray(np.clip(u+D*w,0,255).round().astype('uint8')).save(f,compress_level=1)
print(ad,len(F),'kare',S)
