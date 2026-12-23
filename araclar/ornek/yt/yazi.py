# Demoların Google yazı tiplerini siteye alır: her aile için latin + (yalnız Türkçe harfleri olan) küçük ek dosya
import re,subprocess,hashlib,os,glob,io,json
from fontTools import subset
from fontTools.ttLib import TTFont
R='/home/user/emreyukseltr.github.io/';O=R+'media/fonts/d/';os.makedirs(O,exist_ok=True)
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
def al(u,bin=False):
    r=subprocess.run(['curl','-sfL','-m','40','--retry','3','-A',UA,u],capture_output=True);assert r.returncode==0,(u,r.stderr[:200]);return r.stdout if bin else r.stdout.decode()
TR='U+011E-011F,U+0130-0131,U+015E-015F,U+20BA'
def kucult(b,uni,ad):
    if os.path.exists(O+ad):return os.path.getsize(O+ad)
    f=TTFont(io.BytesIO(b));o=subset.Options();o.flavor='woff2';o.layout_features=['kern','mark','mkmk','ccmp','locl'] if 'playpen' in ad else ['*'];o.hinting=False;o.desubroutinize=True;o.notdef_outline=True;o.name_IDs=[0,1,2,3,4,5,6,13,14];o.drop_tables+=['DSIG']
    s=subset.Subsetter(o)
    U=set()
    for p in uni.replace('U+','').split(','):
        a,_,c=p.partition('-');U|=set(range(int(a,16),int(c or a,16)+1))
    s.populate(unicodes=U);s.subset(f);f.flavor='woff2';f.save(O+ad);return os.path.getsize(O+ad)
C={}
def css(u):
    """[(aile,stil,kalınlık,genişlik,altküme,url)]"""
    if u in C:return C[u]
    t=al(u);L=[]
    for alt,b in re.findall(r'/\* ([a-z-]+) \*/\s*@font-face \{(.*?)\}',t,re.S):
        g=lambda k:(re.search(k+r':\s*([^;]+);',b) or [0,''])[1].strip().strip("'\"")
        L.append((g('font-family'),g('font-style'),g('font-weight'),g('font-stretch'),alt,re.search(r'url\(([^)]+)\)',b)[1],g('unicode-range')))
    C[u]=L;return L
def yap(p,rapor=True):
    s=open(R+p+'.html',encoding='utf-8',newline='').read()
    U=[x.replace('&amp;','&') for x in re.findall(r'https://fonts\.googleapis\.com/css2[^"\'\s)]*',s)];U=list(dict.fromkeys(U))
    if not U:return None
    kir=bool(re.search('[а-яА-Я]',s));yun=bool(re.search('[α-ωΑ-Ω]{3}',s));B={};top=0;D=[]
    for u in U:
        for a,st,w,wd,alt,url,ur in css(u):
            if alt not in('latin','latin-ext')and not(alt=='cyrillic'and kir)and not(alt=='greek'and yun):continue
            k=re.sub('[^a-z]','',a.lower())+('-i' if st=='italic' else '')+{'latin':'','latin-ext':'-tr','cyrillic':'-kir','greek':'-yun'}[alt]+'-'+hashlib.md5(url.encode()).hexdigest()[:5]+'.woff2'
            if not os.path.exists(O+k):
                b=al(url,True)
                if alt=='latin-ext':kucult(b,TR,k)
                else:kucult(b,ur,k)
            rng=TR if alt=='latin-ext' else ur
            key=(a,st,wd,k,rng);B.setdefault(key,[]).append(w)
    out=[]
    for (a,st,wd,k,rng),W in B.items():
        W=[int(x) for w in W for x in w.split()];w=str(min(W)) if min(W)==max(W) else f'{min(W)} {max(W)}'
        out.append(f"@font-face{{font-family:'{a}';font-style:{st};font-weight:{w};"+(f'font-stretch:{wd};' if wd and wd!='100%' else '')+f"font-display:swap;src:url(/media/fonts/d/{k}) format('woff2');unicode-range:{rng.replace(' ','')}}}")
        D.append((a,st,k,os.path.getsize(O+k)))
    return s,out,D
if __name__=='__main__':
    import sys
    for f in sorted(glob.glob(R+'*.html')):
        p=os.path.basename(f)[:-5]
        if p in('obs','sultan'):continue
        r=yap(p)
        if r:print(p,sum(d[3] for d in r[2])//1024,'KB',[(d[2],d[3]//1024) for d in r[2]])
