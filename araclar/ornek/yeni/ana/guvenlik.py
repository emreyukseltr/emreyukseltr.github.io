#!/usr/bin/env python3
"""Ana sayfa: müşterilerin altındaki 'Referanslarımız' ve hizmetlerin altındaki 'Siber güvenlik testi yaptıklarımız' bölümleri, 20 dildeki metinleriyle. python3 araclar/ornek/yeni/ana/guvenlik.py
Yalnız sahibi onay veren siteler girer; bulunan açıklar hiçbir yerde anlatılmaz. Görseller: media/musteri/<ad>-d.webp (1200x750), <ad>-m.webp (520x1126)."""
import json, re
R = '/home/user/emreyukseltr.github.io/'
K = ['gv_h', 'gv_s', 'gv_l', 'gv_1', 'gv_2']  # başlık, açıklama, bağlantı, kart metinleri
S = [('capella', 'Cafe Capella', 'cafecapella.com'), ('vdk', 'VDK Adisyon', 'vdkadisyon.com')]
T = {
'tr': ['Siber güvenlik testi yaptıklarımız.', 'Bu iki siteye siber güvenlik testi yaptık. Bulguları yalnız sitenin sahibiyle paylaşırız.', 'Sizin sitenizi de test edelim', 'Online menüsü, paket siparişi ve masa ayırtması olan kafe sitesi.', 'Restoran, kafe ve marketlerin kullandığı bulut adisyon ve kasa sistemi.'],
'en': ['Security-tested by us.', 'We ran a security test on these two sites. We share the findings only with the site’s owner.', 'Have your site tested too', 'A café site with an online menu, takeaway orders and table booking.', 'A cloud billing and till system for restaurants, cafés and shops.'],
'de': ['Von uns auf Sicherheit getestet.', 'Diese beiden Websites haben wir einem Sicherheitstest unterzogen. Die Ergebnisse erfährt nur der Betreiber.', 'Auch Ihre Website testen lassen', 'Café-Website mit Online-Speisekarte, Bestellung zum Mitnehmen und Tischreservierung.', 'Cloud-Kassensystem für Restaurants, Cafés und Läden.'],
'nl': ['Door ons op beveiliging getest.', 'We hebben deze twee sites aan een beveiligingstest onderworpen. De bevindingen delen we alleen met de eigenaar.', 'Laat ook uw site testen', 'Cafésite met online menu, afhaalbestellingen en tafelreservering.', 'Kassasysteem in de cloud voor restaurants, cafés en winkels.'],
'fr': ['Sécurité testée par nos soins.', 'Nous avons testé la sécurité de ces deux sites. Les résultats ne sont communiqués qu’à leur propriétaire.', 'Faire tester votre site aussi', 'Site de café avec menu en ligne, commandes à emporter et réservation de table.', 'Système de caisse en ligne pour restaurants, cafés et commerces.'],
'it': ['Sicurezza testata da noi.', 'Abbiamo eseguito un test di sicurezza su questi due siti. I risultati li condividiamo solo con il proprietario.', 'Faccia testare anche il suo sito', 'Sito di una caffetteria con menù online, ordini da asporto e prenotazione del tavolo.', 'Sistema di cassa in cloud per ristoranti, caffè e negozi.'],
'es': ['Seguridad probada por nosotros.', 'Hicimos una prueba de seguridad a estos dos sitios. Los resultados solo los compartimos con su propietario.', 'Pruebe también su sitio', 'Sitio de una cafetería con menú en línea, pedidos para llevar y reserva de mesa.', 'Sistema de caja en la nube para restaurantes, cafeterías y tiendas.'],
'pt': ['Segurança testada por nós.', 'Fizemos um teste de segurança a estes dois sites. Só partilhamos os resultados com o proprietário.', 'Teste também o seu site', 'Site de um café com menu online, pedidos para levar e reserva de mesa.', 'Sistema de caixa na nuvem para restaurantes, cafés e lojas.'],
'sv': ['Säkerhetstestade av oss.', 'Vi har säkerhetstestat de här två sajterna. Resultaten delar vi bara med ägaren.', 'Låt oss testa er sajt också', 'Kafésajt med meny online, avhämtning och bordsbokning.', 'Molnbaserat kassasystem för restauranger, kaféer och butiker.'],
'pl': ['Bezpieczeństwo sprawdzone przez nas.', 'Przeprowadziliśmy test bezpieczeństwa tych dwóch stron. Wyniki przekazujemy tylko właścicielowi.', 'Sprawdźmy też Państwa stronę', 'Strona kawiarni z menu online, zamówieniami na wynos i rezerwacją stolika.', 'System kasowy w chmurze dla restauracji, kawiarni i sklepów.'],
'ro': ['Securitate testată de noi.', 'Am făcut un test de securitate pentru aceste două site-uri. Rezultatele le comunicăm doar proprietarului.', 'Testați și site-ul dumneavoastră', 'Site de cafenea cu meniu online, comenzi la pachet și rezervare de masă.', 'Sistem de casă în cloud pentru restaurante, cafenele și magazine.'],
'bg': ['Проверена от нас сигурност.', 'Направихме тест за сигурност на тези два сайта. Резултатите споделяме само със собственика.', 'Нека тестваме и вашия сайт', 'Сайт на кафене с онлайн меню, поръчки за вкъщи и резервация на маса.', 'Облачна касова система за ресторанти, кафенета и магазини.'],
'el': ['Ασφάλεια ελεγμένη από εμάς.', 'Κάναμε έλεγχο ασφάλειας σε αυτές τις δύο ιστοσελίδες. Τα ευρήματα τα μοιραζόμαστε μόνο με τον ιδιοκτήτη.', 'Ελέγξτε και τη δική σας σελίδα', 'Ιστοσελίδα καφετέριας με ηλεκτρονικό μενού, παραγγελίες σε πακέτο και κράτηση τραπεζιού.', 'Σύστημα ταμείου στο cloud για εστιατόρια, καφετέριες και καταστήματα.'],
'ru': ['Безопасность проверена нами.', 'Мы провели проверку безопасности этих двух сайтов. Результаты сообщаем только владельцу.', 'Проверить и ваш сайт', 'Сайт кафе с онлайн-меню, заказом навынос и бронированием столика.', 'Облачная кассовая система для ресторанов, кафе и магазинов.'],
'uk': ['Безпеку перевірено нами.', 'Ми провели перевірку безпеки цих двох сайтів. Результати повідомляємо лише власнику.', 'Перевірити і ваш сайт', 'Сайт кав’ярні з онлайн-меню, замовленням із собою та бронюванням столика.', 'Хмарна касова система для ресторанів, кав’ярень і магазинів.'],
'az': ['Təhlükəsizliyini yoxladıqlarımız.', 'Bu iki saytda təhlükəsizlik testi aparmışıq. Nəticələri yalnız saytın sahibi ilə bölüşürük.', 'Sizin saytınızı da yoxlayaq', 'Onlayn menyusu, paket sifarişi və masa rezervi olan kafe saytı.', 'Restoran, kafe və marketlər üçün bulud əsaslı kassa sistemi.'],
'ar': ['مواقع اختبرنا أمانها.', 'أجرينا اختبار أمان لهذين الموقعين، ولا نشارك النتائج إلا مع صاحب الموقع.', 'لنختبر موقعكم أيضًا', 'موقع مقهى بقائمة إلكترونية وطلبات خارجية وحجز طاولات.', 'نظام فواتير وصندوق سحابي للمطاعم والمقاهي والمتاجر.'],
'fa': ['سایت‌هایی که امنیتشان را آزمودیم.', 'روی این دو سایت آزمون امنیت انجام دادیم. یافته‌ها را فقط با صاحب سایت در میان می‌گذاریم.', 'سایت شما را هم بیازماییم', 'سایت یک کافه با منوی آنلاین، سفارش بیرون‌بر و رزرو میز.', 'سیستم ابری صورت‌حساب و صندوق برای رستوران‌ها، کافه‌ها و فروشگاه‌ها.'],
'zh': ['我们做过安全测试的网站。', '我们对这两个网站进行了安全测试，结果只告知网站所有者。', '也为您的网站做测试', '咖啡馆网站，提供在线菜单、外带点单和订座。', '面向餐厅、咖啡馆和商店的云端点单收银系统。'],
'ja': ['セキュリティ診断の実績。', 'この2つのサイトのセキュリティ診断を行いました。結果はサイトの所有者にのみお伝えします。', '貴社のサイトも診断する', 'オンラインメニュー、テイクアウト注文、席の予約ができるカフェのサイト。', '飲食店や小売店向けのクラウド型会計・レジシステム。'],
}
assert len(T) == 20 and all(len(v) == len(K) for v in T.values())
# Referanslarımız: menüdeki ad, başlık, açıklama (kartlarda işletme metni gv_1/gv_2, yapılan iş hz_6t)
KR = ['rf_k', 'rf_h', 'rf_s']
RF = {
'tr': ['Referanslarımız', 'Referanslarımız.', 'Birlikte çalıştığımız, adını kendi izniyle yazdığımız işletmeler.'],
'en': ['References', 'Our references.', 'Businesses we have worked with, named here with their permission.'],
'de': ['Referenzen', 'Unsere Referenzen.', 'Betriebe, mit denen wir gearbeitet haben, hier mit deren Einverständnis genannt.'],
'nl': ['Referenties', 'Onze referenties.', 'Bedrijven waarmee we hebben gewerkt, hier met hun toestemming genoemd.'],
'fr': ['Références', 'Nos références.', 'Des entreprises avec lesquelles nous avons travaillé, citées avec leur accord.'],
'it': ['Referenze', 'Le nostre referenze.', 'Attività con cui abbiamo lavorato, citate con il loro consenso.'],
'es': ['Referencias', 'Nuestras referencias.', 'Negocios con los que hemos trabajado, citados con su permiso.'],
'pt': ['Referências', 'As nossas referências.', 'Negócios com quem trabalhámos, aqui citados com a sua autorização.'],
'sv': ['Referenser', 'Våra referenser.', 'Företag vi har arbetat med, nämnda här med deras tillstånd.'],
'pl': ['Referencje', 'Nasze referencje.', 'Firmy, z którymi pracowaliśmy, wymienione za ich zgodą.'],
'ro': ['Referințe', 'Referințele noastre.', 'Afaceri cu care am lucrat, menționate cu acordul lor.'],
'bg': ['Референции', 'Нашите референции.', 'Фирми, с които сме работили, посочени с тяхно съгласие.'],
'el': ['Συστάσεις', 'Οι συστάσεις μας.', 'Επιχειρήσεις με τις οποίες συνεργαστήκαμε, με τη συγκατάθεσή τους.'],
'ru': ['Нам доверяют', 'Нам доверяют.', 'Компании, с которыми мы работали; названы с их согласия.'],
'uk': ['Нам довіряють', 'Нам довіряють.', 'Компанії, з якими ми працювали; названі за їхньою згодою.'],
'az': ['Referanslarımız', 'Referanslarımız.', 'Birlikdə işlədiyimiz və adını öz icazəsi ilə yazdığımız müəssisələr.'],
'ar': ['وثقوا بنا', 'وثقوا بنا.', 'أعمال تعاونّا معها، نذكرها هنا بإذنها.'],
'fa': ['به ما اعتماد کردند', 'به ما اعتماد کردند.', 'کسب‌وکارهایی که با آن‌ها کار کرده‌ایم و نامشان را با اجازهٔ خودشان آورده‌ایم.'],
'zh': ['合作参考', '我们的合作参考。', '与我们合作过的商家，经其同意列出。'],
'ja': ['取引先', '主な取引先。', 'ご一緒した事業者です。許可をいただいて掲載しています。'],
}
assert set(RF) == set(T)
IS = {'tr': 'Siber güvenlik testi (pentest)'}
t = T['tr']
kart = ''.join(f'''        <article class="lcard {a}">
          <div class="lvis" aria-hidden="true"><img class="ld" src="media/musteri/{a}-d.webp" alt="" width="1200" height="750" loading="lazy" decoding="async"><img class="lm" src="media/musteri/{a}-m.webp" alt="" width="520" height="1126" loading="lazy" decoding="async"></div>
          <div class="ltxt">
            <h3>{n}</h3>
            <a class="lgo" href="https://{u}" target="_blank" rel="noopener">{u} <span aria-hidden="true">↗</span></a>
            <p data-i18n="gv_{i}">{t[2 + i]}</p>
          </div>
        </article>
''' for i, (a, n, u) in enumerate(S, 1))
BOLUM = f'''  <!-- ey-guvenlik: araclar/ornek/yeni/ana/guvenlik.py -->
  <section class="block" id="guvenlik" aria-labelledby="guvenlik-baslik">
    <div class="wrap">
      <h2 id="guvenlik-baslik" data-i18n="gv_h">{t[0]}</h2>
      <p class="sub"><span data-i18n="gv_s">{t[1]}</span> <a class="pak-l" href="/siber-guvenlik-testi" data-hz="8" data-i18n="gv_l">{t[2]}</a></p>
      <div class="live">
{kart}      </div>
    </div>
  </section>
  <!-- /ey-guvenlik -->
'''
ref = ''.join(f'''        <article class="ref r-{a}">
          <div class="rtxt">
            <h3>{n}</h3>
            <p data-i18n="gv_{i}">{t[2 + i]}</p>
            <p class="ris" data-i18n="hz_6t">{IS['tr']}</p>
            <a href="https://{u}" target="_blank" rel="noopener">{u} <span aria-hidden="true">↗</span></a>
          </div>
          <div class="rtel" aria-hidden="true"><img class="lm" src="media/musteri/{a}-m.webp" alt="" width="520" height="1126" loading="lazy" decoding="async"></div>
        </article>
''' for i, (a, n, u) in enumerate(S, 1))
r = RF['tr']
REFERANS = f'''  <!-- ey-referans: araclar/ornek/yeni/ana/guvenlik.py -->
  <section class="block" id="referanslar" aria-labelledby="referans-baslik">
    <div class="wrap">
      <h2 id="referans-baslik" data-i18n="rf_h">{r[1]}</h2>
      <p class="sub" data-i18n="rf_s">{r[2]}</p>
      <div class="refs">
{ref}      </div>
    </div>
  </section>
  <!-- /ey-referans -->
'''
CSS = '''  /* ey-guvenlik */
  .capella .lvis { background: #D9A583; } .vdk .lvis { background: #B9A987; }
  @media (min-width: 861px) and (max-width: 1080px) { .site-head nav ul { gap: .85rem; } .site-head nav a { font-size: .92rem; } .site-head .wrap { gap: .7rem; } }
  @media (min-width: 861px) and (max-width: 980px) { .site-head nav ul { gap: .62rem; } .site-head nav a { font-size: .85rem; } .site-head nav .btn.head { padding-inline: .9rem; } .site-head .logo .st { display: none; } }
  .refs { display: grid; gap: 1.2rem; }
  .ref { position: relative; display: grid; grid-template-columns: minmax(0, 1fr) 40%; gap: 1.1rem; min-height: 19rem; padding: 1.5rem 1.3rem 0 1.4rem; border-radius: 14px; overflow: hidden; color: #fff; }
  .r-capella { background: #4A1B0C; } .r-vdk { background: #1B1A15; }
  .rtxt { display: flex; flex-direction: column; padding-bottom: 1.4rem; min-width: 0; }
  .rtxt h3 { font-family: var(--display); font-weight: 600; font-size: clamp(1.55rem, 3.2vw, 2.5rem); line-height: 1.1; letter-spacing: -.025em; margin: 0 0 .6rem; color: #fff; }
  .rtxt p { margin: 0; color: rgba(255, 255, 255, .84); overflow-wrap: break-word; }
  .rtxt .ris { margin-top: auto; padding-top: 1.1rem; color: #fff; font-weight: 600; }
  .rtxt a { display: inline-flex; align-items: center; gap: .3em; min-height: 44px; margin-bottom: -.5rem; color: #fff; font-weight: 600; text-decoration: underline; text-underline-offset: .25em; text-decoration-thickness: 1px; overflow-wrap: anywhere; }
  .rtxt a::after { content: ""; position: absolute; inset: 0; z-index: 1; }
  .rtxt a:hover { text-decoration-thickness: 2px; }
  .rtel { position: relative; }
  .rtel .lm { position: absolute; top: 0; inset-inline-end: 0; width: 100%; max-width: 250px; height: auto; border: 5px solid #000; border-radius: 24px; background: #000 0 0 / 100% 100% no-repeat; box-shadow: 0 0 0 1px rgba(255, 255, 255, .22), 0 24px 50px -10px rgba(0, 0, 0, .6); transition: transform .5s cubic-bezier(.2, .7, .2, 1); }
  @media (hover: hover) { .ref:hover .lm { transform: translateY(-14px); } }
  @media (prefers-reduced-motion: reduce) { .rtel .lm { transition: none; } }
  @media (min-width: 961px) { .refs { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(1.4rem, 2.4vw, 2.2rem); } .ref { height: clamp(270px, calc(100svh / var(--zb, 1) - 380px), 500px); min-height: 0; padding: clamp(1.4rem, 4svh, 2.6rem) clamp(1.4rem, 2.6vw, 2.6rem) 0; } .rtxt { padding-bottom: clamp(1.2rem, 3.4svh, 2.2rem); } .rtxt p { font-size: 1.05rem; } }
  @media (max-width: 960px) { #musteriler, #referanslar { padding-bottom: 0; } }
  @media (min-width: 961px) {
    #guvenlik .lcard { container-type: inline-size; display: flex; gap: clamp(.9rem, 2.4svh, 1.6rem); align-items: stretch; }
    #guvenlik .lvis { aspect-ratio: auto; height: clamp(230px, calc(100svh / var(--zb, 1) - 455px), 380px); height: clamp(230px, calc(100svh / var(--zb, 1) - 455px), 57cqw); padding: clamp(1.4rem, 4svh, 2.6rem) 11% 0 6%; }
    #guvenlik .lvis .lm { bottom: auto; top: clamp(1.9rem, 7svh, 4.4rem); }
    #guvenlik .ltxt { grid-template-columns: minmax(0, 1fr) auto; gap: .3rem 1.2rem; }
    #guvenlik .ltxt .lgo { order: 0; margin: 0; }
    #guvenlik .ltxt p { font-size: 1.05rem; max-width: none; text-wrap: pretty; }
  }
  @media (min-width: 961px) and (max-height: 700px) { #musteriler .live { row-gap: .9rem; } #musteriler .lvis { aspect-ratio: 1.85; } #musteriler .sub { margin-bottom: .9rem; } #musteriler .ltxt p { font-size: .88rem; } }
  /* /ey-guvenlik */
'''
p = R+'araclar/ana/kaynak.html'; s = open(p, encoding='utf-8').read()
s = re.sub(r'\n?  <!-- ey-(guvenlik|referans): .*?<!-- /ey-\1 -->\n', '', s, flags=re.S)
s = re.sub(r'  /\* ey-guvenlik \*/.*?/\* /ey-guvenlik \*/\n', '', s, flags=re.S)
s = re.sub(r'      <p class="mu-g">.*?</p>\n', '', s); s = re.sub(r'  \.mu-g[ a]*\{.*?\}\n', '', s); assert 'mu-g' not in s
for q, b in (('musteriler', REFERANS), ('hizmetler', BOLUM)):
    i = s.index('id="%s"' % q); j = s.index('  </section>\n', i) + len('  </section>\n'); s = s[:j] + '\n' + b + s[j:]
# stil, sayfa düzeni kurallarından sonra gelsin
k = s.index('</style>', s.index('Türkçe dışındaki dillerde başlık iki satıra')); s = s[:k] + CSS.lstrip() .join(['  ', '']) + s[k:]
v = int(s.split("window.eyDV='")[1].split("'")[0]); s = s.replace("window.eyDV='%d'" % v, "window.eyDV='%d'" % (v + 1)); open(p, 'w', encoding='utf-8').write(s)
for l, m in T.items():
    p = R + 'media/dil/%s.js' % l; s = open(p, encoding='utf-8').read(); i = s.index('.' + l + '=') + len(l) + 2
    d = json.loads(s[i:].rstrip().rstrip(';')); [d['n'].pop(x, 0) for x in ('mu_g', 'mu_v')]; d['n'].pop('gv_k', 0); d['n'].update(dict(zip(K, m))); d['n'].update(dict(zip(KR, RF[l])))
    open(p, 'w', encoding='utf-8').write(s[:i] + json.dumps(d, ensure_ascii=False, indent=1) + ';\n')
print('tamam, eyDV', v + 1)
import subprocess, sys; subprocess.run([sys.executable, R + 'araclar/gorsel/musteri.py'], check=True)
