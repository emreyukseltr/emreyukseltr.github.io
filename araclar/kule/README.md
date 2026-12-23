# Kıvrım Kule filmi (`/kule`)

Gökdelenden dairenin içine girilen film ve güneş planı Blender (bpy 5.3, işlemciyle Cycles) ile çizilir.
Betikler `/tmp/ey/kule` klasöründe çalışacak şekilde yazıldı: klasörü oraya kopyalayın, içine manzara fotoğrafını `fon.jpg` adıyla koyun.

- `film.py <çıktı> <en> <boy> <örnek> <kareler>`: 0-71 arası yaklaşma, balkon, camdan giriş (bilgisayar 1600×900, telefon 720×1280)
- `cati.py …`: 72-102 arası, tavan erir, kamera yükselir; son kare güneş planıyla aynı yerden bakar (`son.json`)
- `maket.py`: güneş planının evi ve gölge veren kutular (`media/kule/maket*.webp`, `araclar/fabrika/s/kule.maket.json`)
- `cephe.py`: daire seçicideki cephe, ışıklar açık ve kapalı
- `dur.py <çıktı> 1600 1000 40 salon,balkon,yatak`: içeriden bakış resimleri
- `web.py film d|m <klasör>`, `web.py dur|maket|cephe <klasör>`: çizimleri siteye taşır, kare listesini `kule.film.json` içine yazar

Sonra `python3 araclar/fabrika/kur.py kule`. Ana sayfa kaydı: `GEC=/tmp/canli node araclar/gorsel/canli.js kule`.
