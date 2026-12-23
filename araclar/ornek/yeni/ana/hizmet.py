# Hizmetler bölümü (20 dil) + paketlerdeki fiyat hesaplama bağlantısı. (python3 hizmet.py) Tekrar çalıştırılabilir.
import json, re
K = ['hz', 'hz_h', 'hz_s', 'hz_w'] + ['hz_%d%s' % (i, x) for i in range(1, 7) for x in 'td'] + ['pak_l']
T = {
'tr': ['Hizmetler', 'Web sitesinin yanında yaptığımız işler.', 'Her biri tek başına da alınabilir. Fiyatı, durumunuza baktıktan sonra yazılı veririz.', 'Sorularınızı doğrudan işi yapan ekip yanıtlar.',
 'QR menü', 'Misafir masadaki karekodu okutur, menü telefonunda açılır. Fiyatları kendiniz değiştirirsiniz.',
 'Google İşletme Profili', 'Haritada doğru adres, saat ve fotoğraflarla görünmeniz için profilinizi açar ve düzenleriz.',
 'Google’da görünürlük (SEO)', 'Sitenizin Google’da okunmasını engelleyen sorunları bulur, sayfaları aranan konulara göre düzenleriz.',
 'Yıllık bakım', 'Yedek, güncelleme, hız kontrolü ve küçük değişiklikler. İsteğe bağlıdır.',
 'Arıza giderme', 'Açılmayan, yavaşlayan ya da formu çalışmayan sitenin sorununu bulur, gideririz.', 'İsterseniz ihtiyacınızı işaretleyip fiyatı kendiniz hesaplayın.'],
'en': ['Services', 'What we do besides websites.', 'You can order any of these on its own. We look at your case first, then give you the price in writing.', 'The people who do the work answer your questions.',
 'QR menu', 'Guests scan the code on the table and the menu opens on their phone. You change the prices yourself.',
 'Google Business Profile', 'We set up and tidy your profile so you appear on the map with the right address, hours and photos.',
 'Visibility on Google (SEO)', 'We find what keeps Google from reading your site and arrange the pages around what people search for.',
 'Yearly maintenance', 'Backups, updates, speed checks and small changes. Optional.',
 'Repairs', 'If your site is down, slow or its form has stopped working, we find the cause and fix it.', 'If you like, tick what you need and work out the price yourself.'],
'de': ['Leistungen', 'Was wir neben Websites machen.', 'Jede Leistung ist auch einzeln erhältlich. Wir sehen uns Ihren Fall an und nennen den Preis dann schriftlich.', 'Ihre Fragen beantwortet direkt das Team, das die Arbeit macht.',
 'QR-Speisekarte', 'Gäste scannen den Code am Tisch, die Karte öffnet sich auf dem Handy. Die Preise ändern Sie selbst.',
 'Google-Unternehmensprofil', 'Wir richten Ihr Profil ein, damit Adresse, Zeiten und Fotos auf der Karte stimmen.',
 'Sichtbarkeit bei Google (SEO)', 'Wir finden, was Google am Lesen Ihrer Website hindert, und richten die Seiten nach echten Suchanfragen aus.',
 'Jährliche Wartung', 'Sicherungen, Updates, Tempoprüfung und kleine Änderungen. Freiwillig.',
 'Fehlerbehebung', 'Ihre Website lädt nicht, ist langsam oder das Formular streikt? Wir finden die Ursache und beheben sie.', 'Wenn Sie möchten, wählen Sie Ihren Bedarf aus und berechnen den Preis selbst.'],
'nl': ['Diensten', 'Wat we naast websites doen.', 'Elke dienst is ook los te bestellen. We bekijken eerst uw situatie en geven de prijs daarna schriftelijk.', 'Uw vragen worden beantwoord door het team dat het werk doet.',
 'QR-menu', 'Gasten scannen de code op tafel en het menu opent op hun telefoon. De prijzen past u zelf aan.',
 'Google-bedrijfsprofiel', 'We maken uw profiel in orde, zodat u met het juiste adres, tijden en foto’s op de kaart staat.',
 'Zichtbaarheid in Google (SEO)', 'We zoeken uit wat Google belemmert uw site te lezen en stemmen de pagina’s af op wat mensen zoeken.',
 'Jaarlijks onderhoud', 'Back-ups, updates, snelheidscontrole en kleine wijzigingen. Niet verplicht.',
 'Storingen verhelpen', 'Is uw site onbereikbaar of traag, of werkt het formulier niet? We vinden de oorzaak en lossen die op.', 'Als u wilt, kruist u aan wat u nodig hebt en berekent u zelf de prijs.'],
'fr': ['Services', 'Ce que nous faisons en plus des sites.', 'Chaque service peut être commandé seul. Nous étudions votre cas, puis vous donnons le prix par écrit.', 'L’équipe qui fait le travail répond directement à vos questions.',
 'Menu QR', 'Le client scanne le code sur la table et le menu s’ouvre sur son téléphone. Vous modifiez les prix vous-même.',
 'Fiche d’établissement Google', 'Nous créons et corrigeons votre fiche pour que l’adresse, les horaires et les photos soient justes sur la carte.',
 'Visibilité sur Google (SEO)', 'Nous trouvons ce qui empêche Google de lire votre site et organisons les pages selon les recherches réelles.',
 'Maintenance annuelle', 'Sauvegardes, mises à jour, contrôle de vitesse et petites modifications. Facultatif.',
 'Dépannage', 'Site inaccessible, lent ou formulaire en panne : nous trouvons la cause et la corrigeons.', 'Si vous le souhaitez, cochez vos besoins et calculez vous-même le prix.'],
'it': ['Servizi', 'Cosa facciamo oltre ai siti.', 'Ogni servizio si può richiedere anche da solo. Prima valutiamo il suo caso, poi le diamo il prezzo per iscritto.', 'Alle sue domande risponde direttamente chi fa il lavoro.',
 'Menu QR', 'L’ospite inquadra il codice sul tavolo e il menu si apre sul telefono. I prezzi li cambia lei.',
 'Profilo dell’attività su Google', 'Creiamo e sistemiamo il profilo, così sulla mappa compaiono indirizzo, orari e foto corretti.',
 'Visibilità su Google (SEO)', 'Troviamo ciò che impedisce a Google di leggere il sito e organizziamo le pagine in base alle ricerche reali.',
 'Manutenzione annuale', 'Backup, aggiornamenti, controllo della velocità e piccole modifiche. Facoltativa.',
 'Riparazione guasti', 'Il sito non si apre, è lento o il modulo non funziona? Troviamo la causa e la risolviamo.', 'Se vuole, selezioni ciò che le serve e calcoli il prezzo da solo.'],
'es': ['Servicios', 'Lo que hacemos además de sitios web.', 'Cada servicio se puede contratar por separado. Primero vemos su caso y luego le damos el precio por escrito.', 'Sus preguntas las responde directamente el equipo que hace el trabajo.',
 'Menú QR', 'El cliente escanea el código de la mesa y el menú se abre en su teléfono. Los precios los cambia usted.',
 'Perfil de Empresa en Google', 'Creamos y ordenamos su perfil para que aparezca en el mapa con dirección, horario y fotos correctos.',
 'Visibilidad en Google (SEO)', 'Encontramos lo que impide a Google leer su sitio y organizamos las páginas según lo que la gente busca.',
 'Mantenimiento anual', 'Copias de seguridad, actualizaciones, control de velocidad y pequeños cambios. Opcional.',
 'Reparación de fallos', 'Si su sitio no abre, va lento o el formulario no funciona, encontramos la causa y la corregimos.', 'Si lo desea, marque lo que necesita y calcule usted mismo el precio.'],
'pt': ['Serviços', 'O que fazemos além de sites.', 'Cada serviço pode ser contratado separadamente. Primeiro analisamos o seu caso e depois enviamos o preço por escrito.', 'Quem responde às suas perguntas é a própria equipe que faz o trabalho.',
 'Cardápio QR', 'O cliente lê o código na mesa e o cardápio abre no celular. Você mesmo altera os preços.',
 'Perfil da Empresa no Google', 'Criamos e organizamos o seu perfil para aparecer no mapa com endereço, horário e fotos corretos.',
 'Visibilidade no Google (SEO)', 'Encontramos o que impede o Google de ler o seu site e organizamos as páginas conforme as buscas reais.',
 'Manutenção anual', 'Backup, atualizações, controle de velocidade e pequenas alterações. Opcional.',
 'Correção de falhas', 'Se o site não abre, está lento ou o formulário parou, encontramos a causa e corrigimos.', 'Se quiser, marque o que precisa e calcule o preço por conta própria.'],
'sv': ['Tjänster', 'Det vi gör utöver webbplatser.', 'Varje tjänst går att beställa för sig. Vi tittar först på ert läge och ger sedan priset skriftligt.', 'Era frågor besvaras direkt av teamet som gör jobbet.',
 'QR-meny', 'Gästen skannar koden på bordet och menyn öppnas i telefonen. Priserna ändrar ni själva.',
 'Google-företagsprofil', 'Vi skapar och ordnar profilen så att ni syns på kartan med rätt adress, öppettider och bilder.',
 'Synlighet på Google (SEO)', 'Vi hittar det som hindrar Google från att läsa sajten och anpassar sidorna efter vad folk söker på.',
 'Årligt underhåll', 'Säkerhetskopior, uppdateringar, hastighetskontroll och små ändringar. Frivilligt.',
 'Felsökning', 'Ligger sajten nere, är den långsam eller fungerar inte formuläret? Vi hittar orsaken och åtgärdar den.', 'Om ni vill kan ni kryssa i vad ni behöver och räkna ut priset själva.'],
'pl': ['Usługi', 'Co robimy oprócz stron.', 'Każdą usługę można zamówić osobno. Najpierw sprawdzamy sytuację, potem podajemy cenę na piśmie.', 'Na pytania odpowiada bezpośrednio zespół, który wykonuje pracę.',
 'Menu QR', 'Gość skanuje kod na stoliku i menu otwiera się w telefonie. Ceny zmieniają Państwo samodzielnie.',
 'Profil Firmy w Google', 'Zakładamy i porządkujemy profil, aby na mapie był właściwy adres, godziny i zdjęcia.',
 'Widoczność w Google (SEO)', 'Znajdujemy to, co utrudnia Google odczytanie strony, i układamy podstrony według tego, czego szukają ludzie.',
 'Roczna opieka', 'Kopie zapasowe, aktualizacje, kontrola szybkości i drobne zmiany. Opcjonalnie.',
 'Usuwanie awarii', 'Strona nie działa, jest wolna albo formularz nie wysyła? Znajdujemy przyczynę i ją usuwamy.', 'Mogą Państwo też zaznaczyć potrzeby i samodzielnie obliczyć cenę.'],
'ro': ['Servicii', 'Ce facem pe lângă site-uri.', 'Fiecare serviciu se poate comanda separat. Analizăm întâi situația, apoi vă dăm prețul în scris.', 'La întrebări vă răspunde direct echipa care face lucrarea.',
 'Meniu QR', 'Clientul scanează codul de pe masă și meniul se deschide pe telefon. Prețurile le schimbați singuri.',
 'Profilul companiei pe Google', 'Creăm și aranjăm profilul, ca să apăreți pe hartă cu adresa, programul și fotografiile corecte.',
 'Vizibilitate pe Google (SEO)', 'Găsim ce împiedică Google să citească site-ul și organizăm paginile după ce caută oamenii.',
 'Întreținere anuală', 'Copii de siguranță, actualizări, verificarea vitezei și mici modificări. Opțional.',
 'Remedierea defecțiunilor', 'Site-ul nu se deschide, e lent sau formularul nu merge? Găsim cauza și o rezolvăm.', 'Dacă doriți, bifați ce aveți nevoie și calculați singuri prețul.'],
'bg': ['Услуги', 'Какво правим освен сайтове.', 'Всяка услуга може да се поръча и отделно. Първо разглеждаме вашия случай, после даваме цената писмено.', 'На въпросите ви отговаря директно екипът, който върши работата.',
 'QR меню', 'Гостът сканира кода на масата и менюто се отваря в телефона му. Цените променяте сами.',
 'Бизнес профил в Google', 'Създаваме и подреждаме профила, за да сте на картата с верен адрес, часове и снимки.',
 'Видимост в Google (SEO)', 'Намираме какво пречи на Google да чете сайта и подреждаме страниците според това, което хората търсят.',
 'Годишна поддръжка', 'Архив, обновления, проверка на скоростта и малки промени. По желание.',
 'Отстраняване на повреди', 'Сайтът не се отваря, бавен е или формата не работи? Намираме причината и я отстраняваме.', 'Ако желаете, отбележете нуждите си и изчислете цената сами.'],
'el': ['Υπηρεσίες', 'Τι κάνουμε εκτός από ιστοσελίδες.', 'Κάθε υπηρεσία παραγγέλνεται και μόνη της. Εξετάζουμε πρώτα την περίπτωσή σας και δίνουμε την τιμή γραπτώς.', 'Στις ερωτήσεις σας απαντά απευθείας η ομάδα που κάνει τη δουλειά.',
 'Μενού QR', 'Ο πελάτης σαρώνει τον κωδικό στο τραπέζι και το μενού ανοίγει στο κινητό. Τις τιμές τις αλλάζετε εσείς.',
 'Προφίλ επιχείρησης στο Google', 'Δημιουργούμε και τακτοποιούμε το προφίλ, ώστε να φαίνεστε στον χάρτη με σωστή διεύθυνση, ώρες και φωτογραφίες.',
 'Προβολή στο Google (SEO)', 'Βρίσκουμε τι εμποδίζει το Google να διαβάσει τη σελίδα και οργανώνουμε το περιεχόμενο με βάση τις αναζητήσεις.',
 'Ετήσια συντήρηση', 'Αντίγραφα ασφαλείας, ενημερώσεις, έλεγχος ταχύτητας και μικρές αλλαγές. Προαιρετικά.',
 'Αποκατάσταση βλαβών', 'Η σελίδα δεν ανοίγει, αργεί ή δεν λειτουργεί η φόρμα; Βρίσκουμε την αιτία και τη διορθώνουμε.', 'Αν θέλετε, σημειώστε τι χρειάζεστε και υπολογίστε μόνοι σας την τιμή.'],
'ru': ['Услуги', 'Что мы делаем кроме сайтов.', 'Любую услугу можно заказать отдельно. Сначала изучаем вашу ситуацию, затем называем цену письменно.', 'На вопросы отвечает сама команда, которая делает работу.',
 'QR-меню', 'Гость сканирует код на столе, и меню открывается в телефоне. Цены вы меняете сами.',
 'Профиль компании в Google', 'Создаём и приводим в порядок профиль, чтобы на карте были верные адрес, часы работы и фото.',
 'Видимость в Google (SEO)', 'Находим, что мешает Google читать сайт, и выстраиваем страницы под реальные запросы.',
 'Годовое обслуживание', 'Резервные копии, обновления, проверка скорости и мелкие правки. По желанию.',
 'Устранение неполадок', 'Сайт не открывается, тормозит или не работает форма? Находим причину и исправляем.', 'При желании отметьте, что вам нужно, и рассчитайте цену сами.'],
'uk': ['Послуги', 'Що ми робимо, крім сайтів.', 'Будь-яку послугу можна замовити окремо. Спершу вивчаємо вашу ситуацію, потім називаємо ціну письмово.', 'На запитання відповідає сама команда, яка виконує роботу.',
 'QR-меню', 'Гість сканує код на столі, і меню відкривається в телефоні. Ціни ви змінюєте самі.',
 'Профіль компанії в Google', 'Створюємо й упорядковуємо профіль, щоб на карті були правильні адреса, години та фото.',
 'Видимість у Google (SEO)', 'Знаходимо, що заважає Google читати сайт, і впорядковуємо сторінки за реальними запитами.',
 'Річне обслуговування', 'Резервні копії, оновлення, перевірка швидкості та дрібні зміни. За бажанням.',
 'Усунення несправностей', 'Сайт не відкривається, гальмує чи не працює форма? Знаходимо причину й виправляємо.', 'За бажання позначте, що вам потрібно, і розрахуйте ціну самі.'],
'az': ['Xidmətlər', 'Saytdan başqa gördüyümüz işlər.', 'Hər birini ayrıca da sifariş edə bilərsiniz. Əvvəlcə vəziyyətinizə baxır, sonra qiyməti yazılı veririk.', 'Suallarınızı birbaşa işi görən komanda cavablandırır.',
 'QR menyu', 'Qonaq masadakı kodu oxudur, menyu telefonunda açılır. Qiymətləri özünüz dəyişirsiniz.',
 'Google Biznes Profili', 'Xəritədə düzgün ünvan, saat və şəkillərlə görünməyiniz üçün profilinizi açır və qaydaya salırıq.',
 'Google-da görünmə (SEO)', 'Google-un saytınızı oxumasına mane olan səbəbləri tapır, səhifələri axtarılan mövzulara görə qururuq.',
 'İllik qulluq', 'Ehtiyat nüsxə, yeniləmə, sürət yoxlaması və kiçik dəyişikliklər. İstəyə bağlıdır.',
 'Nasazlıqların aradan qaldırılması', 'Açılmayan, yavaşlayan və ya forması işləməyən saytın səbəbini tapır, düzəldirik.', 'İstəsəniz, ehtiyacınızı qeyd edib qiyməti özünüz hesablayın.'],
'ar': ['الخدمات', 'ما نقدّمه إلى جانب المواقع.', 'يمكنكم طلب أي خدمة على حدة. ندرس حالتكم أولًا ثم نقدّم السعر كتابيًا.', 'يجيب عن أسئلتكم مباشرةً الفريق الذي ينفّذ العمل.',
 'قائمة QR', 'يمسح الضيف الرمز على الطاولة فتُفتح القائمة في هاتفه، وتغيّرون الأسعار بأنفسكم.',
 'الملف التجاري على Google', 'ننشئ ملفكم وننظّمه لتظهروا على الخريطة بالعنوان والمواعيد والصور الصحيحة.',
 'الظهور في Google ‏(SEO)', 'نكتشف ما يمنع Google من قراءة موقعكم وننظّم الصفحات وفق ما يبحث عنه الناس.',
 'صيانة سنوية', 'نسخ احتياطي وتحديثات وفحص للسرعة وتعديلات صغيرة. اختيارية.',
 'إصلاح الأعطال', 'موقعكم لا يفتح أو بطيء أو نموذجه لا يعمل؟ نجد السبب ونصلحه.', 'إن رغبتم، حدّدوا ما تحتاجونه واحسبوا السعر بأنفسكم.'],
'fa': ['خدمات', 'کارهایی که در کنار وب‌سایت انجام می‌دهیم.', 'هر خدمت را جداگانه هم می‌توانید سفارش دهید. ابتدا وضعیت شما را بررسی می‌کنیم و سپس قیمت را کتبی می‌دهیم.', 'پرسش‌هایتان را مستقیماً همان تیمی پاسخ می‌دهد که کار را انجام می‌دهد.',
 'منوی QR', 'مهمان کد روی میز را اسکن می‌کند و منو در گوشی‌اش باز می‌شود. قیمت‌ها را خودتان تغییر می‌دهید.',
 'نمایهٔ کسب‌وکار در Google', 'نمایهٔ شما را می‌سازیم و مرتب می‌کنیم تا با نشانی، ساعت و عکس درست روی نقشه باشید.',
 'دیده شدن در Google ‏(SEO)', 'مانع خوانده شدن سایت در Google را پیدا می‌کنیم و صفحه‌ها را بر پایهٔ جست‌وجوهای مردم می‌چینیم.',
 'نگهداری سالانه', 'پشتیبان‌گیری، به‌روزرسانی، بررسی سرعت و تغییرات کوچک. اختیاری است.',
 'رفع خرابی', 'سایت باز نمی‌شود، کند است یا فرم آن کار نمی‌کند؟ علت را پیدا و برطرف می‌کنیم.', 'اگر مایل باشید، نیازتان را علامت بزنید و قیمت را خودتان حساب کنید.'],
'zh': ['服务', '除网站之外，我们还做这些。', '每项服务都可以单独订购。我们先了解您的情况，再以书面形式报价。', '由实际执行工作的团队直接回答您的问题。',
 '二维码菜单', '客人扫描桌上的二维码，菜单即在手机上打开。价格由您自行修改。',
 'Google 商家资料', '为您创建并整理资料，让地图上的地址、营业时间和照片准确无误。',
 'Google 可见度（SEO）', '找出妨碍 Google 读取网站的问题，并按照用户的实际搜索来安排页面。',
 '年度维护', '备份、更新、速度检查和小幅修改。可自由选择。',
 '故障修复', '网站打不开、变慢或表单失效？我们找出原因并修复。', '您也可以勾选所需内容，自行计算价格。'],
'ja': ['サービス', 'ウェブサイト以外にできること。', 'どのサービスも単独でご依頼いただけます。状況を確認したうえで、料金を書面でお伝えします。', 'ご質問には、実際に作業を行うチームが直接お答えします。',
 'QR メニュー', 'お客様が卓上のコードを読み取ると、スマートフォンにメニューが開きます。価格はご自身で変更できます。',
 'Google ビジネス プロフィール', '地図に正しい住所、営業時間、写真が表示されるよう、プロフィールを作成し整えます。',
 'Google での見つけやすさ（SEO）', 'Google がサイトを読み取れない原因を見つけ、実際の検索に合わせてページを整えます。',
 '年間メンテナンス', 'バックアップ、更新、速度の確認、小さな変更。任意です。',
 '不具合の修理', 'サイトが開かない、遅い、フォームが動かない。原因を見つけて直します。', 'ご希望であれば、必要な項目を選んでご自身で料金を計算できます。'],
}
# 6. satır: güvenlik testi. Yazılı izin olmadan yapılmaz, metinlerde bu şart hep yazar.
G = {
 'tr': ('Siber güvenlik testi (pentest)', 'Yazılı izninizle sitenizi bir saldırgan gibi dener, bulduğumuz açıkları önem sırasıyla raporlarız.'),
 'en': ('Security testing (pentest)', 'With your written permission we test your site the way an attacker would, then report the weaknesses in order of importance.'),
 'de': ('Sicherheitstest (Pentest)', 'Mit Ihrer schriftlichen Erlaubnis prüfen wir Ihre Website wie ein Angreifer und berichten die Schwachstellen nach Wichtigkeit.'),
 'nl': ('Beveiligingstest (pentest)', 'Met uw schriftelijke toestemming testen we uw site zoals een aanvaller dat zou doen en melden we de zwakke plekken op volgorde van belang.'),
 'fr': ('Test de sécurité (pentest)', 'Avec votre accord écrit, nous testons votre site comme le ferait un attaquant et classons les failles par ordre d’importance.'),
 'it': ('Test di sicurezza (pentest)', 'Con il suo consenso scritto proviamo il sito come farebbe un aggressore e riportiamo le falle in ordine di importanza.'),
 'es': ('Prueba de seguridad (pentest)', 'Con su permiso por escrito probamos su sitio como lo haría un atacante y le informamos de los fallos por orden de importancia.'),
 'pt': ('Teste de segurança (pentest)', 'Com a sua autorização por escrito, testamos o site como um invasor faria e relatamos as falhas por ordem de importância.'),
 'sv': ('Säkerhetstest (pentest)', 'Med ert skriftliga tillstånd testar vi sajten som en angripare skulle göra och redovisar bristerna i viktighetsordning.'),
 'pl': ('Test bezpieczeństwa (pentest)', 'Za Państwa pisemną zgodą sprawdzamy stronę tak, jak zrobiłby to atakujący, i opisujemy luki według ważności.'),
 'ro': ('Test de securitate (pentest)', 'Cu acordul dumneavoastră scris, testăm site-ul așa cum ar face-o un atacator și raportăm vulnerabilitățile în ordinea importanței.'),
 'bg': ('Тест за сигурност (pentest)', 'С ваше писмено разрешение изпробваме сайта така, както би го направил нападател, и описваме слабостите по важност.'),
 'el': ('Έλεγχος ασφάλειας (pentest)', 'Με τη γραπτή άδειά σας δοκιμάζουμε τη σελίδα όπως θα έκανε ένας εισβολέας και καταγράφουμε τα κενά κατά σειρά σημασίας.'),
 'ru': ('Проверка безопасности (пентест)', 'С вашего письменного разрешения проверяем сайт так, как это сделал бы злоумышленник, и описываем уязвимости по степени важности.'),
 'uk': ('Перевірка безпеки (пентест)', 'З вашого письмового дозволу перевіряємо сайт так, як це зробив би зловмисник, і описуємо вразливості за важливістю.'),
 'az': ('Təhlükəsizlik testi (pentest)', 'Yazılı icazənizlə saytınızı hücum edən şəxs kimi yoxlayır, tapdığımız boşluqları əhəmiyyət sırası ilə bildiririk.'),
 'ar': ('اختبار الأمان (pentest)', 'بإذن كتابي منكم نختبر موقعكم كما يفعل المهاجم، ثم نقدّم تقريرًا بالثغرات مرتّبةً حسب الأهمية.'),
 'fa': ('آزمون امنیت (pentest)', 'با اجازهٔ کتبی شما، سایت را همان\u200cگونه که یک مهاجم عمل می\u200cکند می\u200cآزماییم و ضعف\u200cها را به ترتیب اهمیت گزارش می\u200cدهیم.'),
 'zh': ('安全测试（渗透测试）', '经您书面许可，我们以攻击者的方式测试网站，并按重要程度报告发现的漏洞。'),
 'ja': ('セキュリティ診断（ペネトレーションテスト）', '書面での許可をいただいたうえで、攻撃者と同じ視点でサイトを検査し、見つかった弱点を重要度順に報告します。'),
}
for l in T: T[l][-1:-1] = G[l]
R = '/home/user/emreyukseltr.github.io/'
for l, v in T.items():
    assert len(v) == len(K), (l, len(v))
    p = R + 'media/dil/%s.js' % l
    s = open(p, encoding='utf-8').read(); i = s.index('.' + l + '=') + len(l) + 2
    d = json.loads(s[i:].rstrip().rstrip(';')); d['n'].update(dict(zip(K, v)))
    open(p, 'w', encoding='utf-8').write(s[:i] + json.dumps(d, ensure_ascii=False, indent=1) + ';\n')
