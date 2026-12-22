/* Yasal sayfalar ve hata sayfası için ortak dil seçimi. Kurallar index.html'deki eyPick ile aynıdır. */
(function(){
  var AD={tr:'Türkçe',en:'English',de:'Deutsch',nl:'Nederlands',fr:'Français',es:'Español',pt:'Português',it:'Italiano',pl:'Polski',ro:'Română',sv:'Svenska',el:'Ελληνικά',bg:'Български',uk:'Українська',ru:'Русский',az:'Azərbaycanca',ar:'العربية',fa:'فارسی',zh:'简体中文',ja:'日本語'};
  var V='1',H=document.documentElement,A=Object.keys(AD);/* media/dil/yasal-*.js değişince V'yi artır */
  function pick(){
    var s=null,L,n,z='';
    try{s=localStorage.getItem('ey-lang')}catch(e){}
    if(AD[s])return s;
    if(/googlebot|google-inspectiontool|googleother|lighthouse|headlesschrome|bingbot|yandex\w*bot|applebot|duckduckbot|baiduspider|petalbot/i.test(navigator.userAgent))return'tr';
    L=[].slice.call(navigator.languages||[navigator.language||'tr']).map(function(x){return String(x).slice(0,2).toLowerCase()});n=L[0]||'tr';
    if(n==='ku')n='tr';
    if(!AD[n])n='en';
    try{z=Intl.DateTimeFormat().resolvedOptions().timeZone}catch(e){}
    return n==='en'&&(L.indexOf('tr')>=0||/Istanbul|Turkey/.test(z))?'tr':n;
  }
  function yon(l){H.lang=l;H.dir=l==='ar'||l==='fa'?'rtl':'ltr'}
  /* Dil menüsü: tarayıcının kendi listesi, her cihazda çalışır */
  function menu(l,cb){
    var s=document.createElement('select');s.className='dil';s.setAttribute('aria-label','Dil / Language');
    A.forEach(function(k){var o=document.createElement('option');o.value=k;o.textContent=AD[k];o.lang=k;if(k===l)o.selected=true;s.appendChild(o)});
    s.addEventListener('change',function(){try{localStorage.setItem('ey-lang',s.value)}catch(e){}cb(s.value)});
    var h=document.querySelector('header .home');h.parentNode.insertBefore(s,h);
  }
  window.eySayfa={pick:pick,yon:yon,menu:menu};
  var k=H.getAttribute('data-yasal');if(!k)return;

  /* Yasal metinler: Türkçesi sayfanın kendisinde, ötekiler yalnızca gerektiğinde iner */
  var simdi='tr',ist=pick(),tr=null;
  function ac(){H.classList.remove('bekle')}
  function yukle(l,cb){
    if(window.eyYasal&&eyYasal[l])return cb();
    var d=document.createElement('script');d.src='/media/dil/yasal-'+l+'.js?v='+V;d.onload=cb;d.onerror=function(){ac()};document.head.appendChild(d);
  }
  function yaz(l){
    var q=function(s){return document.querySelector(s)},t=l==='tr'?tr:eyYasal[l],b=['k','a','c'];
    if(!t||l!==ist){return}
    var i=b.indexOf(k);simdi=l;yon(l);
    document.title=t.ad[i]+' | EY Studios TR';q('h1').textContent=t.ad[i];q('.upd').textContent=t.tarih;q('.home b').textContent=t.ana;q('article').innerHTML=t[k];
    var n=q('.not');n.textContent=t.not||'';n.hidden=!t.not;
    [].forEach.call(document.querySelectorAll('[data-y]'),function(a){a.textContent=t.ad[+a.getAttribute('data-y')]});
    ac();
  }
  function git(l){ist=l;if(l==='tr')yaz(l);else yukle(l,function(){yaz(l)})}
  if(ist!=='tr'){H.classList.add('bekle');setTimeout(ac,2500);yukle(ist,function(){if(tr)yaz(ist)})}
  document.addEventListener('DOMContentLoaded',function(){
    var q=function(s){return document.querySelector(s)};
    tr={ad:[].map.call(document.querySelectorAll('.lnav a'),function(a){return a.textContent}),tarih:q('.upd').textContent,ana:q('.home b').textContent,not:''};
    tr[k]=q('article').innerHTML;
    menu(ist,git);
    if(ist!=='tr'&&window.eyYasal&&eyYasal[ist])yaz(ist);
  });
})();
