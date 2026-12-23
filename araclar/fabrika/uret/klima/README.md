Klima örneğinin (`/klima`) resimleri.

1. `geo.py`: oda fotoğrafının (Pexels arşivi, `e142870c`) perspektifi iki kaçış noktasından çözülür; duvar, zemin ve tavan metre olarak bilinir.
2. `klima.py oda o.png 1 40`: klimanın kendisi (Blender) o perspektiften, gölgesiyle çizilir. `klima.py urun u.png 1400 64`: stüdyo görüntüsü.
3. Çalışma klasörüne `oda.png` (fotoğraf, 2250 piksel) ve `oda-d.png` (derinlik, `zk.derin`) konur. `harita.py <klasör>`: derinlik haritasıyla her noktanın odadaki yeri bulunur; soğuk havanın oraya varış süresi, güneş/pencere ısısı ve yüzey ayrıntısı hesaplanır.
4. `web.py`: siteye giden dosyalar (`media/klima`).
5. `disunite.py`: bakım bölümündeki paslı dış ünite fotoğrafı (`fe45f8fc`), üstündeki marka yazısı silinir.

Sayfadaki sıcaklık formülü `s/klima.txt` içindeki gölgelendiriciyle ve `yer()` ile aynı olmalı; ilk görüntü (`ilk.webp`) da aynı formülden çizilir.
