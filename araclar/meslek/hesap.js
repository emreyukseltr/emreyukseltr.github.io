(function(){
  var D=document,q=function(s){return D.querySelector(s)},f=q('#hf'),P=PAKET,GN='fiyatı görüşmede netleşir';
  function sec(n){return [].filter.call(f.querySelectorAll('[name='+n+']'),function(i){return i.checked})}
  function ad(){return q('#isl').value.replace(/[<>\\{}|*]/g,'').replace(/\s+/g,' ').trim().slice(0,40)}
  function adi(i){return i.getAttribute('data-ad')}
  /* bağlantıdan gelen seçimler: ?s=1,3&e=a,c&m=ad */
  var U=new URLSearchParams(location.search);
  if(U.get('s')||U.get('e')){var S=(U.get('s')||'').split(','),E=(U.get('e')||'').split(',');[].forEach.call(f.querySelectorAll('[name=s]'),function(i){i.checked=S.indexOf(i.value)>=0});[].forEach.call(f.querySelectorAll('[name=e]'),function(i){i.checked=E.indexOf(i.value)>=0})}
  try{q('#isl').value=(U.get('m')||sessionStorage.getItem('ey-ad')||'').replace(/[<>\\{}|*]/g,'').slice(0,40)}catch(e){}
  function liste(e,L,c){e.textContent='';L.forEach(function(x){var li=D.createElement('li');if(c){[x,GN].forEach(function(t){var s=D.createElement('span');s.textContent=t;li.appendChild(s)})}else li.textContent=x;e.appendChild(li)})}
  function ciz(){
    var s=sec('s'),e=sec('e'),k=0;s.forEach(function(i){k=Math.max(k,+i.getAttribute('data-k'))});var p=P[k];
    q('#pa').textContent=p.a;q('#pf').textContent=p.f;q('#ps').textContent='Teslim: '+p.s;q('#pn').textContent=p.n;
    liste(q('#pl'),p.l);q('#ekb').hidden=!e.length;liste(q('#ekl'),e.map(adi),1);
    var a=ad(),t='Merhaba, '+(a?a+' için ':'')+'fiyat hesaplama sayfasından yazıyorum.\n\nPaket: '+p.a+' ('+p.f+', '+p.s+')'+(s.length?'\n\nSite şunları yapsın:\n'+s.map(function(i){return '• '+adi(i)}).join('\n'):'')+(e.length?'\n\nAyrıca:\n'+e.map(function(i){return '• '+adi(i)}).join('\n'):'')+'\n\nKesin teklifi yazabilir misiniz?';
    q('#hw').href='https://wa.me/905306284284?text='+encodeURIComponent(t);
    q('#hw2').textContent=p.f;
  }
  f.addEventListener('change',ciz);f.addEventListener('input',ciz);f.addEventListener('submit',function(e){e.preventDefault()});
  q('#isl').addEventListener('change',function(){try{ad()?sessionStorage.setItem('ey-ad',ad()):sessionStorage.removeItem('ey-ad')}catch(e){}});
  q('#hy').addEventListener('click',function(){print()});
  q('#hk').addEventListener('click',function(){var b=this,v=function(L){return L.map(function(i){return i.value}).join(',')},s=v(sec('s')),e=v(sec('e')),a=ad(),u='https://eystudios.com.tr/web-sitesi-fiyatlari?s='+(s||'0')+(e?'&e='+e:'')+(a?'&m='+encodeURIComponent(a):'');
    function ok(){b.textContent='Kopyalandı';setTimeout(function(){b.textContent='Bağlantıyı kopyalayın'},1800)}
    if(navigator.share&&matchMedia('(pointer:coarse)').matches)return navigator.share({url:u}).catch(function(){});
    navigator.clipboard?navigator.clipboard.writeText(u).then(ok,function(){prompt('',u)}):prompt('',u)});
  addEventListener('pageshow',ciz);ciz();
  /* telefondaki fiyat çubuğu açılışta kutuların üstünü örtmesin: ilk kaydırma ya da seçimle gelir */
  var M=q('.mt');function goster(){M.classList.remove('bekle');removeEventListener('scroll',kay);f.removeEventListener('change',goster)}
  function kay(){if(scrollY>24)goster()}
  M.classList.add('bekle');addEventListener('scroll',kay,{passive:true});f.addEventListener('change',goster);
})();
