#!/usr/bin/env python3
"""Rehber yazıları, /rehber listesi ve /web-sitesi-fiyatlari hesaplayıcısı: python3 araclar/meslek/rehber.py
Metinler rehber_veri.py, görünüm sayfa.css + rehber.css, araçlar rehber.js, hesaplayıcı hesap.js. Paketler ana sayfadakiyle aynı olmalı (PAKET)."""
import os,re,json,hashlib,urllib.parse
from kur import GUARD,FONT,CSS,SITE,K,KOD,e,TARIH
from rehber_veri import R
from kur import EV,ORL,UPB,UPJ,WAI
B=os.path.dirname(os.path.abspath(__file__));ok=lambda n:open(B+'/'+n,encoding='utf-8').read()
CSS=CSS+ok('rehber.css')
PAKET=[dict(a='Tanıtım sayfası',f='7.500 TL',s='3 iş günü',n='Tek sayfa, seçtikleriniz için yeterli.',l=['Tanıtım, hizmetler ve iletişim tek sayfada','Telefona göre tasarım','Arama, WhatsApp ve harita düğmeleri','Google’da bulunmak için temel ayarlar']),
 dict(a='Randevulu site',f='15.000 TL',s='5–7 iş günü',n='Randevu ya da ayrı hizmet sayfaları bu pakette başlar.',l=['Çok sayfa: hizmetler, hakkımızda, galeri, iletişim','WhatsApp’a düşen randevu ya da rezervasyon formu','Gün, saat ve hizmet seçimi','Google Haritalar ve yerel arama ayarları']),
 dict(a='Panelli site',f='20.000 TL',s='7–10 iş günü',n='Ürünü, menüyü ya da fiyatı kendiniz değiştirmek için panel gerekir.',l=['Randevulu site paketindeki her şey','Ürün, fiyat ve fotoğrafları kendiniz güncelleyeceğiniz panel','Telefondan kolay kullanım','Katalog, menü ya da ürün sayfaları'])]
IS=[('1',1,'Randevu ya da rezervasyon alsın','Gün, saat ve hizmet seçilir, talep WhatsApp’ınıza gelir.'),
 ('2',1,'Her hizmetin ayrı sayfası olsun','Hizmetler, hakkımızda, galeri ve iletişim ayrı sayfalarda.'),
 ('3',2,'Ürün, menü ya da ilan göstersin','Liste, fotoğraf ve fiyatlar düzenli sayfalarda.'),
 ('4',2,'İçeriği kendimiz güncelleyelim','Fiyat ve fotoğrafı telefonunuzdaki panelden değiştirirsiniz.')]
