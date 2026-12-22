# python3 kur.py <sayfa> [...] : yeni/<sayfa>/ içindeki parçalardan tek dosyalık örnek site üretir
#   bilgi.json {baslik,aciklama,tema,ikon(svg içi),ad,il,yazi:[google css2 adresleri],onyuk:[[yazı ailesi,italik mi]],gorsel:[[href,media]],og:{..}}
#   stil.css  govde.html  betik.js  en.json (Türkçe → İngilizce) , kalip: [[regex,ingilizce],..]
import sys,os,json,re,hashlib
sys.path.insert(0,'/tmp/ey/yt')
import yazi
R='/home/user/emreyukseltr.github.io/';B='/tmp/ey/yeni/'
A=open(R+'avukat.html',encoding='utf-8').read()
GUARD=A[A.index('<!-- ey-guard'):A.index('<!-- /ey-guard -->')+len('<!-- /ey-guard -->')]
GUARD=re.sub(r'\n<style>\.ey-skip.*?</style>','',GUARD,flags=re.S)
i=A.index("<script>\ntry{history.scrollRestoration");BAS=A[i:A.index('</script>',i)+9]
i=A.index('<!-- ey-dil: ');DIL=A[i:A.index('</head>',i)].rstrip()
i=A.index('<!-- ey-geri');GERI=A[i:A.index('</body>',i)].rstrip()
GIZLE="""<script>
/* Sayfa sonunda altbilgi görünürken "örnek çalışma" düğmesini gizle; EY Studios imzasının üstüne binmesin */
(function(){var b=document.querySelector('.demo-back'),f=document.querySelector('footer');if(!b||!f||!('IntersectionObserver' in window))return;b.style.transition='opacity .35s';
new IntersectionObserver(function(e){var on=e[0].isIntersecting;b.style.opacity=on?'0':'';b.style.pointerEvents=on?'none':'';if(on){b.setAttribute('tabindex','-1');b.setAttribute('aria-hidden','true')}else{b.removeAttribute('tabindex');b.removeAttribute('aria-hidden')}}).observe(f)})();
</script>"""
ORTAK="""/* ortak araçlar: işletme adı ve şehir bağlantıdan gelebilir (?m=ad&c=şehir&w=numara&ig=instagram); mesajlar WhatsApp'a Türkçe gider */
var D=document,$=function(s,c){return(c||D).querySelector(s)},$$=function(s,c){return[].slice.call((c||D).querySelectorAll(s))};
function temiz(v,n){return String(v||'').replace(/[<>\\\\{}]/g,'').replace(/\\s+/g,' ').trim().slice(0,n)}
var Q=new URLSearchParams(location.search),BIZ={ad:temiz(Q.get('m'),48)||%AD%,il:temiz(Q.get('c'),40)||%IL%};
$$('[data-ad]').forEach(function(e){e.textContent=BIZ.ad});$$('[data-il]').forEach(function(e){e.textContent=BIZ.il});
if(Q.get('m'))D.title=BIZ.ad+%SON%;
var WN=(Q.get('w')||'').replace(/\\D/g,''),IG=(Q.get('ig')||'').replace(/[^\\w.]/g,'').slice(0,30);if(WN.length<10||WN.length>15)WN='905306284284';
if(WN!=='905306284284')$$('a[href^="tel:"]').forEach(function(a){a.href='tel:+'+WN;var w=D.createTreeWalker(a,4),n;while(n=w.nextNode())n.nodeValue=n.nodeValue.replace(/0?530 628 42 84/,/^90\\d{10}$/.test(WN)?WN.replace(/^90(\\d{3})(\\d{3})(\\d\\d)(\\d\\d)$/,'0$1 $2 $3 $4'):'+'+WN)});
$$('[data-ig]').forEach(function(a){if(IG){a.href='https://instagram.com/'+IG;a.hidden=false}else a.remove()});
function wa(t){return 'https://wa.me/'+WN+'?text='+encodeURIComponent(t)}
function yolla(t){var a=D.createElement('a');a.href=wa(t);a.target='_blank';a.rel='noopener';D.body.appendChild(a);a.click();a.remove()}
var AY=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'],GUN=['Pazar','Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi'];
function tl(n){return String(Math.round(n)).replace(/\\B(?=(\\d{3})+$)/g,'.')+' TL'}
"""
def ikon(s):
    s="<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'>"+s+"</svg>"
    return '<link rel="icon" href="data:image/svg+xml,'+s.replace('%','%25').replace('#','%23').replace('<','%3C').replace('>','%3E')+'">'
