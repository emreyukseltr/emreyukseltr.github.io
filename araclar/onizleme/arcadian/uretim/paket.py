# tek dosyalık kopya: bütün görseller içine gömülü (yalnızca göstermek için)
import re,base64,os,sys
K='/tmp/ey/arc/wt/onizleme/';s=open(K+'arcadian.html').read();T={'webp':'image/webp','png':'image/png','jpg':'image/jpeg','woff2':'font/woff2'}
def d(p):return f"data:{T[p.rsplit('.',1)[1]]};base64,"+base64.b64encode(open(K+p,'rb').read()).decode()
A={f'arcadian/{f}':None for f in os.listdir(K+'arcadian') if f.split('.')[-1] in('webp',)}
s=re.sub(r'<meta property="og:[^>]*>|<link rel="preload"[^>]*>','',s)
js=set(re.findall(r'',''))
harita='{'+','.join(f'"{k}":"{d(k)}"' for k in sorted(A))+'}'
bas='<script>(function(){var M='+harita+',P=HTMLImageElement.prototype,o=Object.getOwnPropertyDescriptor(P,"src");Object.defineProperty(P,"src",{get:o.get,set:function(v){o.set.call(this,M[v]||v)}});window.__M=M;document.addEventListener("DOMContentLoaded",function(){},{once:true})})()</script>'
s=s.replace('</title>','</title>'+bas,1)
# sayfadaki kaynaklar
s=re.sub(r'url\((arcadian/[^)]+)\)',lambda m:'url('+d(m[1])+')',s)
i=s.index('</head>');h,b=s[:i],s[i:]
j=b.rindex('<script>')
g,js=b[:j],b[j:]
g=re.sub(r'(src(?:set)?|href)="(arcadian/[\w.-]+)"',lambda m:f'{m[1]}="{d(m[2])}"',g)
h=re.sub(r'href="(arcadian/[\w.-]+)"',lambda m:f'href="{d(m[1])}"',h)
o=sys.argv[1];open(o,'w').write(h+g+js);print(round(os.path.getsize(o)/1e6,1),'MB', re.findall(r'(?:src|srcset|href)="arcadian/[^"]+',h+g)[:5])
