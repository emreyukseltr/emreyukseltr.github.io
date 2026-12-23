(function(){
'use strict';
var D=document,$=function(s,c){return(c||D).querySelector(s)},L=[].slice.call(D.querySelectorAll('#duv a')),K='',ad='',DL='tr',SAY='{n} örnek';
function duz(t){return t.toLocaleLowerCase('tr').replace(/[çğıöşüâî]/g,function(c){return'cgiosuai'['çğıöşüâî'.indexOf(c)]})}
var ES=L.map(function(a){return a.dataset.s+' '+a.textContent}),LIS;function liste(){LIS=L.map(function(a,i){return duz(ES[i]+' '+a.textContent)})}liste();
function temiz(v){return String(v||'').replace(/[<>\\{}]/g,'').replace(/\s+/g,' ').trim().slice(0,48)}
function adres(a){var h=a.dataset.h;return ad?h+(h.indexOf('?')<0?'?':'&')+'m='+encodeURIComponent(ad):h}
function yaz(v,ic){ad=temiz(v);try{ad?sessionStorage.setItem('ey-ad',ad):sessionStorage.removeItem('ey-ad')}catch(e){}L.forEach(function(a){a.href=adres(a)});if(ic!=1)$('#ad').value=v}
/* ---------- arama ve süzme ---------- */
function suz(){var q=duz($('#q').value.trim()).split(/\s+/).filter(Boolean),n=0;L.forEach(function(a,i){var g=(!K||a.dataset.k==K)&&q.every(function(w){return LIS[i].indexOf(w)>=0});a.parentNode.hidden=!g;if(g)n++});
 $('#adt').textContent=n?SAY.replace('{n}',n):'';$('#yok').hidden=!!n;if(!n){var m=$('#q').value.trim().slice(0,60);$('#yk').href='https://wa.me/905306284284?text='+encodeURIComponent(DL=='tr'?'Merhaba, '+(m||'mesleğim')+' için bir örnek site görmek istiyorum.':'Hello, I would like to see a sample website for '+(m||'my business')+'.')}}
$('#q').addEventListener('input',suz);
$('#suz').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;K=b.dataset.k;[].forEach.call(this.children,function(x){x.setAttribute('aria-pressed',x==b)});suz()});
$('#ad').addEventListener('input',function(){yaz(this.value,1)});
try{var s0=sessionStorage.getItem('ey-ad');if(s0)yaz(s0)}catch(e){}
/* /ornekler?k=saglik ya da ?q=berber ile doğrudan süzülmüş açılır */
try{var u0=new URLSearchParams(location.search),k0=$('#suz [data-k="'+(u0.get('k')||'').replace(/\W/g,'')+'"]');if(u0.get('q'))$('#q').value=u0.get('q').slice(0,60);if(k0)k0.click();else if(u0.get('q'))suz()}catch(e){}
/* ---------- diller: menü ana sayfadakiyle aynı, seçim bütün sitede geçerli ---------- */
/*DIL*/
var TR=[{},{}],db=$('#db'),dl=$('#dl'),WT='https://wa.me/905306284284?text=',bek=0;
D.querySelectorAll('[data-g]').forEach(function(x){TR[0][x.dataset.g]=x.textContent});D.querySelectorAll('[data-gp]').forEach(function(x){TR[0][x.dataset.gp]=x.placeholder});TR[0].bas=D.title;TR[0].say=SAY;TR[0].yuk=$('#yuk').getAttribute('aria-label');
L.forEach(function(a){TR[1][sf(a)]=[$('b',a).textContent,$('p',a).textContent]});
function sf(a){return a.dataset.h.slice(1).split('?')[0]}
function uygula(l){var d=l=='tr'?TR:eyGal.d[l],u=d[0],r=D.documentElement;DL=l;r.lang=l;r.dir=l=='ar'||l=='fa'?'rtl':'ltr';D.title=u.bas;SAY=u.say;
 D.querySelectorAll('[data-g]').forEach(function(x){var t=u[x.dataset.g];if(t!=null)x.textContent=t});D.querySelectorAll('[data-gp]').forEach(function(x){x.placeholder=u[x.dataset.gp]});$('#yuk').setAttribute('aria-label',u.yuk);$('.hb').setAttribute('aria-label',u.wa);$('#suz').setAttribute('aria-label',l=='tr'?'Mesleğe göre süz':u.mes);l=='tr'?$('.hd nav').setAttribute('aria-label','Üst bağlantılar'):$('.hd nav').removeAttribute('aria-label');
 L.forEach(function(a){var s=d[1][sf(a)];if(s){$('b',a).textContent=s[0];$('p',a).textContent=s[1]}});
 $('.hb').href=WT+encodeURIComponent(l=='tr'?'Merhaba, bilgi almak istiyorum.':'Hello, I would like some information.');$('.kap .btn').href=WT+encodeURIComponent(l=='tr'?'Merhaba, örneklerinizi inceledim. Bilgi almak istiyorum.':'Hello, I looked at your samples and would like some information.');
 db.textContent=LANGS[l][1];db.setAttribute('aria-label',LANGS[l][1]+' · '+LANGS[l][2]);[].forEach.call(dl.children,function(x){x.setAttribute('aria-checked',x.dataset.l==l)});liste();suz();r.classList.remove('ey-wait')}
