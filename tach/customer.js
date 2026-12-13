/* QR menü ve online sipariş için ortak müşteri akışları. */
(function () {
  'use strict';

  const MAX_QUANTITY = 20;

  // Ürün yalnızca ana kategorisine kaydedilir. Ek kategoriler aynı ürüne bakar.
  function catalog(menu, allowed = () => true, editing = false) {
    const brands = new Map((menu.markalar || []).map((brand) => [brand.id, brand.ad]));
    const categories = (menu.cats || []).filter((category) => (editing || !category.gizli) && Array.isArray(category.items));
    const views = new Map(categories.map((category) => [category.k, {...category, items: []}]));
    const links = [];
    categories.forEach((category) => category.items.forEach((item) => {
      if ((!editing && item.gizli) || !allowed(category, item)) return;
      const product = {...item, primaryKey: category.k, img: item.img || category.img, brandName: brands.get(item.markaId)};
      views.get(category.k).items.push(product);
      if (Array.isArray(item.ekKategori)) links.push(product);
    }));
    links.forEach((product) => new Set(product.ekKategori).forEach((key) => {
      const target = views.get(key);
      if (target && product.primaryKey !== key && allowed(target, product)) target.items.push(product);
    }));
    return Array.from(views.values()).filter((category) => editing || category.items.length);
  }

  function subtitle(product) {
    return [product.brandName, product.altBaslik].filter(Boolean).join(' · ');
  }

  function priceCents(value) {
    const cents = Math.round(TU.num(value) * 100);
    return Number.isSafeInteger(cents) && cents > 0 ? cents : null;
  }

  function prices(product) {
    const options = Array.isArray(product.variants) ? product.variants.map(function (variant) {
      if (!variant || !['string', 'number'].includes(typeof variant.id)) return null;
      const baseCents = priceCents(variant.amount);
      if (baseCents === null) return null;
      const saleCents = priceCents(variant.saleAmount);
      const discounted = saleCents !== null && saleCents < baseCents;
      return {
        id: String(variant.id), label: String(variant.label || '').trim(),
        cents: discounted ? saleCents : baseCents, originalCents: discounted ? baseCents : null,
        kind: variant.kind === 'addon' ? 'addon' : 'standard'
      };
    }).filter(Boolean) : [];

    if (options.length) return options;
    const cents = priceCents(product.p);
    return cents === null ? [] : [{id: '', label: '', cents: cents, kind: 'standard'}];
  }

  function productOptions(product) {
    if (product.satisaKapali) return [];
    const options = prices(product);
    const base = options.filter((option) => option.kind === 'standard');
    const extras = options.filter((option) => option.kind === 'addon');
    // Ek ücret tek başına sipariş edilemez. Porsiyon ve ek seçenek birlikte bir sepet satırıdır.
    return base.concat(base.flatMap((portion) => extras.map((extra) => ({
      id: JSON.stringify([portion.id, extra.id]),
      label: [portion.label || 'Standart', extra.label].join(' + '),
      cents: portion.cents + extra.cents,
      kind: 'combined'
    }))));
  }

  function standardPrices(product) {
    return prices(product).filter(function (option) { return option.kind === 'standard'; });
  }

  function lineKey(product, option) {
    return option.id ? JSON.stringify([String(product.id), option.id]) : String(product.id);
  }

  function line(product, option, quantity) {
    const entry = {
      id: String(product.id), n: option.label ? product.n + ' · ' + option.label : product.n,
      p: option.cents / 100, q: quantity
    };
    if (option.id) entry.variantId = option.id;
    return entry;
  }

  function currentPricing(menu, entries, isOrderable) {
    const active = new Map();
    (menu.cats || []).filter((category) => !category.gizli).forEach((category) => {
      (category.items || []).filter((product) => !product.gizli && isOrderable(category, product)).forEach((product) => {
        active.set(String(product.id), product);
      });
    });
    return entries.every(({payload}) => {
      const product = active.get(payload.id);
      if (!product) return false;
      return productOptions(product).some((option) => option.id === (payload.variantId || '') &&
        option.cents === priceCents(payload.p) && line(product, option, payload.q).n === payload.n);
    });
  }

  function priceText(product) {
    const options = standardPrices(product);
    if (!options.length) return 'Fiyat sorunuz';
    const cents = options.map(function (option) { return option.cents; });
    const min = Math.min.apply(null, cents), max = Math.max.apply(null, cents);
    return min === max ? TU.tl(min / 100) : TU.tl(min / 100) + ' – ' + TU.tl(max / 100);
  }

  function variantInfo(product) {
    const options = prices(product).filter(function (option) { return option.label; });
    if (!options.length) return '';
    return '<dl class="price-options">' + options.map(function (option) {
      const prefix = option.kind === 'addon' ? 'Ek seçenek · ' : '';
      const original = option.originalCents === null ? '' : '<del>' + TU.tl(option.originalCents / 100) + '</del> ';
      return '<div><dt>' + TU.esc(prefix + option.label) + '</dt><dd>' + original + TU.tl(option.cents / 100) + '</dd></div>';
    }).join('') + '</dl>';
  }

  function searchText(value) {
    return String(value || '').toLocaleLowerCase('tr-TR').normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '').replace(/ı/g, 'i').replace(/\s+/g, ' ').trim();
  }

  function matches(searchable, query) {
    return query.split(' ').every(function (term) { return searchable.includes(term); });
  }

  function cartState(storage, key) {
    const result = Object.create(null);
    try {
      const value = JSON.parse(storage.getItem(key) || '{}');
      if (!value || typeof value !== 'object' || Array.isArray(value)) return result;
      Object.keys(value).forEach(function (id) {
        const quantity = Number(value[id]);
        if (Number.isSafeInteger(quantity) && quantity > 0) result[id] = Math.min(quantity, MAX_QUANTITY);
      });
    } catch (_) {}
    return result;
  }

  function quantity(value) {
    return Math.max(0, Math.min(MAX_QUANTITY, value));
  }

  function safeTable(value, limit) {
    const text = String(value == null ? '' : value).trim();
    if (!/^\d{1,3}$/.test(text)) return '';
    const number = Number(text);
    return number >= 1 && number <= limit ? String(number) : '';
  }

  function dialog(element) {
    let focus = null, focusGroup = null;
    const bodyOverflow = function (value) { document.body.style.overflow = value; };
    const close = function () { if (element.open) element.close(); };
    element.addEventListener('click', function (event) {
      if (event.target === element || event.target.closest('[data-x]')) close();
    });
    element.addEventListener('close', function () {
      if (element.open) return;
      element.classList.remove('on');
      bodyOverflow(document.querySelector('dialog[open]') ? 'hidden' : '');
      const restore = focus && focus.isConnected && !focus.disabled ? focus : focusGroup?.querySelector('button:not(:disabled)');
      if (restore) restore.focus({preventScroll: true});
      focus = null;
      focusGroup = null;
    });
    return {
      close: close,
      open: function (trigger) {
        if (element.open) return;
        focus = trigger || document.activeElement;
        focusGroup = focus?.closest('[data-ctl], #side');
        element.showModal();
        element.classList.add('on');
        bodyOverflow('hidden');
        const heading = element.querySelector('[tabindex="-1"]');
        if (heading) heading.focus({preventScroll: true});
      }
    };
  }

  window.TachCustomer = {
    catalog: catalog, subtitle: subtitle,
    maxQuantity: MAX_QUANTITY, priceCents: priceCents, prices: prices, productOptions: productOptions,
    lineKey: lineKey, line: line, priceText: priceText, variantInfo: variantInfo, searchText: searchText,
    matches: matches, cartState: cartState, quantity: quantity, safeTable: safeTable, dialog: dialog, currentPricing: currentPricing
  };
})();
