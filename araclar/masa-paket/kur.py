#!/usr/bin/env python3
"""masa.html örneğinden, bir kafenin kendi alan adına yüklenecek bağımsız klasörü ve zip'i üretir.
Kullanım: python3 araclar/masa-paket/kur.py <boş çıktı klasörü>
Demo parçaları (geri bağlantısı, noindex, service worker, "örnek çalışmadır") çıkar; ad, numara, adres ve fiyatlar ayar.js'ten okunur."""
import json, os, re, shutil, sys

K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = os.path.join(os.path.abspath(sys.argv[1]), 'kose-kahve-menu')
if os.path.exists(C):
    sys.exit('Çıktı klasörü dolu, boş bir klasör verin: ' + C)
s = open(K + '/masa.html', encoding='utf-8').read()


def r(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a))
    s = s.replace(a, b)


def x(p, b=''):
    global s
    s, n = re.subn(p, lambda m: b, s, count=1, flags=re.S)
    assert n == 1, p


# demo parçaları
x(r"  /\* Service worker:.*?\n.*?\n")
x(r'<meta name="robots"[^>]*>\n')
x(r'<!-- ey-og:.*?<!-- /ey-og -->\n', '<meta property="og:type" content="website"><meta property="og:title" content="Köşe Kahve menü"><meta property="og:description" content="Taburenizi seçin, dokunduğunuz ürün önünüze gelsin.">\n')
x(r"if\(location\.protocol!='file:'.*?location\.hash\);")
x(r'<a class="demo-back".*?</a>\n')
x(r'<script>\n/\* Sayfa sonunda altbilgi.*?</script>\n')
x(r'<!-- ey-geri:.*?</script>\n')
x(r"\$\('\.demo-back'\)\.textContent=t\('geri'\);")
x(r"\.demo-back\{position:fixed.*?(?=\n)")
r('<span data-i="orn">Örnek çalışmadır; ürünler ve fiyatlar temsilidir.</span>', '')
r('<a href="/">EY Studios</a>', '<a href="https://eystudios.com.tr" target="_blank" rel="noopener">EY Studios</a>')
r('<section class="qrt"', '<section class="qrt" hidden')
# göreli yollar
r('/media/dil/ornek/masa.js?v=', 'dil.js?v=')
s = s.replace('/media/masa/', 'resim/').replace('/media/fonts/d/', 'yazi/')
# ayarlar
r('</head>', '<script src="ayar.js"></script>\n</head>')
r('var Q=new URLSearchParams(location.search),BIZ=', """var AY_=window.AYAR||{},Q=new URLSearchParams(location.search),YON=Q.has('yonetim');
/* işletme bilgisi yalnız ayar.js'ten gelir; bağlantıyla değiştirilemez */
[['m','ad'],['c','adres'],['w','whatsapp'],['ig','instagram']].forEach(function(p){Q.delete(p[0]);if(AY_[p[1]])Q.set(p[0],AY_[p[1]])});
if(YON)$('.qrt').hidden=false;
var BIZ=""")
r("location.origin+location.pathname.replace(/\\.html$/,''):'https://eystudios.com.tr/masa'", "location.origin+location.pathname.replace(/index\\.html$/,''):(AY_.site||'https://ornek.com/')")
x(r"\['m','c','w','ig'\]\.forEach\(function\(k\)\{if\(Q\.get\(k\)\)p\.set\(k,Q\.get\(k\)\)\}\);")
r("U={};UL.forEach(function(u){U[u.i]=u});", """U={};UL.forEach(function(u){U[u.i]=u});
/* ayar.js: fiyat, ad, menüden çıkarma */
Object.keys(AY_.urunler||{}).forEach(function(k){var a=AY_.urunler[k],e=$('.kr[data-u="'+k+'"]');if(!U[k]||!e)return;if(a.var===false){e.remove();delete U[k];return}if(a.fiyat>=0){U[k].f=+a.fiyat;$('.fy',e).textContent=tl(a.fiyat)}if(a.ad)TR['n_'+k]=a.ad});
$$('.bl').forEach(function(b){if(!$('.kr',b)){var l=$('#sek a[href="#'+b.id+'"]');if(l)l.remove();b.remove()}});""")
kalan = [l[:120] for l in s.split('\n') if re.search(r'["\'(]/media|demo-back|sw\.js|noindex', l)]
assert not kalan, kalan

