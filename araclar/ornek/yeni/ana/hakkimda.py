# "Merhaba, ben Emre" bölümü (#hakkimda): 20 dil metni, kartvizit, stil ve betik. (python3 hakkimda.py) Tekrar çalıştırılabilir; ardından node araclar/ana/kur.js.
# Karekod: segno ile https://wa.me/905306284284 (hata düzeltme M); QR değişkeninde hazır durur. Yaş (23) doğum gününde 20 dilde elle güncellenir.
import json, re
R = '/home/user/emreyukseltr.github.io/'
K = ['hm_b', 'hm_1', 'hm_2', 'hm_3', 'hm_w', 'hm_q', 'hm_c']
T = {
'tr': ['Merhaba, ben Emre.',
 '23 yaşındayım, Aydın’da yaşıyorum. EY Studios’u ben kurdum; adındaki E ile Y, adımla soyadımın baş harfleri.',
 'Ben ve üç çalışma arkadaşım, dünyanın her yerindeki işletmelere web sitesi yapıyoruz. Her sayfaya yayına çıkmadan önce kendi telefonumda bakarım, içime sinmeyen ekran baştan yapılır.',
 'WhatsApp’tan yazdığınızda size ben cevap veririm. Siteniz yayına girdikten sonra da bana aynı numaradan ulaşırsınız.',
 'WhatsApp’tan bana yazın', 'Telefonunuzla okutun, WhatsApp’tan bana yazın.', 'Kartı çevirin'],
'en': ['Hello, I’m Emre.',
 'I’m 23 and I live in Aydın, Türkiye. I founded EY Studios; the E and the Y are my initials.',
 'My three colleagues and I make websites for businesses all over the world. Before a page goes live I look at it on my own phone, and any screen I’m not happy with gets redone.',
 'When you write on WhatsApp, I’m the one who answers. Once your site is live, you reach me on the same number.',
 'Write to me on WhatsApp', 'Scan with your phone and write to me on WhatsApp.', 'Turn the card over'],
'de': ['Hallo, ich bin Emre.',
 'Ich bin 23 und lebe in Aydın in der Türkei. EY Studios habe ich gegründet; E und Y sind meine Initialen.',
 'Im Team zu viert erstellen wir Websites für Unternehmen auf der ganzen Welt. Bevor eine Seite online geht, sehe ich sie mir auf meinem eigenen Handy an. Was mich nicht überzeugt, wird neu gemacht.',
 'Wenn Sie per WhatsApp schreiben, antworte ich Ihnen selbst. Auch nach dem Start erreichen Sie mich unter derselben Nummer.',
 'Per WhatsApp schreiben', 'Mit dem Handy scannen und mir auf WhatsApp schreiben.', 'Karte umdrehen'],
'nl': ['Hallo, ik ben Emre.',
 'Ik ben 23 en woon in Aydın, Turkije. Ik heb EY Studios opgericht; de E en de Y zijn mijn initialen.',
 'Met drie collega’s maak ik websites voor bedrijven over de hele wereld. Voordat een pagina online gaat, bekijk ik die op mijn eigen telefoon. Wat me niet bevalt, wordt opnieuw gemaakt.',
 'Als u via WhatsApp schrijft, krijgt u antwoord van mij. Ook als uw site online staat, bereikt u mij op hetzelfde nummer.',
 'Schrijf me via WhatsApp', 'Scan met uw telefoon en schrijf me via WhatsApp.', 'Draai het kaartje om'],
'fr': ['Bonjour, je suis Emre.',
 'J’ai 23 ans et je vis à Aydın, en Turquie. J’ai fondé EY Studios ; le E et le Y sont mes initiales.',
 'Avec trois collègues, je crée des sites web pour des entreprises du monde entier. Avant la mise en ligne, je regarde chaque page sur mon propre téléphone, et ce qui ne me convainc pas est refait.',
 'Quand vous écrivez sur WhatsApp, c’est moi qui vous réponds. Une fois votre site en ligne, vous me joignez au même numéro.',
 'M’écrire sur WhatsApp', 'Scannez avec votre téléphone et écrivez-moi sur WhatsApp.', 'Retourner la carte'],
'es': ['Hola, soy Emre.',
 'Tengo 23 años y vivo en Aydın, Turquía. Fundé EY Studios; la E y la Y son mis iniciales.',
 'Con tres colegas hago sitios web para empresas de todo el mundo. Antes de publicar una página la reviso en mi propio teléfono, y lo que no me convence se rehace.',
 'Si escribe por WhatsApp, le respondo yo. Con su sitio ya publicado, me encuentra en el mismo número.',
 'Escríbame por WhatsApp', 'Escanee con su teléfono y escríbame por WhatsApp.', 'Girar la tarjeta'],
'it': ['Buongiorno, sono Emre.',
 'Ho 23 anni e vivo ad Aydın, in Turchia. Ho fondato EY Studios; la E e la Y sono le mie iniziali.',
 'Con tre colleghi realizzo siti web per aziende di tutto il mondo. Prima della pubblicazione guardo ogni pagina sul mio telefono, e ciò che non mi convince viene rifatto.',
 'Se scrive su WhatsApp, Le rispondo io. Anche dopo la pubblicazione del sito mi trova allo stesso numero.',
 'Mi scriva su WhatsApp', 'Inquadri il codice con il telefono e mi scriva su WhatsApp.', 'Giri il biglietto'],
'pt': ['Olá, meu nome é Emre.',
 'Tenho 23 anos e moro em Aydın, na Turquia. Fundei a EY Studios; o E e o Y são as minhas iniciais.',
 'Com três colegas, faço sites para empresas do mundo todo. Antes da publicação, vejo cada página no meu próprio celular, e o que não me convence é refeito.',
 'Quando você escreve no WhatsApp, quem responde sou eu. Com o site no ar, você continua falando comigo no mesmo número.',
 'Escreva para mim no WhatsApp', 'Escaneie com o celular e escreva para mim no WhatsApp.', 'Virar o cartão'],
'ro': ['Bună ziua, sunt Emre.',
 'Am 23 de ani și locuiesc în Aydın, Turcia. Am fondat EY Studios; E și Y sunt inițialele mele.',
 'Împreună cu trei colegi fac site-uri pentru firme din toată lumea. Înainte de publicare mă uit la fiecare pagină pe telefonul meu, iar ce nu mă convinge se reface.',
 'Când scrieți pe WhatsApp, vă răspund eu. Și după publicarea site-ului mă găsiți la același număr.',
 'Scrieți-mi pe WhatsApp', 'Scanați cu telefonul și scrieți-mi pe WhatsApp.', 'Întoarceți cartea de vizită'],
'pl': ['Dzień dobry, jestem Emre.',
 'Mam 23 lata i mieszkam w Aydın w Turcji. EY Studios to moje studio; E i Y to moje inicjały.',
 'W czteroosobowym zespole tworzymy strony internetowe dla firm z całego świata. Każdą stronę przed publikacją oglądam na własnym telefonie, a to, co mnie nie przekonuje, powstaje od nowa.',
 'Na wiadomości na WhatsAppie odpowiadam osobiście. Po publikacji strony jestem pod tym samym numerem.',
 'Proszę napisać na WhatsAppie', 'Kod do zeskanowania telefonem: mój WhatsApp.', 'Druga strona wizytówki'],
'sv': ['Hej, jag heter Emre.',
 'Jag är 23 och bor i Aydın, Turkiet. Jag har grundat EY Studios; E och Y är mina initialer.',
 'Tillsammans med tre kollegor gör jag webbplatser för företag över hela världen. Innan en sida publiceras tittar jag på den i min egen telefon, och det jag inte är nöjd med görs om.',
 'När ni skriver på WhatsApp är det jag som svarar. När webbplatsen är publicerad når ni mig på samma nummer.',
 'Skriv till mig på WhatsApp', 'Skanna med telefonen och skriv till mig på WhatsApp.', 'Vänd på kortet'],
'ru': ['Здравствуйте, меня зовут Эмре.',
 'Мне 23 года, я живу в Айдыне, Турция. EY Studios — моя студия; E и Y — мои инициалы.',
 'Вместе с тремя коллегами я делаю сайты для бизнеса по всему миру. Перед запуском смотрю каждую страницу на своём телефоне, а то, что меня не устраивает, переделываем.',
 'Когда вы пишете в WhatsApp, отвечаю я. После запуска сайта я на связи по тому же номеру.',
 'Написать мне в WhatsApp', 'Отсканируйте телефоном и напишите мне в WhatsApp.', 'Перевернуть визитку'],
'uk': ['Вітаю, мене звати Емре.',
 'Мені 23 роки, я живу в Айдині, Туреччина. EY Studios — моя студія; E та Y — мої ініціали.',
 'Разом із трьома колегами я роблю сайти для бізнесу в усьому світі. Перед запуском переглядаю кожну сторінку на власному телефоні, а те, що мене не влаштовує, переробляємо.',
 'Коли ви пишете у WhatsApp, відповідаю я. Після запуску сайту я на зв’язку за тим самим номером.',
 'Написати мені у WhatsApp', 'Відскануйте телефоном і напишіть мені у WhatsApp.', 'Перевернути візитку'],
'bg': ['Здравейте, казвам се Емре.',
 'На 23 години съм и живея в Айдън, Турция. EY Studios е моето студио; E и Y са моите инициали.',
 'Заедно с трима колеги правя сайтове за бизнеси от цял свят. Преди публикуването преглеждам всяка страница на собствения си телефон, а това, което не ме убеждава, се прави отначало.',
 'Когато пишете в WhatsApp, отговарям аз. И след публикуването на сайта ме намирате на същия номер.',
 'Пишете ми в WhatsApp', 'Сканирайте с телефона и ми пишете в WhatsApp.', 'Обърнете визитката'],
'el': ['Γεια σας, με λένε Emre.',
 'Είμαι 23 ετών και ζω στο Αϊδίνιο της Τουρκίας. Ίδρυσα την EY Studios· το E και το Y είναι τα αρχικά μου.',
 'Μαζί με τρεις συνεργάτες φτιάχνω ιστοσελίδες για επιχειρήσεις σε όλο τον κόσμο. Πριν δημοσιευτεί μια σελίδα, τη βλέπω στο δικό μου κινητό, και ό,τι δεν με πείθει γίνεται από την αρχή.',
 'Όταν γράφετε στο WhatsApp, σας απαντώ εγώ. Και μετά τη δημοσίευση με βρίσκετε στον ίδιο αριθμό.',
 'Γράψτε μου στο WhatsApp', 'Σαρώστε με το κινητό σας και γράψτε μου στο WhatsApp.', 'Γυρίστε την κάρτα'],
'az': ['Salam, mən Emreyəm.',
 '23 yaşım var, Türkiyənin Aydın şəhərində yaşayıram. EY Studios-u mən qurmuşam; E və Y adımla soyadımın baş hərfləridir.',
 'Mən və üç iş yoldaşım dünyanın hər yerindəki bizneslər üçün veb-sayt hazırlayırıq. Hər səhifəyə yayımdan əvvəl öz telefonumda baxıram, ürəyimcə olmayan ekran yenidən hazırlanır.',
 'WhatsApp-da yazanda sizə mən cavab verirəm. Saytınız yayımlanandan sonra da mənə eyni nömrədən yaza bilərsiniz.',
 'WhatsApp-da mənə yazın', 'Telefonunuzla skan edin, WhatsApp-da mənə yazın.', 'Kartı çevirin'],
'ar': ['مرحبًا، أنا Emre.',
 'عمري 23 عامًا وأعيش في مدينة أيدن بتركيا. أسّستُ EY Studios، والحرفان E و Y هما أول حرفين من اسمي ولقبي.',
 'أصمّم مع ثلاثة من زملائي مواقع للأعمال في جميع أنحاء العالم. قبل نشر أي صفحة أراجعها على هاتفي، وما لا يرضيني يُعاد من جديد.',
 'عندما تكتبون إليّ عبر WhatsApp أردّ عليكم بنفسي، وبعد نشر موقعكم تجدونني على الرقم نفسه.',
 'راسلوني عبر WhatsApp', 'امسحوا الرمز بهاتفكم وراسلوني عبر WhatsApp.', 'اقلبوا البطاقة'],
'fa': ['سلام، من Emre هستم.',
 '23 سال دارم و در آیدین ترکیه زندگی می‌کنم. EY Studios را من بنیان گذاشتم؛ E و Y حرف‌های اول نام و نام خانوادگی من هستند.',
 'من و سه همکارم برای کسب‌وکارها در سراسر جهان سایت می‌سازیم. هر صفحه را پیش از انتشار روی گوشی خودم می‌بینم و آنچه راضی‌ام نکند از نو ساخته می‌شود.',
 'وقتی در WhatsApp پیام می‌دهید، خودم پاسخ می‌دهم. پس از انتشار سایت هم با همان شماره به من دسترسی دارید.',
 'در WhatsApp به من پیام بدهید', 'با گوشی اسکن کنید و در WhatsApp به من پیام بدهید.', 'کارت را برگردانید'],
'ja': ['はじめまして、Emre です。',
 '23歳、トルコのアイドゥンに住んでいます。EY Studios は私が立ち上げました。E と Y は私のイニシャルです。',
 '3人の仲間と一緒に、世界中のお店や会社のサイトを作っています。公開前にすべてのページを自分のスマートフォンで確認し、納得できない画面は作り直します。',
 'WhatsApp にいただいたメッセージには、私が直接お返事します。公開後も同じ番号でご連絡いただけます。',
 'WhatsApp で連絡する', 'スマートフォンで読み取り、WhatsApp でご連絡ください。', 'カードを裏返す'],
'zh': ['您好，我是 Emre。',
 '我 23 岁，住在土耳其艾登。EY Studios 由我创立，E 和 Y 是我姓名的首字母。',
 '我和三位同事为世界各地的企业和商家制作网站。每个页面上线前，我都会用自己的手机查看，不满意的就重做。',
 '您在 WhatsApp 上发来的消息由我亲自回复。网站上线后，您仍可通过同一号码联系我。',
 '在 WhatsApp 上联系我', '用手机扫码，在 WhatsApp 上联系我。', '翻转名片'],
}
for v in T.values(): v[1] = v[1].replace('EY Studios', 'EY\u00a0Studios')
QR = 'M0 0.5h7m2 0h1m1 0h2m1 0h1m3 0h7m-25 1h1m5 0h1m3 0h1m1 0h2m1 0h2m1 0h1m5 0h1m-25 1h1m1 0h3m1 0h1m1 0h3m1 0h1m1 0h3m1 0h1m1 0h3m1 0h1m-25 1h1m1 0h3m1 0h1m1 0h2m3 0h1m1 0h2m1 0h1m1 0h3m1 0h1m-25 1h1m1 0h3m1 0h1m1 0h2m1 0h1m2 0h1m3 0h1m1 0h3m1 0h1m-25 1h1m5 0h1m1 0h1m2 0h2m2 0h1m2 0h1m5 0h1m-25 1h7m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h7m-17 1h2m5 0h1m-16 1h1m1 0h5m2 0h3m1 0h1m1 0h2m1 0h5m-22 1h1m2 0h2m1 0h1m1 0h1m4 0h1m4 0h1m3 0h1m-24 1h1m1 0h1m1 0h1m1 0h1m5 0h5m1 0h4m1 0h2m-24 1h1m1 0h1m1 0h1m1 0h3m5 0h1m1 0h3m4 0h1m-25 1h1m1 0h5m1 0h1m1 0h4m2 0h1m1 0h3m1 0h3m-25 1h1m1 0h2m3 0h2m1 0h1m1 0h1m1 0h1m4 0h1m1 0h1m1 0h1m-24 1h1m5 0h1m2 0h1m2 0h2m1 0h3m1 0h3m1 0h2m-25 1h1m3 0h1m2 0h3m6 0h1m2 0h2m3 0h1m-25 1h1m1 0h5m1 0h1m1 0h1m2 0h1m2 0h5m1 0h1m-15 1h1m2 0h6m3 0h2m-22 1h7m5 0h1m3 0h1m1 0h1m1 0h1m1 0h3m-25 1h1m5 0h1m1 0h1m1 0h1m1 0h1m2 0h2m3 0h2m-22 1h1m1 0h3m1 0h1m1 0h2m1 0h1m1 0h1m1 0h6m1 0h1m-23 1h1m1 0h3m1 0h1m1 0h1m2 0h2m1 0h1m2 0h2m1 0h5m-25 1h1m1 0h3m1 0h1m1 0h1m3 0h1m1 0h1m6 0h2m1 0h1m-25 1h1m5 0h1m3 0h3m2 0h3m1 0h3m2 0h1m-25 1h7m1 0h1m4 0h1m3 0h8'
W = 'https://wa.me/905306284284?text=Merhaba%2C%20web%20sitesi%20hakk%C4%B1nda%20bilgi%20almak%20istiyorum.'
t = dict(zip(K, T['tr']))
BOLUM = '''  <section class="block alt" id="hakkimda" aria-labelledby="hm-baslik">
    <div class="wrap hm">
      <h2 id="hm-baslik" data-i18n="hm_b">%(hm_b)s</h2>
      <div class="hm-k">
        <div class="hm-d" id="hmD">
          <div class="hm-o" dir="ltr"><canvas id="hmS" aria-hidden="true"></canvas><p class="hm-ad" aria-label="Emre Yüksel"><span aria-hidden="true"><b>E</b>mre</span><span aria-hidden="true"><b>Y</b>üksel</span></p><p class="hm-a"><span>EY Studios</span><span>Aydın</span></p></div>
          <div class="hm-r"><svg viewBox="0 0 25 25" role="img" aria-label="WhatsApp"><path fill="none" stroke="currentColor" d="@@QR@@"/></svg><div><p data-i18n="hm_q">%(hm_q)s</p><a href="tel:+905306284284">0530 628 42 84</a><a href="https://www.instagram.com/eystudios.tr/" target="_blank" rel="noopener" dir="ltr">@eystudios.tr</a></div></div>
        </div>
        <button type="button" class="hm-c" id="hmC" aria-pressed="false" data-i18n="hm_c">%(hm_c)s</button>
      </div>
      <div class="hm-m">
        <p data-i18n="hm_1">%(hm_1)s</p>
        <p data-i18n="hm_2">%(hm_2)s</p>
        <p data-i18n="hm_3">%(hm_3)s</p>
        <p class="hm-t"><a class="btn" href="@@W@@" target="_blank" rel="noopener" data-i18n="hm_w">%(hm_w)s</a></p>
      </div>
    </div>
  </section>

''' % t
CSS = '''  /* Hakkımda: kartvizit (önü adın baş harfleri EY, arkası karekod) ve birinci ağızdan üç cümle */
  .hm { display: grid; gap: 1.5rem; }
  .hm > * { min-width: 0; }
  .hm h2 { margin: 0; }
  .hm-m { display: grid; gap: .95rem; }
  .hm-m p { margin: 0; line-height: 1.55; text-wrap: pretty; }
  .hm-m p:first-child { font: 500 1.16rem/1.5 var(--display); letter-spacing: -.01em; }
  .hm-m .hm-t { margin-top: .5rem; }
  .hm-k { container-type: inline-size; perspective: 1400px; }
  .hm-d { position: relative; aspect-ratio: 85 / 52; transform-style: preserve-3d; transition: transform .7s cubic-bezier(.3, .1, .2, 1); cursor: pointer; }
  .hm-d.ark { transform: rotateY(180deg); }
  .hm-o, .hm-r { position: absolute; inset: 0; display: flex; border-radius: 10px; padding: 1.2rem; padding: clamp(1.15rem, 6.4cqw, 2.3rem); -webkit-backface-visibility: hidden; backface-visibility: hidden; transition: visibility 0s .35s; box-shadow: 0 1px 0 rgba(12,16,32,.12), 0 24px 44px -26px rgba(12,16,60,.55); }
  .hm-o { flex-direction: column; justify-content: space-between; background: linear-gradient(155deg, #081135, #040920 52%, #020410); color: #fff; }
  .hm-o canvas { position: absolute; inset: 0; width: 100%; height: 100%; border-radius: inherit; }
  .hm-o p { position: relative; }
  .hm-o::after, .hm-r::after { content: ''; position: absolute; inset: 0; border-radius: inherit; box-shadow: inset 0 0 0 1px rgba(142,165,255,.2); pointer-events: none; }
  .hm-r { transform: rotateY(180deg); align-items: center; gap: 1rem; gap: clamp(1rem, 4.4cqw, 1.7rem); background: linear-gradient(205deg, #081135, #040920 52%, #020410); color: #fff; visibility: hidden; }
  .hm-d.ark .hm-o { visibility: hidden; }
  .hm-d.ark .hm-r { visibility: visible; }
  .hm-ad { margin: 0; font: 600 4rem/.98 var(--display); font-size: clamp(2.6rem, 19cqw, 7rem); letter-spacing: -.045em; color: #7F95F5; }
  .hm-ad span { display: block; }
  .hm-ad b { font-weight: 600; color: #fff; }
  .hm-a { display: flex; justify-content: space-between; gap: 1rem; margin: 0; font-weight: 550; }
  .hm-r svg { flex: none; width: 44%; height: auto; padding: 2.6%; border-radius: 6px; background: #fff; color: #040920; }
  .hm-r p { margin: 0 0 .5rem; font: 600 1rem/1.32 var(--display); font-size: clamp(.95rem, 3.5cqw, 1.25rem); letter-spacing: -.01em; }
  .hm-r a { display: block; width: fit-content; padding: .22rem 0; color: #A9B9FF; font-weight: 600; text-underline-offset: 4px; }
  .hm-c { display: block; min-height: 44px; margin: .5rem 0 0; padding: 0; border: 0; background: none; color: var(--accent); font: 600 1rem/1.3 var(--body, inherit); font-family: inherit; text-decoration: underline; text-underline-offset: 5px; cursor: pointer; }
  @media (max-width: 420px) { .hm-r a { font-size: .95rem; } }
  @media (max-width: 720px) { .hm { gap: 1.2rem; } .hm-m .hm-t { display: none; } }
  @media (min-width: 721px) {
    .hm { grid-template: "k b" auto "k m" auto / minmax(0, 1.04fr) minmax(0, 1fr); gap: 1.4rem clamp(1.8rem, 6vw, 6rem); align-items: center; }
    .hm h2 { grid-area: b; align-self: end; }
    .hm-k { grid-area: k; }
    .hm-m { grid-area: m; align-self: start; }
  }
  @media (prefers-reduced-motion: reduce) { .hm-d, .hm-o, .hm-r { transition: none; } }

'''
JS = '''  /* Hakkımda: kartvizit dokununca döner; ön yüzünde yıldırım düşer (yalnız ekrandayken çizer, hareketi kapatana tek kare) */
  (function () { var d = document.getElementById('hmD'), c = document.getElementById('hmC'), S = document.getElementById('hmS'); if (!d || !c || !S) return;
    var x = S.getContext && S.getContext('2d'), az = matchMedia('(prefers-reduced-motion: reduce)').matches, W = 0, H = 0, o = 1, bulut, isik, yeni, eski, bx = 0, t0 = 0, kare = 0, bekle = 0, gor = false, R = Math.random;
    function tuval(w, h) { var k = document.createElement('canvas'); k.width = w; k.height = h; return k; }
    function don(e) { if (e.target.closest('a')) return; c.setAttribute('aria-pressed', d.classList.toggle('ark')); if (!d.classList.contains('ark')) dus(); }
    d.addEventListener('click', don); c.addEventListener('click', don);
    if (!x || !window.IntersectionObserver) return;
    function bulutYap() { var w = 170, h = 104, N = 64, a = [], k = tuval(w, h), q = k.getContext('2d'), g = q.createImageData(w, h), i, X, Y;
      for (i = 0; i < N * N; i++) a.push(R());
      function n(u, v) { var m = Math.floor(u), l = Math.floor(v), f = u - m, r = v - l; f = f * f * (3 - 2 * f); r = r * r * (3 - 2 * r); m &= 63; l &= 63; var m1 = (m + 1) & 63, l1 = (l + 1) & 63;
        return (a[l * N + m] * (1 - f) + a[l * N + m1] * f) * (1 - r) + (a[l1 * N + m] * (1 - f) + a[l1 * N + m1] * f) * r; }
      for (Y = 0; Y < h; Y++) for (X = 0; X < w; X++) { var v = 0, s = .5, z = .026, e; for (i = 0; i < 5; i++) { v += s * n(X * z + i * 7, Y * z * 1.9 + i * 13); s /= 2; z *= 2.1; }
        e = Math.max(0, Math.min(1, (v - .36) * 2.5)) * (1 - .55 * Y / h); i = (Y * w + X) * 4; g.data[i] = 70 + 80 * e; g.data[i + 1] = 100 + 85 * e; g.data[i + 2] = 255; g.data[i + 3] = 255 * e * e; }
      q.putImageData(g, 0, 0); return k; }
    function kol(X, Y, a, L, kal, der, D) { var p = [[X, Y], [X + Math.sin(a) * L, Y + Math.cos(a) * L]], s = L * .115, i, k;
      for (k = 0; k < (der ? 5 : 7); k++) { var y = [p[0]]; for (i = 1; i < p.length; i++) { var A = p[i - 1], B = p[i], r = (R() + R() - 1) * s, u = B[0] - A[0], v = B[1] - A[1], m = Math.hypot(u, v) || 1, f = .4 + R() * .2; y.push([A[0] + u * f - v / m * r, A[1] + v * f + u / m * r], B); } p = y; s *= .54; }
      D.push({ p: p, k: kal, d: der });
      if (der < 3) { var n = der ? 1 + (R() * 2 | 0) : 5 + (R() * 3 | 0); for (k = 0; k < n; k++) { var t = der ? .25 + R() * .5 : .1 + .75 * (k + R() * .7) / n, P = p[t * (p.length - 1) | 0]; kol(P[0], P[1], a + (R() < .5 ? -1 : 1) * (.35 + R() * .6), L * (der ? .3 + R() * .3 : .16 + R() * .3), kal * (der ? .55 : .42), der + 1, D); } }
      return D; }
    function cizim(hx) { var k = tuval(S.width, S.height), q = k.getContext('2d'), u = H / 360, x0, a, D; q.scale(o, o); q.lineCap = q.lineJoin = 'round';
      x0 = W * (.58 + R() * .24); bx = hx == null ? W * (.56 + R() * .3) : hx; a = Math.atan2(bx - x0, H * 1.06); D = kol(x0, -H * .03, a, H * 1.08 / Math.cos(a), 1, 0, []); bx = (x0 + bx) / 2;
      function yol(p, i, j) { q.beginPath(); q.moveTo(p[i][0], p[i][1]); for (i++; i <= j; i++) q.lineTo(p[i][0], p[i][1]); q.stroke(); }
      [[15, 46, 'rgba(48,88,255,.20)'], [5.5, 20, 'rgba(88,132,255,.42)'], [2.6, 8, 'rgba(158,190,255,.75)']].forEach(function (g) { q.strokeStyle = g[2]; q.shadowColor = '#3E6BFF'; q.shadowBlur = g[1] * u * o; D.forEach(function (b) { q.globalAlpha = [1, .62, .4, .25][b.d]; q.lineWidth = Math.max(.5, g[0] * u * b.k); yol(b.p, 0, b.p.length - 1); }); });
      q.shadowBlur = 0; q.strokeStyle = '#F4F8FF'; D.forEach(function (b) { var n = b.p.length - 1, i, m = 8; q.globalAlpha = [1, .85, .6, .4][b.d]; for (i = 0; i < n; i += m) { q.lineWidth = Math.max(.45, 2.7 * u * b.k * (b.d ? 1 - .8 * i / n : 1)); yol(b.p, i, Math.min(n, i + m)); } });
      return k; }
    function isikYap() { var k = tuval(bulut.width, bulut.height), q = k.getContext('2d'), w = k.width, h = k.height, X = bx / W * w, g = q.createRadialGradient(X, h * .3, 0, X, h * .3, w * .62); q.drawImage(bulut, 0, 0); q.globalCompositeOperation = 'destination-in'; g.addColorStop(0, '#000'); g.addColorStop(.45, 'rgba(0,0,0,.55)'); g.addColorStop(1, 'rgba(0,0,0,0)'); q.fillStyle = g; q.fillRect(0, 0, w, h); return k; }
    function ciz(t) { var w = S.width, h = S.height, ilk = Math.min(1, t / .1), s = t - .1, F = s < 0 ? 0 : Math.min(1, Math.exp(-s * 9) + .75 * Math.exp(-Math.pow((s - .2) / .045, 2)) + .3 * Math.exp(-s * 2.2)), I = s < 0 ? .6 : .52 + .48 * F, g;
      x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1; x.clearRect(0, 0, w, h); x.globalCompositeOperation = 'lighter'; x.globalAlpha = .2; x.drawImage(bulut, 0, 0, w, h);
      if (eski && t < .5) { x.globalAlpha = .52 * (1 - t / .5); x.drawImage(eski, 0, 0); }
      x.globalAlpha = .16 + .66 * F; x.drawImage(isik, 0, 0, w, h);
      if (F > .02) { g = x.createRadialGradient(bx * o, h * .35, 0, bx * o, h * .35, w * .6); g.addColorStop(0, 'rgba(52,88,240,.3)'); g.addColorStop(1, 'rgba(40,70,255,0)'); x.globalAlpha = F; x.fillStyle = g; x.fillRect(0, 0, w, h); }
      x.globalAlpha = I; if (ilk < 1) { x.save(); x.beginPath(); x.rect(0, 0, w, h * ilk); x.clip(); } x.drawImage(yeni, 0, 0); if (ilk < 1) x.restore(); }
    function don2(z) { kare = 0; if (!t0) t0 = z; var t = (z - t0) / 1000; ciz(t); if (!gor) return; if (t < 2.2) kare = requestAnimationFrame(don2); else bekle = setTimeout(dus, 2200 + R() * 2600); }
    function dus(hx) { if (!gor || document.hidden || (yeni && az)) return; clearTimeout(bekle); cancelAnimationFrame(kare); var w = d.clientWidth, h = d.clientHeight; if (!w) return;
      if (w != W || h != H) { W = w; H = h; o = Math.min(2, devicePixelRatio || 1); S.width = Math.round(w * o); S.height = Math.round(h * o); yeni = null; }
      bulut = bulut || bulutYap(); eski = yeni; yeni = cizim(typeof hx == 'number' ? hx : null); isik = isikYap(); t0 = 0; if (az) ciz(9); else kare = requestAnimationFrame(don2); }
    new IntersectionObserver(function (e) { gor = e[e.length - 1].isIntersecting; clearTimeout(bekle); if (gor) bekle = setTimeout(dus, 150); }, { threshold: .25 }).observe(d.parentNode);
    document.addEventListener('visibilitychange', function () { if (!document.hidden && gor) dus(); });
    d.addEventListener('pointerenter', function (e) { if (e.pointerType == 'mouse' && !d.classList.contains('ark') && t0 && performance.now() - t0 > 900) dus(e.clientX - d.getBoundingClientRect().left); }); })();
'''
if __name__ == '__main__':
    assert len(T) == 20 and all(len(v) == len(K) for v in T.values())
    for l, v in T.items():
        p = R + 'media/dil/%s.js' % l; s = open(p, encoding='utf-8').read(); i = s.index('.' + l + '=') + len(l) + 2
        d = json.loads(s[i:].rstrip().rstrip(';')); d['n'].update(dict(zip(K, v)))
        open(p, 'w', encoding='utf-8').write(s[:i] + json.dumps(d, ensure_ascii=False, indent=1) + ';\n')
    p = R + 'araclar/ana/kaynak.html'; s = open(p, encoding='utf-8').read(); ilk = 'id="hakkimda"' not in s
    s = re.sub(r'  <section class="block alt" id="hakkimda".*?</section>\n\n', '', s, flags=re.S)
    s = re.sub(r'  /\* Hakkımda: kartvizit \(.*?(?=  /\* Hakkımızda: solda)', '', s, flags=re.S)
    s = re.sub(r'  /\* Hakkımda: kartvizit dokununca.*?\}\)\(\);\n', '', s, flags=re.S)
    if ilk:
        # araya koyu tonlu bölüm girdi: sonraki üç bölümün zemini yer değiştirir; menü önce bu bölüme gider
        for a, b in [('class="block alt" id="hakkimizda"', 'class="block" id="hakkimizda"'), ('class="block" id="sss"', 'class="block alt" id="sss"'), ('class="block alt" id="sektorler"', 'class="block" id="sektorler"')]:
            assert s.count(a) == 1, a; s = s.replace(a, b)
        assert s.count('<a href="#hakkimizda" data-i18n="hk">') == 2; s = s.replace('<a href="#hakkimizda" data-i18n="hk">', '<a href="#hakkimda" data-i18n="hk">')
    i = s.index('  <section class="block" id="hakkimizda"'); s = s[:i] + BOLUM.replace('@@W@@', W).replace('@@QR@@', QR) + s[i:]
    i = s.index('  /* Hakkımızda: solda ekip'); s = s[:i] + CSS + s[i:]
    a = '  /* Hakkımızda bölümündeki alan adı kaydı aynı adı kullanır'; assert s.count(a) == 1; i = s.index(a); s = s[:i] + JS + s[i:]
    v = int(s.split("window.eyDV='")[1].split("'")[0]); s = s.replace("window.eyDV='%d'" % v, "window.eyDV='%d'" % (v + 1)); open(p, 'w', encoding='utf-8').write(s)
    print('tamam, eyDV', v + 1)
