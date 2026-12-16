# T.A.C.H. Garden değişiklik günlüğü

## 16 Aralık 2026 · QR masa oturumu

- QR okutulunca telefona o masaya ait bir oturum açılıyor. Kasada masa **kapatıldığı anda** oturum bitiyor: müşterinin telefonunda "Hesabınız kapatıldı" ekranı çıkıyor, masa bilgisi siliniyor, o telefondan artık sipariş verilemiyor ve garson çağrılamıyor.
- Masa numarası adres çubuğunda tutulmuyor; sayfayı yenilemek ya da geri gelmek masaya yeniden bağlamıyor. Oturum en geç 6 saatte kendiliğinden bitiyor.
- Sipariş ve çağrı gönderilirken oturum yeniden denetleniyor; kapanmış masaya giden istek kaydedilmiyor.
- Menüde elle masa numarası yazma kaldırıldı. Sipariş ve çağrı için masadaki QR kodun okutulması gerekiyor.

## 16 Aralık 2026 · Garson ürün ekleme

- Garson ve yönetim panellerinde **+ Ürün ekle** artık ürünü dokunur dokunmaz adisyona yazmıyor. Seçilen ürünler ekranın altındaki **Seçilenler** listesinde adetleri ve toplamıyla birikiyor; ürün kartında da kaç adet seçildiği görünüyor.
- Listeden adet artırılıp azaltılabiliyor. **Adisyona gönder** önce bir kontrol ekranı açıyor; ürünler ancak **Onayla, adisyona ekle** ile adisyona ve hazırlığa gidiyor.
- Gönderilmemiş seçim varken geri çıkılırsa seçimin silineceği soruluyor.

## 14 Aralık 2026 · Bar ve mutfak tabletleri

- Garson ve yönetim panellerindeki **Hazırlık** sayfasına ayrı Bar ve Mutfak ekranları eklendi. İstasyon bağlantıları `/tach/istasyon.html?alan=bar` ve `/tach/istasyon.html?alan=mutfak`.
- QR ve web siparişleri personel onayından sonra, kiosk siparişleri kasadaki onaydan sonra istasyonlara ayrılıyor. Personelin adisyona eklediği ürünler doğrudan hazırlığa gidiyor.
- Her istasyon bekleyen, hazırlanan ve hazır ürünleri ayrı sütunlarda gösteriyor. Masalar ve kiosk sıra numaraları, adetler, sipariş kanalı ve onaydan beri geçen süre görünüyor. Destekleyen tarayıcılarda tam ekran, ekranı açık tutma ve isteğe bağlı sesli bildirim var.
- Adisyonda uygun kalemler tek tek veya topluca iptal edilebiliyor. Ödeme, teslim ve eşit bölüşüm kayıtları denetleniyor. Aynı anda değişen bir fişte eski işlem uygulanmıyor.
- Ürün iptalleri ilgili istasyonda **Gördüm** seçilene kadar ekranda kalıyor. İptal saati, ürün ve adet saklanıyor. Personel panelinde **Hazırlık → İptaller** üzerinden görülme durumu izlenebiliyor.
- **Örneklerle dene** seçeneği geçici prova fişleri oluşturuyor. Bu veriler adisyon, hazırlık veya günlük rapor kayıtlarına yazılmıyor.
- Bu sürüm aynı site adresindeki aynı tarayıcı profilini kullanan bir demodur. Cihazlar arası sipariş aktarımı ile elektrik ve bağlantı kesintisi sonrası eşitleme için ortak bir servis gerekir.

## 13 Aralık 2026 · Tezgâh kiosku

