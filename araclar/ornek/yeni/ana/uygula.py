# Ana sayfa: 41 örnek kartı, meslek dizini ve 20 dil dosyası. Tekrar çalıştırılabilir.
import json,re,sys,html
sys.path.insert(0,'/tmp/ey/yeni/ana')
from kart1 import K1
from kart2 import K2
from kart3 import K3
K={**K1,**K2}
R='/home/user/emreyukseltr.github.io/'
V='16'  # resim sürümü
DILLER='tr en de nl fr it es pt sv pl ro bg el ru uk az ar fa zh ja'.split()
YENI='guzellik otel veteriner fotografci kafe kurs otoservis cekici peyzaj nakliyat tekne spor temizlik incir kiralama'.split()
# anahtar: (adres, resim, grup, kart başlığı, dizindeki Türkçe ad, dizin için dil anahtarı)
D={
'avukat':('/avukat','avukat','ofis','Defne & Kaya Hukuk','Avukat','p1'),
'inci':('/dis-klinigi','inci','saglik','İNCİ Diş Atölyesi','Diş kliniği','p4'),
'kuyumcu':('/kuyumcu','kuyumcu','magaza','Aurum Kuyumculuk','Kuyumcu','p15'),
'optik':('/optik','optik','magaza','Berrak Optik','Optik','p22'),
'guzellik':('/guzellik','guzellik','guzellik','Mira Güzellik','Güzellik merkezi','dl_guzellik'),
'emlak':('/emlak','emlak','yapi','Atlas Gayrimenkul','Emlakçı','p21'),
'otel':('/otel','otel','turizm','Taş Avlu Pansiyon','Otel ve pansiyon','dl_otel'),
'kuafor':('/kuafor','kuafor','guzellik','Maison Nova','Kuaför','p6'),
'galeri':('/galeri','galeri','magaza','Kuzey Otomotiv','Oto galeri','p25'),
'pastane':('/pastane','pastane','yeme','Butik Pasta Atölyesi','Pastane','p23'),
'berber':('/berber','berber','guzellik','Kara Makas','Berber','p7'),
'ocakbasi':('/restoran-ocakbasi','ocakbasi','yeme','Kor Ocakbaşı','Restoran','p5'),
'mimar':('/mimar','mimar','ofis','Nehir Mimarlık','Mimar ve iç mimar','p14'),
'masa':('/masa?masa=7','masa','yeme','Köşe Kahve','QR menü','dl_masa'),
'doktor':('/doktor','doktor','saglik','Uzm. Dr. Selim Arslan','Doktor','p2'),
'tekne':('/tekne','tekne','turizm','Poyraz Tekne','Tekne turu','dl_tekne'),
'cicekci':('/cicekci','cicekci','magaza','Çiçek Atölyesi','Çiçekçi','p24'),
'taksi':('/taksi','taksi','hizmet','Yıldız Taksi','Taksi','p18'),
'kiralama':('/arac-kiralama','arac-kiralama','turizm','Meltem Araç Kiralama','Araç kiralama','dl_kiralama'),
'veteriner':('/veteriner','veteriner','saglik','Patika Veteriner Kliniği','Veteriner','dl_veteriner'),
'diyetisyen':('/diyetisyen','diyetisyen','saglik','kök Beslenme','Diyetisyen','p3'),
'kafe':('/kafe','kafe','yeme','Telve Kahve','Kafe','dl_kafe'),
'oto':('/oto','oto','hizmet','Nova Detailing','Oto yıkama ve kaplama','p9'),
'nakliyat':('/nakliyat','nakliyat','hizmet','Omuz Nakliyat','Evden eve nakliyat','dl_nakliyat'),
'psikolog':('/psikolog','psikolog','saglik','Psk. Deniz Arslan','Psikolog','p11'),
'peyzaj':('/peyzaj','peyzaj','yapi','Koru Peyzaj','Peyzaj ve bahçe','dl_peyzaj'),
'spor':('/spor','spor','saglik','Kavis Stüdyo','Yoga ve pilates','dl_spor'),
'pide':('/pide','pide','yeme','Etli Ekmek Salonu','Pideci','p17'),
'temizlik':('/temizlik','temizlik','hizmet','Çın Temizlik','Temizlik şirketi','dl_temizlik'),
'davet':('/davet','davet','hizmet','Maison Lumière','Davet salonu','p12'),
'fotografci':('/fotografci','fotografci','hizmet','Ada Fotoğraf','Fotoğrafçı','dl_fotografci'),
'kurs':('/kurs','kurs','hizmet','Pergel Etüt Merkezi','Kurs ve etüt merkezi','dl_kurs'),
'tirnak':('/tirnak','tirnak','guzellik','Nude Nail Atelier','Tırnak stüdyosu','p8'),
'cekici':('/cekici','cekici','hizmet','Kılavuz Yol Yardım','Çekici ve yol yardım','dl_cekici'),
'taki':('/taki','taki','magaza','Mira Takı','Takı ve butik','p10'),
'otoservis':('/oto-servis','oto-servis','hizmet','Devir Oto Servis','Oto servis','dl_otoservis'),
'incir':('/incir','incir','magaza','Sarılop İncir','Yöresel ürün','dl_incir'),
'hafriyat':('/hafriyat','hafriyat','yapi','Nova Hafriyat','Hafriyat','p13'),
'tadilat':('/tadilat','tadilat','yapi','Kaya Yapı','Tadilat','p20'),
'kargo':('/kargo','kargo','hizmet','Hızlı Kargo','Kargo','p19'),
'kartvizit':('/kartvizit','kartvizit','ofis','Dijital kartvizit','Dijital kartvizit','dl_kartvizit')
}
assert len(D)==41
GRUP=[('saglik','Sağlık'),('yeme','Yeme içme'),('guzellik','Güzellik'),('magaza','Mağaza'),('hizmet','Hizmet'),('ofis','Hukuk ve ofis'),('turizm','Turizm'),('yapi','Yapı ve emlak')]
SIRA={'saglik':'doktor inci diyetisyen psikolog veteriner spor','yeme':'ocakbasi kafe pastane pide masa','guzellik':'kuafor berber guzellik tirnak','magaza':'kuyumcu taki optik cicekci galeri incir',
 'hizmet':'taksi kargo nakliyat temizlik otoservis oto cekici fotografci davet kurs','ofis':'avukat mimar kartvizit','turizm':'otel tekne kiralama','yapi':'emlak tadilat hafriyat peyzaj'}
