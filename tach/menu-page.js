(function () {
  'use strict';

  const $ = (selector) => document.querySelector(selector);
  const $$ = (selector) => Array.from(document.querySelectorAll(selector));
  const T = TU, C = TachCustomer, esc = T.esc, tl = T.tl;
  const demo = TDB.mode === 'demo';
  const tags = {g: ['g', 'Şefin önerisi'], v: ['v', 'Vejetaryen'], h: ['h', 'Acı'], y: ['', 'Yeni']};
  const cartKey = 'tach-mine', tableKey = 'tach-masa', tokenKey = 'tach-masa-oturum', MAX_AGE = 6 * 3600 * 1000;
  let token = null, stopSession = null;
  const sheet = $('#sheet'), sheetBody = $('#sp'), sheetControl = C.dialog(sheet);
  const campaign = $('#kmp'), campaignControl = C.dialog(campaign);
  const searchInput = $('#q'), searchButton = $('#sBtn'), searchBox = $('#search');
  let cart = Object.create(null), products = new Map(), lines = new Map(), categories = [];
  let settings = T.ayarVars(null), table = '', currentCategory = '', homeY = 0, categoryPushed = false;
  let searchY = 0, searchActive = false, initialized = false;
  let inFlightOrder = false, inFlightCall = false, modalView = '', campaignSeen = '';

  function session(key, value) {
    try {
      if (value === undefined) return sessionStorage.getItem(key);
      if (value === null) sessionStorage.removeItem(key);
      else sessionStorage.setItem(key, value);
    } catch (_) {}
    return null;
  }

  try { cart = C.cartState(sessionStorage, cartKey); } catch (_) {}

  function toast(message) {
    const element = $('#toast');
    element.textContent = message;
    element.classList.add('on');
    clearTimeout(toast.timer);
    toast.timer = setTimeout(() => element.classList.remove('on'), 4000);
  }

  function image(path, className = '', lazy = true) {
    return path ? '<img' + (className ? ' class="' + className + '"' : '') + ' src="' + esc(path) + '" alt=""' +
      (lazy ? ' loading="lazy"' : ' loading="eager"') + ' decoding="async">' : '';
  }

  function badges(product) {
    const labels = (product.tags || []).filter((tag) => Object.hasOwn(tags, tag)).map((tag) =>
      '<span class="tag ' + tags[tag][0] + '">' + tags[tag][1] + '</span>');
    if (product.kcal) labels.push('<span class="tag kc">' + esc(product.kcal) + ' kcal</span>');
    if (product.satisaKapali) labels.push('<span class="tag h">Satışa kapalı</span>');
    return labels.length ? '<div class="tags">' + labels.join('') + '</div>' : '';
  }

  function route(category = currentCategory) {
    const url = new URL(location.href);
    url.searchParams.delete('masa'); // masa adres çubuğunda kalmaz; yenileyince eski QR bağlantısı yeniden masaya bağlanmaz
    if (category) url.searchParams.set('k', category); else url.searchParams.delete('k');
    return url;
  }

  function updateTable(candidate, warn) {
    table = C.safeTable(candidate, settings.masa);
    session(tableKey, table || null);
    $('#tbl').hidden = !table;
    $('#tbl span').textContent = table ? 'Masa ' + table + ' · Hoş geldiniz' : '';
    if (warn && candidate && !table) toast('QR bağlantısındaki masa numarası geçersiz. İşlem sırasında masanızı seçin.');
  }

  /* Masa oturumu: QR okutulunca açılır; kasada hesap kapatılınca (oturum sayacı artınca) anında biter */
  const sessionNo = (doc) => (doc && Number(doc.n)) || 0;
  async function bindSession(fresh) {
    if (stopSession) { stopSession(); stopSession = null; }
    if (!table) { token = null; session(tokenKey, null); return; }
    let saved = null;
    try { saved = JSON.parse(session(tokenKey) || 'null'); } catch (_) {}
    let current = 0;
    try { current = sessionNo(await TDB.get('oturum', table)); } catch (_) {}
    if (fresh || !saved || saved.masa !== table) {
      token = {masa: table, n: current, t: Date.now()};
      session(tokenKey, JSON.stringify(token));
    } else token = saved;
    if (!sessionAlive(current)) { endSession(); return; }
    const watched = table;
    stopSession = TDB.watchDoc('oturum', watched, (doc) => { if (token && token.masa === watched && !sessionAlive(sessionNo(doc))) endSession(); });
  }
  function sessionAlive(current) {
    return !!token && token.masa === table && token.n === current && Date.now() - Number(token.t) < MAX_AGE;
  }
  function endSession() {
    if (stopSession) { stopSession(); stopSession = null; }
    const had = !!table;
    token = null; session(tokenKey, null);
    updateTable('', false);
    history.replaceState(history.state, '', route());
    if (had) openSheet('<h3 id="shT" tabindex="-1">Hesabınız kapatıldı</h3><p class="d">Bizi tercih ettiğiniz için teşekkür ederiz. Yeniden sipariş vermek ya da garson çağırmak için masanızdaki QR kodu okutun.</p><button class="btn" type="button" data-x>Tamam</button>', 'ended');
  }
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible' && token && Date.now() - Number(token.t) >= MAX_AGE) endSession();
  });

  function go(y) { window.scrollTo({top: y, behavior: 'instant'}); }

  function selectCategory(key, writeHistory) {
    const next = categories.find((category) => category.k === key);
    if (!next) return;
    if (!currentCategory) homeY = window.scrollY;
    if (writeHistory) {
      if (!currentCategory) {
        history.pushState({tachCategory: true}, '', route(key));
        categoryPushed = true;
      } else history.replaceState(history.state, '', route(key));
    }
    currentCategory = key;
    setSearch(false);
    renderView();
    go(0);
    const heading = document.getElementById('title-' + key);
    if (heading) heading.focus({preventScroll: true});
  }

  function home() {
    if (searchActive) setSearch(false);
    if (categoryPushed && history.state && history.state.tachCategory) {
      history.back();
      return;
    }
    history.replaceState(null, '', route(''));
    currentCategory = '';
    renderView();
    go(homeY);
    $('.brand').focus({preventScroll: true});
  }

  function renderView() {
    const query = C.searchText(searchInput.value), searching = searchActive && !!query;
    const selected = categories.findIndex((category) => category.k === currentCategory);
    document.body.className = searching ? 'v-search' : selected >= 0 ? 'v-cat' : 'v-home';
    let any = false;
    const seen = new Set();
    $$('#menu .it').forEach((card) => {
      const id = card.dataset.product;
      card.hidden = searching && (seen.has(id) || !C.matches(card.dataset.search, query));
      if (!card.hidden) { any = true; seen.add(id); }
    });
    categories.forEach((category, index) => {
      const section = document.getElementById('c-' + category.k);
      section.hidden = searching ? !section.querySelector('.it:not([hidden])') : index !== selected;
    });
    $('#empty').style.display = searching && !any ? 'block' : 'none';
    $('#catbar').hidden = searching;
    $('#nx').hidden = searching || selected < 0;
    $$('#cats .cat').forEach((button) => {
      if (button.dataset.k === currentCategory) button.setAttribute('aria-current', 'page');
      else button.removeAttribute('aria-current');
    });
    const active = $('#cats .cat[aria-current]');
    if (!searching && active && active.parentNode.scrollTo) {
      active.parentNode.scrollTo({left: active.offsetLeft - active.parentNode.offsetWidth / 2 + active.offsetWidth / 2, behavior: 'instant'});
    }
    if (selected >= 0 && !searching) {
      const prev = categories[selected - 1], next = categories[selected + 1];
      $('#nx').innerHTML = (prev ? '<button data-k="' + esc(prev.k) + '"><small>← Önceki</small><b>' + esc(prev.t) + '</b></button>' : '') +
        (next ? '<button class="r" data-k="' + esc(next.k) + '"><small>Sonraki →</small><b>' + esc(next.t) + '</b></button>' : '<button class="r" data-home>Ana menüye dön</button>');
    }
    document.title = selected >= 0 && !searching ? categories[selected].t + ' · TACH Garden Menü' : 'TACH Garden — Bistro Lounge · Menü';
  }

  function setSearch(value) {
    searchActive = value;
    searchBox.classList.toggle('on', value);
    searchInput.disabled = !value;
    searchButton.setAttribute('aria-expanded', String(value));
    if (value) {
      searchY = window.scrollY;
      go(0);
      searchInput.focus({preventScroll: true});
    } else searchInput.value = '';
  }

  function saveCart() {
    session(cartKey, JSON.stringify(cart));
    let count = 0;
    const byProduct = new Map();
    Object.entries(cart).forEach(([key, quantity]) => {
      const line = lines.get(key);
      if (!line) return;
      count += quantity;
      byProduct.set(line.product.id, (byProduct.get(line.product.id) || 0) + quantity);
    });
    $('#cnt').hidden = !count;
    $('#cnt').textContent = count;
    $$('#menu [data-add]').forEach((button) => {
      const n = byProduct.get(button.dataset.add);
      if (n) button.setAttribute('data-n', n); else button.removeAttribute('data-n');
    });
  }

  function indexCatalog(menu) {
    products = new Map();
    lines = new Map();
    categories = C.catalog(menu);
    categories.forEach((category) => category.items.forEach((item) => {
      if (products.has(String(item.id))) return;
      const product = {...item, id: String(item.id), image: T.img(item.img) || T.img(category.img), options: C.productOptions(item)};
      products.set(product.id, product);
      product.options.forEach((option) => lines.set(C.lineKey(product, option), {product, option}));
    }));
    let changed = false;
    Object.keys(cart).forEach((key) => {
      if (lines.has(key)) return;
      const product = products.get(key);
      if (product && product.options.filter((option) => option.kind === 'standard').length === 1) {
        const replacement = C.lineKey(product, product.options[0]);
        cart[replacement] = C.quantity((cart[replacement] || 0) + cart[key]);
      } else changed = true;
      delete cart[key];
    });
    if (changed) toast('Menü güncellendi. Değişen ürünleri sepetinize yeniden ekleyin.');
  }

  function render(menu) {
    indexCatalog(menu);
    $('#menu').innerHTML = categories.map((category) => {
      const rows = category.items.map((item) => {
        const product = products.get(String(item.id));
        const search = C.searchText([product.n, C.subtitle(product), product.d, category.t, ...C.prices(product).map((option) => option.label)].join(' '));
        return '<article class="it' + (product.image ? ' im' : '') + '" data-product="' + esc(product.id) + '" data-search="' + esc(search) + '">' +
          image(product.image, 'th') + '<h3><button class="detail" data-open="' + esc(product.id) + '">' + esc(product.n) + '</button></h3>' +
          '<span class="p' + (product.options.length ? '' : ' q') + '">' + esc(C.priceText(product)) + '</span>' +
          (C.subtitle(product) ? '<p class="product-subtitle">' + esc(C.subtitle(product)) + '</p>' : '') +
          (product.d ? '<p class="d">' + esc(product.d) + '</p>' : '') + badges(product) +
          (product.options.length ? '<button class="qa" data-add="' + esc(product.id) + '" aria-label="' + esc(product.n) +
            (product.options.length > 1 ? ' seçeneklerini aç' : ' sepete ekle') + '">+</button>' : '') + '</article>';
      }).join('');
      return '<section class="cs" id="c-' + esc(category.k) + '"><div class="ban">' + image(T.img(category.img)) +
        '<div class="bt"><h2 id="title-' + esc(category.k) + '" tabindex="-1">' + esc(category.t) + '</h2>' +
        (category.s ? '<p>' + esc(category.s) + '</p>' : '') + '</div></div><div class="list">' + rows + '</div></section>';
    }).join('');
    $('#cats').innerHTML = categories.map((category) => '<button class="cat" data-k="' + esc(category.k) + '">' + esc(category.t) + '</button>').join('');
    $('#grid').innerHTML = (menu.gr || []).map((group) => {
      const groupCategories = categories.filter((category) => category.g === group.k);
      return groupCategories.length ? '<h2 class="gh">' + esc(group.t) + '</h2><div class="cg">' + groupCategories.map((category) =>
        '<a class="cc" href="' + esc(route(category.k).search) + '" data-k="' + esc(category.k) + '">' + image(T.img(category.img)) + '<span>' + esc(category.t) + '</span></a>').join('') + '</div>' : '';
    }).join('');
    $('#feat').innerHTML = (menu.feat || []).filter((featured) => products.has(String(featured.id))).map((featured) => {
      const product = products.get(String(featured.id));
      return '<button class="fc" data-open="' + esc(product.id) + '">' + image(product.image, 'fc-image', false) +
        '<span class="t">' + esc(featured.t || 'Öne çıkan') + '</span><span class="fc-name">' + esc(product.n) +
        '</span><span class="pr">' + esc(C.priceText(product)) + '</span></button>';
    }).join('');
    $('#catalog-empty').hidden = categories.length > 0;
    if (!categories.some((category) => category.k === currentCategory)) currentCategory = '';
    renderView();
    saveCart();
    if (sheet.open && modalView === 'cart' && !inFlightOrder) showCart();
  }

  function openSheet(content, view, trigger) {
    const changed = sheet.open && modalView !== view;
    modalView = view;
    sheetBody.innerHTML = '<div class="grab" aria-hidden="true"></div><button type="button" class="sheet-close" data-x aria-label="Kapat">×</button>' + content;
    sheetControl.open(trigger);
    if (changed) $('#shT').focus({preventScroll: true});
  }

  function changeLine(key, delta) {
    if (inFlightOrder || !lines.has(key)) return false;
    const old = cart[key] || 0;
    const next = C.quantity(old + delta);
    if (next === old) {
      if (delta > 0) toast('Bir seçenekten en fazla ' + C.maxQuantity + ' adet ekleyebilirsiniz.');
      return false;
    }
    if (next) cart[key] = next; else delete cart[key];
    saveCart();
    return true;
  }

  function showProduct(id, trigger) {
    const product = products.get(id);
    if (!product) return;
    const options = product.options;
    let quantity = 1;
    const chooser = options.length > 1 ? '<label class="variant-label" for="price-choice">Seçenek</label><select id="price-choice">' +
      options.map((option, index) => '<option value="' + index + '">' + esc(option.label || 'Standart') + ' · ' + tl(option.cents / 100) + '</option>').join('') + '</select>' : '';
    const buttonRow = options.length ? '<div class="row"><div class="qty"><button data-q="-1" aria-label="Adedi azalt">−</button>' +
      '<span id="qv" aria-live="polite">1</span><button data-q="1" aria-label="Adedi artır">+</button></div><button class="btn" id="add">Sepete ekle · <span id="qp">' +
      tl(options[0].cents / 100) + '</span></button></div>' : (product.satisaKapali ? '' : '<p class="note">Fiyatı personelimize danışabilirsiniz.</p>');
    openSheet((product.image ? '<div class="art">' + image(product.image, '', false) + '</div>' : '') + '<h3 id="shT" tabindex="-1">' + esc(product.n) + '</h3>' +
      (C.subtitle(product) ? '<p class="product-subtitle">' + esc(C.subtitle(product)) + '</p>' : '') +
      (product.d ? '<p class="d">' + esc(product.d) + '</p>' : '') + badges(product) + C.variantInfo(product) + chooser + buttonRow +
      '<p class="note">Alerjen bilgisi için personelimize danışın.</p>', 'product', trigger);
    const select = $('#price-choice');
    const picked = () => options[select ? Number(select.value) : 0];
    const updateAmount = () => { $('#qp').textContent = tl(picked().cents * quantity / 100); };
    if (select) select.addEventListener('change', updateAmount);
    sheetBody.onclick = (event) => {
      const step = event.target.closest('[data-q]');
      if (step && options.length) {
        quantity = Math.max(1, C.quantity(quantity + Number(step.dataset.q)));
        $('#qv').textContent = quantity;
        updateAmount();
      }
      if (event.target.closest('#add') && picked() && changeLine(C.lineKey(product, picked()), quantity)) {
        sheetControl.close();
        toast(product.n + ' sepete eklendi');
      }
    };
  }

  function needTable(then, trigger) {
    if (C.safeTable(table, settings.masa) && token) { then(); return; }
    openSheet('<h3 id="shT" tabindex="-1">Masanızdaki QR kodu okutun</h3><p class="d">Sipariş vermek ve garson çağırmak için masanızdaki QR kodu telefonunuzun kamerasıyla okutun. Menüye bu sayfadan göz atmaya devam edebilirsiniz.</p><button class="btn" type="button" data-x>Tamam</button>', 'table', trigger);
    sheetBody.onclick = null;
  }

  function currentLines() {
    return Object.entries(cart).filter(([key]) => lines.has(key)).map(([key, quantity]) => {
      const {product, option} = lines.get(key);
      return {key, quantity, cents: option.cents * quantity, image: product.image, payload: C.line(product, option, quantity)};
    });
  }

  function showCart(trigger) {
    const entries = currentLines();
    if (!entries.length) {
      sheetBody.onclick = null;
      openSheet('<h3 id="shT" tabindex="-1">Sepetim</h3><p class="d">Menüden ürün seçerek sepetinizi oluşturabilirsiniz.</p><button class="btn" data-x>Menüye dön</button>', 'cart', trigger);
      return;
    }
    const rows = entries.map((entry) => '<div class="cr">' + (image(entry.image) || '<span aria-hidden="true"></span>') + '<span><b>' + esc(entry.payload.n) +
      '</b><small>' + tl(entry.cents / 100) + '</small></span><span class="qty"><button data-c="' + esc(entry.key) + '" data-d="-1" aria-label="' + esc(entry.payload.n) + ' azalt">−</button>' +
      '<span>' + entry.quantity + '</span><button data-c="' + esc(entry.key) + '" data-d="1" aria-label="' + esc(entry.payload.n) + ' artır">+</button></span></div>').join('');
    openSheet('<h3 id="shT" tabindex="-1">Sepetim' + (table ? ' · Masa ' + table : '') + '</h3><div class="ml">' + rows +
      '</div><div class="tot"><span>Toplam</span><span>' + tl(entries.reduce((total, entry) => total + entry.cents, 0) / 100) + '</span></div>' +
      '<div class="row"><button class="btn o" data-x>Ürün ekle</button><button class="btn" id="cw"' + (inFlightOrder ? ' disabled' : '') + '>' +
      (inFlightOrder ? 'Kaydediliyor…' : demo ? 'Deneme siparişini kaydet' : 'Garsona ilet') + '</button></div>' +
      '<button class="btn o clear-cart" id="clr">Sepeti temizle</button>' + (demo ? '<p class="note">Deneme siparişi aynı tarayıcıdaki personel paneline kaydedilir.</p>' : ''), 'cart', trigger);
    sheetBody.onclick = (event) => {
      const step = event.target.closest('[data-d]');
      if (step && changeLine(step.dataset.c, Number(step.dataset.d))) {
        showCart();
        const next = Array.from(sheetBody.querySelectorAll('[data-d]')).find((button) => button.dataset.c === step.dataset.c && button.dataset.d === step.dataset.d);
        (next || $('#shT')).focus({preventScroll: true});
      }
      if (!inFlightOrder && event.target.closest('#clr')) {
        cart = Object.create(null);
        saveCart();
        showCart();
        $('#shT').focus();
      }
      const send = event.target.closest('#cw');
      if (!send || inFlightOrder) return;
      const returnTo = $('#mineBtn');
      sheetControl.close();
      needTable(() => sendOrder(entries), returnTo);
    };
  }

  async function sendOrder(snapshot) {
    if (inFlightOrder || !table || !snapshot.length) return;
    const tableAtSend = table;
    inFlightOrder = true;
    try {
      await TDB.batch((tx) => {
        if (!C.safeTable(tableAtSend, T.ayarVars(tx.get('ayar', 'main')).masa)) throw new Error('table-changed');
        if (!sessionAlive(sessionNo(tx.get('oturum', tableAtSend)))) throw new Error('session-ended');
        if (!C.currentPricing(T.menuVars(tx.get('menu', 'main')), snapshot, () => true)) throw new Error('price-changed');
        return tx.add('olay', {tip: 'siparis', masa: tableAtSend, items: snapshot.map((entry) => entry.payload),
          toplam: snapshot.reduce((total, entry) => total + entry.cents, 0) / 100, t: Date.now(), durum: 'yeni'});
      });
      snapshot.forEach((entry) => {
        const remaining = (cart[entry.key] || 0) - entry.quantity;
        if (remaining > 0) cart[entry.key] = remaining; else delete cart[entry.key];
      });
      saveCart();
      toast(demo ? 'Deneme siparişi kaydedildi · Masa ' + tableAtSend : 'Sipariş iletildi · Masa ' + tableAtSend);
    } catch (error) {
      if (error.message === 'session-ended') endSession();
      else if (error.message === 'price-changed') toast('Menü veya fiyat değişti. Sepetini kontrol edip tekrar dene.');
      else if (error.message === 'table-changed') toast('Masa numarası değişti. Tekrar masa seç.');
      else toast('Sipariş kaydedilemedi. Sepetindeki ürünler duruyor.');
    } finally {
      inFlightOrder = false;
      if (sheet.open && modalView === 'cart') showCart();
    }
  }

  async function callWaiter() {
    const button = $('#callBtn');
    if (inFlightCall || !table) return;
    inFlightCall = true;
    button.disabled = true;
    const currentTable = table;
    try {
      const now = Date.now();
      const record = {tip: 'cagri', masa: currentTable, t: now, durum: 'yeni'};
      const duplicate = await TDB.batch((tx) => {
        if (!C.safeTable(currentTable, T.ayarVars(tx.get('ayar', 'main')).masa)) throw new Error('table-changed');
        if (!sessionAlive(sessionNo(tx.get('oturum', currentTable)))) throw new Error('session-ended');
        if (tx.all('olay').some((event) => event.tip === 'cagri' && String(event.masa) === currentTable && now - Number(event.t) < 30000)) return true;
        tx.add('olay', record);
        return false;
      });
      toast(duplicate ? 'Bu masa için yakın zamanda çağrı kaydedildi.' : demo ? 'Deneme çağrısı kaydedildi · Masa ' + currentTable : 'Garson çağrıldı · Masa ' + currentTable);
    } catch (error) {
      if (error && error.message === 'session-ended') endSession();
      else toast('Çağrı kaydedilemedi. Tekrar deneyebilirsiniz.');
    } finally {
      button.disabled = false;
      inFlightCall = false;
    }
  }

  function wifiName(value = settings) {
    return typeof value.wifiAg === 'string' ? value.wifiAg.trim() : '';
  }

  function showWifi(trigger) {
    const network = wifiName(), password = settings.wifi.trim() ? settings.wifi : '';
    const nameRow = network ? '<div><span class="wifi-label">Ağ adı</span><strong class="wifi-value">' + esc(network) + '</strong></div>' : '';
    const passwordRow = password ? '<label class="wifi-label" for="wifi-password">Şifre<input id="wifi-password" type="text" readonly value="' +
      esc(password) + '" spellcheck="false" autocapitalize="off"></label><button type="button" class="btn" id="wifi-copy">Şifreyi kopyala</button><p class="wifi-status" role="status"></p>' :
      '<p class="d">' + (network ? 'Şifre bilgisi için personelimize danışabilirsiniz.' : 'Wi-Fi bilgileri için personelimize danışabilirsiniz.') + '</p>';
    const alreadyOpen = sheet.open;
    openSheet('<h3 id="shT" tabindex="-1">Misafir Wi-Fi</h3><div class="wifi-panel">' + nameRow + passwordRow + '</div>', 'wifi', trigger);
    sheetBody.onclick = null;
    if (alreadyOpen) $('#shT').focus({preventScroll: true});

    const field = $('#wifi-password');
    if (!field) return;
    const status = $('.wifi-status');
    $('#wifi-copy').addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(field.value);
        status.textContent = 'Şifre kopyalandı.';
      } catch (_) {
        if (!field.isConnected) return;
        field.focus();
        field.select();
        status.textContent = 'Şifreyi seçili alandan kopyalayabilirsiniz.';
      }
    });
  }

  function promo(manual = false) {
    const announcement = settings.duyuru, bar = $('#duyuru');
    const announcementId = announcement && (announcement.id || announcement.metin);
    bar.hidden = !T.live(announcement) || session('tach-dy') === announcementId;
    if (!bar.hidden) {
      bar.querySelector('span').textContent = announcement.metin;
      bar.querySelector('button').onclick = () => { bar.hidden = true; session('tach-dy', announcementId); };
    }
    const list = Array.isArray(settings.kampanyalar) ? settings.kampanyalar : [settings.kampanya];
    const active = list.filter(T.live).map((offer) => {
      const ids = offer.urunler || (offer.urun ? [offer.urun] : []);
      const items = ids.map((id) => products.get(String(id))).filter((product) => product && !product.satisaKapali);
      return {offer, items, visible: !ids.length || items.length};
    }).filter((entry) => entry.visible);
    const button = $('#offers');
    button.hidden = !active.length;
    if (!active.length) {
      if (campaign.open) campaignControl.close();
      return;
    }
    button.textContent = active.length === 1 ? 'Kampanyayı gör' : 'Kampanyaları gör · ' + active.length;
    const ids = active.map(({offer}) => String(offer.id || offer.baslik || offer.metin));
    const id = ids.length === 1 ? ids[0] : JSON.stringify(ids);
    if (sheet.open || (!manual && !campaign.open && (id === campaignSeen || id === session('tach-kmp')))) return;
    campaignSeen = id;
    const container = $('#kmpB');
    container.innerHTML = active.map(({offer, items}, index) => {
      const cover = T.img(offer.img) || items[0]?.image;
      return '<article>' + image(cover, '', index > 0) + '<div class="in">' +
        (active.length > 1 ? '<span class="rb">Kampanya ' + (index + 1) + ' / ' + active.length + '</span>' : '') +
        '<h2' + (index ? '' : ' id="kmpT" tabindex="-1"') + '>' + esc(offer.baslik || 'Kampanya') + '</h2>' +
        (offer.metin ? '<p>' + esc(offer.metin) + '</p>' : '') +
        items.map((item) => '<button class="go" data-kp="' + esc(item.id) + '">' + esc(item.n) + ' →</button>').join('') + '</div></article>';
    }).join('');
    if (!campaign.open) {
      container.scrollTop = 0;
      campaignControl.open(manual ? button : $('.brand'));
    }
  }

  function applySettings(value) {
    const previous = settings;
    settings = T.ayarVars(value);
    TachBusiness.apply(settings);
    $('#wifi2').hidden = !wifiName() && !settings.wifi.trim();
    if (sheet.open && modalView === 'wifi' && (wifiName(previous) !== wifiName() || previous.wifi !== settings.wifi)) showWifi();
    if (table && !C.safeTable(table, settings.masa)) {
      updateTable(table, true);
      history.replaceState(history.state, '', route());
    }
    promo();
  }

  document.addEventListener('click', (event) => {
    const homeButton = event.target.closest('[data-home]');
    if (homeButton) { event.preventDefault(); home(); return; }
    const category = event.target.closest('[data-k]');
    if (category) { event.preventDefault(); selectCategory(category.dataset.k, true); return; }
    const quick = event.target.closest('[data-add]');
    if (quick) {
      const product = products.get(quick.dataset.add);
      if (!product) return;
      if (product.options.length !== 1) showProduct(product.id, quick);
      else if (changeLine(C.lineKey(product, product.options[0]), 1)) toast(product.n + ' sepete eklendi');
      return;
    }
    const item = event.target.closest('[data-open]');
    if (item) showProduct(item.dataset.open, item);
  });

  window.addEventListener('popstate', () => {
    sheetControl.close();
    categoryPushed = !!(history.state && history.state.tachCategory);
    const candidate = new URLSearchParams(location.search).get('k');
    setSearch(false);
    if (categories.some((category) => category.k === candidate)) selectCategory(candidate, false);
    else { currentCategory = ''; renderView(); go(homeY); $('.brand').focus({preventScroll: true}); }
  });
  searchButton.addEventListener('click', () => {
    setSearch(!searchActive);
    renderView();
    if (!searchActive) go(searchY);
  });
  searchInput.addEventListener('input', renderView);
  searchInput.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape') return;
    setSearch(false);
    renderView();
    searchButton.focus();
    go(searchY);
  });
  $('#mineBtn').addEventListener('click', (event) => showCart(event.currentTarget));
  $('#callBtn').addEventListener('click', (event) => needTable(callWaiter, event.currentTarget));
  $('#wBtn').addEventListener('click', (event) => showWifi(event.currentTarget));
  $('#wifi2').addEventListener('click', (event) => showWifi(event.currentTarget));
  $('#top').addEventListener('click', () => go(0));
  window.addEventListener('scroll', () => {
    const show = window.scrollY > 180, top = $('#top');
    top.classList.toggle('on', show);
    top.disabled = !show;
  }, {passive: true});
  $('#offers').addEventListener('click', () => promo(true));
  campaign.addEventListener('click', (event) => {
    const item = event.target.closest('[data-kp]');
    if (!item) return;
    campaignControl.close();
    showProduct(item.dataset.kp, $('.brand'));
  });
  campaign.addEventListener('close', () => session('tach-kmp', campaignSeen));
  sheet.addEventListener('close', () => { if (!sheet.open) modalView = ''; });

  async function start() {
    let catalog;
    try {
      const result = await Promise.all([T.menu(), T.ayar()]);
      catalog = result[0];
      settings = result[1];
    } catch (_) {
      catalog = window.TACH_MENU;
      if (!catalog) {
        $('#catalog-empty').hidden = false;
        $('#catalog-empty').textContent = 'Menü yüklenemedi. Sayfayı yenileyerek tekrar deneyin.';
        return;
      }
    }
    const params = new URLSearchParams(location.search);
    updateTable(params.has('masa') ? params.get('masa') : session(tableKey), params.has('masa'));
    currentCategory = params.get('k') || '';
    history.replaceState(history.state, '', route());
    bindSession(params.has('masa'));
    render(catalog);
    if (currentCategory) go(0);
    $('#demo-notice').hidden = !demo;
    if (demo) $('#callBtn span').textContent = 'Deneme çağrısı';
    applySettings(settings);
    initialized = true;
    TDB.watchDoc('menu', 'main', (entry) => {
      if (initialized) { render(T.menuVars(entry)); promo(); }
    });
    TDB.watchDoc('ayar', 'main', applySettings);
  }

  start();
})();