- Yeni [kiosk ekranı](https://eystudios.com.tr/tach/kiosk): müşteri "Burada" ya da "Paket" seçer, kategorilerden ürünleri dokunarak sepete ekler, porsiyonlu ürünlerde seçenek penceresi açılır.
- Ödeme ekrandan alınmaz. Müşteri "Nakit" ya da "Kart (kasadaki POS)" seçer, günlük sıra numarası alır (1, 2, 3…) ve kasaya gider.
- Sipariş panelde **Web sipariş** listesine `KIOSK` etiketiyle düşer. İlk düğme "Ödeme alındı, hazırla" olur, ardından Hazırlık ekranına "Kiosk burada · No 12" başlığıyla gider.
- 75 saniye dokunulmazsa "Devam ediyor musunuz?" sorusu çıkar, 20 saniye içinde cevap yoksa sepet boşalır ve ekran başa döner. Sipariş sonrası ekran 25 saniyede başa döner.
- Dokunmatik cihazda ilk dokunuşta tam ekran açılır, destekleyen tarayıcıda ekran kapanmaz. Nargile ve servis ücreti kioskta listelenmez.
- Veriler şimdilik web siparişi gibi aynı tarayıcı profilinde kalır. Kiosk tableti ile kasa paneli ayrı cihazlarda olacaksa ortak sunucu (Firebase vb.) gerekir.

## 13 Aralık 2026

Bu sürüm [QR menüyü](https://eystudios.com.tr/tach/), [web siparişini](https://eystudios.com.tr/tach/siparis), [garson panelini](https://eystudios.com.tr/tach/garson) ve [yönetim panelini](https://eystudios.com.tr/tach/yonetim) günceller.

### Menü ve işletme

- Başlangıç kataloğu 26 kategori ve 151 ürüne tamamlandı. Eksik 18 fiyat, iki Double seçeneği ve altı seçenekli Pastalar kaydı geri getirildi. Önceden dolu olan 132 temel fiyat korundu.
- Seçenekli 21 üründe 59 fiyat satırı bulunuyor. Ücretli ekler ana porsiyonla birlikte seçilebiliyor. İndirimli fiyat sepete ve adisyona yansıyor. Hazırlık fişinde porsiyon ve seçilen ek ürün birlikte görünüyor.
- Kategori ekranındaki **Menü** düğmesi ana sayfaya dönüyor. Masa numarası ve sepet korunuyor. Türkçe ürün araması ve klavyeyle gezinme iyileştirildi.
- Alt bölüme çalışma saatleri, telefon, yol tarifi ve Instagram eklendi. Sağ üstteki Wi-Fi düğmesi her zaman görünüyor. Ağ bilgisi girilmediyse misafir personele yönlendiriliyor.
- Yönetimden logo, renk teması, adres, telefon, sosyal bağlantılar ve misafir ağı ayarlanabiliyor.

### Yönetim ve personel

- **Menü** ekranında tüm ürünlerde arama, CSV indirme, marka ve logo yönetimi, ek kategoriler, alt başlık, porsiyon ve indirim düzenleme eklendi. Birden çok kategoride gösterilen ürün aynı fiyatı ve sepet satırını kullanıyor.
- Ürünü gizlemek ve geçici olarak satışa kapatmak ayrı işlemler haline geldi. Öne çıkan ürünlerin sırası ve kart etiketi düzenlenebiliyor.
- Birden çok kampanya, kampanya fotoğrafı, bitiş tarihi ve ürün bağlantıları destekleniyor. Önceki tek kampanya kaydı korunuyor.
- **Hazırlık** ekranı ürünleri kategoriye göre mutfağa veya bara yönlendiriyor. İstasyon filtreleri, aşama saatleri, iptal, teslim, geçmiş ve yazdırma eklendi. Web siparişi kodu takip ekranı ve ilgili fişlerde aynı.
- Yönetimden masa aktarma ve açık adisyonları birleştirme eklendi. Önceki tahsilatların masa numarası korunuyor. Bekleyen QR işlemleri, devam eden bölüşüm ve başka sekmede değişen hesaplar kontrol ediliyor.
- **Gün sonu** ekranına hazır dönemler, özel tarih aralığı, CSV ve yazdırma eklendi. İstanbul saatine göre tahsilatlar ödeme gününde, web teslimleri teslim gününde ayrı gösteriliyor.
- Garson ve yönetim ortak arayüz kodunu kullanıyor. Destekleyen tarayıcılarda tam ekran açılabiliyor. Yönetimde örnek personel profili oluşturma, rol seçme ve pasife alma eklendi.

### Düzeltilen işlem hataları

- Aynı QR siparişinin iki sekmede onaylanması tek adisyon kaydı oluşturuyor. 30 saniye içindeki yinelenen garson çağrıları önleniyor.
- Masa numarası, geçerli fiyat, ürünün satış durumu, paket servis ve alt sipariş sınırı kayıttan önce yeniden denetleniyor.
- Kayıt başarısız olursa sepet korunuyor. Gönderim sırasında eklenen ürünler önceki siparişle silinmiyor.
- Eşit bölüşümde kalan pay sayısı ve kuruş farkları korunuyor. Ödemesi alınan satırın silinmesi ve mükerrer tahsilat önleniyor.
- Adisyon kapanışı ve arşivleme tek IndexedDB işleminde tamamlanıyor. Eski yerel kayıtlar taşınırken özelleştirilmiş menü alanları korunuyor.
- Diyaloglarda klavye odağı, Escape ile kapatma, mobil yakınlaştırma ve dar ekran yerleşimleri düzeltildi.

### Kullanım sınırları

Sipariş, çağrı, adisyon, personel profilleri ve yönetim değişiklikleri aynı site adresindeki aynı tarayıcı profilinde saklanır. Web siparişi demosu gerçek müşteri bilgisi istemez. Personel seçimi kimlik doğrulaması sağlamaz. Farklı cihazlar arasında canlı servis, banka veya POS tahsilatı, mali belge ve otomatik yazıcı bağlantısı için ek altyapı gerekir. Katalog fiyatları önceki menü kaydına dayanır.
