# python3 metin.py : 7 dildeki metinlerden dil.json, ürün listesinden govde.html üretir
import json,os
H=os.path.dirname(os.path.abspath(__file__))+'/'
T={}
def k(ad,*v):
    assert len(v)==7,(ad,len(v));T[ad]=list(v)
# sahne
k('h1','Masanıza ne koyalım?','What shall we put on your table?','Was darf auf Ihren Tisch?','Wat zetten we op uw tafel?','Que mettons-nous sur votre table ?','Cosa mettiamo sul vostro tavolo?','¿Qué ponemos en su mesa?')
k('ipu','Taburenizi seçin, dokunduğunuz ürün önünüze gelsin.','Pick your stool. Whatever you tap lands in front of you.','Wählen Sie Ihren Hocker. Was Sie antippen, steht gleich vor Ihnen.','Kies uw kruk. Wat u aantikt, staat meteen voor u.','Choisissez votre tabouret. Ce que vous touchez arrive devant vous.','Scegliete lo sgabello. Quello che toccate arriva davanti a voi.','Elija su taburete. Lo que toque aparece delante de usted.')
k('mss','Masanız','Your table','Ihr Tisch','Uw tafel','Votre table','Il vostro tavolo','Su mesa')
k('kim','Kimin için seçiyorsunuz?','Who are you choosing for?','Für wen wählen Sie?','Voor wie kiest u?','Pour qui choisissez-vous ?','Per chi state scegliendo?','¿Para quién elige?')
k('kis','{0}. kişi','Guest {0}','Gast {0}','Gast {0}','Personne {0}','Persona {0}','Persona {0}')
k('ort','Ortaya','To share','Zum Teilen','Om te delen','À partager','Da dividere','Al centro')
k('kn1','1 kişi','1 person','1 Person','1 persoon','1 personne','1 persona','1 persona')
k('knc','{0} kişi','{0} people','{0} Personen','{0} personen','{0} personnes','{0} persone','{0} personas')
k('ekk','Bir kişi ekleyin','Add a person','Eine Person mehr','Een persoon erbij','Ajouter une personne','Una persona in più','Añadir una persona')
k('ckk','Bir kişi çıkarın','Remove a person','Eine Person weniger','Een persoon minder','Retirer une personne','Una persona in meno','Quitar una persona')
k('mas','Masa {0}','Table {0}','Tisch {0}','Tafel {0}','Table {0}','Tavolo {0}','Mesa {0}')
k('masK','Masa','Table','Tisch','Tafel','Table','Tavolo','Mesa')
k('dil','Dil','Language','Sprache','Taal','Langue','Lingua','Idioma')
k('nv','Menü bölümleri','Menu sections','Bereiche der Karte','Onderdelen van de kaart','Rubriques de la carte','Sezioni del menu','Secciones de la carta')
# bölümler
k('k0','Sıcak','Hot','Heiß','Warm','Chaud','Caldo','Caliente')
k('k1','Soğuk','Cold','Kalt','Koud','Froid','Freddo','Frío')
k('k2','Tatlı','Sweet','Süß','Zoet','Sucré','Dolce','Dulce')
k('k3','Yiyecek','Food','Speisen','Eten','Plats','Piatti','Comida')
k('b0','Sıcak içecekler','Hot drinks','Heiße Getränke','Warme dranken','Boissons chaudes','Bevande calde','Bebidas calientes')
k('b1','Soğuk içecekler','Cold drinks','Kalte Getränke','Koude dranken','Boissons froides','Bevande fredde','Bebidas frías')
k('b2','Tatlılar','Desserts','Desserts','Desserts','Desserts','Dolci','Postres')
k('b3','Yiyecekler','Food','Speisen','Gerechten','Plats','Piatti','Platos')
k('olm','İçinde olmasın','Without','Ohne','Zonder','Sans','Senza','Sin')
k('a_g','gluten','gluten','Gluten','gluten','gluten','glutine','gluten')
k('a_s','süt','milk','Milch','melk','lait','latte','leche')
k('a_y','yumurta','egg','Ei','ei','œuf','uova','huevo')
k('a_c','kuruyemiş','nuts','Nüsse','noten','fruits à coque','frutta a guscio','frutos secos')
k('a_u','susam','sesame','Sesam','sesam','sésame','sesamo','sésamo')
k('giz','Gizlenen ürün: {0}','Items hidden: {0}','Ausgeblendet: {0}','Verborgen: {0}','Masqués : {0}','Nascosti: {0}','Ocultos: {0}')
# ürün penceresi
k('ekl','Masaya koyun:','Put on the table:','Auf den Tisch stellen:','Op tafel zetten:','Mettre sur la table :','Mettete in tavola:','Poner en la mesa:')
k('icn','İçindekiler','Ingredients','Zutaten','Ingrediënten','Ingrédients','Ingredienti','Ingredientes')
k('alr','Alerjenler','Allergens','Allergene','Allergenen','Allergènes','Allergeni','Alérgenos')
k('yok','yok','none','keine','geen','aucun','nessuno','ninguno')
k('prs','Kalori','Calories','Kalorien','Calorieën','Calories','Calorie','Calorías')
k('prv','porsiyonda {0} kcal','{0} kcal per serving','{0} kcal pro Portion','{0} kcal per portie','{0} kcal par portion','{0} kcal a porzione','{0} kcal por ración')
k('nas','Nasıl olsun?','How would you like it?','Wie möchten Sie es?','Hoe wilt u het?','Comment le souhaitez-vous ?','Come lo preferite?','¿Cómo lo prefiere?')
k('kmo','Kimin önüne?','Who is it for?','Für wen?','Voor wie?','Pour qui ?','Per chi?','¿Para quién?')
k('koy','Masaya koyun','Put on the table','Auf den Tisch','Op tafel zetten','Mettre sur la table','Mettete in tavola','Poner en la mesa')
k('kay','Kaydedin','Save','Speichern','Opslaan','Enregistrer','Salvate','Guardar')
k('kal','Masadan kaldırın','Take off the table','Vom Tisch nehmen','Van tafel halen','Retirer de la table','Togliete dal tavolo','Quitar de la mesa')
k('kap','Kapatın','Close','Schließen','Sluiten','Fermer','Chiudete','Cerrar')
k('adt','Adet','Quantity','Menge','Aantal','Quantité','Quantità','Cantidad')
k('bra','Bir artırın','One more','Eins mehr','Eén meer','Un de plus','Uno in più','Uno más')
k('baz','Bir azaltın','One less','Eins weniger','Eén minder','Un de moins','Uno in meno','Uno menos')
# adisyon
k('ads','Adisyon','Your order','Ihre Bestellung','Uw bestelling','Votre commande','Il vostro ordine','Su pedido')
k('adA','Adisyonu açın','Open the order','Bestellung öffnen','Bestelling openen','Voir la commande','Aprite l’ordine','Ver el pedido')
k('top','Toplam','Total','Summe','Totaal','Total','Totale','Total')
k('bol','Kişi başı','Per person','Pro Person','Per persoon','Par personne','A persona','Por persona')
k('isi','{0}. kişinin adı','Name of guest {0}','Name von Gast {0}','Naam van gast {0}','Nom de la personne {0}','Nome della persona {0}','Nombre de la persona {0}')
k('ntm','Mutfağa not','Note for the kitchen','Notiz für die Küche','Opmerking voor de keuken','Note pour la cuisine','Nota per la cucina','Nota para la cocina')
k('ntp','Örneğin: tatlılar yemekten sonra gelsin','For example: desserts after the meal, please','Zum Beispiel: Desserts bitte nach dem Essen','Bijvoorbeeld: desserts graag na het eten','Par exemple : les desserts après le plat','Per esempio: i dolci dopo il pasto','Por ejemplo: los postres después de la comida')
k('gon','WhatsApp’tan gönderin','Send on WhatsApp','Per WhatsApp senden','Versturen via WhatsApp','Envoyer par WhatsApp','Inviate su WhatsApp','Enviar por WhatsApp')
k('ode','Ödeme kasada yapılır. Servis veya kuver ücreti yoktur.','You pay at the till. There is no service or cover charge.','Bezahlt wird an der Kasse. Kein Aufschlag für Service oder Gedeck.','U betaalt aan de kassa. Er zijn geen service- of couvertkosten.','Le règlement se fait en caisse. Ni service ni couvert en supplément.','Si paga alla cassa. Nessun costo per servizio o coperto.','Se paga en caja. Sin cargo por servicio ni cubierto.')
k('bos','Masanız boş. Menüden bir ürüne dokunun, buraya yazılsın.','Your table is empty. Tap an item on the menu and it appears here.','Ihr Tisch ist noch leer. Tippen Sie auf der Karte etwas an, dann steht es hier.','Uw tafel is nog leeg. Tik iets aan op de kaart en het staat hier.','Votre table est vide. Touchez un article de la carte, il s’inscrira ici.','Il tavolo è vuoto. Toccate un prodotto del menu e apparirà qui.','Su mesa está vacía. Toque un producto de la carta y aparecerá aquí.')
k('gnd','{0} gönderildi','Sent at {0}','Gesendet um {0}','Verstuurd om {0}','Envoyé à {0}','Inviato alle {0}','Enviado a las {0}')
k('ger','Göndermediniz mi? Geri alın','Not sent after all? Undo','Doch nicht gesendet? Rückgängig','Toch niet verstuurd? Terugzetten','Pas envoyé finalement ? Annuler','Non è stato inviato? Annullate','¿No llegó a enviarse? Deshacer')
k('msn','Masa numaranız','Your table number','Ihre Tischnummer','Uw tafelnummer','Votre numéro de table','Il numero del vostro tavolo','Su número de mesa')
k('msh','Masadaki kartta yazan numarayı girin.','Enter the number shown on the table card.','Geben Sie die Nummer auf der Tischkarte ein.','Vul het nummer op de tafelkaart in.','Saisissez le numéro inscrit sur la carte de table.','Inserite il numero scritto sul cartellino.','Escriba el número que aparece en la tarjeta de la mesa.')
k('klk','Bitti','Done','Fertig','Klaar','Terminé','Fatto','Listo')
k('dzn','Düzenleyin','Edit','Bearbeiten','Bewerken','Modifier','Modificate','Editar')
# duyurular
k('dKon','{0} masada. Toplam {1}.','{0} is on the table. Total {1}.','{0} steht auf dem Tisch. Summe {1}.','{0} staat op tafel. Totaal {1}.','{0} : sur la table. Total {1}.','{0} è in tavola. Totale {1}.','{0} está en la mesa. Total {1}.')
k('dKal','{0} kaldırıldı. Toplam {1}.','{0} removed. Total {1}.','{0} entfernt. Summe {1}.','{0} verwijderd. Totaal {1}.','{0} : retiré. Total {1}.','{0} tolto. Totale {1}.','{0} retirado. Total {1}.')
k('dDol','Masada yer kalmadı. Önce bu siparişi gönderin.','The table is full. Please send this order first.','Der Tisch ist voll. Bitte senden Sie zuerst diese Bestellung.','De tafel is vol. Verstuur eerst deze bestelling.','La table est pleine. Envoyez d’abord cette commande.','Il tavolo è pieno. Inviate prima questo ordine.','La mesa está llena. Envíe primero este pedido.')
# garson
k('gar','Garson çağırın','Call the waiter','Bedienung rufen','Bediening roepen','Appeler le serveur','Chiamate il cameriere','Llamar al camarero')
k('laz','Ne lazım?','What do you need?','Was brauchen Sie?','Wat heeft u nodig?','De quoi avez-vous besoin ?','Di cosa avete bisogno?','¿Qué necesita?')
k('g0','su','water','Wasser','water','eau','acqua','agua')
k('g1','peçete','napkins','Servietten','servetten','serviettes','tovaglioli','servilletas')
k('g2','çatal bıçak','cutlery','Besteck','bestek','couverts','posate','cubiertos')
k('g3','masanın silinmesi','a clean table','einen sauberen Tisch','een schone tafel','une table propre','il tavolo pulito','la mesa limpia')
k('g4','sözlü sipariş','to order in person','persönlich bestellen','persoonlijk bestellen','commander de vive voix','ordinare a voce','pedir en persona')
k('cag','WhatsApp’tan çağırın','Call on WhatsApp','Per WhatsApp rufen','Roepen via WhatsApp','Appeler par WhatsApp','Chiamate su WhatsApp','Llamar por WhatsApp')
k('hes','Hesabı isteyin','Ask for the bill','Um die Rechnung bitten','Om de rekening vragen','Demander l’addition','Chiedete il conto','Pedir la cuenta')
k('hsN','Hesap nasıl olsun?','How should we split it?','Wie sollen wir abrechnen?','Hoe wilt u afrekenen?','Comment répartir l’addition ?','Come dividiamo il conto?','¿Cómo dividimos la cuenta?')
k('hB','birlikte','together','zusammen','samen','ensemble','insieme','todo junto')
k('hA','ayrı ayrı','separately','getrennt','apart','séparément','separato','por separado')
k('hO','Ödeme','Payment','Zahlung','Betaling','Paiement','Pagamento','Pago')
k('hN','nakit','cash','bar','contant','espèces','contanti','efectivo')
k('hK','kart','card','Karte','pinpas','carte','carta','tarjeta')
# karekod
k('qB','Her masanın kendi kodu var','Every table has its own code','Jeder Tisch hat seinen eigenen Code','Elke tafel heeft een eigen code','Chaque table a son propre code','Ogni tavolo ha il suo codice','Cada mesa tiene su propio código')
k('qM','Kod okutulunca menü o masayla açılır, gelen siparişte masa numarası yazar. Telefonunuzla şimdi deneyebilirsiniz.','Scanning the code opens the menu for that table, and the order arrives with its number. Try it now with your phone.','Beim Scannen öffnet sich die Karte für genau diesen Tisch, und die Bestellung kommt mit der Tischnummer an. Probieren Sie es gleich mit Ihrem Handy aus.','Wie de code scant, opent de kaart voor die tafel. De bestelling komt binnen met het tafelnummer. Probeer het nu met uw telefoon.','En scannant le code, la carte s’ouvre pour cette table et la commande arrive avec son numéro. Essayez avec votre téléphone.','Con la scansione il menu si apre per quel tavolo e l’ordine arriva con il numero. Provate subito con il telefono.','Al escanear el código, la carta se abre para esa mesa y el pedido llega con su número. Pruébelo ahora con su teléfono.')
k('qA','Masa kartını açın','Open the table card','Tischkarte öffnen','Tafelkaart openen','Ouvrir la carte de table','Aprite il cartellino','Abrir la tarjeta de mesa')
k('qK','Masa kartı','Table card','Tischkarte','Tafelkaart','Carte de table','Cartellino del tavolo','Tarjeta de mesa')
k('qO','Menü için okutun','Scan for the menu','Für die Karte scannen','Scan voor de kaart','Scannez pour la carte','Scansionate per il menu','Escanee para ver la carta')
k('qY','Yazdırın','Print','Drucken','Afdrukken','Imprimer','Stampate','Imprimir')
k('qR','Resmi indirin','Download image','Bild herunterladen','Afbeelding downloaden','Télécharger l’image','Scaricate l’immagine','Descargar la imagen')
k('qN','Masa numarası','Table number','Tischnummer','Tafelnummer','Numéro de table','Numero del tavolo','Número de mesa')
# alt
k('mnt','Menümüzde alkol ve domuz ürünü yoktur. Alerjiniz varsa lütfen siparişten önce söyleyin.','Our menu contains no alcohol or pork. If you have an allergy, please tell us before ordering.','Unsere Karte enthält weder Alkohol noch Schweinefleisch. Bitte sagen Sie uns vor der Bestellung, wenn Sie eine Allergie haben.','Onze kaart bevat geen alcohol of varkensvlees. Heeft u een allergie, laat het ons dan weten voordat u bestelt.','Notre carte ne contient ni alcool ni porc. En cas d’allergie, prévenez-nous avant de commander.','Il nostro menu non contiene alcol né maiale. In caso di allergie, avvisateci prima di ordinare.','Nuestra carta no contiene alcohol ni cerdo. Si tiene alguna alergia, avísenos antes de pedir.')
k('orn','Örnek çalışmadır; ürünler ve fiyatlar temsilidir.','This is a sample site; items and prices are examples.','Dies ist eine Beispielseite; Speisen und Preise sind Beispiele.','Dit is een voorbeeldsite; producten en prijzen zijn voorbeelden.','Site d’exemple ; les articles et les prix sont fictifs.','Sito di esempio; prodotti e prezzi sono dimostrativi.','Sitio de ejemplo; los productos y precios son orientativos.')
k('tas','Tasarım & geliştirme:','Design & development:','Design & Entwicklung:','Ontwerp & ontwikkeling:','Conception & développement :','Design e sviluppo:','Diseño y desarrollo:')
k('geri','← EY Studios örnek çalışma','← EY Studios sample work','← EY Studios Beispielarbeit','← EY Studios voorbeeldwerk','← EY Studios, exemple','← EY Studios, esempio','← EY Studios, ejemplo')
# ürünler: ad ve içerik
def u(ad,a,i):k('n_'+ad,*a);k('i_'+ad,*i)
u('cay',('Çay','Turkish tea','Türkischer Tee','Turkse thee','Thé turc','Tè turco','Té turco'),('Rize siyah çayı, yanında iki küp şeker.','Black tea from Rize, with two sugar cubes.','Schwarzer Tee aus Rize, dazu zwei Stück Würfelzucker.','Zwarte thee uit Rize, met twee suikerklontjes.','Thé noir de Rize, avec deux morceaux de sucre.','Tè nero di Rize, con due zollette di zucchero.','Té negro de Rize, con dos terrones de azúcar.'))
u('turk',('Türk kahvesi','Turkish coffee','Türkischer Kaffee','Turkse koffie','Café turc','Caffè turco','Café turco'),('Cezvede pişen kahve, yanında fıstıklı lokum.','Coffee brewed in a cezve, with pistachio Turkish delight.','Im Cezve gekochter Kaffee, dazu Lokum mit Pistazien.','In een cezve gezette koffie, met lokum met pistache.','Café préparé au cezve, avec un loukoum à la pistache.','Caffè preparato nel cezve, con lokum al pistacchio.','Café hecho en cezve, con lokum de pistacho.'))
u('espresso',('Espresso','Espresso','Espresso','Espresso','Espresso','Espresso','Espresso'),('Tek shot espresso, yanında tereyağlı bisküvi.','A single espresso, with a butter biscuit.','Einfacher Espresso, dazu ein Butterkeks.','Enkele espresso, met een boterkoekje.','Un espresso, avec un biscuit au beurre.','Un espresso, con un biscotto al burro.','Un espresso, con una galleta de mantequilla.'))
u('filtre',('Filtre kahve','Filter coffee','Filterkaffee','Filterkoffie','Café filtre','Caffè filtro','Café de filtro'),('Gün içinde taze demlenen filtre kahve, 300 ml.','Filter coffee brewed fresh through the day, 300 ml.','Über den Tag frisch gebrühter Filterkaffee, 300 ml.','De hele dag vers gezette filterkoffie, 300 ml.','Café filtre infusé tout au long de la journée, 300 ml.','Caffè filtro preparato fresco durante il giorno, 300 ml.','Café de filtro recién hecho durante todo el día, 300 ml.'))
u('latte',('Latte','Latte','Latte','Latte','Latte','Caffè latte','Latte'),('Çift shot espresso, sıcak süt, ince süt köpüğü.','Double espresso, steamed milk, fine foam.','Doppelter Espresso, heiße Milch, feiner Milchschaum.','Dubbele espresso, warme melk, fijn melkschuim.','Double espresso, lait chaud, fine mousse de lait.','Doppio espresso, latte caldo, schiuma sottile.','Espresso doble, leche caliente, espuma fina.'))
u('kapucino',('Cappuccino','Cappuccino','Cappuccino','Cappuccino','Cappuccino','Cappuccino','Capuchino'),('Espresso, sıcak süt, kalın süt köpüğü, kakao.','Espresso, steamed milk, thick foam, cocoa.','Espresso, heiße Milch, dicker Milchschaum, Kakao.','Espresso, warme melk, dikke schuimlaag, cacao.','Espresso, lait chaud, mousse épaisse, cacao.','Espresso, latte caldo, schiuma densa, cacao.','Espresso, leche caliente, espuma densa, cacao.'))
u('limonata',('Limonata','Lemonade','Limonade','Limonade','Citronnade','Limonata','Limonada'),('Taze sıkılmış limon, nane, şeker, buz.','Fresh lemon juice, mint, sugar, ice.','Frisch gepresste Zitrone, Minze, Zucker, Eis.','Vers geperste citroen, munt, suiker, ijs.','Citron pressé, menthe, sucre, glaçons.','Limone spremuto, menta, zucchero, ghiaccio.','Limón recién exprimido, menta, azúcar, hielo.'))
u('buzlulatte',('Buzlu latte','Iced latte','Eis-Latte','IJslatte','Latte glacé','Latte freddo','Latte con hielo'),('Çift shot espresso, soğuk süt, buz.','Double espresso, cold milk, ice.','Doppelter Espresso, kalte Milch, Eis.','Dubbele espresso, koude melk, ijs.','Double espresso, lait froid, glaçons.','Doppio espresso, latte freddo, ghiaccio.','Espresso doble, leche fría, hielo.'))
u('soda',('Maden suyu','Sparkling water','Mineralwasser','Bruiswater','Eau pétillante','Acqua frizzante','Agua con gas'),('Doğal maden suyu, 200 ml şişe. Bardakta buz ve limon.','Natural mineral water, 200 ml bottle. Glass with ice and lemon.','Natürliches Mineralwasser mit Kohlensäure, 200-ml-Flasche. Glas mit Eis und Zitrone.','Natuurlijk bruisend mineraalwater, flesje van 200 ml. Glas met ijs en citroen.','Eau minérale gazeuse, bouteille de 200 ml. Verre avec glaçons et citron.','Acqua minerale frizzante, bottiglia da 200 ml. Bicchiere con ghiaccio e limone.','Agua mineral con gas, botella de 200 ml. Vaso con hielo y limón.'))
u('cheesecake',('Ahududulu cheesecake','Raspberry cheesecake','Himbeer-Cheesecake','Frambozen-cheesecake','Cheesecake aux framboises','Cheesecake ai lamponi','Cheesecake de frambuesa'),('Krem peynir, yumurta, bisküvi tabanı, ahududu sosu.','Cream cheese, egg, biscuit base, raspberry sauce.','Frischkäse, Ei, Keksboden, Himbeersauce.','Roomkaas, ei, koekbodem, frambozensaus.','Fromage frais, œuf, fond de biscuit, coulis de framboises.','Formaggio cremoso, uova, base di biscotto, salsa di lamponi.','Queso crema, huevo, base de galleta, salsa de frambuesa.'))
u('tiramisu',('Tiramisu','Tiramisu','Tiramisu','Tiramisu','Tiramisu','Tiramisù','Tiramisú'),('Mascarpone, yumurta, kedi dili, espresso, kakao.','Mascarpone, egg, ladyfingers, espresso, cocoa.','Mascarpone, Ei, Löffelbiskuits, Espresso, Kakao.','Mascarpone, ei, lange vingers, espresso, cacao.','Mascarpone, œuf, biscuits à la cuillère, espresso, cacao.','Mascarpone, uova, savoiardi, espresso, cacao.','Mascarpone, huevo, bizcochos de soletilla, espresso, cacao.'))
u('brownie',('Cevizli brownie','Walnut brownie','Walnuss-Brownie','Walnotenbrownie','Brownie aux noix','Brownie alle noci','Brownie de nueces'),('Bitter çikolata, yumurta, un, ceviz, vanilyalı dondurma.','Dark chocolate, egg, flour, walnuts, vanilla ice cream.','Zartbitterschokolade, Ei, Mehl, Walnüsse, Vanilleeis.','Pure chocolade, ei, bloem, walnoten, vanille-ijs.','Chocolat noir, œuf, farine, noix, glace vanille.','Cioccolato fondente, uova, farina, noci, gelato alla vaniglia.','Chocolate negro, huevo, harina, nueces, helado de vainilla.'))
u('tost',('Kaşarlı tost','Cheese toastie','Käsetoast','Tosti met kaas','Croque au fromage','Toast al formaggio','Tostado de queso'),('Tost ekmeği, kaşar peyniri, tereyağı, yanında domates ve marul.','Bread, kaşar cheese, butter, with tomatoes and lettuce.','Toastbrot, Kaşar-Käse, Butter, dazu Tomaten und Salat.','Brood, kaşarkaas, boter, met tomaat en sla.','Pain de mie, fromage kaşar, beurre, avec tomates et laitue.','Pane, formaggio kaşar, burro, con pomodori e lattuga.','Pan, queso kaşar, mantequilla, con tomate y lechuga.'))
u('sandvic',('Baget sandviç','Baguette sandwich','Baguette-Sandwich','Belegde baguette','Sandwich baguette','Panino baguette','Bocadillo'),('Susamlı baget, kaşar peyniri, domates, salatalık, marul.','Sesame baguette, kaşar cheese, tomato, cucumber, lettuce.','Sesambaguette, Kaşar-Käse, Tomate, Gurke, Salat.','Sesambaguette, kaşarkaas, tomaat, komkommer, sla.','Baguette au sésame, fromage kaşar, tomate, concombre, laitue.','Baguette al sesamo, formaggio kaşar, pomodoro, cetriolo, lattuga.','Pan con sésamo, queso kaşar, tomate, pepino, lechuga.'))
u('makarna',('Domatesli spagetti','Spaghetti al pomodoro','Spaghetti mit Tomatensauce','Spaghetti met tomatensaus','Spaghettis à la tomate','Spaghetti al pomodoro','Espaguetis con tomate'),('Spagetti, domates sosu, fesleğen, parmesan.','Spaghetti, tomato sauce, basil, Parmesan.','Spaghetti, Tomatensauce, Basilikum, Parmesan.','Spaghetti, tomatensaus, basilicum, Parmezaan.','Spaghettis, sauce tomate, basilic, parmesan.','Spaghetti, salsa di pomodoro, basilico, parmigiano.','Espaguetis, salsa de tomate, albahaca, parmesano.'))
u('salata',('Mevsim salata','Seasonal salad','Saisonsalat','Seizoenssalade','Salade de saison','Insalata di stagione','Ensalada de temporada'),('Marul, kiraz domates, salatalık, kırmızı soğan, ceviz, zeytinyağı.','Lettuce, cherry tomatoes, cucumber, red onion, walnuts, olive oil.','Blattsalat, Kirschtomaten, Gurke, rote Zwiebel, Walnüsse, Olivenöl.','Sla, kerstomaatjes, komkommer, rode ui, walnoten, olijfolie.','Laitue, tomates cerises, concombre, oignon rouge, noix, huile d’olive.','Lattuga, pomodorini, cetriolo, cipolla rossa, noci, olio d’oliva.','Lechuga, tomates cherry, pepino, cebolla roja, nueces, aceite de oliva.'))
# seçenekler
k('o_sade','sade','no sugar','ohne Zucker','zonder suiker','sans sucre','senza zucchero','sin azúcar')
k('o_azs','az şekerli','a little sugar','wenig Zucker','weinig suiker','peu sucré','poco zucchero','poco azúcar')
k('o_orta','orta şekerli','medium sweet','mittelsüß','halfzoet','mi-sucré','zucchero medio','medio dulce')
k('o_cok','çok şekerli','extra sweet','sehr süß','extra zoet','très sucré','molto zucchero','muy dulce')
k('o_acik','açık','light','schwach','licht','léger','leggero','suave')
k('o_demli','demli','strong','kräftig','sterk','corsé','forte','cargado')
k('o_norm','normal süt','regular milk','normale Milch','gewone melk','lait normal','latte normale','leche normal')
k('o_lakt','laktozsuz süt','lactose-free milk','laktosefreie Milch','lactosevrije melk','lait sans lactose','latte senza lattosio','leche sin lactosa')
k('o_yulaf','yulaf sütü','oat milk','Haferdrink','haverdrank','boisson d’avoine','bevanda d’avena','bebida de avena')
k('o_bissiz','bisküvisiz','no biscuit','ohne Keks','zonder koekje','sans biscuit','senza biscotto','sin galleta')
k('o_loksuz','lokumsuz','no Turkish delight','ohne Lokum','zonder lokum','sans loukoum','senza lokum','sin lokum')
k('o_sutya','yanında süt','milk on the side','Milch dazu','melk erbij','lait à part','latte a parte','leche aparte')
k('o_buzsuz','buzsuz','no ice','ohne Eiswürfel','zonder ijsblokjes','sans glaçons','senza ghiaccio','sin hielo')
k('o_nansiz','nanesiz','no mint','ohne Minze','zonder munt','sans menthe','senza menta','sin menta')
k('o_limsiz','limonsuz','no lemon','ohne Zitrone','zonder citroen','sans citron','senza limone','sin limón')
k('o_ikicat','iki çatalla','two forks','mit zwei Gabeln','met twee vorken','avec deux fourchettes','con due forchette','con dos tenedores')
k('o_ilik','ılık','warm','warm','warm','tiède','tiepido','templado')
k('o_donsuz','dondurmasız','no ice cream','ohne Vanilleeis','zonder vanille-ijs','sans glace','senza gelato','sin helado')
k('o_cokp','çok kızarmış','well toasted','gut gebräunt','extra gebakken','bien grillé','ben tostato','bien tostado')
k('o_domsuz','domatessiz','no tomato','ohne Tomate','zonder tomaat','sans tomate','senza pomodoro','sin tomate')
k('o_peysiz','peynirsiz','no cheese','ohne Käse','zonder kaas','sans fromage','senza formaggio','sin queso')
k('o_sosayri','sosu ayrı','dressing on the side','Dressing extra','dressing apart','sauce à part','condimento a parte','aliño aparte')
k('o_cevsiz','cevizsiz','no walnuts','ohne Walnüsse','zonder walnoten','sans noix','senza noci','sin nueces')
k('o_sogsuz','soğansız','no onion','ohne Zwiebel','zonder ui','sans oignon','senza cipolla','sin cebolla')
# ürünler: ad, bölüm, fiyat, kalori, alerjen, tek seçim listesi, hazır seçim, ekler
U=[('cay',0,40,20,'',['acik','demli'],None,[]),('turk',0,90,60,'c',['sade','azs','orta','cok'],2,['loksuz']),('espresso',0,80,45,'gs',[],None,['bissiz']),('filtre',0,90,4,'',[],None,['sutya']),('latte',0,120,190,'s',['norm','lakt','yulaf'],0,[]),('kapucino',0,120,130,'s',['norm','lakt','yulaf'],0,[]),
 ('limonata',1,100,140,'',[],None,['buzsuz','nansiz']),('buzlulatte',1,130,160,'s',['norm','lakt','yulaf'],0,['buzsuz']),('soda',1,60,0,'',[],None,['buzsuz','limsiz']),
 ('cheesecake',2,160,420,'gsy',[],None,['ikicat']),('tiramisu',2,170,390,'gsy',[],None,['ikicat']),('brownie',2,140,450,'gsyc',[],None,['ilik','donsuz','ikicat']),
 ('tost',3,150,480,'gs',[],None,['cokp','domsuz']),('sandvic',3,180,520,'gsu',[],None,['domsuz','peysiz']),('makarna',3,220,640,'gs',[],None,['peysiz']),('salata',3,190,210,'c',[],None,['sosayri','cevsiz','sogsuz'])]
