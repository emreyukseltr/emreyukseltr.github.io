(function () {
  'use strict';

  function signature(bill) {
    if (!bill) return null;
    const { id, ...record } = bill;
    return JSON.stringify(record);
  }

  function lines(bill) { return bill?.kalemler || []; }
  function payments(bill) { return bill?.odemeler || []; }
  function paymentsAt(bill, table) {
    return payments(bill).map((payment) => ({ ...payment, masa: payment.masa ?? table }));
  }

  function hasSplitPayment(bill) {
    return payments(bill).some((payment) => payment.tip === 'bolum' || String(payment.not || '').indexOf('eşit bölüşüm') === 0);
  }

  function balance(bill) {
    const cents = (value) => Math.round(Math.max(0, Number(value) || 0) * 100);
    const total = lines(bill).reduce((sum, line) => sum + cents(line.p) * line.q, 0);
    const paid = payments(bill).reduce((sum, payment) => sum + cents(payment.tutar), 0);
    return total - paid;
  }

  function unsettledSplit(bill) {
    return Number(bill?.bolum?.kalan) > 0 || (hasSplitPayment(bill) && balance(bill) > 0);
  }

  function transfer(tx, source, target, tableLimit, expected) {
    source = String(source);
    target = String(target);
    const valid = /^[1-9]\d{0,2}$/;
    if (!valid.test(source) || !valid.test(target) || source === target || Number(target) > tableLimit) {
      throw Error('Farklı ve ayarlarda tanımlı bir hedef masa seçin.');
    }

    const from = tx.get('masa', source), to = tx.get('masa', target);
    if (!from || !lines(from).length) throw Error('Kaynak masada açık adisyon kalmadı.');
    if (!expected || signature(from) !== expected.source || signature(to) !== expected.target) {
      throw Error('Adisyon değişti. Geri dönüp iki masanın güncel durumunu kontrol edin.');
    }
    if (unsettledSplit(from) || unsettledSplit(to)) {
      throw Error('Eşit bölüşüm sürüyor. Aktarmadan önce kalan ödemeleri tamamlayın.');
    }
    const merged = Boolean(to && (lines(to).length || payments(to).length));
    if (merged && (balance(from) < 0 || balance(to) < 0)) {
      throw Error('Fazla ödeme kaydı bulunan adisyon başka bir adisyonla birleştirilemez.');
    }
    if (merged && (hasSplitPayment(from) || hasSplitPayment(to))) {
      throw Error('Eşit bölüşüm kaydı bulunan adisyon, açık bir adisyonla birleştirilemez.');
    }
    const hasPending = tx.all('olay').some((event) => event.durum === 'yeni' &&
      (event.tip === 'siparis' || event.tip === 'cagri') && [source, target].includes(String(event.masa)));
    if (hasPending) throw Error('İki masadaki bekleyen QR siparişlerini ve çağrıları önce işleyin.');

    const items = [...lines(to), ...lines(from)];
    if (new Set(items.map((item) => item.k)).size !== items.length || items.some((item) => !item.k)) {
      throw Error('Adisyon kalemlerinin kimlikleri çakışıyor ya da eksik.');
    }
    const now = Date.now();
    const opened = [Number(from.acilis), Number(to?.acilis)].filter((value) => Number.isFinite(value) && value > 0);
    const priorMoves = [...(to?.aktarimlar || []), ...(from.aktarimlar || [])].sort((a, b) => a.t - b.t);
    const next = {
      ...from,
      ...to,
      acilis: opened.length ? Math.min(...opened) : now,
      kalemler: items,
      odemeler: [...paymentsAt(to, target), ...paymentsAt(from, source)].sort((a, b) => a.t - b.t),
      aktarimlar: [...priorMoves, { kaynak: source, hedef: target, t: now, birlesti: merged }]
    };
    for (const job of tx.all('hazirlik')) {
      if (job.tur === 'masa' && String(job.masa) === source && !job.masaKapanis && ['bekliyor', 'hazirlaniyor', 'hazir'].includes(job.durum)) {
        tx.set('hazirlik', job.id, { ...job, masa: target });
      }
    }
    tx.set('masa', target, next);
    tx.del('masa', source);
    return { target, merged };
  }

  window.TachTableMove = { signature, transfer };
})();
