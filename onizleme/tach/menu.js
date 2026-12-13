/* T.A.C.H. varsayılan menüsü ve 1. sürümden geçiş.
   Porsiyon seçenekleri 10 Aralık 2026 tarihli menü kaydından alınmıştır. */
window.TACH_MENU = {
  "v": 2,
  "gr": [{"k": "y", "t": "Yiyecekler"}, {"k": "i", "t": "İçecekler"}, {"k": "n", "t": "Nargile & Ekstralar"}],
  "cats": [
    { "k": "kahvalti", "t": "Kahvaltılıklar", "s": "Sıcak ve taze", "g": "y", "img": "/onizleme/tach/kahvalti.webp", "items": [
      {"id": "kahvalti-0", "n": "Menemen", "d": "Özel menemen sosuyla hazırlanır.", "p": "95", "tags": ["v"], "img": "/onizleme/tach/i/menemen.webp", "variants": [{"id": 420707, "label": "1 kişilik", "amount": 95, "kind": "standard"}, {"id": 420709, "label": "2 kişilik", "amount": 115, "kind": "standard"}, {"id": 428423, "label": "3 kişilik", "amount": 130, "kind": "standard"}]},
      {"id": "kahvalti-1", "n": "Sade Omlet", "d": "Tereyağında pişmiş, yumuşacık klasik omlet", "p": "80", "tags": ["v"], "img": "/onizleme/tach/i/omlet.webp", "variants": [{"id": 213709, "label": "1 kişilik", "amount": 80, "kind": "standard"}, {"id": 420711, "label": "2 kişilik", "amount": 90, "kind": "standard"}, {"id": 420713, "label": "3 kişilik", "amount": 110, "kind": "standard"}]},
      {"id": "kahvalti-2", "n": "Sucuklu Yumurta", "d": "Sahanda çıtır sucuk dilimleri ve göz yumurta", "p": "95", "img": "/onizleme/tach/i/sucuklu.webp", "variants": [{"id": 213711, "label": "Porsiyon", "amount": 95, "kind": "standard"}, {"id": 420715, "label": "2 kişilik", "amount": 115, "kind": "standard"}, {"id": 420717, "label": "3 kişilik", "amount": 130, "kind": "standard"}]},
      {"id": "kahvalti-3", "n": "Sahanda Yumurta", "d": "Tereyağında pişmiş iki göz yumurta", "p": "80", "tags": ["v"], "img": "/onizleme/tach/i/sahanda.webp", "variants": [{"id": 213717, "label": "Porsiyon", "amount": 80, "kind": "standard"}, {"id": 420721, "label": "2 kişilik", "amount": 90, "kind": "standard"}, {"id": 420723, "label": "3 kişilik", "amount": 110, "kind": "standard"}]},
      {"id": "kahvalti-4", "n": "Kalem Böreği", "d": "Patatesli, peynirli ve ıspanaklı çeşitler.", "p": "70", "tags": ["v"], "img": "/onizleme/tach/i/kalem.webp", "variants": [{"id": 213715, "label": "3 adet", "amount": 70, "kind": "standard"}, {"id": 420719, "label": "6 adet", "amount": 90, "kind": "standard"}, {"id": 421485, "label": "12 adet", "amount": 140, "kind": "standard"}]}
    ] },
    { "k": "tost", "t": "Tost Çeşitleri", "s": "Sıcak sıcak", "g": "y", "img": "/onizleme/tach/tost.webp", "items": [
      {"id": "tost-0", "n": "Karışık Tost", "d": "Sucuk ve kaşarla, ızgarada çıtır çıtır", "p": "100", "img": "/onizleme/tach/i/karisik-tost.webp"},
      {"id": "tost-1", "n": "Kaşarlı Tost", "d": "Bol kaşarlı, sıcak ve çıtır klasik tost", "p": "90", "tags": ["v"], "img": "/onizleme/tach/i/kasarli-tost.webp"},
      {"id": "tost-2", "n": "Bazlama Tost", "d": "Yumuşak bazlama arasında sıcak tost", "p": "100", "img": "/onizleme/tach/i/bazlama-tost.webp", "variants": [{"id": 345087, "label": "Kaşarlı", "amount": 100, "kind": "standard"}, {"id": 423659, "label": "Karışık", "amount": 110, "kind": "standard"}]}
    ] },
    { "k": "burger", "t": "Burger Çeşitleri", "s": "", "g": "y", "img": "/onizleme/tach/burger.webp", "items": [
      {"id": "burger-0", "n": "Hamburger", "d": "Domates, turşu, marul, ketçap, mayonez, karamelize soğan ve kaşar.", "p": "260", "tags": ["g"], "img": "/onizleme/tach/i/hamburger.webp"},
      {"id": "burger-1", "n": "Tavuk Burger", "d": "Çıtır tavuk, marul ve sos, susamlı ekmekte", "p": "220", "img": "/onizleme/tach/i/g-tavukburger.webp"},
      {"id": "burger-2", "n": "Hamburger Menü", "d": "Ev yapımı et burger, patates kızartması ve Coca-Cola.", "p": "380", "img": "/onizleme/tach/i/hamburger-menu.webp", "variants": [{"id": 213765, "label": "Porsiyon", "amount": 380, "kind": "standard"}, {"id": 418109, "label": "Double", "amount": 460, "kind": "standard"}, {"id": 430831, "label": "Patates ve içecek büyütme", "amount": 50, "kind": "addon"}]},
      {"id": "burger-3", "n": "Cheeseburger Menü", "d": "Cheddarlı et burger, patates kızartması ve kola.", "p": "400", "img": "/onizleme/tach/i/cheese-menu.webp", "variants": [{"id": 213759, "label": "Porsiyon", "amount": 400, "kind": "standard"}, {"id": 418107, "label": "Double", "amount": 480, "kind": "standard"}]},
      {"id": "burger-4", "n": "Tavuk Burger Menü", "d": "Ev yapımı tavuk burger, patates kızartması ve kola.", "p": "320", "img": "/onizleme/tach/i/tavukburger-menu.webp", "variants": [{"id": 213763, "label": "Porsiyon", "amount": 320, "kind": "standard"}, {"id": 418105, "label": "Double", "amount": 400, "kind": "standard"}, {"id": 430829, "label": "Patates ve içecek büyütme", "amount": 50, "kind": "addon"}]}
    ] },
    { "k": "ekmekarasi", "t": "Ekmek Arası Ürünler", "s": "Doyurucu ve hızlı", "g": "y", "img": "/onizleme/tach/ekmekarasi.webp", "items": [
      {"id": "ekmekarasi-0", "n": "Tavuk Wrap", "d": "Lavaşa sarılı tavuk, taze sebze ve sos", "p": "120", "img": "/onizleme/tach/i/wrap.webp"},
      {"id": "ekmekarasi-1", "n": "Tavuk Köfte", "d": "Ekmek arasında ızgara tavuk köfte", "p": "130", "img": "/onizleme/tach/i/tavuk-kofte.webp"},
      {"id": "ekmekarasi-2", "n": "Tavuk Döner", "d": "Ekmek arasında tavuk döner, yeşillik ve sos", "p": "115", "img": "/onizleme/tach/i/doner.webp", "variants": [{"id": 430529, "label": "Yarım ekmek", "amount": 115, "kind": "standard"}, {"id": 430531, "label": "Dürüm", "amount": 130, "kind": "standard"}, {"id": 430533, "label": "Bazlama", "amount": 130, "kind": "standard"}]},
      {"id": "ekmekarasi-3", "n": "Ekmek Arası Köfte", "d": "Dana köfte, patates kızartması, domates ve kıvırcık marul.", "p": "160", "img": "/onizleme/tach/i/kofte.webp"},
      {"id": "ekmekarasi-4", "n": "Kumru", "d": "Sosis, turşu, ketçap ve mayonez.", "p": "125", "img": "/onizleme/tach/i/kumru.webp"},
      {"id": "ekmekarasi-5", "n": "Sucuk Ekmek", "d": "Sucuk, marul ve domates.", "p": "135", "img": "/onizleme/tach/i/sucuk-ekmek.webp"},
      {"id": "ekmekarasi-6", "n": "Patso", "d": "Kızarmış patates, kaşar, ketçap ve mayonez.", "p": "125", "img": "/onizleme/tach/i/patso.webp"}
    ] },
    { "k": "chicken", "t": "Chicken Menü", "s": "Tavuk sevenlere", "g": "y", "img": "/onizleme/tach/chicken.webp", "items": [
      {"id": "chicken-0", "n": "Körili Tavuk Menü", "d": "Köri soslu tavuk, makarna ve salata ile", "p": "250", "tags": ["g"], "img": "/onizleme/tach/i/korili.webp"},
      {"id": "chicken-1", "n": "Barbekülü Tavuk Menü", "d": "Barbekü soslu tavuk, makarna ve salata ile", "p": "250", "img": "/onizleme/tach/i/barbeku.webp"},
      {"id": "chicken-2", "n": "Nugget", "d": "Çıtır tavuk nugget, sos eşliğinde", "p": "70", "img": "/onizleme/tach/i/nugget.webp", "variants": [{"id": 421495, "label": "3 adet", "amount": 70, "kind": "standard"}, {"id": 421497, "label": "6 adet", "amount": 90, "kind": "standard"}, {"id": 421499, "label": "12 adet", "amount": 140, "kind": "standard"}]},
      {"id": "chicken-3", "n": "EKO Menü", "d": "Patates kızartması, soğan halkası, tavuk nugget ve kalem böreği.", "p": "170", "img": "/onizleme/tach/i/eko.webp", "variants": [{"id": 421507, "label": "1 kişilik", "amount": 170, "kind": "standard"}, {"id": 421509, "label": "2 kişilik", "amount": 270, "kind": "standard"}, {"id": 421511, "label": "3 kişilik", "amount": 370, "kind": "standard"}]}
    ] },
    { "k": "makarna", "t": "Makarna", "s": "", "g": "y", "img": "/onizleme/tach/makarna.webp", "items": [
      {"id": "makarna-0", "n": "Körili Tavuklu Makarna", "d": "Kremalı köri sosta tavuk parçaları ile penne", "p": "200", "img": "/onizleme/tach/i/kori-makarna.webp"},
      {"id": "makarna-1", "n": "Alfredo Makarna", "d": "Kremalı alfredo sosta penne", "p": "200", "img": "/onizleme/tach/i/alfredo.webp"},
      {"id": "makarna-2", "n": "Domates Soslu Makarna", "d": "Taze domates sosu ve fesleğenle penne", "p": "200", "tags": ["v"], "img": "/onizleme/tach/i/domates-makarna.webp"}
    ] },
    { "k": "salata", "t": "Salatalar", "s": "Hafif ve taze", "g": "y", "img": "/onizleme/tach/salata.webp", "items": [
      {"id": "salata-0", "n": "Çıtır Tavuk Parçalı Salata", "d": "Mevsim yeşillikleri üzerinde çıtır tavuk", "p": "200", "img": "/onizleme/tach/i/citir-salata.webp"},
      {"id": "salata-1", "n": "Ton Balıklı Salata", "d": "Ton balığı, mısır ve mevsim yeşillikleri", "p": "230", "img": "/onizleme/tach/i/ton.webp"},
      {"id": "salata-2", "n": "Makarnalı Salata", "d": "Penne, mısır, domates ve taze yeşillik", "p": "180", "tags": ["v"], "img": "/onizleme/tach/i/makarnali-salata.webp"}
    ] },
    { "k": "aperatif", "t": "Aperatif Tabaklar", "s": "Paylaşmalık", "g": "y", "img": "/onizleme/tach/aperatif.webp", "items": [
      {"id": "aperatif-0", "n": "Cips Tabağı", "d": "Seçtiğiniz paket cips.", "p": "110", "tags": ["v"], "img": "/onizleme/tach/i/cips.webp"},
      {"id": "aperatif-1", "n": "Popcorn Tabağı", "d": "Taze patlamış mısır", "p": "80", "tags": ["v"], "img": "/onizleme/tach/i/popcorn.webp"},
      {"id": "aperatif-2", "n": "Karışık Çerez Tabağı", "d": "Karışık kuruyemiş tabağı", "p": "145", "tags": ["v"], "img": "/onizleme/tach/i/cerez.webp", "variants": [{"id": 247141, "label": "1 tabak", "amount": 145, "kind": "standard"}, {"id": 498151, "label": "Lüks", "amount": 180, "kind": "standard"}]},
      {"id": "aperatif-3", "n": "Çekirdek Tabağı", "d": "Kavrulmuş ay çekirdeği", "p": "75", "tags": ["v"], "img": "/onizleme/tach/i/cekirdek.webp"},
      {"id": "aperatif-4", "n": "Patates Kızartması", "d": "Altın sarısı, çıtır patates", "p": "100", "tags": ["v"], "img": "/onizleme/tach/i/patates.webp", "variants": [{"id": 213719, "label": "1 porsiyon (double)", "amount": 100, "kind": "standard"}, {"id": 420725, "label": "2 porsiyon (double)", "amount": 150, "kind": "standard"}, {"id": 420751, "label": "3 kişilik (double)", "amount": 200, "kind": "standard"}]},
      {"id": "aperatif-5", "n": "Soğan Halkası", "d": "Çıtır kaplamalı soğan halkaları", "p": "70", "tags": ["v"], "img": "/onizleme/tach/i/sogan.webp", "variants": [{"id": 421489, "label": "3 adet", "amount": 70, "kind": "standard"}, {"id": 421491, "label": "6 adet", "amount": 90, "kind": "standard"}, {"id": 421493, "label": "12 adet", "amount": 140, "kind": "standard"}]}
    ] },
    { "k": "pasta", "t": "Pastalar", "s": "Dilim pasta ve tatlılar", "g": "y", "img": "/onizleme/tach/pasta.webp", "items": [
      {"id": "pasta-0", "n": "Fıstık Rüyası", "d": "Antep fıstıklı, çikolatalı katmanlı pasta", "p": "230", "tags": ["g"], "img": "/onizleme/tach/i/fistik.webp"},
      {"id": "pasta-1", "n": "Orman Meyveli Pasta", "d": "Orman meyveleri ve krema ile hafif pasta", "p": "220", "img": "/onizleme/tach/i/orman.webp"},
      {"id": "pasta-2", "n": "Limonlu Cheesecake", "d": "Limon soslu, ferah cheesecake", "p": "200", "img": "/onizleme/tach/i/limonlu.webp"},
      {"id": "pasta-3", "n": "Frambuazlı Cheesecake", "d": "Frambuaz soslu klasik cheesecake", "p": "200", "img": "/onizleme/tach/i/frambuaz.webp"},
      {"id": "pasta-4", "n": "Çikolatalı Pasta", "d": "Yoğun çikolatalı katmanlı pasta", "p": "220", "tags": ["y"], "img": "/onizleme/tach/i/cikolatali.webp"},
      {"id": "pasta-5", "n": "San Sebastian", "d": "Üstü karamelize, içi akışkan cheesecake", "p": "240", "img": "/onizleme/tach/i/sansebastian.webp"},
      {"id": "pasta-6", "n": "Red Velvet Pasta", "d": "Kırmızı kadife kek, krem peynirli kat", "p": "220", "img": "/onizleme/tach/i/redvelvet.webp"},
      {"id": "pasta-7", "n": "Sufle", "d": "Sıcak servis edilir, içi akışkan çikolata", "p": "240", "img": "/onizleme/tach/i/sufle.webp"},
      {"id": "pasta-8", "n": "Pastalar", "d": "", "p": "120", "img": "", "variants": [{"id": 442531, "label": "3 adet ekler", "amount": 120, "kind": "standard"}, {"id": 439207, "label": "Islak kek", "amount": 130, "kind": "standard"}, {"id": 439283, "label": "Trileçe", "amount": 150, "kind": "standard"}, {"id": 440267, "label": "Portakal rüyası", "amount": 150, "kind": "standard"}, {"id": 440269, "label": "Kıbrıs tatlısı", "amount": 150, "kind": "standard"}, {"id": 443483, "label": "Spoonful", "amount": 150, "kind": "standard"}]}
    ] },
    { "k": "waffle", "t": "Waffle & Meyve", "s": "Paylaşmalık tatlılar", "g": "y", "img": "/onizleme/tach/waffle.webp", "items": [
      {"id": "waffle-0", "n": "Double Klasik Waffle", "d": "İki kişilik; meyveler, çikolata sos ve süslemelerle", "p": "380", "tags": ["g"], "img": "/onizleme/tach/i/double-waffle.webp"},
      {"id": "waffle-1", "n": "Klasik Waffle", "d": "Meyveler ve çikolata sos ile", "p": "280", "img": "/onizleme/tach/i/klasik-waffle.webp"},
      {"id": "waffle-2", "n": "Tek Meyveli Waffle", "d": "Tek çeşit meyve ve çikolata sos ile", "p": "240", "img": "/onizleme/tach/i/tek-waffle.webp"},
      {"id": "waffle-3", "n": "Sade Waffle", "d": "Çıtır waffle, üzerine sos ile", "p": "200", "img": "/onizleme/tach/i/sade-waffle.webp"},
      {"id": "waffle-4", "n": "Fondü", "d": "Çilek, kivi, muz ve çikolata. Waffle hamuru isteğe bağlı.", "p": "185", "img": "/onizleme/tach/i/g-fondu.webp", "variants": [{"id": 464437, "label": "Porsiyon", "amount": 185, "kind": "standard"}, {"id": 464441, "label": "Ekstra waffle hamuru", "amount": 35, "kind": "addon"}]},
      {"id": "waffle-5", "n": "Meyve Tabağı", "d": "Mevsim meyvelerinden taze tabak", "p": "170", "tags": ["v"], "img": "/onizleme/tach/i/meyve.webp", "variants": [{"id": 213841, "label": "Tek Kişilik", "amount": 170, "kind": "standard"}, {"id": 213843, "label": "Çift Kişilik", "amount": 240, "kind": "standard"}]}
    ] },
    { "k": "frappe", "t": "Frappes", "s": "Buzlu ve köpüklü", "g": "i", "img": "/onizleme/tach/frappe.webp", "items": [
      {"id": "frappe-0", "n": "Oreolu Frappe", "d": "Oreo parçacıklı, kremalı buzlu kahve", "p": "120", "img": "/onizleme/tach/i/g-oreo-frappe.webp"},
      {"id": "frappe-1", "n": "Çikolatalı Frappe", "d": "Çikolata soslu, kremalı buzlu içecek", "p": "120", "img": "/onizleme/tach/i/g-cik-frappe.webp"}
    ] },
    { "k": "soguk-kahve", "t": "Soğuk Kahveler", "s": "Buz gibi", "g": "i", "img": "/onizleme/tach/soguk-kahve.webp", "items": [
      {"id": "soguk-kahve-0", "n": "Ice Latte", "d": "Espresso, soğuk süt ve buz", "p": "115", "img": "/onizleme/tach/i/g-icelatte.webp"},
      {"id": "soguk-kahve-1", "n": "Vanilyalı Ice Latte", "d": "Vanilya aromalı soğuk latte", "p": "125", "img": "/onizleme/tach/i/g-van-icelatte.webp"},
      {"id": "soguk-kahve-2", "n": "Karamelli Ice Latte", "d": "Karamel soslu soğuk latte", "p": "125", "img": "/onizleme/tach/i/g-kar-icelatte.webp"},
      {"id": "soguk-kahve-3", "n": "Fındıklı Ice Latte", "d": "Fındık aromalı soğuk latte", "p": "125", "img": "/onizleme/tach/i/g-fin-icelatte.webp"},
      {"id": "soguk-kahve-4", "n": "Beyaz Çikolatalı Iced Mocha", "d": "Beyaz çikolata, espresso ve soğuk süt", "p": "125", "img": "/onizleme/tach/i/g-bc-mocha.webp"},
      {"id": "soguk-kahve-5", "n": "Ice Americano", "d": "Espresso, soğuk su ve buz", "p": "95", "img": "/onizleme/tach/i/g-iceamericano.webp"},
      {"id": "soguk-kahve-6", "n": "Soğuk Filtre Kahve", "d": "Buz üzerinde demlenmiş filtre kahve", "p": "90", "img": "/onizleme/tach/i/g-sogukfiltre.webp"}
    ] },
    { "k": "milkshake", "t": "Milkshakes", "s": "", "g": "i", "img": "/onizleme/tach/milkshake.webp", "items": [
      {"id": "milkshake-0", "n": "Çikolatalı Milkshake", "d": "Dondurma ve çikolatayla, krema üstü", "p": "120", "img": "/onizleme/tach/i/g-cik-ms.webp"},
      {"id": "milkshake-1", "n": "Çilekli Milkshake", "d": "Dondurma ve çilekle, krema üstü", "p": "120", "img": "/onizleme/tach/i/g-cilek-ms.webp"},
      {"id": "milkshake-2", "n": "Coffee Milkshake", "d": "Dondurma ve kahveyle, krema üstü", "p": "120", "img": "/onizleme/tach/i/g-coffee-ms.webp"},
      {"id": "milkshake-3", "n": "Karamel Milkshake", "d": "Dondurma ve karamel sosla", "p": "120", "img": "/onizleme/tach/i/g-karamel-ms.webp"},
      {"id": "milkshake-4", "n": "Oreolu Milkshake", "d": "Dondurma ve Oreo parçacıklarıyla", "p": "120", "img": "/onizleme/tach/i/g-oreo-ms.webp"},
      {"id": "milkshake-5", "n": "Muzlu Milkshake", "d": "Dondurma ve taze muzla", "p": "120", "img": "/onizleme/tach/i/g-muz-ms.webp"}
    ] },
    { "k": "sut", "t": "Aromalı Soğuk Sütler", "s": "", "g": "i", "img": "/onizleme/tach/sut.webp", "items": [
      {"id": "sut-0", "n": "Aromalı Soğuk Süt", "d": "Çilek, muz, çikolata, karamel, kavun ve karpuz aromaları.", "p": "85", "img": "/onizleme/tach/i/aromali-sut.webp"}
    ] },
    { "k": "limonata", "t": "Limonatalar", "s": "", "g": "i", "img": "/onizleme/tach/limonata.webp", "items": [
      {"id": "limonata-0", "n": "Limonata", "d": "Ev yapımı, taze limonla", "p": "100", "img": "/onizleme/tach/i/g-limonata.webp"},
      {"id": "limonata-1", "n": "Çilekli Limonata", "d": "Taze çilek ve limonla ferahlatıcı", "p": "110", "img": "/onizleme/tach/i/g-cilek-lim.webp"},
      {"id": "limonata-2", "n": "Naneli Limonata", "d": "Taze nane ve limonla", "p": "110", "img": "/onizleme/tach/i/g-nane-lim.webp"}
    ] },
    { "k": "mojito", "t": "Mojitos", "s": "Ferahlatıcı", "g": "i", "img": "/onizleme/tach/mojito.webp", "items": [
      {"id": "mojito-0", "n": "Klasik Mojito", "d": "Lime, taze nane ve soda (alkolsüz)", "p": "150", "img": "/onizleme/tach/i/g-mojito.webp"},
      {"id": "mojito-1", "n": "Aromalı Mojito", "d": "Meyve aromalı, nane ve lime ile (alkolsüz)", "p": "160", "img": "/onizleme/tach/i/g-aromali-mojito.webp"}
    ] },
    { "k": "karisim", "t": "Karışım İçecekler", "s": "", "g": "i", "img": "/onizleme/tach/karisim.webp", "items": [
      {"id": "karisim-0", "n": "Redbull Kokteyl", "d": "Red Bull ve meyve aromalarıyla buzlu kokteyl (alkolsüz)", "p": "240", "tags": ["g"], "img": "/onizleme/tach/i/g-rb-kokteyl.webp"},
      {"id": "karisim-1", "n": "Cool Lime", "d": "TACH usulü", "p": "130", "img": "/onizleme/tach/i/g-coollime.webp"},
      {"id": "karisim-2", "n": "Ballı Süt", "d": "Sıcak süt, biraz bal", "p": "100", "img": "/onizleme/tach/i/g-ballisut.webp"},
      {"id": "karisim-3", "n": "Muzlu Ballı Süt", "d": "Soğuk süt, 1 muz, biraz bal", "p": "110", "img": "/onizleme/tach/i/g-muzlu-ballisut.webp"}
    ] },
    { "k": "vitamin", "t": "Vitamin Bar", "s": "Taze sıkım", "g": "i", "img": "/onizleme/tach/vitamin.webp", "items": [
      {"id": "vitamin-0", "n": "Taze Sıkma Portakal Suyu", "d": "Siparişte sıkılır", "p": "115", "tags": ["v"], "img": "/onizleme/tach/i/g-portakal.webp"},
      {"id": "vitamin-1", "n": "Churchill", "d": "Maden suyu, taze limon ve bir tutam tuz", "p": "85", "img": "/onizleme/tach/i/g-churchill.webp"}
    ] },
    { "k": "icecek", "t": "İçecekler", "s": "Soğuk içecekler", "g": "i", "img": "/onizleme/tach/icecek.webp", "items": [
      {"id": "icecek-0", "n": "Coca Cola", "d": "Buz ve limon ile", "p": "90", "img": "/onizleme/tach/i/g-kola.webp"},
      {"id": "icecek-1", "n": "Fanta", "d": "Buz ile", "p": "90", "img": "/onizleme/tach/i/g-fanta.webp"},
      {"id": "icecek-2", "n": "Sprite", "d": "Buz ve limon ile", "p": "90", "img": "/onizleme/tach/i/g-sprite.webp"},
      {"id": "icecek-3", "n": "Fuse Tea", "d": "Mango, karpuz-çilek, limon, şeftali, kavun-çilek", "p": "90", "img": "/onizleme/tach/i/g-fusetea.webp"},
      {"id": "icecek-4", "n": "Meyveli Soda", "d": "Karpuz-çilek, limon, elma, karadut, nar, guava, bisküvi", "p": "60", "img": "/onizleme/tach/i/g-meyvelisoda.webp"},
      {"id": "icecek-5", "n": "Sade Soda", "d": "Doğal maden suyu", "p": "40", "img": "/onizleme/tach/i/g-soda.webp"},
      {"id": "icecek-6", "n": "Ayran", "d": "Köpüklü, soğuk ayran", "p": "40", "img": "/onizleme/tach/i/g-ayran.webp"},
      {"id": "icecek-7", "n": "Su", "d": "Soğuk su", "p": "20", "img": "/onizleme/tach/i/g-su.webp"},
      {"id": "icecek-8", "n": "Red Bull Energy", "d": "Kutu, buzlu bardakla", "p": "120", "img": "/onizleme/tach/i/g-redbull.webp"}
    ] },
    { "k": "cay", "t": "Sıcak Çaylar", "s": "Demli, bitki ve toz çaylar", "g": "i", "img": "/onizleme/tach/cay.webp", "items": [
      {"id": "cay-0", "n": "Çay", "d": "İnce belli bardakta taze demlenmiş çay", "p": "30", "img": "/onizleme/tach/i/g-cay.webp"},
      {"id": "cay-1", "n": "Kupa Çay", "d": "Büyük kupada demli çay", "p": "45", "img": "/onizleme/tach/i/g-kupacay.webp"},
      {"id": "cay-2", "n": "Kış Çayı", "d": "Tarçın, karanfil ve portakallı sıcak karışım", "p": "90", "img": "/onizleme/tach/i/g-kiscayi.webp"},
      {"id": "cay-3", "n": "Nane Limon", "d": "Taze nane ve limonla bitki çayı", "p": "90", "img": "/onizleme/tach/i/g-nanelimon.webp"},
      {"id": "cay-4", "n": "Adaçayı", "d": "Taze adaçayı yapraklarıyla", "p": "90", "img": "/onizleme/tach/i/g-adacayi.webp"},
      {"id": "cay-5", "n": "Ihlamur", "d": "Ihlamur çiçekleriyle demlenir", "p": "90", "img": "/onizleme/tach/i/g-ihlamur.webp"},
      {"id": "cay-6", "n": "Yeşil Çay", "d": "Hafif içimli yeşil çay", "p": "90", "img": "/onizleme/tach/i/g-yesilcay.webp"},
      {"id": "cay-7", "n": "Kuşburnu (toz)", "d": "Çay bardağında sıcak kuşburnu", "p": "35", "img": "/onizleme/tach/i/g-kusburnu.webp"},
      {"id": "cay-8", "n": "Nane Limon (toz)", "d": "Çay bardağında sıcak nane limon", "p": "35", "img": "/onizleme/tach/i/g-t-nanelimon.webp"},
      {"id": "cay-9", "n": "Oralet Portakal", "d": "Çay bardağında sıcak portakal", "p": "35", "img": "/onizleme/tach/i/g-t-oralet.webp"},
      {"id": "cay-10", "n": "Kako", "d": "Çay bardağında sıcak kakao", "p": "35", "img": "/onizleme/tach/i/g-t-kako.webp"},
      {"id": "cay-11", "n": "Şeftali", "d": "Çay bardağında sıcak şeftali", "p": "35", "img": "/onizleme/tach/i/g-t-seftali.webp"},
      {"id": "cay-12", "n": "Muz Çikolata", "d": "Çay bardağında muz-çikolata", "p": "35", "img": "/onizleme/tach/i/g-t-muzcik.webp"},
      {"id": "cay-13", "n": "Muz", "d": "Çay bardağında sıcak muz", "p": "35", "img": "/onizleme/tach/i/g-t-muz.webp"},
      {"id": "cay-14", "n": "Çilek", "d": "Çay bardağında sıcak çilek", "p": "35", "img": "/onizleme/tach/i/g-t-cilek.webp"},
      {"id": "cay-15", "n": "Kivi", "d": "Çay bardağında sıcak kivi", "p": "35", "img": "/onizleme/tach/i/g-t-kivi.webp"},
      {"id": "cay-16", "n": "Kara Dut", "d": "Çay bardağında sıcak karadut", "p": "35", "img": "/onizleme/tach/i/g-t-karadut.webp"}
    ] },
    { "k": "turk-kahvesi", "t": "Türk Kahveleri", "s": "", "g": "i", "img": "/onizleme/tach/turk-kahvesi.webp", "items": [
      {"id": "turk-kahvesi-0", "n": "Türk Kahvesi", "d": "Köpüklü, geleneksel Türk kahvesi", "p": "85", "img": "/onizleme/tach/i/g-turk.webp"},
      {"id": "turk-kahvesi-1", "n": "Double Türk Kahvesi", "d": "Büyük fincanda çift Türk kahvesi", "p": "120", "img": "/onizleme/tach/i/g-double-turk.webp"},
      {"id": "turk-kahvesi-2", "n": "Sütlü Türk Kahvesi", "d": "", "p": "100", "img": "/onizleme/tach/i/g-sutlu-turk.webp", "variants": [{"id": 213927, "label": "Fincan", "amount": 100, "kind": "standard"}, {"id": 430781, "label": "Double", "amount": 130, "kind": "standard"}]},
      {"id": "turk-kahvesi-3", "n": "Dibek Kahvesi", "d": "Taş dibekte dövülmüş, yumuşak içimli", "p": "90", "img": "/onizleme/tach/i/g-dibek.webp"},
      {"id": "turk-kahvesi-4", "n": "Menengiç Kahvesi", "d": "Kavrulmuş menengiçten, sütlü ve kremsi", "p": "90", "img": "/onizleme/tach/i/g-menengic.webp"},
      {"id": "turk-kahvesi-5", "n": "Damla Sakızlı Türk Kahvesi", "d": "Damla sakızı aromalı Türk kahvesi", "p": "90", "img": "/onizleme/tach/i/g-damla.webp"},
      {"id": "turk-kahvesi-6", "n": "Fındık Aromalı Türk Kahvesi", "d": "Fındık aromalı Türk kahvesi", "p": "90", "img": "/onizleme/tach/i/g-findik-turk.webp"},
      {"id": "turk-kahvesi-7", "n": "Süvari", "d": "Tepside Türk kahvesi, su ve lokumla", "p": "120", "img": "/onizleme/tach/i/g-suvari.webp"}
    ] },
    { "k": "sicak-kahve", "t": "Sıcak Kahveler", "s": "", "g": "i", "img": "/onizleme/tach/sicak-kahve.webp", "items": [
      {"id": "sicak-kahve-0", "n": "Espresso", "d": "", "p": "85", "img": "/onizleme/tach/i/g-espresso.webp", "variants": [{"id": 213999, "label": "Fincan", "amount": 85, "kind": "standard"}, {"id": 213997, "label": "Double", "amount": 90, "kind": "standard"}]},
      {"id": "sicak-kahve-1", "n": "Americano", "d": "Espresso ve sıcak su", "p": "100", "img": "/onizleme/tach/i/g-americano.webp"},
      {"id": "sicak-kahve-2", "n": "Sütlü Americano", "d": "Americano, yanında süt ile", "p": "105", "img": "/onizleme/tach/i/g-sutlu-americano.webp"},
      {"id": "sicak-kahve-3", "n": "Latte", "d": "Espresso ve buharla ısıtılmış süt", "p": "110", "img": "/onizleme/tach/i/g-latte.webp"},
      {"id": "sicak-kahve-4", "n": "Vanilyalı Latte", "d": "Vanilya aromalı latte", "p": "115", "img": "/onizleme/tach/i/g-van-latte.webp"},
      {"id": "sicak-kahve-5", "n": "Karamelli Latte", "d": "Karamel soslu latte", "p": "120", "img": "/onizleme/tach/i/g-kar-latte.webp"},
      {"id": "sicak-kahve-6", "n": "Fındıklı Latte", "d": "Fındık aromalı latte", "p": "120", "img": "/onizleme/tach/i/g-fin-latte.webp"},
      {"id": "sicak-kahve-7", "n": "Latte Macchiato", "d": "Katmanlı süt, espresso ve süt köpüğü", "p": "120", "img": "/onizleme/tach/i/g-lm.webp"},
      {"id": "sicak-kahve-8", "n": "Karamelli Latte Macchiato", "d": "Karamel soslu katmanlı latte", "p": "120", "img": "/onizleme/tach/i/g-kar-lm.webp"},
      {"id": "sicak-kahve-9", "n": "Çikolatalı Latte Macchiato", "d": "Çikolata soslu katmanlı latte", "p": "120", "img": "/onizleme/tach/i/g-cik-lm.webp"},
      {"id": "sicak-kahve-10", "n": "Beyaz Çikolatalı Latte Macchiato", "d": "Beyaz çikolatalı katmanlı latte", "p": "120", "img": "/onizleme/tach/i/g-bc-lm.webp"},
      {"id": "sicak-kahve-11", "n": "Cappuccino", "d": "Espresso ve yoğun süt köpüğü", "p": "110", "img": "/onizleme/tach/i/g-cappuccino.webp"},
      {"id": "sicak-kahve-12", "n": "Çikolatalı Cappuccino", "d": "Çikolatalı, kakao serpilmiş cappuccino", "p": "120", "img": "/onizleme/tach/i/g-cik-cap.webp"},
      {"id": "sicak-kahve-13", "n": "Vanilyalı Cappuccino", "d": "Vanilya aromalı cappuccino", "p": "120", "img": "/onizleme/tach/i/g-van-cap.webp"},
      {"id": "sicak-kahve-14", "n": "Fındıklı Cappuccino", "d": "Fındık aromalı cappuccino", "p": "120", "img": "/onizleme/tach/i/g-fin-cap.webp"},
      {"id": "sicak-kahve-15", "n": "Mocha", "d": "Espresso, çikolata, süt ve krema", "p": "110", "img": "/onizleme/tach/i/g-mocha.webp"},
      {"id": "sicak-kahve-16", "n": "Vanilyalı Mocha", "d": "Vanilya aromalı mocha", "p": "120", "img": "/onizleme/tach/i/g-van-mocha.webp"},
      {"id": "sicak-kahve-17", "n": "Çilekli Mocha", "d": "Çilek aromalı mocha, krema üstü", "p": "120", "img": "/onizleme/tach/i/g-cilek-mocha.webp"},
      {"id": "sicak-kahve-18", "n": "Karamelli Mocha", "d": "Karamel soslu mocha, krema üstü", "p": "120", "img": "/onizleme/tach/i/g-kar-mocha.webp"},
      {"id": "sicak-kahve-19", "n": "Sade Nescafe", "d": "Sıcak su ile hazır kahve", "p": "70", "img": "/onizleme/tach/i/g-sade-nes.webp"},
      {"id": "sicak-kahve-20", "n": "Sütlü Nescafe", "d": "Sıcak süt ile hazır kahve", "p": "100", "img": "/onizleme/tach/i/g-sutlu-nes.webp"},
      {"id": "sicak-kahve-21", "n": "Nescafe 3'ü 1 Arada", "d": "Süt tozu ile", "p": "80", "img": "/onizleme/tach/i/g-nes3.webp"},
      {"id": "sicak-kahve-22", "n": "3'ü 1 Arada (çay bardağında)", "d": "Çay bardağında pratik kahve", "p": "45", "img": "/onizleme/tach/i/g-3u1.webp"}
    ] },
    { "k": "filtre", "t": "Filtre Kahveler", "s": "Demleme", "g": "i", "img": "/onizleme/tach/filtre.webp", "items": [
      {"id": "filtre-0", "n": "Filtre Kahve", "d": "Taze demlenmiş filtre kahve", "p": "95", "img": "/onizleme/tach/i/g-filtre.webp"},
      {"id": "filtre-1", "n": "Karamelli Filtre Kahve", "d": "Karamel aromalı filtre kahve", "p": "100", "img": "/onizleme/tach/i/g-kar-filtre.webp"},
      {"id": "filtre-2", "n": "Fındıklı Filtre Kahve", "d": "Fındık aromalı filtre kahve", "p": "100", "img": "/onizleme/tach/i/g-fin-filtre.webp"},
      {"id": "filtre-3", "n": "Vanilyalı Filtre Kahve", "d": "Vanilya aromalı filtre kahve", "p": "100", "img": "/onizleme/tach/i/g-van-filtre.webp"},
      {"id": "filtre-4", "n": "Süt Potu Filtre Kahve", "d": "Filtre kahve, yanında sıcak süt potu", "p": "110", "img": "/onizleme/tach/i/g-sutpotu.webp"}
    ] },
    { "k": "sicak-icecek", "t": "Sıcak İçecekler", "s": "Kış favorileri", "g": "i", "img": "/onizleme/tach/sicak-icecek.webp", "items": [
      {"id": "sicak-icecek-0", "n": "Salep", "d": "Tarçınla, sıcak ve kıvamlı", "p": "100", "img": "/onizleme/tach/i/g-salep.webp"},
      {"id": "sicak-icecek-1", "n": "Çikolatalı Salep", "d": "Çikolatalı, tarçın serpilmiş salep", "p": "110", "img": "/onizleme/tach/i/g-cik-salep.webp"},
      {"id": "sicak-icecek-2", "n": "Kahveli Salep", "d": "Kahve aromalı salep", "p": "110", "img": "/onizleme/tach/i/g-kahveli-salep.webp"},
      {"id": "sicak-icecek-3", "n": "Sıcak Çikolata", "d": "Yoğun ve sıcak çikolata", "p": "100", "img": "/onizleme/tach/i/g-sicak-cik.webp"},
      {"id": "sicak-icecek-4", "n": "Sıcak Beyaz Çikolata", "d": "Beyaz çikolatalı sıcak içecek", "p": "100", "img": "/onizleme/tach/i/g-beyaz-cik.webp"}
    ] },
    { "k": "nargile", "t": "Nargile", "s": "18 yaş üstü", "g": "n", "img": "/onizleme/tach/nargile.webp", "items": [
      {"id": "nargile-0", "n": "Nargile", "d": "Aroma seçenekleri için garsonumuza sorabilirsin", "p": "450", "tags": ["g"], "img": "/onizleme/tach/i/nargile.webp"},
      {"id": "nargile-1", "n": "Nargile Közü", "d": "Köz yenileme", "p": "50", "img": "/onizleme/tach/i/koz.webp"}
    ] },
    { "k": "extra", "t": "Extra Ürünler", "s": "Eklemeler", "g": "n", "img": "/onizleme/tach/extra.webp", "items": [
      {"id": "extra-0", "n": "Extra Ekmek", "d": "Ekstra ekmek", "p": "20", "img": "/onizleme/tach/i/ekmek.webp"},
      {"id": "extra-1", "n": "Extra Bazlama Ekmek", "d": "Ekstra sıcak bazlama", "p": "30", "img": "/onizleme/tach/i/bazlama.webp"},
      {"id": "extra-2", "n": "Extra Domates Salatalık", "d": "Taze domates ve salatalık", "p": "70", "tags": ["v"], "img": "/onizleme/tach/i/domates.webp", "variants": [{"id": 420739, "label": "1 kişilik", "amount": 70, "kind": "standard"}, {"id": 420741, "label": "2 kişilik", "amount": 80, "kind": "standard"}, {"id": 420743, "label": "3 kişilik", "amount": 100, "kind": "standard"}]},
      {"id": "extra-3", "n": "Servis Ücreti", "d": "Servis ücreti", "p": "50", "img": "/onizleme/tach/i/servis.webp"}
    ] }
  ],
  "feat": [{"id": "burger-0", "t": "Bahçenin klasiği"}, {"id": "pasta-0", "t": "En çok sevilen"}, {"id": "waffle-0", "t": "Paylaşmalık"}, {"id": "karisim-0", "t": "İmza içecek"}],
};

