# python3 araclar/fabrika/kur.py <sayfa> [...] : s/<sayfa>.txt dosyasından tek dosyalık örnek site üretir (metin + İngilizce sözlük + fotoğraflar)
# Bölümler "=== ad" satırıyla ayrılır: bilgi (json) foto css html js kalip (json) test (json)
# Metinler {{Türkçe||English}} yazılır: sayfaya Türkçesi girer, İngilizcesi media/dil/ornek/<sayfa>.js sözlüğüne.
# js içinde /*@motor*/ satırı motor/<motor>.js dosyasını ekler. {{ALT||not||note}} ince altbilgiyi yazar.
import sys,os,json,re,hashlib,html as H_
B=os.path.dirname(os.path.abspath(__file__))+'/';R=os.path.abspath(B+'../..')+'/'
for q in ('/tmp/ey/yt','/tmp/ey/yeni',R+'araclar/ornek/yeni',B):sys.path.insert(0,q)
os.environ.setdefault('EYK','')
import foto,importlib.util as IU
_=IU.spec_from_file_location('ortak_kur',R+'araclar/ornek/yeni/kur.py');K=IU.module_from_spec(_);sys.modules['ortak_kur']=K;_.loader.exec_module(K)   # ortak bloklar (guard, dil, geri, yazı tipi)
def oku(p):
    t=open(B+'s/'+p+'.txt',encoding='utf-8').read();P=re.split(r'^=== (\w+)[ \t]*\n',t,flags=re.M);return dict(zip(P[1::2],[x.strip('\n') for x in P[2::2]]))
PAR=re.compile(r'\{\{(.+?)\|\|(.*?)\}\}',re.S)
def kilit(p):
    """kayıtlı bir sayfanın kaynağı bu hatta değilse üstüne yazma (23 Ara: fotografci neredeyse eziliyordu). Bilerek yenileniyorsa: kur.py --yenile <sayfa>"""
    import subprocess
    v=subprocess.run(['git','-C',R,'ls-files',p+'.html','araclar/fabrika/s/'+p+'.txt'],capture_output=True,text=True).stdout.split()
    if p+'.html' in v and len(v)==1 and '--yenile' not in sys.argv:sys.exit(f'DUR: {p}.html zaten var ve bu hatta yapılmamış. Başka ad seçin ya da --yenile verin.')
def kur(p):
    kilit(p)
    s=oku(p);b=json.loads(s['bilgi']);S={}
    e=lambda x:x.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
    nz=lambda x:re.sub(r'\s+',' ',x).strip()
    js_=[0]
    def al(m):
        tr,en=m.group(1),m.group(2)
        ham=tr
        if js_[0]:tr,en=tr.replace("\\'","'"),en.replace("\\'","'")   # JS içindeki \' kaçışı sözlüğe girmesin
        if tr=='ALT':
            n,ne=en.split('||') if '||' in en else (en,en)
            S[nz(n)]=nz(ne);return f'<footer class="ey-son"><div class="kap"><b class="logo" data-ad>{e(b["ad"])}</b><p data-il>{e(b["il"])}</p><div class="im"><span>{n}</span><a href="/">Tasarım &amp; geliştirme: EY Studios</a></div></div></footer>'
        k=H_.unescape(re.sub(r'<[^>]+>','',nz(tr)));assert S.get(k,nz(en))==nz(en) or not en,(p,k,S.get(k),en);S[k]=nz(en);return ham
    css=s['css'];html=PAR.sub(al,s['html']);js_[0]=1;js=PAR.sub(al,s.get('js',''))
    js=re.sub(r'/\*@(\w+)\*/',lambda m:open(B+'motor/'+m.group(1)+'.js',encoding='utf-8').read().strip(),js)
    js=re.sub(r'/\*%([\w.]+)%\*/(?:\{\}|\d+)',lambda m:open(B+f's/{p}.{m.group(1)}',encoding='utf-8').read().strip(),js)   # /*%veri.json%*/{} -> s/<sayfa>.veri.json
    foto.yap(p,s.get('foto',''))
    bas=b['ad']+b['son'];ort=K.ORTAK.replace('%AD%',json.dumps(b['ad'],ensure_ascii=False)).replace('%IL%',json.dumps(b['il'],ensure_ascii=False)).replace('%SON%',json.dumps(b['son'],ensure_ascii=False))
    U=['https://fonts.googleapis.com/css2?family='+x.replace(' ','+')+'&display=swap' for x in b['yazi']]
    gor=''.join(f'<link rel="preload" as="image" href="media/{p}/{h}"'+(f' media="{m}"' if m else '')+' fetchpriority="high">\n' for h,m in b.get('gorsel',[]))
    og=''
    if os.path.exists(R+f'media/paylas/{p}.jpg'):
        import og as OGM;og=OGM.blok(p,*b['og'])+'\n'
    S.update({'Bu bir örnek sitedir.':'This is a sample site.','Tasarım & geliştirme: EY Studios':'Design & development: EY Studios'});S[bas]=b.get('baslik_en',bas)
    kal=json.loads(s['kalip']) if s.get('kalip') else [];S={k:v for k,v in S.items() if v and v!=k or k==bas}
    t='eyOrnek('+json.dumps(S,ensure_ascii=False).replace('", "','",\n"')+(','+json.dumps(kal,ensure_ascii=False) if kal else '')+');\n'
    v=hashlib.md5(t.encode()).hexdigest()[:6];dil=re.sub(r'\?v=\w+',f'?v={v}',K.DIL.replace("'ornek/avukat'",f"'ornek/{p}'"))
    y=f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
{K.GUARD}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{e(bas)}</title>
<meta name="description" content="{e(b['aciklama'])}">
{og}<meta name="theme-color" content="{b['tema']}">
{K.BAS}
{K.ikon(b['ikon'])}
{gor}{K.fontlar(U,b.get('onyuk',[]))}
<style>
{open(B+'ortak.css',encoding='utf-8').read().strip()}
{css}
</style>
{dil}
</head>
<body>
{html}
<a class="demo-back" href="/">← EY Studios örnek çalışma</a>
<script>
(function(){{
'use strict';
{ort}
{js}
}})();
</script>
{K.GERI}
</body>
</html>
"""
    open(R+p+'.html','w',encoding='utf-8').write(y);open(R+f'media/dil/ornek/{p}.js','w',encoding='utf-8').write(t)
    if s.get('test'):json.loads(s['test'])
    m=R+f'media/{p}';print(f"{p}: {len(y)//1024} KB sayfa, {len(t)//1024} KB sözlük, {sum(os.path.getsize(m+'/'+f) for f in os.listdir(m))//1024 if os.path.isdir(m) else 0} KB görsel")
if __name__=='__main__':
    for p in [x for x in sys.argv[1:] if x[:2]!='--']:kur(p)
