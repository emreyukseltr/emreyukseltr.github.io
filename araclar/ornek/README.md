# Örnek sitelerin üretim araçları

Yalnız geliştirme içindir, siteye çıkmaz (`_config.yml` dışarıda bırakır). Betikler `/tmp/ey` yolunu bekler:

    ln -s "$PWD/araclar/ornek" /tmp/ey

- `yeni/<sayfa>/` ve `yeni/kur.py <sayfa>`: 2026 sonunda eklenen örneklerin parçaları ve tek dosyaya birleştirici.
- `yeni/ana/uygula.py`: ana sayfadaki 12 kart (`ONDE`), meslek dizini ve 20 dil dosyası (veri: `D`, `kart1-4.py`). `hk.py`: Hakkımızda bölümü.
- `yeni/og.py`, `yeni/kartlar.py`: paylaşım resmi, kart ve giriş görüntüleri (önce `a/paylas.js`, `a/kart.js`, `a/hero_m.js`).
- `bl/`: Blender (bpy) çizimleri: masa, pastane, gözlük.
- `a/`: denemeler. `node bolum.js <port> <en> <boy> [diller]`, `axe.js`, `tas.js`, `kirp.js` (kesilen İ noktası), `psi.py <yol,…> ikisi` (canlı PageSpeed).

Dikkat: sayfalar üretildikten sonra elle de düzeltildi. Yeniden üretmeden önce çıkan dosyayı `git diff` ile karşılaştırın.

## Yeni örnek nasıl eklenir (`araclar/fabrika`)

0. Önce `ls <sayfa>.html`: aynı adda eski bir örnek varsa başka ad seçin (`kur.py` başka yoldan yapılmış sayfanın üstüne yazmaz; bilerek yenileniyorsa `--yenile`).
1. Kaynak tek dosyadır: `s/<sayfa>.txt` (bölümler `bilgi`, `foto`, `css`, `html`, `js`, `kalip`; metinler `{{Türkçe||English}}`). `python3 araclar/fabrika/kur.py <sayfa>` sayfayı, görselleri, yazı tiplerini
   ve İngilizce dosyasını üretir. Çıkan HTML elle düzeltilmez. Büyük betikler `motor/`, görsel üreticiler `uret/` altında.
