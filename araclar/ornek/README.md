# Örnek sitelerin üretim araçları

Yalnız geliştirme içindir, siteye çıkmaz (`_config.yml` dışarıda bırakır). Betikler `/tmp/ey` yolunu bekler:

    ln -s "$PWD/araclar/ornek" /tmp/ey

- `yeni/<sayfa>/` ve `yeni/kur.py <sayfa>`: 2026 sonunda eklenen örneklerin parçaları ve tek dosyaya birleştirici.
- `yeni/ana/uygula.py`: ana sayfadaki 41 kart, meslek dizini ve 20 dil dosyası (veri: `D`, `kart1-3.py`). `hk.py`: Hakkımızda bölümü.
- `yeni/og.py`, `yeni/kartlar.py`: paylaşım resmi, kart ve giriş görüntüleri (önce `a/paylas.js`, `a/kart.js`, `a/hero_m.js`).
- `bl/`: Blender (bpy) çizimleri: masa, pastane, gözlük.
- `a/`: denemeler. `node bolum.js <port> <en> <boy> [diller]`, `axe.js`, `tas.js`, `kirp.js` (kesilen İ noktası), `psi.py <yol,…> ikisi` (canlı PageSpeed).

Dikkat: sayfalar üretildikten sonra elle de düzeltildi. Yeniden üretmeden önce çıkan dosyayı `git diff` ile karşılaştırın.
