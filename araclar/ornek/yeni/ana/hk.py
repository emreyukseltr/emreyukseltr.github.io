# Hakkımızda bölümü: 20 dil metni, bölüm, stil ve betik. (python3 hk.py) Tekrar çalıştırılabilir.
import json, re, math, sys

K = ['hk', 'hk_b', 'hk_p', 'hk_1', 'hk_2', 'hk_3', 'hk_4', 'hk_k', 'hk_s', 'hk_a', 'hk_d', 'hk_y', 'hk_yv', 'hk_h', 'hk_hv', 'hk_n']
T = {
'tr': ['Hakkımızda', 'Biz hazırlarız, site sizin olur.',
 'EY Studios, işletmeler için web sitesi hazırlayan dört kişilik bir ekip. Görüşmeden yayına kadar bütün işi biz yürütür, dünyanın her yerinden müşteriyle uzaktan çalışırız.',
 'Alan adını işletmenizin adına kaydederiz, site her zaman sizin kalır.', 'Fiyatı ve kapsamı işe başlamadan yazılı veririz.',
 'Google’da birincilik sözü vermeyiz, altyapıyı doğru kurarız.', 'Yayından sonra değişiklik gerekirse bize yazmanız yeterli.',
 'Alan adı kaydı', 'Kayıt sahibi', 'Alan adı', 'isletmeniz.com.tr', 'Yenileme', 'Yılda bir, yalnızca alan adı ücreti', 'Barındırma', 'Aylık sunucu ücreti yok',
 'Örnek kayıt. İşletmenizin adını yazıp deneyebilirsiniz.'],
'en': ['About us', 'We build it. You own it.',
 'EY Studios is a team of four that makes websites for businesses. We handle everything from the first call to launch and work remotely with clients everywhere.',
 'We register the domain in your business’s name, so the site always stays yours.', 'You get the price and scope in writing before work starts.',
 'We don’t promise first place on Google; we build the foundations properly.', 'If you need a change after launch, just write to us.',
 'Domain registration', 'Registered to', 'Domain', 'yourbusiness.com', 'Renewal', 'Once a year, domain fee only', 'Hosting', 'No monthly server fee',
 'Sample record. Type your business name to try it.'],
'de': ['Über uns', 'Wir bauen die Website, sie gehört Ihnen.',
 'EY Studios ist ein vierköpfiges Team, das Websites für Unternehmen erstellt. Vom ersten Gespräch bis zum Start übernehmen wir alles und arbeiten remote mit Kunden an jedem Ort.',
 'Wir registrieren die Domain auf den Namen Ihres Unternehmens, die Website bleibt immer Ihre.', 'Preis und Umfang erhalten Sie schriftlich, bevor wir beginnen.',
 'Platz eins bei Google versprechen wir nicht, eine saubere technische Grundlage schon.', 'Soll nach dem Start etwas geändert werden, genügt eine Nachricht an uns.',
 'Domain-Eintrag', 'Inhaber', 'Domain', 'ihrbetrieb.com', 'Verlängerung', 'Einmal im Jahr, nur Domaingebühr', 'Hosting', 'Keine monatliche Servergebühr',
 'Beispieleintrag. Geben Sie den Namen Ihres Betriebs ein und probieren Sie es aus.'],
'nl': ['Over ons', 'Wij bouwen de site, u bent de eigenaar.',
 'EY Studios is een team van vier dat websites maakt voor bedrijven. Van het eerste gesprek tot de lancering doen wij alles, en we werken op afstand met klanten overal.',
 'We registreren de domeinnaam op naam van uw bedrijf, zodat de site altijd van u blijft.', 'U krijgt prijs en omvang schriftelijk voordat we beginnen.',
 'We beloven geen eerste plaats in Google, wel een goede technische basis.', 'Moet er na de lancering iets veranderen, dan is een bericht aan ons genoeg.',
 'Domeinregistratie', 'Houder', 'Domeinnaam', 'uwbedrijf.com', 'Verlenging', 'Eén keer per jaar, alleen de domeinkosten', 'Hosting', 'Geen maandelijkse serverkosten',
 'Voorbeeld. Vul de naam van uw bedrijf in om het te proberen.'],
'fr': ['À propos', 'Nous créons le site, il vous appartient.',
 'EY Studios est une équipe de quatre personnes qui crée des sites web pour les entreprises. Du premier échange à la mise en ligne, nous nous occupons de tout et travaillons à distance avec des clients partout.',
 'Le nom de domaine est enregistré au nom de votre entreprise, le site reste toujours le vôtre.', 'Vous recevez le prix et le périmètre par écrit avant le début du travail.',
 'Nous ne promettons pas la première place sur Google, mais une base technique solide.', 'Une modification après la mise en ligne ? Il suffit de nous écrire.',
 'Enregistrement du domaine', 'Titulaire', 'Nom de domaine', 'votreentreprise.com', 'Renouvellement', 'Une fois par an, frais de domaine uniquement', 'Hébergement', 'Aucuns frais de serveur mensuels',
 'Exemple. Saisissez le nom de votre établissement pour essayer.'],
'it': ['Chi siamo', 'Il sito lo creiamo noi, ma è suo.',
 'EY Studios è un gruppo di quattro persone che crea siti web per le attività. Dal primo colloquio alla pubblicazione pensiamo a tutto noi e lavoriamo a distanza con clienti ovunque.',
 'Registriamo il dominio a nome della sua attività, il sito resta sempre suo.', 'Prezzo e contenuti le arrivano per iscritto prima di iniziare.',
 'Non promettiamo il primo posto su Google, ma una base tecnica fatta bene.', 'Se dopo la pubblicazione serve una modifica, basta scriverci.',
 'Registrazione del dominio', 'Intestatario', 'Dominio', 'lasuaattivita.com', 'Rinnovo', 'Una volta all’anno, solo il costo del dominio', 'Hosting', 'Nessun canone mensile per il server',
 'Esempio. Scriva il nome della sua attività per provare.'],
'es': ['Quiénes somos', 'Nosotros creamos el sitio, usted es el dueño.',
 'EY Studios es un equipo de cuatro personas que crea sitios web para negocios. Nos encargamos de todo, desde la primera conversación hasta la publicación, y trabajamos a distancia con clientes de cualquier lugar.',
 'Registramos el dominio a nombre de su negocio, el sitio siempre será suyo.', 'Recibe el precio y el alcance por escrito antes de empezar.',
 'No prometemos el primer puesto en Google, sino una base técnica bien hecha.', 'Si después de publicar necesita un cambio, basta con escribirnos.',
 'Registro del dominio', 'Titular', 'Dominio', 'sunegocio.com', 'Renovación', 'Una vez al año, solo la cuota del dominio', 'Alojamiento', 'Sin cuota mensual de servidor',
 'Registro de ejemplo. Escriba el nombre de su negocio para probarlo.'],
'pt': ['Quem somos', 'Nós criamos o site, ele é seu.',
 'A EY Studios é uma equipe de quatro pessoas que cria sites para empresas. Da primeira conversa à publicação, cuidamos de tudo e trabalhamos a distância com clientes de qualquer lugar.',
 'Registramos o domínio em nome da sua empresa, o site é sempre seu.', 'O preço e o escopo chegam por escrito antes de começarmos.',
 'Não prometemos o primeiro lugar no Google, e sim uma base técnica bem feita.', 'Se precisar de uma alteração depois da publicação, basta nos escrever.',
 'Registro do domínio', 'Titular', 'Domínio', 'suaempresa.com', 'Renovação', 'Uma vez por ano, só a taxa do domínio', 'Hospedagem', 'Sem mensalidade de servidor',
 'Registro de exemplo. Digite o nome da sua empresa para testar.'],
'sv': ['Om oss', 'Vi bygger sajten, ni äger den.',
 'EY Studios är ett team på fyra personer som gör webbplatser för företag. Vi sköter allt från första samtalet till lansering och arbetar på distans med kunder överallt.',
 'Vi registrerar domänen i ert företags namn, så sajten förblir alltid er.', 'Ni får pris och omfattning skriftligt innan arbetet börjar.',
 'Vi lovar inte första plats på Google, men en teknisk grund som håller.', 'Behöver något ändras efter lanseringen räcker det att skriva till oss.',
 'Domänregistrering', 'Innehavare', 'Domän', 'ertforetag.com', 'Förnyelse', 'En gång om året, bara domänavgiften', 'Webbhotell', 'Ingen månadsavgift för server',
 'Exempel. Skriv företagets namn och prova.'],
'pl': ['O nas', 'My tworzymy stronę, właścicielem są Państwo.',
 'EY Studios to czteroosobowy zespół, który tworzy strony internetowe dla firm. Zajmujemy się wszystkim, od pierwszej rozmowy po publikację, i pracujemy zdalnie z klientami z każdego miejsca.',
 'Domenę rejestrujemy na Państwa firmę, więc strona zawsze pozostaje Państwa własnością.', 'Cenę i zakres prac otrzymują Państwo na piśmie przed rozpoczęciem.',
 'Nie obiecujemy pierwszego miejsca w Google, lecz solidne podstawy techniczne.', 'Jeśli po publikacji trzeba coś zmienić, wystarczy do nas napisać.',
 'Rejestracja domeny', 'Właściciel', 'Domena', 'nazwafirmy.com', 'Odnowienie', 'Raz w roku, tylko opłata za domenę', 'Hosting', 'Bez miesięcznej opłaty za serwer',
 'Przykładowy wpis. Proszę wpisać nazwę firmy i sprawdzić.'],
'ro': ['Despre noi', 'Noi îl construim, site-ul este al dumneavoastră.',
 'EY Studios este o echipă de patru oameni care creează site-uri pentru afaceri. Ne ocupăm de tot, de la prima discuție până la publicare, și lucrăm la distanță cu clienți de oriunde.',
 'Înregistrăm domeniul pe numele afacerii dumneavoastră, iar site-ul vă aparține mereu.', 'Primiți prețul și conținutul lucrării în scris, înainte să începem.',
 'Nu promitem primul loc în Google, ci o bază tehnică făcută corect.', 'Dacă după publicare este nevoie de o modificare, ajunge să ne scrieți.',
 'Înregistrarea domeniului', 'Titular', 'Domeniu', 'numeleafacerii.com', 'Reînnoire', 'O dată pe an, doar taxa domeniului', 'Găzduire', 'Fără abonament lunar de server',
 'Exemplu. Scrieți numele afacerii și încercați.'],
'bg': ['За нас', 'Ние го правим, сайтът е ваш.',
 'EY Studios е екип от четирима души, който прави сайтове за бизнеси. Поемаме всичко от първия разговор до публикуването и работим дистанционно с клиенти отвсякъде.',
 'Регистрираме домейна на името на вашия бизнес и сайтът винаги остава ваш.', 'Получавате цената и обхвата писмено, преди да започнем.',
 'Не обещаваме първо място в Google, а добре направена техническа основа.', 'Ако след публикуването трябва промяна, достатъчно е да ни пишете.',
 'Регистрация на домейн', 'Собственик', 'Домейн', 'vashiyatbiznes.com', 'Подновяване', 'Веднъж годишно, само таксата за домейна', 'Хостинг', 'Без месечна такса за сървър',
 'Примерен запис. Въведете името на вашия бизнес, за да опитате.'],
'el': ['Σχετικά με εμάς', 'Εμείς τη φτιάχνουμε, η ιστοσελίδα είναι δική σας.',
 'Η EY Studios είναι μια ομάδα τεσσάρων ατόμων που φτιάχνει ιστοσελίδες για επιχειρήσεις. Αναλαμβάνουμε τα πάντα, από την πρώτη συζήτηση ως τη δημοσίευση, και συνεργαζόμαστε εξ αποστάσεως με πελάτες παντού.',
 'Κατοχυρώνουμε το domain στο όνομα της επιχείρησής σας και η ιστοσελίδα μένει πάντα δική σας.', 'Έχετε γραπτώς την τιμή και το εύρος του έργου πριν ξεκινήσουμε.',
 'Δεν υποσχόμαστε την πρώτη θέση στη Google, αλλά σωστή τεχνική βάση.', 'Αν χρειαστεί αλλαγή μετά τη δημοσίευση, αρκεί να μας γράψετε.',
 'Κατοχύρωση domain', 'Δικαιούχος', 'Domain', 'epixeirisi.com', 'Ανανέωση', 'Μία φορά τον χρόνο, μόνο το κόστος του domain', 'Φιλοξενία', 'Χωρίς μηνιαία χρέωση διακομιστή',
 'Παράδειγμα. Γράψτε το όνομα της επιχείρησής σας και δοκιμάστε.'],
'ru': ['О нас', 'Мы делаем сайт, владеете им вы.',
 'EY Studios — команда из четырёх человек, которая делает сайты для бизнеса. Мы ведём всё от первого разговора до запуска и работаем удалённо с клиентами отовсюду.',
 'Домен регистрируем на имя вашей компании, поэтому сайт всегда остаётся вашим.', 'Цену и состав работ вы получаете письменно до начала.',
 'Первое место в Google не обещаем, надёжную техническую основу обещаем.', 'Если после запуска нужно что-то изменить, достаточно написать нам.',
 'Регистрация домена', 'Владелец', 'Домен', 'vashbiznes.com', 'Продление', 'Раз в год, только оплата домена', 'Хостинг', 'Без ежемесячной платы за сервер',
 'Пример записи. Введите название компании и попробуйте.'],
'uk': ['Про нас', 'Ми створюємо сайт, він належить вам.',
 'EY Studios — команда з чотирьох людей, яка створює сайти для бізнесу. Ми ведемо все від першої розмови до запуску та працюємо дистанційно з клієнтами звідусіль.',
 'Домен реєструємо на ім’я вашого бізнесу, тож сайт завжди залишається вашим.', 'Ціну та обсяг робіт ви отримуєте письмово до початку.',
 'Перше місце в Google не обіцяємо, надійну технічну основу обіцяємо.', 'Якщо після запуску потрібна зміна, достатньо нам написати.',
 'Реєстрація домену', 'Власник', 'Домен', 'vashbiznes.com', 'Продовження', 'Раз на рік, лише оплата домену', 'Хостинг', 'Без щомісячної плати за сервер',
 'Приклад запису. Введіть назву бізнесу й спробуйте.'],
'az': ['Haqqımızda', 'Biz hazırlayırıq, sayt sizin olur.',
 'EY Studios bizneslər üçün veb-sayt hazırlayan dörd nəfərlik komandadır. İlk görüşdən yayıma qədər bütün işi biz aparırıq və hər yerdən müştərilərlə məsafədən işləyirik.',
 'Domeni biznesinizin adına qeydiyyatdan keçiririk, sayt həmişə sizin qalır.', 'Qiyməti və işin həcmini başlamazdan əvvəl yazılı veririk.',
 'Google-da birincilik vədi vermirik, texniki əsası düzgün qururuq.', 'Yayımdan sonra dəyişiklik lazım olsa, bizə yazmağınız kifayətdir.',
 'Domen qeydiyyatı', 'Sahibi', 'Domen', 'biznesiniz.com', 'Yenilənmə', 'İldə bir dəfə, yalnız domen haqqı', 'Hostinq', 'Aylıq server haqqı yoxdur',
 'Nümunə qeyd. Biznesinizin adını yazıb yoxlaya bilərsiniz.'],
'ar': ['من نحن', 'نحن نصنع الموقع، وأنت تملكه.',
 'EY Studios فريق من أربعة أشخاص يصمّم مواقع للأعمال. نتولى كل شيء من أول محادثة حتى النشر، ونعمل عن بُعد مع عملاء من كل مكان.',
 'نسجّل النطاق باسم عملك، فيبقى الموقع ملكك دائمًا.', 'تستلم السعر ونطاق العمل كتابةً قبل أن نبدأ.',
 'لا نَعِد بالمركز الأول في Google، بل بأساس تقني سليم.', 'إذا احتجت إلى تعديل بعد النشر، يكفي أن تراسلنا.',
 'تسجيل النطاق', 'المالك', 'النطاق', 'yourbusiness.com', 'التجديد', 'مرة في السنة، رسوم النطاق فقط', 'الاستضافة', 'بلا رسوم شهرية للخادم',
 'سجل توضيحي. اكتب اسم عملك وجرّب.'],
'fa': ['دربارهٔ ما', 'ما می‌سازیم، سایت مال شماست.',
 'EY Studios تیمی چهارنفره است که برای کسب‌وکارها سایت می‌سازد. از اولین گفت‌وگو تا انتشار، همهٔ کار را ما انجام می‌دهیم و از راه دور با مشتریان در هر جا کار می‌کنیم.',
 'دامنه را به نام کسب‌وکار شما ثبت می‌کنیم و سایت همیشه مال شما می‌ماند.', 'قیمت و محدودهٔ کار را پیش از شروع، کتبی دریافت می‌کنید.',
 'قول رتبهٔ اول گوگل نمی‌دهیم؛ زیرساخت فنی را درست می‌سازیم.', 'اگر پس از انتشار تغییری لازم شد، کافی است به ما پیام بدهید.',
 'ثبت دامنه', 'مالک', 'دامنه', 'yourbusiness.com', 'تمدید', 'سالی یک بار، فقط هزینهٔ دامنه', 'میزبانی', 'بدون هزینهٔ ماهانهٔ سرور',
 'نمونه. نام کسب‌وکارتان را بنویسید و امتحان کنید.'],
'zh': ['关于我们', '我们制作，网站归您所有。',
 'EY Studios 是一支四人团队，专为企业和商家制作网站。从第一次沟通到上线，全部由我们负责，并以远程方式服务各地客户。',
 '域名登记在您的企业名下，网站始终归您所有。', '开工之前，您会收到书面的价格和服务范围。',
 '我们不承诺 Google 排名第一，但会把技术基础做好。', '上线后需要修改，给我们发消息即可。',
 '域名登记', '所有者', '域名', 'yourbusiness.com', '续费', '每年一次，仅需域名费用', '托管', '无每月服务器费用',
 '示例记录。输入您的店名或公司名试试看。'],
'ja': ['私たちについて', 'つくるのは私たち、サイトはお客様のものです。',
 'EY Studios は、お店や会社のサイトを制作する4人のチームです。最初のご相談から公開まですべて私たちが担当し、遠方のお客様ともリモートで進めます。',
 'ドメインは御社のお名前で登録します。サイトはずっとお客様のものです。', '料金と作業範囲は、着手前に書面でお渡しします。',
 'Google で1位になるとはお約束しません。技術の土台をきちんとつくります。', '公開後に変更が必要になったら、ご連絡いただくだけで大丈夫です。',
 'ドメイン登録', '登録者', 'ドメイン', 'yourbusiness.com', '更新', '年に1回、ドメイン費用のみ', 'ホスティング', '毎月のサーバー費用なし',
 '登録の例です。店名・会社名を入力してお試しください。'],
}
R = '/home/user/emreyukseltr.github.io/'
for l, v in T.items():
    assert len(v) == len(K), (l, len(v))
    p = R + 'media/dil/%s.js' % l
    s = open(p, encoding='utf-8').read(); i = s.index('.' + l + '=') + len(l) + 2
    d = json.loads(s[i:].rstrip().rstrip(';')); d['n'].update(dict(zip(K, v)))
    open(p, 'w', encoding='utf-8').write(s[:i] + json.dumps(d, ensure_ascii=False, indent=1) + ';\n')