2. `liste.py` (`YENI` + `ONDE`) ve `galeri_dil.py` (`SIRA` + 18 dilde birer satır) doldurulur.
3. Paylaşım ve galeri resimleri: `araclar/ornek/a/paylas.js`, `cek.js "<sayfa>~<bekleme>" dm`. Kart kaydı: `kayit.js <sayfa>` (`S` içindeki tarif: dokunma, sürükleme, kaydırma; 390×845 ekranda 4 sn, 300×650 mp4).
4. `ornekler.py`, sonra `python3 araclar/ornek/yeni/ana/uygula.py && node araclar/ana/kur.js` (düğmedeki sayı).
5. Yazı tipi seçerken Türkçe harfleri `gb.py` ile denetleyin (Golos Text'te ğ bozuk).

Yılda bir bakılacaklar: `is-hukuku` kıdem tavanı (`TAVAN`, Ocak ve Temmuz), `kurs` sınav tarihleri, `avukat` dini bayramları.

## İçine yürünen mekân (`steakhouse`, `butik-otel`, `balikci`)
Görüntüler yerelde, ücretsiz çizildi (`araclar/fabrika/uret/steakhouse`: `istemler.json` metinler, `klein.py` çizim, `buyut.py` büyütme, `son.py` büyüt + derinlik haritası + webp,
`kk.py` zeminsiz kesimler, `pis.py` pişme dereceleri, `ray.py` korkuluk derinliği). `cfg.py` sahne listesini (`s/steakhouse.sahne.json`) yazar, `dene.html` + `kare.js` yürüyüşü tek tek karelerle dener.
Yeni mekân için: aynı eksende, aynı göz yüksekliğinde 4-5 kare çiz (her kare öncekinin dar açıdan devamı olsun), derinliği ölç (`zem.py`), `of` değerlerini kare geçişleri oturana kadar ayarla,
ilk kareyi motordan al (`ilk-d.webp`, `ilk-m.webp`). Betiklerdeki yollar o günkü çalışma klasörünü gösterir.
Yeni mekânlarda sayfa bağı `motor/yurusayfa.js`, su ve deniz sesi `motor/suses.js`. Ortak betikler `uret/yuru`, mekâna özel olanlar ve çizim metinleri `uret/butik-otel` ile `uret/balikci` içinde. Telefon resimleri ayrıca çizilmez, `mob.py` aynı resmin ortasını keser. Üç ders: (1) arkadaki sahneyi öndekinin kapısına yapıştır (`kemer.py`, `tz.py`), sonra
aynı iki fotoğrafla yürü: geçiş görünmez. (2) Kemeri, kapıyı saydam yap (`katman.py`), arkasına manzara levhası koy; kenarlar yakından da keskin kalır. (3) Kapıdan uzaktan görünen oda için geniş açılı resim gerekir (`genis.py`, `gen2.py`; sahnede `genis`, `oran`).
(4) Kamera tek fotoğrafın içinde çok ilerlerse yanlardaki eşya lastik gibi uzar. Çare ara karedir (`uret/yuru/ara`): `ara.js` motorun o noktadaki karesini alır, `klein.py` onu aynı açıdan net fotoğrafa çevirir (`i1-3.json`), `otur.py` derinliğini motorunkine oturtur,
`gen.py` yakın eşyanın derinliğini birkaç piksel taşırır (uzayan eşya değil arkadaki koyu duvar olur), `koy.py` sahneyi tam o noktada kısa geçişle ekler. İki fotoğraf tam çakışmıyorsa `ol` ölçeği, `suz` kamerayı kaydırarak denkleştirir. `akis.js` bütün yürüyüşü baştan sona dener.
(5) Düz duvarlı, kemerli yerlerde derinlik haritası kullanma: çizgiler yamulur, kenarlar yırtılır. `butik-otel` ile `balikci` bu yüzden 28 Aralık'ta düzlem yöntemine geçti (`uret/yuru/kutu`): sahneye `z` yerine `yuz` yazılır, oda beş düzlemden kurulur (`kutu.py`),
her birkaç adımda motorun o noktadaki karesi (`ara.js`) `klein.py` ile net bir ana resme çevrilir (`is*.json`), rengi eskisine eşitlenip iki kat büyütülür (`hazir.py`, `son.py`) ve listede öne konur; eskisi kısa bir geçişten sonra biter. Duvarın önünde duran eşya (balık tezgâhı, terazi) aynı düzleme sığmaz,
ayrı saydam katman olur (`terazi.py`, `kat.py`). `kacis.py` döşeme tahtalarının gerçek kaçış noktasını ölçer, `zemin.py` tahtaları o noktaya göre uzatır. `yerles.py` resimleri koyar, `sahne.py` listeyi yazar (aynı adla değişen resme `?v=` ekler, yoksa eski ziyaretçide eski resim yeni sahneyle karışır), `ilkal.js` ilk kareyi motordan alır, `ilk.js` onu tuvalle karşılaştırır.
(6) Yaklaşırken resim kayıyor ya da geçişte çift görünüyorsa sebebi, yakın karenin ayrı çizilmiş olmasıdır. Her kareyi aynı ana dokulardan üret: `kutu/tek.py` ortak yerleşimi (duvarın, tezgâhın, kameraların dünyadaki yeri) tutar, `duvar.py` tek ana duvarı çizer, `kare.py` salon, sofra ve yakın kareleri bu ikisinden iz düşürür; böylece geçişte piksel piksel çakışırlar. Öndeki nesne (tezgâh, terazi) ayrı katmandır ve ilk katman solmadan, bir anda gelir. Kamera yüksekliği yaklaşırken sabit kalsın: yükselirse resim aşağı kayar. `yol` durağının dördüncü sayısı ve sahnenin `ox` alanı kamerayı yana kaydırır.
