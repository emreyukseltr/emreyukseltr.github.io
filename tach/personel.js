(function(){
  var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
  var T=TU,esc=T.esc,num=T.num,tl=T.tl;
  var H=TachPrep,HS=[];
  var role=document.body.dataset.personel,sessionKey='tach-demo-personel:'+role;
  var ROLE=null,VIEW='canli',MN=null,AY=T.ayarVars(null),OL=[],MS={},WB=[],menuVersion='';
  var IC={
    canli:'<path d="M12 22a2 2 0 0 0 2-2h-4a2 2 0 0 0 2 2zM18 16V11a6 6 0 0 0-12 0v5l-2 2h16z"/>',
    masa:'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
    web:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    hazirlik:'<path d="M4 16h16M5 16a7 7 0 0 1 14 0M12 9V7M3 19h18"/>',
    menu:'<path d="M4 6h16M4 12h16M4 18h10"/>',
    kampanya:'<path d="M3 11v2a1 1 0 0 0 1 1h3l5 4V6L7 10H4a1 1 0 0 0-1 1zM16 8a5 5 0 0 1 0 8M19 5a9 9 0 0 1 0 14"/>',
    gun:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    ayar:'<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    up:'<path d="m6 15 6-6 6 6"/>',down:'<path d="m6 9 6 6 6-6"/>',eye:'<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    eyeoff:'<path d="M3 3l18 18M10.6 5.1A10 10 0 0 1 12 5c6.5 0 10 7 10 7a17 17 0 0 1-3.2 4.2M6.6 6.6A17 17 0 0 0 2 12s3.5 7 10 7a10 10 0 0 0 4.4-1"/>',
    star:'<path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L12 17.3 6.4 20.2l1.1-6.2L3 9.6l6.2-.9z"/>',edit:'<path d="M4 20h4L19 9l-4-4L4 16zM14 6l4 4"/>',more:'<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>',trash:'<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',out:'<path d="M15 4h4v16h-4M10 16l4-4-4-4M14 12H4"/>'};
  function ic(k){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+IC[k]+'</svg>'}
  var PAGES=[['canli','Canlı'],['masa','Masalar'],['web','Web sipariş'],['hazirlik','Hazırlık'],['menu','Menü','y'],['kampanya','Kampanya','y'],['gun','Gün sonu','y'],['ayar','Ayarlar','y']];
  function toast(t){var x=$('#toast');x.textContent=t;x.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(function(){x.classList.remove('on')},2300)}
  async function act(button,operation,onSuccess){
    if(!ROLE||button.disabled)return;
    button.disabled=true;
    try{
      var result=await operation();
      if(onSuccess)onSuccess(result);
    }catch(error){
      toast(error.message||'İşlem kaydedilemedi. Tekrar deneyin.');
    }finally{
      if(button.isConnected)button.disabled=false;
    }
  }

  /* ---------- ses ---------- */
  var AC=null;
  function sb(){$('#snd').classList.toggle('on',!AC||AC.state!=='running')}
  function audio(){try{if(!AC)AC=new (window.AudioContext||window.webkitAudioContext)();if(AC.state==='suspended')AC.resume().then(sb,sb)}catch(e){}sb();return AC}
  function tone(f,at,d,type,vol){var a=AC,o=a.createOscillator(),g=a.createGain();o.type=type||'sine';o.frequency.value=f;g.gain.setValueAtTime(0,a.currentTime+at);g.gain.linearRampToValueAtTime(vol||.35,a.currentTime+at+.02);g.gain.exponentialRampToValueAtTime(.001,a.currentTime+at+d);o.connect(g).connect(a.destination);o.start(a.currentTime+at);o.stop(a.currentTime+at+d+.05)}
  var SES={
    cagri:function(){tone(988,0,.5);tone(740,.38,.8)},                                  /* ding-dong */
    siparis:function(){tone(660,0,.25,'triangle');tone(880,.16,.25,'triangle');tone(1175,.32,.5,'triangle')}, /* yükselen üçlü */
    web:function(){[523,659,784,1047,784,1047].forEach(function(f,i){tone(f,i*.13,.3,'square',.12)})}   /* farklı, hızlı melodi */
  };
  function play(k){if(!AC||AC.state!=='running')return;try{SES[k]()}catch(e){}}
  addEventListener('pointerdown',function(){if(ROLE)audio()},{passive:true});
  addEventListener('keydown',function(){if(ROLE)audio()});

  /* ---------- giriş ---------- */
  TachTeam.loginOptions();
  $('#lf').onsubmit=function(e){
    e.preventDefault();
    if(TDB.mode!=='demo'||(role!=='garson'&&role!=='yonetim'))return;
    enter(role);
  };
  $('#out').onclick=function(){
    try{sessionStorage.removeItem(sessionKey)}catch(e){}
    location.reload();
  };
  $('#sndT').onclick=function(){audio();play('cagri');setTimeout(function(){play('siparis')},1500);setTimeout(function(){play('web')},3000);toast('Çağrı · masa siparişi · web siparişi sesleri')};

  var screenButton=$('#fullScreen');
  function updateScreenButton(){
    screenButton.hidden=!document.fullscreenEnabled;
    screenButton.textContent=document.fullscreenElement?'Tam ekrandan çık':'Tam ekran';
    var mobileButton=$('[data-go="ekran"]');
    if(mobileButton)mobileButton.textContent=screenButton.textContent;
  }
  updateScreenButton();
  document.addEventListener('fullscreenchange',updateScreenButton);
  screenButton.onclick=async function(){
    try{
      if(document.fullscreenElement)await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    }catch(e){toast('Tarayıcı tam ekran geçişine izin vermedi.')}
  };
  var wake=null;
  function keepAwake(){try{if(ROLE&&navigator.wakeLock&&(!wake||wake.released)&&document.visibilityState==='visible')navigator.wakeLock.request('screen').then(function(w){wake=w},function(){})}catch(e){}}
  document.addEventListener('visibilitychange',keepAwake);

  async function enter(r,resume){
    var button=$('#lf button[type="submit"]'),error=$('#login-error');
    if(ROLE||button.disabled)return;
    button.disabled=true;
    error.hidden=true;
    try{
      var m=await TDB.get('menu','main');
      if(!await TachTeam.selectProfile(resume)){
        try{sessionStorage.removeItem(sessionKey)}catch(_){}
        error.textContent='Deneme profili artık etkin değil. Yeniden seçim yapın.';
        error.hidden=false;button.disabled=false;return;
      }
      menuVersion=version(m);
      MN=T.menuVars(m);
    }catch(e){
      error.textContent='Yerel veriler açılamadı. Tarayıcı depolama izinlerini kontrol edip tekrar deneyin.';
      error.hidden=false;
      button.disabled=false;
      return;
    }
    try{sessionStorage.setItem(sessionKey,'1')}catch(e){}
    ROLE=r;
    $('#login').hidden=true;
    $('#app').hidden=false;
    $('#who').textContent=(r==='yonetim'?'Yönetim':'Garson')+(TachTeam.name()?' · '+TachTeam.name():'');
    audio();
    keepAwake();
    var pg=PAGES.filter(function(p){return !p[2]||ROLE==='yonetim'});
    $('#nav').innerHTML=pg.map(function(p,i){return '<button data-v="'+p[0]+'"'+(i>=4?' class="mx"':'')+'>'+ic(p[0])+'<span>'+p[1]+'</span><span class="bd" id="bd-'+p[0]+'" hidden></span></button>'}).join('')+'<button data-v="daha" class="more">'+ic('more')+'<span>Daha</span></button>';
    $('#nav').onclick=function(e){var b=e.target.closest('[data-v]');if(b)go(b.getAttribute('data-v'))};
    start();
    $('#nav [data-v="canli"]').focus();
  }
  function start(){
    TDB.watchDoc('ayar','main',function(a){AY=T.ayarVars(a);if(VIEW==='masa'||VIEW==='web')draw()});
    TDB.watchDoc('menu','main',function(m){
      if(ROLE==='yonetim'&&(VIEW==='menu'||pendingMenuSaves||$('#md').classList.contains('on')))return;
      menuVersion=version(m);
      MN=T.menuVars(m);
      if(VIEW==='kampanya')draw();
    });
    TDB.watch('olay',function(l){OL=l.sort(function(a,b){return b.t-a.t});alerts();if(VIEW==='canli'||VIEW==='masa')draw()});
    TDB.watch('masa',function(l){MS=Object.create(null);l.forEach(function(d){MS[d.id]=d});if(VIEW==='masa'||VIEW==='canli'||VIEW==='gun')draw();if(openMasa&&!onPick&&!tableMoveOpen&&$('#md').classList.contains('on'))adisyon(openMasa,true)});
    TDB.watch('web',function(l){WB=l.sort(function(a,b){return b.t-a.t});alerts();if(VIEW==='web'||VIEW==='canli'||VIEW==='gun')draw()});
    TDB.watch('hazirlik',function(l){
      var bill=openMasa&&!onPick&&!tableMoveOpen&&MS[openMasa],before=HS;
      HS=l;badge('hazirlik',l.filter(H.active).length);if(VIEW==='hazirlik')draw();
      if(bill){
        var prior=deliveredKeys(before),next=deliveredKeys(l);
        if(bill.kalemler.some(function(item){return prior.has(item.k)!==next.has(item.k)}))adisyon(openMasa,true);
      }
    });
    if(ROLE==='yonetim')TDB.watch('gecmis',function(){if(VIEW==='gun')draw()});
    if(ROLE!=='yonetim'&&['canli','masa','web','hazirlik'].indexOf(VIEW)<0)VIEW='canli';
    go(VIEW)}

  /* ---------- bildirim: yeni olaylarda ses, cevaplanana kadar 20 sn'de bir hatırlat ---------- */
  var seen=null;
  function pend(){return {c:OL.filter(function(o){return o.durum==='yeni'&&o.tip==='cagri'}),s:OL.filter(function(o){return o.durum==='yeni'&&o.tip==='siparis'}),w:WB.filter(function(o){return o.durum==='yeni'})}}
  function alerts(){var p=pend(),all=p.c.concat(p.s,p.w);
    if(seen===null){seen={};all.forEach(function(o){seen[o.id]=1})}
    else{var nc=0,ns=0,nw=0;all.forEach(function(o){if(!seen[o.id]){seen[o.id]=1;if(o.tip==='cagri')nc++;else if(o.tip==='siparis')ns++;else nw++}});
      if(nw)play('web');else if(ns)play('siparis');else if(nc)play('cagri');
      if(nc)toast('Masa '+p.c[0].masa+' garson çağırıyor');else if(ns)toast('Masa '+p.s[0].masa+' sipariş verdi');else if(nw)toast('Yeni web siparişi: '+p.w[0].ad)}
    var nc2=p.c.length+p.s.length;badge('canli',nc2+p.w.length);badge('web',p.w.length);
    document.title=(nc2+p.w.length?'('+(nc2+p.w.length)+') ':'')+(ROLE==='yonetim'?'TACH Yönetim':'TACH Garson')}
  function badge(k,n){var b=$('#bd-'+k);if(b){b.hidden=!n;b.textContent=n}}
  setInterval(function(){if(!ROLE)return;var p=pend();if(p.w.length)play('web');else if(p.s.length)play('siparis');else if(p.c.length)play('cagri')},20000);
  setInterval(function(){if(ROLE&&VIEW==='canli')draw()},30000);

  /* ---------- gezinme ---------- */
  function go(v){if(!ROLE)return;if(v==='cikis'){$('#out').click();return}if(v==='daha'){daha();return}
    if(!PAGES.some(function(p){return p[0]===v&&(!p[2]||ROLE==='yonetim')}))return;
    VIEW=v;$$('#nav [data-v]').forEach(function(b){b.setAttribute('aria-current',b.getAttribute('data-v')===v)});
    var mx=$('#nav .mx[data-v="'+v+'"]');$('#nav .more').setAttribute('aria-current',!!mx);scrollTo(0,0);draw()}
  function daha(){var ex=$$('#nav .mx').map(function(b){var v=b.getAttribute('data-v');return '<button class="btn o" data-go="'+v+'">'+ic(v)+b.querySelector('span').textContent+'</button>'}).join('');
    if(!screenButton.hidden)ex+='<button class="btn o" data-go="ekran">'+screenButton.textContent+'</button>';
    modal('<div class="mh"><h3>Diğer</h3><button class="x" data-close aria-label="Kapat">×</button></div><div class="mlist">'+ex+'<button class="btn o" data-go="ses">'+ic('canli')+'Sesi dene</button><button class="btn r" data-go="cikis">'+ic('out')+'Çıkış yap</button></div>',true);
    $$('#mb [data-go]').forEach(function(b){b.onclick=function(){var v=b.getAttribute('data-go');closeModal();if(v==='ses')$('#sndT').click();else if(v==='ekran')screenButton.click();else go(v)}})}
  function draw(){var f=V[VIEW];if(f)f($('#view'))}
  function head(t,tools){return '<div class="top"><h2>'+t+'</h2><div class="tools">'+(tools||'')+'</div></div>'}
  var V={};

  /* ---------- masa adisyonu yardımcıları ---------- */
  function cents(amount){return Math.round(Math.max(0,Number(amount)||0)*100)}
  function billTotal(d){return (d&&d.kalemler||[]).reduce(function(t,k){return t+cents(k.p)*k.q},0)}
  function paidTotal(d){return (d&&d.odemeler||[]).reduce(function(t,o){return t+cents(o.tutar)},0)}
  function balance(d){return Math.max(0,billTotal(d)-paidTotal(d))}
  function mt(d){return billTotal(d)/100}
  function mp(d){return paidTotal(d)/100}
  function shares(n){var value=Number(n);return Number.isInteger(value)&&value>=2&&value<=30?value:0}
  function portion(d,n){var left=d&&d.bolum&&d.bolum.kalan||n;return left?Math.ceil(balance(d)/left):0}
  function splitPayment(d){
    return (d&&d.odemeler||[]).some(function(o){
      return o.tip==='bolum'||String(o.not||'').indexOf('eşit bölüşüm')===0;
    });
  }
  function deliveredKeys(tickets){
    var keys=new Set();
    // Aktarılan adisyonda teslim edilmiş fiş eski masa numarasını korur.
    tickets.forEach(function(ticket){
      if(ticket.tur!=='masa'||ticket.durum!=='teslim'||ticket.masaKapanis)return;
      (ticket.kalemler||[]).forEach(function(line){if(line.k&&!line.iptal)keys.add(line.k)});
    });
    return keys;
  }
  function canCancelAll(bill,delivered){
    return bill.kalemler.length&&!(bill.odemeler||[]).length&&!bill.bolum?.kalan&&
      bill.kalemler.every(function(line){return line.k&&!line.o&&!delivered.has(line.k)});
  }
  function cancelItems(tx,no,expected,key){
    var current=tx.get('masa',no);
    if(!current||TachTableMove.signature(current)!==expected)throw Error('Adisyon değişti. Ürünleri tekrar kontrol edin.');
    var delivered=deliveredKeys(tx.all('hazirlik'));
    var items=key===null?current.kalemler:current.kalemler.filter(function(line){return line.k===key});
    if(items.some(function(line){return delivered.has(line.k)}))throw Error('Teslim edilen ürünler iptal edilemez.');
    var allowed=key===null?canCancelAll(current,delivered):
      items.length===1&&key&&!items[0].o&&!splitPayment(current)&&!current.bolum?.kalan;
    if(!allowed)throw Error('Bu ürünler artık iptal edilemiyor.');
    var keys=items.map(function(line){return line.k});
    current.kalemler=key===null?[]:current.kalemler.filter(function(line){return line.k!==key});
    if(billTotal(current)<paidTotal(current))throw Error('İptal sonrası toplam alınan ödemeden az olamaz.');
    H.cancelLine(tx,no,keys);
    if(!current.kalemler.length&&!paidTotal(current))tx.del('masa',no);
    else tx.set('masa',no,current);
  }
  function checkTable(tx,no){
    if(tx.get('masa',String(no)))return;
    if(!/^[1-9]\d{0,2}$/.test(String(no)))throw Error('Masa numarası geçersiz.');
    if(Number(no)<=T.ayarVars(tx.get('ayar','main')).masa)return;
    throw Error('Masa ayarlarda tanımlı değil.');
  }
  function putItems(tx,no,items,source,request){
    no=String(no);checkTable(tx,no);
    var now=Date.now(),d=tx.get('masa',no)||{acilis:now,kalemler:[],odemeler:[]},prepared=[];
    if(splitPayment(d))throw Error('Bölüşüm başlayan adisyonu kapatıp yeni adisyon açın.');
    if(!Array.isArray(items)||!items.length)throw Error('Siparişte ürün yok.');
    var delivered=source?null:deliveredKeys(tx.all('hazirlik'));
    items.forEach(function(i){
      if(!i||!i.id||!i.n||!Number.isSafeInteger(i.q)||i.q<1||i.q>999||
          !Number.isSafeInteger(cents(i.p))||cents(i.p)<1){
        throw Error('Siparişte geçersiz fiyat veya adet var.');
      }
      var variantId=i.variantId||null,price=cents(i.p)/100;
      var k=!source&&d.kalemler.find(function(x){return x.id===i.id&&(x.variantId||null)===variantId&&x.p===price&&!x.o&&!x.kay&&!delivered.has(x.k)});
      if(k)k.q+=i.q;
      else{
        k={k:TDB.uid(),id:i.id,variantId:variantId,n:i.n,p:price,q:i.q,o:0,t:now,kay:source||''};
        d.kalemler.push(k);
      }
      prepared.push({k:k.k,id:k.id,n:k.n,q:i.q});
    });
    tx.set('masa',no,d);
    H.enqueue(tx,T.menuVars(tx.get('menu','main')),{tur:'masa',masa:no,kaynakId:request?request.id:TDB.uid(),
      kanal:source||'Personel',t:request?request.t:now},prepared,now);
  }
  function addItems(no,items){return TDB.batch(function(tx){
    var catalog=T.menuVars(tx.get('menu','main'));
    if(!TachCustomer.currentPricing(catalog,items.map(function(item){return {payload:item}}),function(){return true})){
      throw Error('Ürün veya fiyat değişti. Adisyona dönüp ürünü yeniden seçin.');
    }
    putItems(tx,no,items);
  })}

  /* ---------- CANLI ---------- */
  V.canli=function(el){var p=pend(),done=OL.filter(function(o){return o.durum!=='yeni'}).slice(0,8);
    var demo=TDB.mode==='demo'?'<div class="demo"><b>Yerel demo.</b> Aynı tarayıcı profili ve site adresindeki sekmeler birlikte çalışır.<div class="ac"><button class="btn o s" data-demo="cagri">Örnek çağrı</button><button class="btn o s" data-demo="siparis">Örnek masa siparişi</button><button class="btn o s" data-demo="web">Örnek web siparişi</button><a class="btn o s" href="/tach/?masa=1" target="_blank" rel="noopener">Menüyü aç (Masa 1)</a></div></div>':'';
    el.innerHTML=head('Canlı','<span class="pill red">'+p.c.length+' çağrı</span><span class="pill gold">'+p.s.length+' sipariş</span><span class="pill blue">'+p.w.length+' web</span>')+demo+
      '<div class="grid2"><div class="col"><h3>Masalardan</h3>'+(p.c.length+p.s.length?p.c.concat(p.s).sort(function(a,b){return a.t-b.t}).map(evCard).join(''):'<div class="empty">Bekleyen çağrı veya sipariş yok.</div>')+
      (done.length?'<h3 style="margin-top:18px">Son işlenenler</h3>'+done.map(evCard).join(''):'')+'</div>'+
      '<div class="col"><h3>Web siparişleri</h3>'+(p.w.length?p.w.map(woCard).join(''):'<div class="empty">Yeni web siparişi yok.</div>')+'</div></div>';
  };
  function evCard(o){var nw=o.durum==='yeni',ca=o.tip==='cagri';
    return '<div class="ev '+(ca?'cagri':'sip')+(nw?' new':' done')+'"><div class="no"><span><small>MASA</small>'+esc(o.masa)+'</span></div><div><div class="hd"><b>'+(ca?'Garson çağırıyor':'Yeni sipariş')+'</b><span class="pill">'+T.once(o.t)+'</span>'+(!nw?'<span class="pill '+(o.durum==='red'?'red':'grn')+'">'+(o.durum==='red'?'Reddedildi':ca?'Gidildi':'Adisyona eklendi')+'</span>':'')+'</div>'+
       (ca?'':'<ul>'+(o.items||[]).map(function(i){return '<li><span>'+esc(i.q)+' × '+esc(i.n)+'</span><span>'+(i.p?tl(i.p*i.q):'fiyat yok')+'</span></li>'}).join('')+'<li><b>Toplam</b><b>'+tl(o.toplam||0)+'</b></li></ul>')+
       (nw?'<div class="ac">'+(ca?'<button class="btn g" data-ev="'+esc(o.id)+'" data-do="tamam">Gidildi ✓</button>':'<button class="btn g" data-ev="'+esc(o.id)+'" data-do="ekle">Onayla, adisyona ekle</button><button class="btn r s" data-ev="'+esc(o.id)+'" data-do="red">Reddet</button>')+'<button class="btn o s" data-masa="'+esc(o.masa)+'">Masayı aç</button></div>':'')+'</div></div>'}
  document.addEventListener('click',function(e){
    if(!ROLE)return;
    var b=e.target.closest('[data-ev]');
    if(b){
      var id=b.dataset.ev,decision=b.dataset.do;
      if(decision==='red'&&!confirm('Sipariş reddedilsin mi?'))return;
      act(b,function(){return TDB.batch(function(tx){
        var event=tx.get('olay',id);
        if(!event||event.durum!=='yeni')throw Error('Bu istek başka bir sekmede işlendi.');
        if(event.tip==='siparis'&&decision==='ekle')putItems(tx,event.masa,event.items,'QR',{id:id,t:event.t});
        else if(!(event.tip==='siparis'&&decision==='red')&&!(event.tip==='cagri'&&decision==='tamam')){
          throw Error('Bu istek için işlem geçersiz.');
        }
        event.durum=decision==='red'?'red':'tamam';
        event.by=ROLE;event.personel=TachTeam.name();event.bt=Date.now();
        tx.set('olay',id,event);
        return event.masa;
      })},function(no){toast(decision==='ekle'?'Masa '+no+' adisyonuna eklendi':'İstek işlendi')});
      return;
    }
    var m=e.target.closest('[data-masa]');if(m){adisyon(m.getAttribute('data-masa'));return}
    var dm=e.target.closest('[data-demo]');if(dm&&TDB.mode==='demo')act(dm,function(){return demoEv(dm.dataset.demo)});
  });
  function rnd(a){return a[Math.floor(Math.random()*a.length)]}
  function demoEv(k){
    var ms=String(1+Math.floor(Math.random()*AY.masa));
    if(k==='cagri')return TDB.add('olay',{tip:'cagri',masa:ms,t:Date.now(),durum:'yeni'});
    var choices=sellable(MN.cats);
    if(!choices.length)throw Error('Örnek sipariş için fiyatı olan görünür bir ürün gerekli.');
    var pick=[rnd(choices),rnd(choices)].map(function(i){return Object.assign({},i,{q:1+Math.floor(Math.random()*2)})});
    var total=pick.reduce(function(a,i){return a+cents(i.p)*i.q},0)/100;
    if(k==='siparis')return TDB.add('olay',{tip:'siparis',masa:ms,items:pick,toplam:total,t:Date.now(),durum:'yeni'});
    return TDB.add('web',{ad:rnd(['Ayşe K.','Mehmet Y.','Elif D.','Can T.']),tel:'05xx xxx xx xx',tur:rnd(['paket','gelal']),adres:'Örnek Mah. Deneme Sk. No: 3',not:'',items:pick,toplam:total,t:Date.now(),durum:'yeni',ornek:true});
  }

  /* ---------- MASALAR ---------- */
  V.masa=function(el){var n=AY.masa,h='',acik=0,top=0;
    for(var i=1;i<=n;i++){var d=MS[i],kal=balance(d)/100,call=OL.some(function(o){return o.durum==='yeni'&&String(o.masa)===String(i)&&o.tip==='cagri'}),sip=OL.some(function(o){return o.durum==='yeni'&&String(o.masa)===String(i)&&o.tip==='siparis'}),op=d&&d.kalemler&&d.kalemler.length;
      if(op){acik++;top+=kal}
      h+='<button class="tb'+(op?' open':'')+(call?' call':'')+'" data-masa="'+i+'" aria-label="Masa '+i+(op?', açık, '+tl(kal):', boş')+(call?', garson çağırıyor':'')+(sip?', yeni sipariş':'')+'"><span class="bell">'+(call?'<i class="c"></i>':'')+(sip?'<i></i>':'')+'</span><b>'+i+'</b><span class="st">'+(op?T.saat(d.acilis):'Boş')+'</span>'+(op?'<span class="am">'+tl(kal)+'</span>':'')+'</button>'}
    var extra=Object.keys(MS).filter(function(k){return +k>n||!/^\d+$/.test(k)});
    extra.forEach(function(k){
      var d=MS[k];
      if(!d.kalemler||!d.kalemler.length)return;
      var due=balance(d)/100;
      acik++;top+=due;
      h+='<button class="tb open" data-masa="'+esc(k)+'"><b>'+esc(k)+'</b><span class="st">Açık</span><span class="am">'+tl(due)+'</span></button>';
    });
    el.innerHTML=head('Masalar','<span class="pill gold">'+acik+' açık</span><span class="pill">Açık hesap: '+tl(top)+'</span>')+'<div class="leg"><span><i class="c"></i>Garson çağırıyor</span><span><i></i>Yeni sipariş</span></div><div class="tables">'+h+'</div>'};

  var openMasa=null,SEL=Object.create(null),people=2,modalOrigin=null,tableMoveOpen=false;
  function adisyon(no,refresh){
    no=String(no);
    if(!refresh){openMasa=no;SEL=Object.create(null);people=2}
    var d=MS[no]||{kalemler:[],odemeler:[]},t=mt(d),od=mp(d),kal=balance(d);
    var split=splitPayment(d),remaining=d.bolum&&d.bolum.kalan,n=remaining||shares(people);
    var move=ROLE==='yonetim'&&d.kalemler.length?'<button class="btn o s" data-table-move>Masayı aktar / birleştir</button>':'';
    var delivered=deliveredKeys(HS);
    var cancelAll=canCancelAll(d,delivered)?'<button class="btn r s" data-cancel-order>Siparişi iptal et</button>':'';
    var selected=0;
    d.kalemler.forEach(function(k){
      SEL[k.k]=Math.min(SEL[k.k]||0,Math.max(0,k.q-(k.o||0)));
      selected+=SEL[k.k]*cents(k.p);
    });
    var rows=d.kalemler.length?d.kalemler.map(function(k){
      var key=esc(k.k),left=Math.max(0,k.q-(k.o||0)),q=SEL[k.k]||0;
      var line='<span class="nm"><b>'+esc(k.n)+'</b><small>'+tl(k.p)+' · '+esc(k.q)+' adet'+(k.o?' · '+esc(k.o)+' ödendi':'')+(k.kay?' · '+esc(k.kay):'')+'</small></span>';
      var select='<input type="checkbox" aria-label="'+esc(k.n)+' kalemini ödemeye ekle" data-sel="'+key+'"'+(q?' checked':'')+(left&&!split?'':' disabled')+'>';
      var amount='<b>'+tl(cents(k.p)*k.q/100)+'</b>';
      if(left>1&&!split)amount='<span class="qs"><button data-sq="'+key+'" data-d="-1" aria-label="Seçilen adedi azalt">−</button><b>'+q+'/'+left+'</b><button data-sq="'+key+'" data-d="1" aria-label="Seçilen adedi artır">+</button></span>';
      var remove=left&&k.k&&!k.o&&!split&&!remaining&&!delivered.has(k.k)?'<button class="del" data-dk="'+key+'" aria-label="'+esc(k.n)+' kalemini sil">×</button>':'<span></span>';
      return '<div class="kl'+(left?'':' paid')+'">'+select+line+amount+remove+'</div>';
    }).join(''):'<div class="empty">Masa boş. Ürün ekleyerek adisyon açabilirsiniz.</div>';
    var pays=(d.odemeler||[]).map(function(o){
      return '<div><span>'+T.saat(o.t)+' · '+(o.yontem==='kart'?'Kart':'Nakit')+(o.personel?' · '+esc(o.personel):'')+(o.not?' · '+esc(o.not):'')+'</span><b>'+tl(o.tutar)+'</b></div>';
    }).join('');
    var itemPayment=split?
      '<p class="mut">Bölüşüm başladı. Ürünleri değiştirmek için bu adisyonu kapatın.</p>'+
        '<div class="row"><button class="btn g" data-rest="nakit"'+(kal?'':' disabled')+'>Kalanı nakit al</button><button class="btn g" data-rest="kart"'+(kal?'':' disabled')+'>Kalanı kartla al</button></div>':
      '<div class="mut">Seçilen ürünlerin tutarı</div><div class="big">'+tl(selected/100)+'</div>'+
        '<div class="row"><button class="btn g" data-pay="nakit"'+(selected?'':' disabled')+'>Nakit alındı</button><button class="btn g" data-pay="kart"'+(selected?'':' disabled')+'>Kart alındı</button></div>';
    modal('<div class="mh"><h3>Masa '+esc(no)+'</h3><button class="x" data-close aria-label="Kapat">×</button></div>'+
      '<div class="ad"><div><div class="actions">'+(split?'':'<button class="btn s" data-pick>+ Ürün ekle</button><button class="btn o s" data-all>Kalan ürünleri seç</button><button class="btn o s" data-none>Seçimi temizle</button>')+move+cancelAll+'</div>'+rows+'</div>'+
      '<div class="sum"><div class="ln"><span class="mut">Toplam</span><b>'+tl(t)+'</b></div><div class="ln"><span class="mut">Ödenen</span><b>'+tl(od)+'</b></div><div class="ln"><span>Kalan</span><b>'+tl(kal/100)+'</b></div><hr>'+
      itemPayment+'<hr><div class="mut">Eşit bölüşüm</div><div class="split">'+
      (remaining?'<span>'+remaining+' ödeme kaldı</span>':'<input type="number" min="2" max="30" value="'+esc(people)+'" id="nk" aria-label="Kişi sayısı"><span>kişi</span>')+
      '<b id="pp">'+(n?tl(portion(d,n)/100):'—')+'</b><span class="mut">sıradaki ödeme</span></div>'+
      '<div class="row"><button class="btn o s" data-eq="nakit"'+(kal&&n?'':' disabled')+'>1 kişi nakit</button><button class="btn o s" data-eq="kart"'+(kal&&n?'':' disabled')+'>1 kişi kart</button></div>'+
      (pays?'<hr><div class="pay"><div><b>Ödemeler</b></div>'+pays+'</div>':'')+
      '<hr><button class="btn '+(kal?'r':'g')+'" style="width:100%" data-kapat'+(d.kalemler.length?'':' disabled')+'>Masayı kapat</button></div></div>',false);
    var nk=$('#nk');
    if(nk)nk.oninput=function(){
      people=nk.value;
      var n=shares(people);
      $('#pp').textContent=n?tl(portion(d,n)/100):'—';
      $$('[data-eq]').forEach(function(b){b.disabled=!n||!kal});
    };
  }
  function openTableMove(no){
    if(ROLE!=='yonetim'||!MS[no])return;
    var source=TachTableMove.signature(MS[no]),targets=new Map();
    for(var table=1;table<=AY.masa;table++){
      var key=String(table);
      if(key!==no)targets.set(key,TachTableMove.signature(MS[key]));
    }
    if(!targets.size){toast('Aktarım için en az iki masa tanımlayın.');return}
    tableMoveOpen=true;
    modal('<div class="mh"><h3>Masa '+esc(no)+' adisyonunu aktar</h3><button class="x" data-close aria-label="Kapat">×</button></div>'+
      '<form id="table-move-form"><p class="mut">Açık bir hedef seçilirse adisyonlar birleşir. Ürünler ve ödeme kayıtları korunur.</p>'+
      '<label class="f"><span>Hedef masa</span><select name="hedef" required><option value="">Masa seçin</option>'+
      Array.from(targets.keys(),function(key){return '<option value="'+key+'">Masa '+key+(MS[key]?' · Açık, '+tl(balance(MS[key])/100)+' kalan':' · Boş')+'</option>'}).join('')+
      '</select></label><div class="actions"><button class="btn o" type="button" data-move-back>Adisyona dön</button><button class="btn" type="submit">Aktar / birleştir</button></div></form>',true);
    var form=$('#table-move-form');
    form.onsubmit=function(event){
      event.preventDefault();
      var target=form.elements.hedef.value,button=$('[type="submit"]',form);
      if(!targets.has(target))return;
      act(button,function(){return TDB.batch(function(tx){
        return TachTableMove.transfer(tx,no,target,T.ayarVars(tx.get('ayar','main')).masa,{source:source,target:targets.get(target)});
      })},function(result){
        tableMoveOpen=false;
        adisyon(result.target);
        toast((result.merged?'Adisyonlar birleştirildi':'Adisyon aktarıldı')+' · Masa '+result.target);
      });
    };
  }
  function modal(html,small){
    var m=$('#md'),box=$('#mb'),active=document.activeElement;
    var alreadyOpen=!m.hidden,match=null;
    if(!alreadyOpen)modalOrigin=active;
    else if(box.contains(active)){
      match=active.id?['id',active.id]:null;
      if(!match){
        var attr=['data-close','data-pick','data-all','data-none','data-sel','data-sq','data-eq','data-pay','data-rest','data-kapat'].find(function(key){return active.hasAttribute(key)});
        if(attr)match=[attr,active.getAttribute(attr),active.getAttribute('data-d')];
      }
    }
    var scroll=box.scrollTop;
    box.innerHTML=html;
    m.hidden=false;
    m.setAttribute('aria-label',box.querySelector('h3').textContent);
    m.classList.toggle('sm',!!small);
    m.classList.add('on');
    box.scrollTop=alreadyOpen?scroll:0;
    $('#app').inert=true;
    document.body.style.overflow='hidden';
    var restore=match&&Array.from(box.querySelectorAll('['+match[0]+']')).find(function(el){
      return !el.disabled&&el.getAttribute(match[0])===match[1]&&(!match[2]||el.getAttribute('data-d')===match[2]);
    });
    (restore||box.querySelector('input:not([disabled]),button:not([disabled]),a[href]')||m).focus({preventScroll:true});
  }
  function closeModal(){
    var m=$('#md');
    m.classList.remove('on');
    m.hidden=true;
    $('#app').inert=false;
    document.body.style.overflow='';
    openMasa=null;
    tableMoveOpen=false;
    onPick=null;pickBack=plainBack;
    var back=modalOrigin&&modalOrigin.isConnected?modalOrigin:$('#nav [data-v="'+VIEW+'"]');
    if(back)back.focus({preventScroll:true});
  }
  function pay(tx,no,method,type,selection,n,expected){
    var d=tx.get('masa',no),amount=0,note='';
    if(!d||!balance(d))throw Error('Bu adisyonda ödenecek tutar kalmadı.');
    if(expected!==TachTableMove.signature(d))throw Error('Adisyon başka bir sekmede değişti. Güncel tutarı kontrol edin.');
    if(type==='kalan'){amount=balance(d);note='Kalan tutar';delete d.bolum}
    else if(type==='bolum'){
      var left=d.bolum&&d.bolum.kalan||n;
      if(!left)throw Error('Kişi sayısını 2 ile 30 arasında girin.');
      amount=portion(d,n);
      note='Eşit bölüşüm';
      if(left>1&&amount<balance(d))d.bolum={kalan:left-1};
      else delete d.bolum;
    }else{
      if(splitPayment(d))throw Error('Bölüşüm başladı. Kalan tutarı veya sıradaki payı alın.');
      var lines=[];
      d.kalemler.forEach(function(k){
        var qty=Math.min(selection[k.k]||0,Math.max(0,k.q-(k.o||0)));
        if(qty){
          amount+=qty*cents(k.p);
          k.o=(k.o||0)+qty;
          lines.push(qty+'× '+k.n);
        }
      });
      if(!amount||amount>balance(d))throw Error('Ödeme seçimi güncellendi. Kalemleri yeniden seçin.');
      note=lines.join(', ');
    }
    d.odemeler=(d.odemeler||[]).concat([{t:Date.now(),tutar:amount/100,yontem:method,not:note,tip:type,by:ROLE,personel:TachTeam.name()}]);
    tx.set('masa',no,d);
    return amount;
  }
  $('#md').addEventListener('click',function(e){
    if(onPick&&e.target===$('#md')){pickBack();return}
    if(e.target===$('#md')||e.target.closest('[data-close]')){closeModal();return}
    if(!openMasa)return;
    if(e.target.closest('[data-move-back]')){tableMoveOpen=false;adisyon(openMasa,true);return}
    if(e.target.closest('[data-table-move]')){openTableMove(openMasa);return}
    var no=openMasa,d=MS[no],s=e.target.closest('[data-sel]'),q=e.target.closest('[data-sq]');
    if((s||q)&&d){
      var key=s?s.dataset.sel:q.dataset.sq,k=d.kalemler.find(function(x){return x.k===key});
      if(!k)return;
      var left=Math.max(0,k.q-(k.o||0));
      SEL[key]=s?(s.checked?left:0):Math.max(0,Math.min(left,(SEL[key]||0)+Number(q.dataset.d)));
      adisyon(no,true);
      return;
    }
    if(e.target.closest('[data-all]')){
      (d&&d.kalemler||[]).forEach(function(k){SEL[k.k]=Math.max(0,k.q-(k.o||0))});
      adisyon(no,true);return;
    }
    if(e.target.closest('[data-none]')){SEL=Object.create(null);adisyon(no,true);return}
    var remove=e.target.closest('[data-dk],[data-cancel-order]');
    if(remove&&d){
      var cancelKey=remove.dataset.dk??null,expectedBill=TachTableMove.signature(d);
      var lines=d.kalemler.filter(function(k){return cancelKey===null||k.k===cancelKey});
      var question='Masa '+no+' · '+(cancelKey===null?'Adisyondaki tüm ürünler':'Bu kalem')+' iptal edilsin mi?';
      var names=lines.map(function(k){return k.q+' × '+k.n}).join('\n');
      if(!lines.length||!confirm(question+'\n\n'+names+'\n\nİptal ilgili hazırlık ekranlarına bildirilecek.'))return;
      act(remove,function(){return TDB.batch(function(tx){cancelItems(tx,no,expectedBill,cancelKey)})},function(){
        if(cancelKey===null&&openMasa===no&&!MS[no])closeModal();
        toast(cancelKey===null?'Sipariş iptal edildi':'Kalem iptal edildi');
      });
      return;
    }
    var button=e.target.closest('[data-pay],[data-eq],[data-rest]');
    if(button){
      var type=button.dataset.eq?'bolum':button.dataset.rest?'kalan':'kalem';
      var method=button.dataset.eq||button.dataset.rest||button.dataset.pay;
      var selection=Object.assign(Object.create(null),SEL);
      var count=shares(people),expected=TachTableMove.signature(d);
      act(button,function(){return TDB.batch(function(tx){return pay(tx,no,method,type,selection,count,expected)})},function(amount){
        SEL=Object.create(null);
        if(openMasa===no)adisyon(no,true);
        toast(tl(amount/100)+' ödeme kaydedildi');
      });
      return;
    }
    var end=e.target.closest('[data-kapat]');
    if(end&&d){
      var snapshot=JSON.stringify([d.acilis,d.kalemler,d.odemeler]);
      var text=balance(d)?'Kalan '+tl(balance(d)/100)+' ödenmedi. Masa eksik ödemeyle kapatılsın mı?':'Masa '+no+' kapatılsın mı?';
      if(!confirm(text))return;
      act(end,function(){return TDB.batch(function(tx){
        var current=tx.get('masa',no);
        if(!current||JSON.stringify([current.acilis,current.kalemler,current.odemeler])!==snapshot){
          throw Error('Adisyon değişti. Güncel tutarı kontrol edip yeniden deneyin.');
        }
        tx.add('gecmis',{masa:no,acilis:current.acilis,kapanis:Date.now(),kalemler:current.kalemler,
          odemeler:current.odemeler||[],aktarimlar:current.aktarimlar||[],toplam:mt(current),odenen:mp(current),by:ROLE,personel:TachTeam.name()});
        H.closeTable(tx,no,current.kalemler.map(function(k){return k.k}),Date.now());
        var os=tx.get('oturum',no);tx.set('oturum',no,{n:((os&&Number(os.n))||0)+1,kapanis:Date.now()});
        tx.del('masa',no);
      })},function(){closeModal();toast('Masa '+no+' kapatıldı')});
      return;
    }
    if(e.target.closest('[data-pick]')){
      picker(no);
    }
  });
  $('#md').addEventListener('keydown',function(e){
    if(e.key==='Escape'){
      if(onPick){pickBack();return}
      if(tableMoveOpen){tableMoveOpen=false;adisyon(openMasa,true)}else closeModal();
      return;
    }
    if(e.key!=='Tab')return;
    var focusable=$$('input,button,select,textarea,a[href]',$('#mb')).filter(function(el){return !el.disabled&&el.getClientRects().length});
    if(!focusable.length){e.preventDefault();return}
    var first=focusable[0],last=focusable[focusable.length-1];
    if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}
    else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}
  });

  /* ürün seçici (adisyona ekleme) */
  var onPick=null;
  function sellable(cats){
    var choices=[];
    cats.filter(function(c){return !c.gizli}).forEach(function(c){
      c.items.filter(function(i){return !i.gizli}).forEach(function(i){
        window.TachCustomer.productOptions(i).forEach(function(option){
          var line=window.TachCustomer.line(i,option,1);
          choices.push(Object.assign(line,{img:T.img(i.img)||T.img(c.img),cat:c.k,section:c.t,brandName:i.brandName||''}));
        });
      });
    });
    return choices;
  }
  /* Seçilen ürünler önce sepette birikir; garson listeyi görüp onaylayınca adisyona yazılır */
  var plainBack=function(){onPick=null;adisyon(openMasa,true)},pickBack=plainBack;
  function picker(no){var cats=TachCustomer.catalog(MN),cur=cats[0]&&cats[0].k,qv='',pend=[];
    var choices=sellable(cats);onPick=true;
    var keyOf=function(i){return JSON.stringify([i.id,i.variantId||null,i.p])};
    var qtyOf=function(i){var k=keyOf(i),l=pend.find(function(x){return keyOf(x)===k});return l?l.q:0};
    var count=function(){return pend.reduce(function(a,x){return a+x.q},0)};
    var total=function(){return pend.reduce(function(a,x){return a+cents(x.p)*x.q},0)/100};
    pickBack=function(){
      if(count()&&!confirm('Seçtiğiniz '+count()+' ürün adisyona gönderilmedi. Çıkarsanız seçim silinir. Çıkılsın mı?'))return;
      pickBack=plainBack;plainBack()};
    function rd(){var seen=new Set(),list=choices.filter(function(i){
      if(!qv)return i.cat===cur;
      var key=JSON.stringify([i.id,i.variantId]);
      if(seen.has(key)||!TachCustomer.matches(TachCustomer.searchText(i.n+' '+i.section+' '+i.brandName),qv))return false;
      seen.add(key);return true;
    });
      $('#pkl').innerHTML=list.map(function(i){var q=qtyOf(i);return '<button class="pi'+(q?' on':'')+'" data-pi="'+choices.indexOf(i)+'">'+(i.img?'<img src="'+esc(i.img)+'" alt="" loading="lazy">':'')+'<span>'+esc(i.n)+'<small>'+(i.brandName?esc(i.brandName)+' · ':'')+tl(i.p)+'</small></span>'+(q?'<b class="pq" aria-label="'+q+' adet seçildi">'+q+'</b>':'')+'</button>'}).join('')||'<div class="empty">Fiyatı olan ürün bulunamadı.</div>';
      $$('#pkc button').forEach(function(b){b.setAttribute('aria-pressed',!qv&&b.getAttribute('data-pc')===cur)})}
    function rdCart(){var n=count();
      $('#pkb').innerHTML=n?'<div class="pkh"><b>Seçilenler · '+n+' ürün</b><span>'+tl(total())+'</span></div>'+pend.map(function(x,k){return '<div class="pkr"><span>'+esc(x.n)+'<small>'+tl(x.p)+'</small></span><div class="pkq"><button type="button" class="btn o s" data-pm="'+k+'" aria-label="Bir azalt">−</button><b>'+x.q+'</b><button type="button" class="btn o s" data-pp="'+k+'" aria-label="Bir arttır">+</button></div></div>'}).join(''):'<div class="pke">Ürünlere dokunun; seçtikleriniz burada listelenir, kontrol edip adisyona gönderirsiniz.</div>';
      $('#pks').disabled=!n;$('#pks').textContent=n?'Adisyona gönder ('+n+')':'Adisyona gönder'}
    function view(){
      modal('<div class="mh"><h3>Ürün ekle · Masa '+esc(no)+'</h3><button class="x" data-back aria-label="Geri">←</button></div><div class="pk"><input id="pkq" aria-label="Ürün ara" placeholder="Ürün ara…" style="margin-bottom:8px"><div class="cs" id="pkc">'+cats.map(function(c){return '<button data-pc="'+esc(c.k)+'">'+esc(c.t)+'</button>'}).join('')+'</div><div class="li" id="pkl"></div><div class="pkb" id="pkb" aria-live="polite"></div></div><div class="pka"><button class="btn o" data-back>Vazgeç</button><button class="btn" id="pks" disabled>Adisyona gönder</button></div>',false);
      rd();rdCart();$('#pkq').oninput=function(){qv=TachCustomer.searchText(this.value);rd()};
      $('#pkc').onclick=function(e){var b=e.target.closest('[data-pc]');if(b){cur=b.getAttribute('data-pc');qv='';$('#pkq').value='';rd()}};
      $('#pkl').onclick=function(e){
        var b=e.target.closest('[data-pi]'),item=b&&choices[Number(b.dataset.pi)];if(!item)return;
        var k=keyOf(item),l=pend.find(function(x){return keyOf(x)===k});
        if(l){if(l.q<999)l.q++}else pend.push(Object.assign({},item,{q:1}));
        rd();rdCart();
      };
      $('#pkb').onclick=function(e){var b=e.target.closest('[data-pm],[data-pp]');if(!b)return;
        var plus=b.hasAttribute('data-pp'),k=Number(b.getAttribute(plus?'data-pp':'data-pm')),l=pend[k];if(!l)return;
        if(plus){if(l.q<999)l.q++}else if(--l.q<1)pend.splice(k,1);
        rd();rdCart()};
      $('#pks').onclick=confirmView;
      $('#mb').querySelectorAll('[data-back]').forEach(function(b){b.onclick=function(){pickBack()}})}
    function clean(x){var o={};Object.keys(x).forEach(function(k){if(['img','cat','section','brandName'].indexOf(k)<0)o[k]=x[k]});return o}
    function confirmView(){if(!count())return;
      modal('<div class="mh"><h3>Masa '+esc(no)+' · Kontrol edin</h3><button class="x" data-edit aria-label="Geri">←</button></div><p class="pkn">Bu ürünler adisyona eklenecek ve hazırlığa gidecek:</p><div class="pkc">'+pend.map(function(x){return '<div class="pkr"><span><b class="pcq">'+x.q+'×</b> '+esc(x.n)+'</span><span>'+tl(cents(x.p)*x.q/100)+'</span></div>'}).join('')+'<div class="pkr pkt"><span>Toplam · '+count()+' ürün</span><span>'+tl(total())+'</span></div></div><div class="pka"><button class="btn o" data-edit>Düzenle</button><button class="btn g" id="pkok">Onayla, adisyona ekle</button></div>',false);
      $('#mb').querySelectorAll('[data-edit]').forEach(function(b){b.onclick=view});
      $('#pkok').onclick=function(){var items=pend.map(clean),n=count();
        act(this,function(){return addItems(no,items)},function(){pend=[];pickBack=plainBack;onPick=null;toast(n+' ürün eklendi · Masa '+no);adisyon(no,true)})};
    }
    view()}

  /* ---------- WEB SİPARİŞLERİ ---------- */
  var WF='aktif',DUR={yeni:['Yeni','blue'],hazir:['Hazırlanıyor','gold'],yolda:['Yolda','gold'],gelal:['Hazır, alınmayı bekliyor','gold'],teslim:['Teslim edildi','grn'],iptal:['İptal','red']};
  function nextStatus(w){
    if(w.durum==='yeni')return [['hazir',w.tur==='kiosk'?'Ödeme alındı, hazırla':'Onayla, hazırlamaya başla','g'],['iptal','İptal','r s']];
    if(w.durum==='hazir')return [w.tur==='paket'?['yolda','Yola çıktı','']:['gelal','Hazır, müşteri alabilir',''],['iptal','İptal','r s']];
    if(w.durum==='yolda'||w.durum==='gelal')return [['teslim','Teslim edildi','g'],['iptal','İptal','r s']];
    return [];
  }
  V.web=function(el){var akt=WB.filter(function(w){return ['teslim','iptal'].indexOf(w.durum)<0}),bit=WB.filter(function(w){return ['teslim','iptal'].indexOf(w.durum)>-1}).slice(0,40),l=WF==='aktif'?akt:bit;
    el.innerHTML=head('Web siparişleri','<div class="tabs"><button data-wf="aktif" aria-pressed="'+(WF==='aktif')+'">Aktif ('+akt.length+')</button><button data-wf="bitti" aria-pressed="'+(WF!=='aktif')+'">Tamamlanan</button></div>')+
      (AY.web?'':'<div class="demo" style="border-color:rgba(235,108,84,.5);background:rgba(235,108,84,.06)">Web siparişi şu an <b>kapalı</b>. Ayarlar\'dan açabilirsiniz.</div>')+
      (l.length?l.map(woCard).join(''):'<div class="empty">'+(WF==='aktif'?'Aktif web siparişi yok.':'Henüz tamamlanan sipariş yok.')+'</div>')};
  function woCard(w){var d=DUR[w.durum]||DUR.yeni,pk=w.tur==='paket',ks=w.tur==='kiosk',nx=nextStatus(w);
    var phone=String(w.tel||'').replace(/[^\d+]/g,''),details=[];
    if(!w.ornek&&/^\+?\d{7,15}$/.test(phone))details.push('<a href="tel:'+esc(phone)+'">'+esc(w.tel)+'</a>');
    if(pk&&w.adres)details.push(esc(w.adres));
    if(w.not)details.push('<span class="mut">Not: '+esc(w.not)+'</span>');
    if(w.odeme)details.push('<span class="mut">Ödeme tercihi: '+({kart:'kapıda kart','kasa-kart':'kasada kart (POS)','kasa-nakit':'kasada nakit'}[w.odeme]||'kapıda nakit')+'</span>');
    return '<div class="ev wo'+(w.durum==='yeni'?' new':'')+'"><div class="no"><span><small>'+(ks?'KIOSK':'WEB')+'</small>'+(ks?(w.yer==='paket'?'Paket':'Burada'):pk?'Paket':'Gel-al')+'</span></div><div><div class="hd"><b>'+(ks?'Kiosk No '+esc(w.no):esc(w.ad)+' · #'+esc(String(w.id).slice(-8).toUpperCase()))+'</b><span class="pill '+d[1]+'">'+d[0]+'</span><span class="pill">'+T.saat(w.t)+'</span>'+(w.ornek?'<span class="pill">örnek</span>':'')+'</div>'+
      (details.length?'<div class="info">'+details.join('<br>')+'</div>':'')+
      '<ul>'+(w.items||[]).map(function(i){return '<li><span>'+esc(i.q)+' × '+esc(i.n)+'</span><span>'+(i.p?tl(i.p*i.q):'')+'</span></li>'}).join('')+'<li><b>Toplam</b><b>'+tl(w.toplam||0)+'</b></li></ul>'+
      (nx.length?'<div class="ac">'+nx.map(function(n){return '<button class="btn '+n[2]+'" data-wo="'+esc(w.id)+'" data-st="'+n[0]+'">'+n[1]+'</button>'}).join('')+'</div>':'')+'</div></div>'}
  document.addEventListener('click',function(e){
    if(!ROLE)return;
    var f=e.target.closest('[data-wf]');
    if(f){WF=f.dataset.wf;draw();return}
    var b=e.target.closest('[data-wo]');
    if(!b)return;
    var status=b.dataset.st;
    if(status==='iptal'&&!confirm('Sipariş iptal edilsin mi?'))return;
    act(b,function(){return TDB.batch(function(tx){
      var w=tx.get('web',b.dataset.wo);
      if(!w||!nextStatus(w).some(function(n){return n[0]===status})){
        throw Error('Siparişin durumu değişti. Güncel işlemleri kontrol edin.');
      }
      w.durum=status;
      w.personel=TachTeam.name();
      var now=Date.now();
      w['t_'+status]=now;
      tx.set('web',b.dataset.wo,w);
      H.updateWeb(tx,status==='hazir'?T.menuVars(tx.get('menu','main')):null,b.dataset.wo,w,status,now);
    })},function(){toast('Sipariş durumu güncellendi')});
  });

  /* ---------- MUTFAK VE BAR ---------- */
  var prepStation='tumu',prepHistory=false;
  V.hazirlik=function(el){
    el.innerHTML=head('Hazırlık','<a class="btn o s" href="/tach/istasyon.html?alan=bar" target="_blank" rel="noopener">Bar ekranı</a>'+
      '<a class="btn o s" href="/tach/istasyon.html?alan=mutfak" target="_blank" rel="noopener">Mutfak ekranı</a>'+
      '<button type="button" class="btn o s" id="prepPrint">Yazdır</button>')+
      H.view(HS,prepStation,prepHistory);
    $('#prepPrint').onclick=function(){window.print()};
  };
  document.addEventListener('click',function(e){
    if(!ROLE||VIEW!=='hazirlik')return;
    var filter=e.target.closest('[data-h-station],[data-h-history]');
    if(filter){
      if(filter.dataset.hStation)prepStation=filter.dataset.hStation;
      else prepHistory=filter.dataset.hHistory==='iptal'?'iptal':filter.dataset.hHistory==='gecmis';
      draw();
      var group=filter.dataset.hStation?'data-h-station':'data-h-history';
      $('#view ['+group+'][aria-pressed="true"]').focus({preventScroll:true});
      return;
    }
    var button=e.target.closest('[data-h-ticket]');
    if(!button)return;
    var {hTicket,hStage}=button.dataset;
    act(button,function(){return TDB.batch(function(tx){return H.advance(tx,hTicket,hStage,Date.now(),button.dataset.hSignature)})},function(title){
      toast(title);
      if(VIEW!=='hazirlik')return;
      var next=$$('#view [data-h-ticket]').find(function(item){return item.dataset.hTicket===hTicket});
      (next||$('#view [data-h-history][aria-pressed="true"]'))?.focus({preventScroll:true});
    });
  });

  /* ---------- MENÜ EDİTÖRÜ (yönetim) ---------- */
  var CK=null,saveQueue=Promise.resolve(),pendingMenuSaves=0;
  function version(menu){return menu&&(menu.rev||menu.updated)||''}
  function editPrice(raw){
    var text=String(raw).trim(),price=num(text);
    if(!text)return '';
    if(!Number.isFinite(price)||price<=0||price>1000000)throw Error('Fiyatı 0,01 ile 1.000.000 ₺ arasında girin veya boş bırakın.');
    return String(price).replace('.',',');
  }
  function saveMenu(photo){
    if(ROLE!=='yonetim')return Promise.resolve(false);
    var draft=structuredClone(MN);
    pendingMenuSaves++;
    var next=saveQueue.then(function(){
      var expected=menuVersion;
      draft.updated=Date.now();
      draft.rev=TDB.uid();
      return TDB.batch(function(tx){
        if(version(tx.get('menu','main'))!==expected)throw Error('Menüyü başka bir sekme güncelledi. Yenileyip değişikliğinizi yeniden girin.');
        if(photo)tx.set('img',photo.id,{u:photo.u,t:Date.now()});
        tx.set('menu','main',draft);
      }).then(function(){
        menuVersion=draft.rev;
        var status=$('#svd');
        if(status){status.classList.add('on');setTimeout(function(){status.classList.remove('on')},1400)}
        return true;
      });
    });
    saveQueue=next.catch(function(e){toast(e.message||'Menü kaydedilemedi.');return false}).finally(function(){pendingMenuSaves--});
    return saveQueue;
  }
  function catBy(k){return MN.cats.filter(function(c){return c.k===k})[0]}
  function slug(s){return (s||'kategori').toLocaleLowerCase('tr').replace(/ç/g,'c').replace(/ğ/g,'g').replace(/ı/g,'i').replace(/ö/g,'o').replace(/ş/g,'s').replace(/ü/g,'u').replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'').slice(0,24)||'kategori'}
  function isFeat(id){return (MN.feat||[]).some(function(f){return f.id===id})}
  function catalogTools(views){
    var field=$('#catalog-search'),matches=$('#catalog-results');
    var entries=views.flatMap(function(category){
      return category.items.filter(function(item){return item.primaryKey===category.k}).map(function(item){
        var categories=[category.t].concat((item.ekKategori||[]).map(function(key){return catBy(key)?.t}).filter(Boolean));
        var text=[item.n,item.altBaslik,item.d,item.brandName,categories.join(' ')].concat(TachCustomer.prices(item).map(function(p){return p.label}));
        return {item:item,category:category,categories:categories,search:TachCustomer.searchText(text.join(' '))};
      });
    });
    field.oninput=function(){
      var query=TachCustomer.searchText(field.value);
      matches.hidden=!query;
      if(!query){matches.innerHTML='';return}
      var found=entries.filter(function(entry){return TachCustomer.matches(entry.search,query)});
      matches.innerHTML='<p class="mut" role="status">'+found.length+' ürün bulundu</p>'+found.map(function(entry){return linkedItem(entry.item)}).join('');
    };
    $('#catalog-download').onclick=function(){
      var rows=[['Ana kategori','Ek kategoriler','Marka','Ürün','Alt başlık','Durum','Fiyat türü','Seçenek','Normal fiyat (TL)','İndirimli fiyat (TL)','Vitrin sırası']];
      var money=function(n){return n?(n/100).toFixed(2).replace('.',','):''};
      entries.forEach(function(entry){
        var i=entry.item,options=TachCustomer.prices(i);
        var position=(MN.feat||[]).findIndex(function(f){return f.id===i.id})+1;
        var state=entry.category.gizli||i.gizli?'Gizli':i.satisaKapali?'Satışa kapalı':!options.length?'Fiyat sorunuz':'Satışta';
        (options.length?options:[{}]).forEach(function(p){
          rows.push([entry.category.t,entry.categories.slice(1).join(', '),i.brandName,i.n,i.altBaslik,state,
            p.kind==='addon'?'Ek ücret':'Ana fiyat',p.label,money(p.originalCents||p.cents),p.originalCents?money(p.cents):'',position||'']);
        });
      });
      downloadCsv(rows,'TACH-menu-'+day(Date.now())+'.csv');
    };
  }
  function linkedItem(item){
    var source=catBy(item.primaryKey);
    return '<div class="ir'+(item.gizli||source.gizli?' hid':'')+'"><img src="'+esc(T.img(item.img))+'" alt="" loading="lazy">'+
      '<span class="nm"><b>'+esc(item.n)+'</b><small>Ana kategori · '+esc(source.t)+(source.gizli||item.gizli?' · Gizli':'')+'</small></span>'+
      '<button class="btn s o" data-linked="'+esc(item.id)+'" data-source="'+esc(source.k)+'">Düzenle</button></div>';
  }
  function brandCount(brand){
    return MN.cats.reduce(function(n,c){return n+c.items.filter(function(item){return item.markaId===brand.id}).length},0);
  }
  function brandList(){
    var brands=MN.markalar||[];
    modal('<div class="mh"><h3>Markalar</h3><button class="x" data-close aria-label="Kapat">×</button></div>'+
      '<div class="mlist"><button class="btn" data-new-brand>+ Marka ekle</button>'+brands.map(function(brand,index){
        var logo=T.img(brand.img);
        return '<button class="btn o" data-brand="'+index+'">'+(logo?'<img src="'+esc(logo)+'" alt="" width="32" height="32" style="object-fit:contain">':'')+
          esc(brand.ad)+' · '+brandCount(brand)+' ürün</button>';
      }).join('')+'</div><p class="mut">Markaları ürün düzenleme ekranından seçebilirsiniz.</p>',true);
    $('[data-new-brand]').onclick=function(){brandForm(null)};
    $$('[data-brand]').forEach(function(button){button.onclick=function(){brandForm(brands[Number(button.dataset.brand)])}});
  }
  function brandForm(brand){
    var count=brand?brandCount(brand):0;
    modal('<div class="mh"><h3>'+(brand?'Markayı düzenle':'Yeni marka')+'</h3><button class="x" data-brands-back aria-label="Markalara dön">←</button></div>'+
      '<form id="brand-form"><label class="f"><span>Marka adı</span><input name="ad" maxlength="60" required value="'+esc(brand&&brand.ad)+'"></label>'+
      '<div class="mut">Marka logosu (isteğe bağlı)</div>'+photoField(brand&&brand.img)+
      (brand&&brand.img?'<label class="chk"><input type="checkbox" name="removeLogo">Mevcut logoyu kaldır</label>':'')+
      (count?'<p class="mut">Bu marka '+count+' üründe kullanılıyor. Silmek için önce ürünlerden kaldırın.</p>':'')+
      '<div class="variant-actions">'+(brand?'<button class="btn r" type="button" data-brand-delete'+(count?' disabled':'')+'>Markayı sil</button>':'')+
      '<button class="btn" type="submit">Kaydet</button></div></form>',true);
    bindPhoto();
    $('[data-brands-back]').onclick=brandList;
    var form=$('#brand-form'),remove=$('[data-brand-delete]');
    if(remove)remove.onclick=function(){
      if(brandCount(brand)||!confirm('“'+brand.ad+'” markası silinsin mi?'))return;
      act(remove,async function(){
        var previous=MN.markalar;
        MN.markalar=previous.filter(function(b){return b!==brand});
        if(!await saveMenu()){MN.markalar=previous;return}
        draw();if(form.isConnected&&!$('#md').hidden)brandList();
      });
    };
    form.onsubmit=function(e){
      e.preventDefault();
      act($('button[type=submit]',form),async function(){
        var name=form.ad.value.trim().replace(/\s+/g,' '),previous=MN.markalar||[];
        if(!name)throw Error('Marka adı boş bırakılamaz.');
        if(previous.some(function(b){return b!==brand&&TachCustomer.searchText(b.ad)===TachCustomer.searchText(name)}))throw Error('Bu marka zaten kayıtlı.');
        var photo=await readPhoto(form);
        if(!form.isConnected||$('#md').hidden)return;
        var next=Object.assign({},brand||{id:TDB.uid()},{ad:name});
        if(photo)next.img='db:'+photo.id;else if(form.removeLogo&&form.removeLogo.checked)delete next.img;
        MN.markalar=brand?previous.map(function(b){return b===brand?next:b}):previous.concat(next);
        if(!await saveMenu(photo)){MN.markalar=previous;return}
        draw();if(form.isConnected&&!$('#md').hidden)brandList();
      });
    };
  }
  V.menu=function(el){if(!CK||!catBy(CK))CK=MN.cats[0]&&MN.cats[0].k;var views=TachCustomer.catalog(MN,undefined,true),c=views.find(function(x){return x.k===CK});
    var tree=MN.gr.map(function(g,gi){var cs=views.filter(function(c){return c.g===g.k});return '<h4><span>'+esc(g.t)+'</span><span><button data-gup="'+gi+'" aria-label="Bölümü yukarı al">↑</button><button data-gedit="'+gi+'">Düzenle</button></span></h4>'+cs.map(function(c){return '<button class="ct'+(c.gizli?' hid':'')+'" data-ck="'+esc(c.k)+'" aria-current="'+(c.k===CK)+'">'+esc(c.t)+'<small>'+c.items.length+'</small></button>'}).join('')}).join('');
    var items=c?c.items.map(function(it,i){
      if(it.primaryKey!==c.k)return linkedItem(it);
      return '<div class="ir'+(it.gizli?' hid':'')+'"><img src="'+esc(T.img(it.img)||T.img(c.img))+'" alt="" loading="lazy" data-it="'+i+'" data-op="edit"><span class="nm" data-it="'+i+'" data-op="edit"><b>'+esc(it.n)+(it.gizli?' <span class="pill red">Gizli</span>':'')+(it.satisaKapali?' <span class="pill red">Satışa kapalı</span>':'')+'</b><small>'+esc(TachCustomer.subtitle(it)||it.d||'')+(it.ekKategori&&it.ekKategori.length?' · +'+it.ekKategori.length+' kategori':'')+(it.kcal?' · '+esc(it.kcal)+' kcal':'')+'</small></span>'+
      (it.variants&&it.variants.length?'<button class="btn o s" data-it="'+i+'" data-op="edit">'+it.variants.length+' seçenek</button>':'<input inputmode="decimal" value="'+esc(it.p)+'" placeholder="Fiyat" aria-label="'+esc(it.n)+' fiyatı" data-price="'+i+'">')+
      '<span class="ops"><button data-it="'+i+'" data-op="edit" aria-label="Düzenle">'+ic('edit')+'<span>Düzenle</span></button><button data-it="'+i+'" data-op="hide" class="'+(it.gizli?'on':'')+'" aria-label="'+(it.gizli?'Menüde göster':'Menüde gizle')+'">'+ic(it.gizli?'eyeoff':'eye')+'<span>'+(it.gizli?'Göster':'Gizle')+'</span></button><button data-it="'+i+'" data-op="feat" class="'+(isFeat(it.id)?'on':'')+'" aria-label="Öne çıkar">'+ic('star')+'</button><button data-it="'+i+'" data-op="up" aria-label="Yukarı taşı">'+ic('up')+'</button><button data-it="'+i+'" data-op="down" aria-label="Aşağı taşı">'+ic('down')+'</button><button data-it="'+i+'" data-op="del" class="dl" aria-label="Sil">'+ic('trash')+'</button></span></div>'}).join(''):'';
    var csel='<select id="csel" aria-label="Kategori seç">'+MN.gr.map(function(g){var cs=views.filter(function(x){return x.g===g.k});return cs.length?'<optgroup label="'+esc(g.t)+'">'+cs.map(function(x){return '<option value="'+esc(x.k)+'"'+(x.k===CK?' selected':'')+'>'+esc(x.t)+' ('+x.items.length+')'+(x.gizli?' · gizli':'')+'</option>'}).join('')+'</optgroup>':''}).join('')+'</select>';
    el.innerHTML=head('Menü','<span class="saved" id="svd">Kaydedildi ✓</span><button class="btn o s" data-brands>Markalar</button><a class="btn o s" href="/tach/" target="_blank" rel="noopener">Menüyü önizle</a>')+
      '<div class="catalog-tools"><input type="search" id="catalog-search" placeholder="Ürün, marka veya kategori ara" aria-label="Tüm menüde ara"><button class="btn o s" id="catalog-download">Menüyü CSV indir</button></div>'+
      '<div class="card" id="catalog-results" hidden></div>'+
      '<div class="cbar">'+csel+'<div class="bt"><button class="btn s" data-newit'+(c?'':' disabled')+'>+ Ürün ekle</button><button class="btn o s" data-newcat>+ Kategori</button><button class="btn o s" data-newgr>+ Bölüm</button></div></div>'+
      '<div class="ed"><details class="trw" id="trw"><summary>Kategoriler ve bölümler (sıra, ad, silme)</summary><div class="tree">'+tree+'<div style="display:grid;gap:8px;margin-top:14px"><button class="btn s" data-newcat>+ Yeni kategori</button><button class="btn o s" data-newgr>+ Yeni bölüm</button></div></div></details>'+
      '<div class="pane">'+(c?'<div class="ch"><img src="'+esc(T.img(c.img))+'" alt=""><div style="flex:1;min-width:180px"><h3>'+esc(c.t)+'</h3><div class="mut" style="font-size:13px">'+esc(c.s||'')+(c.gizli?' · <b style="color:#ffb3a3">Menüde gizli</b>':'')+'</div></div><button class="btn o s" data-catedit>Kategoriyi düzenle</button><button class="btn s" data-newit>+ Ürün ekle</button></div>'+
       '<p class="mut">Fiyat, alandan çıkınca kaydedilir. Seçenek fiyatlarını ürünün düzenleme ekranında değiştirin.</p>'+(items||'<div class="empty">Bu kategoride ürün yok.</div>')+'<button class="btn" data-newit style="width:100%;margin-top:14px">+ '+esc(c.t)+' kategorisine ürün ekle</button>':'<div class="empty">Kategori yok. "+ Kategori" ile ekleyin.</div>')+'</div></div>';
    catalogTools(views);
    var tw=$('#trw');if(tw&&matchMedia('(min-width:1000px)').matches)tw.open=true;
    var cs=$('#csel');if(cs)cs.onchange=function(){CK=cs.value;draw()}};
  document.addEventListener('change',function(e){
    var field=e.target.closest('[data-price]');
    if(!field||ROLE!=='yonetim'||VIEW!=='menu')return;
    var c=catBy(CK),item=c&&c.items[Number(field.dataset.price)];
    if(!item)return;
    try{item.p=editPrice(field.value);field.value=item.p;saveMenu()}
    catch(err){field.value=item.p;toast(err.message)}
  });
  document.addEventListener('click',function(e){if(ROLE!=='yonetim'||VIEW!=='menu'||$('#md').classList.contains('on'))return;
    if(e.target.closest('[data-brands]')){brandList();return}
    var linked=e.target.closest('[data-linked]');
    if(linked){
      var source=catBy(linked.dataset.source),index=source.items.findIndex(function(item){return String(item.id)===linked.dataset.linked});
      if(index>=0)itemForm(source,index);
      return;
    }
    var ck=e.target.closest('[data-ck]');if(ck){CK=ck.getAttribute('data-ck');draw();if(!matchMedia('(min-width:1000px)').matches){var p=$('.pane');if(p)scrollTo({top:scrollY+p.getBoundingClientRect().top-10})}return}
    var c=catBy(CK),o=e.target.closest('[data-op]');
    if(o){var i=+o.getAttribute('data-it'),it=c.items[i],op=o.getAttribute('data-op');
      if(op==='hide'){it.gizli=!it.gizli;if(!it.gizli)delete it.gizli;toast(it.gizli?'Ürün menüde gizlendi':'Ürün tekrar menüde')}
      else if(op==='up'&&i>0)c.items.splice(i-1,0,c.items.splice(i,1)[0]);
      else if(op==='down'&&i<c.items.length-1)c.items.splice(i+1,0,c.items.splice(i,1)[0]);
      else if(op==='feat'){MN.feat=MN.feat||[];if(isFeat(it.id))MN.feat=MN.feat.filter(function(f){return f.id!==it.id});else{var t=prompt('Öne çıkan kartta üstte yazacak kısa etiket (örn. "En çok sevilen"):','Öne çıkan');if(t===null)return;MN.feat.push({id:it.id,t:t.trim()||'Öne çıkan'})}}
      else if(op==='edit'){itemForm(c,i);return}
      else if(op==='del'){if(!confirm('"'+it.n+'" menüden tamamen silinsin mi? (Geçici kaldırmak için "Gizle" kullanın.)'))return;c.items.splice(i,1);MN.feat=(MN.feat||[]).filter(function(f){return f.id!==it.id});toast('Ürün silindi')}
      saveMenu();draw();return}
    if(e.target.closest('[data-newit]')){if(c)itemForm(c,-1);return}
    if(e.target.closest('[data-catedit]')){catForm(c);return}
    if(e.target.closest('[data-newcat]')){if(MN.gr.length)catForm(null);else toast('Önce bir bölüm ekleyin.');return}
    if(e.target.closest('[data-newgr]')){var n=prompt('Yeni bölümün adı (örn. "Kokteyller", "Paket Menüler"):');if(n&&n.trim()){MN.gr.push({k:'g'+TDB.uid().slice(-5),t:n.trim()});saveMenu();draw();toast('Bölüm eklendi. Şimdi içine kategori ekleyin.')}return}
    var gu=e.target.closest('[data-gup]');if(gu){var gi=+gu.getAttribute('data-gup');if(gi>0){MN.gr.splice(gi-1,0,MN.gr.splice(gi,1)[0]);saveMenu();draw()}return}
    var ge=e.target.closest('[data-gedit]');if(ge){var g=MN.gr[+ge.getAttribute('data-gedit')],cnt=MN.cats.filter(function(c){return c.g===g.k}).length;
      var nn=prompt('Bölüm adı'+(cnt?'':' (boş bırakıp Tamam derseniz bölüm silinir)')+':',g.t);if(nn===null)return;
      if(!nn.trim()){if(cnt){alert('İçinde kategori olan bölüm silinemez. Önce kategorileri başka bölüme taşıyın.');return}MN.gr=MN.gr.filter(function(x){return x!==g})}else g.t=nn.trim();saveMenu();draw()}});

  function photoField(cur){var src=T.img(cur);return '<div class="ph"><img id="phv"'+(src?' src="'+esc(src)+'"':' style="visibility:hidden"')+' alt=""><div><input type="file" accept="image/*" id="phf" aria-label="Fotoğraf seç" style="min-height:0;padding:8px"><div class="mut">Telefon fotoğrafı otomatik küçültülür.</div></div></div>'}
  async function readPhoto(form){
    var field=$('#phf',form),file=field&&field.files[0];
    return file?{id:TDB.uid(),u:await T.shrink(file,720)}:null;
  }
  function bindPhoto(){
    var f=$('#phf'),preview=$('#phv');
    if(f)f.onchange=function(){
      var file=f.files[0];
      if(!file)return;
      T.shrink(file,720).then(function(u){
        if(preview.isConnected&&f.files[0]===file){preview.src=u;preview.style.visibility=''}
      },function(){if(f.isConnected)toast('Fotoğraf açılamadı. JPG, PNG veya WebP deneyin.')});
    };
  }

  function variantRow(variant,index){
    var addon=variant.kind==='addon';
    return '<div class="variant-row" data-variant-row data-original="'+index+'" data-kind="'+(addon?'addon':'standard')+'">'+
      '<div class="variant-row-title"><b>'+(addon?'Ek seçenek':'Porsiyon')+'</b><button type="button" class="btn r s" data-variant-remove>Kaldır</button></div>'+
      '<label class="f"><span>Seçenek adı</span><input data-variant-label required maxlength="80" value="'+esc(variant.label||'')+'"></label>'+
      '<div class="two"><label class="f"><span>Normal fiyat (₺)</span><input data-variant-price inputmode="decimal" required value="'+esc(variant.amount)+'"></label>'+
      '<label class="f"><span>İndirimli fiyat (₺)</span><input data-variant-sale inputmode="decimal" value="'+esc(variant.saleAmount)+'"></label></div></div>';
  }
  function readVariants(form,original){
    var variants=$$('[data-variant-row]',form).map(function(row){
      var label=$('[data-variant-label]',row).value.trim();
      var amount=editPrice($('[data-variant-price]',row).value);
      var sale=editPrice($('[data-variant-sale]',row).value);
      if(!label||!amount)throw Error('Her seçenek için ad ve normal fiyat girin.');
      if(sale&&num(sale)>=num(amount))throw Error('İndirimli fiyat normal fiyattan düşük olmalı.');
      var existing=row.dataset.original===''?null:original[Number(row.dataset.original)];
      var variant=Object.assign({},existing||{id:TDB.uid(),kind:row.dataset.kind},{label:label,amount:num(amount)});
      if(sale)variant.saleAmount=num(sale);else delete variant.saleAmount;
      return variant;
    });
    if(variants.length&&!variants.some(function(v){return v.kind!=='addon'}))throw Error('En az bir porsiyon ekleyin veya ek seçenekleri kaldırın.');
    return variants;
  }
  function itemForm(c,i){var it=i>-1?c.items[i]:{n:'',d:'',p:'',tags:[]},tg=it.tags||[],variants=Array.isArray(it.variants)?it.variants:[];
    var featured=MN.feat||[],rank=featured.findIndex(function(f){return f.id===it.id});
    modal('<div class="mh"><h3>'+(i>-1?'Ürünü düzenle':'Yeni ürün · '+esc(c.t))+'</h3><button class="x" data-close aria-label="Kapat">×</button></div><form id="itf">'+
      '<label class="f"><span>Ürün adı</span><input name="n" required maxlength="80" value="'+esc(it.n)+'"></label>'+
      '<label class="f"><span>Alt başlık (isteğe bağlı)</span><input name="altBaslik" maxlength="80" value="'+esc(it.altBaslik)+'"></label>'+
      '<div class="two"><label class="f"><span>Öne çıkanlar sırası</span><select name="sira"><option value="">Vitrinde gösterme</option>'+
      Array.from({length:featured.length+(rank<0?1:0)},function(_,j){return '<option value="'+(j+1)+'"'+(rank===j?' selected':'')+'>'+(j+1)+'. sırada</option>'}).join('')+
      '</select></label><label class="f"><span>Vitrin etiketi</span><input name="etiket" maxlength="42" placeholder="Öne çıkan" value="'+esc(featured[rank]?.t)+'"></label></div>'+
      '<label class="f"><span>Açıklama</span><textarea name="d" maxlength="240">'+esc(it.d||'')+'</textarea></label>'+
      '<div class="two"><label class="f" data-base-price><span>Fiyat (₺) · boşsa "Fiyat sorunuz"</span><input name="p" inputmode="decimal" value="'+esc(it.p||'')+'"></label><label class="f"><span>Kalori (kcal) · isteğe bağlı</span><input name="kcal" inputmode="numeric" maxlength="6" value="'+esc(it.kcal||'')+'"></label></div>'+
      '<fieldset class="variant-prices"><legend>Fiyat seçenekleri</legend><div data-variant-rows>'+variants.map(variantRow).join('')+'</div>'+
      '<div class="variant-actions"><button type="button" class="btn o s" data-variant-add="standard">+ Porsiyon ekle</button><button type="button" class="btn o s" data-variant-add="addon">+ Ek seçenek ekle</button></div></fieldset>'+
      '<label class="f"><span>Marka</span><select name="markaId"><option value="">Marka yok</option>'+(MN.markalar||[]).map(function(b){return '<option value="'+esc(b.id)+'"'+(b.id===it.markaId?' selected':'')+'>'+esc(b.ad)+'</option>'}).join('')+'</select></label>'+
      '<label class="f"><span>Ana kategori</span><select name="cat">'+MN.cats.map(function(x){return '<option value="'+esc(x.k)+'"'+(x.k===c.k?' selected':'')+'>'+esc(x.t)+'</option>'}).join('')+'</select></label>'+
      '<details style="margin-bottom:14px"><summary style="cursor:pointer;color:var(--gold2);font-weight:700">Ek kategoriler <span data-extra-count></span></summary>'+
      '<p class="mut">Her kategoride aynı ürün ve fiyat gösterilir. Gizlilik ve hazırlık istasyonu ana kategoriye bağlıdır.</p>'+
      '<div class="tg">'+MN.cats.map(function(x){return '<label class="chk"><input type="checkbox" name="ekKategori" value="'+esc(x.k)+'"'+
        ((it.ekKategori||[]).includes(x.k)?' checked':'')+'>'+esc(x.t)+(x.gizli?' · Gizli':'')+'</label>'}).join('')+'</div></details>'+
      '<div class="f"><span class="mut" style="font-size:12.5px;font-weight:700">Etiketler</span><div class="tg">'+[['g','Şefin önerisi'],['v','Vejetaryen'],['h','Acı'],['y','Yeni']].map(function(t){return '<label class="chk"><input type="checkbox" name="tag" value="'+t[0]+'"'+(tg.indexOf(t[0])>-1?' checked':'')+'>'+t[1]+'</label>'}).join('')+'</div></div>'+
      '<div class="f"><span class="mut" style="font-size:12.5px;font-weight:700;display:block;margin-bottom:6px">Fotoğraf</span>'+photoField(it.img)+'</div>'+
      '<label class="chk"><input type="checkbox" name="satisaKapali"'+(it.satisaKapali?' checked':'')+'>Satışa kapat (menüde görünür)</label>'+
      '<label class="chk" style="margin-bottom:14px"><input type="checkbox" name="gizli"'+(it.gizli?' checked':'')+'>Menüde gizle</label>'+
      '<div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:space-between">'+(i>-1?'<button type="button" class="btn r" id="itdel">Ürünü sil</button>':'<span></span>')+'<button type="submit" class="btn">Kaydet</button></div></form>',true);
    bindPhoto();
    var form=$('#itf'),rows=$('[data-variant-rows]',form),baseLabel=$('[data-base-price]',form);
    function extraCategories(){
      var count=0;
      $$('[name=ekKategori]',form).forEach(function(field){
        field.disabled=field.value===form.cat.value;
        field.parentElement.hidden=field.disabled;
        if(field.disabled)field.checked=false;
        if(field.checked)count++;
      });
      $('[data-extra-count]',form).textContent=count?'('+count+')':'';
    }
    extraCategories();
    form.addEventListener('change',function(e){if(e.target.matches('[name=cat],[name=ekKategori]'))extraCategories()});
    function toggleBasePrice(){
      var hasRows=!!rows.firstElementChild;
      baseLabel.hidden=hasRows;
      form.p.disabled=hasRows;
    }
    toggleBasePrice();
    $('.variant-prices',form).addEventListener('click',function(e){
      var add=e.target.closest('[data-variant-add]'),remove=e.target.closest('[data-variant-remove]');
      if(add){
        var kind=add.dataset.variantAdd;
        var initialPrice=kind==='standard'&&!$('[data-kind="standard"]',rows)?form.p.value:'';
        rows.insertAdjacentHTML('beforeend',variantRow({kind:kind,amount:initialPrice},''));
        toggleBasePrice();
        $('[data-variant-label]',rows.lastElementChild).focus();
      }
      if(remove){
        var row=remove.closest('[data-variant-row]'),neighbor=row.nextElementSibling||row.previousElementSibling;
        var kind=row.dataset.kind;
        row.remove();
        toggleBasePrice();
        var next=neighbor?$('[data-variant-label]',neighbor):$('[data-variant-add="'+kind+'"]',form);
        next.focus();
      }
    });
    $('#itdel')&&($('#itdel').onclick=function(){if(!confirm('"'+it.n+'" menüden tamamen silinsin mi?'))return;c.items.splice(i,1);MN.feat=(MN.feat||[]).filter(function(f){return f.id!==it.id});saveMenu();closeModal();draw()});
    form.onsubmit=function(e){e.preventDefault();var f=e.target,btn=$('button[type="submit"]',f);
      act(btn,async function(){
        var name=f.n.value.trim();
        if(!name)throw Error('Ürün adı boş bırakılamaz.');
        var to=catBy(f.cat.value);
        if(!to)throw Error('Kategori bulunamadı.');
        var nextVariants=readVariants(f,variants);
        var price=nextVariants.length?'':editPrice(f.p.value);
        var img=await readPhoto(f);
        if(!f.isConnected)return;
        var o=i>-1?it:{id:'u'+TDB.uid()};o.n=name;o.d=f.d.value.trim();o.p=price;
        MN.feat=featured.filter(function(entry){return entry.id!==o.id});
        if(f.sira.value)MN.feat.splice(Number(f.sira.value)-1,0,{id:o.id,t:f.etiket.value.trim()||'Öne çıkan'});
        var links=$$('[name=ekKategori]:checked',f).map(function(x){return x.value}).filter(function(k){return k!==to.k&&catBy(k)});
        if(links.length)o.ekKategori=links;else delete o.ekKategori;
        if(f.markaId.value)o.markaId=f.markaId.value;else delete o.markaId;
        var altBaslik=f.altBaslik.value.trim();if(altBaslik)o.altBaslik=altBaslik;else delete o.altBaslik;
        if(f.satisaKapali.checked)o.satisaKapali=true;else delete o.satisaKapali;
        if(nextVariants.length){
          o.variants=nextVariants;
          var standard=nextVariants.filter(function(v){return v.kind!=='addon'});
          o.p=String(Math.min.apply(null,standard.map(function(v){return v.saleAmount||v.amount}))).replace('.',',');
        }else delete o.variants;
        var kc=f.kcal.value.replace(/\D/g,'');if(kc)o.kcal=kc;else delete o.kcal;
        o.tags=$$('input[name=tag]:checked',f).map(function(x){return x.value});if(!o.tags.length)delete o.tags;
        if(img)o.img='db:'+img.id;if(!o.img)o.img=to.img;
        if(f.gizli.checked)o.gizli=true;else delete o.gizli;
        if(i>-1&&to!==c){c.items.splice(i,1);to.items.push(o);CK=to.k}else if(i<0){to.items.push(o);CK=to.k}
        if(await saveMenu(img)){closeModal();draw();toast('Ürün kaydedildi')}
        else closeModal();
      });
    };
  }

  function catForm(c){var nw=!c;c=c||{t:'',s:'',g:(MN.gr[0]||{}).k,items:[]};
    modal('<div class="mh"><h3>'+(nw?'Yeni kategori':'Kategoriyi düzenle')+'</h3><button class="x" data-close aria-label="Kapat">×</button></div><form id="cf">'+
      '<label class="f"><span>Kategori adı</span><input name="t" required maxlength="60" value="'+esc(c.t)+'"></label>'+
      '<label class="f"><span>Alt başlık (isteğe bağlı)</span><input name="s" maxlength="80" value="'+esc(c.s||'')+'"></label>'+
      '<label class="f"><span>Bölüm</span><select name="g">'+MN.gr.map(function(g){return '<option value="'+esc(g.k)+'"'+(g.k===c.g?' selected':'')+'>'+esc(g.t)+'</option>'}).join('')+'</select></label>'+
      '<label class="f"><span>Hazırlık istasyonu</span><select name="istasyon">'+[['','Bölüme göre otomatik'],['mutfak','Mutfak'],['bar','Bar'],['yok','Hazırlık fişi açma']].map(function(option){return '<option value="'+option[0]+'"'+((c.istasyon||'')===option[0]?' selected':'')+'>'+option[1]+'</option>'}).join('')+'</select></label>'+
      '<div class="f"><span class="mut" style="font-size:12.5px;font-weight:700;display:block;margin-bottom:6px">Kategori fotoğrafı</span>'+photoField(c.img)+'</div>'+
      (nw?'':'<label class="chk"><input type="checkbox" name="gizli"'+(c.gizli?' checked':'')+'>Kategoriyi menüde gizle</label><div style="display:flex;gap:8px;margin:10px 0 14px"><button type="button" class="btn o s" data-cmv="-1">↑ Yukarı taşı</button><button type="button" class="btn o s" data-cmv="1">↓ Aşağı taşı</button></div>')+
      '<div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:space-between">'+(nw?'<span></span>':'<button type="button" class="btn r" id="cdel">Kategoriyi sil</button>')+'<button type="submit" class="btn">Kaydet</button></div></form>',true);
    bindPhoto();
    $$('[data-cmv]').forEach(function(b){b.onclick=function(){var i=MN.cats.indexOf(c),j=i+ +b.getAttribute('data-cmv');if(j<0||j>=MN.cats.length)return;MN.cats.splice(j,0,MN.cats.splice(i,1)[0]);saveMenu();toast('Sıra değişti')}});
    $('#cdel')&&($('#cdel').onclick=function(){
      if(c.items.some(function(item){return item.ekKategori&&item.ekKategori.length})){
        alert('Bu kategoride başka kategorilere bağlı ürünler var. Önce ana kategorilerini değiştirin veya ek kategori bağlantılarını kaldırın.');return;
      }
      if(!confirm('"'+c.t+'" ve içindeki '+c.items.length+' ürün silinsin mi?'))return;
      var ids=new Set(c.items.map(function(i){return i.id}));
      MN.feat=(MN.feat||[]).filter(function(f){return !ids.has(f.id)});
      MN.cats.forEach(function(x){x.items.forEach(function(item){
        if(!Array.isArray(item.ekKategori))return;
        item.ekKategori=item.ekKategori.filter(function(k){return k!==c.k});
        if(!item.ekKategori.length)delete item.ekKategori;
      })});
      MN.cats=MN.cats.filter(function(x){return x!==c});saveMenu();closeModal();CK=null;draw();
    });
    $('#cf').onsubmit=function(e){e.preventDefault();var f=e.target,btn=f.querySelector('button[type=submit]');
      act(btn,async function(){
      var name=f.t.value.trim();
      if(!name||!MN.gr.some(function(g){return g.k===f.g.value}))throw Error('Kategori adı ve bölüm gerekli.');
      var img=await readPhoto(f);
      if(!f.isConnected)return;
      c.t=name;c.s=f.s.value.trim();c.g=f.g.value;if(img)c.img='db:'+img.id;if(!c.img)c.img='/onizleme/tach/logo.png';
      if(f.istasyon.value)c.istasyon=f.istasyon.value;else delete c.istasyon;
      if(!nw){if(f.gizli.checked)c.gizli=true;else delete c.gizli}
      if(nw){var k=slug(c.t),n=k,j=2;while(catBy(n))n=k+'-'+(j++);c.k=n;MN.cats.push(c);CK=c.k}
      if(await saveMenu(img)){closeModal();draw();toast(nw?'Kategori eklendi':'Kategori kaydedildi')}
      else closeModal();
      });
    };
  }

  /* ---------- KAMPANYA & DUYURU ---------- */
  function kampanyalar(ayar){
    return Array.isArray(ayar.kampanyalar)?ayar.kampanyalar:ayar.kampanya?[ayar.kampanya]:[];
  }
  V.kampanya=function(el){
    var D=AY.duyuru||{};
    el.innerHTML=head('Kampanya & duyuru','<a class="btn o s" href="/tach/" target="_blank" rel="noopener">Menüde gör</a>')+
      '<div class="card" id="campaign-editor"></div>'+
      '<div class="card"><h3>Duyuru şeridi</h3><p class="mut" style="margin:0 0 12px;font-size:13.5px">Menünün en üstünde ince altın şerit olarak görünür.</p><form id="df">'+
      '<label class="chk" style="margin-bottom:10px"><input type="checkbox" name="aktif"'+(!D.metin||D.aktif!==false?' checked':'')+'>Duyuru yayında</label>'+
      '<div class="two"><label class="f"><span>Duyuru metni</span><input name="metin" maxlength="90" value="'+esc(D.metin||'')+'" placeholder="Örn. Cumartesi akşamı canlı müzik · 21:00"></label><label class="f"><span>Bitiş tarihi (isteğe bağlı)</span><input type="date" name="bitis" value="'+esc(D.bitis||'')+'"></label></div>'+
      '<div style="display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap"><button type="button" class="btn r s" id="ddel">Duyuruyu kaldır</button><button class="btn">Kaydet ve yayınla</button></div></form></div>';
    var editor=$('#campaign-editor');
    function edit(index){
      var list=kampanyalar(AY),current=list[index]||{},creating=!list[index];
      var linked=new Set((current.urunler||(current.urun?[current.urun]:[])).map(String)),seen=new Set();
      var choices=MN.cats.map(function(c){
        return c.items.map(function(i){
          var id=String(i.id);
          if(seen.has(id))return '';
          seen.add(id);
          return '<label class="chk"><input type="checkbox" name="urun" style="flex-shrink:0" value="'+esc(id)+'"'+(linked.has(id)?' checked':'')+'><span>'+esc(i.n)+' <small class="mut">· '+esc(c.t)+(c.gizli||i.gizli?' · Gizli':i.satisaKapali?' · Satışa kapalı':'')+'</small></span></label>';
        }).join('');
      }).join('');
      linked.forEach(function(id){
        if(!seen.has(id))choices='<label class="chk"><input type="checkbox" name="urun" value="'+esc(id)+'" checked>Menüden silinen ürün · Bağı kaldırmak için işareti kaldırın</label>'+choices;
      });
      editor.innerHTML='<div class="top"><h3 style="margin:0">Kampanyalar</h3><button class="btn o s" id="knew">+ Yeni kampanya</button></div>'+
        (list.length?'<label class="f"><span>Düzenlenecek kampanya</span><select id="kselect">'+list.map(function(k,j){
          return '<option value="'+j+'"'+(index===j?' selected':'')+'>'+esc(k.baslik||'Başlıksız')+' · '+(k.aktif===false?'Kapalı':T.live(k)?'Yayında':'Süresi doldu')+'</option>';
        }).join('')+(creating?'<option value="-1" selected>Yeni kampanya</option>':'')+'</select></label>':'')+
        '<p class="mut" style="font-size:13.5px">Aktif kampanyalar QR menü açıldığında tek pencerede görünür. İndirimli fiyatları Menü bölümünden belirleyin.</p><form id="kf">'+
        '<label class="chk" style="margin-bottom:10px"><input type="checkbox" name="aktif"'+(current.aktif!==false?' checked':'')+'>Kampanya yayında</label>'+
        '<label class="f"><span>Başlık</span><input name="baslik" maxlength="60" required value="'+esc(current.baslik)+'" placeholder="Örn. İkindi menüsü"></label>'+
        '<label class="f"><span>Açıklama</span><textarea name="metin" maxlength="220" placeholder="Örn. Hafta içi 14.00 ile 17.00 arasında geçerli.">'+esc(current.metin)+'</textarea></label>'+
        '<label class="f"><span>Bitiş tarihi (isteğe bağlı)</span><input type="date" name="bitis" value="'+esc(current.bitis)+'"></label>'+
        '<details style="margin:12px 0"><summary style="cursor:pointer">Bağlı ürünler · <span id="kcount"></span></summary>'+
        '<p class="mut" style="font-size:13px">QR menüde yalnızca görünür ve satışa açık ürünler listelenir. Bağlı ürünlerin hiçbiri gösterilemiyorsa kampanya da gizlenir.</p>'+
        '<input type="search" id="ksearch" aria-label="Kampanya ürünü ara" placeholder="Ürün veya kategori ara">'+
        '<div id="kchoices" style="max-height:220px;overflow:auto;margin-top:6px">'+choices+'<p class="mut" hidden>Ürün bulunamadı.</p></div></details>'+
        '<div style="margin-bottom:12px"><span class="mut" style="font-size:12.5px;font-weight:700;display:block;margin-bottom:6px">Fotoğraf</span>'+photoField(current.img)+
        (current.img?'<label class="chk"><input type="checkbox" name="removeImage">Mevcut fotoğrafı kaldır</label>':'')+'</div>'+
        '<div style="display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap">'+(creating?'':'<button type="button" class="btn r s" id="kdel">Kampanyayı kaldır</button>')+
        '<button type="submit" class="btn">Kampanyayı kaydet</button></div></form>';
      bindPhoto();
      var form=$('#kf'),rows=$$('#kchoices label');
      function selection(){return $$('input[name="urun"]:checked',form).map(function(box){return box.value})}
      function count(){$('#kcount').textContent=selection().length+' seçili'}
      count();
      $('#kchoices').onchange=count;
      $('#ksearch').oninput=function(){
        var query=TachCustomer.searchText(this.value);
        rows.forEach(function(row){row.hidden=!TachCustomer.matches(TachCustomer.searchText(row.textContent),query)});
        $('#kchoices p').hidden=rows.some(function(row){return !row.hidden});
      };
      $('#knew').onclick=function(){edit(-1);$('#kf [name="baslik"]').focus()};
      if(list.length)$('#kselect').onchange=function(){edit(Number(this.value))};
      function save(k,img){
        return TDB.batch(function(tx){
          var settings=tx.get('ayar','main')||{},next=kampanyalar(settings).slice();
          if(JSON.stringify(next)!==JSON.stringify(list))throw Error('Kampanyalar değişti. Bölümü yeniden açın.');
          if(img)tx.set('img',img.id,{u:img.u,t:Date.now()});
          if(creating)next.push(k);
          else if(k)next[index]=k;
          else next.splice(index,1);
          settings.kampanyalar=next;
          settings.kampanya=next[0]||null;
          tx.set('ayar','main',settings);
        });
      }
      form.onsubmit=function(e){
        e.preventDefault();
        act($('button[type="submit"]',form),async function(){
          var ids=selection();
          var k={id:TDB.uid(),aktif:form.aktif.checked,baslik:form.baslik.value.trim(),metin:form.metin.value.trim(),urunler:ids,urun:ids[0]||'',bitis:form.bitis.value,img:form.removeImage?.checked?'':current.img||''};
          if(!k.baslik)throw Error('Kampanya başlığı yazın.');
          var img=await readPhoto(form);
          if(img)k.img='db:'+img.id;
          await save(k,img);
        },function(){toast('Kampanya kaydedildi');if(form.isConnected)edit(creating?list.length:index)});
      };
      if(!creating)$('#kdel').onclick=function(){
        if(confirm('Kampanya kaldırılsın mı?'))act(this,function(){return save(null)},function(){toast('Kampanya kaldırıldı');if(form.isConnected)edit(0)});
      };
    }
    edit(0);
    $('#df').onsubmit=function(e){
      e.preventDefault();
      var f=e.target,button=$('button:not([type])',f);
      act(button,function(){
        var message=f.metin.value.trim();
        if(f.aktif.checked&&!message)throw Error('Duyuru metni yazın.');
        return TDB.update('ayar','main',{duyuru:{id:TDB.uid(),aktif:f.aktif.checked,metin:message,bitis:f.bitis.value}});
      },function(){toast('Duyuru kaydedildi');draw()});
    };
    $('#ddel').onclick=function(){var b=this;if(confirm('Duyuru kaldırılsın mı?'))act(b,function(){return TDB.update('ayar','main',{duyuru:null})},function(){toast('Duyuru kaldırıldı');draw()})};
  };

  /* ---------- GÜN SONU ---------- */
  var reportSequence=0,reportRange=null;
  var dayFormat=new Intl.DateTimeFormat('tr-TR',{timeZone:'Europe/Istanbul',year:'numeric',month:'2-digit',day:'2-digit'});
  function day(t){
    var time=Number(t);
    if(!Number.isFinite(time)||time<=0||time>8640000000000000)return '';
    var date=Object.create(null);
    dayFormat.formatToParts(time).forEach(function(part){date[part.type]=part.value});
    return date.year+'-'+date.month+'-'+date.day;
  }
  function showDay(key){return key?key.split('-').reverse().join('.'):''}
  function pastDay(today,days){
    return new Date(Date.parse(today+'T00:00:00Z')-days*86400000).toISOString().slice(0,10);
  }
  function csvCell(value){
    var text=String(value==null?'':value);
    if(/^[\s\u0000-\u001f\u007f-\u009f\u200b]*[=+\-@\t\r\n＝＋－＠]/.test(text))text="'"+text;
    return '"'+text.replace(/"/g,'""')+'"';
  }
  function reportCsv(range,result){
    var money=function(value){return (value/100).toFixed(2).replace('.',',')};
    var rows=[['Kayıt türü','İstanbul tarihi','İstanbul saati','Kayıt','Ödeme türü','Ürün','Adet',
      'Masa tahsilatı (TL)','Kapanan adisyon toplamı (TL)','Kapanan adisyon ödenen (TL)','Teslim edilen web siparişi (TL)','Açık bakiye (TL)']];
    result.payments.forEach(function(p){
      rows.push(['Masa tahsilatı',p.date,T.saat(p.time),p.table,p.method,'','',money(p.amount)]);
    });
    result.closed.forEach(function(g){
      rows.push(['Kapanan masa',day(g.kapanis),T.saat(g.kapanis),g.masa,'','','','',money(cents(g.toplam)),money(cents(g.odenen))]);
    });
    result.web.forEach(function(w){
      rows.push(['Web teslimi',day(w.t_teslim),T.saat(w.t_teslim),w.id,'','','','','','',money(cents(w.toplam))]);
    });
    result.products.forEach(function(row){rows.push(['Dönem ürün adedi','','','','',row[0],row[1]])});
    var now=Date.now();
    rows.push(['Anlık açık adisyon bakiyesi',day(now),T.saat(now),'','','','','','','','',money(result.due)]);
    downloadCsv(rows,'TACH-gun-sonu-'+range.start+'_'+range.end+'.csv');
  }
  function downloadCsv(rows,filename){
    var csv=rows.map(function(row){return Array.from({length:rows[0].length},function(_,field){return csvCell(row[field])}).join(';')});
    var file=new Blob(['\ufeff',csv.join('\r\n')+'\r\n'],{type:'text/csv;charset=utf-8'});
    var href=URL.createObjectURL(file),link=document.createElement('a');
    link.href=href;link.download=filename;
    document.body.appendChild(link);link.click();link.remove();
    setTimeout(function(){URL.revokeObjectURL(href)},1000);
  }
  V.gun=function(el){
    var request=++reportSequence,today=day(Date.now()),range=reportRange||{start:today,end:today};
    var form=$('#reportForm',el);
    if(!form){
      el.innerHTML=head('Gün sonu','<button class="btn o s" type="button" id="reportCsv" disabled>CSV indir</button><button class="btn o s" type="button" id="reportPrint" disabled>Yazdır</button>')+
        '<form id="reportForm" class="card report-controls" aria-label="Rapor tarih aralığı">'+
        '<label class="f"><span>Başlangıç</span><input name="start" type="date" required value="'+range.start+'"></label>'+
        '<label class="f"><span>Bitiş</span><input name="end" type="date" required value="'+range.end+'"></label>'+
        '<button class="btn" type="submit">Uygula</button><div class="report-presets" aria-label="Hazır dönemler">'+
        '<button class="btn o s" type="button" data-days="0">Bugün</button><button class="btn o s" type="button" data-days="1">Dün</button>'+
        '<button class="btn o s" type="button" data-days="6">Son 7 gün</button><button class="btn o s" type="button" data-days="month">Bu ay</button></div></form>'+
        '<div id="reportResult" aria-live="polite"></div>';
      form=$('#reportForm',el);
      var start=form.elements.start,end=form.elements.end;
      form.addEventListener('input',function(){end.setCustomValidity('')});
      form.addEventListener('submit',function(e){
        e.preventDefault();
        if(start.value>end.value){end.setCustomValidity('Bitiş tarihi başlangıçtan önce olamaz.');end.reportValidity();return;}
        reportRange={start:start.value,end:end.value};draw();
      });
      form.addEventListener('click',function(e){
        var button=e.target.closest('[data-days]');
        if(!button)return;
        var now=day(Date.now()),preset=button.dataset.days;
        start.value=preset==='month'?now.slice(0,8)+'01':pastDay(now,Number(preset));
        end.value=preset==='1'?start.value:now;
        end.setCustomValidity('');
        reportRange=preset==='0'?null:{start:start.value,end:end.value};draw();
      });
    }
    var content=$('#reportResult',el),download=$('#reportCsv',el),printer=$('#reportPrint',el);
    download.disabled=true;printer.disabled=true;
    content.setAttribute('aria-busy','true');
    if(!content.childNodes.length)content.innerHTML='<div class="empty">Yükleniyor…</div>';
    TDB.batch(function(tx){return {history:tx.all('gecmis'),open:tx.all('masa'),web:tx.all('web')}}).then(function(snapshot){
      if(VIEW!=='gun'||request!==reportSequence)return;
      function inRange(date){return date>=range.start&&date<=range.end}
      var history=snapshot.history,open=snapshot.open,payments=[];
      var closed=history.filter(function(g){return inRange(day(g.kapanis))}).sort(function(a,b){return b.kapanis-a.kapanis});
      var cash=0,card=0,other=0,due=0;
      open.forEach(function(bill){due+=balance(bill)});
      history.concat(open).forEach(function(bill){
        (bill.odemeler||[]).forEach(function(payment){
          var date=day(payment.t),amount=cents(payment.tutar);
          if(!inRange(date)||!amount)return;
          var method;
          if(payment.yontem==='kart'){card+=amount;method='Kart'}
          else if(payment.yontem==='nakit'){cash+=amount;method='Nakit'}
          else{other+=amount;method='Bilinmiyor'}
          payments.push({date:date,time:payment.t,table:payment.masa??bill.masa??bill.id,method:method,amount:amount});
        });
      });
      payments.sort(function(a,b){return b.time-a.time});
      var undated=0;
      var web=snapshot.web.filter(function(w){
        if(w.durum!=='teslim')return false;
        var date=day(w.t_teslim);
        if(!date){undated++;return false}
        return inRange(date);
      }).sort(function(a,b){return b.t_teslim-a.t_teslim});
      var webTotal=web.reduce(function(sum,w){return sum+cents(w.toplam)},0),top=new Map();
      function count(i){var q=Number(i.q);if(i.n&&Number.isSafeInteger(q)&&q>0)top.set(i.n,(top.get(i.n)||0)+q)}
      closed.forEach(function(g){(g.kalemler||[]).forEach(count)});
      web.forEach(function(w){(w.items||[]).forEach(count)});
      var products=Array.from(top).sort(function(a,b){return b[1]-a[1]||a[0].localeCompare(b[0],'tr')});
      var label=showDay(range.start)+(range.start===range.end?'':' – '+showDay(range.end));
      content.innerHTML='<p class="report-period"><strong>'+label+'</strong> <span class="mut">· İstanbul saati</span></p>'+
        '<div class="stat"><div><b>'+tl((cash+card+other)/100)+'</b><small>Dönem masa tahsilatı</small></div><div><b>'+tl(cash/100)+'</b><small>Nakit</small></div><div><b>'+tl(card/100)+'</b><small>Kart</small></div>'+
        (other?'<div><b>'+tl(other/100)+'</b><small>Ödeme türü bilinmiyor</small></div>':'')+
        '<div><b>'+tl(webTotal/100)+'</b><small>Web siparişi ('+web.length+' teslim)</small></div><div><b>'+closed.length+'</b><small>Kapanan masa</small></div><div><b>'+tl(due/100)+'</b><small>Anlık açık adisyon bakiyesi</small></div></div>'+
        '<div class="two"><div class="card"><h3>Kapanan masalar</h3>'+(closed.length?'<div class="report-table"><table><thead><tr><th scope="col">Masa</th><th scope="col">Kapanış</th><th scope="col">Toplam</th><th scope="col">Ödenen</th></tr></thead><tbody>'+closed.map(function(g){return '<tr><td>'+esc(g.masa)+'</td><td>'+showDay(day(g.kapanis))+' '+T.saat(g.kapanis)+'</td><td>'+tl(g.toplam)+'</td><td>'+tl(g.odenen)+(cents(g.odenen)<cents(g.toplam)?' <span class="pill red">eksik</span>':'')+'</td></tr>'}).join('')+'</tbody></table></div>':'<p class="mut">Bu dönemde kapanan masa yok.</p>')+'</div>'+
        '<div class="card"><h3>En çok satılan ürünler</h3><p class="mut">Kapanan masalar ve teslim edilen web siparişleri</p>'+(products.length?'<table><thead><tr><th scope="col">Ürün</th><th scope="col">Adet</th></tr></thead><tbody>'+products.slice(0,8).map(function(row){return '<tr><td>'+esc(row[0])+'</td><td>'+esc(row[1])+'</td></tr>'}).join('')+'</tbody></table>':'<p class="mut">Bu dönemde ürün kaydı yok.</p>')+'</div></div>'+
        (undated?'<p class="mut">Teslim tarihi bulunmayan '+undated+' eski web siparişi dönem toplamına alınmadı.</p>':'')+
        '<p class="mut">Masa tahsilatı ödeme tarihine göre hesaplanır. Web tutarı teslim kaydını gösterir. Anlık bakiye tarih aralığından bağımsızdır.</p>';
      content.removeAttribute('aria-busy');
      download.onclick=function(){reportCsv(range,{payments:payments,closed:closed,web:web,products:products,due:due})};
      printer.onclick=function(){print()};
      download.disabled=false;printer.disabled=false;
    }).catch(function(){
      if(VIEW!=='gun'||request!==reportSequence)return;
      content.textContent='Gün sonu kayıtları yüklenemedi.';
      content.removeAttribute('aria-busy');
    });
  };

  /* ---------- AYARLAR ---------- */
  function settingsSignature(settings){
    var a=T.ayarVars(settings);
    return JSON.stringify([a.masa,a.min,a.tel,a.wifiAg,a.wifi,a.web,a.paket,a.profil]);
  }
  V.ayar=function(el){var base=location.origin+'/tach/?masa=',profile=AY.profil||{},expected=settingsSignature(AY);
    el.innerHTML=head('Ayarlar')+'<div class="card"><h3>İşletme</h3><form id="af"><div class="two">'+
      '<label class="f"><span>Masa sayısı</span><input name="masa" type="number" min="1" max="200" required value="'+esc(AY.masa)+'"></label>'+
      '<label class="f"><span>Paket servis en az sipariş (₺, boş = sınır yok)</span><input name="min" inputmode="decimal" value="'+esc(AY.min||'')+'"></label>'+
      '<label class="f"><span>QR menü ve web telefonu</span><input name="tel" inputmode="tel" value="'+esc(AY.tel||'')+'"></label></div>'+
      '<h4>QR menüdeki işletme profili</h4><div class="two">'+
      '<label class="f"><span>Açık adres</span><input name="adres" maxlength="160" value="'+esc(profile.adres||'')+'"></label>'+
      [['instagram','Instagram'],['facebook','Facebook'],['youtube','YouTube'],['twitter','X / Twitter']].map(function(network){return '<label class="f"><span>'+network[1]+' profil bağlantısı</span><input type="url" name="'+network[0]+'" maxlength="220" value="'+esc(profile[network[0]]||'')+'"></label>'}).join('')+
      '<label class="f"><span>QR menü teması</span><select name="tema">'+[['bahce','Bahçe yeşili'],['gece','Gece mavisi'],['kahve','Kahve']].map(function(theme){return '<option value="'+theme[0]+'"'+(profile.tema===theme[0]?' selected':'')+'>'+theme[1]+'</option>'}).join('')+'</select></label></div>'+
      '<div class="f"><span>QR menü logosu</span>'+photoField(profile.logo||'/onizleme/tach/logo.png')+'</div>'+
      (profile.logo?'<label class="chk"><input type="checkbox" name="logoReset">Varsayılan logoya dön</label>':'')+
      '<p class="mut">Alan boş bırakılırsa menüdeki varsayılan adres, telefon ve Instagram bilgisi kullanılır.</p>'+
      '<p class="mut">Misafir Wi-Fi bilgileri QR menüde görünür.</p><div class="two">'+
      '<label class="f"><span>Misafir Wi-Fi ağ adı</span><input name="wifiAg" maxlength="32" autocomplete="off" autocapitalize="none" spellcheck="false" value="'+esc(AY.wifiAg||'')+'"></label>'+
      '<label class="f"><span>Misafir Wi-Fi şifresi</span><input name="wifi" maxlength="64" autocomplete="off" autocapitalize="none" spellcheck="false" value="'+esc(AY.wifi)+'"></label></div>'+
      '<label class="chk"><input type="checkbox" name="web"'+(AY.web?' checked':'')+'>Web sitesinden sipariş alınsın</label>'+
      '<label class="chk" style="margin-bottom:12px"><input type="checkbox" name="paket"'+(AY.paket!==false?' checked':'')+'>Paket servis (adrese teslim) açık</label>'+
      '<button class="btn">Kaydet</button></form></div><section class="card" id="crew"></section>'+
      '<div class="card"><h3>Masa QR bağlantıları</h3><p class="mut">Her masa için bağlı menü adresini açabilir veya kopyalayabilirsiniz.</p><div class="qr">'+Array.from({length:AY.masa},function(_,i){return '<div><a href="'+esc(base)+(i+1)+'" target="_blank" rel="noopener">Masa '+(i+1)+' menüsü</a></div>'}).join('')+'</div></div>'+
      (TDB.mode==='demo'?'<div class="card"><h3>Demo</h3><p class="mut" style="font-size:13.5px;margin:0 0 10px">Bu tarayıcıdaki tüm demo verisini (siparişler, masalar, menü değişiklikleri, kampanya) siler ve varsayılan menüye döner.</p><button class="btn r" id="rst">Demo verisini sıfırla</button></div>':'');
    bindPhoto();
    TachTeam.editor($('#crew'),act,toast);
    $('#af').onsubmit=function(e){
      e.preventDefault();
      var f=e.target,button=$('button',f);
      act(button,async function(){
        var tables=Number(f.masa.value),minimum=editPrice(f.min.value);
        if(!Number.isInteger(tables)||tables<1||tables>200)throw Error('Masa sayısı 1 ile 200 arasında olmalı.');
        var wifiAg=f.wifiAg.value.trim();
        if(new TextEncoder().encode(wifiAg).length>32)throw Error('Wi-Fi ağ adı UTF-8 olarak en fazla 32 bayt olmalı.');
        var tel=f.tel.value.trim(),details={adres:f.adres.value.trim(),tema:f.tema.value};
        if(tel&&!TachBusiness.phoneLink(tel))throw Error('Telefonu 0 ile veya +90 ülke koduyla girin.');
        ['instagram','facebook','youtube','twitter'].forEach(function(network){
          var value=f.elements[network].value.trim(),url=TachBusiness.socialUrl(value,network);
          if(value&&!url)throw Error('Geçerli bir '+network+' HTTPS profil bağlantısı girin.');
          details[network]=url;
        });
        var img=await readPhoto(f);
        return TDB.batch(function(tx){
          var current=tx.get('ayar','main')||{};
          if(settingsSignature(current)!==expected)throw Error('İşletme bilgileri değişti. Ayarları yeniden açın.');
          var nextProfile=Object.assign({},current.profil,details);
          if(f.elements.logoReset?.checked)delete nextProfile.logo;
          if(img){tx.set('img',img.id,{u:img.u});nextProfile.logo='db:'+img.id;}
          tx.set('ayar','main',Object.assign(current,{masa:tables,wifiAg:wifiAg,wifi:f.wifi.value.trim(),min:minimum?num(minimum):0,
            tel:tel,web:f.web.checked,paket:f.paket.checked,profil:nextProfile}));
        });
      },function(){toast('Ayarlar kaydedildi');draw()});
    };
    var r=$('#rst');
    if(r)r.onclick=function(){
      if(!confirm('Tüm demo verisi silinsin mi?'))return;
      act(r,function(){return TDB.reset()},function(){try{sessionStorage.removeItem(sessionKey)}catch(e){}location.reload()});
    };
  };

  var active=false;
  try{active=sessionStorage.getItem(sessionKey)==='1'}catch(e){}
  if(active&&TDB.mode==='demo'&&(role==='garson'||role==='yonetim'))enter(role,true);
})();