# ---- Belge deseni: dalga şeridi ve dönen gül (elle hesaplanmış eğriler) ----
def f(x): return ('%.1f' % x).rstrip('0').rstrip('.').replace('-0', '-0') if abs(x) >= .05 else '0'
def dalga(P, A, faz, W):
    """W genişliğinde, P periyotlu sinüs; çeyrek dalgalar hazır Bezier yaklaşığıyla"""
    q = P / 4; o = ''; x = -P + faz * P; y0 = 6
    k1, k2 = .5122866 / 1.5707963, 1.0023137 / 1.5707963
    o = 'M%s %s' % (f(x), f(y0))
    for n in range(int((W + 2 * P) / q)):
        s = [(0, -1, 0), (1, 0, 0), (0, 1, 0), (-1, 0, 0)]
        t = n % 4
        if t == 0: c = (q * k1, -A * .5122866, q * k2, -A, q, -A)
        elif t == 1: c = (q * (1 - k2), 0, q * (1 - k1), A * (1 - .5122866), q, A)
        elif t == 2: c = (q * k1, A * .5122866, q * k2, A, q, A)
        else: c = (q * (1 - k2), 0, q * (1 - k1), -A * (1 - .5122866), q, -A)
        o += 'c' + ' '.join(f(z) for z in c)
    return o
