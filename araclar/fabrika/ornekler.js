(function(){
'use strict';
var D=document,$=function(s,c){return(c||D).querySelector(s)},L=[].slice.call(D.querySelectorAll('#duv a')),K='',ad='',se=0,V='tel',acik=0,O=$('#on'),fr=$('#fr'),cih=$('#cih'),EN=D.documentElement.hasAttribute('data-ey-en');
function duz(t){return t.toLocaleLowerCase('tr').replace(/[çğıöşüâî]/g,function(c){return'cgiosuai'['çğıöşüâî'.indexOf(c)]})}
var LIS=L.map(function(a){return duz(a.dataset.s+' '+a.textContent)});
function temiz(v){return String(v||'').replace(/[<>\\{}]/g,'').replace(/\s+/g,' ').trim().slice(0,48)}
function adres(a){var h=a.dataset.h;return ad?h+(h.indexOf('?')<0?'?':'&')+'m='+encodeURIComponent(ad):h}
function yaz(v,ic){ad=temiz(v);try{ad?sessionStorage.setItem('ey-ad',ad):sessionStorage.removeItem('ey-ad')}catch(e){}L.forEach(function(a){a.href=adres(a)});if(ic!=1)$('#ad').value=v;if(ic!=2)$('#ad2').value=v}
/* ---------- arama ve süzme ---------- */
function suz(){var q=duz($('#q').value.trim()).split(/\s+/).filter(Boolean),n=0;L.forEach(function(a,i){var g=(!K||a.dataset.k==K)&&q.every(function(w){return LIS[i].indexOf(w)>=0||(EN&&duz(a.textContent).indexOf(w)>=0)});a.parentNode.hidden=!g;if(g)n++});
 $('#adt').innerHTML=n?'<span>'+n+'</span> <span>örnek</span>':'';$('#yok').hidden=!!n;if(!n){var m=$('#q').value.trim().slice(0,60);$('#yk').href='https://wa.me/905306284284?text='+encodeURIComponent('Merhaba, '+(m||'mesleğim')+' için bir örnek site görmek istiyorum.')}}
$('#q').addEventListener('input',suz);
$('#suz').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;K=b.dataset.k;[].forEach.call(this.children,function(x){x.setAttribute('aria-pressed',x==b)});suz()});
$('#ad').addEventListener('input',function(){yaz(this.value,1)});
try{var s0=sessionStorage.getItem('ey-ad');if(s0)yaz(s0)}catch(e){}
/* /ornekler?k=saglik ya da ?q=berber ile doğrudan süzülmüş açılır */
try{var u0=new URLSearchParams(location.search),k0=$('#suz [data-k="'+(u0.get('k')||'').replace(/\W/g,'')+'"]');if(u0.get('q'))$('#q').value=u0.get('q').slice(0,60);if(k0)k0.click();else if(u0.get('q'))suz()}catch(e){}
/* ---------- canlı önizleme (bilgisayar ve tablette) ---------- */
var OL={tel:[390,844],tab:[820,1180],bil:[1440,900]},zt=0;
function sig(){var a=$('#aln'),o=OL[V],b=V=='bil'?14:18,s=Math.min((a.clientWidth-b)/o[0],(a.clientHeight-b)/o[1],1);cih.style.width=o[0]*s+b+'px';cih.style.height=o[1]*s+b+'px';fr.style.width=o[0]+'px';fr.style.height=o[1]+'px';fr.style.transform='scale('+s+')';cih.className='cih '+V+(cih.classList.contains('hz')?' hz':'')}
function gez(i){se=i;var a=L[i],h=adres(a);cih.classList.remove('hz');$('#yr').src=V=='bil'?a.dataset.g:$('img',a).currentSrc||$('img',a).src;$('#oa').textContent=$('b',a).textContent;$('#od').textContent=$('p',a).textContent;$('#ot').href=h;
 var u='https://eystudios.com.tr'+h;$('#kq').innerHTML=svg(qr(u)||qr('https://eystudios.com.tr'+a.dataset.h));$('#ow').href='https://wa.me/905306284284?text='+encodeURIComponent('Merhaba, '+a.dataset.t+' örneğinizi inceledim (eystudios.com.tr'+a.dataset.h+').'+(ad?' İşletmem: '+ad+'.':'')+' Bunun gibi bir site istiyorum.');
 try{fr.contentWindow.location.replace(h)}catch(e){fr.src=h}}
