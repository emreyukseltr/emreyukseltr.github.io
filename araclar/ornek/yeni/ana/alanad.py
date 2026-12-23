# Hakkımızda kartındaki alan adı sorgusu: 20 dil metni, işaretleme, stil, betik ve yasal metin cümlesi.
# python3 alanad.py  → tekrar çalıştırılabilir; sonra index.html'de eyDV, media/dil/sayfa.js'de V ve yasal sayfalarda ?v= artırılır.
import json, re
R = '/home/user/emreyukseltr.github.io/'
K = ['hk_n', 'hk_c', 'hk_c1', 'hk_c2', 'hk_c3', 'hk_c4', 'hk_c5']
# not, düğme, boşta, alınmış, bakılamadı, teklif bağlantısı, sorgu sürüyor | yasal cümle
T = {
'tr': ['Sorgu Google’ın açık DNS servisiyle yapılır, kesin sonuç kayıt sırasında netleşir. .av.tr yalnız avukatlara, .dr.tr yalnız hekimlere verilir.', 'Alan adı boşta mı, bakın', 'boşta görünüyor', 'alınmış', 'şu an bakılamadı', 'Bu adla teklif isteyin', 'bakılıyor', 'Hakkımızda bölümündeki alan adı sorgusu da yalnızca düğmeye bastığınızda, yazdığınız addan oluşan alan adını Google Public DNS hizmetine sorar.'],
'en': ['The check uses Google’s public DNS service. The final answer comes at registration.', 'Check if it’s available', 'looks available', 'taken', 'couldn’t check right now', 'Request a quote with this name', 'checking', 'The domain check in the About us section also queries Google Public DNS for the domain formed from the name you typed, only when you press the button.'],
'de': ['Die Abfrage läuft über den öffentlichen DNS-Dienst von Google. Endgültig klärt es sich bei der Registrierung.', 'Prüfen, ob sie frei ist', 'scheint frei zu sein', 'vergeben', 'derzeit nicht prüfbar', 'Mit diesem Namen anfragen', 'wird geprüft', 'Auch die Domainprüfung im Abschnitt „Über uns“ fragt die aus Ihrem Namen gebildete Domain bei Google Public DNS ab, und zwar nur, wenn Sie auf die Schaltfläche klicken.'],
'nl': ['De controle loopt via de openbare DNS-dienst van Google. Zekerheid krijgt u bij de registratie.', 'Controleer of deze vrij is', 'lijkt vrij', 'bezet', 'nu niet te controleren', 'Offerte met deze naam', 'wordt gecontroleerd', 'Ook de domeincontrole in het onderdeel Over ons vraagt het domein dat uit uw ingevoerde naam is gevormd op bij Google Public DNS, alleen wanneer u op de knop drukt.'],
'fr': ['La vérification passe par le service DNS public de Google. La réponse définitive vient à l’enregistrement.', 'Vérifier la disponibilité', 'semble libre', 'déjà pris', 'vérification impossible', 'Demander un devis avec ce nom', 'vérification', 'La vérification de domaine de la rubrique À propos interroge elle aussi Google Public DNS, avec le domaine formé à partir du nom saisi, uniquement lorsque vous appuyez sur le bouton.'],
'it': ['Il controllo usa il servizio DNS pubblico di Google. La conferma definitiva arriva con la registrazione.', 'Controlli se è libero', 'sembra libero', 'occupato', 'ora non verificabile', 'Chieda un preventivo con questo nome', 'controllo in corso', 'Anche il controllo del dominio nella sezione Chi siamo interroga Google Public DNS con il dominio ricavato dal nome inserito, solo quando preme il pulsante.'],
'es': ['La consulta usa el servicio DNS público de Google. La confirmación definitiva llega al registrarlo.', 'Compruebe si está libre', 'parece libre', 'ocupado', 'no se pudo comprobar', 'Pida presupuesto con este nombre', 'comprobando', 'La consulta de dominio de la sección Sobre nosotros también pregunta a Google Public DNS por el dominio formado con el nombre que escribe, solo cuando pulsa el botón.'],
'pt': ['A verificação usa o serviço DNS público da Google. A confirmação final chega no registo.', 'Verifique se está livre', 'parece livre', 'ocupado', 'não foi possível verificar', 'Peça orçamento com este nome', 'a verificar', 'A verificação de domínio na secção Sobre nós também consulta o Google Public DNS com o domínio formado a partir do nome que escreveu, apenas quando carrega no botão.'],
'pl': ['Sprawdzamy przez publiczną usługę DNS Google. Ostateczna odpowiedź zapada przy rejestracji.', 'Sprawdź, czy jest wolna', 'wygląda na wolną', 'zajęta', 'nie udało się sprawdzić', 'Poproś o ofertę z tą nazwą', 'sprawdzanie', 'Sprawdzanie domeny w sekcji O nas również wysyła do Google Public DNS zapytanie o domenę utworzoną z wpisanej nazwy, wyłącznie po naciśnięciu przycisku.'],
'ro': ['Verificarea folosește serviciul DNS public Google. Răspunsul final vine la înregistrare.', 'Verificați dacă este liber', 'pare liber', 'ocupat', 'nu s-a putut verifica', 'Cereți ofertă cu acest nume', 'se verifică', 'Și verificarea domeniului din secțiunea Despre noi întreabă Google Public DNS despre domeniul format din numele introdus, doar când apăsați butonul.'],
'bg': ['Проверката е през публичната DNS услуга на Google. Окончателно става ясно при регистрацията.', 'Проверете дали е свободен', 'изглежда свободен', 'зает', 'в момента не може да се провери', 'Поискайте оферта с това име', 'проверява се', 'Проверката на домейн в раздел „За нас“ също изпраща към Google Public DNS домейна, съставен от въведеното име, само когато натиснете бутона.'],
'el': ['Ο έλεγχος γίνεται με τη δημόσια υπηρεσία DNS της Google. Η οριστική απάντηση δίνεται στην καταχώριση.', 'Δείτε αν είναι ελεύθερο', 'φαίνεται ελεύθερο', 'κατειλημμένο', 'δεν ελέγχθηκε τώρα', 'Ζητήστε προσφορά με αυτό το όνομα', 'γίνεται έλεγχος', 'Και ο έλεγχος domain στην ενότητα «Σχετικά με εμάς» ρωτά το Google Public DNS για το domain που σχηματίζεται από το όνομα που γράψατε, μόνο όταν πατήσετε το κουμπί.'],
'sv': ['Kontrollen görs via Googles öppna DNS-tjänst. Det slutliga beskedet kommer vid registreringen.', 'Se om den är ledig', 'verkar ledig', 'upptagen', 'kunde inte kontrolleras nu', 'Begär offert med det här namnet', 'kontrolleras', 'Även domänkontrollen i avsnittet Om oss frågar Google Public DNS om den domän som bildas av namnet du skrev, bara när du trycker på knappen.'],
'ru': ['Проверка идёт через открытый DNS-сервис Google. Окончательно всё выяснится при регистрации.', 'Проверьте, свободен ли он', 'похоже, свободен', 'занят', 'сейчас не удалось проверить', 'Запросить смету с этим именем', 'проверяем', 'Проверка домена в разделе «О нас» также отправляет в Google Public DNS домен, составленный из введённого имени, только когда вы нажимаете кнопку.'],
'uk': ['Перевірка йде через відкритий DNS-сервіс Google. Остаточно все з’ясується під час реєстрації.', 'Перевірте, чи він вільний', 'схоже, вільний', 'зайнятий', 'зараз не вдалося перевірити', 'Запитати пропозицію з цією назвою', 'перевіряємо', 'Перевірка домену в розділі «Про нас» також надсилає до Google Public DNS домен, утворений із введеної назви, лише коли ви натискаєте кнопку.'],
'az': ['Yoxlama Google-un açıq DNS xidməti ilə aparılır. Dəqiq nəticə qeydiyyat zamanı bilinir.', 'Boş olub-olmadığına baxın', 'boş görünür', 'tutulub', 'hazırda yoxlanmadı', 'Bu adla təklif istəyin', 'yoxlanılır', 'Haqqımızda bölməsindəki domen sorğusu da yalnız düyməni basdığınız zaman yazdığınız addan yaranan domeni Google Public DNS xidmətindən soruşur.'],
'ja': ['Google の公開 DNS サービスで確認します。確定するのは登録時です。', '空いているか調べる', '空いているようです', '取得済み', '今は確認できません', 'この名前で見積もりを依頼', '確認中', '「会社概要」のドメイン確認も、ボタンを押したときだけ、入力した名前から作ったドメインを Google Public DNS に問い合わせます。'],
'zh': ['查询使用谷歌公共 DNS 服务，最终结果以注册时为准。', '查看域名是否可用', '似乎可用', '已被注册', '暂时无法查询', '用此名称索取报价', '查询中', '“关于我们”部分的域名查询也只在您点击按钮时，向 Google Public DNS 查询由您输入的名称组成的域名。'],
'ar': ['يتم الفحص عبر خدمة DNS العامة من Google، والنتيجة النهائية تتضح عند التسجيل.', 'تحقق من توفر الاسم', 'يبدو متاحًا', 'محجوز', 'تعذر الفحص الآن', 'اطلب عرض سعر بهذا الاسم', 'جارٍ الفحص', 'كما أن فحص النطاق في قسم «من نحن» يستعلم من Google Public DNS عن النطاق المكوَّن من الاسم الذي كتبته، وذلك فقط عند الضغط على الزر.'],
'fa': ['بررسی با سرویس DNS عمومی گوگل انجام می‌شود و نتیجهٔ قطعی هنگام ثبت مشخص می‌شود.', 'ببینید دامنه آزاد است یا نه', 'به نظر آزاد است', 'ثبت شده', 'فعلاً بررسی نشد', 'درخواست قیمت با این نام', 'در حال بررسی', 'بررسی دامنه در بخش «دربارهٔ ما» نیز فقط وقتی دکمه را بزنید، دامنهٔ ساخته‌شده از نامی را که نوشته‌اید از Google Public DNS می‌پرسد.'],
}
assert len(T) == 20 and all(len(v) == 8 for v in T.values())
# resmî kayıt kütüğü (RDAP): not, kesin boşta, yasal ek cümle
E = {
'tr': ['.com, .net ve .org sonucu kesindir, resmî kayıt kütüğünden alınır. .tr uzantılarında kesin sonuç kayıt sırasında belli olur. .av.tr yalnız avukatlara, .dr.tr yalnız hekimlere verilir.', 'boşta', 'Boşta görünen .com, .net ve .org adları ayrıca bu uzantıların resmî kayıt kuruluşlarına (Verisign ve Public Interest Registry, yurt dışında) sorulur.'],
'en': ['Results for .com, .net and .org are definitive and come from the official registry. For the others, the final answer comes at registration.', 'available', 'If a .com, .net or .org name looks available, the official registries of these extensions (Verisign and Public Interest Registry, outside Türkiye) are asked as well.'],
'de': ['Bei .com, .net und .org ist das Ergebnis verbindlich, es kommt aus dem offiziellen Register. Bei den übrigen klärt es sich endgültig bei der Registrierung.', 'frei', 'Scheint eine .com-, .net- oder .org-Domain frei zu sein, werden zusätzlich die offiziellen Register dieser Endungen (Verisign und Public Interest Registry, außerhalb der Türkei) abgefragt.'],
'nl': ['Voor .com, .net en .org is het resultaat definitief: het komt uit het officiële register. Bij de andere krijgt u zekerheid bij de registratie.', 'vrij', 'Lijkt een .com-, .net- of .org-naam vrij, dan worden ook de officiële registers van deze extensies (Verisign en Public Interest Registry, buiten Turkije) geraadpleegd.'],
'fr': ['Pour .com, .net et .org, le résultat est définitif : il vient du registre officiel. Pour les autres, la réponse définitive vient à l’enregistrement.', 'libre', 'Si un nom en .com, .net ou .org semble libre, les registres officiels de ces extensions (Verisign et Public Interest Registry, hors de Turquie) sont également interrogés.'],
'it': ['Per .com, .net e .org il risultato è definitivo: arriva dal registro ufficiale. Per gli altri la conferma arriva con la registrazione.', 'libero', 'Se un nome .com, .net o .org sembra libero, vengono interrogati anche i registri ufficiali di queste estensioni (Verisign e Public Interest Registry, fuori dalla Turchia).'],
'es': ['En .com, .net y .org el resultado es definitivo: viene del registro oficial. En los demás, la confirmación llega al registrarlo.', 'libre', 'Si un nombre .com, .net u .org parece libre, también se consulta a los registros oficiales de esas extensiones (Verisign y Public Interest Registry, fuera de Turquía).'],
'pt': ['Em .com, .net e .org o resultado é definitivo: vem do registo oficial. Nos restantes, a confirmação chega no registo do domínio.', 'livre', 'Se um nome .com, .net ou .org parecer livre, são também consultados os registos oficiais dessas extensões (Verisign e Public Interest Registry, fora da Turquia).'],
'pl': ['Dla .com, .net i .org wynik jest ostateczny, pochodzi z oficjalnego rejestru. Dla pozostałych odpowiedź zapada przy rejestracji.', 'wolna', 'Jeśli nazwa .com, .net lub .org wygląda na wolną, pytamy też oficjalne rejestry tych końcówek (Verisign i Public Interest Registry, poza Turcją).'],
'ro': ['Pentru .com, .net și .org rezultatul este definitiv și vine din registrul oficial. Pentru celelalte, răspunsul final vine la înregistrare.', 'liber', 'Dacă un nume .com, .net sau .org pare liber, sunt întrebate și registrele oficiale ale acestor extensii (Verisign și Public Interest Registry, în afara Turciei).'],
'bg': ['За .com, .net и .org резултатът е окончателен и идва от официалния регистър. За останалите става ясно при регистрацията.', 'свободен', 'Ако име с .com, .net или .org изглежда свободно, се питат и официалните регистри на тези разширения (Verisign и Public Interest Registry, извън Турция).'],
'el': ['Για .com, .net και .org το αποτέλεσμα είναι οριστικό, από το επίσημο μητρώο. Για τα υπόλοιπα, η οριστική απάντηση δίνεται στην καταχώριση.', 'ελεύθερο', 'Αν ένα όνομα .com, .net ή .org φαίνεται ελεύθερο, ερωτώνται και τα επίσημα μητρώα αυτών των καταλήξεων (Verisign και Public Interest Registry, εκτός Τουρκίας).'],
'sv': ['För .com, .net och .org är resultatet slutgiltigt och kommer från det officiella registret. För övriga kommer beskedet vid registreringen.', 'ledig', 'Om ett .com-, .net- eller .org-namn verkar ledigt tillfrågas även de officiella registren för dessa toppdomäner (Verisign och Public Interest Registry, utanför Turkiet).'],
'ru': ['Для .com, .net и .org результат точный: он взят из официального реестра. Для остальных всё окончательно выяснится при регистрации.', 'свободен', 'Если имя в зоне .com, .net или .org кажется свободным, запрос отправляется также в официальные реестры этих зон (Verisign и Public Interest Registry, за пределами Турции).'],
'uk': ['Для .com, .net і .org результат точний: він з офіційного реєстру. Для решти все остаточно з’ясується під час реєстрації.', 'вільний', 'Якщо ім’я в зоні .com, .net або .org здається вільним, запит надсилається також до офіційних реєстрів цих зон (Verisign і Public Interest Registry, за межами Туреччини).'],
'az': ['.com, .net və .org üçün nəticə dəqiqdir, rəsmi reyestrdən alınır. Digərlərində dəqiq nəticə qeydiyyat zamanı bilinir.', 'boşdur', 'Boş görünən .com, .net və .org adları bu uzantıların rəsmi reyestrlərindən də (Verisign və Public Interest Registry, Türkiyədən kənarda) soruşulur.'],
'ja': ['.com、.net、.org は公式レジストリに照会した確定結果です。その他は登録時に確定します。', '空いています', '空いているように見える .com、.net、.org の名前は、これらの公式レジストリ（Verisign と Public Interest Registry、いずれもトルコ国外）にも照会します。'],
'zh': ['.com、.net 和 .org 的结果来自官方注册局，准确可靠。其他后缀以注册时为准。', '可注册', '如果 .com、.net 或 .org 域名似乎可用，还会向这些后缀的官方注册局（Verisign 和 Public Interest Registry，位于土耳其境外）查询。'],
'ar': ['نتائج ‎.com و‎.net و‎.org نهائية لأنها من السجل الرسمي. أما البقية فتتضح نتيجتها النهائية عند التسجيل.', 'متاح', 'إذا بدا اسم ينتهي بـ ‎.com أو ‎.net أو ‎.org متاحًا، يُستعلم عنه أيضًا لدى السجلات الرسمية لهذه الامتدادات (Verisign وPublic Interest Registry، خارج تركيا).'],
'fa': ['نتیجهٔ ‎.com، ‎.net و ‎.org قطعی است و از مرجع رسمی ثبت گرفته می‌شود. برای بقیه، نتیجهٔ قطعی هنگام ثبت مشخص می‌شود.', 'آزاد است', 'اگر نامی با ‎.com، ‎.net یا ‎.org آزاد به نظر برسد، از مراجع رسمی ثبت این پسوندها (Verisign و Public Interest Registry، خارج از ترکیه) نیز پرسیده می‌شود.'],
}
assert E.keys() == T.keys()
for l, v in T.items():
    p = R + f'media/dil/{l}.js'; s = open(p, encoding='utf-8').read(); i = s.index('.' + l + '=') + len(l) + 2
    d = json.loads(s[i:].rstrip().rstrip(';')); d['n'].update(dict(zip(K, v)), hk_n=E[l][0], hk_c6=E[l][1])
    open(p, 'w', encoding='utf-8').write(s[:i] + json.dumps(d, ensure_ascii=False, indent=1) + ';\n')
