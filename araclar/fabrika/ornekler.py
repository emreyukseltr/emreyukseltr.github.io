#!/usr/bin/env python3
"""/ornekler: bütün örneklerin aramalı, süzgeçli listesi, 20 dilde (metinler galeri_dil.py + ana sayfanın dil dosyaları). python3 araclar/fabrika/ornekler.py  (veri: liste.py, görüntüler: cek.js)"""
import sys,os,json,re,hashlib
B=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[B+'../meslek',B]
import liste,rehber,galeri_dil
from rehber import kabuk,e,SITE
R=liste.R;L=liste.oku();n=len(L);ok=lambda f:open(B+f,encoding='utf-8').read()
v=lambda f:hashlib.md5(open(R+f,'rb').read()).hexdigest()[:5]
def t(tr,en=''):return e(tr)
say={k:sum(x['k']==k for x in L) for k,_,_ in liste.GRUP}
kart=''.join(f'''<li><a href="{e(x['h'])}" data-h="{e(x['h'])}" data-k="{x['k']}" data-f="{v('media/ornekler/'+x['p'].split('?')[0]+'.mp4')}" data-s="{e(x['s']+' '+x['a'])}"><span class="cr"><img src="/{x['m']}.webp?v={v(x['m']+'.webp')}" width="300" height="650" alt=""{' loading="lazy"' if i>5 else ''} decoding="async"></span><b>{t(x['t'],x['te'])}</b><p>{t(x['d'],x['de'])}</p></a></li>
''' for i,x in enumerate(L))
suz=f'<button type="button" data-k="" data-g="hep" aria-pressed="true">{t("Hepsi","All")}</button>'+''.join(f'<button type="button" data-k="{k}" data-g="g_{k}" aria-pressed="false">{t(a,b)}</button>' for k,a,b in liste.GRUP if say[k])
h1='Mesleğinizi yazın, sitenizi görün'
ic=f'''<div class="hero og"><div class="wrap"><h1 data-g="h1">{t(h1,'Type your trade, see your site')}</h1><p class="lede" data-g="led">{t(f'{n} çalışan örnek var. Adınızı yazın, hepsi sizin adınızla açılsın.',f'{n} working samples. Type your name and they all open with it.')}</p>
<div class="ara"><label><span data-g="mes">{t('Mesleğiniz','Your trade')}</span><input type="search" id="q" data-gp="mp" autocomplete="off" placeholder="{t('Örneğin kuaför','For example hair salon')}"></label><label><span data-g="isl">{t('İşletmenizin adı','Your business name')}</span><input type="text" id="ad" data-gp="ip" maxlength="48" autocomplete="organization" placeholder="{t('Örneğin Yılmaz Kuaför','For example Smith & Co')}"></label></div>
<div class="suz" id="suz" role="group" aria-label="{t('Mesleğe göre süz','Filter by trade')}">{suz}</div></div></div>
<div class="gal"><div class="wrap"><p class="adt" id="adt" aria-live="polite">{n} örnek</p>
<ul class="duv" id="duv">
{kart}</ul>
<div class="yok" id="yok" hidden><h2 data-g="yh">{t('Bu meslek için örneğimiz henüz yok','We have no sample for this trade yet')}</h2><p data-g="yp">{t('Yazın, sizin işinize göre bir ilk ekran hazırlayıp gösterelim.','Write to us and we will prepare a first screen for your business.')}</p><a class="btn" id="yk" data-g="wa" href="https://wa.me/905306284284">{t('WhatsApp’tan yazın','Write on WhatsApp')}</a></div></div></div>
<section class="kap"><div class="wrap kg"><div><h2 data-g="kh">{t('Beğendiğiniz örneği söyleyin, sizin için kuralım','Tell us which sample you like and we will build yours')}</h2><p data-g="kp">{t('Renk, yazı ve bölümler işinize göre değişir. Fiyatı baştan bellidir.','Colours, texts and sections change to fit your business. The price is known up front.')}</p></div><div class="dgs"><a class="btn" href="https://wa.me/905306284284?text=Merhaba%2C%20%C3%B6rneklerinizi%20inceledim.%20Bilgi%20almak%20istiyorum." data-g="wa">{t('WhatsApp’tan yazın','Write on WhatsApp')}</a> <a class="yan" href="/web-sitesi-fiyatlari" data-g="fi">{t('Fiyatlara bakın','See prices')}</a></div></div></section>
'''
ld=[{'@context':'https://schema.org','@type':'CollectionPage','name':'Web sitesi örnekleri','url':SITE+'/ornekler','mainEntity':{'@type':'ItemList','numberOfItems':n,'itemListElement':[{'@type':'ListItem','position':i+1,'name':x['t'],'url':SITE+x['h']} for i,x in enumerate(L)]}}]
bas=f'Web sitesi örnekleri, {n} meslek için çalışan siteler | EY Studios'
# ---------- 20 dil: her dil ayrı dosya, yalnız gerekince iner ----------
def ana(l):
    x=open(R+f'media/dil/{l}.js',encoding='utf-8').read();return json.loads(x[x.index('.'+l+'=')+len(l)+2:].rstrip().rstrip(';'))
