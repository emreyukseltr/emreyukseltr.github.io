from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
import glob,os,re
def yb(t,h):
    c=t.getBestCmap()
    if ord(h) not in c:return None
    s=t.getGlyphSet();p=BoundsPen(s);s[c[ord(h)]].draw(p);return p.bounds
for f in sorted(glob.glob('media/fonts/**/*tr*.woff2',recursive=True)):
    t=TTFont(f);u=t['head'].unitsPerEm;g=yb(t,'ğ');G=yb(t,'Ğ');s=yb(t,'ş');I=yb(t,'İ')
    if not g:print('ğ yok',f);continue
    if g[3]/u<.62 or (G and G[3]/u<.76):print('?',f,'ğ',round(g[3]/u,2),'Ğ',G and round(G[3]/u,2),'İ',I and round(I[3]/u,2))