assert sorted(sum((v.split() for v in SIRA.values()),[]))==sorted(D)
for g,v in SIRA.items():
    for k in v.split():assert D[k][2]==g,(k,g)
# hero seçicisindeki meslek adları: ikiye ayrılan ya da belirsiz kalanlar düzeltilir
P={'es':{'p10':'Bisutería','p9':'Cuidado del coche'},'fr':{'p25':'Vente de voitures','p9':'Soin auto'},'it':{'p9':'Cura auto'},'en':{'p6':'Hair salon'},'pl':{'p6':'Fryzjer'},'sv':{'p6':'Frisör'},'pt':{'p6':'Cabeleireiro'},
 'ro':{'p6':'Coafor'},'bg':{'p6':'Фризьор'},'uk':{'p6':'Перукарня'},'az':{'p6':'Saç salonu'},'ar':{'p6':'صالون نسائي'},'fa':{'p6':'آرایشگاه زنانه'},'ja':{'p6':'美容室'},'tr':{'df_yapi':'Yapı ve emlak'}}
def oku(l):
    s=open(R+f'media/dil/{l}.js',encoding='utf-8').read();i=s.index('.'+l+'=')+len(l)+2
    return s[:i],json.loads(s[i:].rstrip().rstrip(';'))
def yaz(l,bas,d):open(R+f'media/dil/{l}.js','w',encoding='utf-8').write(bas+json.dumps(d,ensure_ascii=False,indent=1)+';\n')
TR=None
for l in DILLER:
    bas,d=oku(l);n=d['n'];L=K[l].split('\n');k3=K3[l]
    d.pop('demo',None)
    for i in range(1,19):n.pop(f'sek{i}_t',None);n.pop(f'sek{i}_d',None)
    for i,k in enumerate(YENI):
        a,b=L[i].split('|');n['dl_'+k]=a.strip();n['dd_'+k]=b.strip()
    n['dd_psikolog'],n['dd_cicekci'],n['dd_pastane']=(x.strip() for x in L[15:18])
    for k in ('df_turizm','dd_taksi','dd_optik','dm_ad','dm_adp','dm_ok','sek_s','sek_y','dd_masa'):n[k]=k3[k]
    n.update(P.get(l,{}))
    if l=='tr':TR=n
    yaz(l,bas,d)
