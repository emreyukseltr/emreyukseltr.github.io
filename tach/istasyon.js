(function () {
  'use strict';

  const H = TachPrep, esc = TU.esc;
  const $ = (query) => document.querySelector(query);
  const $$ = (query) => Array.from(document.querySelectorAll(query));
  const icons = {
    cup: '<path d="M3 9h14v5a6 6 0 0 1-6 6H9a6 6 0 0 1-6-6zM17 10h1.5a3 3 0 0 1 0 6H17M7 6V3m5 3V3"/>',
    chef: '<path d="M5 15a5 5 0 1 1 1-10 7 7 0 0 1 12 0 5 5 0 1 1 1 10v6H5zM5 17h14m-9-4v-3m4 3v-3"/>',
    mute: '<path d="M4 4l16 16M8 8q-2 2-2 5l-2 4h13M10 5a6 6 0 0 1 8 6v2m-8 7q2 2 4 0"/>',
    sound: '<path d="M6 11a6 6 0 1 1 12 0v2l2 4H4l2-4zM10 20q2 2 4 0M12 5V3"/>',
    full: '<path d="M4 9V4h5m6 0h5v5m0 6v5h-5M9 20H4v-5"/>',
    exit: '<path d="M9 4v5H4m16 0h-5V4m0 16v-5h5M4 15h5v5"/>',
    reset: '<path d="M4 4v6h6M5 9a8 8 0 1 1-.5 6"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    play: '<path d="M7 4l12 8-12 8z"/>',
    check: '<path d="M4 13l5 5L20 6"/>',
    done: '<path d="M2 12l5 5L17 6M12 15l2 2 8-9"/>',
    alert: '<circle cx="12" cy="12" r="9"/><path d="M12 7v6m0 3v.1"/>',
    tray: '<path d="M3 15a9 9 0 1 1 18 0zM2 19h20M12 6V3"/>'
  };
  function icon(name) {
    return '<svg viewBox="0 0 24 24" aria-hidden="true">' + icons[name] + '</svg>';
  }
  $$('[data-icon]').forEach((el) => { el.outerHTML = icon(el.dataset.icon); });

  const stations = { bar: 'Bar', mutfak: 'Mutfak' };
  const columns = {
    bekliyor: ['Bekliyor', 'Hazırlığa başla', 'play', 'Bekleyen sipariş yok'],
    hazirlaniyor: ['Hazırlanıyor', 'Hazır', 'check', 'Hazırlanan ürün yok'],
    hazir: ['Hazır', 'Teslim edildi', 'done', 'Teslime hazır ürün yok']
  };
  const embedded = location.protocol === 'file:';
  let station = new URL(location.href).searchParams.get('alan') === 'mutfak' ? 'mutfak' : 'bar';
  let view = 'acik', practice = embedded, sample, tickets = [], previous, previousAlerts;
  let audio, sound = false, wake, stopWatching;
  let clearNotice;
  function notice(text) {
    clearTimeout(clearNotice);
    $('#notice').textContent = text;
    clearNotice = setTimeout(() => { $('#notice').textContent = ''; }, 3400);
  }

  function ring(cancelled) {
    if (!sound || audio?.state !== 'running') return;
    const notes = cancelled ? [880, 585, 390] : [660, 990];
    notes.forEach((hz, i) => {
      const wave = audio.createOscillator(), volume = audio.createGain();
      const t = audio.currentTime + i * .19;
      wave.frequency.value = hz;
      volume.gain.setValueAtTime(.001, t);
      volume.gain.exponentialRampToValueAtTime(.19, t + .02);
      volume.gain.exponentialRampToValueAtTime(.001, t + .26);
      wave.connect(volume).connect(audio.destination);
      wave.start(t);
      wave.stop(t + .27);
    });
  }
  $('#sound').onclick = async () => {
    try {
      if (!sound) {
        audio ||= new (window.AudioContext || window.webkitAudioContext)();
        await audio.resume();
        if (audio.state !== 'running') throw Error();
      }
      sound = !sound;
      const btn = $('#sound');
      btn.innerHTML = icon(sound ? 'sound' : 'mute');
      btn.title = sound ? 'Bildirim sesini kapat' : 'Bildirim sesini aç';
      btn.setAttribute('aria-label', btn.title);
      btn.setAttribute('aria-pressed', String(sound));
      if (sound) ring(false);
      notice(sound ? 'Yeni sipariş ve iptal sesleri açık' : 'Bildirim sesleri kapalı');
    } catch { notice('Tarayıcı sesli bildirimi açamadı.'); }
  };
  $('#full').hidden = !document.fullscreenEnabled;
  $('#full').onclick = async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch { notice('Tam ekran açılamadı.'); }
  };
  document.addEventListener('fullscreenchange', () => {
    const full = $('#full');
    full.innerHTML = icon(document.fullscreenElement ? 'exit' : 'full');
    full.title = document.fullscreenElement ? 'Tam ekrandan çık' : 'Tam ekran';
    full.setAttribute('aria-label', full.title);
  });
  async function keepScreenOn() {
    if (!navigator.wakeLock || document.hidden || (wake && !wake.released)) return;
    try { wake = await navigator.wakeLock.request('screen'); } catch {}
  }
  document.addEventListener('visibilitychange', keepScreenOn);
  document.addEventListener('pointerdown', keepScreenOn, {once: true});
  keepScreenOn();

  const date = new Intl.DateTimeFormat('tr-TR', {day: 'numeric', month: 'short', timeZone: 'Europe/Istanbul'});
  function timestamp(t) {
    return t ? date.format(t) + ' · ' + TU.saat(t) : 'Eski kayıt';
  }
  function timeUpdate() {
    const now = Date.now();
    $('#clock').textContent = TU.saat(now);
    $$('[data-time]').forEach((el) => {
      const minutes = Math.max(0, Math.floor((now - Number(el.dataset.time)) / 60000));
      el.querySelector('span').textContent = !minutes ? 'Şimdi' :
        minutes < 60 ? minutes + ' dk' : Math.floor(minutes / 60) + ' sa ' + minutes % 60 + ' dk';
      el.classList.toggle('late', minutes >= 10);
    });
  }
  function label(job, table = job.masa) {
    if (job.tur === 'masa') return 'Masa ' + table;
    return job.no ? 'Kiosk · No ' + job.no : 'Web · #' + String(job.kaynakId).slice(-8).toUpperCase();
  }
  function source(job) {
    if (job.tur !== 'masa') return job.kanal;
    return job.kanal === 'QR' ? 'QR menü' : 'Personel';
  }
  function items(lines) {
    return lines.map((line) => line.q + ' × ' + line.n).join('  ·  ');
  }
  function ticketHtml(job) {
    const col = columns[job.durum];
    const since = job.t_bekliyor || job.t;
    return '<article class="ticket"><div class="card-head"><div><h3>' + esc(label(job)) + '</h3><p>' +
      esc(source(job)) + ' · ' + TU.saat(since) + (job.masaKapanis ? ' · Adisyon kapandı' : '') +
      '</p></div><div class="when" title="Onaydan beri geçen süre" data-time="' + esc(since) + '">' +
      icon('clock') + '<span></span></div></div><ul>' +
      job.kalemler.map((line) => '<li class="product' + (line.iptal ? ' cancelled' : '') + '"><b>' +
        esc(line.q) + '</b><span>' + (line.iptal ? '<s>' + esc(line.n) + '</s> <small>İptal</small>' : esc(line.n)) +
        '</span></li>').join('') + '</ul><button class="next" data-job="' + esc(job.id) + '">' + icon(col[2]) + col[1] + '</button></article>';
  }
  function warning({job, event}) {
    return '<article class="alert">' + icon('alert') + '<div><h3>' + esc(label(job, event.masa)) +
      ' · Ürün iptali</h3><p>' + esc(items(event.lines)) + ' · ' + TU.saat(event.t) +
      '</p></div><button data-ack="' + esc(event.id) + '" data-for="' + esc(job.id) + '">Gördüm</button></article>';
  }
  function historyRow(job, event) {
    const time = event ? event.t : job.t_teslim;
    const lines = event ? event.lines : job.kalemler.filter((line) => !line.iptal);
    const status = !event ? 'Teslim edildi' : event.legacy ? 'Eski iptal' :
      event.seenAt ? 'Görüldü · ' + TU.saat(event.seenAt) : 'Onay bekliyor';
    return '<article class="log-row"><div><h3>' + esc(label(job, event?.masa)) + '</h3><small>' +
      esc(source(job)) + ' · ' + timestamp(time) + '</small></div><p>' + esc(items(lines)) +
      '</p><span class="state' + (event ? ' negative' : '') + '">' + status + '</span></article>';
  }
  function listFor(area) {
    return tickets.filter((job) => job.istasyon === area && Array.isArray(job.kalemler));
  }
  function events(jobs) {
    return jobs.flatMap((job) => H.cancellations(job).map((event) => ({job, event})))
      .sort((a, b) => b.event.t - a.event.t);
  }
  function empty(text) {
    return '<div class="empty">' + icon('tray') + text + '</div>';
  }
  function render() {
    const group = listFor(station);
    const queue = group.filter(H.active).sort((a, b) => a.t_bekliyor - b.t_bekliyor);
    const completed = group.filter((job) => job.durum === 'teslim').sort((a, b) => b.t_teslim - a.t_teslim);
    const cancelled = events(group);
    const unread = cancelled.filter(({event}) => !event.seenAt);
    const counts = {acik: queue.length, iptal: cancelled.length, teslim: completed.length};
    const name = stations[station] + ' · T.A.C.H. Garden';
    document.title = (unread.length ? 'İptal (' + unread.length + ') · ' : '') + name;
    $('h1').textContent = name;
    $$('[data-station]').forEach((btn) => {
      const selected = station === btn.dataset.station;
      btn.setAttribute('aria-pressed', String(selected));
      const hasUnread = !selected && events(listFor(btn.dataset.station)).some(({event}) => !event.seenAt);
      btn.querySelector('span').hidden = !hasUnread;
      btn.setAttribute('aria-label', stations[btn.dataset.station] + (hasUnread ? ' · Yeni iptal' : ''));
    });
    $$('[data-view]').forEach((btn) => {
      btn.setAttribute('aria-pressed', String(view === btn.dataset.view));
      btn.querySelector('b').textContent = counts[btn.dataset.view];
      btn.classList.toggle('unread', btn.dataset.view === 'iptal' && !!unread.length);
    });
    $('#mode').textContent = practice ? 'Prova' : 'Yerel demo';
    $('#practice').hidden = embedded;
    $('#practice').textContent = practice ? 'Provadan çık' : 'Örneklerle dene';
    $('.practice-tools').hidden = !practice;
    $('#cancel-sample').disabled = !queue.length;
    $('#scope').textContent = practice ? 'Bu provada örnek veriler kullanılır.' :
      'Bu ekran yalnızca aynı tarayıcı profilindeki siparişleri gösterir.';
    const focus = document.activeElement.dataset;
    const panel = $('#alerts');
    panel.innerHTML = unread.map(warning).join('');
    const content = $('#content');
    if (view === 'acik') {
      content.innerHTML = '<div class="board">' + Object.entries(columns).map(([key, col]) => {
        const jobs = queue.filter((job) => job.durum === key);
        return '<section class="lane" data-lane="' + key + '"><h2>' + col[0] + '<b>' + jobs.length +
          '</b></h2>' + (jobs.length ? jobs.map(ticketHtml).join('') : empty(col[3])) + '</section>';
      }).join('') + '</div>';
    } else if (view === 'iptal') {
      content.innerHTML = cancelled.map(({job, event}) => historyRow(job, event)).join('') || empty('İptal kaydı yok');
    } else {
      content.innerHTML = completed.map((job) => historyRow(job)).join('') || empty('Teslim kaydı yok');
    }
    const byId = new Map(queue.map((job) => [job.id, job]));
    $$('[data-job]').forEach((btn) => {
      const job = byId.get(btn.dataset.job);
      const signature = H.signature(job);
      btn.onclick = () => save(btn, (tx) => H.advance(tx, job.id, job.durum, Date.now(), signature));
    });
    $$('[data-ack]').forEach((btn) => {
      btn.onclick = () => save(btn, (tx) => H.acknowledge(tx, btn.dataset.for, btn.dataset.ack));
    });
    if (focus.job || focus.ack) {
      const target = $$('[data-job],[data-ack]').find((button) => (focus.job && button.dataset.job === focus.job) ||
        (focus.ack && button.dataset.ack === focus.ack));
      (target || $('[data-ack]') || $('[data-view][aria-pressed=true]')).focus({preventScroll:true});
    }
    timeUpdate();
    const newAlert = unread.find(({event}) => !previousAlerts?.has(event.id));
    if (newAlert) {
      panel.scrollTop = 0;
      $('#reader-alert').textContent = label(newAlert.job, newAlert.event.masa) + ' iptal · ' + items(newAlert.event.lines);
      ring(true);
    } else if (previous && queue.some((job) => !previous.has(job.id))) {
      ring(false);
      notice(stations[station] + ' · Yeni sipariş');
    }
    if (!unread.length) $('#reader-alert').textContent = '';
    previousAlerts = new Set(unread.map(({event}) => event.id));
    previous = new Set(queue.map((job) => job.id));
  }

  async function save(btn, operation) {
    if (btn.disabled || !btn.isConnected) return;
    btn.disabled = true;
    try {
      if (practice) {
        operation(sample.tx);
        tickets = sample.tx.all('hazirlik');
        render();
      } else {
        await TDB.batch(operation);
      }
    } catch (err) {
      notice(err.message || 'İşlem tamamlanamadı. Tekrar deneyin.');
    } finally {
      if (btn.isConnected) btn.disabled = false;
    }
  }

  // Prova fişleri, diğer sayfaların kayıtlarına dokunmadan aynı iş kurallarını kullanır.
  function examples() {
    const records = new Map();
    let counter = 0;
    const tx = {
      get: (_, id) => structuredClone(records.get(id)),
      set: (_, id, job) => records.set(id, structuredClone({...job, id})),
      all: () => structuredClone([...records.values()])
    };
    const drinks = [['Çay','Türk Kahvesi'], ['Frappe'], ['Cappuccino','Su'], ['Latte'], ['Kupa Çay','Americano']];
    const meals = [['Karışık Tost','Patates Kızartması'], ['Hamburger Menü'], ['Menemen','Kalem Böreği'], ['Tavuk Burger'], ['Waffle']];
    function add(area, table, index, minutes = 0, steps = 0) {
      const id = 'prova-' + ++counter;
      const lines = (area === 'bar' ? drinks : meals)[index].map((n, i) => ({
        k: id + '-' + i, id: i, n, q: i === 0 && index % 2 === 0 ? 2 : 1
      }));
      const time = Date.now() - minutes * 60000;
      H.enqueue(tx, {cats:[{istasyon: area, items: lines}]}, {tur:'masa', masa:String(table), kaynakId:id,
        kanal:index % 2 ? 'Personel' : 'QR', t:time}, lines, time);
      const key = 'masa/' + id + '/' + area;
      for (let i = 0; i < steps; i++) H.advance(tx, key, records.get(key).durum, time + (i + 1) * 60000);
    }
    for (const area of Object.keys(stations)) {
      add(area, 7, 0, 3);
      add(area, 3, 1, 1);
      add(area, 12, 2, 6, 1);
      add(area, 5, 3, 8, 2);
      add(area, 9, 4, 15, 3);
    }
    return {tx, add: () => add(station, counter + 5, counter % 5)};
  }
  function refreshSamples() {
    sample = examples();
    tickets = sample.tx.all();
    view = 'acik';
    previous = previousAlerts = null;
    render();
  }
  $('#add-sample').onclick = () => {
    sample.add();
    view = 'acik';
    tickets = sample.tx.all();
    render();
  };
  $('#cancel-sample').onclick = () => {
    const job = listFor(station).find(H.active);
    if (!job) return;
    const line = job.kalemler.find((item) => !item.iptal);
    if (!line) return;
    H.cancelLine(sample.tx, job.masa, line.k);
    tickets = sample.tx.all();
    render();
  };
  $('#reset-sample').onclick = refreshSamples;
  $$('[data-view]').forEach((btn) => {
    btn.onclick = () => {
      view = btn.dataset.view;
      render();
      window.scrollTo(0, 0);
    };
  });
  $$('[data-station]').forEach((btn) => {
    btn.onclick = () => {
      if (station === btn.dataset.station) return;
      station = btn.dataset.station;
      if (!embedded) {
        const url = new URL(location.href);
        url.searchParams.set('alan', station);
        history.replaceState(null, '', url);
      }
      view = 'acik';
      previous = previousAlerts = null;
      render();
      window.scrollTo(0, 0);
    };
  });
  async function connect() {
    stopWatching?.();
    previous = previousAlerts = null;
    $('#problem').hidden = true;
    if (practice) { refreshSamples(); return; }
    sample = null;
    tickets = [];
    $('#content').innerHTML = '<p class="loading">Siparişler yükleniyor…</p>';
    $('#alerts').replaceChildren();
    $('.practice-tools').hidden = true;
    try {
      await TDB.all('hazirlik');
      if (practice) return;
      stopWatching = TDB.watch('hazirlik', (rows) => {
        tickets = rows;
        render();
      });
    } catch {
      if (practice) return;
      tickets = [];
      render();
      $('#problem').hidden = false;
    }
  }
  $('#retry').onclick = connect;
  $('#practice').onclick = () => {
    practice = !practice;
    view = 'acik';
    connect();
  };
  setInterval(timeUpdate, 10000);
  connect();
})();
