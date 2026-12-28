"""/ornekler sayfasının dilleri. Her dil: ARA satırları (sayfanın yazıları, sırası UI) + '---' + YENI örnekler (sırası SIRA) 'ad|açıklama'.
Eski örneklerin 20 dildeki adı ve açıklaması ana sayfanın dil dosyalarından gelir. Yeni örnek ekleyince SIRA'ya adını, her dile bir satır yaz; yazılmayan dilde İngilizcesi görünür."""
UI='bas h1 led mes mp isl ip say yh yp wa kh kp fi an'.split()
SIRA='butik-otel balikci steakhouse tesisatci zeytinyagi dalis-okulu balon-turu mali-musavir oto-cam asansor yatak nakis seramik tabela matbaa mermer saatci bal anaokulu surucu-kursu hali-yikama cam-balkon cilingir guvenlik-kamerasi kahve-kavurma parke dugun-fotografcisi petshop susi havuz boyaci gunes-enerjisi dondurma klima aydinlatma muzik-okulu bungalov dusakabin perde pizza spor-salonu telefon-tamiri is-hukuku'.split()
G={
'en':"""Website samples for {n} trades | EY Studios
Type your trade, see your site
{n} working samples. Type your name and they all open with it.
Your trade
For example hair salon
Your business name
For example Smith & Co
{n} samples
We have no sample for this trade yet
Write to us and we will prepare a first screen for your business.
Write on WhatsApp
Tell us which sample you like and we will build yours
Colours, texts and sections change to fit your business. The price is known up front.
See prices
Home page""",
'de':"""Website-Beispiele für {n} Berufe | EY Studios
Beruf eingeben, eigene Website sehen
{n} funktionierende Beispiele. Geben Sie Ihren Namen ein, und alle öffnen sich damit.
Ihr Beruf
Zum Beispiel Friseur
Name Ihres Unternehmens
Zum Beispiel Salon Weber
{n} Beispiele
Für diesen Beruf haben wir noch kein Beispiel
Schreiben Sie uns, und wir bereiten einen ersten Entwurf für Ihr Unternehmen vor.
Auf WhatsApp schreiben
Nennen Sie uns Ihr Lieblingsbeispiel, wir bauen Ihre Website
Farben, Texte und Bereiche passen wir an Ihr Unternehmen an. Der Preis steht vorher fest.
Preise ansehen
Startseite
---
Boutique-Hotel|Kommen Sie in der Dämmerung an, gehen Sie durch den Hof in Ihr Zimmer und treten Sie in den Morgen hinaus. Der Regler zeigt das Zimmer zu jeder Stunde.
Fischrestaurant|Dreißig Schritte vom nebligen Steg bis zum Fisch auf Eis. Wählen Sie den Fisch nach Monat und sagen Sie, wie er zubereitet wird.
Steakhouse|Gehen Sie von der Straße hinein: Die Türen öffnen sich, und Sie laufen bis ans Feuer. Schieben Sie die Temperatur, und das Fleisch verändert sich innen.
Klempner|Drehen Sie den roten Hebel am spritzenden Rohr nach unten: Das Wasser versiegt und zurück bleiben nur die letzten Tropfen.
Olivenölproduzent|Erntetag verschieben: Die Oliven am Zweig reifen von Grün zu Schwarz, das Öl im Teller wird golden.
Tauchschule|Das Lot nach unten ziehen: Mit der Tiefe verschwindet das Rot. Wo die Lampe hinleuchtet, kehren die Farben zurück.
Ballonfahrten|Brenner gedrückt halten: Der Ballon steigt über die Feenkamine und die Sonne geht auf. Datum wählen, und die Zeiten für diesen Morgen erscheinen.
Steuerberater|Tippen Sie auf eine zerknüllte Rechnung: Sie glättet sich, wird gebucht, und die fällige Umsatzsteuer sinkt.
Autoglas|Tippen Sie auf die Scheibe, der Stein schlägt ein, und mit jedem Tag Warten wächst der Riss
Aufzugsfirma|Drücken Sie eine Etage, fahren Sie in echter Geschwindigkeit hoch, und die Tür öffnet sich in einem anderen Gebäude
Matratzengeschäft|Lassen Sie die Kugel fallen und beobachten Sie das volle Glas daneben
Stickerei und Arbeitskleidung|Der getippte Name wird vor Ihren Augen in den Stoff gestickt
Keramikatelier|Formen Sie den Ton auf der Scheibe mit dem Finger, glasieren und brennen Sie ihn, und wählen Sie Ihren Kurstag.
Schilder und Leuchtreklame|Geben Sie den Namen Ihres Geschäfts ein und sehen Sie ihn an einer echten Fassade, bei Tag und beleuchtet am Abend.
Druckerei und Verpackung|Falten Sie Ihren Versandkarton am Bildschirm, geben Sie die Maße ein und drucken Sie Name oder Logo darauf. Mit Beispielpreis je Stückzahl.
Marmorwerkstatt|Wählen Sie den Stein, sehen Sie ihn in der Küche und schieben Sie die Maserung an ihren Platz. Mit Plattenbedarf und Beispielpreis.
Uhrmacher|Wählen Sie das Problem Ihrer Uhr. Sie öffnet sich Teil für Teil und zeigt, was wir prüfen. Dazu Armbänder zum Ausprobieren, Dauer und Preise.
Imkerei und Honig|Drei Honigsorten in drei Farben. Gießen Sie den Honig selbst über die Pfannkuchen, wählen Sie Ihr Glas und bestellen Sie per WhatsApp.
Kindergarten|Geben Sie den Namen Ihres Kindes ein, und Holzbuchstaben reihen sich auf. Danach wirft eine Kugel sie um. Drehen Sie an der Uhr und sehen Sie einen Tag bei uns.
Fahrschule|Lenken Sie, setzen Sie zurück und parken Sie zwischen zwei Autos ein. Wenn es hakt, zeigt es der Fahrlehrer. Tragen Sie Ihre Fahrstunden in den Kalender ein.
Teppichreinigung|Ziehen Sie den Abzieher über den Teppich: Der Schaum nimmt den Schmutz mit, die Farbe kommt zurück; Preis nach m² und Abholtag
Balkonverglasung|Glas mit dem Finger zuschieben: Der Regen bleibt draußen, der Boden trocknet, die Lampe geht an; Maß eingeben, Preis sehen
Schlüsseldienst|Schlüssel ins aufgeschnittene Schloss schieben, die Stifte heben sich und es dreht; Preis vorab, Standort per WhatsApp
Videoüberwachung|Ziehen Sie die Kamera durch den Laden: Was sie sieht, wird hell, der tote Winkel bleibt dunkel. Speicherdauer und Preis sehen Sie sofort.
Kaffeerösterei|Die Bohnen rösten Minute für Minute von Grün zu Schwarz und springen beim Crack. Stoppen Sie, wann Sie möchten, und bestellen Sie genau diese Röstung.
Parkettgeschäft|Tippen Sie auf den Boden, und das Parkett wird von dort Diele für Diele verlegt. Raummaße eingeben, Paketzahl ablesen.
Hochzeitsfotografie|Tippen Sie auf ein Gesicht und drehen Sie den Objektivring, der Hintergrund zerfließt zu Licht. Dazu die goldene Stunde Ihres Tages.
Zoohandlung|Gewicht verschieben, und die Tagesportion prasselt in den Messbecher. Der Kalender zeigt, wann der Sack leer ist.
Sushi-Bar mit laufendem Band|Teller antippen, und er kommt zu Ihnen. Die Tellerfarbe ist der Preis, die Bestellung geht vom Platz aus.
Poolbau und Poolpflege|Das Wasser berühren, und es kräuselt sich. Größe, Mosaik und Nachtlicht wählen und den Bau vom Aushub an verfolgen.
Malerbetrieb|Eine Wand antippen, und eine echte Rolle streicht den Raum. Quadratmeter und Preis stehen sofort da.
Solaranlagen|Die Sonne ziehen, Module aufs Dach legen und sehen, was das Haus am Tag und im Jahr erzeugt.
Eisdiele|Kugeln auf die Waffel setzen, der Turm wackelt und schmilzt. Danach bestellen oder eine Box reservieren.
Klimatechnik|Temperatur senken und mit der Wärmebildkamera sehen, wie die Kühle vom Gerät bis zum Bett wandert.
Lampengeschäft|Die Lampe durch einen echten Raum bewegen und sehen, wohin das Licht fällt.
Musikschule|Ein Klavier mit echtem Klang. Den leuchtenden Tasten folgen und das erste Stück an Freunde schicken.
Berghütten|Nacht wählen: Mond, Planeten und 4.000 Sterne stehen genau dort über dem Haus, wo sie sein werden.
Duschkabinen|Das beschlagene Glas freiwischen, dann Glas, Profil und Maß wählen. Der Preis erscheint sofort.
Rollos und Vorhänge|Am Rollo ziehen, und das Wohnzimmer wird wirklich dunkel. Stoff, Farbe, Maß und Preis auf einer Seite.
Pizzeria · QR-Speisekarte|Halb und halb. Die Pizza drehen, nach Personen teilen und direkt vom Tisch bestellen.
Fitnessstudio|Scheiben antippen und die Hantel beladen. Aus Ihren Wiederholungen ergibt sich das Trainingsgewicht.
Handy-Reparatur|Das gebrochene Glas abheben und ins Innere sehen. Das defekte Teil leuchtet, Dauer und Preis stehen daneben.
Anwalt für Arbeitsrecht|Jedes Arbeitsjahr lässt in der Fabrik einen Träger aufleuchten. Abfindung, Frist, Urlaub und letzter Klagetag.""",
'nl':"""Voorbeeldwebsites voor {n} beroepen | EY Studios
Typ uw beroep, zie uw website
{n} werkende voorbeelden. Typ uw naam en ze openen allemaal met uw naam.
Uw beroep
Bijvoorbeeld kapper
Naam van uw bedrijf
Bijvoorbeeld Salon De Vries
{n} voorbeelden
Voor dit beroep hebben we nog geen voorbeeld
Schrijf ons en we maken een eerste scherm voor uw bedrijf.
Schrijf via WhatsApp
Vertel ons welk voorbeeld u mooi vindt, dan bouwen wij uw site
Kleuren, teksten en onderdelen passen we aan uw bedrijf aan. De prijs is vooraf bekend.
Bekijk de prijzen
Startpagina
---
Boetiekhotel|Kom aan in de schemering, loop via de binnenplaats naar uw kamer en stap de ochtend in. Met de schuif ziet u de kamer op elk uur.
Visrestaurant|Dertig stappen van een mistige steiger naar de vis op ijs. Kies uw vis per maand en zeg hoe hij bereid wordt.
Steakhouse|Loop vanaf de straat naar binnen: de deuren gaan open en u loopt door tot aan het vuur. Schuif de temperatuur en het vlees verandert vanbinnen.
Loodgieter|Draai de rode hendel bij de spuitende leiding omlaag: het water stopt en alleen de laatste druppels vallen nog.
Olijfolieproducent|Verschuif de oogstdag: de olijven aan de tak rijpen van groen naar zwart en de olie in het schaaltje wordt goud.
Duikschool|Trek het lood omlaag: met de diepte verdwijnt het rood. Waar de lamp schijnt, komen de kleuren terug.
Ballonvaarten|Houd de brander ingedrukt: de ballon stijgt boven de feeënschoorstenen en de zon komt op. Kies een datum en u ziet de tijden van die ochtend.
Accountant|Tik op een verfrommelde factuur: hij strijkt glad, gaat de boeken in en de te betalen btw daalt.
Autoruiten|Tik op de ruit, de steen slaat in en met elke dag wachten groeit de barst
Liftbedrijf|Druk op een verdieping, reis op echte snelheid mee en de deur opent in een ander gebouw
Matrassenwinkel|Laat de bal vallen en kijk naar het volle glas ernaast
Borduurwerk en werkkleding|De naam die u typt wordt voor uw ogen in de stof geborduurd
Keramiekatelier|Vorm de klei op de draaischijf met uw vinger, glazuur en bak hem, en kies uw lesdag.
Reclameborden|Typ de naam van uw zaak en zie die op een echte gevel, overdag en 's avonds verlicht.
Drukkerij en verpakking|Vouw uw verzenddoos op het scherm, kies de maat en druk uw naam of logo erop. Met voorbeeldprijs per aantal.
Marmeratelier|Kies de steen, bekijk hem in de keuken en schuif de aders op hun plaats. Met het aantal platen en een voorbeeldprijs.
Horlogemaker|Kies wat er mis is met uw horloge. Het gaat laag voor laag open en toont het onderdeel dat we nakijken. Met bandjes om te proberen, tijd en prijs.
Imkerij en honing|Drie soorten honing in drie kleuren. Giet de honing zelf over de pannenkoeken, kies uw pot en bestel via WhatsApp.
Kleuterschool|Typ de naam van uw kind en houten letterblokken komen op een rij. Gooi ze daarna om met de bal. Draai aan de klok en bekijk een dag op school.
Rijschool|Draai aan het stuur, rijd achteruit en parkeer tussen twee auto's. Lukt het niet, dan doet de instructeur het voor. Zet daarna uw lessen in de kalender.
Tapijtreiniging|Trek de wisser over het kleed: het schuim neemt het vuil mee en de kleur komt terug; prijs per m² en ophaaldag kiezen
Balkonbeglazing|Schuif het glas dicht: de regen blijft buiten, de vloer droogt, de lamp gaat aan; maat invoeren en prijs zien
Slotenmaker|Schuif de sleutel in het opengewerkte slot, de pennen komen omhoog en het draait; prijs vooraf, locatie via WhatsApp
Camerabeveiliging|Sleep de camera door de winkel: wat zij ziet licht op, de dode hoek blijft donker. Bewaartijd en prijs ziet u meteen.
Koffiebranderij|De bonen branden minuut voor minuut van groen naar zwart en springen bij de crack. Stop wanneer u wilt en vraag om die branding.
Parketwinkel|Tik op de vloer en het parket wordt vanaf daar plank voor plank gelegd. Vul de maten in en zie hoeveel pakken u nodig hebt.
Trouwfotograaf|Tik op een gezicht en draai aan de lensring, de achtergrond smelt tot licht. Met het gouden uur van uw dag.
Dierenwinkel|Schuif het gewicht en de dagportie valt in de maatbeker. De kalender toont wanneer de zak leeg is.
Sushibar met lopende band|Tik op een bord en het komt naar u toe. De kleur van het bord is de prijs, bestellen doet u vanaf uw plek.
Zwembadbouw en onderhoud|Raak het water aan en het rimpelt. Kies maat, mozaïek en nachtlicht en zie hetzelfde bad vanaf de grond ontstaan.
Schilder|Tik op een muur en een echte roller verft de kamer. Vierkante meters en prijs staan er meteen.
Zonnepanelen|Sleep de zon, leg panelen op het dak en zie wat het huis per dag en per jaar opwekt.
IJssalon|Laat bollen op het hoorntje vallen, de toren wiebelt en smelt. Bestel hem of reserveer een doos.
Airconditioning|Zet de temperatuur lager en zie met een warmtecamera hoe de koelte naar het bed trekt.
Lampenwinkel|Beweeg de lamp door een echte kamer en zie waar het licht valt. Trek aan het koord en alles wordt donker.
Muziekschool|Een piano met echt geluid. Volg de verlichte toetsen en stuur uw eerste stuk naar een vriend.
Berghuisjes|Kies uw nacht: de maan, planeten en 4.000 sterren staan boven het huis precies waar ze dan zijn.
Douchecabines|Veeg het beslagen glas schoon en kies glas, profiel en maat. De prijs verschijnt meteen.
Raamdecoratie|Trek aan het rolgordijn en de kamer wordt echt donker. Stof, kleur, maat en prijs op één pagina.
Pizzeria · QR-menu|Half om half. Draai de pizza, verdeel hem over het aantal personen en bestel vanaf de tafel.
Sportschool|Tik op de schijven en laad een echte halter. Uit uw herhalingen volgt uw trainingsgewicht.
Telefoonreparatie|Til het gebroken glas op en kijk naar binnen. Het defecte onderdeel licht op, met tijd en prijs.
Advocaat arbeidsrecht|Elk gewerkt jaar verlicht een balk in de fabriek. Vergoeding, opzegtermijn, verlof en laatste dag.""",
'fr':"""Exemples de sites pour {n} métiers | EY Studios
Tapez votre métier, voyez votre site
{n} exemples qui fonctionnent. Tapez votre nom et ils s’ouvrent tous avec lui.
Votre métier
Par exemple coiffeur
Nom de votre entreprise
Par exemple Salon Martin
{n} exemples
Nous n’avons pas encore d’exemple pour ce métier
Écrivez-nous et nous préparerons un premier écran pour votre entreprise.
Écrire sur WhatsApp
Dites-nous quel exemple vous plaît, nous créons le vôtre
Couleurs, textes et rubriques s’adaptent à votre entreprise. Le prix est connu d’avance.
Voir les prix
Accueil
---
Hôtel de charme|Arrivez au crépuscule, traversez la cour jusqu’à votre chambre et sortez dans le matin. Le curseur montre la chambre à chaque heure.
Restaurant de poisson|Trente pas entre un ponton dans la brume et le poisson sur la glace. Choisissez-le selon le mois et dites comment le cuire.
Steakhouse|Entrez depuis la rue : les portes s’ouvrent et vous avancez jusqu’au feu. Réglez la température et l’intérieur de la viande change.
Plombier|Le tuyau gicle : abaissez la manette rouge, l’eau s’arrête et seules les dernières gouttes tombent.
Producteur d’huile d’olive|Faites glisser le jour de récolte : les olives passent du vert au noir et l’huile dans l’assiette devient dorée.
École de plongée|Tirez le plomb vers le bas : le rouge disparaît avec la profondeur. Là où la lampe éclaire, les couleurs reviennent.
Vols en montgolfière|Maintenez le brûleur allumé : la montgolfière s’élève au-dessus des cheminées de fées et le soleil se lève. Choisissez une date pour voir les horaires de ce matin-là.
Expert-comptable|Touchez une facture froissée : elle se défroisse, entre dans les comptes, et la TVA à payer baisse.
Vitrage automobile|Touchez le pare-brise, la pierre frappe, et la fissure avance à chaque jour d'attente
Ascensoriste|Appuyez sur un étage, montez à la vitesse réelle et la porte s'ouvre sur un autre immeuble
Magasin de matelas|Lâchez la boule et observez le verre plein juste à côté
Broderie et vêtements de travail|Le nom que vous tapez est brodé sous vos yeux
Atelier de céramique|Façonnez l'argile du doigt sur le tour, émaillez-la, cuisez-la, puis choisissez votre jour de cours.
Enseignes|Saisissez le nom de votre boutique et voyez-le sur une vraie façade, de jour comme éclairé le soir.
Imprimerie et emballage|Pliez votre boîte d'expédition à l'écran, donnez ses dimensions et imprimez votre nom ou logo. Prix indicatif selon la quantité.
Marbrerie|Choisissez la pierre, voyez-la dans la cuisine et faites glisser les veines à leur place. Avec le nombre de plaques et un prix indicatif.
Horloger|Choisissez le souci de votre montre : elle s'ouvre pièce par pièce et montre ce que nous vérifions. Bracelets à essayer, délais et prix.
Apiculteur|Trois miels, trois couleurs. Versez vous-même le miel sur les pancakes, choisissez votre pot et commandez par WhatsApp.
École maternelle|Écrivez le prénom de votre enfant : les cubes en bois s'alignent, puis une balle les renverse. Tournez l'horloge pour voir une journée à l'école.
Auto-école|Tournez le volant, reculez et garez-vous entre deux voitures. Si vous bloquez, le moniteur vous montre. Placez ensuite vos leçons dans le calendrier.
Lavage de tapis|Passez la raclette sur le tapis : la mousse emporte la saleté, la couleur revient ; prix au m² et jour d’enlèvement
Balcon vitré|Fermez les vitres du doigt : la pluie reste dehors, le sol sèche, la lampe s’allume ; entrez vos mesures, voyez le prix
Serrurier|Glissez la clé dans la serrure en coupe, les goupilles montent et elle tourne ; prix annoncé avant, position par WhatsApp
Vidéosurveillance|Déplacez la caméra dans le magasin : ce qu’elle voit s’éclaire, l’angle mort reste sombre. La durée d’enregistrement et le prix s’affichent aussitôt.
Torréfacteur|Les grains passent du vert au noir, minute par minute, et sautent quand ils craquent. Arrêtez au moment voulu et commandez cette torréfaction.
Magasin de parquet|Touchez le sol du salon et le parquet se pose lame par lame à partir de là. Entrez les dimensions, le nombre de paquets s’affiche.
Photographe de mariage|Touchez un visage et tournez la bague de l’objectif, l’arrière-plan fond en lumière. Avec l’heure dorée du jour choisi.
Animalerie|Faites glisser le poids, et la ration du jour tombe dans le verre doseur. Le calendrier montre quand le sac sera vide.
Bar à sushis sur tapis roulant|Touchez une assiette, elle vient à vous. Sa couleur donne le prix et la commande part de votre place.
Construction et entretien de piscines|Touchez l’eau, elle ondule. Choisissez taille, mosaïque et éclairage, puis suivez le chantier depuis le terrassement.
Peintre en bâtiment|Touchez un mur et un vrai rouleau peint la pièce. La surface et le prix s’affichent aussitôt.
Énergie solaire|Déplacez le soleil, posez des panneaux sur le toit et voyez la production du jour et de l’année.
Glacier|Déposez les boules sur le cornet, la tour vacille et fond. Commandez-la ou réservez une boîte.
Climatisation|Baissez la température et suivez à la caméra thermique la fraîcheur qui avance jusqu’au lit.
Magasin de luminaires|Déplacez la lampe dans une vraie pièce et voyez où tombe la lumière. Tirez le cordon, tout s’éteint.
École de musique|Un piano au son réel. Suivez les touches allumées et envoyez votre premier morceau à un ami.
Chalets de montagne|Choisissez votre nuit : lune, planètes et 4 000 étoiles sont au-dessus du chalet, à leur vraie place.
Parois de douche|Essuyez la vitre embuée, puis choisissez verre, profil et dimensions. Le prix s’affiche aussitôt.
Stores et rideaux|Tirez le store et le salon s’assombrit vraiment. Tissu, couleur, dimensions et prix sur une page.
Pizzeria · menu QR|Moitié-moitié. Tournez la pizza, partagez-la selon le nombre de personnes et commandez depuis la table.
Salle de sport|Touchez les disques et chargez une vraie barre. Vos répétitions donnent votre poids d’entraînement.
Réparation de téléphones|Soulevez la vitre cassée et regardez dedans. La pièce en panne s’éclaire, avec délai et prix.
Avocat en droit du travail|Chaque année travaillée éclaire une poutre de l’usine. Indemnité, préavis, congés et dernier jour pour agir.""",
'es':"""Ejemplos de webs para {n} oficios | EY Studios
Escriba su oficio y vea su web
{n} ejemplos que funcionan. Escriba su nombre y todos se abrirán con él.
Su oficio
Por ejemplo, peluquería
Nombre de su negocio
Por ejemplo, Peluquería García
{n} ejemplos
Todavía no tenemos un ejemplo para este oficio
Escríbanos y prepararemos una primera pantalla para su negocio.
Escribir por WhatsApp
Díganos qué ejemplo le gusta y haremos el suyo
Colores, textos y secciones se adaptan a su negocio. El precio se sabe desde el principio.
Ver precios
Inicio
---
Hotel boutique|Llegue al anochecer, cruce el patio hasta su habitación y salga a la mañana. Deslice el reloj para ver la habitación a cada hora.
Restaurante de pescado|Treinta pasos desde un muelle con niebla hasta el pescado sobre hielo. Elíjalo por mes y diga cómo lo quiere.
Asador|Entre desde la calle: las puertas se abren y camina hasta el fuego. Mueva la temperatura y el interior de la carne cambia.
Fontanero|La tubería pierde a chorro: gire la palanca roja hacia abajo, el agua se corta y solo caen las últimas gotas.
Productor de aceite de oliva|Deslice el día de la cosecha: las aceitunas pasan del verde al negro y el aceite del plato se vuelve dorado.
Escuela de buceo|Baje la plomada: el rojo desaparece con la profundidad. Donde alumbra la linterna, vuelven los colores.
Vuelos en globo|Mantenga encendido el quemador: el globo sube sobre las chimeneas de hadas y sale el sol. Elija una fecha y verá los horarios de esa mañana.
Asesor fiscal|Toque una factura arrugada: se alisa, pasa a los libros y el IVA a pagar baja.
Lunas de coche|Toque el parabrisas, llega la piedra y la grieta crece con cada día de espera
Empresa de ascensores|Pulse un piso, suba a velocidad real y la puerta se abre a otro edificio
Tienda de colchones|Suelte la bola y observe el vaso lleno que está al lado
Bordado y ropa de trabajo|El nombre que escribe se borda ante sus ojos
Taller de cerámica|Dé forma a la arcilla en el torno con el dedo, esmáltela, hornéela y elija el día de su clase.
Rótulos|Escriba el nombre de su tienda y véalo en una fachada real, de día e iluminado de noche.
Imprenta y embalaje|Pliegue su caja de envío en pantalla, elija la medida e imprima su nombre o logotipo. Con precio de ejemplo según la cantidad.
Marmolería|Elija la piedra, véala en la cocina y deslice las vetas hasta su sitio. Con el número de planchas y un precio de ejemplo.
Relojero|Elija qué le pasa a su reloj: se abre pieza a pieza y muestra lo que revisamos. Correas para probar, plazos y precios.
Apicultor|Tres mieles de tres colores. Vierta usted la miel sobre las tortitas, elija su tarro y haga el pedido por WhatsApp.
Escuela infantil|Escriba el nombre de su hijo y los bloques de madera se colocan solos. Luego derríbelos con la pelota. Gire el reloj y vea un día en la escuela.
Autoescuela|Gire el volante, dé marcha atrás y aparque entre dos coches. Si se atasca, el profesor se lo enseña. Después coloque sus clases en el calendario.
Lavado de alfombras|Pasa la rasqueta por la alfombra: la espuma se lleva la suciedad y vuelve el color; precio por m² y día de recogida
Balcón acristalado|Cierra los cristales con el dedo: la lluvia queda fuera, el suelo se seca y la lámpara se enciende; mide y ve el precio
Cerrajero|Empuja la llave en la cerradura cortada, los pernos suben y gira; precio por adelantado y ubicación por WhatsApp
Cámaras de seguridad|Arrastre la cámara por la tienda: lo que ve se ilumina y el punto ciego queda a oscuras. Los días de grabación y el precio aparecen al momento.
Tostador de café|Los granos pasan del verde al negro minuto a minuto y saltan al crujir. Detenga el tueste cuando quiera y pida ese punto.
Tienda de parquet|Toque el suelo del salón y el parquet se coloca tabla a tabla desde ese punto. Indique las medidas y verá cuántos paquetes necesita.
Fotógrafo de bodas|Toque un rostro y gire el anillo del objetivo: el fondo se deshace en luz. Con la hora dorada del día elegido.
Tienda de mascotas|Deslice el peso y la ración diaria cae en el vaso medidor. El calendario muestra cuándo se acaba el saco.
Sushi en cinta giratoria|Toque un plato y viene hacia usted. El color del plato es el precio y el pedido sale desde su sitio.
Construcción y cuidado de piscinas|Toque el agua y se ondula. Elija tamaño, mosaico y luz nocturna, y vea la obra desde la excavación.
Pintor|Toque una pared y un rodillo real pinta la habitación. Los metros y el precio salen al momento.
Energía solar|Mueva el sol, coloque paneles en el tejado y vea cuánto produce la casa al día y al año.
Heladería|Deje caer las bolas en el cucurucho: la torre se tambalea y se derrite. Pídala o reserve una caja.
Aire acondicionado|Baje la temperatura y siga con una cámara térmica cómo el frescor llega hasta la cama.
Tienda de lámparas|Mueva la lámpara por una sala real y vea dónde cae la luz. Tire del cordón y todo se oscurece.
Escuela de música|Un piano con sonido real. Siga las teclas iluminadas y envíe su primera pieza a un amigo.
Cabañas de montaña|Elija su noche: la luna, los planetas y 4.000 estrellas estarán sobre la casa en su lugar exacto.
Mamparas de ducha|Limpie el cristal empañado y elija vidrio, perfil y medida. El precio aparece al instante.
Estores y cortinas|Tire del estor y el salón se oscurece de verdad. Tejido, color, medida y precio en una página.
Pizzería · menú QR|Mitad y mitad. Gire la pizza, divídala según las personas y pida desde la mesa.
Gimnasio|Toque los discos y cargue una barra real. Sus repeticiones dan el peso de entrenamiento.
Reparación de móviles|Levante el cristal roto y mire dentro. La pieza averiada se ilumina, con plazo y precio.
Abogado laboralista|Cada año trabajado ilumina una viga de la fábrica. Indemnización, preaviso, vacaciones y último día para reclamar.""",
'pt':"""Exemplos de sites para {n} profissões | EY Studios
Escreva a sua profissão, veja o seu site
{n} exemplos funcionando. Escreva o seu nome e todos abrem com ele.
A sua profissão
Por exemplo, cabeleireiro
Nome da sua empresa
Por exemplo, Salão Silva
{n} exemplos
Ainda não temos um exemplo para esta profissão
Escreva para nós e preparamos uma primeira tela para a sua empresa.
Escrever no WhatsApp
Diga qual exemplo você gostou e criamos o seu
Cores, textos e seções adaptam-se à sua empresa. O preço é definido desde o início.
Ver preços
Página inicial
---
Hotel boutique|Chegue ao anoitecer, atravesse o pátio até ao quarto e saia para a manhã. Deslize o relógio e veja o quarto a cada hora.
Restaurante de peixe|Trinta passos de um pontão com nevoeiro até ao peixe no gelo. Escolha-o por mês e diga como o quer.
Steakhouse|Entre a partir da rua: as portas abrem-se e caminha até ao fogo. Deslize a temperatura e o interior da carne muda.
Canalizador|O cano está a jorrar: baixe a alavanca vermelha, a água para e só caem as últimas gotas.
Produtor de azeite|Deslize o dia da colheita: as azeitonas passam do verde ao preto e o azeite no prato fica dourado.
Escola de mergulho|Puxe o prumo para baixo: o vermelho desaparece com a profundidade. Onde a lanterna ilumina, as cores voltam.
Voos de balão|Mantenha o queimador aceso: o balão sobe sobre as chaminés de fadas e o sol nasce. Escolha uma data para ver os horários dessa manhã.
Contabilista|Toque numa fatura amarrotada: ela alisa-se, entra nos livros e o IVA a pagar desce.
Vidros de automóvel|Toque no para-brisas, vem a pedra e a fenda cresce a cada dia de espera
Empresa de elevadores|Carregue num andar, suba à velocidade real e a porta abre noutro edifício
Loja de colchões|Largue a bola e observe o copo cheio ao lado
Bordados e roupa de trabalho|O nome que escreve é bordado diante dos seus olhos
Ateliê de cerâmica|Molde o barro na roda com o dedo, vidre-o, leve-o ao forno e escolha o dia da sua aula.
Letreiros|Escreva o nome da sua loja e veja-o numa fachada real, de dia e iluminado à noite.
Gráfica e embalagem|Dobre a sua caixa de envio no ecrã, escolha a medida e imprima o seu nome ou logótipo. Com preço de exemplo por quantidade.
Marmoraria|Escolha a pedra, veja-a na cozinha e deslize os veios para o lugar certo. Com o número de placas e um preço de exemplo.
Relojoeiro|Escolha o problema do seu relógio: ele abre peça a peça e mostra o que verificamos. Braceletes para experimentar, prazos e preços.
Apicultor|Três méis, três cores. Verta o mel sobre as panquecas, escolha o seu frasco e encomende pelo WhatsApp.
Jardim de infância|Escreva o nome da criança e os blocos de madeira alinham-se. Depois derrube-os com a bola. Rode o relógio e veja um dia na escola.
Escola de condução|Rode o volante, faça marcha-atrás e estacione entre dois carros. Se ficar preso, o instrutor mostra como se faz. Depois marque as aulas no calendário.
Lavagem de tapetes|Passe o rodo no tapete: a espuma leva a sujidade e a cor volta; preço por m² e dia de recolha
Varanda envidraçada|Feche os vidros com o dedo: a chuva fica lá fora, o chão seca e a luz acende; insira a medida e veja o preço
Chaveiro|Empurre a chave na fechadura em corte, os pinos sobem e ela gira; preço antes, localização pelo WhatsApp
Câmaras de segurança|Arraste a câmara pela loja: o que ela vê ilumina-se e o ponto cego fica às escuras. O tempo de gravação e o preço aparecem de imediato.
Torrefação de café|Os grãos passam do verde ao preto, minuto a minuto, e saltam ao estalar. Pare quando quiser e peça essa torra.
Loja de pavimentos|Toque no chão da sala e o parquet é colocado tábua a tábua a partir daí. Indique as medidas e veja quantas embalagens precisa.
Fotógrafo de casamentos|Toque num rosto e rode o anel da objetiva: o fundo desfaz-se em luz. Com a hora dourada do dia escolhido.
Pet shop|Deslize o peso e a porção diária cai no copo medidor. O calendário mostra quando o saco acaba.
Sushi em tapete rolante|Toque em um prato e ele vem até você. A cor do prato é o preço e o pedido sai do seu lugar.
Construção e manutenção de piscinas|Toque na água e ela ondula. Escolha tamanho, mosaico e luz noturna e veja a obra desde a escavação.
Pintor|Toque em uma parede e um rolo real pinta o cômodo. A área e o preço aparecem logo.
Energia solar|Arraste o sol, coloque painéis no telhado e veja quanto a casa produz por dia e por ano.
Sorveteria|Deixe cair as bolas na casquinha: a torre balança e derrete. Peça-a ou reserve uma caixa.
Ar condicionado|Baixe a temperatura e siga com uma câmara térmica o ar fresco chegando até a cama.
Loja de iluminação|Mova a luminária por uma sala real e veja onde cai a luz. Puxe o cordão e tudo escurece.
Escola de música|Um piano com som real. Siga as teclas acesas e envie a primeira música a um amigo.
Chalés de montanha|Escolha a noite: a lua, os planetas e 4.000 estrelas surgem sobre a casa no lugar exato.
Box de banheiro|Limpe o vidro embaçado e escolha vidro, perfil e medida. O preço aparece logo.
Persianas e cortinas|Puxe a persiana e a sala escurece de verdade. Tecido, cor, medida e preço em uma só página.
Pizzaria · menu QR|Metade e metade. Gire a pizza, divida-a pelas pessoas e peça a partir da mesa.
Academia|Toque nas anilhas e carregue uma barra real. As suas repetições dão o peso de treino.
Conserto de celulares|Levante o vidro quebrado e veja por dentro. A peça com defeito acende, com prazo e preço.
Advogado trabalhista|Cada ano de trabalho ilumina uma viga da fábrica. Indenização, aviso prévio, férias e último dia para agir.""",
'it':"""Esempi di siti per {n} mestieri | EY Studios
Scriva il suo mestiere, veda il suo sito
{n} esempi funzionanti. Scriva il suo nome e si apriranno tutti con quello.
Il suo mestiere
Per esempio parrucchiere
Nome della sua attività
Per esempio Salone Rossi
{n} esempi
Per questo mestiere non abbiamo ancora un esempio
Ci scriva e prepareremo una prima schermata per la sua attività.
Scriva su WhatsApp
Ci dica quale esempio le piace e costruiremo il suo
Colori, testi e sezioni si adattano alla sua attività. Il prezzo si conosce fin dall’inizio.
Vedi i prezzi
Pagina iniziale
---
Boutique hotel|Arrivate al tramonto, attraversate la corte fino alla camera e uscite nel mattino. Spostate l’ora e guardate la camera cambiare.
Ristorante di pesce|Trenta passi da un pontile nella nebbia al pesce sul ghiaccio. Sceglietelo in base al mese e dite come cucinarlo.
Steakhouse|Entrate dalla strada: le porte si aprono e camminate fino al fuoco. Spostate la temperatura e l’interno della carne cambia.
Idraulico|Il tubo spruzza: abbassi la leva rossa, l’acqua si ferma e cadono solo le ultime gocce.
Produttore di olio d’oliva|Scorra il giorno della raccolta: le olive passano dal verde al nero e l’olio nel piatto diventa dorato.
Scuola di immersione|Tiri giù lo scandaglio: con la profondità il rosso scompare. Dove arriva la torcia, i colori tornano.
Voli in mongolfiera|Tenga acceso il bruciatore: la mongolfiera sale sopra i camini delle fate e sorge il sole. Scelga una data per vedere gli orari di quella mattina.
Commercialista|Tocchi una fattura stropicciata: si distende, entra nei libri e l’IVA da versare scende.
Vetri auto|Tocchi il parabrezza, arriva il sasso e la crepa cresce a ogni giorno di attesa
Ditta di ascensori|Prema un piano, salga a velocità reale e la porta si apre su un altro edificio
Negozio di materassi|Lasci cadere la palla e guardi il bicchiere pieno accanto
Ricamo e abbigliamento da lavoro|Il nome che scrive viene ricamato sotto i suoi occhi
Laboratorio di ceramica|Modelli l'argilla sul tornio con un dito, la smalti, la cuocia e scelga il giorno della lezione.
Insegne|Scriva il nome del Suo negozio e lo veda su una facciata vera, di giorno e illuminato la sera.
Tipografia e imballaggi|Pieghi la Sua scatola di spedizione sullo schermo, scelga le misure e stampi nome o logo. Con prezzo di esempio per quantità.
Marmista|Scelga la pietra, la veda in cucina e faccia scorrere le venature al loro posto. Con il numero di lastre e un prezzo di esempio.
Orologiaio|Scelga il problema del Suo orologio: si apre pezzo per pezzo e mostra cosa controlliamo. Cinturini da provare, tempi e prezzi.
Apicoltore|Tre mieli, tre colori. Versi il miele sui pancake, scelga il vasetto e ordini su WhatsApp.
Scuola dell'infanzia|Scrivete il nome del bambino e i cubi di legno si mettono in fila. Poi buttateli giù con la palla. Girate l'orologio e guardate una giornata a scuola.
Autoscuola|Girate il volante, fate retromarcia e parcheggiate tra due auto. Se vi bloccate, l'istruttore vi mostra come fare. Poi inserite le lezioni nel calendario.
Lavaggio tappeti|Passa il tergivetro sul tappeto: la schiuma porta via lo sporco e torna il colore; prezzo al m² e giorno di ritiro
Balcone vetrato|Chiudi i vetri con il dito: la pioggia resta fuori, il pavimento si asciuga, la lampada si accende; misura e prezzo subito
Fabbro|Spingi la chiave nella serratura in sezione, i perni salgono e gira; prezzo prima, posizione su WhatsApp
Videosorveglianza|Trascini la telecamera nel negozio: ciò che vede si illumina, l’angolo cieco resta buio. Durata delle registrazioni e prezzo compaiono subito.
Torrefazione|I chicchi passano dal verde al nero minuto dopo minuto e saltano quando scoppiettano. Fermi la tostatura quando vuole e la ordini così.
Negozio di parquet|Tocchi il pavimento e il parquet si posa asse dopo asse da quel punto. Inserisca le misure e vedrà quanti pacchi servono.
Fotografo di matrimoni|Toccate un volto e girate la ghiera dell’obiettivo: lo sfondo si scioglie in luce. Con l’ora d’oro del giorno scelto.
Negozio per animali|Spostate il peso e la razione del giorno cade nel misurino. Il calendario mostra quando finisce il sacco.
Sushi sul nastro|Tocchi un piatto e arriva da lei. Il colore del piatto è il prezzo e l’ordine parte dal suo posto.
Costruzione e cura di piscine|Tocchi l’acqua e si increspa. Scelga misura, mosaico e luci notturne, poi segua i lavori dallo scavo.
Imbianchino|Tocchi una parete e un vero rullo dipinge la stanza. Metri quadri e prezzo escono subito.
Energia solare|Sposti il sole, posi i pannelli sul tetto e veda quanto produce la casa al giorno e all’anno.
Gelateria|Lasci cadere le palline sul cono: la torre ondeggia e si scioglie. La ordini o prenoti una vaschetta.
Climatizzazione|Abbassi la temperatura e segua con la termocamera il fresco che arriva fino al letto.
Negozio di lampade|Muova la lampada in una stanza vera e veda dove cade la luce. Tiri il cordino e tutto si spegne.
Scuola di musica|Un pianoforte dal suono vero. Segua i tasti accesi e mandi il primo brano a un amico.
Chalet di montagna|Scelga la notte: luna, pianeti e 4.000 stelle saranno sopra la casa esattamente al loro posto.
Box doccia|Pulisca il vetro appannato e scelga vetro, profilo e misura. Il prezzo appare subito.
Tende e tende a rullo|Tiri la tenda e il soggiorno diventa davvero buio. Tessuto, colore, misura e prezzo in una pagina.
Pizzeria · menu QR|Metà e metà. Giri la pizza, la divida per il numero di persone e ordini dal tavolo.
Palestra|Tocchi i dischi e carichi un vero bilanciere. Dalle ripetizioni nasce il peso di allenamento.
Riparazione telefoni|Sollevi il vetro rotto e guardi dentro. Il pezzo guasto si illumina, con tempi e prezzo.
Avvocato del lavoro|Ogni anno di lavoro illumina una trave della fabbrica. Indennità, preavviso, ferie e ultimo giorno utile.""",
'pl':"""Przykładowe strony dla {n} branż | EY Studios
Wpisz branżę i zobacz swoją stronę
Działające przykłady: {n}. Proszę wpisać nazwę firmy, a wszystkie otworzą się z nią.
Państwa branża
Na przykład fryzjer
Nazwa firmy
Na przykład Salon Kowalska
Przykłady: {n}
Nie mamy jeszcze przykładu dla tej branży
Proszę do nas napisać, a przygotujemy pierwszy ekran dla Państwa firmy.
Napisz na WhatsApp
Proszę wskazać ulubiony przykład, a zbudujemy Państwa stronę
Kolory, teksty i sekcje dopasowujemy do firmy. Cena jest znana od początku.
Zobacz ceny
Strona główna
---
Hotel butikowy|Proszę przyjść o zmierzchu, przejść przez dziedziniec do pokoju i wyjść prosto w poranek. Suwak pokazuje pokój o każdej godzinie.
Restauracja rybna|Trzydzieści kroków od mglistego pomostu do ryb na lodzie. Proszę wybrać rybę według miesiąca i sposób jej przyrządzenia.
Steakhouse|Proszę wejść z ulicy: drzwi się otwierają, a droga prowadzi prosto do ognia. Proszę przesunąć temperaturę, a wnętrze mięsa się zmieni.
Hydraulik|Z rury tryska woda: proszę obrócić czerwoną dźwignię w dół, a woda ustanie i spadną tylko ostatnie krople.
Producent oliwy|Proszę przesunąć dzień zbioru: oliwki na gałązce ciemnieją z zielonych na czarne, a oliwa na talerzu staje się złota.
Szkoła nurkowania|Proszę pociągnąć ciężarek w dół: z głębokością znika czerwień. Tam, gdzie świeci latarka, kolory wracają.
Loty balonem|Proszę przytrzymać palnik: balon wznosi się nad skalnymi kominami i wschodzi słońce. Po wyborze daty widać godziny tego poranka.
Biuro rachunkowe|Proszę dotknąć zmiętej faktury: wygładza się, trafia do ksiąg, a VAT do zapłaty maleje.
Szyby samochodowe|Proszę dotknąć szyby, uderzy kamień, a pęknięcie rośnie z każdym dniem czekania
Firma windowa|Proszę wybrać piętro, wjechać z prawdziwą prędkością i zobaczyć, jak drzwi otwierają się w innym budynku
Sklep z materacami|Proszę upuścić kulę i obserwować pełną szklankę obok
Haft i odzież robocza|Wpisana nazwa zostaje wyhaftowana na Państwa oczach
Pracownia ceramiki|Proszę uformować glinę palcem na kole, poszkliwić ją, wypalić i wybrać dzień zajęć.
Szyldy i reklamy świetlne|Proszę wpisać nazwę sklepu i zobaczyć ją na prawdziwej fasadzie, w dzień i podświetloną wieczorem.
Drukarnia i opakowania|Proszę złożyć karton wysyłkowy na ekranie, podać wymiary i nadrukować nazwę lub logo. Z przykładową ceną dla nakładu.
Zakład kamieniarski|Proszę wybrać kamień, zobaczyć go w kuchni i przesunąć żyłki na miejsce. Z liczbą płyt i przykładową ceną.
Zegarmistrz|Proszę wybrać, co dolega zegarkowi. Otworzy się część po części i pokaże, co sprawdzamy. Do tego paski do przymierzenia, czas i ceny.
Pasieka i miód|Trzy miody w trzech kolorach. Proszę samodzielnie polać naleśniki, wybrać słoik i zamówić przez WhatsApp.
Przedszkole|Proszę wpisać imię dziecka, a drewniane klocki ułożą się w rząd. Potem można je przewrócić piłką. Obrót zegara pokazuje dzień w przedszkolu.
Szkoła jazdy|Proszę skręcić kierownicą, cofnąć i zaparkować między dwoma autami. W razie kłopotu pokaże to instruktor. Potem można wpisać lekcje do kalendarza.
Pranie dywanów|Przeciągnij ściągaczkę po dywanie: piana zabiera brud, kolor wraca; cena za m² i dzień odbioru
Zabudowa balkonu|Zasuń szyby palcem: deszcz zostaje na zewnątrz, podłoga schnie, lampa się zapala; podaj wymiar i zobacz cenę
Ślusarz|Wsuń klucz do przeciętego zamka, zapadki się unoszą i zamek się obraca; cena z góry, lokalizacja przez WhatsApp
Monitoring wizyjny|Proszę przeciągnąć kamerę po sklepie: to, co widzi, rozjaśnia się, a martwe pole pozostaje ciemne. Czas nagrań i cena pojawiają się od razu.
Palarnia kawy|Ziarna minuta po minucie przechodzą od zieleni do czerni i podskakują przy pękaniu. Można zatrzymać w dowolnej chwili i zamówić taki stopień.
Sklep z parkietami|Proszę dotknąć podłogi, a parkiet ułoży się od tego miejsca deska po desce. Po podaniu wymiarów widać liczbę paczek.
Fotograf ślubny|Proszę dotknąć twarzy i obrócić pierścień obiektywu, tło rozpłynie się w światło. Jest też złota godzina wybranego dnia.
Sklep zoologiczny|Przesuń wagę, a dzienna porcja wsypie się do miarki. Kalendarz pokaże, kiedy worek się skończy.
Sushi na taśmie|Dotknięty talerz sam podjeżdża. Kolor talerza to cena, a zamówienie wychodzi prosto z miejsca.
Budowa i pielęgnacja basenów|Dotknięta woda faluje. Rozmiar, mozaika i nocne światło do wyboru, a budowę widać od wykopu.
Malarz|Dotknięcie ściany uruchamia prawdziwy wałek. Metry i cena pojawiają się od razu.
Fotowoltaika|Przesuwane słońce, panele układane na dachu i produkcja domu na dzień i na rok.
Lodziarnia|Gałki spadają na rożek, wieża się chwieje i topnieje. Można ją zamówić albo zarezerwować pudełko.
Klimatyzacja|Niższa temperatura i kamera termowizyjna: widać, jak chłód dociera do łóżka.
Sklep z lampami|Lampę przesuwa się po prawdziwym pokoju i widać, gdzie pada światło. Jedno pociągnięcie sznurka i jest ciemno.
Szkoła muzyczna|Pianino o prawdziwym brzmieniu. Podświetlone klawisze prowadzą przez pierwszy utwór.
Domki w górach|Po wyborze nocy księżyc, planety i 4000 gwiazd stoją nad domem dokładnie tam, gdzie będą.
Kabiny prysznicowe|Zaparowaną szybę można przetrzeć dłonią, potem wybrać szkło, profil i wymiar. Cena od razu.
Rolety i zasłony|Pociągnięta roleta naprawdę zaciemnia salon. Tkanina, kolor, wymiar i cena na jednej stronie.
Pizzeria · menu QR|Pół na pół. Pizzę można obrócić, podzielić na osoby i zamówić od stolika.
Siłownia|Dotknięte talerze ładują prawdziwą sztangę. Z liczby powtórzeń wychodzi ciężar treningowy.
Naprawa telefonów|Podniesiona szybka odsłania wnętrze. Uszkodzona część świeci, obok czas i cena.
Adwokat prawa pracy|Każdy przepracowany rok zapala belkę w fabryce. Odprawa, wypowiedzenie, urlop i ostatni dzień na pozew.""",
'ro':"""Exemple de site pentru {n} meserii | EY Studios
Scrieți meseria, vedeți site-ul
{n} exemple funcționale. Scrieți numele și toate se deschid cu el.
Meseria dumneavoastră
De exemplu coafor
Numele afacerii
De exemplu Salon Popescu
Exemple: {n}
Nu avem încă un exemplu pentru această meserie
Scrieți-ne și pregătim un prim ecran pentru afacerea dumneavoastră.
Scrieți pe WhatsApp
Spuneți-ne ce exemplu vă place și îl construim pe al dumneavoastră
Culorile, textele și secțiunile se adaptează afacerii. Prețul se știe de la început.
Vedeți prețurile
Pagina principală
---
Hotel boutique|Sosiți la amurg, treceți prin curte până în cameră și ieșiți în dimineață. Mutați ora și vedeți camera în fiecare moment al zilei.
Restaurant pescăresc|Treizeci de pași de la un ponton în ceață până la peștele de pe gheață. Alegeți peștele după lună și cum să fie gătit.
Steakhouse|Intrați de pe stradă: ușile se deschid și mergeți până la foc. Mutați temperatura și interiorul cărnii se schimbă.
Instalator|Țeava țâșnește: rotiți maneta roșie în jos, apa se oprește și mai cad doar ultimele picături.
Producător de ulei de măsline|Glisați ziua recoltei: măslinele trec de la verde la negru, iar uleiul din farfurie devine auriu.
Școală de scufundări|Trageți greutatea în jos: roșul dispare odată cu adâncimea. Unde luminează lanterna, culorile revin.
Zboruri cu balonul|Țineți arzătorul aprins: balonul urcă deasupra hornurilor de piatră și răsare soarele. Alegeți o dată și vedeți orele din acea dimineață.
Contabil|Atingeți o factură mototolită: se netezește, intră în registre, iar TVA-ul de plată scade.
Parbrize auto|Atingeți parbrizul, vine piatra, iar fisura crește cu fiecare zi de așteptare
Firmă de ascensoare|Apăsați un etaj, urcați cu viteza reală și ușa se deschide în altă clădire
Magazin de saltele|Lăsați bila să cadă și priviți paharul plin de alături
Broderie și haine de lucru|Numele scris este brodat sub ochii dumneavoastră
Atelier de ceramică|Modelați lutul pe roată cu degetul, smălțuiți-l, ardeți-l și alegeți ziua cursului.
Firme luminoase|Scrieți numele magazinului și vedeți-l pe o fațadă reală, ziua și luminat seara.
Tipografie și ambalaje|Pliați cutia de expediere pe ecran, alegeți dimensiunea și imprimați numele sau sigla. Cu preț orientativ după cantitate.
Atelier de marmură|Alegeți piatra, vedeți-o în bucătărie și glisați venele la locul lor. Cu numărul de plăci și un preț orientativ.
Ceasornicar|Alegeți problema ceasului: se deschide piesă cu piesă și arată ce verificăm. Curele de probat, durată și prețuri.
Apicultor|Trei sortimente de miere, trei culori. Turnați mierea peste clătite, alegeți borcanul și comandați pe WhatsApp.
Grădiniță|Scrieți numele copilului și cuburile de lemn se așază la rând. Apoi dărâmați-le cu mingea. Rotiți ceasul și vedeți o zi la grădiniță.
Școală de șoferi|Rotiți volanul, dați înapoi și parcați între două mașini. Dacă vă blocați, instructorul vă arată cum se face. Apoi puneți lecțiile în calendar.
Spălătorie de covoare|Trageți racleta pe covor: spuma ia murdăria, culoarea revine; preț pe m² și ziua ridicării
Închidere de balcon|Închideți sticla cu degetul: ploaia rămâne afară, podeaua se usucă, lampa se aprinde; introduceți mărimea, vedeți prețul
Lăcătuș|Împingeți cheia în yala secționată, pinii urcă și se rotește; preț dinainte, locația pe WhatsApp
Supraveghere video|Trageți camera prin magazin: ce vede se luminează, iar unghiul mort rămâne întunecat. Durata înregistrărilor și prețul apar imediat.
Prăjitorie de cafea|Boabele trec de la verde la negru, minut cu minut, și sar când pocnesc. Opriți când doriți și cereți exact acea prăjire.
Magazin de parchet|Atingeți podeaua și parchetul se montează de acolo, scândură cu scândură. Introduceți dimensiunile și aflați câte pachete vă trebuie.
Fotograf de nuntă|Atingeți un chip și rotiți inelul obiectivului, iar fundalul se topește în lumină. Cu ora de aur a zilei alese.
Pet shop|Glisați greutatea, iar porția zilnică se toarnă în paharul gradat. Calendarul arată când se termină sacul.
Sushi pe bandă|Atingeți o farfurie și vine la dumneavoastră. Culoarea ei este prețul, iar comanda pleacă de la loc.
Construcție și întreținere piscine|Atingeți apa și face valuri. Alegeți mărimea, mozaicul și lumina de noapte și urmăriți lucrarea de la săpătură.
Zugrav|Atingeți un perete și un trafalet real vopsește camera. Suprafața și prețul apar imediat.
Energie solară|Mutați soarele, puneți panouri pe acoperiș și vedeți cât produce casa pe zi și pe an.
Gelaterie|Puneți cupele pe cornet: turnul se clatină și se topește. Comandați-l sau rezervați o cutie.
Aer condiționat|Coborâți temperatura și urmăriți cu camera termică răcoarea care ajunge până la pat.
Magazin de corpuri de iluminat|Mișcați lampa într-o cameră reală și vedeți unde cade lumina. Trageți de șnur și se face întuneric.
Școală de muzică|Un pian cu sunet real. Urmați clapele aprinse și trimiteți prima piesă unui prieten.
Cabane de munte|Alegeți noaptea: luna, planetele și 4.000 de stele apar deasupra casei exact unde vor fi.
Cabine de duș|Ștergeți sticla aburită, apoi alegeți sticla, profilul și dimensiunea. Prețul apare imediat.
Rolete și perdele|Trageți ruleta și livingul chiar se întunecă. Material, culoare, dimensiune și preț pe o pagină.
Pizzerie · meniu QR|Jumătate-jumătate. Rotiți pizza, împărțiți-o la numărul de persoane și comandați de la masă.
Sală de fitness|Atingeți discurile și încărcați o bară reală. Din repetări rezultă greutatea de antrenament.
Reparații telefoane|Ridicați sticla spartă și priviți înăuntru. Piesa defectă se luminează, cu durată și preț.
Avocat dreptul muncii|Fiecare an lucrat aprinde o grindă în fabrică. Compensație, preaviz, concediu și ultima zi de depunere.""",
'sv':"""Webbplatsexempel för {n} yrken | EY Studios
Skriv ert yrke, se er webbplats
{n} fungerande exempel. Skriv ert namn så öppnas alla med det.
Ert yrke
Till exempel frisör
Företagets namn
Till exempel Salong Lindberg
{n} exempel
Vi har inget exempel för det här yrket ännu
Skriv till oss så förbereder vi en första vy för ert företag.
Skriv på WhatsApp
Berätta vilket exempel ni gillar så bygger vi ert
Färger, texter och delar anpassas till ert företag. Priset är känt från början.
Se priser
Startsida
---
Boutiquehotell|Kom i skymningen, gå genom gården till ert rum och kliv ut i morgonen. Dra i klockan och se rummet vid varje timme.
Fiskrestaurang|Trettio steg från en dimmig brygga till fisken på is. Välj fisk efter månad och säg hur den ska tillagas.
Steakhouse|Gå in från gatan: dörrarna öppnas och ni går ända fram till elden. Dra i temperaturen och köttet förändras inuti.
Rörmokare|Röret sprutar: vrid den röda spaken nedåt så stannar vattnet och bara de sista dropparna faller.
Olivoljeproducent|Dra i skördedagen: oliverna på grenen mognar från grönt till svart och oljan på fatet blir gyllene.
Dykskola|Dra ner lodet: det röda försvinner med djupet. Där lampan lyser kommer färgerna tillbaka.
Ballongflygningar|Håll brännaren tänd: ballongen stiger över klippskorstenarna och solen går upp. Välj ett datum så visas tiderna för den morgonen.
Redovisningskonsult|Tryck på en skrynklig faktura: den slätas ut, bokförs och momsen att betala sjunker.
Bilglas|Tryck på rutan, stenen slår i och sprickan växer för varje dag ni väntar
Hissfirma|Tryck på en våning, åk upp i verklig hastighet och dörren öppnas mot en annan byggnad
Madrassbutik|Släpp klotet och se på det fulla glaset bredvid
Brodyr och arbetskläder|Namnet du skriver broderas på tyget framför dina ögon
Keramikverkstad|Forma leran på drejskivan med fingret, glasera och bränn den och välj sedan kursdag.
Skyltar|Skriv butikens namn och se det på en riktig fasad, på dagen och upplyst på kvällen.
Tryckeri och förpackning|Vik er fraktlåda på skärmen, välj mått och tryck ert namn eller er logotyp. Med exempelpris per antal.
Marmorverkstad|Välj sten, se den i köket och dra ådringen på plats. Med antal skivor och ett exempelpris.
Urmakare|Välj vad som är fel på klockan. Den öppnas del för del och visar vad vi kontrollerar. Prova armband och se tid och pris.
Biodlare och honung|Tre sorters honung i tre färger. Häll själv honungen över pannkakorna, välj burk och beställ via WhatsApp.
Förskola|Skriv barnets namn så ställer träklossarna upp sig. Vält dem sedan med bollen. Vrid på klockan och se en dag på förskolan.
Trafikskola|Vrid på ratten, backa och parkera mellan två bilar. Om det kör ihop sig visar läraren hur man gör. Lägg sedan in lektionerna i kalendern.
Mattvätt|Dra skrapan över mattan: skummet tar smutsen och färgen kommer tillbaka; pris per m² och hämtningsdag
Inglasad balkong|Dra igen glaset: regnet stannar ute, golvet torkar, lampan tänds; ange mått och se priset
Låssmed|Skjut in nyckeln i det uppskurna låset, stiften lyfts och det vrids; pris i förväg, plats via WhatsApp
Kameraövervakning|Dra kameran genom butiken: det den ser lyses upp, döda vinkeln förblir mörk. Lagringstid och pris visas direkt.
Kafferosteri|Bönorna rostas minut för minut från grönt till svart och hoppar när de spricker. Stoppa när ni vill och beställ just den rostningen.
Parkettbutik|Tryck på golvet så läggs parketten bräda för bräda därifrån. Ange rummets mått och se hur många paket som behövs.
Bröllopsfotograf|Tryck på ett ansikte och vrid på objektivringen, så smälter bakgrunden till ljus. Med den gyllene timmen för vald dag.
Djuraffär|Dra i vikten så rasar dagsransonen ner i måttet. Kalendern visar när säcken tar slut.
Sushi på löpande band|Tryck på ett fat så kommer det till er. Fatets färg är priset och beställningen går från er plats.
Poolbygge och poolskötsel|Rör vid vattnet så krusas det. Välj storlek, mosaik och nattljus och följ bygget från grävningen.
Målare|Tryck på en vägg så målar en riktig roller rummet. Yta och pris visas direkt.
Solenergi|Dra solen, lägg paneler på taket och se vad huset ger per dag och per år.
Glassbar|Släpp kulor på struten, tornet svajar och smälter. Beställ det eller boka en låda.
Luftkonditionering|Sänk temperaturen och följ svalkan till sängen med en värmekamera.
Lampbutik|Flytta lampan i ett riktigt rum och se var ljuset faller. Dra i snöret så blir allt mörkt.
Musikskola|Ett piano med riktigt ljud. Följ de tända tangenterna och skicka första låten till en vän.
Fjällstugor|Välj natt: månen, planeterna och 4 000 stjärnor står över huset exakt där de kommer att vara.
Duschväggar|Torka av det immiga glaset och välj glas, profil och mått. Priset kommer direkt.
Rullgardiner och gardiner|Dra i gardinen så blir rummet mörkt på riktigt. Tyg, färg, mått och pris på en sida.
Pizzeria · QR-meny|Hälften var. Snurra pizzan, dela den efter antal personer och beställ från bordet.
Gym|Tryck på vikterna och lasta en riktig stång. Era repetitioner ger träningsvikten.
Mobilreparation|Lyft det spruckna glaset och titta in. Den trasiga delen lyser upp, med tid och pris.
Advokat i arbetsrätt|Varje arbetat år tänder en balk i fabriken. Avgångsvederlag, uppsägning, semester och sista dag.""",
'el':"""Δείγματα ιστοσελίδων για {n} επαγγέλματα | EY Studios
Γράψτε το επάγγελμά σας, δείτε τη σελίδα σας
{n} δείγματα που λειτουργούν. Γράψτε το όνομά σας και όλα ανοίγουν με αυτό.
Το επάγγελμά σας
Για παράδειγμα κομμωτήριο
Όνομα επιχείρησης
Για παράδειγμα Κομμωτήριο Μαρία
{n} δείγματα
Δεν έχουμε ακόμη δείγμα για αυτό το επάγγελμα
Γράψτε μας και θα ετοιμάσουμε μια πρώτη οθόνη για την επιχείρησή σας.
Γράψτε μας στο WhatsApp
Πείτε μας ποιο δείγμα σας αρέσει και θα φτιάξουμε το δικό σας
Χρώματα, κείμενα και ενότητες προσαρμόζονται στην επιχείρησή σας. Η τιμή είναι γνωστή από την αρχή.
Δείτε τις τιμές
Αρχική σελίδα
---
Μπουτίκ ξενοδοχείο|Φτάστε το σούρουπο, περάστε από την αυλή στο δωμάτιό σας και βγείτε στο πρωινό. Σύρετε την ώρα και δείτε το δωμάτιο όλη τη μέρα.
Ψαροταβέρνα|Τριάντα βήματα από μια ομιχλώδη προβλήτα ως τα ψάρια στον πάγο. Διαλέξτε ψάρι ανά μήνα και πείτε πώς θα μαγειρευτεί.
Steakhouse|Μπείτε από τον δρόμο: οι πόρτες ανοίγουν και περπατάτε μέχρι τη φωτιά. Σύρετε τη θερμοκρασία και το εσωτερικό του κρέατος αλλάζει.
Υδραυλικός|Ο σωλήνας εκτοξεύει νερό: γυρίστε τον κόκκινο μοχλό προς τα κάτω, το νερό σταματά και πέφτουν μόνο οι τελευταίες σταγόνες.
Παραγωγός ελαιολάδου|Σύρετε την ημέρα συγκομιδής: οι ελιές ωριμάζουν από πράσινες σε μαύρες και το λάδι στο πιάτο γίνεται χρυσό.
Σχολή καταδύσεων|Τραβήξτε το βαρίδι προς τα κάτω: το κόκκινο χάνεται με το βάθος. Όπου πέφτει ο φακός, τα χρώματα επιστρέφουν.
Πτήσεις με αερόστατο|Κρατήστε αναμμένο τον καυστήρα: το αερόστατο ανεβαίνει πάνω από τις καμινάδες των νεράιδων και ο ήλιος ανατέλλει. Διαλέξτε ημερομηνία για να δείτε τις ώρες εκείνου του πρωινού.
Λογιστής|Αγγίξτε ένα τσαλακωμένο τιμολόγιο: ισιώνει, περνά στα βιβλία και ο ΦΠΑ προς πληρωμή μειώνεται.
Κρύσταλλα αυτοκινήτων|Αγγίξτε το παρμπρίζ, έρχεται η πέτρα και η ρωγμή μεγαλώνει κάθε μέρα που περιμένετε
Εταιρεία ανελκυστήρων|Πατήστε έναν όροφο, ανεβείτε με πραγματική ταχύτητα και η πόρτα ανοίγει σε άλλο κτίριο
Κατάστημα στρωμάτων|Αφήστε την μπάλα να πέσει και δείτε το γεμάτο ποτήρι δίπλα
Κέντημα και ρούχα εργασίας|Το όνομα που γράφετε κεντιέται μπροστά στα μάτια σας
Εργαστήρι κεραμικής|Πλάστε τον πηλό στον τροχό με το δάχτυλο, γυαλώστε τον, ψήστε τον και διαλέξτε ημέρα μαθήματος.
Επιγραφές|Γράψτε το όνομα του καταστήματός σας και δείτε το σε πραγματική πρόσοψη, τη μέρα και φωτισμένο το βράδυ.
Τυπογραφείο και συσκευασία|Διπλώστε το κουτί αποστολής στην οθόνη, δώστε διαστάσεις και τυπώστε το όνομα ή το λογότυπό σας. Με ενδεικτική τιμή ανά ποσότητα.
Μαρμαράς|Επιλέξτε πέτρα, δείτε τη στην κουζίνα και σύρετε τα νερά στη θέση τους. Με αριθμό πλακών και ενδεικτική τιμή.
Ωρολογοποιός|Επιλέξτε τι έχει το ρολόι σας: ανοίγει κομμάτι κομμάτι και δείχνει τι ελέγχουμε. Λουράκια για δοκιμή, χρόνοι και τιμές.
Μελισσοκόμος|Τρία μέλια, τρία χρώματα. Ρίξτε εσείς το μέλι στις τηγανίτες, διαλέξτε βάζο και παραγγείλετε μέσω WhatsApp.
Νηπιαγωγείο|Γράψτε το όνομα του παιδιού σας και τα ξύλινα τουβλάκια μπαίνουν στη σειρά. Μετά ρίξτε τα με την μπάλα. Γυρίστε το ρολόι και δείτε μια μέρα στο σχολείο.
Σχολή οδηγών|Στρίψτε το τιμόνι, κάντε όπισθεν και παρκάρετε ανάμεσα σε δύο αυτοκίνητα. Αν δυσκολευτείτε, σας δείχνει ο εκπαιδευτής. Μετά βάλτε τα μαθήματα στο ημερολόγιο.
Καθαρισμός χαλιών|Περάστε τη σπάτουλα στο χαλί: ο αφρός παίρνει τη βρωμιά και το χρώμα επιστρέφει· τιμή ανά m² και ημέρα παραλαβής
Υαλοστάσια μπαλκονιού|Κλείστε τα τζάμια με το δάχτυλο: η βροχή μένει έξω, το πάτωμα στεγνώνει, η λάμπα ανάβει· δώστε μέτρα, δείτε τιμή
Κλειδαράς|Σπρώξτε το κλειδί στην τομή της κλειδαριάς, οι πείροι ανεβαίνουν και γυρίζει· τιμή από πριν, τοποθεσία στο WhatsApp
Κάμερες ασφαλείας|Σύρετε την κάμερα μέσα στο κατάστημα: ό,τι βλέπει φωτίζεται, το τυφλό σημείο μένει σκοτεινό. Ο χρόνος εγγραφής και η τιμή εμφανίζονται αμέσως.
Καβουρδιστήριο καφέ|Οι κόκκοι καβουρδίζονται λεπτό προς λεπτό από πράσινοι σε μαύρους και πηδούν όταν σκάνε. Σταματήστε όποτε θέλετε και ζητήστε αυτό το καβούρδισμα.
Κατάστημα παρκέ|Αγγίξτε το πάτωμα και το παρκέ στρώνεται από εκεί, σανίδα σανίδα. Δώστε τις διαστάσεις και δείτε πόσα πακέτα χρειάζεστε.
Φωτογράφος γάμου|Αγγίξτε ένα πρόσωπο και γυρίστε το δαχτυλίδι του φακού, το φόντο λιώνει σε φως. Με τη χρυσή ώρα της ημέρας σας.
Pet shop|Σύρετε το βάρος και η ημερήσια μερίδα πέφτει στον δοσομετρητή. Το ημερολόγιο δείχνει πότε τελειώνει το σακί.
Σούσι σε κυλιόμενη ταινία|Αγγίξτε ένα πιάτο και έρχεται σε εσάς. Το χρώμα του είναι η τιμή και η παραγγελία φεύγει από τη θέση σας.
Κατασκευή και φροντίδα πισίνας|Αγγίξτε το νερό και κυματίζει. Διαλέξτε μέγεθος, ψηφίδα και νυχτερινό φως και δείτε το έργο από την εκσκαφή.
Ελαιοχρωματιστής|Αγγίξτε έναν τοίχο και ένα αληθινό ρολό βάφει το δωμάτιο. Τα τετραγωνικά και η τιμή βγαίνουν αμέσως.
Ηλιακή ενέργεια|Σύρετε τον ήλιο, βάλτε πάνελ στη στέγη και δείτε τι παράγει το σπίτι την ημέρα και τον χρόνο.
Παγωτατζίδικο|Ρίξτε μπάλες στο χωνάκι, ο πύργος κουνιέται και λιώνει. Παραγγείλετέ το ή κρατήστε ένα κουτί.
Κλιματισμός|Χαμηλώστε τη θερμοκρασία και δείτε με θερμική κάμερα τη δροσιά να φτάνει ως το κρεβάτι.
Κατάστημα φωτιστικών|Μετακινήστε τη λάμπα σε αληθινό δωμάτιο και δείτε πού πέφτει το φως. Τραβήξτε το κορδόνι και σκοτεινιάζει.
Μουσική σχολή|Πιάνο με αληθινό ήχο. Ακολουθήστε τα φωτισμένα πλήκτρα και στείλτε το πρώτο κομμάτι σε έναν φίλο.
Ορεινά σπιτάκια|Διαλέξτε τη νύχτα: φεγγάρι, πλανήτες και 4.000 αστέρια πάνω από το σπίτι, ακριβώς εκεί που θα είναι.
Καμπίνες ντους|Σκουπίστε το θολό τζάμι και διαλέξτε γυαλί, προφίλ και διάσταση. Η τιμή βγαίνει αμέσως.
Ρόλερ και κουρτίνες|Τραβήξτε το ρόλερ και το σαλόνι σκοτεινιάζει πραγματικά. Ύφασμα, χρώμα, διάσταση και τιμή σε μία σελίδα.
Πιτσαρία · μενού QR|Μισή μισή. Γυρίστε την πίτσα, μοιράστε την στα άτομα και παραγγείλετε από το τραπέζι.
Γυμναστήριο|Αγγίξτε τους δίσκους και φορτώστε αληθινή μπάρα. Οι επαναλήψεις σας δίνουν το βάρος προπόνησης.
Επισκευή κινητών|Σηκώστε το σπασμένο τζάμι και δείτε μέσα. Το χαλασμένο εξάρτημα φωτίζεται, με χρόνο και τιμή.
Δικηγόρος εργατικού δικαίου|Κάθε χρόνος εργασίας φωτίζει ένα δοκάρι στο εργοστάσιο. Αποζημίωση, προειδοποίηση, άδεια και τελευταία μέρα.""",
'bg':"""Примерни сайтове за {n} професии | EY Studios
Напишете професията си, вижте сайта си
{n} работещи примера. Напишете името си и всички се отварят с него.
Вашата професия
Например фризьор
Име на фирмата
Например Салон Мария
Примери: {n}
Все още нямаме пример за тази професия
Пишете ни и ще подготвим първи екран за вашата фирма.
Пишете в WhatsApp
Кажете ни кой пример ви харесва и ще направим вашия
Цветовете, текстовете и секциите се променят според фирмата. Цената е ясна от началото.
Вижте цените
Начална страница
---
Бутиков хотел|Пристигнете по здрач, минете през двора до стаята си и излезте в утрото. Плъзнете часа и вижте стаята по всяко време на деня.
Рибен ресторант|Тридесет крачки от мъглив кей до рибата върху лед. Изберете риба според месеца и кажете как да се приготви.
Стекхаус|Влезте от улицата: вратите се отварят и стигате до огъня. Плъзнете температурата и месото отвътре се променя.
Водопроводчик|Тръбата пръска: завъртете червената ръкохватка надолу, водата спира и падат само последните капки.
Производител на зехтин|Плъзнете деня на беритбата: маслините узряват от зелени до черни, а зехтинът в чинията става златист.
Школа по гмуркане|Издърпайте тежестта надолу: с дълбочината червеното изчезва. Където светне фенерът, цветовете се връщат.
Полети с балон|Задръжте горелката: балонът се издига над скалните комини и слънцето изгрява. Изберете дата и ще видите часовете за тази сутрин.
Счетоводител|Докоснете смачкана фактура: тя се изглажда, влиза в счетоводството и дължимият ДДС намалява.
Автостъкла|Докоснете стъклото, идва камъкът и пукнатината расте с всеки ден чакане
Асансьорна фирма|Натиснете етаж, качете се с истинска скорост и вратата се отваря към друга сграда
Магазин за матраци|Пуснете топката и гледайте пълната чаша до нея
Бродерия и работно облекло|Името, което напишете, се бродира пред очите Ви
Керамично ателие|Оформете глината на колелото с пръст, глазирайте я, изпечете я и изберете ден за урок.
Рекламни табели|Напишете името на магазина си и го вижте на истинска фасада, денем и осветено вечер.
Печатница и опаковки|Сгънете кутията за доставка на екрана, задайте размера и отпечатайте името или логото си. С примерна цена според броя.
Мраморно ателие|Изберете камъка, вижте го в кухнята и плъзнете жилките на мястото им. С броя на плочите и примерна цена.
Часовникар|Изберете какво му е на часовника: отваря се част по част и показва какво проверяваме. Каишки за проба, срокове и цени.
Пчелар и мед|Три вида мед в три цвята. Полейте сами палачинките, изберете буркан и поръчайте през WhatsApp.
Детска градина|Напишете името на детето и дървените кубчета се нареждат. После ги съборете с топката. Завъртете часовника и вижте един ден в градината.
Автошкола|Завъртете волана, дайте на заден ход и паркирайте между две коли. Ако се затрудните, инструкторът ще ви покаже. После поставете уроците си в календара.
Пране на килими|Прокарайте чистачката по килима: пяната отнася мръсотията, цветът се връща; цена на m² и ден за вземане
Остъкляване на балкони|Затворете стъклата с пръст: дъждът остава навън, подът изсъхва, лампата светва; въведете размер и вижте цената
Ключар|Пъхнете ключа в разрязаната ключалка, щифтовете се вдигат и тя се завърта; цена предварително, локация в WhatsApp
Видеонаблюдение|Плъзнете камерата из магазина: каквото вижда, се осветява, а сляпата зона остава тъмна. Срокът на записа и цената се показват веднага.
Пекарна за кафе|Зърната минават от зелено към черно минута по минута и подскачат при пукането. Спрете, когато пожелаете, и поръчайте това изпичане.
Магазин за паркет|Докоснете пода и паркетът се реди оттам дъска по дъска. Въведете размерите и ще видите колко пакета са нужни.
Сватбен фотограф|Докоснете лице и завъртете пръстена на обектива, фонът се разтапя в светлина. Със златния час за избрания ден.
Зоомагазин|Плъзнете теглото и дневната порция се изсипва в мерителната чаша. Календарът показва кога ще свърши чувалът.
Суши на лента|Докоснете чиния и тя идва при вас. Цветът ѝ е цената, а поръчката тръгва от вашето място.
Строеж и поддръжка на басейни|Докоснете водата и тя се вълнува. Изберете размер, мозайка и нощно осветление и вижте строежа от изкопа.
Бояджия|Докоснете стена и истински валяк боядисва стаята. Площта и цената излизат веднага.
Слънчева енергия|Преместете слънцето, наредете панели на покрива и вижте колко произвежда къщата на ден и на година.
Сладоледен салон|Пускайте топки върху фунийката, кулата се клати и се топи. Поръчайте я или запазете кутия.
Климатици|Намалете градусите и проследете с термокамера как прохладата стига до леглото.
Магазин за осветление|Движете лампата в истинска стая и вижте къде пада светлината. Дръпнете шнура и става тъмно.
Музикална школа|Пиано с истински звук. Следвайте светещите клавиши и изпратете първата пиеса на приятел.
Планински къщи|Изберете нощта: луната, планетите и 4000 звезди са над къщата точно там, където ще бъдат.
Душ кабини|Избършете запотеното стъкло и изберете стъкло, профил и размер. Цената излиза веднага.
Щори и завеси|Дръпнете щората и холът наистина притъмнява. Плат, цвят, размер и цена на една страница.
Пицария · QR меню|Половин на половин. Завъртете пицата, разделете я според хората и поръчайте от масата.
Фитнес зала|Докоснете дисковете и заредете истинска щанга. Повторенията дават тренировъчната тежест.
Ремонт на телефони|Вдигнете счупеното стъкло и вижте вътре. Повредената част светва, със срок и цена.
Адвокат по трудово право|Всяка отработена година осветява греда във фабриката. Обезщетение, предизвестие, отпуск и последен ден.""",
'uk':"""Приклади сайтів для {n} професій | EY Studios
Напишіть свою професію, побачте свій сайт
Робочих прикладів: {n}. Напишіть свою назву, і всі відкриються з нею.
Ваша професія
Наприклад, перукар
Назва вашого бізнесу
Наприклад, Салон Оксана
Приклади: {n}
Для цієї професії прикладу ще немає
Напишіть нам, і ми підготуємо перший екран для вашого бізнесу.
Написати у WhatsApp
Скажіть, який приклад вам подобається, і ми зробимо ваш
Кольори, тексти й розділи змінюються під ваш бізнес. Ціна відома від початку.
Переглянути ціни
Головна сторінка
---
Бутик-готель|Приїздіть у сутінках, пройдіть подвір’ям до свого номера й вийдіть просто в ранок. Пересуньте час і побачте номер о будь-якій годині.
Рибний ресторан|Тридцять кроків від туманного причалу до риби на льоду. Оберіть рибу за місяцем і скажіть, як її приготувати.
Стейк-хаус|Зайдіть з вулиці: двері відчиняються, і ви йдете просто до вогню. Пересуньте температуру, і м’ясо всередині зміниться.
Сантехнік|З труби б’є вода: поверніть червоний важіль униз, і вода зупиниться, впадуть лише останні краплі.
Виробник оливкової олії|Пересуньте день збору: оливки на гілці дозрівають від зелених до чорних, а олія в тарілці стає золотою.
Школа дайвінгу|Потягніть грузило вниз: з глибиною зникає червоний. Там, куди світить ліхтар, кольори повертаються.
Польоти на повітряній кулі|Утримуйте пальник: куля піднімається над скельними стовпами, і сходить сонце. Оберіть дату, щоб побачити розклад того ранку.
Бухгалтер|Торкніться зім’ятого рахунка: він розгладиться, потрапить в облік, і ПДВ до сплати зменшиться.
Автоскло|Торкніться скла, прилетить камінь, і тріщина росте з кожним днем очікування
Ліфтова компанія|Натисніть поверх, підніміться з реальною швидкістю, і двері відчиняться в іншій будівлі
Магазин матраців|Киньте кулю й подивіться на повну склянку поруч
Вишивка та робочий одяг|Введена назва вишивається на тканині у Вас на очах
Керамічна майстерня|Сформуйте глину на крузі пальцем, вкрийте поливою, випаліть і оберіть день заняття.
Вивіски|Введіть назву свого магазину й подивіться на неї на справжньому фасаді, вдень і з підсвіткою ввечері.
Друкарня та пакування|Складіть коробку для відправлень на екрані, задайте розмір і надрукуйте назву чи логотип. З орієнтовною ціною за кількістю.
Мармурова майстерня|Виберіть камінь, подивіться на нього в кухні й посуньте прожилки на місце. З кількістю плит і орієнтовною ціною.
Годинникар|Виберіть, що сталося з годинником: він відкриється деталь за деталлю й покаже, що ми перевіримо. Ремінці на вибір, строки й ціни.
Пасіка та мед|Три сорти меду трьох кольорів. Полийте млинці самі, виберіть баночку й замовте через WhatsApp.
Дитячий садок|Введіть ім'я дитини, і дерев'яні кубики стануть у ряд. Потім збийте їх м'ячем. Поверніть годинник і побачите день у садку.
Автошкола|Поверніть кермо, здайте назад і припаркуйтеся між двома авто. Якщо не виходить, інструктор покаже. Потім розставте заняття в календарі.
Миття килимів|Проведіть скребком по килиму: піна забирає бруд, колір повертається; ціна за м² і день забору
Скління балконів|Зсуньте скло пальцем: дощ лишається надворі, підлога сохне, лампа вмикається; введіть розмір і побачте ціну
Слюсар із замків|Вставте ключ у замок у розрізі, штифти піднімуться і він повернеться; ціна наперед, локація у WhatsApp
Відеоспостереження|Перетягніть камеру магазином: те, що вона бачить, освітлюється, а сліпа зона лишається темною. Термін запису й ціну видно одразу.
Обсмаження кави|Зерна хвилина за хвилиною темнішають від зеленого до чорного й підстрибують, коли тріскають. Зупиніть, коли забажаєте, і замовте саме таке обсмаження.
Магазин паркету|Торкніться підлоги, і паркет ляже від цього місця дошка за дошкою. Вкажіть розміри кімнати й дізнайтеся кількість упаковок.
Весільний фотограф|Торкніться обличчя й поверніть кільце об’єктива, і тло розтане у світло. Є й золота година обраного дня.
Зоомагазин|Посуньте вагу, і денна порція насиплеться в мірну склянку. Календар покаже, коли закінчиться мішок.
Суші на стрічці|Торкніться тарілки, і вона приїде до вас. Колір тарілки означає ціну, замовлення йде з вашого місця.
Будівництво й догляд за басейнами|Торкніться води, і вона захвилюється. Оберіть розмір, мозаїку й нічне світло та стежте за будівництвом від котловану.
Маляр|Торкніться стіни, і справжній валик фарбує кімнату. Площа й ціна з’являються одразу.
Сонячна енергія|Рухайте сонце, кладіть панелі на дах і дивіться, скільки дає будинок за день і за рік.
Морозиво|Кидайте кульки на ріжок, вежа хитається й тане. Замовте її або зарезервуйте коробку.
Кондиціонери|Зменште температуру й стежте тепловізором, як прохолода доходить до ліжка.
Магазин світильників|Рухайте лампу справжньою кімнатою й дивіться, куди падає світло. Потягніть шнурок, і стане темно.
Музична школа|Піаніно зі справжнім звуком. Ідіть за підсвіченими клавішами й надішліть першу п’єсу другові.
Гірські будиночки|Оберіть ніч: місяць, планети й 4000 зір стоять над будинком саме там, де будуть.
Душові кабіни|Протріть запітніле скло, оберіть скло, профіль і розмір. Ціна з’являється одразу.
Ролети й штори|Потягніть ролету, і вітальня справді темніє. Тканина, колір, розмір і ціна на одній сторінці.
Піцерія · QR-меню|Навпіл. Крутіть піцу, діліть на кількість людей і замовляйте зі столика.
Спортзал|Торкайтеся дисків і навантажуйте справжню штангу. Ваші повторення дають робочу вагу.
Ремонт телефонів|Підніміть розбите скло й загляньте всередину. Несправна деталь світиться, поруч час і ціна.
Адвокат із трудового права|Кожен рік роботи запалює балку на фабриці. Вихідна допомога, попередження, відпустка й останній день.""",
'ru':"""Примеры сайтов для {n} профессий | EY Studios
Напишите профессию, увидьте свой сайт
Рабочих примеров: {n}. Напишите своё название, и все откроются с ним.
Ваша профессия
Например, парикмахер
Название вашего бизнеса
Например, Салон Ольга
Примеры: {n}
Для этой профессии примера пока нет
Напишите нам, и мы подготовим первый экран для вашего бизнеса.
Написать в WhatsApp
Скажите, какой пример вам нравится, и мы сделаем ваш
Цвета, тексты и разделы меняются под ваш бизнес. Цена известна заранее.
Посмотреть цены
Главная страница
---
Бутик-отель|Приезжайте в сумерках, пройдите через двор в свой номер и выйдите прямо в утро. Сдвиньте время и посмотрите номер в любой час.
Рыбный ресторан|Тридцать шагов от туманного причала до рыбы на льду. Выберите рыбу по месяцу и скажите, как её приготовить.
Стейк-хаус|Войдите с улицы: двери открываются, и вы идёте прямо к огню. Сдвиньте температуру, и мясо внутри изменится.
Сантехник|Из трубы бьёт вода: поверните красный рычаг вниз, и вода остановится, упадут лишь последние капли.
Производитель оливкового масла|Передвиньте день сбора: оливки на ветке созревают от зелёных до чёрных, а масло в тарелке становится золотым.
Школа дайвинга|Потяните грузило вниз: с глубиной исчезает красный. Там, куда светит фонарь, цвета возвращаются.
Полёты на воздушном шаре|Удерживайте горелку: шар поднимается над каменными столбами, и восходит солнце. Выберите дату, чтобы увидеть расписание того утра.
Бухгалтер|Коснитесь смятого счёта: он разгладится, попадёт в учёт, и НДС к уплате уменьшится.
Автостёкла|Коснитесь стекла, прилетит камень, и трещина растёт с каждым днём ожидания
Лифтовая компания|Нажмите этаж, поднимитесь с настоящей скоростью, и двери откроются в другом здании
Магазин матрасов|Бросьте шар и посмотрите на полный стакан рядом
Вышивка и рабочая одежда|Введённое имя вышивается на ткани у Вас на глазах
Керамическая мастерская|Придайте глине форму на круге пальцем, покройте глазурью, обожгите и выберите день занятия.
Вывески|Введите название магазина и посмотрите на него на настоящем фасаде, днём и с подсветкой вечером.
Типография и упаковка|Сложите коробку для отправки на экране, задайте размер и нанесите название или логотип. С примерной ценой по тиражу.
Мраморная мастерская|Выберите камень, посмотрите на него в кухне и сдвиньте прожилки на место. С числом плит и примерной ценой.
Часовщик|Выберите, что случилось с часами: они раскроются деталь за деталью и покажут, что мы проверим. Ремешки на выбор, сроки и цены.
Пасека и мёд|Три сорта мёда трёх цветов. Полейте оладьи сами, выберите банку и закажите через WhatsApp.
Детский сад|Введите имя ребёнка, и деревянные кубики встанут в ряд. Потом сбейте их мячом. Поверните часы и посмотрите день в саду.
Автошкола|Поверните руль, сдайте назад и припаркуйтесь между двумя машинами. Если не выходит, инструктор покажет. Затем расставьте занятия в календаре.
Стирка ковров|Проведите сгоном по ковру: пена уносит грязь, цвет возвращается; цена за м² и день вывоза
Остекление балконов|Сдвиньте стёкла пальцем: дождь остаётся снаружи, пол сохнет, загорается лампа; введите размер и узнайте цену
Вскрытие замков|Вставьте ключ в замок в разрезе, штифты поднимутся и он повернётся; цена заранее, геопозиция в WhatsApp
Видеонаблюдение|Перетащите камеру по магазину: то, что она видит, освещается, а слепая зона остаётся тёмной. Срок хранения записи и цена видны сразу.
Обжарка кофе|Зёрна минута за минутой темнеют от зелёного до чёрного и подпрыгивают при треске. Остановите, когда захотите, и закажите именно эту обжарку.
Магазин паркета|Коснитесь пола, и паркет ляжет от этой точки доска за доской. Укажите размеры комнаты и узнайте число упаковок.
Свадебный фотограф|Коснитесь лица и поверните кольцо объектива, и фон растает в свет. Есть и золотой час выбранного дня.
Зоомагазин|Сдвиньте вес, и дневная порция насыплется в мерный стакан. Календарь покажет, когда закончится мешок.
Суши на ленте|Коснитесь тарелки, и она приедет к вам. Цвет тарелки означает цену, заказ уходит с вашего места.
Строительство и уход за бассейнами|Коснитесь воды, и пойдёт рябь. Выберите размер, мозаику и ночной свет и следите за стройкой с котлована.
Маляр|Коснитесь стены, и настоящий валик красит комнату. Площадь и цена появляются сразу.
Солнечная энергия|Двигайте солнце, кладите панели на крышу и смотрите, сколько даёт дом за день и за год.
Мороженое|Роняйте шарики на рожок, башня качается и тает. Закажите её или отложите коробку.
Кондиционеры|Убавьте градусы и следите тепловизором, как прохлада доходит до кровати.
Магазин светильников|Двигайте лампу по настоящей комнате и смотрите, куда падает свет. Потяните шнур, и станет темно.
Музыкальная школа|Пианино с настоящим звуком. Следуйте за горящими клавишами и отправьте первую пьесу другу.
Домики в горах|Выберите ночь: луна, планеты и 4000 звёзд стоят над домом именно там, где будут.
Душевые кабины|Протрите запотевшее стекло, выберите стекло, профиль и размер. Цена появляется сразу.
Рулонные шторы|Потяните штору, и гостиная правда темнеет. Ткань, цвет, размер и цена на одной странице.
Пиццерия · QR-меню|Пополам. Крутите пиццу, делите на число гостей и заказывайте со столика.
Спортзал|Касайтесь дисков и нагружайте настоящую штангу. Ваши повторы дают рабочий вес.
Ремонт телефонов|Поднимите разбитое стекло и загляните внутрь. Неисправная деталь светится, рядом срок и цена.
Адвокат по трудовому праву|Каждый год работы зажигает балку на фабрике. Выходное пособие, уведомление, отпуск и последний день.""",
'az':"""{n} peşə üçün sayt nümunələri | EY Studios
Peşənizi yazın, saytınızı görün
{n} işlək nümunə var. Adınızı yazın, hamısı sizin adınızla açılsın.
Peşəniz
Məsələn, bərbər
Müəssisənizin adı
Məsələn, Salon Aysel
{n} nümunə
Bu peşə üçün nümunəmiz hələ yoxdur
Bizə yazın, müəssisəniz üçün ilk ekranı hazırlayaq.
WhatsApp-dan yazın
Bəyəndiyiniz nümunəni deyin, sizinkini quraq
Rənglər, yazılar və bölmələr müəssisənizə uyğunlaşır. Qiymət əvvəlcədən bəllidir.
Qiymətlərə baxın
Ana səhifə
---
Butik otel|Axşam qapıdan girin, həyətdən otağınıza keçin və səhərə çıxın. Saatı sürüşdürün, otağın hər saatdakı işığını görün.
Balıq restoranı|Dumanlı körpüdən buzun üstündəki balığa otuz addım. Balığı aya görə seçin və necə bişəcəyini deyin.
Steakhouse|Küçədən içəri keçin: qapılar açılır və ocağa qədər gedirsiniz. Temperaturu sürüşdürün, ətin içi dəyişsin.
Santexnik|Borudan su fışqırır: qırmızı qolu aşağı çevirin, su kəsilsin, yalnız son damcılar düşsün.
Zeytun yağı istehsalçısı|Yığım gününü sürüşdürün: budaqdakı zeytunlar yaşıldan qaraya dönür, boşqabdakı yağ qızılı olur.
Dalğıc məktəbi|Qurğuşunu aşağı çəkin: dərinlik artdıqca qırmızı itir. Fənərin düşdüyü yerdə rənglər qayıdır.
Hava şarı uçuşları|Alovu basıb saxlayın: şar pəri bacalarının üzərindən yüksəlir və günəş doğur. Tarixi seçin, həmin səhərin saatlarını görün.
Mühasib|Əzik fakturaya toxunun: açılsın, dəftərə işlənsin, ödəniləcək ƏDV azalsın.
Avtomobil şüşəsi|Şüşəyə toxunun, daş gəlsin, gözlədiyiniz hər gün çat böyüsün
Lift şirkəti|Mərtəbəni basın, kabin həqiqi sürətlə qalxsın, qapı başqa binaya açılsın
Döşək mağazası|Topu buraxın, yanındakı dolu stəkana baxın
Tikmə və iş geyimi|Yazdığınız ad gözünüzün önündə parçaya tikilir
Keramika emalatxanası|Çarxdakı gilə barmağınızla forma verin, şirləyin, bişirin və dərs gününüzü seçin.
Lövhə ustası|Dükanınızın adını yazın, onu əsl fasadda gündüz və axşam işıqlı görün.
Mətbəə və qablaşdırma|Kargo qutunuzu ekranda qatlayın, ölçüsünü verin, adınızı və ya loqonuzu çap edin. Saya görə nümunə qiymətlə.
Mərmər emalatxanası|Daşı seçin, mətbəxdə görün, damarı barmağınızla yerinə çəkin. Neçə lövhə lazım olduğu və nümunə qiymətlə.
Saatsaz|Saatınızın problemini seçin: saat hissə-hissə açılır və nəyi yoxladığımızı göstərir. Kəmər seçimi, müddət və qiymətlər.
Arıçı və bal|Üç bal, üç rəng. Balı pancake üzərinə özünüz tökün, bankanızı seçin və WhatsApp ilə sifariş verin.
Uşaq bağçası|Uşağınızın adını yazın, taxta hərf kubları düzülsün, sonra topla aşırın. Saatı çevirib bağçada bir günü görün.
Sürücülük kursu|Sükanı çevirin, geri gəlin, maşını iki avtomobilin arasında park edin. Çətinlik çəksəniz, təlimatçı göstərir. Sonra dərslərinizi təqvimə yerləşdirin.
Xalça yuma|Sıyırıcını xalçanın üstündə çəkin: köpük kiri aparır, rəng qayıdır; m² qiyməti və götürülmə günü
Şüşə balkon|Şüşəni barmağınızla bağlayın: yağış bayırda qalır, döşəmə quruyur, lampa yanır; ölçünü yazın, qiyməti görün
Çilingər|Açarı kəsilmiş kilidə itələyin, pinlər qalxır və kilid dönür; qiymət əvvəlcədən, məkan WhatsApp ilə
Təhlükəsizlik kamerası|Kameranı mağazanın içində sürüşdürün: gördüyü yer işıqlanır, kor nöqtə qaranlıq qalır. Yazı müddətini və qiyməti dərhal görün.
Qəhvə qovurma atelyesi|Dənələr yaşıldan qaraya dəqiqə-dəqiqə qovrulur, çatlayanda sıçrayır. İstədiyiniz anda dayandırın və o qovurmanı sifariş edin.
Parket mağazası|Döşəməyə toxunun, parket toxunduğunuz yerdən taxta-taxta döşənsin. Otağın ölçüsünü yazın, paket sayı çıxsın.
Toy fotoqrafı|Üzə toxunun, obyektivin halqasını çevirin, arxa plan işığa dönsün. Seçdiyiniz günün qızıl saatı da görünür.
Pet mağazası|Çəkini sürüşdürün, gündəlik yem ölçü qabına tökülsün. Torbanın bitəcəyi gün təqvimdə görünür.
Lentli suşi salonu|Boşqaba toxunun, önünüzə gəlsin. Boşqabın rəngi qiymətidir, sifariş yerinizdən gedir.
Hovuz tikintisi və baxımı|Suya toxunun, dalğalansın. Ölçü, mozaika və gecə işığını seçin, tikintini qazıntıdan izləyin.
Rəngsaz|Divara toxunun, əsl val otağı boyasın. Kvadratmetr və qiymət dərhal çıxsın.
Günəş enerjisi|Günəşi sürüşdürün, dama panel düzün, evin gündə və ildə nə qədər enerji verəcəyini görün.
Dondurma salonu|Topları vaflinin üstünə salın, qüllə yırğalansın və ərisin. Sifariş edin və ya qutu ayırtın.
Kondisioner|Dərəcəni endirin, sərinliyin çarpayıya necə çatdığını istilik kamerasında izləyin.
İşıqlandırma mağazası|Lampanı əsl otaqda gəzdirin, işığın hara düşdüyünü görün. İpi çəkin, hər yer qaralsın.
Musiqi məktəbi|Əsl səsli piano. Yanan dillərə basın, ilk parçanızı dostunuza göndərin.
Dağ evləri|Gecəni seçin: ay, planetlər və 4000 ulduz evin üstündə məhz olacaqları yerdə görünsün.
Duş kabinləri|Buğlanmış şüşəni silin, şüşə, profil və ölçü seçin. Qiymət dərhal görünsün.
Pərdə və jalüz|Pərdəni çəkin, qonaq otağı həqiqətən qaralsın. Parça, rəng, ölçü və qiymət bir səhifədə.
Pizza salonu · QR menyu|Yarı-yarıya. Pizzanı çevirin, adam sayına bölün və masadan sifariş verin.
İdman zalı|Disklərə toxunun, əsl ştanqı yükləyin. Təkrar sayından məşq çəkiniz çıxsın.
Telefon təmiri|Sınıq şüşəni qaldırın, içini görün. Xarab hissə işıqlanır, yanında müddət və qiymət.
Əmək hüququ vəkili|İşlədiyiniz hər il fabrikdə bir tiri işıqlandırır. Təzminat, xəbərdarlıq, məzuniyyət və son müraciət günü.""",
'ar':"""نماذج مواقع لـ {n} مهنة | EY Studios
اكتبوا مهنتكم وشاهدوا موقعكم
{n} نموذجًا يعمل. اكتبوا اسمكم لتُفتح كلها باسمكم.
مهنتكم
مثلًا: صالون حلاقة
اسم نشاطكم التجاري
مثلًا: صالون الياسمين
النماذج: {n}
لا يوجد لدينا نموذج لهذه المهنة بعد
راسلونا وسنجهز شاشة أولى مناسبة لنشاطكم.
راسلونا عبر واتساب
أخبرونا بالنموذج الذي أعجبكم لنبني موقعكم
تتغير الألوان والنصوص والأقسام بحسب نشاطكم، والسعر معروف من البداية.
الاطلاع على الأسعار
الصفحة الرئيسية
---
فندق بوتيك|ادخلوا عند الغروب، واعبروا الفناء إلى غرفتكم، ثم اخرجوا إلى الصباح. حرّكوا الساعة لتروا الغرفة في كل وقت.
مطعم أسماك|ثلاثون خطوة من رصيف يلفّه الضباب إلى السمك على الثلج. اختاروا السمك حسب الشهر وطريقة طهيه.
مطعم ستيك|ادخلوا من الشارع: تُفتح الأبواب وتمشون حتى النار. حرّكوا درجة الحرارة فيتغيّر لون اللحم من الداخل.
سبّاك|الماء يندفع من الأنبوب: أديروا المقبض الأحمر إلى الأسفل فينقطع الماء ولا تبقى إلا القطرات الأخيرة.
منتج زيت زيتون|حرّكوا يوم القطاف، فينضج الزيتون على الغصن من الأخضر إلى الأسود ويصبح الزيت في الطبق ذهبياً.
مدرسة غوص|اسحبوا الثقل إلى الأسفل فيختفي اللون الأحمر مع العمق، وحيث يصل ضوء المصباح تعود الألوان.
رحلات المنطاد|اضغطوا باستمرار لإشعال الشعلة: يرتفع المنطاد فوق مداخن الجنيات وتشرق الشمس. اختاروا يومًا لتظهر مواعيد ذلك الصباح.
محاسب قانوني|المسوا فاتورة مجعّدة: تنبسط وتُقيَّد في الدفاتر، وتنخفض ضريبة القيمة المضافة المستحقة.
زجاج السيارات|المسوا الزجاج فيصيبه الحجر، ويمتد الشرخ مع كل يوم انتظار
شركة مصاعد|اضغطوا على طابق واصعدوا بالسرعة الحقيقية، ثم يُفتح الباب على مبنى آخر
متجر مراتب|أسقطوا الكرة وراقبوا الكأس الممتلئة بجانبها
تطريز وملابس عمل|الاسم الذي تكتبونه يُطرَّز على القماش أمام أعينكم
ورشة خزف|شكّلوا الطين على الدولاب بإصبعكم، ثم زجّجوه واحرقوه واختاروا يوم الدرس.
لافتات المحلات|اكتبوا اسم متجركم وشاهدوه على واجهة حقيقية نهارًا ومضاءً في المساء.
مطبعة وتغليف|اطووا علبة الشحن على الشاشة وحدّدوا قياسها واطبعوا اسمكم أو شعاركم عليها. مع سعر تقريبي حسب الكمية.
ورشة رخام|اختاروا الحجر وشاهدوه في المطبخ وحرّكوا العروق إلى مكانها. مع عدد الألواح وسعر تقريبي.
مصلّح ساعات|اختاروا مشكلة ساعتكم فتنفتح قطعة قطعة وتُظهر ما سنفحصه. مع أحزمة لتجربتها والمدة والأسعار.
منتج عسل|ثلاثة أنواع من العسل بثلاثة ألوان. اسكبوا العسل بأنفسكم على الفطائر، واختاروا العبوة واطلبوا عبر واتساب.
روضة أطفال|اكتبوا اسم طفلكم فتصطفّ مكعبات الحروف الخشبية، ثم أسقطوها بالكرة. أديروا الساعة لتروا يومًا في الروضة.
مدرسة تعليم القيادة|أديروا المقود وارجعوا إلى الخلف واركنوا السيارة بين سيارتين. وإن تعثّرتم يريكم المدرّب الطريقة. ثم ضعوا دروسكم في التقويم.
غسيل السجاد|اسحب الممسحة على السجادة: تحمل الرغوة الأوساخ ويعود اللون؛ السعر بالمتر المربع ويوم الاستلام
زجاج الشرفات|أغلق الزجاج بإصبعك: يبقى المطر في الخارج وتجف الأرضية ويضيء المصباح؛ أدخل القياس لترى السعر
فني أقفال|ادفع المفتاح في القفل المقطوع فترتفع المسامير ويدور؛ السعر مسبقًا والموقع عبر واتساب
كاميرات المراقبة|اسحبوا الكاميرا داخل المتجر: ما تراه يُضاء، وتبقى النقطة العمياء مظلمة. تظهر مدة التسجيل والسعر فوراً.
محمصة قهوة|تتحول الحبوب من الأخضر إلى الأسود دقيقة بعد دقيقة وتقفز عند الطقطقة. أوقفوا التحميص متى شئتم واطلبوا هذه الدرجة.
متجر باركيه|المسوا أرضية الصالة فيُركَّب الباركيه لوحًا بعد لوح من موضع اللمس. أدخلوا مقاس الغرفة ليظهر عدد العبوات.
مصوّر أعراس|المسوا وجهًا وأديروا حلقة العدسة فتذوب الخلفية في الضوء، مع الساعة الذهبية لليوم الذي تختارونه.
متجر حيوانات أليفة|حرّك الوزن فتنسكب حصة اليوم في كوب القياس. ويُظهر التقويم اليوم الذي ينفد فيه الكيس.
سوشي على حزام دوار|المسوا الطبق فيأتي إليكم. لون الطبق هو سعره، والطلب يُرسل من مكانكم.
إنشاء المسابح وصيانتها|المسوا الماء فيتموج. اختاروا المقاس والفسيفساء وإضاءة الليل، وتابعوا البناء منذ الحفر.
دهان المنازل|المسوا الجدار فتدهن أسطوانة حقيقية الغرفة، وتظهر المساحة والسعر فورًا.
الطاقة الشمسية|حرّكوا الشمس وضعوا الألواح على السطح لتروا إنتاج المنزل يوميًا وسنويًا.
محل مثلجات|أسقطوا الكرات على البسكويت، يتمايل البرج ويذوب. اطلبوه أو احجزوا علبة.
تكييف الهواء|اخفضوا الحرارة وتابعوا بالكاميرا الحرارية وصول البرودة إلى السرير.
متجر إضاءة|حرّكوا المصباح في غرفة حقيقية لتروا أين يقع الضوء. اسحبوا الحبل فيعمّ الظلام.
مدرسة موسيقى|بيانو بصوت حقيقي. اتبعوا المفاتيح المضيئة وأرسلوا أول مقطوعة إلى صديق.
أكواخ جبلية|اختاروا الليلة: القمر والكواكب و4000 نجمة فوق البيت في أماكنها الحقيقية.
كبائن الاستحمام|امسحوا الزجاج المغبّش، ثم اختاروا الزجاج والإطار والمقاس، فيظهر السعر فورًا.
ستائر رول وستائر|اسحبوا الستارة فتُظلم الغرفة حقًا. القماش واللون والمقاس والسعر في صفحة واحدة.
بيتزا · قائمة QR|نصف ونصف. أديروا البيتزا وقسّموها على عدد الأشخاص واطلبوا من الطاولة.
نادٍ رياضي|المسوا الأقراص وحمّلوا بارًا حقيقيًا. من عدد التكرارات يظهر وزن التمرين.
إصلاح الهواتف|ارفعوا الزجاج المكسور وانظروا إلى الداخل. القطعة المعطلة تضيء ومعها المدة والسعر.
محامي قانون العمل|كل سنة عمل تضيء عارضة في المصنع. التعويض والإشعار والإجازة وآخر يوم للدعوى.""",
'fa':"""نمونه وب‌سایت برای {n} شغل | EY Studios
شغل خود را بنویسید، سایت خود را ببینید
{n} نمونهٔ فعال داریم. نام خود را بنویسید تا همه با نام شما باز شوند.
شغل شما
برای نمونه آرایشگاه
نام کسب‌وکار شما
برای نمونه سالن یاس
{n} نمونه
هنوز برای این شغل نمونه‌ای نداریم
به ما بنویسید تا نخستین صفحه را برای کسب‌وکار شما آماده کنیم.
در واتساپ بنویسید
نمونهٔ دلخواهتان را بگویید تا سایت شما را بسازیم
رنگ‌ها، متن‌ها و بخش‌ها با کسب‌وکار شما هماهنگ می‌شوند. قیمت از ابتدا روشن است.
دیدن قیمت‌ها
صفحهٔ اصلی
---
هتل بوتیک|هنگام غروب وارد شوید، از حیاط به اتاقتان بروید و رو به صبح بیرون بیایید. ساعت را بکشید تا نور اتاق را در هر ساعت ببینید.
رستوران ماهی|سی قدم از اسکلهٔ مه‌آلود تا ماهی روی یخ. ماهی را بر اساس ماه انتخاب کنید و بگویید چگونه پخته شود.
استیک‌هاوس|از خیابان وارد شوید؛ درها باز می‌شوند و تا کنار آتش پیش می‌روید. دما را بکشید تا داخل گوشت تغییر کند.
لوله‌کش|آب از لوله فواره می‌زند؛ اهرم قرمز را پایین بچرخانید تا آب قطع شود و فقط چند قطرهٔ آخر بچکد.
تولیدکننده روغن زیتون|روز برداشت را جابه‌جا کنید؛ زیتون‌های شاخه از سبز به سیاه می‌رسند و روغن داخل بشقاب طلایی می‌شود.
مدرسه غواصی|وزنه را پایین بکشید؛ با عمق بیشتر، رنگ قرمز محو می‌شود. هرجا نور چراغ بیفتد، رنگ‌ها برمی‌گردند.
پرواز با بالن|مشعل را نگه دارید تا بالن از فراز دودکش‌های پری بالا برود و خورشید طلوع کند. تاریخ را انتخاب کنید تا ساعت‌های آن صبح را ببینید.
مشاور مالیاتی|روی یک فاکتور مچاله بزنید: صاف می‌شود، در دفتر ثبت می‌شود و مالیات قابل پرداخت کم می‌شود.
شیشهٔ خودرو|شیشه را لمس کنید، سنگ می‌خورد و ترک با هر روز صبر بزرگ‌تر می‌شود
شرکت آسانسور|طبقه‌ای را بزنید، با سرعت واقعی بالا بروید و در به ساختمان دیگری باز می‌شود
فروشگاه تشک|توپ را رها کنید و لیوان پر کنارش را ببینید
گلدوزی و لباس کار|نامی که می‌نویسید جلوی چشمتان روی پارچه گلدوزی می‌شود
کارگاه سفال|گل را روی چرخ با انگشت شکل دهید، لعاب بزنید، در کوره بپزید و روز کلاس را انتخاب کنید.
تابلوسازی|نام فروشگاه خود را بنویسید و آن را روی نمای واقعی در روز و روشن در شب ببینید.
چاپخانه و بسته‌بندی|جعبهٔ ارسال را روی صفحه تا کنید، اندازه بدهید و نام یا لوگوی خود را روی آن چاپ کنید. همراه با قیمت نمونه بر اساس تعداد.
کارگاه سنگ مرمر|سنگ را انتخاب کنید، آن را در آشپزخانه ببینید و رگه‌ها را سر جایشان بکشید. همراه با تعداد اسلب و قیمت نمونه.
تعمیرکار ساعت|مشکل ساعت خود را انتخاب کنید تا قطعه‌به‌قطعه باز شود و قطعهٔ مورد بررسی را نشان دهد. همراه با بند برای امتحان، زمان و قیمت.
تولیدکنندهٔ عسل|سه عسل با سه رنگ. عسل را خودتان روی پنکیک بریزید، شیشه را انتخاب کنید و از واتساپ سفارش دهید.
مهدکودک|نام کودکتان را بنویسید تا مکعب‌های چوبی کنار هم بنشینند، بعد با توپ آن‌ها را بیندازید. ساعت را بچرخانید و یک روز مهد را ببینید.
آموزشگاه رانندگی|فرمان را بچرخانید، دنده‌عقب بیایید و خودرو را بین دو ماشین پارک کنید. اگر گیر کردید، مربی نشان می‌دهد. بعد جلسه‌هایتان را در تقویم بچینید.
قالیشویی|تی را روی فرش بکشید: کف چرک را می‌برد و رنگ برمی‌گردد؛ قیمت هر متر مربع و روز تحویل
شیشه بالکن|شیشه‌ها را با انگشت ببندید: باران بیرون می‌ماند، کف خشک می‌شود و چراغ روشن؛ اندازه را بدهید و قیمت را ببینید
قفل‌ساز|کلید را در قفل برش‌خورده فرو کنید، پین‌ها بالا می‌روند و می‌چرخد؛ قیمت از پیش و موقعیت با واتساپ
دوربین مداربسته|دوربین را در فروشگاه بکشید: هر جا را ببیند روشن می‌شود و نقطهٔ کور تاریک می‌ماند. مدت ضبط و قیمت را همان لحظه ببینید.
رُستری قهوه|دانه‌ها دقیقه‌به‌دقیقه از سبز به سیاه برشته می‌شوند و هنگام ترک خوردن می‌پرند. هر لحظه خواستید متوقف کنید و همان رُست را سفارش دهید.
فروشگاه پارکت|کف سالن را لمس کنید تا پارکت از همان نقطه تخته‌تخته چیده شود. اندازهٔ اتاق را وارد کنید تا تعداد بسته‌ها مشخص شود.
عکاس عروسی|روی یک چهره بزنید و حلقهٔ لنز را بچرخانید تا پس‌زمینه در نور حل شود؛ همراه با ساعت طلایی روز انتخابی شما.
پت‌شاپ|وزن را بکشید تا غذای روزانه در پیمانه بریزد. تقویم نشان می‌دهد کیسه چه روزی تمام می‌شود.
سوشی روی نوار گردان|بشقاب را لمس کنید تا جلوی شما بیاید. رنگ بشقاب قیمت آن است و سفارش از جای شما می‌رود.
ساخت و نگهداری استخر|آب را لمس کنید تا موج بردارد. اندازه، موزاییک و نور شب را برگزینید و ساخت را از گودبرداری ببینید.
نقاش ساختمان|دیوار را لمس کنید تا غلتک واقعی اتاق را رنگ کند. متراژ و قیمت همان لحظه می‌آید.
انرژی خورشیدی|خورشید را بکشید، روی بام پنل بچینید و تولید روزانه و سالانهٔ خانه را ببینید.
بستنی‌فروشی|اسکوپ‌ها را روی قیف بیندازید، برج تکان می‌خورد و آب می‌شود. سفارش دهید یا جعبه رزرو کنید.
تهویه و کولر|دما را پایین بیاورید و با دوربین حرارتی رسیدن خنکی به تخت را ببینید.
فروشگاه لوستر و چراغ|چراغ را در اتاقی واقعی بگردانید و ببینید نور کجا می‌افتد. بند را بکشید تا تاریک شود.
آموزشگاه موسیقی|پیانو با صدای واقعی. کلیدهای روشن را بزنید و نخستین قطعه را برای دوستتان بفرستید.
کلبه‌های کوهستانی|شب را برگزینید: ماه، سیاره‌ها و ۴۰۰۰ ستاره درست همان جا که خواهند بود، بالای خانه.
کابین دوش|شیشهٔ بخارگرفته را پاک کنید، شیشه، پروفیل و اندازه را برگزینید. قیمت همان لحظه می‌آید.
پرده و شید|پرده را بکشید تا اتاق واقعاً تاریک شود. پارچه، رنگ، اندازه و قیمت در یک صفحه.
پیتزافروشی · منوی QR|نصف نصف. پیتزا را بچرخانید، میان نفرات تقسیم کنید و از سر میز سفارش دهید.
باشگاه بدنسازی|صفحه‌ها را لمس کنید و هالتر واقعی را پر کنید. از تکرارها وزنهٔ تمرین شما به دست می‌آید.
تعمیر موبایل|شیشهٔ شکسته را بردارید و درون آن را ببینید. قطعهٔ خراب روشن می‌شود، با زمان و قیمت.
وکیل حقوق کار|هر سال کار، یک تیر را در کارخانه روشن می‌کند. سنوات، اخطار، مرخصی و آخرین روز شکایت.""",
'zh':"""{n} 个行业的网站示例 | EY Studios
输入您的行业，看看您的网站
共有 {n} 个可用示例。输入您的名称，所有示例都会以此名称打开。
您的行业
例如：美发店
您的店名或公司名
例如：美丽发廊
{n} 个示例
这个行业暂时还没有示例
请联系我们，我们会为您的业务准备第一屏设计。
通过 WhatsApp 联系
告诉我们您喜欢哪个示例，我们来为您制作
颜色、文字和栏目会按您的业务调整，价格事先说明。
查看价格
首页
---
精品酒店|黄昏时走进大门，穿过庭院来到房间，推门便是清晨。滑动时间，看房间在每个时刻的光线。
海鲜餐厅|从雾中的栈桥到冰上的鲜鱼，只有三十步。按月份挑选鱼，再告诉我们怎么做。
牛排馆|从街上走进来：大门打开，一路走到炉火前。滑动温度，牛排内部的颜色随之变化。
水管工|水管正在喷水：把红色阀柄向下转，水就停了，只剩最后几滴。
橄榄油生产商|拖动采收日期，枝头的橄榄由绿变黑，盘中的橄榄油也变成金黄色。
潜水学校|把铅锤往下拉，红色会随着深度消失。手电照到的地方，颜色又会回来。
热气球飞行|按住点燃燃烧器，热气球从仙人烟囱上空升起，太阳随之出现。选择日期即可查看当天清晨的时间安排。
会计师|轻触一张揉皱的发票：它会展平、入账，应缴增值税随之减少。
汽车玻璃|点一下挡风玻璃，石子飞来，多等一天裂纹就长一截
电梯公司|按下楼层，以真实速度上行，门会在另一栋楼里打开
床垫店|松开保龄球，看看旁边那杯满满的水
刺绣与工作服|您输入的名字会在眼前绣到布料上
陶艺工作室|用手指在转盘上塑形，上釉、烧制，再选择上课日期。
招牌制作|输入您的店名，看看它在真实门面上白天和夜晚亮灯的样子。
印刷与包装|在屏幕上折好快递盒，设定尺寸，印上您的名称或标志。并按数量显示参考价格。
大理石工坊|选择石材，在厨房里看效果，用手指把纹路移到合适的位置。还可计算所需板数和参考价格。
钟表维修|选择手表的问题，手表会逐层打开，显示我们要检查的零件。还可试换表带，查看时间和价格。
蜂蜜农场|三种蜂蜜，三种颜色。您可以亲手把蜂蜜淋在松饼上，选好罐装后通过 WhatsApp 订购。
幼儿园|输入孩子的名字，木质字母积木就会排好队，再用球把它们撞倒。转动时钟，看看园里的一天。
驾校|转动方向盘，倒车，把车停进两辆车之间。遇到困难时，教练会为您示范。然后把课程排进日历。
地毯清洗|在地毯上拉动刮板：泡沫带走污垢，颜色重现；按平方米计价，选择上门取件日
阳台玻璃封窗|用手指推上玻璃：雨被挡在外面，地面变干，灯亮起；输入尺寸即可看到价格
开锁匠|把钥匙推进剖开的锁，弹子升起，锁芯转动；上门前报价，用 WhatsApp 发送位置
安防监控|在店内拖动摄像头：看得到的地方会亮起，盲区仍是暗的。录像天数和价格立即显示。
咖啡烘焙坊|咖啡豆一分一分由绿变黑，爆裂时会跳动。随时停下，即可订购这一烘焙度。
木地板店|轻触客厅地面，地板便从该处一块块铺开。输入房间尺寸，即可得出所需包数。
婚礼摄影师|轻点一张脸，转动镜头光圈环，背景便化成光斑。还能查看所选日期的黄金时刻。
宠物店|滑动体重，每日的粮量就会倒进量杯。日历会显示这袋粮哪天吃完。
回转寿司店|点一下盘子，它就会来到您面前。盘子颜色就是价格，在座位上即可下单。
泳池建造与维护|触碰水面会泛起波纹。选择尺寸、马赛克和夜灯，从挖土开始看着它建成。
油漆粉刷|点一下墙面，真实的滚筒就会刷满房间，面积和价格立即显示。
太阳能|拖动太阳，在屋顶铺设面板，查看每天和每年的发电量。
冰淇淋店|把冰淇淋球放上蛋筒，高塔会摇晃、融化。可直接下单或预订盒装。
空调公司|调低温度，用热成像看凉气如何从空调走到床边。
灯具店|在真实房间里移动灯具，看光落在哪里。拉一下灯绳，整页变暗。
音乐学校|音色真实的钢琴。跟着亮起的琴键弹奏，把第一首曲子发给朋友。
山间木屋|选择入住的夜晚：月亮、行星和 4000 颗星会出现在它们当晚的真实位置。
淋浴房|擦去玻璃上的雾气，再选玻璃、型材和尺寸，价格立即显示。
卷帘与窗帘|拉下卷帘，客厅真的会变暗。面料、颜色、尺寸和价格都在一页。
披萨店 · 二维码菜单|一人一半。转动披萨，按人数切分，在餐桌上直接下单。
健身房|点击杠铃片，给真实的杠铃加重。根据您的次数算出训练重量。
手机维修|掀开碎屏看看内部。故障部件会亮起，旁边标出时间和价格。
劳动法律师|每工作一年，工厂里就亮起一根钢梁。补偿金、通知期、假期和最后起诉日。""",
'ja':"""{n}業種のウェブサイト見本 | EY Studios
業種を入力して、サイトを見る
実際に動く見本が{n}件あります。店名を入力すると、すべてその名前で開きます。
業種
例：美容室
店名・会社名
例：サロン花
見本 {n}件
この業種の見本はまだありません
ご連絡いただければ、お店に合わせた最初の画面をご用意します。
WhatsAppで連絡する
お好きな見本を教えてください。お客様のサイトを作ります
色、文章、構成は業種に合わせて変えます。料金は最初に決まります。
料金を見る
トップページ
---
ブティックホテル|夕暮れに門をくぐり、中庭を抜けて客室へ。扉を開けると朝です。時刻を動かすと、部屋の光が変わります。
魚料理店|霧の桟橋から氷の上の魚まで三十歩。月ごとに魚を選び、調理法をお選びください。
ステーキハウス|通りから中へ。扉が開き、炉の火の前まで歩いて進みます。温度を動かすと、肉の中の色が変わります。
水道修理|配管から水が噴き出しています。赤いレバーを下に回すと水が止まり、最後の数滴だけが落ちます。
オリーブオイル生産者|収穫日を動かすと、枝のオリーブが緑から黒へ熟し、お皿のオイルも黄金色に変わります。
ダイビングスクール|おもりを下へ引くと、深くなるにつれて赤が消えていきます。ライトを当てた所だけ、色が戻ります。
熱気球フライト|バーナーを押し続けると、気球が妖精の煙突の上へ昇り、朝日が昇ります。日付を選ぶと、その朝の予定時刻が表示されます。
会計士|しわくちゃの請求書をタップすると、広がって帳簿に記録され、納める付加価値税が減ります。
自動車ガラス|ガラスに触れると石が当たり、待つ日数だけひびが伸びます
エレベーター会社|階のボタンを押すと実際の速度で上がり、扉が別の建物へ開きます
マットレス専門店|ボールを落として、隣の満杯のグラスをご覧ください
刺繍・作業着|入力した名前が目の前で生地に刺繍されます
陶芸工房|ろくろの上の土を指で形づくり、釉薬をかけて焼き、レッスンの日を選べます。
看板製作|店名を入力すると、実際の店先での昼の姿と夜に光る姿を確認できます。
印刷・パッケージ|画面上で発送用の箱を折り、寸法を決め、店名やロゴを印刷できます。数量ごとの参考価格も表示します。
大理石工房|石を選んでキッチンで確かめ、指で模様の位置を合わせられます。必要な枚数と参考価格も計算できます。
時計修理店|時計の不具合を選ぶと、部品ごとに開いて点検する箇所を示します。ベルトの試着、所要日数と料金も確認できます。
養蜂園・はちみつ|3種のはちみつ、3つの色。パンケーキにご自分ではちみつをかけ、瓶を選んでWhatsAppで注文できます。
幼稚園|お子さまの名前を入力すると、木の文字ブロックが並びます。ボールで倒すこともできます。時計を回すと、園での一日が見られます。
自動車教習所|ハンドルを回してバックし、2台の車の間に駐車してみてください。難しいときは教官がお手本を見せます。そのあと、教習日をカレンダーに入れられます。
絨毯クリーニング|スクイージーを動かすと泡が汚れを運び、色がよみがえります。平米料金と集荷日も選べます
ベランダのガラス囲い|指でガラスを閉めると雨は外に残り、床が乾いて明かりが灯ります。寸法を入れると料金がわかります
鍵屋|断面の錠に鍵を差し込むとピンが上がって回ります。料金は事前に提示、位置は WhatsApp で送信
防犯カメラ|店内でカメラをドラッグすると、映る範囲が明るくなり、死角は暗いまま残ります。録画日数と料金もすぐに分かります。
コーヒー焙煎所|豆が一分ごとに緑から黒へ焼け、はぜると跳ねます。お好きなところで止めて、その焙煎度をご注文いただけます。
フローリング専門店|床に触れると、その場所からフローリングが一枚ずつ張られていきます。部屋の寸法を入れると必要な箱数がわかります。
ウェディングフォトグラファー|顔をタップしてレンズのリングを回すと、背景が光に溶けます。選んだ日のゴールデンアワーもわかります。
ペットショップ|体重を動かすと、一日分のフードが計量カップに注がれます。袋がなくなる日はカレンダーに表示されます。
回転寿司|皿に触れると手元に届きます。皿の色が値段で、注文は席から送れます。
プール施工と管理|水に触れると波立ちます。大きさ、タイル、夜の照明を選び、掘削から完成まで見られます。
塗装業|壁に触れると本物のローラーが部屋を塗ります。面積と料金がすぐに出ます。
太陽光発電|太陽を動かし、屋根にパネルを並べると、一日と一年の発電量がわかります。
アイスクリーム店|コーンにアイスを重ねると、塔が揺れて溶けていきます。そのまま注文や箱の予約ができます。
エアコン工事|温度を下げ、冷気がベッドまで届く様子をサーモカメラで見られます。
照明店|本物の部屋でランプを動かし、光の落ち方を確かめられます。ひもを引くと暗くなります。
音楽教室|本物の音のピアノ。光る鍵盤を追って、初めての曲を友人に送れます。
山のコテージ|泊まる夜を選ぶと、月、惑星、4000の星がその夜の本当の位置に現れます。
シャワーブース|曇ったガラスを拭き、ガラス、枠、寸法を選ぶと料金がすぐに出ます。
ロールスクリーンとカーテン|引くと居間が本当に暗くなります。生地、色、寸法、料金が一ページに。
ピザ店 · QRメニュー|半分ずつ。ピザを回し、人数で分けて、テーブルから注文できます。
ジム|プレートに触れて本物のバーベルに重りをつけます。回数から練習の重さがわかります。
スマホ修理|割れたガラスを持ち上げて中を見ます。故障した部品が光り、時間と料金が並びます。
労働法の弁護士|勤続一年ごとに工場の梁が一本光ります。退職金、予告、休暇、提訴の期限。"""}
def oku():
    """{dil: (ui sözlüğü, {sayfa: (ad, açıklama)})}"""
    C={}
    for l,s in G.items():
        a,_,b=s.partition('\n---\n');u=a.strip().split('\n');k=[x.split('|',1) for x in b.strip().split('\n')] if b else [];assert len(u)==len(UI),(l,len(u));assert len(k) in (0,len(SIRA)),(l,len(k));C[l]=(dict(zip(UI,u)),{p:tuple(x) for p,x in zip(SIRA,k)})
    return C
if __name__=='__main__':C=oku();print(len(C),{l:len(v[1]) for l,v in C.items()})