def gul(R0, a, n):
    """r = R0 + a·cos(nθ) kapalı eğrisi, uçtan uca kübik parçalarla"""
    N = 2 * n; h = 2 * math.pi / N
    def p(t): r = R0 + a * math.cos(n * t); return r * math.cos(t), r * math.sin(t)
    def d(t):
        r = R0 + a * math.cos(n * t); rt = -a * n * math.sin(n * t)
        return rt * math.cos(t) - r * math.sin(t), rt * math.sin(t) + r * math.cos(t)
    x, y = p(0); o = 'M%s %s' % (f(x), f(y))
    for i in range(N):
        t0, t1 = i * h, (i + 1) * h; a0, a1 = p(t0), p(t1); d0, d1 = d(t0), d(t1); s = h / 3 * 1.45
        c = (a0[0] + d0[0] * s, a0[1] + d0[1] * s, a1[0] - d1[0] * s, a1[1] - d1[1] * s, a1[0], a1[1])
        o += 'C' + ' '.join(f(z) for z in c)
    return o + 'z'
W, H = 24, 12
yol = lambda faz: dalga(24, 4.6, faz, W)
desen = ''.join('<path d="%s"/>' % yol(z) for z in (0, 1 / 6, 1 / 3, 1 / 2, 2 / 3, 5 / 6))
g1, g2 = gul(34, 9, 9), gul(23, 7, 9)
SVG_KENAR = ('<svg class="hk-g" aria-hidden="true" focusable="false" width="100%" height="100%"><defs>'
  '<pattern id="hkY" width="24" height="12" patternUnits="userSpaceOnUse"><g fill="none" stroke="currentColor" stroke-width=".55">' + desen + '</g></pattern>'
  '<pattern id="hkD" width="24" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(90)"><g fill="none" stroke="currentColor" stroke-width=".55">' + desen + '</g></pattern></defs>'
  '<rect width="100%" height="12" fill="url(#hkY)"/><rect class="alt-k" width="100%" height="12" fill="url(#hkY)"/><rect width="12" height="100%" fill="url(#hkD)"/><rect class="sag-k" width="12" height="100%" fill="url(#hkD)"/></svg>')
