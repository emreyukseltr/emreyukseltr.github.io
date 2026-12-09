/* TACH Garden ortak veri katmanı.
   Şimdilik DEMO modu: veriler bu tarayıcıda (localStorage) tutulur, aynı tarayıcıdaki sekmeler anında eşitlenir.
   Firebase kurulunca yalnızca aşağıdaki "local" uygulamanın yerine Firestore uygulaması gelir; sayfalar aynı
   TDB.get / set / update / add / del / all / watch / watchDoc çağrılarını kullanmaya devam eder.
   Koleksiyonlar: menu/main · ayar/main · olay (çağrı + masa siparişi) · masa/<no> (adisyon) · web (web siparişi) · gecmis · img */
(function(){
  var P='tachdb:',subs={},bc=null;
  try{bc=new BroadcastChannel('tachdb')}catch(e){}
  function read(col){try{return JSON.parse(localStorage.getItem(P+col)||'{}')}catch(e){return {}}}
  function write(col,o){try{localStorage.setItem(P+col,JSON.stringify(o))}catch(e){alert('Tarayıcı hafızası doldu. Fotoğrafları daha küçük yükleyin.');throw e}fire(col);if(bc)try{bc.postMessage(col)}catch(e){}}
  function fire(col){(subs[col]||[]).slice().forEach(function(f){try{f()}catch(e){console.error(e)}})}
  addEventListener('storage',function(e){if(e.key&&e.key.indexOf(P)===0)fire(e.key.slice(P.length))});
  if(bc)bc.onmessage=function(e){fire(e.data)};
  function clone(x){return x==null?null:JSON.parse(JSON.stringify(x))}
  function uid(){return Date.now().toString(36)+Math.random().toString(36).slice(2,7)}
  function list(col){var o=read(col);return Object.keys(o).map(function(k){var d=clone(o[k]);d.id=k;return d})}
  function on(col,f){(subs[col]=subs[col]||[]).push(f);return function(){subs[col]=(subs[col]||[]).filter(function(x){return x!==f})}}
  var R=function(v){return Promise.resolve(v)};
  window.TDB={
    mode:'demo',uid:uid,
    get:function(col,id){var o=read(col);return R(o[id]?clone(o[id]):null)},
    getSync:function(col,id){var o=read(col);return o[id]?clone(o[id]):null},
    all:function(col){return R(list(col))},
    set:function(col,id,d){var o=read(col);d=clone(d);delete d.id;o[id]=d;write(col,o);return R(id)},
    update:function(col,id,p){var o=read(col),d=o[id]||{};for(var k in p)d[k]=clone(p[k]);delete d.id;o[id]=d;write(col,o);return R(id)},
    /* oku-değiştir-yaz: Firestore'da transaction olacak */
    tx:function(col,id,fn){var o=read(col),d=fn(o[id]?clone(o[id]):null);if(d===undefined)return R(null);if(d===null)delete o[id];else{delete d.id;o[id]=d}write(col,o);return R(d)},
    add:function(col,d){var id=uid();return this.set(col,id,d).then(function(){return id})},
    del:function(col,id){var o=read(col);delete o[id];write(col,o);return R()},
    watch:function(col,cb){var f=function(){cb(list(col))};f();return on(col,f)},
    watchDoc:function(col,id,cb){var f=function(){var o=read(col);cb(o[id]?clone(o[id]):null)};f();return on(col,f)},
    reset:function(){Object.keys(localStorage).forEach(function(k){if(k.indexOf(P)===0)localStorage.removeItem(k)});Object.keys(subs).forEach(fire)}
  };

  /* ortak yardımcılar */
  var T=window.TU={
    esc:function(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})},
    num:function(p){var n=+String(p==null?'':p).replace(/\./g,'').replace(',','.');return isFinite(n)?n:0},
    tl:function(n){return (Math.round(n*100)/100).toLocaleString('tr-TR')+' ₺'},
    /* menü: veritabanında varsa o, yoksa varsayılan */
    menu:function(){return TDB.get('menu','main').then(function(m){return m&&m.cats?m:clone(window.TACH_MENU)})},
    ayar:function(){return TDB.get('ayar','main').then(function(a){return T.ayarVars(a)})},
    ayarVars:function(a){a=a||{};if(!a.masa)a.masa=40;if(a.wifi==null)a.wifi='tach2026';if(a.web==null)a.web=true;return a},
    /* "db:<id>" ile saklanan yüklenmiş fotoğraflar */
    img:function(src){if(src&&src.indexOf('db:')===0){var d=TDB.getSync('img',src.slice(3));return d?d.u:''}if(src&&src.indexOf('onizleme/')===0)return '/'+src;return src||''},
    /* fotoğrafı küçült: en uzun kenar 640px, webp (yoksa jpeg) */
    shrink:function(file,max){max=max||640;return new Promise(function(ok,no){var r=new FileReader();r.onerror=no;r.onload=function(){var im=new Image();im.onerror=no;im.onload=function(){var s=Math.min(1,max/Math.max(im.width,im.height)),c=document.createElement('canvas');c.width=Math.round(im.width*s);c.height=Math.round(im.height*s);c.getContext('2d').drawImage(im,0,0,c.width,c.height);var u=c.toDataURL('image/webp',.72);if(u.indexOf('data:image/webp')!==0)u=c.toDataURL('image/jpeg',.75);ok(u)};im.src=r.result};r.readAsDataURL(file)})},
    live:function(o){return !!(o&&o.aktif!==false&&(o.baslik||o.metin)&&(!o.bitis||new Date()<=new Date(o.bitis+'T23:59:59')))},
    saat:function(t){var d=new Date(t);return ('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2)},
    once:function(t){var s=Math.round((Date.now()-t)/1000);if(s<60)return 'şimdi';if(s<3600)return Math.floor(s/60)+' dk önce';return T.saat(t)}
  };
})();