function sec(l,k){bek=l;if(k)try{localStorage.setItem('ey-lang',l)}catch(e){}if(l=='tr'||(eyGal.d||{})[l])uygula(l);else if(k)eyGetir(l,function(){db.textContent=LANGS[DL][1]})}
eyGal.on=function(l){if(l==bek)uygula(l)};
dl.innerHTML=Object.keys(LANGS).map(function(c){return'<button type="button" role="menuitemradio" aria-checked="'+(c=='tr')+'" lang="'+c+'" data-l="'+c+'"><img src="data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 14">'+FL[LANGS[c][0]]+'</svg>')+'" alt="" width="20" height="14"><span>'+LANGS[c][2]+'</span></button>'}).join('');
function acik(v,o){dl.classList.toggle('ac',v);db.setAttribute('aria-expanded',v);if(o)(v?$('[aria-checked=true]',dl):db).focus()}
db.addEventListener('click',function(e){e.stopPropagation();acik(!dl.classList.contains('ac'),!e.detail)});dl.addEventListener('click',function(e){var b=e.target.closest('button');if(b){acik(false,1);sec(b.dataset.l,1)}});
dl.addEventListener('keydown',function(e){var K_=[].slice.call(dl.children),i=K_.indexOf(D.activeElement),y={ArrowDown:1,ArrowUp:-1}[e.key];if(y){e.preventDefault();K_[(i+y+K_.length)%K_.length].focus()}else if(e.key=='Tab')acik(false)});
D.addEventListener('click',function(){acik(false)});D.addEventListener('keydown',function(e){if(e.key=='Escape'&&dl.classList.contains('ac'))acik(false,1)});
if(eyAc!='tr')sec(eyAc);
/* örneğe basınca doğrudan açılır; geri dönünce liste kalınan yerde durur (yenilemede yine baştan) */
$('#duv').addEventListener('click',function(e){if(e.target.closest('a'))try{sessionStorage.setItem('ey-yer',JSON.stringify([scrollY,$('#q').value,K]))}catch(x){}});
function don(){try{var y=JSON.parse(sessionStorage.getItem('ey-yer')||'null');sessionStorage.removeItem('ey-yer');return y}catch(x){return null}}
function kay(y){var h=D.documentElement,b=h.style.scrollBehavior;h.style.scrollBehavior='auto';scrollTo(0,y);h.style.scrollBehavior=b}
addEventListener('pageshow',function(e){var n=(performance.getEntriesByType&&performance.getEntriesByType('navigation')[0]||{}).type,y=don();if(!y||!(e.persisted||n=='back_forward'))return;if(!e.persisted){$('#q').value=y[1];var b=$('#suz [data-k="'+y[2]+'"]');if(b)b.click();else suz()}kay(y[0]);requestAnimationFrame(function(){kay(y[0])})});
/* ---------- canlı kartlar: örneğin gerçek kullanımından 4 saniyelik kayıt (kayit.js). Ekrana giren kartlar sırayla birer kez oynar, fareyle ya da klavyeyle gelinen kart oynamayı sürdürür.
   Kayıt sırası gelince iner; hareketi azaltan, veri tasarrufu açık ya da yavaş bağlantılı cihazda resim durur. Basınca yine doğrudan örnek açılır */