tur = lambda kim, n, adim: ''.join('<use href="#%s" transform="rotate(%s)"/>' % (kim, f(i * adim)) for i in range(n))
SVG_MUHUR = ('<svg class="hk-m" viewBox="-46 -46 92 92" aria-hidden="true" focusable="false"><defs><path id="hkG1" d="' + g1 + '"/><path id="hkG2" d="' + g2 + '"/></defs>'
  '<g id="hkG" fill="none" stroke="currentColor" stroke-width=".6">' + tur('hkG1', 5, 8) + tur('hkG2', 5, 8) + '</g>'
  '<circle r="16.5" fill="currentColor"/><text y="5.4" text-anchor="middle" fill="#fff">EY</text></svg>')
SVG_SU = '<svg class="hk-su" viewBox="-46 -46 92 92" aria-hidden="true" focusable="false"><use href="#hkG"/></svg>'

t = dict(zip(K, T['tr']))
BOLUM = '''  <section class="block" id="hakkimizda" aria-labelledby="hk-baslik">
    <div class="wrap hk">
      <div>
        <h2 id="hk-baslik" data-i18n="hk_b">%(hk_b)s</h2>
        <p class="sub" data-i18n="hk_p">%(hk_p)s</p>
        <ul class="hk-l">
          <li data-i18n="hk_1">%(hk_1)s</li>
          <li data-i18n="hk_2">%(hk_2)s</li>
          <li data-i18n="hk_3">%(hk_3)s</li>
          <li data-i18n="hk_4">%(hk_4)s</li>
        </ul>
      </div>
      <div>
        <div class="hk-b" id="hkB" role="group" aria-labelledby="hkK">
          ''' % t + SVG_KENAR + '''
          ''' + SVG_SU + '''
          <div class="hk-u"><h3 id="hkK" data-i18n="hk_k">%(hk_k)s</h3>''' % t + SVG_MUHUR + '''</div>
          <dl>
            <div class="hk-s"><dt><label for="hkAd" data-i18n="hk_s">%(hk_s)s</label></dt><dd><input id="hkAd" type="text" maxlength="40" autocomplete="organization" autocapitalize="words" spellcheck="false" enterkeyhint="done" data-ph="dm_adp" placeholder="İşletmenizin adı"></dd></div>
            <div class="hk-a"><dt data-i18n="hk_a">%(hk_a)s</dt><dd dir="ltr"><span id="hkD0" data-i18n="hk_d">%(hk_d)s</span><span id="hkD1" hidden></span></dd></div>
            <div><dt data-i18n="hk_y">%(hk_y)s</dt><dd data-i18n="hk_yv">%(hk_yv)s</dd></div>
            <div><dt data-i18n="hk_h">%(hk_h)s</dt><dd data-i18n="hk_hv">%(hk_hv)s</dd></div>
          </dl>
        </div>
        <p class="hk-n" data-i18n="hk_n">%(hk_n)s</p>
      </div>
    </div>
  </section>
''' % t

