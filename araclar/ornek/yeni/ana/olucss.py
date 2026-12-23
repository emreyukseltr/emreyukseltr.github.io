# index.html içindeki kullanılmayan stil kurallarını bulur (python3 olucss.py) ve siler (python3 olucss.py sil)
import re,sys
p='/home/user/emreyukseltr.github.io/araclar/ana/kaynak.html'
s=open(p,encoding='utf-8',newline='').read()
a=s.index('<style>\n',s.index('ld+json'))+len('<style>\n');b=s.index('</style>',a)
css=s[a:b];dis=s[:a]+s[b:]
dis+=''.join(open('/home/user/emreyukseltr.github.io/media/dil/%s.js'%l,encoding='utf-8').read() for l in ['tr','en'])
def var(ad):return re.search(r'(?<![\w-])'+re.escape(ad)+r'(?![\w-])',dis) is not None
silinen=[];
def kural(sec):
    # seçici listesinde yaşayanları bırak
    kal=[]
    for t in re.split(r',(?![^()]*\))',sec):
        ad=re.findall(r'[.#]([A-Za-z_][\w-]*)',re.sub(r':not\([^)]*\)','',t))
        # :is(...) içindekiler: biri varsa yeter
        m=re.search(r':is\(([^)]*)\)',t)
        if m:ad=re.findall(r'[.#]([A-Za-z_][\w-]*)',t.replace(m.group(0),''))
        if all(var(x) for x in ad):kal.append(t)
        else:silinen.append(t.strip()+'  ← '+', '.join(x for x in ad if not var(x)))
    return ','.join(kal)
def isle(c):
    o='';i=0
    while i<len(c):
        m=re.compile(r'\s*(/\*.*?\*/)',re.S).match(c,i)
        if m:o+=m.group(0);i=m.end();continue
        j=c.find('{',i)
        if j<0:o+=c[i:];break
        k=j+1;d=1
        while d:d+={'{':1,'}':-1}.get(c[k],0);k+=1
        bas=c[i:j];gov=c[j+1:k-1]
        if bas.strip().startswith('@') and '@media' in bas or '@supports' in bas:
            g=isle(gov)
            if re.sub(r'/\*.*?\*/','',g,flags=re.S).strip():o+=bas+'{'+g+'}'
        elif bas.strip().startswith('@'):o+=c[i:k]
        else:
            r=kural(bas)
            if r.strip():
                if r!=bas:r=re.match(r'\s*',bas).group(0)+r.strip()+' '
                o+=r+'{'+gov+'}'
        i=k
    return o
y=isle(css)
# kullanılmayan @keyframes
for m in re.findall(r'@keyframes\s+([\w-]+)',y):
    if len(re.findall(r'(?<![\w-])'+m+r'(?![\w-])',y))+len(re.findall(r'(?<![\w-])'+m+r'(?![\w-])',dis))<2:silinen.append('@keyframes '+m)
print(len(css),'→',len(y),'silinen seçici',len(silinen));print('\n'.join(silinen))
if 'sil' in sys.argv:open(p,'w',encoding='utf-8',newline='').write(s[:a]+y+s[b:])
