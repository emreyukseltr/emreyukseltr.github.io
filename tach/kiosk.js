/* Tezgâh kiosku: müşteri ekrandan seçer, ödemeyi kasada yapar. Sipariş panele "kiosk" türüyle düşer. */
(function () {
  'use strict';

  const $ = (selector) => document.querySelector(selector);
  const $$ = (selector) => Array.from(document.querySelectorAll(selector));
  const T = TU, C = TachCustomer, esc = T.esc, tl = T.tl;
  const IDLE_MS = 75000, WARN_S = 20, DONE_S = 25;
  let menu = null, categories = [], products = new Map(), lines = new Map();
  let cart = Object.create(null), place = 'ici', current = '', sending = false;
  let idleTimer = 0, warnTimer = 0, doneTimer = 0, wake = null;

  function screen(name) {
    $$('[data-screen]').forEach((element) => { element.hidden = element.dataset.screen !== name; });
    document.body.dataset.view = name;
    $('#toast').classList.remove('on');
  }

  function kioskProduct(category, item) {
    return !item.gizli && !/nargile|servis ucreti/.test(C.searchText([category.k, category.t, item.n].join(' '))) && C.productOptions(item).length > 0;
  }

  function index() {
    products = new Map();
    lines = new Map();
    categories = C.catalog(menu, kioskProduct);
    categories.forEach((category) => category.items.forEach((item) => {
      if (products.has(String(item.id))) return;
      const product = {...item, id: String(item.id), image: T.img(item.img) || T.img(category.img), options: C.productOptions(item)};
      products.set(product.id, product);
      product.options.forEach((option) => lines.set(C.lineKey(product, option), {product, option}));
    }));
    Object.keys(cart).forEach((key) => { if (!lines.has(key)) delete cart[key]; });
    if (!categories.some((category) => category.k === current)) current = categories.length ? categories[0].k : '';
  }

  function entries() {
    return Object.entries(cart).filter(([key]) => lines.has(key)).map(([key, quantity]) => {
      const {product, option} = lines.get(key);
      return {key, quantity, image: product.image, cents: option.cents * quantity, payload: C.line(product, option, quantity)};
    });
  }

  function totals(snapshot = entries()) {
    return snapshot.reduce((sum, entry) => ({count: sum.count + entry.quantity, cents: sum.cents + entry.cents}), {count: 0, cents: 0});
  }

  function inCart(id) {
    return Object.entries(cart).reduce((sum, [key, quantity]) => sum + (lines.has(key) && lines.get(key).product.id === id ? quantity : 0), 0);
  }

  function renderRail() {
    const groups = (menu.gr || []).filter((group) => categories.some((category) => category.g === group.k));
    const button = (category) => '<button type="button" data-cat="' + esc(category.k) + '" aria-pressed="' + (category.k === current) + '">' +
      (T.img(category.img) ? '<img src="' + esc(T.img(category.img)) + '" alt="" loading="lazy" decoding="async">' : '<span aria-hidden="true"></span>') +
      '<b>' + esc(category.t) + '</b></button>';
    const grouped = groups.map((group) => '<p class="rg">' + esc(group.t || group.k) + '</p>' +
      categories.filter((category) => category.g === group.k).map(button).join('')).join('');
    const rest = categories.filter((category) => !groups.some((group) => group.k === category.g)).map(button).join('');
    $('#rail').innerHTML = grouped + rest;
  }

  function renderProducts() {
    const category = categories.find((entry) => entry.k === current);
    if (!category) { $('#grid').innerHTML = '<p class="empty">Şu an siparişe açık ürün yok. Lütfen kasaya danışın.</p>'; return; }
    const seen = new Set();
    $('#ctitle').textContent = category.t;
    $('#grid').innerHTML = category.items.map((item) => products.get(String(item.id))).filter((product) => {
      if (!product || seen.has(product.id)) return false;
      seen.add(product.id);
      return true;
    }).map((product) => {
      const count = inCart(product.id);
      return '<button type="button" class="tile" data-p="' + esc(product.id) + '">' +
        (product.image ? '<span class="ph"><img src="' + esc(product.image) + '" alt="" loading="lazy" decoding="async"></span>' : '<span class="ph none" aria-hidden="true"></span>') +
        '<span class="tb"><b>' + esc(product.n) + '</b>' + (C.subtitle(product) ? '<small>' + esc(C.subtitle(product)) + '</small>' : '') +
        '<span class="pr">' + esc(C.priceText(product)) + '</span></span>' +
        '<span class="add" aria-hidden="true">' + (count ? count : '+') + '</span>' +
        (count ? '<span class="sr-only">, sepette ' + count + ' adet</span>' : '') + '</button>';
    }).join('');
  }

  function stepper(key, name, quantity) {
    return '<span class="stp"><button type="button" data-k="' + esc(key) + '" data-d="-1" aria-label="' + esc(name) + ' azalt">−</button><b>' + quantity +
      '</b><button type="button" data-k="' + esc(key) + '" data-d="1" aria-label="' + esc(name) + ' artır"' + (quantity >= C.maxQuantity ? ' disabled' : '') + '>+</button></span>';
  }

  function renderCart() {
    const snapshot = entries(), total = totals(snapshot);
    $('#lines').innerHTML = snapshot.length ? snapshot.map((entry) => '<div class="ln"><span><b>' + esc(entry.payload.n) + '</b><small>' +
      tl(entry.cents / 100) + '</small></span>' + stepper(entry.key, entry.payload.n, entry.quantity) + '</div>').join('') :
      '<p class="empty">Sepetiniz boş. Soldan bir ürüne dokunun.</p>';
    $('#ctotal').textContent = tl(total.cents / 100);
    $('#ccount').textContent = total.count + ' ürün';
    $('#go').disabled = !total.count;
    $('#mbar').hidden = !total.count;
    $('#mcount').textContent = total.count + ' ürün';
    $('#mtotal').textContent = tl(total.cents / 100);
    $('#place').textContent = place === 'paket' ? 'Paket' : 'Burada';
  }

  function render() {
    renderRail();
    renderProducts();
    renderCart();
  }

  function change(key, delta) {
    if (!lines.has(key)) return;
    const next = C.quantity((cart[key] || 0) + delta);
    if (next > 0) cart[key] = next; else delete cart[key];
    renderProducts();
    renderCart();
  }

  function flash(text) {
    const element = $('#toast');
    element.textContent = text;
    element.classList.add('on');
    clearTimeout(flash.timer);
    flash.timer = setTimeout(() => element.classList.remove('on'), 1800);
  }

  function pick(product) {
    if (product.options.length === 1) {
      change(C.lineKey(product, product.options[0]), 1);
      flash(product.n + ' sepete eklendi');
      return;
    }
    $('#opt').innerHTML = '<h2 id="optT" tabindex="-1">' + esc(product.n) + '</h2>' + (product.d ? '<p class="mut">' + esc(product.d) + '</p>' : '') +
      '<div class="ops">' + product.options.map((option) => '<button type="button" data-o="' + esc(C.lineKey(product, option)) + '"><span>' +
      esc(option.label || 'Standart') + '</span><b>' + tl(option.cents / 100) + '</b></button>').join('') + '</div>' +
      '<button type="button" class="btn o" data-close>Vazgeç</button>';
    $('#optDlg').showModal();
  }

  function openCart() { document.body.classList.add('cart-open'); }
  function closeCart() { document.body.classList.remove('cart-open'); }

  function payStep() {
    if (!totals().count) return;
    closeCart();
    $('#paytotal').textContent = tl(totals().cents / 100);
    $('#payerr').textContent = '';
    screen('pay');
  }

  function istanbulDay(time) {
    return new Intl.DateTimeFormat('en-CA', {timeZone: 'Europe/Istanbul'}).format(new Date(time));
  }

  async function submit(method) {
    if (sending) return;
    const snapshot = entries(), total = totals(snapshot);
    if (!total.count) return;
    sending = true;
    $$('[data-pay]').forEach((button) => { button.disabled = true; });
    $('#payerr').textContent = 'Kaydediliyor…';
    try {
      const now = Date.now();
      const saved = await TDB.batch((tx) => {
        if (!C.currentPricing(T.menuVars(tx.get('menu', 'main')), snapshot, kioskProduct)) throw new Error('price-changed');
        const today = istanbulDay(now);
        const last = tx.all('web').filter((order) => order.tur === 'kiosk' && istanbulDay(order.t) === today)
          .reduce((max, order) => Math.max(max, Number(order.no) || 0), 0);
        const no = last + 1;
        const id = tx.add('web', {ad: 'Kiosk No ' + no, tel: '', adres: '', not: '', tur: 'kiosk', yer: place, odeme: method,
          no, items: snapshot.map((entry) => entry.payload), toplam: total.cents / 100, t: now, durum: 'yeni'});
        return {id, no};
      });
      cart = Object.create(null);
      done(saved.no, method, total.cents);
    } catch (error) {
      $('#payerr').textContent = error.message === 'price-changed' ?
        'Menüde fiyat değişti. Sepetinizi kontrol edip tekrar deneyin.' : 'Sipariş kaydedilemedi. Lütfen tekrar deneyin ya da kasaya danışın.';
      if (error.message === 'price-changed') {
        try { menu = await T.menu(); index(); render(); } catch (_) {}
      }
    } finally {
      sending = false;
      $$('[data-pay]').forEach((button) => { button.disabled = false; });
    }
  }

  function done(no, method, cents) {
    $('#toast').classList.remove('on');
    $('#dno').textContent = no;
    $('#dmsg').textContent = method === 'kasa-kart' ?
      'Kasaya gidip numaranızı söyleyin, ' + tl(cents / 100) + ' tutarı kartla ödeyin.' :
      'Kasaya gidip numaranızı söyleyin, ' + tl(cents / 100) + ' tutarı nakit ödeyin.';
    $('#dplace').textContent = place === 'paket' ? 'Paket sipariş' : 'Burada yenecek';
    screen('done');
    render();
    let left = DONE_S;
    $('#dleft').textContent = left;
    clearInterval(doneTimer);
    doneTimer = setInterval(() => {
      left -= 1;
      $('#dleft').textContent = left;
      if (left <= 0) reset();
    }, 1000);
  }

  function reset() {
    clearInterval(doneTimer);
    clearInterval(warnTimer);
    clearTimeout(idleTimer);
    cart = Object.create(null);
    place = 'ici';
    current = categories.length ? categories[0].k : '';
    closeCart();
    if ($('#optDlg').open) $('#optDlg').close();
    if ($('#idleDlg').open) $('#idleDlg').close();
    if (menu) render();
    screen('start');
  }

  function poke() {
    clearTimeout(idleTimer);
    const view = document.body.dataset.view;
    if (view !== 'menu' && view !== 'pay') return;
    idleTimer = setTimeout(() => {
      if (!totals().count && view === 'menu') { reset(); return; }
      let left = WARN_S;
      $('#ileft').textContent = left;
      if (!$('#idleDlg').open) $('#idleDlg').showModal();
      clearInterval(warnTimer);
      warnTimer = setInterval(() => {
        left -= 1;
        $('#ileft').textContent = left;
        if (left <= 0) reset();
      }, 1000);
    }, IDLE_MS);
  }

  async function keepAwake() {
    try { if ('wakeLock' in navigator && !wake && document.visibilityState === 'visible') wake = await navigator.wakeLock.request('screen'); } catch (_) {}
    if (wake) wake.addEventListener('release', () => { wake = null; }, {once: true});
  }

  function begin(where) {
    place = where;
    const root = document.documentElement;
    try { if (root.requestFullscreen && !document.fullscreenElement && matchMedia('(pointer: coarse)').matches) root.requestFullscreen().catch(() => {}); } catch (_) {}
    keepAwake();
    render();
    screen('menu');
    $('#grid').scrollTop = 0;
    poke();
  }

  document.addEventListener('click', (event) => {
    const target = event.target;
    const start = target.closest('[data-start]');
    if (start) { begin(start.dataset.start); return; }
    const category = target.closest('[data-cat]');
    if (category) { current = category.dataset.cat; renderRail(); renderProducts(); $('#grid').scrollTop = 0; return; }
    const tile = target.closest('[data-p]');
    if (tile) { const product = products.get(tile.dataset.p); if (product) pick(product); return; }
    const option = target.closest('[data-o]');
    if (option) {
      change(option.dataset.o, 1);
      $('#optDlg').close();
      flash(lines.get(option.dataset.o).product.n + ' sepete eklendi');
      return;
    }
    const step = target.closest('[data-d]');
    if (step && !step.disabled) { change(step.dataset.k, Number(step.dataset.d)); return; }
    if (target.closest('[data-close]')) { target.closest('dialog').close(); return; }
    if (target.closest('#mbar')) { openCart(); return; }
    if (target.closest('[data-cart-close]')) { closeCart(); return; }
    if (target.closest('#go')) { payStep(); return; }
    if (target.closest('[data-back]')) { screen('menu'); poke(); return; }
    const pay = target.closest('[data-pay]');
    if (pay && !pay.disabled) { submit(pay.dataset.pay); return; }
    if (target.closest('[data-place]')) { place = place === 'paket' ? 'ici' : 'paket'; renderCart(); return; }
    if (target.closest('[data-reset]')) {
      if (totals().count && document.body.dataset.view !== 'done' && !confirm('Sepet boşaltılsın ve baştan başlansın mı?')) return;
      reset();
      return;
    }
    if (target.closest('[data-stay]')) { clearInterval(warnTimer); $('#idleDlg').close(); poke(); }
  });
  ['pointerdown', 'keydown'].forEach((type) => addEventListener(type, () => {
    if (!$('#idleDlg').open) poke();
  }, {passive: true}));
  $('#optDlg').addEventListener('click', (event) => { if (event.target === event.currentTarget) event.currentTarget.close(); });
  addEventListener('contextmenu', (event) => { if (event.target.closest('.kiosk')) event.preventDefault(); });
  document.addEventListener('visibilitychange', keepAwake);

  async function load() {
    try {
      menu = await T.menu();
      index();
      render();
      $('#demo').hidden = TDB.mode !== 'demo';
      $$('[data-start]').forEach((button) => { button.disabled = false; });
      TDB.watchDoc('menu', 'main', (entry) => {
        menu = T.menuVars(entry);
        index();
        if (document.body.dataset.view !== 'done') render();
      });
    } catch (_) {
      $('#serr').hidden = false;
    }
  }

  screen('start');
  load();
})();