# yasal metinler: "Google Public DNS" geçen maddenin sonuna bir cümle
def ekle(s, c, kac=0):
    n = [0]
    def f(m):
        if c in m[0]: n[0] += 1; return m[0]
        if 'Google Public DNS' not in m[0]: return m[0]
        n[0] += 1; return m[1] + m[2].rstrip() + ' ' + c + '</li>'
    return re.sub(r'(<li>)((?:(?!</li>).)*)</li>', f, s, flags=re.S), n[0]
for dosya in ('kvkk.html', 'cerez-politikasi.html'):
    s = open(R + dosya, encoding='utf-8').read(); s, n = ekle(s, T['tr'][7]); s, n = ekle(s, E['tr'][2]); print(dosya, n); open(R + dosya, 'w', encoding='utf-8').write(s)
for l in T:
    if l == 'tr': continue
    p = R + f'media/dil/yasal-{l}.js'; s = open(p, encoding='utf-8').read(); s, n = ekle(s, T[l][7].replace('"', '\\"')); s, n = ekle(s, E[l][2].replace('"', '\\"')); print(l, n, end=' '); open(p, 'w', encoding='utf-8').write(s)
# sayfa
p = R+'araclar/ana/kaynak.html'; s = open(p, encoding='utf-8').read()
t = T['tr']
s = re.sub(r'            <div class="hk-a"><dt data-i18n="hk_a">.*?</dd></div>\n', '', s, flags=re.S)
def satir(i): return f'<li id="hkL{i}"><b dir="ltr"></b> <span class="hk-r"><i data-r="0" data-i18n="hk_c5">{t[6]}</i><i data-r="1" data-i18n="hk_c1">{t[2]}</i><i data-r="2" data-i18n="hk_c2">{t[3]}</i><i data-r="3" data-i18n="hk_c3">{t[4]}</i><i data-r="4" data-i18n="hk_c6">{E['tr'][1]}</i></span></li>'
A = f'''            <div class="hk-a"><dt data-i18n="hk_a">Alan adı</dt><dd><span id="hkD0" dir="ltr" data-i18n="hk_d">isletmeniz.com.tr</span><b id="hkN" dir="ltr" hidden></b><ul id="hkL" aria-live="polite" hidden>{''.join(satir(i) for i in range(6))}</ul></dd></div>
'''
i = s.index('            <div><dt data-i18n="hk_y">'); s = s[:i] + A + s[i:]
s = re.sub(r'          <p class="hk-t">.*?</p>\n', '', s, flags=re.S)
i = s.index('        </div>\n        <p class="hk-n"'); s = s[:i] + f'          <p class="hk-t"><button type="button" class="btn" id="hkC" data-i18n="hk_c">{t[1]}</button><a class="btn" id="hkT" href="#iletisim" data-i18n="hk_c4" hidden>{t[5]}</a></p>\n' + s[i:]
s = re.sub(r'(<p class="hk-n" data-i18n="hk_n">).*?(</p>)', lambda m: m[1] + E['tr'][0] + m[2], s)
CSS = '''  /* Alan adı sorgusu */
  .hk-b dl > .hk-a.var { grid-template-columns: minmax(0, 1fr); gap: .15rem; }
  .hk-a #hkN { font-weight: 600; }
  .hk-a ul { list-style: none; margin: .55rem 0 .35rem; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .5rem; }
  .hk-a li { display: grid; align-content: start; padding: .5rem .7rem .55rem; border: 1px solid #CDD3EE; border-radius: 6px; background: #FCFCFF; }
  .hk-a li[data-s="1"], .hk-a li[data-s="4"] { border-color: #0B6B3A; }
  @media (max-width: 480px) { .hk-a ul { grid-template-columns: repeat(2, minmax(0, 1fr)); } .hk-a li { padding-inline: .55rem .3rem; } .hk-a .hk-r { font-size: .84rem; } }
  @media (min-width: 481px) {
    .hk-b dl > .hk-a.var { grid-template-columns: minmax(6.6rem, .42fr) minmax(0, 1fr); gap: .1rem 1rem; }
    .hk-a.var dd { display: contents; } .hk-a.var #hkN { font: 600 1.2rem/1.35 var(--display); letter-spacing: -.01em; overflow-wrap: anywhere; } .hk-a.var ul { grid-column: 1 / -1; font: 600 1.15rem/1.3 var(--display); }
  }
  @media (min-width: 961px) and (max-height: 879px) {
    .hk-b { padding: 1.7rem 1.7rem 1.5rem !important; } .hk-b dl { gap: .45rem; } .hk-m { width: 4.4rem; height: 4.4rem; } .hk-u { margin-bottom: 0; }
    .hk-a li { padding: .32rem .6rem .38rem; } .hk-a .hk-r { font-size: .84rem; line-height: 1.25; } .hk-t { margin-top: .9rem; } .hk-n { margin-top: .7rem; font-size: .9rem; }
  }
  .hk-a li b { font-weight: 600; min-width: 0; overflow-wrap: anywhere; }
  .hk-r { font: 550 .9rem/1.35 var(--body); letter-spacing: 0; color: #4B546A; }
  .hk-r i { display: none; font-style: normal; }
  .hk-a li[data-s="0"] [data-r="0"], .hk-a li[data-s="1"] [data-r="1"], .hk-a li[data-s="2"] [data-r="2"], .hk-a li[data-s="3"] [data-r="3"], .hk-a li[data-s="4"] [data-r="4"] { display: inline; }
  .hk-a li:is([data-s="1"], [data-s="4"]) .hk-r { color: #0B6B3A; } .hk-a li:is([data-s="1"], [data-s="4"]) .hk-r::before { content: ""; display: inline-block; width: .72em; height: .36em; margin-inline-end: .45em; border: solid currentColor; border-width: 0 0 2px 2px; transform: translateY(-.22em) rotate(-45deg); }
  .hk-a li[data-s="2"] b { color: #6A7288; text-decoration: line-through; text-decoration-thickness: 1.5px; }
  .hk-t { margin: 1.3rem 0 0; } .hk-t [hidden] { display: none; }
  .hk-t .btn { background: #2B3DF5; color: #fff; border-color: #2B3DF5; } .hk-t .btn:hover { background: #1B2BD0; border-color: #1B2BD0; }
  .hk-b.bas .hk-m { animation: hkBas .5s cubic-bezier(.2, .9, .3, 1.2); }
  @keyframes hkBas { 0% { transform: rotate(-4deg) scale(1.55); opacity: .15; } 55% { transform: rotate(-16deg) scale(.93); opacity: 1; } 100% { transform: rotate(-16deg) scale(1); } }
  @media (prefers-reduced-motion: reduce) { .hk-b.bas .hk-m { animation: none; } }

'''
s = re.sub(r'  /\* Alan adı sorgusu \*/.*?(?=  /\* Sohbet balonları)', '', s, flags=re.S)
s = re.sub(r"  \[dir=\"rtl\"\] \.hk-a dd \{ text-align: right; \}\n", '', s)
s = re.sub(r'\.hk-a dd \{ font: 600 1\.2rem/1\.35 var\(--display\); letter-spacing: -\.01em; text-align: start; \}', '.hk-a dd { font: 600 1.2rem/1.35 var(--display); letter-spacing: -.01em; }', s)
i = s.index('  /* Sohbet balonları gerçek'); s = s[:i] + CSS + s[i:]
JS = '''  /* Hakkımızda bölümündeki alan adı kaydı aynı adı kullanır; sorgu yalnızca düğmeye basınca Google Public DNS'e gider;
     boşta görünen .com/.net/.org ayrıca resmî kayıt kütüğüne (RDAP) sorulur: 404 = kayıtlı değil (kesin), 200 = kayıtlı. Kütük cevap vermezse DNS sonucu kalır */
  var hk = document.getElementById('hkAd'), kb = document.getElementById('hkB'), d0 = document.getElementById('hkD0'), hn = document.getElementById('hkN'), dl = document.getElementById('hkL'), dc = document.getElementById('hkC'), dt = document.getElementById('hkT'), sL = [], sNo = 0;
  var UZ = { tr: 'com.tr', de: 'de', nl: 'nl', fr: 'fr', it: 'it', es: 'es', pt: 'pt', pl: 'pl', ro: 'ro', bg: 'bg', el: 'gr', sv: 'se', ru: 'ru', uk: 'com.ua', az: 'az', ja: 'jp', zh: 'cn' };
  function kayit() {
    if (!hk) return;
    var a = ad(), s = a.replace(/[ıİI]/g, 'i').replace(/ß/g, 'ss').replace(/ł/gi, 'l').replace(/ø/gi, 'o').replace(/[əƏ]/g, 'e');
    if (s.normalize) s = s.normalize('NFD');
    s = s.toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 28);
    if (hk !== document.activeElement) hk.value = a;
    kb.classList.toggle('on', !!a);
    var u = UZ[document.documentElement.lang], z = u === 'com.tr' ? ['com.tr', 'com', 'net', 'org', 'av.tr', 'dr.tr'] : ['com', u || 'co', 'net', 'org', 'info', 'com.tr'];
    var y = s.length < 2 ? [] : z.map(function (x) { return s + '.' + x; });
    if (y.join() === sL.join()) return;
    sL = y; sNo++; kb.classList.remove('bas');
    z.forEach(function (x, i) { var e = document.getElementById('hkL' + i); e.removeAttribute('data-s'); e.firstChild.textContent = '.' + x; });
    hn.textContent = s; dl.parentNode.parentNode.classList.toggle('var', !!y.length); hn.hidden = dl.hidden = !y.length; d0.hidden = !!y.length; dc.hidden = false; dt.hidden = true;
  }
  function sor(h) {
    return fetch('https://dns.google/resolve?name=' + encodeURIComponent(h) + '&type=NS', { headers: { Accept: 'application/dns-json' } })
      .then(function (r) { return r.json(); }).then(function (j) { return j.Status === 3 ? 1 : j.Status === 0 || j.Status === 2 ? 2 : 3; }).catch(function () { return 3; })
      .then(function (d) { var u = KU[h.slice(h.indexOf('.') + 1)]; return d === 2 || !u ? d : kutuk(u + h, d); });
  }
  var KU = { com: 'https://rdap.verisign.com/com/v1/domain/', net: 'https://rdap.verisign.com/net/v1/domain/', org: 'https://rdap.publicinterestregistry.org/rdap/domain/' };
  function kutuk(a, d) {
    var k = window.AbortController && new AbortController(), t = setTimeout(function () { if (k) k.abort(); }, 7000);
    return fetch(a, k ? { signal: k.signal } : {}).then(function (r) { clearTimeout(t); return r.status === 404 ? 4 : r.ok ? 2 : d; }, function () { clearTimeout(t); return d; });
  }
  if (hk) {
    hk.addEventListener('input', function () { g.value = hk.value; kayit(); clearTimeout(bek); bek = setTimeout(yaz, 250); });
    hk.addEventListener('blur', yaz);
    hk.addEventListener('keydown', function (e) { if (e.key === 'Enter') { yaz(); dc.click(); } });
    dc.addEventListener('click', function () {
      if (!sL.length) { hk.focus(); return; }
      var no = ++sNo, l = sL;
      l.forEach(function (h, i) { document.getElementById('hkL' + i).setAttribute('data-s', '0'); });
      Promise.all(l.map(sor)).then(function (c) {
        if (no !== sNo) return;
        c.forEach(function (x, i) { document.getElementById('hkL' + i).setAttribute('data-s', x); });
        if (c.every(function (x) { return x === 3; })) return;
        var bos = c.findIndex(function (x) { return x === 1 || x === 4; }), od = document.activeElement === dc;
        if (bos >= 0) kb.classList.add('bas');
        dt.setAttribute('data-h', l.filter(function (h, i) { return c[i] === 1 || c[i] === 4; }).join(', ')); dc.hidden = true; dt.hidden = false; if (od) dt.focus({ preventScroll: true });
      });
    });
    dt.addEventListener('click', function () {
      var m = document.getElementById('mesaj'), h = dt.getAttribute('data-h'), et = document.querySelector('.hk-a dt').textContent;
      if (m && (!m.value || m.eyHk === m.value)) m.eyHk = m.value = ad() + (h ? '\\n' + et + ': ' + h : '');
    });
  }
'''
i = s.index('  /* Hakkımızda bölümündeki alan adı kaydı'); j = s.index("  g.addEventListener('input'", i); s = s[:i] + JS + s[j:]
open(p, 'w', encoding='utf-8').write(s); print('tamam')
