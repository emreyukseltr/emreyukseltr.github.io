(function () {
  'use strict';

  const roles = { garson: 'Garson', yonetim: 'Yönetim' };
  const escape = TU.esc;
  const role = document.body.dataset.personel;
  const key = 'tach-demo-ekip:' + role;
  let active = null;

  function loginOptions() {
    const label = document.createElement('label');
    label.className = 'f';
    label.hidden = true;
    label.innerHTML = '<span>Deneme profili</span><select id="crew-select"></select>';
    document.querySelector('#lf button').before(label);
    const select = label.querySelector('select');
    TDB.watch('ekip', (records) => {
      const choices = records.filter((user) => user.rol === role && user.aktif);
      const previous = select.value;
      label.hidden = !choices.length;
      select.innerHTML = '<option value="">Genel ' + roles[role] + ' demosu</option>' + choices.map((user) =>
        '<option value="' + escape(user.id) + '">' + escape(user.ad) + '</option>').join('');
      if (choices.some((user) => user.id === previous)) select.value = previous;
      if (!active) return;
      const current = choices.find((user) => user.id === active.id);
      if (!current) {
        document.querySelector('#out').click();
        return;
      }
      active = current;
      document.querySelector('#who').textContent = roles[role] + ' · ' + current.ad;
    });
  }

  async function selectProfile(resume) {
    let id = document.querySelector('#crew-select').value;
    if (resume) {
      try { id = sessionStorage.getItem(key); } catch {}
    }
    active = null;
    if (id) {
      const user = await TDB.get('ekip', id);
      if (!user?.aktif || user.rol !== role) return false;
      active = { ...user, id };
    }
    try {
      if (id) sessionStorage.setItem(key, id);
      else sessionStorage.removeItem(key);
    } catch {}
    return true;
  }

  function editor(root, act, toast) {
    root.innerHTML = '<h3>Deneme personeli</h3><p class="mut">Örnek takma ad kullanın. Etkin profiller ilgili panelin girişinde seçilir. Bu seçim parola veya erişim koruması sağlamaz.</p>' +
      '<form id="crew-form"><div class="two"><label class="f"><span>Takma ad</span><input name="ad" maxlength="32" required></label>' +
      '<label class="f"><span>Panel</span><select name="rol"><option value="garson">Garson</option><option value="yonetim">Yönetim</option></select></label></div>' +
      '<label class="chk"><input type="checkbox" name="aktif" checked>Etkin</label>' +
      '<div class="actions"><button class="btn s" type="submit">Profil ekle</button><button type="button" class="btn o s" hidden>Vazgeç</button></div></form>' +
      '<div class="crew-list"></div>';
    const form = root.querySelector('form'), list = root.querySelector('.crew-list');
    const submit = form.querySelector('[type=submit]'), cancel = form.querySelector('[type=button]');
    let editing = null;
    function reset() {
      editing = null;
      form.reset();
      submit.textContent = 'Profil ekle';
      cancel.hidden = true;
    }
    cancel.onclick = reset;
    async function refresh() {
      const records = await TDB.all('ekip');
      list.innerHTML = records.map((user, i) => '<div class="crew-row"><span><b>' + escape(user.ad) + '</b> · ' +
        escape(roles[user.rol]) + (user.aktif ? '' : ' · Pasif') + '</span><button class="btn o s" data-edit="' + i +
        '">Düzenle</button><button class="btn r s" data-remove="' + i + '">Sil</button></div>').join('');
      list.onclick = (e) => {
        const button = e.target.closest('button');
        if (!button) return;
        const user = records[button.dataset.edit ?? button.dataset.remove];
        if (button.hasAttribute('data-edit')) {
          editing = user;
          form.ad.value = user.ad;
          form.rol.value = user.rol;
          form.aktif.checked = user.aktif;
          submit.textContent = 'Profili güncelle';
          cancel.hidden = false;
          form.ad.focus();
        } else if (confirm(user.ad + ' profili silinsin mi? Önceki işlem kayıtları korunur.')) {
          act(button, () => save(user, null), done);
        }
      };
    }
    function save(previous, data) {
      return TDB.batch((tx) => {
        if (previous && tx.get('ekip', previous.id)?.rev !== previous.rev) {
          throw Error('Profil değişti. Ayarları yeniden açın.');
        }
        if (!data) return tx.del('ekip', previous.id);
        if (!data.ad) throw Error('Takma ad girin.');
        if (tx.all('ekip').some((user) => user.id !== previous?.id &&
            TachCustomer.searchText(user.ad) === TachCustomer.searchText(data.ad))) throw Error('Bu takma ad kullanımda.');
        tx.set('ekip', previous?.id || TDB.uid(), { ...data, rev: TDB.uid() });
      });
    }
    function done() {
      reset();
      refresh();
      toast('Deneme personeli güncellendi');
    }
    form.onsubmit = (e) => {
      e.preventDefault();
      const data = { ad: form.ad.value.trim(), rol: form.rol.value, aktif: form.aktif.checked };
      act(submit, () => save(editing, data), done);
    };
    refresh().catch(() => toast('Personel listesi açılamadı.'));
  }

  window.TachTeam = { loginOptions, selectProfile, editor, name: () => active?.ad || '' };
})();
