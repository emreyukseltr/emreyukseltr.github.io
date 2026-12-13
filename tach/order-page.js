(function () {
  'use strict';

  const $ = (selector) => document.querySelector(selector);
  const $$ = (selector) => Array.from(document.querySelectorAll(selector));
  const T = TU, C = TachCustomer, esc = T.esc, tl = T.tl;
  const demo = TDB.mode === 'demo';
  const sheet = $('#sheet'), sheetBody = $('#sp'), dialog = C.dialog(sheet);
  const cartKey = 'tach-web-sepet', modeKey = 'tach-web-tur', trackingKey = 'tach-web-son';
  let cart = Object.create(null), products = new Map(), lines = new Map(), categories = [];
  let menu = null, settings = T.ayarVars(null), group = '', query = '', orderMode = 'gelal', payment = 'nakit';
  let sending = false, modal = '', observer, unsubscribe = null;
  let checkoutFields = Object.create(null);

  function read(area, key) {
    try { return window[area].getItem(key); } catch (_) { return null; }
  }

  function write(area, key, value) {
    try { window[area].setItem(key, value); } catch (_) {}
  }

  try {
    const hasSession = sessionStorage.getItem(cartKey) !== null;
    cart = C.cartState(hasSession ? sessionStorage : localStorage, cartKey);
    if (!hasSession) {
      sessionStorage.setItem(cartKey, JSON.stringify(cart));
      localStorage.removeItem(cartKey);
    }
    localStorage.removeItem('tach-web-ben');
  } catch (_) {}
  if (read('localStorage', modeKey) === 'paket') orderMode = 'paket';

  function image(path, lazy = true) {
    return path ? '<img src="' + esc(path) + '" alt=""' + (lazy ? ' loading="lazy" decoding="async"' : ' fetchpriority="high"') + '>' : '';
  }

  function toast(message) {
    const element = $('#toast');
    element.textContent = message;
    element.classList.add('on');
    clearTimeout(toast.timer);
    toast.timer = setTimeout(() => element.classList.remove('on'), 3200);
  }

  function webProduct(category, item) {
    return !item.gizli && !/nargile|servis ucreti/.test(C.searchText([category.k, category.t, item.n].join(' '))) && C.productOptions(item).length > 0;
  }

  function indexOrderMenu() {
    products = new Map();
    lines = new Map();
    categories = C.catalog(menu, webProduct);
    categories.forEach((category) => category.items.forEach((item) => {
      if (products.has(String(item.id))) return;
      const product = {...item, id: String(item.id), image: T.img(item.img) || T.img(category.img), options: C.productOptions(item)};
      products.set(product.id, product);
      product.options.forEach((option) => lines.set(C.lineKey(product, option), {product, option}));
    }));
    let changed = false;
    Object.keys(cart).forEach((key) => {
      if (lines.has(key)) return;
      const current = products.get(key);
      if (current && current.options.filter((option) => option.kind === 'standard').length === 1) {
        const replacement = C.lineKey(current, current.options[0]);
        cart[replacement] = C.quantity((cart[replacement] || 0) + cart[key]);
      } else changed = true;
      delete cart[key];
    });
    if (changed) toast('Menü güncellendi. Değişen ürünleri yeniden seçin.');
  }

  function entries() {
    return Object.entries(cart).filter(([key]) => lines.has(key)).map(([key, quantity]) => {
      const {product, option} = lines.get(key);
      return {key, quantity, image: product.image, cents: option.cents * quantity, payload: C.line(product, option, quantity)};
    });
  }

  function totals(snapshot = entries()) {
    return snapshot.reduce((total, item) => ({count: total.count + item.quantity, cents: total.cents + item.cents}), {count: 0, cents: 0});
  }

  function minimumCents() { return C.priceCents(settings.min) || 0; }
  function needsMinimum(total) { return orderMode === 'paket' && total < minimumCents(); }
  function available() { return !!settings.web; }

  function stepper(key, name, quantity, disabled) {
    return '<span class="stp"><button type="button" data-c="' + esc(key) + '" data-d="-1" aria-label="' + esc(name) + ' azalt"' +
      (disabled ? ' disabled' : '') + '>−</button><b>' + quantity + '</b><button type="button" data-c="' + esc(key) +
      '" data-d="1" aria-label="' + esc(name) + ' artır"' + (disabled || quantity >= C.maxQuantity ? ' disabled' : '') + '>+</button></span>';
  }

  function control(id) {
    const product = products.get(id);
    if (!product) return '';
    const disabled = !available() || sending;
    if (product.options.length > 1) {
      const count = product.options.reduce((total, option) => total + (cart[C.lineKey(product, option)] || 0), 0);
      return '<button class="ad" data-options="' + esc(id) + '" aria-label="' + esc(product.n) + ' seçenekleri"' +
        (disabled ? ' disabled' : '') + '>Seç' + (count ? ' (' + count + ')' : '') + '</button>';
    }
    const key = C.lineKey(product, product.options[0]), count = cart[key];
    return count ? stepper(key, product.n, count, disabled) : '<button class="ad" data-c="' + esc(key) +
      '" data-d="1" aria-label="' + esc(product.n) + ' sepete ekle"' + (disabled ? ' disabled' : '') + '>Ekle</button>';
  }

  function price(product) {
    return '<span class="pr">' + esc(C.priceText(product)) + (product.kcal ? '<small>' + esc(product.kcal) + ' kcal</small>' : '') + '</span>';
  }

  function rememberFocus(button) {
    if (!button || !button.matches('[data-c], [data-options], [data-st]')) return null;
    const parent = button.closest('[data-ctl], #sp, #side');
    const dataset = {...button.dataset};
    return function () {
      const group = parent && parent.isConnected ? parent : document;
      const target = Array.from(group.querySelectorAll('button')).find((candidate) =>
        !candidate.disabled && Object.keys(dataset).every((key) => candidate.dataset[key] === dataset[key]));
      const alternate = target || group.querySelector('button:not(:disabled)');
      if (alternate) alternate.focus({preventScroll: true});
    };
  }

  function render() {
    indexOrderMenu();
    const groups = (menu.gr || []).filter((entry) => categories.some((category) => category.g === entry.k));
    if (!groups.some((entry) => entry.k === group)) group = groups.length ? groups[0].k : '';
    $('#grp').innerHTML = groups.map((entry) => '<button type="button" data-g="' + esc(entry.k) + '" aria-pressed="' +
      (entry.k === group) + '">' + esc(entry.k === 'n' ? 'Ekstralar' : entry.t) + '</button>').join('');
    const featured = (menu.feat || []).map((entry) => ({entry, product: products.get(String(entry.id))})).filter(({product}) => product);
    const images = [...new Set([...featured.map(({product}) => product.image), ...categories.map((category) => T.img(category.img))].filter(Boolean))].slice(0, 3);
    const collage = $('#mos'), collageKey = images.join('|');
    if (collage.dataset.key !== collageKey) {
      collage.dataset.key = collageKey;
      collage.innerHTML = images.map((path, index) => image(path, index > 0)).join('');
    }
    $('#featW').hidden = !featured.length;
    $('#feat').innerHTML = featured.map(({entry, product}) => '<article class="fc">' + image(product.image) +
      '<div><em>' + esc(entry.t || '') + '</em><h3>' + esc(product.n) + '</h3><div class="pf">' + price(product) +
      '<span data-ctl="' + esc(product.id) + '">' + control(product.id) + '</span></div></div></article>').join('');
    renderList();
    save();
    if (modal === 'checkout' && sheet.open && !sending) checkout();
  }

  function renderList() {
    const shown = [], seen = new Set();
    const html = categories.filter((category) => query || category.g === group).map((category) => {
      const matches = category.items.map((item) => products.get(String(item.id))).filter((product) => {
        if (!query) return true;
        const text = [product.n, C.subtitle(product), product.d, category.t, ...product.options.map((option) => option.label)];
        if (seen.has(product.id) || !C.matches(C.searchText(text.join(' ')), query)) return false;
        seen.add(product.id);
        return true;
      });
      if (!matches.length) return '';
      shown.push(category);
      return '<section class="c" id="c-' + esc(category.k) + '"><h3 class="ct">' + esc(category.t) + '</h3>' +
        (category.s ? '<p class="s">' + esc(category.s) + '</p>' : '') + '<div class="grid">' + matches.map((product) =>
          '<article class="pc">' + (product.image ? '<div class="ph">' + image(product.image) + '</div>' : '') + '<div class="pb"><h4>' + esc(product.n) + '</h4>' +
          (C.subtitle(product) ? '<p class="product-subtitle">' + esc(C.subtitle(product)) + '</p>' : '') +
          (product.d ? '<p>' + esc(product.d) + '</p>' : '') + '<div class="pf">' + price(product) + '<span data-ctl="' + esc(product.id) + '">' +
          control(product.id) + '</span></div></div></article>').join('') + '</div></section>';
    }).join('');
    $('#menu').innerHTML = html || '<p class="empty" role="status">' + (query ? 'Bu arama için ürün bulunamadı.' : 'Bu bölümde siparişe açık ürün yok.') + '</p>';
    $('#cats').innerHTML = shown.map((category) => '<a href="' + esc('#c-' + encodeURIComponent(category.k)) + '" data-k="' + esc(category.k) + '">' + esc(category.t) + '</a>').join('');
    $('.cats').hidden = !shown.length;
    trackSections();
  }

  function trackSections() {
    if (observer) observer.disconnect();
    if (!window.IntersectionObserver) return;
    observer = new IntersectionObserver((observations) => {
      const visible = observations.find((entry) => entry.isIntersecting);
      if (!visible) return;
      const id = visible.target.id.slice(2);
      $$('#cats a').forEach((anchor) => {
        const active = anchor.dataset.k === id;
        anchor.classList.toggle('on', active);
        if (active) anchor.setAttribute('aria-current', 'location'); else anchor.removeAttribute('aria-current');
      });
    }, {rootMargin: '-70px 0px -70% 0px'});
    $$('#menu section').forEach((section) => observer.observe(section));
  }

  function rows(snapshot) {
    return snapshot.map((entry) => '<div class="cr">' + (image(entry.image) || '<span aria-hidden="true"></span>') + '<span><b>' + esc(entry.payload.n) +
      '</b><small>' + tl(entry.cents / 100) + '</small></span>' + stepper(entry.key, entry.payload.n, entry.quantity, sending || !available()) + '</div>').join('');
  }

  function save() {
    write('sessionStorage', cartKey, JSON.stringify(cart));
    const snapshot = entries(), total = totals(snapshot), tooLow = needsMinimum(total.cents);
    $('#bar').hidden = !total.count;
    $('#bn').textContent = total.count + ' ürün';
    $('#bt').textContent = tl(total.cents / 100);
    $('#bm').textContent = tooLow ? 'Adrese teslim için ' + tl((minimumCents() - total.cents) / 100) + ' daha' : 'Sepeti gör';
    $$('[data-ctl]').forEach((element) => { element.innerHTML = control(element.dataset.ctl); });
    $('#side').innerHTML = '<h3>Sepetin</h3><p class="note">' + (orderMode === 'paket' ? 'Adrese teslim' : 'Gel al') + '</p>' +
      (total.count ? '<div class="lst">' + rows(snapshot) + '</div><div class="tot"><span>Toplam</span><span>' + tl(total.cents / 100) + '</span></div>' +
        (tooLow ? '<p class="err">Adrese teslim için en az ' + tl(minimumCents() / 100) + '.</p>' : '') +
        '<button class="btn" data-go' + (available() && !sending ? '' : ' disabled') + '>Siparişi tamamla</button>' : '<p class="empty">Henüz ürün eklemedin.</p>');
  }

  function setMode(value) {
    orderMode = value === 'paket' && settings.paket !== false ? 'paket' : 'gelal';
    write('localStorage', modeKey, orderMode);
    $$('.mode').forEach((button) => button.setAttribute('aria-pressed', String(button.dataset.tur === orderMode)));
    save();
  }

  function applySettings() {
    const open = $('#open');
    $('#closed').hidden = available();
    open.classList.toggle('off', !available());
    open.querySelector('span').textContent = !available() ? 'Sipariş kapalı' : demo ? 'Deneme modu' : 'Sipariş alıyoruz';
    const delivery = $('.mode[data-tur="paket"]');
    delivery.disabled = settings.paket === false;
    $('#pmin').textContent = delivery.disabled ? 'Şu an kapalı' : minimumCents() ? 'En az ' + tl(minimumCents() / 100) : 'Teslimat ve ödeme seçimi';
    const phone = $('#tel'), footer = $('#ftel');
    const telephone = String(settings.tel || '').replace(/[^\d+]/g, '');
    phone.hidden = !/^\+?\d{7,15}$/.test(telephone);
    if (phone.hidden) footer.textContent = '';
    else {
      phone.href = 'tel:' + telephone;
      phone.textContent = settings.tel;
      footer.innerHTML = 'Sipariş hattı: <a href="' + esc(phone.href) + '">' + esc(settings.tel) + '</a>';
    }
    setMode(orderMode);
  }

  function open(content, view, trigger) {
    const previous = sheet.open && sheet.contains(document.activeElement) ? document.activeElement : null;
    const changed = modal !== view;
    modal = view;
    sheetBody.innerHTML = '<button type="button" class="sheet-close" data-x aria-label="Kapat">×</button>' + content;
    dialog.open(trigger);
    if (previous) {
      const sameId = previous.id && document.getElementById(previous.id);
      const closeButton = !changed && previous.hasAttribute('data-x') && sheetBody.querySelector('[data-x]');
      ((!changed && sameId) || closeButton || $('#shT')).focus({preventScroll: true});
    }
  }

  function changeLine(key, delta) {
    if (sending || !available() || !lines.has(key)) return false;
    const prior = cart[key] || 0, next = C.quantity(prior + delta);
    if (next === prior) {
      if (delta > 0) toast('Bir seçenekten en fazla ' + C.maxQuantity + ' adet ekleyebilirsiniz.');
      return false;
    }
    if (next) cart[key] = next; else delete cart[key];
    save();
    return true;
  }

  function chooseOptions(id, trigger) {
    const product = products.get(id);
    if (!product || !available() || sending) return;
    open('<h3 id="shT" tabindex="-1">' + esc(product.n) + '</h3>' +
      (C.subtitle(product) ? '<p class="product-subtitle">' + esc(C.subtitle(product)) + '</p>' : '') + (product.d ? '<p>' + esc(product.d) + '</p>' : '') +
      C.variantInfo(product) + '<form id="options-form"><label class="f" for="option-choice"><span>Seçenek</span><select id="option-choice">' +
      product.options.map((option, index) => '<option value="' + index + '">' + esc(option.label || 'Standart') + ' · ' + tl(option.cents / 100) + '</option>').join('') +
      '</select></label><button class="btn" type="submit">Sepete ekle</button></form>', 'options', trigger);
    $('#options-form').addEventListener('submit', (event) => {
      event.preventDefault();
      const option = product.options[Number($('#option-choice').value)];
      if (option && changeLine(C.lineKey(product, option), 1)) {
        dialog.close();
        toast(product.n + ' sepete eklendi.');
      }
    });
  }

  function preserveFields() {
    const form = $('#of');
    if (!form || demo) return;
    ['ad', 'tel', 'adres', 'not'].forEach((key) => {
      if (form.elements.namedItem(key)) checkoutFields[key] = form.elements.namedItem(key).value;
    });
  }

  function customerFields() {
    if (demo) return '<p class="note">Deneme siparişinde örnek müşteri bilgileri kullanılır. Kayıt yalnızca bu tarayıcıdaki sipariş panelinde görünür.</p>';
    return '<label class="f"><span>Adın soyadın</span><input name="ad" autocomplete="name" minlength="2" maxlength="60" required></label>' +
      '<label class="f"><span>Telefon</span><input name="tel" type="tel" inputmode="tel" autocomplete="tel" maxlength="22" required></label>' +
      (orderMode === 'paket' ? '<label class="f"><span>Teslimat adresi</span><textarea name="adres" autocomplete="street-address" minlength="8" maxlength="240" required></textarea></label>' : '') +
      '<label class="f"><span>Not <small>(isteğe bağlı)</small></span><input name="not" maxlength="140"></label>';
  }

  function checkout(trigger, message = '') {
    const snapshot = entries(), total = totals(snapshot), tooLow = needsMinimum(total.cents);
    if (!total.count) { dialog.close(); return; }
    const type = orderMode;
    preserveFields();
    open('<h3 id="shT" tabindex="-1">Siparişin</h3>' + rows(snapshot) + '<div class="tot"><span>Toplam</span><span>' + tl(total.cents / 100) + '</span></div>' +
      '<div class="seg" role="group" aria-label="Teslim şekli"><button type="button" data-st="gelal" aria-pressed="' + (orderMode === 'gelal') +
      '">Gel al</button><button type="button" data-st="paket" aria-pressed="' + (orderMode === 'paket') + '"' +
      (settings.paket === false ? ' disabled' : '') + '>Adrese teslim</button></div>' +
      (tooLow ? '<p class="err">Adrese teslim için ' + tl((minimumCents() - total.cents) / 100) + ' daha ekle ya da gel al seç.</p>' : '') +
      '<form id="of">' + customerFields() + (orderMode === 'paket' ? '<div class="seg" role="group" aria-label="Ödeme"><button type="button" data-od="nakit" aria-pressed="' +
      (payment === 'nakit') + '">Kapıda nakit</button><button type="button" data-od="kart" aria-pressed="' + (payment === 'kart') + '">Kapıda kart</button></div>' : '') +
      '<button class="btn submit-order" type="submit"' + (tooLow || !available() || sending ? ' disabled' : '') + '>' +
      (sending ? 'Kaydediliyor…' : (demo ? 'Deneme siparişini kaydet' : 'Siparişi gönder') + ' · ' + tl(total.cents / 100)) + '</button>' +
      '<p class="err" id="oe" role="alert">' + esc(message) + '</p></form><button class="btn o return-menu" data-x>Menüye dön</button>', 'checkout', trigger);
    const form = $('#of');
    Object.keys(checkoutFields).forEach((key) => {
      if (form.elements.namedItem(key)) form.elements.namedItem(key).value = checkoutFields[key];
    });
    form.addEventListener('input', (event) => event.target.setCustomValidity(''));
    form.addEventListener('submit', (event) => submit(event, snapshot, type));
  }

  function customerData(form, type) {
    const delivery = type === 'paket';
    if (demo) return {ad: 'Deneme müşterisi', tel: '', adres: delivery ? 'Deneme teslimat adresi' : '', not: ''};
    const name = form.elements.namedItem('ad'), phone = form.elements.namedItem('tel'), address = form.elements.namedItem('adres');
    const normalized = phone.value.replace(/[^\d]/g, '').replace(/^(?:90|0)(?=\d{10}$)/, '');
    name.setCustomValidity(name.value.trim().length >= 2 ? '' : 'Ad ve soyadı girin.');
    phone.setCustomValidity(/^[2-5]\d{9}$/.test(normalized) ? '' : 'Geçerli bir Türkiye telefon numarası girin.');
    if (address) address.setCustomValidity(address.value.trim().length >= 8 ? '' : 'Teslimat adresini girin.');
    if (!form.reportValidity()) return null;
    return {ad: name.value.trim(), tel: '0' + normalized, adres: address ? address.value.trim() : '', not: form.elements.namedItem('not').value.trim()};
  }

  async function submit(event, snapshot, type) {
    event.preventDefault();
    const form = event.currentTarget, total = totals(snapshot);
    if (sending || !total.count) return;
    const customer = customerData(form, type);
    if (!customer) return;
    const record = {...customer, tur: type, odeme: type === 'paket' ? payment : '', items: snapshot.map((entry) => entry.payload),
      toplam: total.cents / 100, t: Date.now(), durum: 'yeni'};
    const send = form.querySelector('[type="submit"]');
    sending = true;
    send.disabled = true;
    send.textContent = 'Kaydediliyor…';
    let failure = '';
    try {
      const id = await TDB.batch((tx) => {
        const latest = T.ayarVars(tx.get('ayar', 'main'));
        if (!latest.web || type === 'paket' && (latest.paket === false || total.cents < (C.priceCents(latest.min) || 0))) throw new Error('order-settings-changed');
        if (!C.currentPricing(T.menuVars(tx.get('menu', 'main')), snapshot, webProduct)) throw new Error('price-changed');
        return tx.add('web', record);
      });
      snapshot.forEach((entry) => {
        const remaining = (cart[entry.key] || 0) - entry.quantity;
        if (remaining > 0) cart[entry.key] = remaining; else delete cart[entry.key];
      });
      checkoutFields = Object.create(null);
      write('sessionStorage', trackingKey, id);
      if (sheet.open) tracking(id);
      else toast(demo ? 'Deneme siparişi kaydedildi.' : 'Siparişin kaydedildi.');
    } catch (error) {
      const changes = {
        'order-settings-changed': 'Sipariş koşulları değişti. Teslim şeklini ve toplamı kontrol edip tekrar dene.',
        'price-changed': 'Menü veya fiyat değişti. Sepetini kontrol edip tekrar dene.'
      };
      const repriced = Object.hasOwn(changes, error.message);
      failure = repriced ? changes[error.message] : 'Sipariş kaydedilemedi. Sepetindeki ürünler duruyor.';
      if (repriced) {
        try {
          [menu, settings] = await Promise.all([T.menu(), T.ayar()]);
          applySettings();
          render();
        } catch (_) {}
      }
    } finally {
      sending = false;
      save();
      if (failure) {
        if (sheet.open && modal === 'checkout' && entries().length) checkout(undefined, failure);
        else {
          if (sheet.open && modal === 'checkout') dialog.close();
          toast(failure);
        }
      }
    }
  }

  function tracking(id) {
    if (unsubscribe) unsubscribe();
    unsubscribe = TDB.watchDoc('web', id, (order) => {
      if (!order) {
        if (modal === 'tracking') {
          dialog.close();
          toast('Bu sipariş kaydı artık bulunamıyor.');
        }
        return;
      }
      const delivery = order.tur === 'paket', canceled = order.durum === 'iptal';
      const stages = [['yeni', 'Kayıt oluşturuldu'], ['hazir', 'Hazırlanıyor'], delivery ? ['yolda', 'Yolda'] : ['gelal', 'Hazır'], ['teslim', 'Teslim edildi']];
      const selected = stages.findIndex(([key]) => key === order.durum);
      open('<h3 id="shT" tabindex="-1">' + (canceled ? 'Sipariş iptal edildi' : demo ? 'Deneme siparişi kaydedildi' : 'Siparişin kaydedildi') + '</h3>' +
        (!canceled ? '<ol class="st" aria-label="Sipariş durumu">' + stages.map(([, title], index) => '<li class="' +
          (index <= selected ? 'on' : '') + (index === selected ? ' cur' : '') + '"' + (index === selected ? ' aria-current="step"' : '') +
          '><i aria-hidden="true">' + (index < selected ? '✓' : index + 1) + '</i><span><b>' + title + '</b></span></li>').join('') + '</ol>' : '') +
        '<p class="note">#' + esc(String(id).slice(-8).toUpperCase()) + ' · ' + (delivery ? 'Adrese teslim' : 'Gel al') + ' · ' + T.saat(order.t) + '</p><div class="tot"><span>Toplam</span><span>' +
        tl(order.toplam) + '</span></div><button class="btn o return-menu" data-x>Kapat</button>', 'tracking');
    });
  }

  document.addEventListener('click', (event) => {
    const step = event.target.closest('[data-d]');
    if (step && !step.disabled) {
      const restore = rememberFocus(step), was = cart[step.dataset.c] || 0;
      if (changeLine(step.dataset.c, Number(step.dataset.d))) {
        if (!was) toast(lines.get(step.dataset.c).product.n + ' sepete eklendi.');
        if (sheet.open && modal === 'checkout') checkout();
        if (restore) restore();
      }
      return;
    }
    const choices = event.target.closest('[data-options]');
    if (choices) { chooseOptions(choices.dataset.options, choices); return; }
    const mode = event.target.closest('[data-tur]');
    if (mode && !mode.disabled) { setMode(mode.dataset.tur); return; }
    const selectedGroup = event.target.closest('[data-g]');
    if (selectedGroup) {
      group = selectedGroup.dataset.g;
      $$('#grp button').forEach((button) => button.setAttribute('aria-pressed', String(button === selectedGroup)));
      renderList();
      return;
    }
    const go = event.target.closest('[data-go]');
    if (go && !go.disabled) checkout(go);
  });

  sheetBody.addEventListener('click', (event) => {
    const mode = event.target.closest('[data-st]');
    if (mode && !mode.disabled && !sending) {
      const restore = rememberFocus(mode);
      setMode(mode.dataset.st);
      checkout();
      if (restore) restore();
    }
    const choice = event.target.closest('[data-od]');
    if (choice && !sending) {
      payment = choice.dataset.od;
      $$('#sp [data-od]').forEach((button) => button.setAttribute('aria-pressed', String(button === choice)));
    }
  });
  sheet.addEventListener('close', () => {
    if (sheet.open) return;
    if (unsubscribe) { unsubscribe(); unsubscribe = null; }
    modal = '';
    checkoutFields = Object.create(null);
  });
  $('#q').addEventListener('input', (event) => {
    query = C.searchText(event.target.value);
    renderList();
  });
  $('#bar').addEventListener('click', (event) => checkout(event.currentTarget));

  async function start() {
    try {
      const result = await Promise.all([T.menu(), T.ayar()]);
      menu = result[0]; settings = result[1];
      render();
      applySettings();
      $('#demo-notice').hidden = !demo;
      const last = read('sessionStorage', trackingKey) || read('localStorage', trackingKey);
      if (last) {
        const order = await TDB.get('web', last);
        if (order && !['teslim', 'iptal'].includes(order.durum)) tracking(last);
      }
      TDB.watchDoc('menu', 'main', (entry) => {
        menu = T.menuVars(entry);
        render();
      });
      TDB.watchDoc('ayar', 'main', (entry) => {
        settings = T.ayarVars(entry);
        applySettings();
        if (sheet.open && modal === 'checkout' && !sending) checkout();
      });
    } catch (_) {
      $('#closed').hidden = false;
      $('#closed').textContent = 'Sipariş menüsü yüklenemedi. Sayfayı yenileyip tekrar dene.';
    }
  }

  start();
})();
