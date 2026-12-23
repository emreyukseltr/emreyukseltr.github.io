#!/usr/bin/env python3
"""/ornekler: bütün örneklerin aramalı, süzgeçli, canlı önizlemeli listesi. python3 araclar/fabrika/ornekler.py  (veri: liste.py, görüntüler: cek.js)"""
import sys,os,json,re,hashlib
B=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[B+'../meslek',B]
import liste,rehber
from rehber import kabuk,e,SITE
R=liste.R;L=liste.oku();n=len(L);ok=lambda f:open(B+f,encoding='utf-8').read()
v=lambda f:hashlib.md5(open(R+f,'rb').read()).hexdigest()[:5]
T={}
def t(tr,en):T[tr]=en;return e(tr)
say={k:sum(x['k']==k for x in L) for k,_,_ in liste.GRUP}
kart=''.join(f'''<li><a href="{e(x['h'])}" data-h="{e(x['h'])}" data-k="{x['k']}" data-g="/{x['g']}.webp?v={v(x['g']+'.webp')}" data-t="{e(x['t'])}" data-s="{e(x['s']+' '+x['a'])}"><span class="cr"><img src="/{x['m']}.webp?v={v(x['m']+'.webp')}" width="300" height="650" alt=""{' loading="lazy"' if i>5 else ''} decoding="async"></span><b>{t(x['t'],x['te'])}</b><p>{t(x['d'],x['de'])}</p></a></li>
''' for i,x in enumerate(L))
suz=f'<button type="button" data-k="" aria-pressed="true">{t("Hepsi","All")}</button>'+''.join(f'<button type="button" data-k="{k}" aria-pressed="false">{t(a,b)}</button>' for k,a,b in liste.GRUP if say[k])
h1='Mesleğinizi yazın, sitenizi görün'
ic=f'''<div class="hero og"><div class="wrap"><h1>{t(h1,'Type your trade, see your site')}</h1><p class="lede">{t(f'{n} çalışan örnek var. Adınızı yazın, hepsi sizin adınızla açılsın.',f'{n} working samples. Type your name and they all open with it.')}</p>
<div class="ara"><label><span>{t('Mesleğiniz','Your trade')}</span><input type="search" id="q" autocomplete="off" placeholder="{t('Örneğin kuaför','For example hair salon')}"></label><label><span>{t('İşletmenizin adı','Your business name')}</span><input type="text" id="ad" maxlength="48" autocomplete="organization" placeholder="{t('Örneğin Yılmaz Kuaför','For example Smith & Co')}"></label></div>
<div class="suz" id="suz" role="group" aria-label="{t('Mesleğe göre süz','Filter by trade')}">{suz}</div></div></div>
<div class="gal"><div class="wrap"><p class="adt" id="adt" aria-live="polite"><span>{n}</span> <span>{t('örnek','samples')}</span></p>
<ul class="duv" id="duv">
{kart}</ul>
<div class="yok" id="yok" hidden><h2>{t('Bu meslek için örneğimiz henüz yok','We have no sample for this trade yet')}</h2><p>{t('Yazın, sizin işinize göre bir ilk ekran hazırlayıp gösterelim.','Write to us and we will prepare a first screen for your business.')}</p><a class="btn" id="yk" href="https://wa.me/905306284284">{t('WhatsApp’tan yazın','Write on WhatsApp')}</a></div></div></div>
<section class="kap"><div class="wrap kg"><div><h2>{t('Beğendiğiniz örneği söyleyin, sizin için kuralım','Tell us which sample you like and we will build yours')}</h2><p>{t('Renk, yazı ve bölümler işinize göre değişir. Fiyatı baştan bellidir.','Colours, texts and sections change to fit your business. The price is known up front.')}</p></div><div class="dgs"><a class="btn" href="https://wa.me/905306284284?text=Merhaba%2C%20%C3%B6rneklerinizi%20inceledim.%20Bilgi%20almak%20istiyorum.">{t('WhatsApp’tan yazın','Write on WhatsApp')}</a> <a class="yan" href="/web-sitesi-fiyatlari">{t('Fiyatlara bakın','See prices')}</a></div></div></section>
<dialog class="on" id="on" aria-labelledby="oa"><div class="sah"><div class="chz" id="chz" role="group" aria-label="{t('Ekran','Screen')}"><button type="button" data-v="tel" aria-pressed="true">{t('Telefon','Phone')}</button><button type="button" data-v="tab" aria-pressed="false">{t('Tablet','Tablet ')}</button><button type="button" data-v="bil" aria-pressed="false">{t('Bilgisayar','Computer')}</button></div>
<div class="aln" id="aln"><div class="cih tel" id="cih"><img id="yr" alt=""><iframe id="fr" title="{t('Örneğin canlı görünümü','Live view of the sample')}"></iframe></div></div><button type="button" class="gd so" id="so" aria-label="{t('Önceki örnek','Previous sample')}"></button><button type="button" class="gd sg" id="sg" aria-label="{t('Sonraki örnek','Next sample')}"></button></div>
<div class="pn"><button type="button" class="kp" id="kp">{t('Kapat','Close')}</button><div><h2 id="oa"></h2><p id="od"></p></div><label><span>{t('İşletmenizin adı','Your business name')}</span><input type="text" id="ad2" maxlength="48" autocomplete="organization"></label><a class="btn" id="ow" href="https://wa.me/905306284284">{t('Bunun gibi istiyorum','I want one like this')}</a><a class="btn b" id="ot" href="/" target="_blank" rel="noopener">{t('Yeni sekmede açın','Open in a new tab')}</a><div class="kr"><div id="kq"></div><p>{t('Telefonunuzun kamerasını tutun, örnek cebinizde açılsın.','Point your phone camera here and the sample opens on it.')}</p></div></div></dialog>
'''
ld=[{'@context':'https://schema.org','@type':'CollectionPage','name':'Web sitesi örnekleri','url':SITE+'/ornekler','mainEntity':{'@type':'ItemList','numberOfItems':n,'itemListElement':[{'@type':'ListItem','position':i+1,'name':x['t'],'url':SITE+x['h']} for i,x in enumerate(L)]}}]
T.update({'Ana sayfa':'Home','WhatsApp’tan yazın':'Write on WhatsApp','İçeriğe geç':'Skip to content','KVKK Aydınlatma Metni':'Privacy notice','Çerez Politikası':'Cookie policy','Üst bağlantılar':'Top links','EY Studios ana sayfa':'EY Studios home page','Karekod':'QR code'})
bas=f'Web sitesi örnekleri, {n} meslek için çalışan siteler | EY Studios';T[bas]=f'{n} working website samples | EY Studios'
s='eyOrnek('+json.dumps(T,ensure_ascii=False).replace('", "','",\n"')+');\n';open(R+'media/dil/ornek/ornekler.js','w',encoding='utf-8').write(s)
K=sys.modules.get('kur');dil=re.search(r'<!-- ey-dil:.*?</script>',open(R+'web-sitesi-fiyatlari.html',encoding='utf-8').read(),re.S)[0].replace("ornek/web-sitesi-fiyatlari","ornek/ornekler");dil=re.sub(r"\?v=\w+",'?v='+hashlib.md5(s.encode()).hexdigest()[:6],dil)
h=kabuk('/ornekler',bas,f'Avukat, doktor, kuaför, burgerci, mobilyacı… {n} meslek için çalışan web sitesi örneği. Adınızı yazın, örnek sizin adınızla açılsın.',h1,ld,ic,ok('ornekler.js'),'Örnekler',dil+'\n','website')
h=h.replace('</style>\n</head>',ok('ornekler.css')+'</style>\n</head>');assert ok('ornekler.css')[:20] in h
sec=open(R+'web-sitesi-fiyatlari.html',encoding='utf-8').read();m=re.search(r'<!-- ey-dil-sec.*?</script>',sec,re.S)
if m and 'ey-dil-sec' not in h:h=h.replace('</body>',m[0]+'\n</body>')
open(R+'ornekler.html','w',encoding='utf-8').write(h)
sm=open(R+'sitemap.xml',encoding='utf-8').read()
if SITE+'/ornekler<' not in sm:
    i=sm.index('  <url>\n    <loc>'+SITE+'/kvkk');open(R+'sitemap.xml','w',encoding='utf-8').write(sm[:i]+f"  <url>\n    <loc>{SITE}/ornekler</loc>\n    <lastmod>{rehber.TARIH}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.9</priority>\n  </url>\n"+sm[i:])
print(n,'örnek',len(h)//1024,'KB',say)