EK=[('a','İkinci dil','Yabancı müşteriniz varsa'),('b','Google İşletme Profili','Haritada doğru adres, saat ve fotoğraflar'),('c','Google’da görünürlük (SEO)','Sayfaların aranan konulara göre düzenlenmesi'),('d','Yıllık bakım','Yedek, güncelleme ve küçük değişiklikler'),('g','Siber güvenlik testi','Sitenizin açıkları izninizle aranır, raporlanır'),('f','Sitede kartla ödeme','Banka ya da ödeme kuruluşuyla ayrıca sözleşme gerekir')]
def b(s):return re.sub(r'\*(.+?)\*',r'<b>\1</b>',e(s))
def wa(t):return 'https://wa.me/905306284284?text='+urllib.parse.quote(t)
def kimlik(s):
    s=s.lower().replace('i̇','i')
    for a,c in zip('çğıöşüâ’','cgiosua-'):s=s.replace(a,c)
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')
def kabuk(u,baslik,des,h1,ld,ic,js,ad,ek='',tip='article',alt='',dm=''):
    ld=[*ld,{'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':SITE+a} for i,(n,a) in enumerate([('EY Studios','/')]+([('Rehber','/rehber')] if tip=='article' else [])+[(ad,u)])]}]
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
{GUARD}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)}</title>
<meta name="description" content="{e(des)}">
<!-- ey-og: bağlantı paylaşılınca görünen başlık, açıklama ve resim -->
<meta property="og:type" content="{tip}"><meta property="og:site_name" content="EY Studios"><meta property="og:locale" content="tr_TR">
<meta property="og:url" content="{SITE}{u}"><meta property="og:title" content="{e(h1)}"><meta property="og:description" content="{e(des)}">
<meta property="og:image" content="{SITE}/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="EY Studios"><meta name="twitter:card" content="summary_large_image">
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
{ek}<style>
{FONT}
{CSS}</style>
</head>
<body data-ad="{e(ad)}">
<a class="atla" href="#ana" data-g="ic">İçeriğe geç</a>
<header class="hero"><div class="wrap hd"><a class="logo" href="/" aria-label="EY Studios ana sayfa">E<span>Y</span><i> Studios</i></a><nav aria-label="Üst bağlantılar">{EV}{"" if u=="/ornekler" else ORL}{dm}<a class="hb" href="{e(wa('Merhaba, bilgi almak istiyorum.'))}" aria-label="WhatsApp’tan yazın">{WAI}<span data-g="wa">WhatsApp’tan yazın</span></a></nav></div></header>
<main id="ana">
{ic}
</main>
<footer><div class="wrap">{alt}
<div class="alt"><span>© 2026 EY Studios TR</span><a href="tel:+905306284284">0530 628 42 84</a><a href="mailto:info@eystudios.com.tr">info@eystudios.com.tr</a><a href="/kvkk" data-g="kv">KVKK Aydınlatma Metni</a><a href="/cerez-politikasi" data-g="ce">Çerez Politikası</a></div></div></footer>
{UPB}
<script>
{js}{UPJ}</script>
{ek and DILSEC}</body>
</html>
'''
def arac(t,x):
    if t in('site','dns'):
        et,btn,not_={'site':('Sitenizin adresi','Google’da kontrol edin','Sonuçlar Google’da yeni sekmede açılır.'),'dns':('Sitenizin adresi','Kontrol edin','Kontrol, Google’ın herkese açık DNS servisiyle yapılır. Yazdığınız adres bizde kaydedilmez.')}[t]
        return f'''<form class="kutu" id="f-{t}" novalidate><label class="et" for="a-{t}">{et}</label><div class="sat"><input id="a-{t}" name="a" inputmode="url" autocomplete="url" autocapitalize="off" spellcheck="false" placeholder="isletmeniz.com"><button class="btn" type="submit">{btn}</button></div><p class="snc" id="s-{t}" role="status">{not_}</p></form>'''
    if t=='liste':return f'''<form class="kutu" id="f-lis"><fieldset><legend>{e(x['lb'])}</legend><p>{e(x['ln'])}</p>{''.join('<label><input type="checkbox" value="%s"><span>%s</span></label>'%(e(i),e(i)) for i in x['lis'])}</fieldset><div class="dgs"><a class="btn" id="l-wa" href="{e(wa('Merhaba, bilgi almak istiyorum.'))}">WhatsApp’tan gönderin</a><button class="btn bos" type="button" id="l-kop">Listeyi kopyalayın</button></div></form>'''
    if t=='mesaj':return f'''<div class="kutu"><p class="msj" id="m-met">{e(x['mesaj'])}</p><div class="dgs"><button class="btn" type="button" id="m-kop">Mesajı kopyalayın</button></div></div>'''
    raise SystemExit(t)
def blok(p,x):
    t=p[0]
    if t=='h':return f'<h2 id="{kimlik(p[1])}">{e(p[1])}</h2>'
    if t=='p':return f'<p>{b(p[1])}</p>'
    if t=='not':return f'<p class="not">{b(p[1])}</p>'
    if t=='ol':return '<ol class="adm">'+''.join(f'<li><h3>{e(a)}</h3><p>{b(c)}</p></li>' for a,c in p[1])+'</ol>'
    if t=='ul':return '<ul class="mad">'+''.join(f'<li>{b(a)}</li>' for a in p[1])+'</ul>'
    if t=='t':
        H=p[2];return '<table class="tb"><thead><tr>'+''.join(f'<th scope="col">{e(h)}</th>' for h in H)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td{" data-b=%s"%chr(34)+e(H[i])+chr(34) if i else ""}>{b(c)}</td>' for i,c in enumerate(r))+'</tr>' for r in p[1])+'</tbody></table>'
    return arac(p[1],x)
AD={x['slug']:x['ad'] for x in R};AD['web-sitesi-fiyatlari']='Web sitesi fiyatları';AD['qr-menu']='QR menü'
def nav(L,bas='İlgili sayfalar'):return f'<nav aria-label="{bas}"><p>{bas}</p>'+''.join(f'<a href="/{s}">{e(AD[s])}</a>' for s in L)+'<a href="/rehber">Bütün rehber</a></nav>'
def yazi(x):
    u='/'+x['slug'];H=[p[1] for p in x['g'] if p[0]=='h']
    kay=f'''<p class="kay">Kaynak: {', '.join('<a href="%s" rel="noopener" target="_blank">%s</a>'%(e(a),e(t)) for t,a in x['kay'])}. Kurallar değişebilir; son hâli bu sayfalardadır.</p>''' if x['kay'] else ''
    ic=f'''<div class="hero rh"><div class="wrap"><a href="/rehber">Rehber</a><h1>{e(x['h1'])}</h1><p class="lede">{b(x['kisa'])}</p></div></div>