# listenin başı: telefonda ilk 8, bilgisayarda ilk 12 kart açıkta durur
ONDE='avukat inci kuyumcu emlak otel kuafor kiralama ocakbasi guzellik optik galeri pastane'.split()
e=lambda t:html.escape(t,quote=False)
def kart(k):
    h,r,g,ad,_,_=D[k]
    return f'''        <a class="dcard" href="{h}" data-g="{g}">
          <div class="dshot"><img src="media/vitrin/d-{r}.webp?v={V}" srcset="media/vitrin/d-{r}-s.webp?v={V} 520w, media/vitrin/d-{r}.webp?v={V} 960w" sizes="(min-width: 1180px) 275px, (min-width: 760px) 31vw, 46vw" alt="{html.escape(ad)} örnek sitesinin ekran görüntüsü" width="960" height="600" loading="lazy" decoding="async"></div>
          <span class="dlab" data-i18n="dl_{k}">{e(TR['dl_'+k])}</span>
          <h3>{e(ad)}</h3>
          <p data-i18n="dd_{k}">{e(TR['dd_'+k])}</p>
        </a>
'''
s=open(R+'araclar/ana/kaynak.html',encoding='utf-8',newline='').read()
a=s.index('<div class="dgrid short" id="dgrid">\n')+len('<div class="dgrid short" id="dgrid">\n');b=s.index('      </div>\n      <button type="button" class="btn ghost dmore"',a)
s=s[:a]+''.join(kart(k) for k in ONDE+[k for k in D if k not in ONDE])+s[b:]
s=re.sub(r'(<span data-fs="more">Tüm örnekleri göster</span>) \(\d+\)',r'\1 (41)',s)
# meslek dizini
def grup(g,ad):
    li=''.join(f'<li><a href="{D[k][0]}" data-sek="{D[k][5]}">{e(D[k][4])}</a></li>' for k in SIRA[g].split())
    return f'''        <div class="mgr"><h3><span data-i18n="df_{g}">{ad}</span><button type="button" aria-expanded="false" data-i18n="df_{g}">{ad}</button></h3><ul>{li}</ul></div>
'''
import sys as _s;_s.path.insert(0,'/home/user/emreyukseltr.github.io/araclar/meslek');from veri import S as _S;_M={x['demo']:x['slug'] for x in _S}
_g=grup
def grup(*x):
    import re;return re.sub(r'<a href="/([^"]+)" data-sek=',lambda m:f'<a href="/{_M[m.group(1).split("?")[0]]}" data-d="/{m.group(1)}" data-sek=' if m.group(1).split('?')[0] in _M else m.group(0),_g(*x))
yeni='      <div class="mdiz">\n'+''.join(grup(*x) for x in GRUP)+'      </div>\n'
if '<div class="sectors">' in s:
    a=s.index('      <div class="sectors">');b=s.index('      </div>\n    </div>\n  </section>',a)+len('      </div>\n')
else:
    a=s.index('      <div class="mdiz">');b=s.index('\n      </div>\n',a)+len('\n      </div>\n')
s=s[:a]+yeni+s[b:]
s=re.sub(r'(data-i18n="sek_s">)[^<]*',lambda m:m.group(1)+e(TR['sek_s']),s)
open(R+'araclar/ana/kaynak.html','w',encoding='utf-8',newline='').write(s)
print('tamam',len(s))