os.makedirs(R+'media/dil/galeri',exist_ok=True);C=galeri_dil.oku();en=ana('en');eks={};hs=''
for l,(u,ye) in C.items():
    A=ana(l);u={k:x.replace('{n}',str(n)) for k,x in u.items()};u['say']=C[l][0]['say'];u.update({'g_'+k:A['n']['df_'+k] for k,_,_ in liste.GRUP});u.update(hep=A['n']['df_all'],kv=A['f']['kvl'],ce=A['f']['cpl'],ic=A['ar'][0],yuk=A['ar'][8]);o={}
    for x in L:
        if x['p'] in ye:o[x['p']]=ye[x['p']]
        elif 'dl_'+x['x'] in A['n'] and x['p'] not in liste.YENI:o[x['p']]=(A['n']['dl_'+x['x']],A['n']['dd_'+x['x']])
        elif l!='en' and {'cocuk-doktoru':'cocuk'}.get(x['p'],x['p']) in('burger','mobilya','tabak','cocuk','kule'):k={'cocuk-doktoru':'cocuk'}.get(x['p'],x['p']);o[x['p']]=(A['n']['dl_'+k],A['n']['dd_'+k])
        else:
            o[x['p']]=(x['te'],x['de'])
            if l!='en':eks.setdefault(x['p'],[]).append(l)
    d='eyGal('+json.dumps(l)+','+json.dumps(u,ensure_ascii=False,separators=(',',':'))+','+json.dumps(o,ensure_ascii=False,separators=(',',':'))+');\n';open(R+f'media/dil/galeri/{l}.js','w',encoding='utf-8').write(d);hs+=d
if eks:print('çevirisi eksik (İngilizce görünür):',{k:len(x) for k,x in eks.items()})
gv=hashlib.md5(hs.encode()).hexdigest()[:6]
kay=open(R+'araclar/ana/kaynak.html',encoding='utf-8').read();sec=re.search(r'window\.eyPick=function\(\)\{.*?\n\};',kay,re.S)[0];LANGS=re.search(r'var LANGS = \{.*?\n  \};',kay,re.S)[0];FL=re.search(r'var FL = \{.*?\n  \};',kay,re.S)[0]
bas_js=f"""<!-- dil: açılışta ziyaretçinin dili (kural ana sayfadakiyle aynı), metinler media/dil/galeri/ -->
<style>.ey-wait body{{opacity:0}}</style>
<script>{sec}
window.eyGal=function(l,u,s){{(eyGal.d=eyGal.d||{{}})[l]=[u,s];if(eyGal.on)eyGal.on(l)}};window.eyGetir=function(l,h){{var j=document.createElement('script');j.src='/media/dil/galeri/'+l+'.js?v={gv}';j.onerror=h;document.head.appendChild(j)}};window.eyAc=eyPick().l;
if(eyAc!='tr'){{document.documentElement.classList.add('ey-wait');setTimeout(function(){{document.documentElement.classList.remove('ey-wait')}},2500);eyGetir(eyAc)}}</script>"""
menu='<div class="dm"><button type="button" class="ev db" id="db" aria-haspopup="true" aria-expanded="false" aria-controls="dl" aria-label="TR · Türkçe">TR</button><div class="dl" id="dl" role="menu"></div></div>'
js=ok('ornekler.js').replace('/*DIL*/',LANGS+'\n  '+FL)
h=kabuk('/ornekler',bas,f'Avukat, doktor, kuaför, burgerci, mobilyacı… {n} meslek için çalışan web sitesi örneği. Adınızı yazın, örnek sizin adınızla açılsın.',h1,ld,ic,js,'Örnekler',bas_js+'\n','website',dm=menu)
yz='\n'.join(l.strip() for l in kay.splitlines() if '@font-face' in l and re.search('cyr|yunan|arap',l))+'\n'  # Kiril, Yunan, Arap harfleri: yalnız o dillerde iner
h=h.replace('</style>\n</head>',yz+ok('ornekler.css')+'</style>\n</head>');assert ok('ornekler.css')[:20] in h
open(R+'ornekler.html','w',encoding='utf-8').write(h)
sm=open(R+'sitemap.xml',encoding='utf-8').read()
if SITE+'/ornekler<' not in sm:
    i=sm.index('  <url>\n    <loc>'+SITE+'/kvkk');open(R+'sitemap.xml','w',encoding='utf-8').write(sm[:i]+f"  <url>\n    <loc>{SITE}/ornekler</loc>\n    <lastmod>{rehber.TARIH}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.9</priority>\n  </url>\n"+sm[i:])
print(n,'örnek',len(h)//1024,'KB',say)
