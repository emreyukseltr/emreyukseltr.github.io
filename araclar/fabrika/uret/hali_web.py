"""hali.py çizimleri -> media/hali-yikama (hal, mas, cek, rulo, k-*). python3 uret/hali_web.py"""
from PIL import Image
import os
K='/tmp/ey/yp/hali/';M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../media/hali-yikama/')
def y(ad,cik,en,q,mod='RGB',**k):
    if not os.path.exists(K+ad+'.png'):return
    a=Image.open(K+ad+'.png').convert(mod);h=round(a.height*en/a.width);a.resize((en,h),1).save(M+cik+'.webp',quality=q,method=6,**k);print(cik,en,h,os.path.getsize(M+cik+'.webp')//1024)
y('g','hal-g',1800,72);y('t','hal-t',900,64);y('g-maske','mas-g',900,60,'L');y('t-maske','mas-t',470,60,'L');y('cek','cek',420,82,'RGBA',alpha_quality=90)
y('rulo','rulo',1440,74);y('rulo','rulo-m',860,70)
for k in('usak','kilim','krem','yay'):y('k-'+k,'k-'+k,300,72,'RGBA',alpha_quality=80)
