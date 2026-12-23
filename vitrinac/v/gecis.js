/* Sayfalar arası geçiş: dokunulan ürünün fotoğrafı ürün sayfasında yerine büyür, geri dönünce kartına küçülür.
   Desteklemeyen tarayıcıda sayfalar olduğu gibi açılır. İlk çizimden önce hazır olması için <head> içinde, sıradan betik olarak yüklenir. */
(function () {
  var A = 'gecis-urun', son = null, dokunulan = null;
  function no(h) { var e = /\/urun\/(\d+)/.exec(h || ''); return e && e[1]; }
  function yaz(v) { try { sessionStorage.setItem(A, v || ''); } catch (e) { /* gizli gezinme */ } }
  function oku() { try { return sessionStorage.getItem(A); } catch (e) { return null; } }
  function gorunur(e) { var k = e && e.getBoundingClientRect(); return k && k.width > 1 && k.bottom > 60 && k.top < innerHeight && k.right > 0 && k.left < innerWidth; }
  function buyuk() { // ürün sayfasında o an görünen fotoğraf
    var l = document.querySelectorAll('.galeri img'), g = document.querySelector('.galeri');
    return l.length ? l[Math.min(l.length - 1, Math.round(g.scrollLeft / (g.clientWidth || 1)))] : null;
  }
  function kartta(id) { // mağazada: önce ortadaki vitrin parçası, sonra listedeki kart
    var l = document.querySelectorAll('.orta a[href$="/urun/' + id + '"] img, .urunler a[href$="/urun/' + id + '"] img');
    for (var i = 0; i < l.length; i++) if (gorunur(l[i])) return l[i];
    return null;
  }
  function adla(e, vt) {
    if (son) son.style.viewTransitionName = '';
    son = e; if (!e) return; e.style.viewTransitionName = 'urun-foto';
    vt.finished.then(function () { e.style.viewTransitionName = ''; }, function () { e.style.viewTransitionName = ''; });
  }
  addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="/urun/"]');
    dokunulan = a && a.querySelector('img'); if (a) yaz(no(a.href));
  }, true);
  addEventListener('pageswap', function (e) {
    if (!e.viewTransition) return;
    if (!dokunulan && no(location.pathname)) yaz(no(location.pathname));
    adla(dokunulan || buyuk(), e.viewTransition); dokunulan = null;
  });
  addEventListener('pagereveal', function (e) {
    if (!e.viewTransition) return;
    var id = oku(); adla(no(location.pathname) ? buyuk() : id && kartta(id), e.viewTransition);
  });
})();
