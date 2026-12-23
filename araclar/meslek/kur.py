#!/usr/bin/env python3
"""Meslek sayfalarını üretir: python3 araclar/meslek/kur.py   (metinler veri.py, resimler cek.js + resim.py)"""
import os,re,json,html,urllib.parse
from veri import S,KOD
K=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));SITE='https://eystudios.com.tr';V='3';TARIH='2026-12-22'
kv=open(K+'/kvkk.html',encoding='utf-8').read()
GUARD=kv[kv.index('<!-- ey-guard'):kv.index('<meta name="viewport"')]
FONT='\n'.join(l for l in kv.splitlines() if '@font-face' in l and not re.search('cyr|yunan|arap',l))
PK={'R':('Randevulu site','15.000 TL','5–7 iş günü',['Çok sayfalı yapı','WhatsApp’a düşen talep formu','Gün, saat ve hizmet seçimi','Google Haritalar bağlantısı']),
    'P':('Panelli site','20.000 TL','7–10 iş günü',['Randevulu sitedeki her şey','Ürün, fiyat ve fotoğraf paneli','Telefondan güncelleme','Katalog, menü ya da ilan sayfaları'])}
e=lambda s:html.escape(s,quote=True)
CSS=open(os.path.dirname(os.path.abspath(__file__))+'/sayfa.css',encoding='utf-8').read()
JS=open(os.path.dirname(os.path.abspath(__file__))+'/sayfa.js',encoding='utf-8').read()
# ortak: ana sayfaya dönüş düğmesi, örnekler bağlantısı ve yukarı çık düğmesi (bütün iç sayfalarda)
EV='''<a class="gor ev" href="/"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11.5 5.5 5 12l6.5 6.5"/></svg><span data-g="an">Ana sayfa</span></a>'''
WAI='<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2m0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2m4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2s.2-1.1.2-1.2-.2-.2-.4-.3"/></svg>'
ORL='<a class="gor" href="/ornekler">Örnekler</a>'
UPB='<button class="yuk" id="yuk" type="button" aria-label="Sayfanın başına dön"><svg class="ring" viewBox="0 0 50 50" aria-hidden="true"><circle cx="25" cy="25" r="23.5" pathLength="1"/><circle cx="25" cy="25" r="23.5" pathLength="1"/></svg><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/></svg></button>'
UPJ="""
/* yukarı çık: açılış bölümü geçilince görünür */
(function(){var b=document.getElementById('yuk'),h=document.querySelector('h1');if(!b||!h)return;b.addEventListener('click',function(){scrollTo(0,0);var l=document.querySelector('header .logo');if(l)l.focus({preventScroll:true})});new IntersectionObserver(function(k){var e=k[k.length-1];b.classList.toggle('on',!e.isIntersecting&&e.boundingClientRect.top<0)}).observe(h)})();
"""
def liste(L):return ''.join('<li>%s</li>'%e(i) for i in L)
def sayfa(x):
    u='/'+x['slug'];dl='/'+x['demo']+('?'+x['dq'] if x.get('dq') else '');im='/media/meslek/'+x['slug'];pk=PK[x['pk']]
    msg=re.sub(r'\*(.+?)\*',r'<b>\1</b>',e(x['msg']))
    baslik=x['ad']+' yaptırmak | EY Studios' if x['slug']!='qr-menu' else 'QR menü: karekodlu restoran menüsü | EY Studios'
    ld=[{'@context':'https://schema.org','@type':'Service','name':x['ad'],'serviceType':'Web sitesi tasarımı','description':x['des'],'url':SITE+u,'areaServed':'TR','provider':{'@type':'Organization','name':'EY Studios','url':SITE+'/','telephone':'+905306284284'},'offers':{'@type':'Offer','name':pk[0],'price':pk[1].replace('.','').replace(' TL',''),'priceCurrency':'TRY'}},
        {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'EY Studios','item':SITE+'/'},{'@type':'ListItem','position':2,'name':x['ad'],'item':SITE+u}]}]
    kural=''
    if x['kb']:
        kural=f'''<section class="kural"><div class="wrap"><div class="bas"><h2>{e(x['kb'])}</h2><p>{e(x['kg'])}</p></div>
<div class="iki"><div><h3>Olması gerekenler</h3><ul class="ok">{liste(x['olur'])}</ul></div><div><h3>Olmaması gerekenler</h3><ul class="no">{liste(x['olmaz'])}</ul></div></div>
<p class="kay">Kaynak: {', '.join('<a href="%s" rel="noopener" target="_blank">%s</a>'%(e(a),e(t)) for t,a in x['kay'])}. Listede yasal kuralların yanında kendi önerilerimiz de var; özet, hukuki danışmanlık yerine geçmez.</p></div></section>'''
    iki=f'<a class="yan" href="/{x["iki"][0]}" data-o>{e(x["iki"][1])}</a>' if x.get('iki') else ''
    wa='https://wa.me/905306284284?text='+urllib.parse.quote('Merhaba, '+x['ad'][0].lower()+x['ad'][1:]+' hakkında bilgi almak istiyorum.' if not x['ad'].startswith('QR') else 'Merhaba, QR menü hakkında bilgi almak istiyorum.')
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
{GUARD}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)}</title>
<meta name="description" content="{e(x['des'])}">
<!-- ey-og: bağlantı paylaşılınca görünen başlık, açıklama ve resim -->
<meta property="og:type" content="website"><meta property="og:site_name" content="EY Studios"><meta property="og:locale" content="tr_TR">
<meta property="og:url" content="{SITE}{u}"><meta property="og:title" content="{e(x['h1'])}"><meta property="og:description" content="{e(x['des'])}">
<meta property="og:image" content="{SITE}/media/paylas/{x['demo']}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(x['ad'])} örneği"><meta name="twitter:card" content="summary_large_image">
<!-- /ey-og -->
<meta name="robots" content="index, follow">
<link rel="canonical" href="{SITE}{u}">
<meta name="color-scheme" content="light dark">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png?v=3">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v=3">
<link rel="preload" href="/media/fonts/onest.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/media/fonts/onest-tr.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/media/fonts/hanken.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{var _t=localStorage.getItem('ey-theme');if(_t==='dark'||_t==='light')document.documentElement.setAttribute('data-theme',_t);}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False,separators=(',',':'))}</script>
<style>
{FONT}
{CSS}</style>
</head>
<body data-ad="{e(x['ad'])}">
<a class="atla" href="#ana">İçeriğe geç</a>
<header class="hero"><div class="wrap hd"><a class="logo" href="/" aria-label="EY Studios ana sayfa">E<span>Y</span><i> Studios</i></a><nav aria-label="Üst bağlantılar">{EV}{ORL}<a class="hb" href="{e(wa)}" aria-label="WhatsApp’tan yazın">{WAI}<span>WhatsApp’tan yazın</span></a></nav></div></header>
<main id="ana">
<div class="hero"><div class="wrap ust">
<div class="soz"><h1>{e(x['h1'])}</h1><p class="lede">{e(x['lede'])}</p>
<form id="ac" action="{e(dl.split('?')[0])}" method="get">{'<input type="hidden" name="masa" value="7">' if x.get('dq') else ''}<label for="ad">{e(x['et'])}</label><div class="sat"><input id="ad" name="m" maxlength="40" autocomplete="organization" placeholder="{e(x['or_'])}"><button class="btn" type="submit">Örneği adınızla açın</button></div></form>
{iki}</div>
<div class="mak"><div class="tar"><div class="cub"><span id="adr">www.isletmeniz.com.tr</span></div><img src="{im}-d.webp?v={V}" width="1100" height="688" alt="{e(x['ad'])} örneğinin bilgisayardaki görünümü" fetchpriority="high"></div><img class="tel" src="{im}-m.webp?v={V}" width="520" height="1040" alt="Aynı sitenin telefondaki görünümü"></div>
</div></div>
<section class="yol"><div class="wrap yg"><div><h2>{e(x['kim'])}</h2><ol>{''.join('<li><h3>%s</h3><p>%s</p></li>'%(e(a),e(b)) for a,b in x['adim'])}</ol></div>
<div class="son"><img class="tel" src="{im}-k.webp?v={V}" width="520" height="1040" loading="lazy" alt="{e(x['adim'][0][0])}: örnek siteden telefon görüntüsü"><figure><figcaption>Telefonunuza böyle gelir</figcaption><div class="bal">{msg}</div></figure></div></div></section>
<section class="oz"><div class="wrap"><h2>Sitede neler olur?</h2><dl>{''.join('<div><dt>%s</dt><dd>%s</dd></div>'%(e(a),e(b)) for a,b in x['ozl'])}</dl></div></section>
{kural}
<section class="pak"><div class="wrap pg"><div><h2>Önerdiğimiz paket: {pk[0].lower()}</h2><p>{e(x['pn'])}</p><p>İlk yılın alan adı ve barındırması ücrete dahildir, alan adı sizin adınıza alınır. Aylık ücret yoktur; sonraki yıllarda yalnız alan adını yenilersiniz.</p><a href="/">Bütün paketleri ana sayfada karşılaştırın</a></div>
<div class="kut"><p class="fiy">{pk[1]}</p><p class="sur">Teslim: {pk[2]}</p><ul class="ok">{liste(pk[3])}</ul></div></div></section>
<section class="sss"><div class="wrap sg"><h2>Sık sorulanlar</h2><div>{''.join('<details><summary>%s</summary><p>%s</p></details>'%(e(a),e(b)) for a,b in x['sss'])}</div></div></section>
<section class="kap" id="basla"><div class="wrap kg"><div><h2>Elinizde olanları işaretleyin, gerisini biz tamamlayalım</h2><p>Hepsinin hazır olması gerekmez. Listeyi gönderin; eksikleri, süreyi ve net fiyatı aynı konuşmada yazalım.</p></div>
<form id="lis"><fieldset><legend>Hazır olanlar</legend>{''.join('<label><input type="checkbox" value="%s"><span>%s</span></label>'%(e(i),e(i)) for i in x['lis'])}</fieldset><a class="btn" id="yol" href="{e(wa)}">Listeyi WhatsApp’tan gönderin</a></form></div></section>
</main>
<footer><div class="wrap"><nav aria-label="Yakın meslekler"><p>Yakın meslekler</p>{''.join('<a href="/%s">%s</a>'%(KOD[i]['slug'],e(KOD[i]['ad'])) for i in x['il'])}<a href="/ornekler">Bütün örnekler</a></nav>
<div class="alt"><span>© 2026 EY Studios TR</span><a href="tel:+905306284284">0530 628 42 84</a><a href="mailto:info@eystudios.com.tr">info@eystudios.com.tr</a><a href="/kvkk">KVKK Aydınlatma Metni</a><a href="/cerez-politikasi">Çerez Politikası</a></div></div></footer>
{UPB}
<script>
{JS}{UPJ}</script>
</body>
</html>
'''
if __name__=='__main__':
    for x in S:open(f"{K}/{x['slug']}.html",'w',encoding='utf-8').write(sayfa(x))
    # site haritası: ana sayfa, okeybul, meslek sayfaları, yasal metinler
    p=K+'/sitemap.xml';t=open(p,encoding='utf-8').read();t=re.sub(r'  <!-- meslek -->.*?<!-- /meslek -->\n','',t,flags=re.S)
    b='  <!-- meslek -->\n'+''.join(f"  <url>\n    <loc>{SITE}/{x['slug']}</loc>\n    <lastmod>{TARIH}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n" for x in S)+'  <!-- /meslek -->\n'
    i=t.index('  <url>\n    <loc>'+SITE+'/kvkk');open(p,'w',encoding='utf-8').write(t[:i]+b+t[i:])
    print(len(S),'sayfa')