os.makedirs(C + '/yazi')
shutil.copytree(K + '/media/masa', C + '/resim')
for f in sorted(set(re.findall(r'yazi/([\w.-]+)', s))):
    shutil.copy(K + '/media/fonts/d/' + f, C + '/yazi/')
shutil.copy(K + '/media/dil/ornek/masa.js', C + '/dil.js')
U = json.loads(re.search(r'var UL=(\{.*?\})\.u,', s, re.S).group(1))['u']
ad = dict(re.findall(r'data-b="(\w+)"><b data-i="n_\w+">([^<]+)</b>', s))
B = ['Sıcak içecekler', 'Soğuk içecekler', 'Tatlılar', 'Yiyecekler']
L, o = [], -1
for u in U:
    if u['b'] != o:
        o = u['b']
        L.append('    // ' + B[o])
    L.append("    %-12s { ad: %-24s fiyat: %3d, var: true }," % (u['i'] + ':', "'" + ad[u['i']] + "',", u['f']))
open(C + '/ayar.js', 'w', encoding='utf-8').write("""/* KAFE AYARLARI: yalnız bu dosyayı değiştirmeniz yeterli. Tırnakları ve virgülleri silmeyin. */
window.AYAR = {
  ad:        'Köşe Kahve',                              // kafenin adı
  adres:     'Zafer Mah. Köşe Sk. No: 1, Efeler / Aydın',
  whatsapp:  '905306284284',                            // siparişlerin düşeceği numara: 90 ile başlar, boşluk yok
  instagram: '',                                        // kullanıcı adı, @ olmadan (boş kalabilir)
  site:      '',                                        // menünün adresi, örn. 'https://kafeniz.com/menu/'

  // fiyat: TL. var: false yapılan ürün menüden kalkar
  urunler: {
""" + '\n'.join(L) + """
  }
};
""")
open(C + '/OKUBENI.txt', 'w', encoding='utf-8').write("""KÖŞE KAHVE MASA MENÜSÜ: KURULUM

1) ayar.js dosyasını açın (Not Defteri yeter). Kafenin adını, adresini, WhatsApp numarasını ve fiyatları yazın.
   DİKKAT: whatsapp satırındaki numara değişmezse siparişler oraya düşer.
2) Klasörün İÇİNDEKİ her şeyi hosting'de sitenin klasörüne yükleyin (örn. public_html/menu).
   Menünüz kafeniz.com/menu/ adresinde açılır. Veritabanı, PHP ya da kurulum gerekmez. SSL (https) açık olsun.
3) Masa kartları: kafeniz.com/menu/?yonetim adresini açın, en altta "Masa kartını açın" düğmesi görünür.
   Masa numarasını seçip kartı yazdırın ya da resim olarak indirin. Müşteriler bu bölümü görmez.
4) Bir masayı deneyin: kafeniz.com/menu/?masa=5  Gönderilen siparişte "Masa 5" yazar.

DOSYALAR
index.html   sayfanın kendisi (görünüm ve kod)
ayar.js      kafenin bilgileri ve fiyatlar
dil.js       İngilizce, Almanca, Hollandaca, Fransızca, İtalyanca, İspanyolca metinler
resim/       ürün ve masa görselleri
yazi/        yazı tipi (Commissioner, SIL Open Font License)

BİLMENİZ GEREKENLER
- Fiyat değişince yalnız ayar.js'i yeniden yükleyin.
- Kalori, içindekiler ve alerjen bilgileri örnektir. Yayına almadan önce kendi reçetenize göre index.html içinde düzeltin.
- Menüye yeni ürün eklemek için ürünün görseli de gerekir.
""")
open(C + '/index.html', 'w', encoding='utf-8').write(s)
shutil.make_archive(C, 'zip', os.path.dirname(C), 'kose-kahve-menu')
print(C + '.zip', os.path.getsize(C + '.zip') // 1024, 'KB')