STIL = '''
  /* Hakkımızda: solda ekip ve sözler, sağda alan adı kaydı (belge deseni SVG, ad kutusuyla aynı adı kullanır) */
  .hk { display: grid; gap: 2.4rem; }
  .hk > * { min-width: 0; }
  .hk .sub { margin-bottom: 1.6rem; }
  .hk-l { list-style: none; margin: 0; padding: 0; display: grid; gap: .85rem; }
  .hk-l li { position: relative; padding-inline-start: 1.9rem; line-height: 1.5; }
  .hk-l li::before { content: ""; position: absolute; inset-inline-start: .15rem; top: .42em; width: .82rem; height: .42rem; border: solid var(--accent); border-width: 0 0 2px 2px; transform: rotate(-45deg); }
  .hk-b { position: relative; isolation: isolate; overflow: hidden; overflow: clip; background: #FCFCFF; color: #0C1020; border-radius: 5px; padding: 2.1rem 1.8rem 1.6rem; box-shadow: 0 1px 0 rgba(12,16,32,.1), 0 22px 44px -26px rgba(12,16,60,.45); }
  .hk-g { position: absolute; inset: 0; z-index: -1; color: #2B3DF5; }
  .hk-g .alt-k { transform: translateY(calc(100% - 12px)); }
  .hk-g .sag-k { transform: translateX(calc(100% - 12px)); }
  .hk-su { position: absolute; z-index: -1; width: 24rem; right: -5rem; bottom: -8rem; color: #2B3DF5; opacity: .13; }
  .hk-u { display: flex; align-items: flex-start; justify-content: space-between; gap: 1rem; margin-bottom: .6rem; }
  .hk-u h3 { margin: .5rem 0 0; font: 600 clamp(1.35rem, 2.2vw, 1.7rem)/1.2 var(--display); letter-spacing: -.02em; }
  .hk-m { flex: none; width: 5.6rem; height: 5.6rem; margin: -.3rem -.3rem 0 0; color: #2B3DF5; transition: transform .55s cubic-bezier(.2, 1.7, .4, 1); }
  .hk-b.on .hk-m { transform: rotate(-16deg); }
  .hk-m text { font: 600 15px var(--display); letter-spacing: -.04em; }
  .hk-b dl { margin: 0; display: grid; gap: .7rem; }
  .hk-b dl > div { display: grid; grid-template-columns: minmax(6.6rem, .42fr) minmax(0, 1fr); gap: .1rem 1rem; align-items: baseline; }
  .hk-b dt { color: #4B546A; font-size: .97rem; line-height: 1.35; }
  .hk-b dd { margin: 0; font-weight: 550; line-height: 1.35; overflow-wrap: anywhere; }
  .hk-b .hk-s { grid-template-columns: minmax(0, 1fr); margin-bottom: .3rem; }
  .hk-b input { width: 100%; min-height: 54px; padding: .2rem 0; border: 0; border-bottom: 2px dotted #7E88B0; border-radius: 0; background: none; color: #2B3DF5; font: 600 clamp(1.5rem, 2.7vw, 2.1rem)/1.2 var(--display); letter-spacing: -.02em; }
  .hk-b input::placeholder { color: #8A93B8; opacity: 1; }
  .hk-b input:focus { outline: none; border-bottom: 2px solid #2B3DF5; }
  .hk-a dd { font: 600 1.2rem/1.35 var(--display); letter-spacing: -.01em; text-align: start; }
  [dir="rtl"] .hk-a dd { text-align: right; }
  .hk-n { margin: .9rem 0 0; color: var(--muted); font-size: .95rem; line-height: 1.45; }
  .hk-b label { display: inline; margin: 0; font: inherit; color: inherit; }
  @media (max-width: 480px) { .hk-b { padding: 1.7rem 1.45rem 1.4rem; } .hk-m { width: 4.7rem; height: 4.7rem; } .hk-b input::placeholder { font-size: 1.25rem; } }
  @media (max-width: 340px) { .hk-b dl > div { grid-template-columns: minmax(0, 1fr); gap: 0; } }
  @media (min-width: 961px) {
    .hk { grid-template-columns: minmax(0, 1fr) minmax(0, 1.04fr); gap: clamp(2.4rem, 6vw, 6rem); align-items: center; }
    .hk .sub { margin-bottom: clamp(1rem, 3svh, 1.9rem); }
    .hk-b { padding: 2.6rem 2.6rem 2.2rem; }
  }
  @media (prefers-reduced-motion: reduce) { .hk-m { transition: none; } }
'''
BETIK_ESKI = '''  g.addEventListener('input', function () { clearTimeout(bek); bek = setTimeout(yaz, 250); });
'''
BETIK = '''  /* Hakkımızda bölümündeki alan adı kaydı aynı adı kullanır */
  var hk = document.getElementById('hkAd'), kb = document.getElementById('hkB'), d0 = document.getElementById('hkD0'), d1 = document.getElementById('hkD1');
  function kayit() {
    if (!hk) return;
    var a = ad(), s = a.replace(/[ıİI]/g, 'i').replace(/ß/g, 'ss').replace(/ł/gi, 'l').replace(/ø/gi, 'o').replace(/[əƏ]/g, 'e');
    if (s.normalize) s = s.normalize('NFD');
    s = s.toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 28);
    if (hk !== document.activeElement) hk.value = a;
    kb.classList.toggle('on', !!a);
    d1.textContent = s + (document.documentElement.lang === 'tr' ? '.com.tr' : '.com');
    d1.hidden = s.length < 2; d0.hidden = !d1.hidden;
  }
  if (hk) {
    hk.addEventListener('input', function () { g.value = hk.value; kayit(); clearTimeout(bek); bek = setTimeout(yaz, 250); });
    hk.addEventListener('blur', yaz);
    hk.addEventListener('keydown', function (e) { if (e.key === 'Enter') hk.blur(); });
  }
'''
p = R+'araclar/ana/kaynak.html'; s = open(p, encoding='utf-8', newline='').read()
# bölüm
if 'id="hakkimizda"' in s:
    a = s.index('  <section class="block" id="hakkimizda"'); b = s.index('  </section>\n', a) + len('  </section>\n'); s = s[:a] + BOLUM + s[b:]
