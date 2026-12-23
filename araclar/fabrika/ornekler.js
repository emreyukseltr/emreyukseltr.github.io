(function(){
'use strict';
var D=document,$=function(s,c){return(c||D).querySelector(s)},L=[].slice.call(D.querySelectorAll('#duv a')),K='',ad='',EN=D.documentElement.hasAttribute('data-ey-en');
function duz(t){return t.toLocaleLowerCase('tr').replace(/[çğıöşüâî]/g,function(c){return'cgiosuai'['çğıöşüâî'.indexOf(c)]})}
var LIS=L.map(function(a){return duz(a.dataset.s+' '+a.textContent)});
function temiz(v){return String(v||'').replace(/[<>\\{}]/g,'').replace(/\s+/g,' ').trim().slice(0,48)}
function adres(a){var h=a.dataset.h;return ad?h+(h.indexOf('?')<0?'?':'&')+'m='+encodeURIComponent(ad):h}
function yaz(v,ic){ad=temiz(v);try{ad?sessionStorage.setItem('ey-ad',ad):sessionStorage.removeItem('ey-ad')}catch(e){}L.forEach(function(a){a.href=adres(a)});if(ic!=1)$('#ad').value=v}
/* ---------- arama ve süzme ---------- */
function suz(){var q=duz($('#q').value.trim()).split(/\s+/).filter(Boolean),n=0;L.forEach(function(a,i){var g=(!K||a.dataset.k==K)&&q.every(function(w){return LIS[i].indexOf(w)>=0||(EN&&duz(a.textContent).indexOf(w)>=0)});a.parentNode.hidden=!g;if(g)n++});
 $('#adt').innerHTML=n?'<span>'+n+'</span> <span>örnek</span>':'';$('#yok').hidden=!!n;if(!n){var m=$('#q').value.trim().slice(0,60);$('#yk').href='https://wa.me/905306284284?text='+encodeURIComponent('Merhaba, '+(m||'mesleğim')+' için bir örnek site görmek istiyorum.')}}
$('#q').addEventListener('input',suz);
$('#suz').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;K=b.dataset.k;[].forEach.call(this.children,function(x){x.setAttribute('aria-pressed',x==b)});suz()});
$('#ad').addEventListener('input',function(){yaz(this.value,1)});
try{var s0=sessionStorage.getItem('ey-ad');if(s0)yaz(s0)}catch(e){}
/* /ornekler?k=saglik ya da ?q=berber ile doğrudan süzülmüş açılır */
try{var u0=new URLSearchParams(location.search),k0=$('#suz [data-k="'+(u0.get('k')||'').replace(/\W/g,'')+'"]');if(u0.get('q'))$('#q').value=u0.get('q').slice(0,60);if(k0)k0.click();else if(u0.get('q'))suz()}catch(e){}
/* örneğe basınca doğrudan açılır; geri dönünce liste kalınan yerde durur (yenilemede yine baştan) */
$('#duv').addEventListener('click',function(e){if(e.target.closest('a'))try{sessionStorage.setItem('ey-yer',JSON.stringify([scrollY,$('#q').value,K]))}catch(x){}});
function don(){try{var y=JSON.parse(sessionStorage.getItem('ey-yer')||'null');sessionStorage.removeItem('ey-yer');return y}catch(x){return null}}
function kay(y){var h=D.documentElement,b=h.style.scrollBehavior;h.style.scrollBehavior='auto';scrollTo(0,y);h.style.scrollBehavior=b}
addEventListener('pageshow',function(e){var n=(performance.getEntriesByType&&performance.getEntriesByType('navigation')[0]||{}).type,y=don();if(!y||!(e.persisted||n=='back_forward'))return;if(!e.persisted){$('#q').value=y[1];var b=$('#suz [data-k="'+y[2]+'"]');if(b)b.click();else suz()}kay(y[0]);requestAnimationFrame(function(){kay(y[0])})});
})();