(function(){
var nc=navigator.connection||{},ay=matchMedia('(prefers-reduced-motion:reduce)');
if(!window.IntersectionObserver||nc.saveData||/2g/.test(nc.effectiveType||'')||ay.matches)return;
var gor=[],bit=[],oyn=[],ust=null,bk=0,COK=innerWidth>760?3:2;
function sil(A,x){var i=A.indexOf(x);if(i>=0)A.splice(i,1)}
function dur(a){var v=a.eyV;sil(oyn,a);if(!v)return;a.eyV=null;v.className='';v.pause();setTimeout(function(){v.removeAttribute('src');v.load();v.remove()},320)}
function bitti(a){if(bit.indexOf(a)<0)bit.push(a);dur(a);sira(260)}
function oynat(a){if(a.eyV)return;var v=D.createElement('video');a.eyV=v;oyn.push(a);v.muted=v.defaultMuted=v.playsInline=true;v.setAttribute('muted','');v.setAttribute('playsinline','');v.setAttribute('aria-hidden','true');v.tabIndex=-1;v.disablePictureInPicture=true;
 v.addEventListener('timeupdate',function(){if(a.eyV==v&&v.currentTime>0)v.className='on'});
 v.addEventListener('ended',function(){if(a.eyV!=v)return;if(ust==a){v.currentTime=0;v.play().catch(function(){})}else bitti(a)});
 v.addEventListener('error',function(){if(a.eyV==v)bitti(a)});
 v.src='/media/ornekler/'+sf(a)+'.mp4?v='+a.dataset.f;$('.cr',a).appendChild(v);var o=v.play();if(o)o.catch(function(){if(a.eyV==v&&!D.hidden)bitti(a)})}
function sira(ms){clearTimeout(bk);bk=setTimeout(function(){if(D.hidden)return;var B=L.filter(function(a){return gor.indexOf(a)>=0&&bit.indexOf(a)<0&&oyn.indexOf(a)<0});if(B.length&&oyn.length<COK){oynat(B[0]);sira(420)}},ms)}
function basla(){var io=new IntersectionObserver(function(E){E.forEach(function(x){var a=x.target.parentNode;sil(gor,a);if(x.isIntersecting)gor.push(a);else if(a!=ust&&a.eyV)dur(a)});sira(350)},{threshold:.4});
 L.forEach(function(a){io.observe($('.cr',a));
  a.addEventListener('pointerenter',function(e){if(e.pointerType=='mouse'){ust=a;oynat(a)}});a.addEventListener('pointerleave',function(){if(ust==a){ust=null;bitti(a)}});
  a.addEventListener('focus',function(){if(a.matches(':focus-visible')){ust=a;oynat(a)}});a.addEventListener('blur',function(){if(ust==a){ust=null;bitti(a)}})});
 D.addEventListener('visibilitychange',function(){oyn.slice().forEach(dur);if(!D.hidden)sira(400)});addEventListener('pagehide',function(){oyn.slice().forEach(dur)});addEventListener('pageshow',function(e){if(e.persisted)sira(400)})}
D.readyState=='complete'?setTimeout(basla,900):addEventListener('load',function(){setTimeout(basla,900)});
})();
})();