else:
    a = s.index('  <section class="block" id="sss"'); s = s[:a] + BOLUM + '\n' + s[a:]
    s = s.replace('<section class="block" id="sss"', '<section class="block alt" id="sss"', 1).replace('<section class="block alt" id="sektorler"', '<section class="block" id="sektorler"', 1)
# stil
B0, B1 = '\n  /* Hakkımızda: solda', '\n  /* Sohbet balonları gerçek'
if B0 in s: a = s.index(B0); s = s[:a] + s[s.index(B1, a):]
a = s.index(B1); s = s[:a] + STIL + s[a:]
# betik
a = s.find('  /* Hakkımızda bölümündeki alan adı kaydı')
if a > 0: b = s.index(BETIK_ESKI, a); s = s[:a] + s[b:]
assert s.count(BETIK_ESKI) == 1
s = s.replace(BETIK_ESKI, BETIK + BETIK_ESKI)
if 'kayit();\n    var a = ad(), t' not in s:
    s = s.replace("  window.eyAdYaz = function () {\n    var a = ad(), t", "  window.eyAdYaz = function () {\n    kayit();\n    var a = ad(), t")
    s = s.replace("  try { g.value = sessionStorage.getItem('ey-ad') || ''; } catch (e) {}\n  if (ad()) yaz();", "  try { g.value = sessionStorage.getItem('ey-ad') || ''; } catch (e) {}\n  if (ad()) yaz(); else kayit();")