<div class="yz"><div class="wrap"><nav class="ic" aria-label="Bu sayfada"><p>Bu sayfada</p>{''.join(f'<a href="#{kimlik(h)}">{e(h)}</a>' for h in H)}</nav>
<article>{chr(10).join(blok(p,x) for p in x['g'])}
{kay}</article></div></div>
<section class="kap"><div class="wrap kg"><div><h2>{e(x['cb'])}</h2><p>{e(x['cp'])}</p></div><div class="dgs"><a class="btn" href="{e(wa('Merhaba, bilgi almak istiyorum.'+chr(10)+'Konu: '+x['ad']))}">WhatsApp’tan yazın</a></div></div></section>'''
    ld=[{'@context':'https://schema.org','@type':'Article','headline':x['h1'],'description':x['des'],'inLanguage':'tr','datePublished':TARIH,'dateModified':TARIH,'mainEntityOfPage':SITE+u,'image':SITE+'/og-image.jpg','author':{'@type':'Organization','name':'EY Studios','url':SITE+'/'},'publisher':{'@type':'Organization','name':'EY Studios','url':SITE+'/'}}]
    return kabuk(u,x['h1']+(' | EY Studios' if len(x['h1'])<48 else ''),x['des'],x['h1'],ld,ic,ok('rehber.js'),x['ad'],alt=nav(x['il']))
def rehber():
    L=[(x['slug'],x['h1'],x['kisa']) for x in R]+[('web-sitesi-fiyatlari','Web sitesi fiyatları ve hesaplayıcı','İhtiyacınızı işaretleyin; paket, fiyat ve teslim süresi hemen görünsün.')]
    ic=f'''<div class="hero rh"><div class="wrap"><h1>Web siteniz için kısa rehberler</h1><p class="lede">Google, alan adı, bakım, güvenlik ve arıza hakkında en çok sorulanlar. Çoğu işi bu yazılarla kendiniz çözebilirsiniz.</p></div></div>