def fontlar(U,on):
    out={};D=[]
    for u in U:
        for a,st,w,wd,alt,url,ur in yazi.css(u):
            if alt not in('latin','latin-ext'):continue
            k=re.sub('[^a-z0-9]','',a.lower())+('-i' if st=='italic' else '')+('-tr' if alt=='latin-ext' else '')+'-'+hashlib.md5(url.encode()).hexdigest()[:5]+'.woff2'
            if not os.path.exists(yazi.O+k):yazi.kucult(yazi.al(url,True),yazi.TR if alt=='latin-ext' else ur,k)
            rng=yazi.TR if alt=='latin-ext' else ur
            out.setdefault((a,st,wd,k,rng),[]).append(w)
    L=[];pre=[]
    for (a,st,wd,k,rng),W in out.items():
        W=[int(x) for w in W for x in w.split()];w=str(min(W)) if min(W)==max(W) else f'{min(W)} {max(W)}'
        L.append(f"@font-face{{font-family:'{a}';font-style:{st};font-weight:{w};"+(f'font-stretch:{wd};' if wd and wd!='100%' else '')+f"font-display:swap;src:url(/media/fonts/d/{k}) format('woff2');unicode-range:{rng.replace(' ','')}}}")
        D.append((k,os.path.getsize(yazi.O+k)//1024))
        if a in on and st=='normal':pre.append(k)
    print('   yazı:',D)
    return '<!-- yazı tipleri siteden gelir (media/fonts/d); Google\'a istek gitmez -->\n'+''.join(f'<link rel="preload" as="font" type="font/woff2" href="/media/fonts/d/{x}" crossorigin>\n' for x in pre)+'<style>\n'+'\n'.join(L)+'\n</style>'
EYDIL=re.search(r"function eyDil\(\)\{.*?:n\}",open(R+'taksi.html',encoding='utf-8').read(),re.S).group(0)
def kendi_dil(p,d,html,js):
    # kendi dil menüsü olan sayfa: dil.json {anahtar:[tr,en,de,nl,fr,it,es]}, metinde {{anahtar}}, betikte %%TR%% ve %%KONUM%%
    T=json.load(open(d+'dil.json',encoding='utf-8'));L=['tr','en','de','nl','fr','it','es'];esc=lambda s:s.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
    for k in set(re.findall(r'\{\{(\w+)\}\}',html)):html=html.replace('{{'+k+'}}',esc(T[k][0]))
    js=js.replace('%%TR%%',json.dumps({k:v[0] for k,v in T.items()},ensure_ascii=False,separators=(',',':')))
    if '%%KONUM%%' in js:js=js.replace('%%KONUM%%',open('/tmp/ey/bl/konum.json').read().replace(' ',''))
    t='window.eyPD='+json.dumps({l:{k:v[i] for k,v in T.items()} for i,l in enumerate(L) if i},ensure_ascii=False,separators=(',',':'))+';if(window.eyPU)eyPU();\n'
    open(R+f'media/dil/ornek/{p}.js','w',encoding='utf-8').write(t);v=hashlib.md5(t.encode()).hexdigest()[:6]
    bas="<!-- ey-oto: dil seçilmemişse tarayıcının dili; Türkiye'deki İngilizce telefonlar ve arama robotları Türkçe görür -->\n<style>.ey-wait body{opacity:0}</style>\n<script>"+EYDIL+"\n(function(){var h=document.documentElement,q=(new URLSearchParams(location.search).get('lang')||'').toLowerCase(),L=['tr','en','de','nl','fr','it','es'],l=L.indexOf(q)<0?eyDil():q;if(L.indexOf(l)<0)l='en';if(q&&q==l)try{localStorage.setItem('ey-lang',l)}catch(e){}window.eyD=l;window.eyPJ='/media/dil/ornek/"+p+".js?v="+v+"';if(l=='tr')return;h.classList.add('ey-wait');var s=document.createElement('script');s.id='eypd';s.src=eyPJ;document.head.appendChild(s);setTimeout(function(){h.classList.remove('ey-wait')},2500)})();</script>"
    return html,js,bas
def kur(p):
    d=B+p+'/';o=lambda f:open(d+f,encoding='utf-8').read()
    b=json.loads(o('bilgi.json'));css=o('stil.css').strip();html=o('govde.html').strip();js=o('betik.js').strip()
    for k,v in b.get('veri',{}).items():js=js.replace('%%'+k+'%%',(lambda q:q.strip() if v.endswith('.js') else q.replace(' ','').strip())(open(v,encoding='utf-8').read()))
    kendi=b.get('dil')=='kendi'
    if kendi:html,js,DB=kendi_dil(p,d,html,js)
    esc=lambda s:s.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
    bas=b['ad']+b['son']
    og=''
    import og as OGM
    if p in OGM.OG and os.path.exists(R+f'media/paylas/{p}.jpg'):og=OGM.blok(p,*OGM.OG[p])+'\n'
    gor=''.join(f'<link rel="preload" as="image" href="{h}"'+(f' media="{m}"' if m else '')+' fetchpriority="high">\n' for h,m in b.get('gorsel',[]))
    ort=ORTAK.replace('%AD%',json.dumps(b['ad'],ensure_ascii=False)).replace('%IL%',json.dumps(b['il'],ensure_ascii=False)).replace('%SON%',json.dumps(b['son'],ensure_ascii=False))
    dil=DIL.replace("'ornek/avukat'",f"'ornek/{p}'")
    assert f"'ornek/{p}'" in dil
    if kendi:dil=DB
    DILSEC=re.compile(r'<!-- ey-dil-sec.*?</script>\n?',re.S)
    alt=DILSEC.sub('',GIZLE) if kendi else GIZLE;alt2=DILSEC.sub('',GERI) if kendi else GERI
    s=f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
{GUARD}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<title>{esc(bas)}</title>
<meta name="description" content="{esc(b['aciklama'])}">
{og}<meta name="theme-color" content="{b['tema']}">
{BAS}
{ikon(b['ikon'])}
{gor}{fontlar(b['yazi'],b['onyuk'])}
<style>
{css}
{b['geri']}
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
{alt}
{alt2}
</body>
</html>
"""
    open(R+p+'.html','w',encoding='utf-8',newline='').write(s)
    if kendi:print(p,len(s)//1024,'KB html (kendi dilleri)');return
    en=json.loads(o('en.json'));k=en.pop('__kalip__',[])
    en[bas]=en.pop('__baslik__',bas)
    t='eyOrnek('+json.dumps(en,ensure_ascii=False).replace('", "','",\n"')+(','+json.dumps(k,ensure_ascii=False) if k else '')+');\n'
    open(R+f'media/dil/ornek/{p}.js','w',encoding='utf-8').write(t)
    print(p,len(s)//1024,'KB html',len(t)//1024,'KB dil')
if __name__=='__main__':
    for p in sys.argv[1:]:kur(p)