# menüler
if 'href="#hakkimizda"' not in s:
    s = s.replace('      <a href="#projeler" data-i18n="nav5">Projeler</a>\n', '      <a href="#projeler" data-i18n="nav5">Projeler</a>\n      <a href="#hakkimizda" data-i18n="hk">Hakkımızda</a>\n', 1)
    s = s.replace('        <a href="#analiz" data-an="nav">Analiz</a>\n        <a href="#iletisim" class="mcta"', '        <a href="#analiz" data-an="nav">Analiz</a>\n        <a href="#hakkimizda" data-i18n="hk">Hakkımızda</a>\n        <a href="#iletisim" class="mcta"', 1)
# yapısal veri
if 'numberOfEmployees' not in s:
    s = s.replace('  "founder": { "@type": "Person", "name": "Emre Yüksel" },\n', '  "founder": { "@type": "Person", "name": "Emre Yüksel" },\n  "numberOfEmployees": { "@type": "QuantitativeValue", "value": 7 },\n', 1)
s = re.sub(r"eyDV\s*=\s*'\d+'", lambda m: m.group(0)[:m.group(0).index("'")] + "'10'", s, count=1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('bölüm', len(BOLUM), 'desen', len(SVG_KENAR), 'mühür', len(SVG_MUHUR), 'sayfa', len(s.encode()))
print(s.count('href="#hakkimizda"'), 'bağlantı', re.findall(r"eyDV\s*=\s*'\d+'", s))