<div class="lst"><div class="wrap"><ul>{''.join(f'<li><a href="/{s}"><h2>{e(h)}</h2><p>{b(k)}</p></a></li>' for s,h,k in L)}</ul></div></div>
<section class="kap"><div class="wrap kg"><div><h2>Sorunuz burada yoksa bize yazın</h2><p>Sorunuzu işi yapan ekip yanıtlar.</p></div><div class="dgs"><a class="btn" href="{e(wa('Merhaba, bir sorum var.'))}">WhatsApp’tan sorun</a></div></div></section>'''
    d='Google İşletme Profili, Google’da görünmeme, alan adı, bakım, güvenlik ve arıza hakkında kısa, uygulanabilir rehberler.'
    ld=[{'@context':'https://schema.org','@type':'CollectionPage','name':'Rehber','url':SITE+'/rehber','description':d}]
    return kabuk('/rehber','Web sitesi rehberi | EY Studios',d,'Web siteniz için kısa rehberler',ld,ic,'','Rehber',tip='website',alt='')
pd=open(K+'/pide.html',encoding='utf-8').read()
DILSEC=''
def fiyat():
    global DILSEC
    u='/web-sitesi-fiyatlari';soz=K+'/media/dil/ornek/web-sitesi-fiyatlari.js';v=hashlib.md5(open(soz,'rb').read()).hexdigest()[:6]
    dil=re.search(r'<!-- ey-dil: .*?</script>\n',pd,re.S).group(0).replace("'ornek/pide'","'ornek/web-sitesi-fiyatlari'");dil=re.sub(r'\?v=\w+','?v='+v,dil);assert 'fiyatlari' in dil and v in dil
    DILSEC='''<script>(function(){var k=document.querySelector('.alt'),en=document.documentElement.hasAttribute('data-ey-en'),b=document.createElement('button');b.type='button';b.lang=en?'tr':'en';b.textContent=en?'Türkçe':'English';b.style.cssText='font:inherit;color:inherit;background:none;border:0;padding:8px 0;text-decoration:underline;text-underline-offset:3px;cursor:pointer';b.onclick=function(){try{localStorage.setItem('ey-lang',en?'tr':'en')}catch(e){}location.reload()};k.appendChild(b)})();</script>
'''
    kut=lambda n,v,ad,ac,k='':f'<label><input type="checkbox" name="{n}" value="{v}" data-ad="{e(ad)}"{k}><span><b>{e(ad)}</b><small>{e(ac)}</small></span></label>'
    sss=[('Bu fiyat kesin mi?','Paket fiyatları kesindir. İhtiyacınız paketin dışına çıkıyorsa farkı işe başlamadan yazılı bildiririz; onayınız olmadan ücret eklenmez.'),
     ('Listeden seçmek zorunda mıyım?','Hayır. Ne istediğinizi kendi cümlelerinizle yazmanız yeterli; uygun paketi birlikte belirleriz.'),
     ('Sonradan üst pakete geçebilir miyim?','Evet. Siteniz büyüdükçe randevu ya da panel eklenebilir. Farkı o gün yazılı bildiririz.')]
    P=PAKET[0]
    ic=f'''<div class="hero rh"><div class="wrap"><h1>Web sitesi fiyatınızı kendiniz hesaplayın</h1><p class="lede">İhtiyacınızı işaretleyin; paket, fiyat ve teslim süresi hemen görünsün. Hesaplayıcıyı kullanmak zorunda değilsiniz, doğrudan da yazabilirsiniz.</p></div></div>