fr.addEventListener('load',function(){try{var d=fr.contentDocument;if(!d||d.URL=='about:blank')return;var s=d.createElement('style');s.textContent='.demo-back,.demoback,.ey-geri{display:none!important}';d.head.appendChild(s);[].forEach.call(d.querySelectorAll('a[href="/"]'),function(a){if(getComputedStyle(a).position=='fixed')a.style.setProperty('display','none','important');else a.target='_top'})}catch(e){}cih.classList.add('hz')});
function gorunen(){return L.map(function(a,i){return i}).filter(function(i){return!L[i].parentNode.hidden})}
function git(y){var G=gorunen(),i=G.indexOf(se);gez(G[(i+y+G.length)%G.length])}
function ac(i){var r=$('.cr',L[i]),is=function(){r.style.viewTransitionName='';O.showModal();acik=1;D.documentElement.style.overflow='hidden';sig();gez(i)};history.pushState({on:1},'');if(D.startViewTransition&&!matchMedia('(prefers-reduced-motion:reduce)').matches){r.style.viewTransitionName='cihaz';var g=D.startViewTransition(is),bos=function(){};g.ready.catch(bos);g.finished.catch(bos);g.updateCallbackDone.catch(bos)}else is()}
function kapa(){if(!acik)return;acik=0;O.close();D.documentElement.style.overflow='';try{fr.contentWindow.location.replace('about:blank')}catch(e){}cih.classList.remove('hz');L[se].focus({preventScroll:false})}
$('#duv').addEventListener('click',function(e){var a=e.target.closest('a');if(!a||innerWidth<761||e.ctrlKey||e.metaKey||e.shiftKey||e.button||!O.showModal)return;e.preventDefault();ac(L.indexOf(a))});
$('#kp').addEventListener('click',function(){history.back()});O.addEventListener('cancel',function(e){e.preventDefault();history.back()});addEventListener('popstate',kapa);
$('#so').addEventListener('click',function(){git(-1)});$('#sg').addEventListener('click',function(){git(1)});
O.addEventListener('keydown',function(e){if(e.target.tagName=='INPUT')return;if(e.key=='ArrowLeft')git(-1);if(e.key=='ArrowRight')git(1)});
$('#chz').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;V=b.dataset.v;[].forEach.call(this.children,function(x){x.setAttribute('aria-pressed',x==b)});sig()});
$('#ad2').addEventListener('input',function(){yaz(this.value,2);clearTimeout(zt);zt=setTimeout(function(){gez(se)},700)});
addEventListener('resize',function(){if(acik)sig()});
/* ---------- karekod (sürüm 1-10, M düzeyi) ---------- */
function qr(t){var d=[].slice.call(new TextEncoder().encode(t)),E=[10,16,26,18,24,16,18,22,22,26],B=[1,1,1,2,2,4,4,4,5,5],T=[26,44,70,100,134,172,196,242,292,346],v=0,c,i,j,x,y;for(;v<10;v++){c=T[v]-E[v]*B[v];if(d.length+(v>8?3:2)<=c)break}if(v>9)return null;
 var b='0100'+(d.length+(v>8?65536:256)).toString(2).slice(1)+d.map(function(n){return(n+256).toString(2).slice(1)}).join('')+'0000';b=b.slice(0,c*8);while(b.length%8)b+='0';var W=b.match(/.{8}/g).map(function(s){return parseInt(s,2)});for(i=0;W.length<c;i++)W.push(i%2?17:236);
 var X=[],LG=[];for(i=0,x=1;i<255;i++){X[i]=x;LG[x]=i;x=x*2^(x>127?285:0)}function mul(a,q){return a&&q?X[(LG[a]+LG[q])%255]:0}
 var n=B[v],e=E[v],G=[1];for(i=0;i<e;i++){G.push(0);for(j=i+1;j;j--)G[j]^=mul(G[j-1],X[i])}
 var DB=[],EB=[],p=0,k=Math.floor(c/n);for(i=0;i<n;i++){var l=k+(i>=n-c%n?1:0),bl=W.slice(p,p+l),r=bl.concat(Array(e).fill(0));p+=l;for(j=0;j<l;j++){var q=r[j];if(q)G.forEach(function(g,z){r[j+z]^=mul(g,q)})}DB.push(bl);EB.push(r.slice(l))}
 var S=[];for(i=0;i<=k;i++)DB.forEach(function(q){if(i<q.length)S.push(q[i])});for(i=0;i<e;i++)EB.forEach(function(q){S.push(q[i])});
 var N=21+4*v,M=[],F=[];for(i=0;i<N;i++){M.push(Array(N).fill(0));F.push(Array(N).fill(0))}function koy(x,y,s){if(x>=0&&y>=0&&x<N&&y<N){M[y][x]=s?1:0;F[y][x]=1}}
 for(i=0;i<N;i++){koy(6,i,i%2==0);koy(i,6,i%2==0)}[[3,3],[N-4,3],[3,N-4]].forEach(function(m){for(y=-4;y<5;y++)for(x=-4;x<5;x++){var z=Math.max(Math.abs(x),Math.abs(y));koy(m[0]+x,m[1]+y,z!=2&&z!=4)}});
 if(v){var P=[6].concat(v<6?[10+4*(v+1)]:[[22,38],[24,42],[26,46],[28,50]][v-6]);P.forEach(function(a,ai){P.forEach(function(h,hi){var u=P.length-1;if(ai==0&&hi==0||ai==0&&hi==u||ai==u&&hi==0)return;for(y=-2;y<3;y++)for(x=-2;x<3;x++)koy(a+x,h+y,Math.max(Math.abs(x),Math.abs(y))!=1)})})}
 if(v>5){var sv=v+1,rm=sv;for(i=0;i<12;i++)rm=rm<<1^(rm>>11)*7973;var bt=sv<<12|rm;for(i=0;i<18;i++){x=N-11+i%3;y=Math.floor(i/3);koy(x,y,bt>>i&1);koy(y,x,bt>>i&1)}}
 function bic(m){var r=m;for(i=0;i<10;i++)r=r<<1^(r>>9)*1335;var f=(m<<10|r)^21522,g=function(z){return f>>z&1};for(i=0;i<6;i++)koy(8,i,g(i));koy(8,7,g(6));koy(8,8,g(7));koy(7,8,g(8));for(i=9;i<15;i++)koy(14-i,8,g(i));for(i=0;i<8;i++)koy(N-1-i,8,g(i));for(i=8;i<15;i++)koy(8,N-15+i,g(i));koy(8,N-8,1)}
 bic(0);i=0;for(var s=N-1;s>0;s-=2){if(s==6)s=5;for(j=0;j<N;j++)for(var w=0;w<2;w++){x=s-w;y=((s+1)&2)?j:N-1-j;if(!F[y][x]&&i<S.length*8){M[y][x]=S[i>>3]>>(7-(i&7))&1;i++}}}
 var MS=[function(x,y){return(x+y)%2},function(x,y){return y%2},function(x){return x%3},function(x,y){return(x+y)%3},function(x,y){return(Math.floor(x/3)+Math.floor(y/2))%2},function(x,y){return x*y%2+x*y%3},function(x,y){return(x*y%2+x*y%3)%2},function(x,y){return((x+y)%2+x*y%3)%2}];
 function cev(m){for(y=0;y<N;y++)for(x=0;x<N;x++)if(!F[y][x]&&!MS[m](x,y))M[y][x]^=1}
 function ceza(){var t=0,o=0;for(var yn=0;yn<2;yn++)for(var a=0;a<N;a++){var r=0,s='';for(var h=0;h<N;h++){var q=yn?M[h][a]:M[a][h];s+=q;if(!yn)o+=q;r=h&&s[h-1]==q?r+1:1;if(r==5)t+=3;else if(r>5)t++}t+=40*((s.match(/(?=10111010000)|(?=00001011101)/g)||[]).length)}for(a=1;a<N;a++)for(h=1;h<N;h++)if(M[a][h]==M[a-1][h]&&M[a][h]==M[a][h-1]&&M[a][h]==M[a-1][h-1])t+=3;return t+Math.floor(Math.abs(o/N/N-.5)*20)*10}
 var en=0,ec=1e9;for(var m=0;m<8;m++){bic(m);cev(m);var z=ceza();if(z<ec){ec=z;en=m}cev(m)}bic(en);cev(en);return M}
function svg(M){var n=M.length,p='';M.forEach(function(r,y){r.forEach(function(c,x){if(c)p+='M'+x+' '+y+'h1v1h-1z'})});return'<svg viewBox="0 0 '+n+' '+n+'" shape-rendering="crispEdges" role="img" aria-label="Karekod"><path d="'+p+'" fill="#0C1020"/></svg>'}
window.eyQR=qr;
})();
