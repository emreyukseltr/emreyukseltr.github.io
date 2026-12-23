"""Bütün örnekler tek yerde: /ornekler sayfası buradan üretilir. Eski 41 örneğin adı ve açıklaması ana sayfanın dil dosyalarından gelir."""
import json,re,sys,os,ast
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..')+'/'
def _dil(l):
    s=open(R+f'media/dil/{l}.js',encoding='utf-8').read();return json.loads(s[s.index('.'+l+'=')+len(l)+2:].rstrip().rstrip(';'))['n']
GRUP=[('saglik','Sağlık','Health'),('yeme','Yeme içme','Food and drink'),('guzellik','Güzellik','Beauty'),('magaza','Mağaza','Shops'),('hizmet','Hizmet','Services'),('ofis','Hukuk ve ofis','Law and office'),('turizm','Turizm','Tourism'),('yapi','Yapı ve emlak','Building and property')]
# yeni örnekler: sayfa: (küme, işletme adı, Türkçe ad, English, Türkçe açıklama, English, arama sözleri)
YENI={
'burger':('yeme','Üst Üste Burger','Burgerci · QR menü','Burger bar · QR menu','Malzeme araya girer, burger üst üste oturur. Masadan sipariş, hesabı bölüşme.','Layers slide in and the burger settles. Order from the table and split the bill.','hamburger fast food büfe restoran köfteci sandviç'),
'mobilya':('magaza','Kavak Mobilya','Mobilyacı','Furniture maker','Kumaşı seçince odadaki koltuk o renge döner; kapıdan geçer mi hesaplar.','Pick a fabric and the sofa in the room takes its colour; checks if it fits the door.','koltuk kanepe mobilya döşeme marangoz yatak ev tekstili dekorasyon mağazası'),
'cocuk-doktoru':('saglik','Dr. Ece Yalın','Çocuk doktoru','Children\'s doctor','Altın balonu çocuğun boyuna çekin, yaşıtlarına göre yerini görün. Büyüme eğrisi ve kontrol takvimi.','Pull a golden balloon to the child\'s height and see it among peers. Growth chart and check-up dates.','çocuk doktoru pediatri pediatrist bebek muayenehane aşı büyüme'),
'tabak':('saglik','Dyt. Elif Soykan','Diyetisyen','Dietitian','Tabağı parmağınızla bölün, enerji ve protein değişsin. Bölünen tabağın alışveriş listesi kendiliğinden çıkar.','Divide the plate with your finger and watch energy and protein change. The shopping list writes itself.','diyetisyen beslenme uzmanı zayıflama tabak kalori'),
'is-hukuku':('ofis','Toprak Hukuk Bürosu','İş hukuku avukatı','Employment lawyer','Çalıştığınız her yıl fabrikada bir kiriş aydınlanır. Kıdem, ihbar, izin ve son başvuru günü.','Each year you worked lights a beam in the factory. Severance, notice, leave and the last filing day.','avukat işçi kıdem tazminatı ihbar işe iade hukuk bürosu arabulucu tazminat'),
}
ES={'avukat':'hukuk bürosu arabulucu noter','doktor':'muayenehane klinik hekim dahiliye tıp merkezi','inci':'dişçi ortodonti implant ağız ve diş','diyetisyen':'beslenme uzmanı zayıflama','psikolog':'terapist danışmanlık pedagog aile danışmanı','mimar':'iç mimar mühendis proje ofisi','ocakbasi':'lokanta kebapçı ızgara meyhane restoran','pastane':'fırın pasta tatlıcı butik pasta','pide':'lahmacun pideci paket servis','masa':'kafe karekod menü çay bahçesi qr','kuafor':'saç salonu bayan kuaförü','berber':'erkek kuaförü sakal tıraş','tirnak':'nail art protez tırnak manikür','kuyumcu':'altın alyans yüzük pırlanta','galeri':'araba ikinci el otomobil galerisi','optik':'gözlük lens gözlükçü','cicekci':'buket çiçek peyzaj','taki':'bijuteri butik aksesuar giyim','oto':'araç yıkama seramik kaplama detailing','taksi':'transfer havalimanı durak','davet':'düğün nişan organizasyon kına salon','kargo':'kurye nakliye lojistik','hafriyat':'kazı iş makinesi kepçe kamyon','emlak':'gayrimenkul satılık kiralık konut ev','tadilat':'boya inşaat dekorasyon mutfak banyo usta','kartvizit':'nfc dijital kart rehber','guzellik':'cilt bakımı lazer epilasyon spa','otel':'pansiyon apart konaklama butik otel','veteriner':'hayvan kliniği kedi köpek pet','fotografci':'düğün çekimi stüdyo video','kafe':'kahve kahveci kavurma','kurs':'etüt dershane okul özel ders eğitim','otoservis':'tamirci araç bakım lastik sanayi','cekici':'yol yardım kurtarıcı','peyzaj':'bahçe bahçıvan çim sulama','nakliyat':'evden eve taşıma asansörlü','tekne':'yat mavi yolculuk balık turu gulet','spor':'yoga pilates fitness spor salonu','temizlik':'ev ofis temizliği halı yıkama','incir':'yöresel gıda zeytinyağı bal kuruyemiş çiftlik','kiralama':'rent a car araba kiralama'}
ONDE='kuyumcu burger inci mobilya tabak is-hukuku emlak cocuk-doktoru avukat otel kurs kuafor ocakbasi galeri masa optik guzellik psikolog kafe'.split()
def oku():
    """[dict(p=sayfa, h=adres, k=küme, a=işletme, t=ad, te, d=açıklama, de, s=arama, g=bilgisayar resmi, m=telefon resmi)]"""
    u=open(R+'araclar/ornek/yeni/ana/uygula.py',encoding='utf-8').read();i=u.index('\nD={')+3;D=ast.literal_eval(u[i:u.index('\n}\n',i)+2]);tr,en=_dil('tr'),_dil('en')
    kt=open(R+'araclar/ornek/yeni/kartlar.py',encoding='utf-8').read();H=ast.literal_eval(re.search(r'^HERO=(\[.*?\])',kt,re.M|re.S)[1]);AD=ast.literal_eval(re.search(r'^AD=(\{.*?\})',kt,re.M)[1]);L=[]
    for k,(h,r,g,ad,_,_) in D.items():
        p=h[1:].split('?')[0]
        if p in YENI:continue
        L.append(dict(p=p,h=h,k=g,a=ad,t=tr['dl_'+k],te=en['dl_'+k],d=tr['dd_'+k],de=en['dd_'+k],s=ES.get(k,''),g=f'media/vitrin/d-{AD.get(p,p)}',m=f'media/ornekler/{p}-m',x=k))
    for p,(g,ad,t,te,d,de,s) in YENI.items():L.append(dict(p=p,h='/'+p,k=g,a=ad,t=t,te=te,d=d,de=de,s=s,g=f'media/vitrin/d-{p}',m=f'media/ornekler/{p}-m',x=p))
    o={k:i for i,k in enumerate(ONDE)};L.sort(key=lambda x:o.get(x['x'],99));return L
if __name__=='__main__':
    L=oku();print(len(L),[x['p'] for x in L if not os.path.exists(R+x['g']+'-s.webp') or not os.path.exists(R+x['m']+'.webp')])