<div class="hs"><div class="wrap"><form id="hf">
<fieldset><legend>Siteniz ne yapsın?<span>Tanıtım, iletişim, harita ve WhatsApp düğmesi her pakette var. Başka ihtiyacınız yoksa boş bırakın.</span></legend><div class="sc">{''.join(kut('s',v,a,c,f' data-k="{k}"') for v,k,a,c in IS)}</div></fieldset>
<fieldset><legend>Bunlardan biri de gerekir mi?<span>Paket fiyatına dahil değildir; fiyatı görüşmede netleşir.</span></legend><div class="sc">{''.join(kut('e',v,a,c) for v,a,c in EK)}</div></fieldset>
<fieldset><legend><label for="isl" style="all:unset">İşletmenizin adı</label><span>İsteğe bağlıdır, mesajınıza eklenir.</span></legend><input id="isl" maxlength="40" autocomplete="organization" placeholder="Örnek: Işık Kuaför"></fieldset>
<a class="mt" href="#fis"><span>Paket fiyatı</span> <b id="hw2">{P['f']}</b></a></form>
<div class="fis" id="fis"><div aria-live="polite"><h2 id="pa">{P['a']}</h2><p class="fiy" id="pf">{P['f']}</p><p class="sur" id="ps">Teslim: {P['s']}</p><p class="ned" id="pn">{e(P['n'])}</p></div><ul class="ok" id="pl">{''.join(f'<li>{e(i)}</li>' for i in P['l'])}</ul>
<div class="ek" id="ekb" hidden><h3>Ayrıca istedikleriniz</h3><ul id="ekl"></ul></div>
<p class="kc">İlk yılın alan adı ve barındırması dahildir, aylık ücret yoktur. Kesin teklif yazılı kapsamla verilir.</p>
<div class="dgs"><a class="btn" id="hw" href="{e(wa('Merhaba, fiyat hesaplama sayfasından yazıyorum.'))}">Bu seçimle WhatsApp’tan yazın</a><button class="btn bos" type="button" id="hk">Bağlantıyı kopyalayın</button><button class="btn bos" type="button" id="hy">Yazdırın</button></div></div></div></div>
<section class="bilgi"><div class="wrap"><div><h2>Fiyatı ne değiştirir?</h2><p>Sayfa sayısı, randevu ya da panel gibi özellikler ve içeriğin hazır olup olmadığı. Logo, metin ve fotoğraflarınız hazırsa iş hızlanır. Hazır değilse neyin eksik olduğunu birlikte çıkarırız.</p></div>
<div><h2>Sonraki yıllarda ne ödersiniz?</h2><p>Yalnız alan adınızın yenilemesini. Barındırma için bizden aylık fatura gelmez. Yıllık bakım isterseniz ayrıca konuşulur, zorunlu değildir.</p></div></div></section>
<section class="sss"><div class="wrap sg"><h2>Fiyat hakkında sorulanlar</h2><div>{''.join(f'<details><summary>{e(a)}</summary><p>{e(c)}</p></details>' for a,c in sss)}</div></div></section>
<section class="kap"><div class="wrap kg"><div><h2>Seçim yapmadan da sorabilirsiniz</h2><p>İşinizi iki cümleyle anlatın; hangi paketin yeteceğini, fazlası gerekmiyorsa onu da söyleyelim.</p></div><div class="dgs"><a class="btn" href="{e(wa('Merhaba, web sitesi için bilgi almak istiyorum.'))}">WhatsApp’tan sorun</a></div></div></section>'''
    d='Web sitesi fiyatları: 7.500, 15.000 ve 20.000 TL. İhtiyacınızı işaretleyin, paketi ve teslim süresini hemen görün.'
    ld=[{'@context':'https://schema.org','@type':'OfferCatalog','name':'Web sitesi paketleri','url':SITE+u,'itemListElement':[{'@type':'Offer','name':p['a'],'price':p['f'].replace('.','').replace(' TL',''),'priceCurrency':'TRY','description':', '.join(p['l'])} for p in PAKET]}]
    js=ok('hesap.js').replace('PAKET',json.dumps(PAKET,ensure_ascii=False,separators=(',',':')),1)
    return kabuk(u,'Web sitesi fiyatları 2026 ve hesaplayıcı | EY Studios',d,'Web sitesi fiyatınızı kendiniz hesaplayın',ld,ic,js,'Web sitesi fiyatları',ek=dil,tip='website',alt=nav(['web-sitesi-yaptirirken-sorulacaklar','web-sitesi-bakimi','alan-adi-kimin-ustune']))
if __name__=='__main__':
    an=open(K+'/araclar/ana/kaynak.html',encoding='utf-8').read()
    for p in PAKET:
        for t in(p['a'],p['f'],p['s'],*p['l']):assert t.replace('’',"'") in an.replace('’',"'"),'Ana sayfada yok: '+t
    U=[x['slug'] for x in R]+['rehber','web-sitesi-fiyatlari']
    for x in R:
        for s in x['il']:assert s in AD
        open(f"{K}/{x['slug']}.html",'w',encoding='utf-8').write(yazi(x))
    open(K+'/rehber.html','w',encoding='utf-8').write(rehber());open(K+'/web-sitesi-fiyatlari.html','w',encoding='utf-8').write(fiyat())
    p=K+'/sitemap.xml';t=open(p,encoding='utf-8').read();t=re.sub(r'  <!-- rehber -->.*?<!-- /rehber -->\n','',t,flags=re.S)
    q='  <!-- rehber -->\n'+''.join(f"  <url>\n    <loc>{SITE}/{s}</loc>\n    <lastmod>{TARIH}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n" for s in U)+'  <!-- /rehber -->\n'
    i=t.index('  <url>\n    <loc>'+SITE+'/kvkk');open(p,'w',encoding='utf-8').write(t[:i]+q+t[i:]);print(len(U),'sayfa')
