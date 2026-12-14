(function () {
  'use strict';

  const stages = {
    bekliyor: { title: 'Bekliyor', tone: 'blue', next: 'hazirlaniyor', action: 'Hazırlığa başla' },
    hazirlaniyor: { title: 'Hazırlanıyor', tone: 'gold', next: 'hazir', action: 'Hazır' },
    hazir: { title: 'Hazır', tone: 'grn', next: 'teslim', action: 'Teslim edildi' },
    teslim: { title: 'Teslim edildi', tone: 'grn' },
    iptal: { title: 'İptal', tone: 'red' }
  };
  const stations = { mutfak: 'Mutfak', bar: 'Bar' };
  const timestamps = [
    ['t', 'Sipariş'], ['t_bekliyor', 'İstasyona geldi'], ['t_hazirlaniyor', 'Hazırlık başladı'],
    ['t_hazir', 'Hazır'], ['t_teslim', 'Teslim'], ['t_iptal', 'İptal']
  ];

  function active(ticket) {
    return !!stages[ticket.durum]?.next;
  }

  function stationForCategory(category) {
    if (['mutfak', 'bar', 'yok'].includes(category?.istasyon)) return category.istasyon;
    if (category?.g === 'i') return 'bar';
    return category?.g === 'n' ? 'yok' : 'mutfak';
  }

  function enqueue(tx, menu, reference, lines, time = Date.now()) {
    const stationByProduct = new Map((menu?.cats || []).flatMap((category) => (category.items || [])
      .map((item) => [String(item.id), stationForCategory(category)])));
    const batches = new Map();
    for (const line of lines) {
      const station = stationByProduct.get(String(line.id)) || 'mutfak';
      if (station === 'yok') continue;
      if (!batches.has(station)) batches.set(station, []);
      batches.get(station).push({ k: line.k || null, id: line.id, n: line.n, q: line.q });
    }
    for (const [station, items] of batches) {
      const id = [reference.tur, reference.kaynakId, station].join('/');
      if (tx.get('hazirlik', id)) continue;
      tx.set('hazirlik', id, { ...reference, istasyon: station, kalemler: items,
        durum: 'bekliyor', t: Number(reference.t) || time, t_bekliyor: time });
    }
  }

  function setStage(tx, id, ticket, stage, time) {
    tx.set('hazirlik', id, { ...ticket, durum: stage, ['t_' + stage]: ticket['t_' + stage] || time });
  }

  function signature(ticket) {
    if (!ticket) return '';
    return JSON.stringify([ticket.istasyon, ticket.masa, ticket.masaKapanis, ticket.durum, ticket.kalemler]);
  }

  function advance(tx, id, expected, time = Date.now(), expectedSignature) {
    const ticket = tx.get('hazirlik', id);
    const next = ticket && stages[ticket.durum]?.next;
    if (!next || ticket.durum !== expected || (expectedSignature !== undefined && expectedSignature !== signature(ticket))) {
      throw Error('Hazırlık durumu değişti. Güncel işi kontrol edin.');
    }
    setStage(tx, id, ticket, next, time);
    return stages[next].title;
  }

  function cancelledLines(lines) {
    return lines.map(({ n, q }) => ({ n, q }));
  }

  function cancellations(ticket) {
    if (Array.isArray(ticket.iptaller)) return ticket.iptaller;
    // Eski fişler yalnızca satır işaretini veya son iptal saatini saklıyordu.
    const lines = (ticket.kalemler || []).filter((line) => line.iptal || ticket.durum === 'iptal');
    if (!lines.length) return [];
    return [{ id: 'eski', legacy: true, t: ticket.t_iptal || 0, masa: ticket.masa,
      lines: cancelledLines(lines), seenAt: ticket.t_iptal || ticket.t_bekliyor || 1 }];
  }

  function cancel(tx, ticket, keys, time) {
    const selected = ticket.kalemler.filter((line) => !line.iptal && (!keys || keys.has(line.k)));
    if (!selected.length) return;
    const previous = cancellations(ticket);
    const event = { id: ticket.id + '/' + (previous.length + 1), t: time, lines: cancelledLines(selected) };
    if (ticket.tur === 'masa') event.masa = ticket.masa;
    const next = { ...ticket, iptaller: [...previous, event],
      kalemler: ticket.kalemler.map((line) => selected.includes(line) ? { ...line, iptal: true, t_iptal: time } : line) };
    if (next.kalemler.every((line) => line.iptal)) setStage(tx, ticket.id, next, 'iptal', time);
    else tx.set('hazirlik', ticket.id, next);
  }

  function acknowledge(tx, ticketId, eventId, time = Date.now()) {
    const ticket = tx.get('hazirlik', ticketId);
    const event = ticket && cancellations(ticket).find((entry) => entry.id === eventId);
    if (!event) throw Error('İptal bildirimi bulunamadı. Ekranı yenileyin.');
    if (event.seenAt) return false;
    const iptaller = ticket.iptaller.map((entry) => entry.id === eventId ? { ...entry, seenAt: time } : entry);
    tx.set('hazirlik', ticketId, { ...ticket, iptaller });
    return true;
  }

  function updateWeb(tx, menu, id, order, stage, time = Date.now()) {
    if (stage === 'hazir') {
      enqueue(tx, menu, { tur: 'web', kaynakId: id, kanal: order.tur === 'kiosk' ? 'Kiosk ' + (order.yer === 'paket' ? 'paket' : 'burada') : order.tur === 'paket' ? 'Adrese teslim' : 'Gel al', no: order.no || null, t: order.t }, order.items || [], time);
      return;
    }
    for (const ticket of tx.all('hazirlik')) {
      if (ticket.tur !== 'web' || ticket.kaynakId !== id || !active(ticket)) continue;
      if (stage === 'iptal') cancel(tx, ticket, null, time);
      if (stage === 'teslim') setStage(tx, ticket.id, ticket, stage, time);
      if (['yolda', 'gelal'].includes(stage) && ticket.durum !== 'hazir') setStage(tx, ticket.id, ticket, 'hazir', time);
    }
  }

  function cancelLine(tx, table, keyOrKeys, time = Date.now()) {
    const keys = new Set(Array.isArray(keyOrKeys) ? keyOrKeys : [keyOrKeys]);
    for (const ticket of tx.all('hazirlik')) {
      if (ticket.tur !== 'masa' || String(ticket.masa) !== String(table) || !active(ticket) || ticket.masaKapanis) continue;
      cancel(tx, ticket, keys, time);
    }
  }

  function closeTable(tx, table, keys, time) {
    const billKeys = new Set(keys);
    for (const ticket of tx.all('hazirlik')) {
      if (ticket.tur !== 'masa' || String(ticket.masa) !== String(table) || !active(ticket) || ticket.masaKapanis) continue;
      if (ticket.kalemler.some((line) => !line.iptal && billKeys.has(line.k))) tx.set('hazirlik', ticket.id, { ...ticket, masaKapanis: time });
    }
  }

  function ticketCard(ticket) {
    const stage = stages[ticket.durum];
    const title = ticket.tur === 'masa' ? 'Masa ' + ticket.masa :
      ticket.no ? ticket.kanal + ' · No ' + ticket.no : 'Web · ' + ticket.kanal + ' · #' + String(ticket.kaynakId).slice(-8).toUpperCase();
    const items = ticket.kalemler.map((line) => {
      const text = TU.esc(line.q) + ' × ' + TU.esc(line.n);
      if (!line.iptal && ticket.durum !== 'iptal') return '<li>' + text + '</li>';
      return '<li><span class="prep-removed">' + text + '</span> <small class="pill red">İptal' +
        (line.t_iptal ? ' · ' + TU.saat(line.t_iptal) : '') + '</small></li>';
    }).join('');
    const times = timestamps.filter(([key]) => Number(ticket[key]) > 0).map(([key, label]) => '<div><dt>' + label +
      '</dt><dd>' + TU.saat(ticket[key]) + '</dd></div>').join('');
    return '<article class="card prep-card"><div class="prep-title"><h3>' + TU.esc(title) + '</h3>' +
      '<span class="pill">' + stations[ticket.istasyon] + '</span><span class="pill ' + stage.tone + '">' + stage.title + '</span></div>' +
      (ticket.tur === 'masa' ? '<p class="mut">' + TU.esc(ticket.kanal) + (ticket.masaKapanis ? ' · Adisyon kapandı' : '') + '</p>' : '') +
      '<ul class="prep-items">' + items + '</ul><dl class="prep-times">' + times + '</dl>' +
      (stage.next ? '<button class="btn o s" data-h-ticket="' + TU.esc(ticket.id) + '" data-h-stage="' + ticket.durum +
        '" data-h-signature="' + TU.esc(signature(ticket)) + '">' + stage.action + '</button>' : '') + '</article>';
  }

  function filterButtons(attribute, choices, selected, label) {
    return '<div class="tabs" role="group" aria-label="' + label + '">' + Object.entries(choices).map(([key, title]) =>
      '<button type="button" ' + attribute + '="' + key + '" aria-pressed="' + (selected === key) + '">' + title + '</button>').join('') + '</div>';
  }

  function view(tickets, station, history) {
    const group = tickets.filter((ticket) => (station === 'tumu' || ticket.istasyon === station) &&
      stations[ticket.istasyon] && stages[ticket.durum] && Array.isArray(ticket.kalemler));
    const open = group.filter(active);
    const cancelled = group.flatMap((ticket) => cancellations(ticket).map((event) => ({ticket, event})))
      .sort((a, b) => Number(!!a.event.seenAt) - Number(!!b.event.seenAt) || b.event.t - a.event.t);
    const waiting = cancelled.filter(({event}) => !event.seenAt).length;
    const selected = history === 'iptal' ? 'iptal' : history ? 'gecmis' : 'acik';
    const filter = filterButtons('data-h-station', { tumu: 'Tüm istasyonlar', ...stations }, station, 'İstasyon') +
      filterButtons('data-h-history', { acik: 'Açık (' + open.length + ')', iptal: 'İptaller' + (waiting ? ' (' + waiting + ')' : ''), gecmis: 'Geçmiş' }, selected, 'Durum');
    if (selected === 'iptal') {
      const cards = cancelled.map(({ticket, event}) => {
        const title = ticket.tur === 'masa' ? 'Masa ' + (event.masa ?? ticket.masa) :
          ticket.no ? 'Kiosk No ' + ticket.no : 'Web · #' + String(ticket.kaynakId).slice(-8).toUpperCase();
        const state = event.legacy ? 'Eski kayıt' : event.seenAt ? 'Görüldü · ' + TU.saat(event.seenAt) : 'Henüz görülmedi';
        const lines = event.lines.map((line) => '<li>' + TU.esc(line.q) + ' × ' + TU.esc(line.n) + '</li>').join('');
        return '<article class="card prep-card"><div class="prep-title"><h3>' + TU.esc(title) + '</h3>' +
          '<span class="pill">' + stations[ticket.istasyon] + '</span><span class="pill ' + (event.seenAt ? 'grn' : 'red') + '">' +
          state + '</span></div><ul class="prep-items">' + lines + '</ul>' + (event.t ? '<p class="mut">İptal · ' +
          new Date(event.t).toLocaleDateString('tr-TR', {timeZone:'Europe/Istanbul'}) + ' · ' + TU.saat(event.t) + '</p>' : '') + '</article>';
      }).join('');
      return '<div class="prep-filters">' + filter + '</div><p class="prep-print-label">İptaller</p>' +
        (cards ? '<div class="grid2 prep-list">' + cards + '</div>' : '<p class="empty">İptal kaydı yok.</p>');
    }
    const visible = history ? group.filter((ticket) => !active(ticket)).sort((a, b) => b.t_bekliyor - a.t_bekliyor) :
      open.sort((a, b) => a.t_bekliyor - b.t_bekliyor);
    return '<div class="prep-filters">' + filter + '</div><p class="prep-print-label">' +
      (station === 'tumu' ? 'Tüm istasyonlar' : stations[station]) + ' · ' + (history ? 'Geçmiş' : 'Açık işler') + '</p>' +
      (visible.length ? '<div class="grid2 prep-list">' + visible.map(ticketCard).join('') + '</div>' :
        '<p class="empty" role="status">' + (history ? 'Bu istasyonda geçmiş iş yok.' : 'Bu istasyonda bekleyen hazırlık yok.') + '</p>');
  }

  window.TachPrep = { active, enqueue, signature, advance, updateWeb, cancelLine, cancellations, acknowledge, closeTable, view };
})();