def kart(x,O):
    ad,b,f,kc,al,*_=x;o=O[ad]
    # resim: nesnenin gölgesiz kutusu 1x1 alana sığacak ölçek; küçük ürünler biraz küçük durur
    ol=min(150/o['ow'],138/o['oh'])*(.80+.20*min(1,max(o['ow'],o['oh'])/20));w=o['w']*ol;cx=o['ox']+o['ow']/2;cy=o['oy']+o['oh']/2
    st=f"width:{w/1.5:.1f}%;left:{50-cx*ol/1.5:.1f}%;top:{50-cy*ol/1.4:.1f}%"
    alk=''.join(f', <i data-i="a_{a}">{{{{a_{a}}}}}</i>' for a in al)
    return f'''<li class="kr" data-u="{ad}"><button class="koy" type="button" data-u="{ad}"><span class="sr"><span data-i="ekl">{{{{ekl}}}}</span> <span data-i="n_{ad}">{{{{n_{ad}}}}}</span></span><span class="rs"><img src="/media/masa/{ad}.webp" width="{round(o['w']*20)}" height="{round(o['h']*20)}" alt="" style="{st}" loading="lazy" decoding="async" draggable="false"></span><span class="ar" aria-hidden="true"></span></button>
<button class="bil" type="button" data-b="{ad}"><b data-i="n_{ad}">{{{{n_{ad}}}}}</b><span class="fy">{f} TL</span><span class="ay">{kc} kcal{alk}</span></button></li>'''
def c(v):return f"calc(var(--u)*{round(v,2):g})"
def yer(o,x,y):
    # masanın (x,y) cm noktasına oturan nesnenin kutusu ve içindeki resim
    return f'style="left:{c(x+o["ox"]-o["x"])};top:{c(-y*.866+o["oy"]-o["y"])};width:{c(o["ow"])};height:{c(o["oh"])}"',f'style="left:{c(-o["ox"])};top:{c(-o["oy"])};width:{c(o["w"])}"'
