/* T.A.C.H. yerel demo deposu. Veriler aynı site ve tarayıcı profili içinde paylaşılır. */
(function () {
  'use strict';

  const databaseName = 'tach-local';
  const objectStore = 'state';
  const snapshotKey = 'main';
  const legacyPrefix = 'tachdb:';
  const changeKey = 'tach-local:change';
  const watchers = new Map();
  let snapshot = null;
  let connection;
  let channel;

  function emptySnapshot() {
    return { revision: 0, collections: {}, changes: {} };
  }

  function dictionary(value) {
    return Object.assign(Object.create(null), value);
  }

  function documentData(value) {
    return !!value && typeof value === 'object' && !Array.isArray(value);
  }

  function migrateLegacy() {
    const initial = emptySnapshot();
    initial.collections = dictionary();
    let storage;
    try {
      storage = window.localStorage;
      for (const key of Object.keys(storage)) {
        if (!key.startsWith(legacyPrefix)) continue;
        try {
          const entries = JSON.parse(storage.getItem(key));
          if (!documentData(entries)) continue;
          const collection = dictionary();
          for (const [id, doc] of Object.entries(entries)) {
            if (documentData(doc)) collection[id] = doc;
          }
          initial.collections[key.slice(legacyPrefix.length)] = collection;
        } catch {
          // Önceki sürümün geçerli koleksiyonları ayrı ayrı taşınır.
        }
      }
    } catch {
      // Depolama izni yeni IndexedDB bağlantısından bağımsız olabilir.
    }
    return initial;
  }

  function database() {
    if (!connection) {
      connection = new Promise((resolve, reject) => {
        const request = indexedDB.open(databaseName, 1);
        request.onupgradeneeded = () => {
          request.result.createObjectStore(objectStore).put(migrateLegacy(), snapshotKey);
        };
        request.onerror = () => reject(request.error);
        request.onsuccess = () => {
          const db = request.result;
          db.onversionchange = () => {
            db.close();
            connection = undefined;
          };
          resolve(db);
        };
      }).catch((error) => {
        connection = undefined;
        throw error;
      });
    }
    return connection;
  }

  function copy(value) {
    return value == null ? null : structuredClone(value);
  }

  function records(state, name) {
    return Object.hasOwn(state.collections, name) ? state.collections[name] : {};
  }

  function getRecord(state, name, id) {
    const docs = records(state, name);
    return Object.hasOwn(docs, id) ? copy(docs[id]) : null;
  }

  function listRecords(state, name) {
    return Object.entries(records(state, name)).map(([id, data]) => ({ ...copy(data), id }));
  }

  function collectionRevision(state, name) {
    return Object.hasOwn(state.changes, name) ? state.changes[name] : 0;
  }

  function deliver(state, name, subscription) {
    const revision = collectionRevision(state, name);
    if (subscription.revision === revision) return;
    subscription.revision = revision;
    try {
      subscription.callback(subscription.list ? listRecords(state, name) : getRecord(state, name, subscription.id));
    } catch (error) {
      console.error('T.A.C.H. güncellemesi gösterilemedi.', error);
    }
  }

  function acceptSnapshot(next) {
    if (snapshot && next.revision <= snapshot.revision) return snapshot;
    snapshot = next;
    for (const [name, subscriptions] of watchers) {
      for (const subscription of Array.from(subscriptions)) {
        if (subscriptions.has(subscription)) deliver(next, name, subscription);
      }
    }
    return snapshot;
  }

  async function refresh() {
    const db = await database();
    const next = await new Promise((resolve, reject) => {
      const tx = db.transaction(objectStore, 'readonly');
      const request = tx.objectStore(objectStore).get(snapshotKey);
      tx.oncomplete = () => resolve(request.result || emptySnapshot());
      tx.onabort = () => reject(tx.error);
    });
    return acceptSnapshot(next);
  }

  function refreshWatched() {
    if (watchers.size) refresh().catch((error) => console.error('T.A.C.H. verileri okunamadı.', error));
  }

  try {
    channel = new BroadcastChannel(databaseName);
    channel.onmessage = refreshWatched;
  } catch {
    channel = null;
  }

  addEventListener('storage', (event) => {
    if (event.key === changeKey) refreshWatched();
  });
  addEventListener('focus', refreshWatched);
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) refreshWatched();
  });

  function broadcast(revision) {
    if (channel) {
      try {
        channel.postMessage(revision);
        return;
      } catch {
        // Depolama sinyali BroadcastChannel kullanılamadığında devreye girer.
      }
    }
    try { window.localStorage.setItem(changeKey, String(revision)); } catch {}
  }

  function uid() {
    if (crypto.randomUUID) return crypto.randomUUID();
    return Array.from(crypto.getRandomValues(new Uint8Array(16)), (byte) => byte.toString(16).padStart(2, '0')).join('');
  }

  function transactionAPI(state, touched) {
    const get = (name, id) => getRecord(state, name, id);
    const all = (name) => listRecords(state, name);

    function writableRecords(name) {
      if (!touched.has(name)) {
        state.collections[name] = dictionary(records(state, name));
        touched.add(name);
      }
      return state.collections[name];
    }

    function set(name, id, value) {
      if (!documentData(value)) throw new TypeError('Geçerli bir kayıt gerekli.');
      const doc = copy(value);
      delete doc.id;
      writableRecords(name)[String(id)] = doc;
      return id;
    }

    function del(name, id) {
      if (Object.hasOwn(records(state, name), id)) delete writableRecords(name)[id];
    }

    function add(name, value) {
      return set(name, uid(), value);
    }

    return { get, all, set, del, add };
  }

  async function runWrite(operation, reset) {
    const db = await database();
    return new Promise((resolve, reject) => {
      const transaction = db.transaction(objectStore, 'readwrite');
      const store = transaction.objectStore(objectStore);
      const request = store.get(snapshotKey);
      let next;
      let result;
      let failure;
      let committed = false;

      request.onsuccess = () => {
        try {
          next = request.result || emptySnapshot();
          next.collections = dictionary(next.collections);
          next.changes = dictionary(next.changes);
          const touched = new Set();
          if (reset) {
            Object.keys(next.collections).forEach((name) => touched.add(name));
            next.collections = dictionary();
          } else {
            result = operation(transactionAPI(next, touched));
            if (result && typeof result.then === 'function') {
              Promise.resolve(result).catch(() => {});
              throw new TypeError('Toplu işlem eşzamanlı bir işlev gerektirir.');
            }
          }
          if (!touched.size && !reset) return;
          next.revision += 1;
          for (const name of touched) next.changes[name] = next.revision;
          store.put(next, snapshotKey);
          committed = true;
        } catch (error) {
          failure = error;
          transaction.abort();
        }
      };
      transaction.onabort = () => reject(failure || transaction.error || new Error('Yerel kayıt tamamlanamadı.'));
      transaction.oncomplete = () => {
        acceptSnapshot(next);
        if (committed) broadcast(next.revision);
        resolve(result);
      };
    });
  }

  function watch(name, id, callback, list) {
    if (!watchers.has(name)) watchers.set(name, new Set());
    const subscriptions = watchers.get(name);
    const subscription = { id, callback, list, revision: -1 };
    subscriptions.add(subscription);
    if (snapshot) deliver(snapshot, name, subscription);
    refreshWatched();
    return () => {
      subscriptions.delete(subscription);
      if (!subscriptions.size) watchers.delete(name);
    };
  }

  function batch(operation) {
    return runWrite(operation, false);
  }

  const TDB = window.TDB = {
    mode: 'demo',
    uid,
    batch,
    async get(name, id) { return getRecord(await refresh(), name, id); },
    getSync(name, id) { return snapshot ? getRecord(snapshot, name, id) : null; },
    async all(name) { return listRecords(await refresh(), name); },
    set(name, id, value) { return batch((tx) => tx.set(name, id, value)); },
    update(name, id, patch) {
      return batch((tx) => tx.set(name, id, { ...tx.get(name, id), ...patch }));
    },
    tx(name, id, operation) {
      return batch((tx) => {
        const next = operation(tx.get(name, id));
        if (next === undefined) return null;
        if (next === null) tx.del(name, id);
        else tx.set(name, id, next);
        return next;
      });
    },
    add(name, value) { return batch((tx) => tx.add(name, value)); },
    del(name, id) { return batch((tx) => tx.del(name, id)); },
    watch(name, callback) { return watch(name, null, callback, true); },
    watchDoc(name, id, callback) { return watch(name, id, callback, false); },
    async reset() {
      await runWrite(null, true);
      try {
        for (const key of Object.keys(window.localStorage)) {
          if (key.startsWith(legacyPrefix)) window.localStorage.removeItem(key);
        }
      } catch {}
    }
  };

  const htmlEntities = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
  const time = new Intl.DateTimeFormat('tr-TR', { timeZone: 'Europe/Istanbul', hour: '2-digit', minute: '2-digit' });
  const currency = new Intl.NumberFormat('tr-TR', { maximumFractionDigits: 2 });
  const dataImage = /^data:image\/(?:webp|jpeg|png|gif|avif);base64,[a-zA-Z0-9+/]+=*$/;

  const T = window.TU = {
    esc(value) {
      return String(value ?? '').replace(/[&<>"']/g, (char) => htmlEntities[char]);
    },
    num(value) {
      if (typeof value === 'number') return Number.isFinite(value) ? value : 0;
      const raw = String(value ?? '').trim();
      const decimal = /^[+-]?\d+(?:\.\d{1,2})?$/;
      const turkish = /^[+-]?(?:\d+|\d{1,3}(?:\.\d{3})+)(?:,\d{1,2})?$/;
      if (!decimal.test(raw) && !turkish.test(raw)) return 0;
      const parsed = Number(decimal.test(raw) ? raw : raw.replaceAll('.', '').replace(',', '.'));
      return Number.isFinite(parsed) ? parsed : 0;
    },
    tl(value) {
      return currency.format(Math.round(value * 100) / 100) + ' ₺';
    },
    menuVars(menu) {
      if (!Array.isArray(menu?.cats)) return copy(window.TACH_MENU);
      return typeof window.TACH_MENU_UPGRADE === 'function' ? window.TACH_MENU_UPGRADE(menu) : menu;
    },
    async menu() { return T.menuVars(await TDB.get('menu', 'main')); },
    async ayar() { return T.ayarVars(await TDB.get('ayar', 'main')); },
    ayarVars(settings) {
      const result = documentData(settings) ? { ...settings } : {};
      const tables = Number(result.masa);
      result.masa = Number.isSafeInteger(tables) && tables >= 1 && tables <= 200 ? tables : 40;
      if (typeof result.wifi !== 'string') result.wifi = '';
      if (result.web == null) result.web = true;
      return result;
    },
    img(source) {
      if (typeof source !== 'string' || !source) return '';
      if (source.startsWith('db:')) source = TDB.getSync('img', source.slice(3))?.u;
      if (typeof source !== 'string' || !source) return '';
      if (source.startsWith('data:')) return dataImage.test(source) ? source : '';
      const pathname = source.startsWith('onizleme/') ? '/' + source : source;
      try {
        const url = new URL(pathname, location.href);
        return ['http:', 'https:'].includes(url.protocol) ? url.href : '';
      } catch {
        return '';
      }
    },
    shrink(file, max = 640) {
      return new Promise((resolve, reject) => {
        const source = URL.createObjectURL(file);
        const photo = new Image();
        photo.onerror = () => {
          URL.revokeObjectURL(source);
          reject(new Error('Fotoğraf açılamadı.'));
        };
        photo.onload = () => {
          try {
            const scale = Math.min(1, max / Math.max(photo.naturalWidth, photo.naturalHeight));
            const canvas = document.createElement('canvas');
            canvas.width = Math.max(1, Math.round(photo.naturalWidth * scale));
            canvas.height = Math.max(1, Math.round(photo.naturalHeight * scale));
            canvas.getContext('2d').drawImage(photo, 0, 0, canvas.width, canvas.height);
            const webp = canvas.toDataURL('image/webp', 0.72);
            resolve(webp.startsWith('data:image/webp') ? webp : canvas.toDataURL('image/jpeg', 0.75));
          } catch (error) {
            reject(error);
          } finally {
            URL.revokeObjectURL(source);
          }
        };
        photo.src = source;
      });
    },
    live(offer) {
      return Boolean(offer && offer.aktif !== false && (offer.baslik || offer.metin) &&
        (!offer.bitis || Date.now() < Date.parse(offer.bitis + 'T23:59:59.999+03:00')));
    },
    saat(timestamp) {
      return Number.isFinite(new Date(timestamp).getTime()) ? time.format(new Date(timestamp)) : '';
    },
    once(timestamp) {
      const elapsed = Math.round((Date.now() - timestamp) / 1000);
      if (elapsed < 60) return 'şimdi';
      if (elapsed < 3600) return Math.floor(elapsed / 60) + ' dk önce';
      return T.saat(timestamp);
    }
  };
})();
