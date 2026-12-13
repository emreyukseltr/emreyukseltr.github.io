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

  function advance(tx, id, expected, time = Date.now()) {
    const ticket = tx.get('hazirlik', id);
    const next = ticket && stages[ticket.durum]?.next;
    if (!next || ticket.durum !== expected) throw Error('Hazırlık durumu değişti. Güncel işi kontrol edin.');
    setStage(tx, id, ticket, next, time);
    return stages[next].title;
  }

  function updateWeb(tx, menu, id, order, stage, time = Date.now()) {
    if (stage === 'hazir') {
      enqueue(tx, menu, { tur: 'web', kaynakId: id, kanal: order.tur === 'kiosk' ? 'Kiosk ' + (order.yer === 'paket' ? 'paket' : 'burada') : order.tur === 'paket' ? 'Adrese teslim' : 'Gel al', no: order.no || null, t: order.t }, order.items || [], time);
      return;
    }
    for (const ticket of tx.all('hazirlik')) {
      if (ticket.tur !== 'web' || ticket.kaynakId !== id || !active(ticket)) continue;
      if (stage === 'iptal' || stage === 'teslim') setStage(tx, ticket.id, ticket, stage, time);
      if (['yolda', 'gelal'].includes(stage) && ticket.durum !== 'hazir') setStage(tx, ticket.id, ticket, 'hazir', time);
    }
  }

  function cancelLine(tx, table, key, time = Date.now()) {
    for (const ticket of tx.all('hazirlik')) {
      if (ticket.tur !== 'masa' || String(ticket.masa) !== String(table) || !active(ticket) || ticket.masaKapanis) continue;
      if (!ticket.kalemler.some((line) => line.k === key && !line.iptal)) continue;
      ticket.kalemler = ticket.kalemler.map((line) => line.k === key ? { ...line, iptal: true } : line);
      if (ticket.kalemler.every((line) => line.iptal)) setStage(tx, ticket.id, ticket, 'iptal', time);
      else tx.set('hazirlik', ticket.id, ticket);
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
    const items = ticket.kalemler.map((line) => '<li' + (line.iptal ? ' class="prep-removed"' : '') + '>' +
      TU.esc(line.q) + ' × ' + TU.esc(line.n) + (line.iptal ? ' <small>İptal</small>' : '') + '</li>').join('');
    const times = timestamps.filter(([key]) => Number(ticket[key]) > 0).map(([key, label]) => '<div><dt>' + label +
      '</dt><dd>' + TU.saat(ticket[key]) + '</dd></div>').join('');
    return '<article class="card prep-card"><div class="prep-title"><h3>' + TU.esc(title) + '</h3>' +
      '<span class="pill">' + stations[ticket.istasyon] + '</span><span class="pill ' + stage.tone + '">' + stage.title + '</span></div>' +
      (ticket.tur === 'masa' ? '<p class="mut">' + TU.esc(ticket.kanal) + (ticket.masaKapanis ? ' · Adisyon kapandı' : '') + '</p>' : '') +
      '<ul class="prep-items">' + items + '</ul><dl class="prep-times">' + times + '</dl>' +
      (stage.next ? '<button class="btn o s" data-h-ticket="' + TU.esc(ticket.id) + '" data-h-stage="' + ticket.durum + '">' + stage.action + '</button>' : '') + '</article>';
  }

  function filterButtons(attribute, choices, selected, label) {
    return '<div class="tabs" role="group" aria-label="' + label + '">' + Object.entries(choices).map(([key, title]) =>
      '<button type="button" ' + attribute + '="' + key + '" aria-pressed="' + (selected === key) + '">' + title + '</button>').join('') + '</div>';
  }

  function view(tickets, station, history) {
    const group = tickets.filter((ticket) => (station === 'tumu' || ticket.istasyon === station) &&
      stations[ticket.istasyon] && stages[ticket.durum] && Array.isArray(ticket.kalemler));
    const open = group.filter(active);
    const filter = filterButtons('data-h-station', { tumu: 'Tüm istasyonlar', ...stations }, station, 'İstasyon') +
      filterButtons('data-h-history', { acik: 'Açık (' + open.length + ')', gecmis: 'Geçmiş' }, history ? 'gecmis' : 'acik', 'Durum');
    const visible = history ? group.filter((ticket) => !active(ticket)).sort((a, b) => b.t_bekliyor - a.t_bekliyor) :
      open.sort((a, b) => a.t_bekliyor - b.t_bekliyor);
    return '<div class="prep-filters">' + filter + '</div><p class="prep-print-label">' +
      (station === 'tumu' ? 'Tüm istasyonlar' : stations[station]) + ' · ' + (history ? 'Geçmiş' : 'Açık işler') + '</p>' +
      (visible.length ? '<div class="grid2 prep-list">' + visible.map(ticketCard).join('') + '</div>' :
        '<p class="empty" role="status">' + (history ? 'Bu istasyonda geçmiş iş yok.' : 'Bu istasyonda bekleyen hazırlık yok.') + '</p>');
  }

  window.TachPrep = { active, enqueue, advance, updateWeb, cancelLine, closeTable, view };
})();