assert len(T) == 20
t = dict(zip(K, T['tr']))
Y = ['/qr-menu', '/google-isletme-profili', '/sitem-googleda-cikmiyor', '/web-sitesi-bakimi', '/web-sitesi-acilmiyor', '/siber-guvenlik-testi']
BOLUM = '''  <section class="block alt" id="hizmetler" aria-labelledby="hz-baslik">
    <div class="wrap hz">
      <div>
        <h2 id="hz-baslik" data-i18n="hz_h">%(hz_h)s</h2>
        <p class="sub" data-i18n="hz_s">%(hz_s)s</p>
        <p class="hz-w" data-i18n="hz_w">%(hz_w)s</p>
      </div>
      <ul class="hz-l">
''' % t + ''.join('        <li><a href="%s" data-hz="%d"><h3 data-i18n="hz_%dt">%s</h3><p data-i18n="hz_%dd">%s</p></a></li>\n' % (Y[i - 1], i + 2, i, t['hz_%dt' % i], i, t['hz_%dd' % i]) for i in range(1, 7)) + '''      </ul>
    </div>
  </section>

'''
CSS = '''  /* Hizmetler: çizgiyle ayrılan satırlar; satırın tamamı bağlantı */
  .hz { display: grid; gap: 1.6rem; }
  .hz > * { min-width: 0; }
  .hz .sub { margin-bottom: 1.2rem; }
  .hz-w { margin: 0; font: 600 1.15rem/1.45 var(--display); letter-spacing: -.01em; }
  .hz-l { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--line); }
  .hz-l li { border-bottom: 1px solid var(--line); }
  .hz-l a { display: grid; gap: .25rem; padding: 1.05rem 0; color: inherit; text-decoration: none; }
  .hz-l h3 { margin: 0; font: 600 1.22rem/1.3 var(--display); letter-spacing: -.015em; color: var(--accent); overflow-wrap: anywhere; }
  .hz-l p { margin: 0; color: var(--muted); line-height: 1.5; }
  .hz-l a:hover h3 { text-decoration: underline; text-underline-offset: 5px; }
  #paketler .sub { max-width: none; }
  .pak-l { color: var(--accent); font-weight: 600; text-underline-offset: 4px; }
  @media (min-width: 961px) {
    .hz { grid-template-columns: minmax(0, .72fr) minmax(0, 1.28fr); gap: clamp(2.4rem, 6vw, 6rem); align-items: center; }
    .hz-l a { grid-template-columns: minmax(0, .72fr) minmax(0, 1fr); gap: 0 2rem; align-items: baseline; padding-block: clamp(.6rem, 2.1svh, 1.5rem); }
    .hz-l h3 { font-size: 1.32rem; }
  }

'''
p = R+'araclar/ana/kaynak.html'; s = open(p, encoding='utf-8').read()
ilk = 'id="hizmetler"' not in s
s = re.sub(r'  <section class="block(?: alt)?" id="hizmetler".*?</section>\n\n', '', s, flags=re.S)
s = re.sub(r'  /\* Hizmetler: çizgiyle.*?(?=  /\* Hakkımızda: solda)', '', s, flags=re.S)
i = s.index('  <span id="surec" class="anchor"></span>'); s = s[:i] + BOLUM + s[i:]
i = s.index('  /* Hakkımızda: solda ekip'); s = s[:i] + CSS + s[i:]
if ilk:
    # araya koyu tonlu bölüm girdi: sonraki bölümlerin zemini yer değiştirir
    for a, b in [('class="story-pin alt" id="story"', 'class="story-pin" id="story"'), ('class="block alt story-static"', 'class="block story-static"'),
                 ('class="block" id="analiz"', 'class="block alt" id="analiz"'), ('class="block alt" id="projeler"', 'class="block" id="projeler"'),
                 ('class="block" id="hakkimizda"', 'class="block alt" id="hakkimizda"'), ('class="block alt" id="sss"', 'class="block" id="sss"'),
                 ('class="block" id="sektorler"', 'class="block alt" id="sektorler"'),
                 ('  .pj { background: var(--bg); }', '  .pj { background: var(--surface); }'),
                 ('<p class="sub" data-i18n="pak_s">' + 'Fiyatlar net, kapsam yazılı. Ne alacağınızı işe başlamadan bilirsiniz.</p>',
                  '<p class="sub"><span data-i18n="pak_s">Fiyatlar net, kapsam yazılı. Ne alacağınızı işe başlamadan bilirsiniz.</span> <a class="pak-l" href="/web-sitesi-fiyatlari" data-i18n="pak_l">' + t['pak_l'] + '</a></p>'),
                 # menü ve altbilgi
                 ('        <a href="#paketler" data-i18n="nav3">Paketler</a>\n        <a href="#surec"', '        <a href="#paketler" data-i18n="nav3">Paketler</a>\n        <a href="#hizmetler" data-i18n="hz">Hizmetler</a>\n        <a href="#surec"'),
                 ('      <a href="#paketler" data-i18n="nav3">Paketler</a>\n      <a href="#projeler"', '      <a href="#paketler" data-i18n="nav3">Paketler</a>\n      <a href="#hizmetler" data-i18n="hz">Hizmetler</a>\n      <a href="#projeler"'),
                 ('data-i18n="sss_k">Sorular</a>\n    </nav>', 'data-i18n="sss_k">Sorular</a>\n      <a class="yal-tr" href="/rehber">Rehber</a>\n    </nav>'),
                 # yabancı dilde satır forma gider ve seçilen hizmeti işler; Türkçede anlatım sayfası açılır
                 ("    if (window.eyAdYaz) eyAdYaz();\n", "    each('[data-hz]', function (a) { a.eyL = a.eyL || a.getAttribute('href'); a.setAttribute('href', lang === 'tr' ? a.eyL : '#iletisim'); });\n    each('.yal-tr', function (a) { a.hidden = lang !== 'tr'; });\n    if (window.eyAdYaz) eyAdYaz();\n"),
                 ("var PKTR = ['Tanıtım sayfası (7.500 TL)', 'Randevulu site (15.000 TL)', 'Panelli site (20.000 TL)'];", "var PKTR = ['Tanıtım sayfası (7.500 TL)', 'Randevulu site (15.000 TL)', 'Panelli site (20.000 TL)', 'QR menü', 'Google İşletme Profili', 'Google’da görünürlük (SEO)', 'Yıllık bakım', 'Arıza giderme', 'Siber güvenlik testi (pentest)'];"),
                 ("function pkLabel() { var b = document.querySelectorAll('.packs .pack h3')[pkAt];", "function pkLabel() { var b = document.querySelectorAll('.packs .pack h3, .hz-l h3')[pkAt];"),
                 ("    pkBox.hidden = n < 0;\n", "    pkBox.hidden = n < 0; pkBox.firstElementChild.hidden = n > 2;  /* hizmette yalnız adı yazar */\n"),
                 ("  var clr = document.getElementById('pkClr');\n", "  Array.prototype.forEach.call(document.querySelectorAll('[data-hz]'), function (a) {\n    a.addEventListener('click', function () { if (a.getAttribute('href') === '#iletisim') setPk(+a.getAttribute('data-hz')); });\n  });\n  var clr = document.getElementById('pkClr');\n"),
                 ("window.eyDV='10'", "window.eyDV='11'")]:
        assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
open(p, 'w', encoding='utf-8').write(s); print('tamam', len(s))
