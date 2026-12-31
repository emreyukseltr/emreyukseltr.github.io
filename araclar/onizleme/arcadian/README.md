# Önizleme kaynağı

`python3 araclar/onizleme/arcadian/kur.py` şu dosyayı yazar: `onizleme/arcadian.html`. Sayfa elle düzenlenmez.

- `menu.py`: menü metni ve süzgeç etiketi kuralları. Etiket yalnızca metinde YAZAN malzemeden çıkar; güvence sözü ("free", "safe") yazılmaz.
- `govde.html`, `stil.css`, `betik.js`: iskelet, görünüm, davranış.
- `uretim/`: görselleri üreten tek seferlik betikler (içlerindeki yollar uyarlanmalı).

Adres: bu sayfada `.html` uzantısı adres çubuğundan silinmez, çünkü aynı adlı `onizleme/arcadian/` klasörü var; uzantısız adres `arcadian/index.html` üzerinden sayfaya döner.

## Alt çubuk ve altın çerçeveler

- Alt çubuk (`.alt > .tepsi`, 1080 px ve altı): üç minyatür `uretim/minik.py` ile Blender'da üretilir
  (`o-<ad>0.webp` sönük, `o-<ad>1.webp` ışıklı; aynı kadraj, altı aynı hizada). Işık, bulunulan bölümün düğmesine kayar:
  eşleme `betik.js` içindeki `AL` (çubuk) ve `NV` (üst menü) listelerinde.
- Çubuğun altında yazı kalmasın diye açılış, duman bölümü ve `scroll-padding-bottom` 150 px pay bırakır; çubuk büyürse üçü birlikte değişir.
- Köşesi oyuk çerçeveler `stil.css` başındaki `--c-*` ve `--k-*` SVG'leridir (`border-image`); altın dolgu `:before` üstündedir.
- "My table" düğmesi ve bildirimler etkinlik bölümü ekrandayken görünmez (`betik.js` içinde `etkGor`): düğme `hidden` olur, liste durur;
  bildirim yalnız ekran okuyucuya gider, kopyalama onayı düğmenin kendisinde yazar.
- Alt çubuğun arkası minyatürlerin tepesinden itibaren tam kapalıdır (`.alt` içindeki `--g`); yazılar minyatürün arkasından görünmesin.
