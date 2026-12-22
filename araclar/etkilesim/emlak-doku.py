"""emlak-maket.py çıktısını sayfanın kullandığı webp'lere çevirir: python3 emlak-doku.py <çıktı klasörü>"""
import sys,json,pathlib
from PIL import Image
G=pathlib.Path(sys.argv[1]);K=pathlib.Path(__file__).resolve().parents[2]/'media/emlak'
o=Image.open(G/'ortam.png').convert('RGBA');o.save(K/'maket.webp',quality=84,method=6,alpha_quality=90)
f=Image.open(G/'renk.png').convert('RGBA');b=Image.new('RGBA',f.size,(120,118,112,255));b.alpha_composite(f);b.convert('RGB').save(K/'maket-renk.webp',quality=80,method=6)
z=Image.open(G/'zn.png').convert('RGBA');b=Image.new('RGBA',z.size,(35,128,128,255));b.paste(z.convert('RGB'),mask=z.getchannel('A').point(lambda v:255 if v>127 else 0))
b.convert('RGB').save(K/'maket-yer.webp',lossless=True,method=6,quality=100)
w,h=o.size;w//=2;h//=2;A=Image.new('L',(w,h*5))
for i,a in enumerate(('salon','yatak','mutfak','cocuk','banyo')):
    q=Image.open(G/f'oda-{a}.png').convert('RGBA');c=Image.new('RGBA',q.size,(0,0,0,255));c.alpha_composite(q);A.paste(c.convert('L').resize((w,h),Image.LANCZOS),(0,h*i))
A.convert('RGB').save(K/'maket-oda.webp',quality=78,method=6)
j=json.load(open(G/'maket.json'));(pathlib.Path(__file__).with_name('emlak.json')).write_text(json.dumps({'c':[[round(v,4) for v in q] for q in j['cam']],'k':sorted([[round(v,2) for v in b] for b in j['kut']],key=lambda b:-(b[3]-b[0])*(b[5]-b[2])-(b[4]-b[1])*(b[5]-b[2]))},separators=(',',':')))
for n in('maket','maket-renk','maket-yer','maket-oda'):print(n,(K/f'{n}.webp').stat().st_size//1024,file=sys.stderr)
