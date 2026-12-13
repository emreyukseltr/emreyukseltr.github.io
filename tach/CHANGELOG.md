# T.A.C.H. Garden değişiklik günlüğü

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