def govde(O):
    B=''
    for b in range(4):
        B+=f'<section class="bl" id="b{b}" aria-labelledby="bb{b}"><h2 id="bb{b}" data-i="b{b}">{{{{b{b}}}}}</h2><ul class="iz">\n'+'\n'.join(kart(x,O) for x in U if x[1]==b)+'\n</ul></section>\n'
    m=O['masa'];Y={'BOLUMLER':B.rstrip(),'MASA':f'style="left:{c(-m["x"])};top:{c(-m["y"])};width:{c(m["w"])}"'}
    Y['DANTEL'],Y['DANTELB']=yer(O['dantel'],0,0);Y['KART'],Y['KARTR']=yer(O['kart'],-25.5,1.5);Y['ZIL'],Y['ZILR']=yer(O['zil'],26,0)
    k=O['kart'];f=O.get('yuz') or [1.58,.26,10.33,10.0];Y['KARTY']=f'style="left:{c(f[0]-k["ox"])};top:{c(f[1]-k["oy"])};width:{c(f[2])};height:{c(f[3])}"'
    s=open(H+'kalip.html',encoding='utf-8').read()
    for q,v in Y.items():s=s.replace('%%'+q+'%%',v)
    assert '%%' not in s
    open(H+'govde.html','w',encoding='utf-8').write(s)
if __name__=='__main__':
    json.dump(T,open(H+'dil.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
    O=json.load(open('/home/user/emreyukseltr.github.io/media/masa/olcu.json' if os.path.exists('/home/user/emreyukseltr.github.io/media/masa/olcu.json') else H+'olcu.json'));govde(O)
    json.dump({k:{q:v[q] for q in ('w','h','x','y','ox','oy','ow','oh','r')} for k,v in O.items() if isinstance(v,dict) and k not in ('masa','dantel','kart','zil')},open(H+'olcuk.json','w'),separators=(',',':'))
    json.dump({'u':[dict(i=a,b=b,f=f,k=kc,a=al,**({'t':t} if t else {}),**({'z':z} if z is not None else {}),**({'n':n} if n else {})) for a,b,f,kc,al,t,z,n in U]},open(H+'urun.json','w'),separators=(',',':'))
    print(len(T),'anahtar')