(function () {
  const current = window.TACH_MENU;
  const restoredItemId = "pasta-8";
  const previousPrices = {"turk-kahvesi-2": "100", "sicak-kahve-0": "85"};
  const previousDescriptions = {
    "kahvalti-0": "Domates, biber ve yumurtayla sahanda pişirilir; sıcak ekmekle",
    "kahvalti-4": "İnce yufkada peynirli, çıtır kızartılmış börek",
    "burger-0": "Izgara köfte, taze yeşillik ve özel sos, susamlı ekmekte",
    "burger-2": "Hamburger, yanında patates kızartması ile",
    "burger-3": "Eriyen cheddar'lı burger, yanında patates kızartması ile",
    "burger-4": "Çıtır tavuk burger, yanında patates kızartması ile",
    "ekmekarasi-3": "Izgara köfte, közlenmiş biber ve domatesle",
    "ekmekarasi-4": "Sucuk, kaşar ve domatesle meşhur kumru",
    "ekmekarasi-5": "Izgarada pişmiş sucuk, ekmek arasında",
    "ekmekarasi-6": "Ekmek arasında patates kızartması ve sos",
    "chicken-3": "Nugget, soğan halkası ve patates kızartmasından karışık tabak",
    "aperatif-0": "Çıtır cipsler, sos eşliğinde",
    "waffle-4": "Sıcak çikolata ve taze meyveler, paylaşmalık",
    "sut-0": "Seçtiğin aromayla soğuk süt",
    "turk-kahvesi-2": "Fincan 100 ₺ · double 130 ₺",
    "sicak-kahve-0": "Fincan 85 ₺ · double 90 ₺"
  };
  const defaults = new Map();

  const legacy = {
    ...current,
    v: 1,
    cats: current.cats.map(category => ({
      ...category,
      items: category.items.filter(item => item.id !== restoredItemId).map(item => {
        const { variants, ...before } = item;
        if (variants) before.p = previousPrices[item.id] ?? "";
        before.d = previousDescriptions[item.id] ?? before.d;
        defaults.set(item.id, { before, after: item });
        return before;
      }),
    })),
  };

  function copy(value) {
    return JSON.parse(JSON.stringify(value));
  }

  function canonicalJson(value) {
    return JSON.stringify(value, (_key, entry) => {
      if (entry === null || typeof entry !== "object" || Array.isArray(entry)) return entry;
      return Object.fromEntries(Object.keys(entry).sort().map(key => [key, entry[key]]));
    });
  }

  const legacyJson = canonicalJson(legacy);

  window.TACH_MENU_UPGRADE = function (menu) {
    if (!Array.isArray(menu?.cats) || menu.v >= current.v) return menu;
    if (canonicalJson({ ...menu, v: legacy.v }) === legacyJson) return copy(current);

    const updated = copy(menu);
    updated.v = current.v;

    updated.cats.forEach(category => {
      if (!Array.isArray(category?.items)) return;
      category.items.forEach(item => {
        const stock = defaults.get(item?.id);
        if (!stock || item.n !== stock.before.n) return;

        const { before, after } = stock;
        if (item.d === before.d) item.d = after.d;
        if (after.variants && !Object.hasOwn(item, "variants") && item.p === before.p) {
          item.p = after.p;
          item.variants = copy(after.variants);
        }
      });
    });

    return updated;
  };
})();
