/* rulolar: [dosya, tür, açıklama] */
var R=[['Düğün',[['d1','dugun','Tarlada yürüyen gelin ve damat'],['d2','dugun','Duvağın altında yakın plan bir çift'],['d3','dugun','Maytaplar altında öpüşen çift'],['d4','dugun','Deniz kenarında duvağı uçuşan gelin'],['d5','dugun','Siyah beyaz, gece ışığında dans'],['d6','dugun','Yüzüklü eller']]],
['Aile ve portre',[['p1','aile','Gün batımında iskelede bir aile'],['p2','aile','Resim yapan bir ressamın siyah beyaz portresi'],['p3','aile','Yenidoğan ayakları ve bir papatya'],['p4','aile','Anne babasının elini tutan çocuk, arkadan'],['p5','aile','Sakallı bir adamın siyah beyaz portresi'],['p6','aile','Kumsalda oturan köpek']]],
['Ürün, yemek, mekân',[['u1','urun','Gölgesi düşen parfüm şişesi'],['u2','urun','Yufkada nohutlu salata'],['u3','urun','Kıvrımlı bir yapının siyah beyaz cephesi'],['u4','urun','Tek taş yüzük, yakın plan'],['u5','urun','Mavi sahne ışığında konser kalabalığı'],['u6','urun','Susamlı tavuk tabağı']]]];
var TUR={dugun:['Düğün','Hazırlıktan son dansa'],aile:['Aile ve portre','Stüdyoda ya da dışarıda'],urun:['Ürün ve mekân','Menü, katalog, otel, konser']};
var SURE=[['2 saat','25 kare',5500],['Yarım gün','60 kare',11000],['Tam gün','150 kare',19500]],EK=[['Drone çekimi','',2500],['Kısa film','1 dakika',4000],['Basılı albüm','30 sayfa',3500]];
/* elle çizilmiş dört işaret */
var IZ=['M14 40C8 14 40 5 92 6s96 8 98 42-30 60-96 60S6 92 11 48C14 24 44 9 78 8','M20 12C62 3 150 4 182 14c14 8 12 70 6 84-26 14-140 12-172 4C4 90 8 30 16 14c8-6 30-9 54-9','M150 9C92 0 20 8 10 44c-7 40 30 66 98 64s88-34 82-66C184 18 140 6 104 7','M12 60C10 22 44 6 104 5s92 20 88 56-42 50-98 49S18 96 13 62c-2-20 8-34 24-43'];
var sec=[],no=0,TUM=[].concat.apply([],R.map(function(r){return r[1]})),EL=$('#kontakt');
EL.innerHTML=R.map(function(r,ri){return '<section class="rulo"><h2>'+r[0]+'</h2><div class="film">'+r[1].map(function(k){no++;return '<button class="kr" type="button" data-k="'+k[0]+'" data-t="'+k[1]+'" data-n="'+no+'" aria-pressed="false" aria-label="'+k[2]+'"><img src="media/fotografci/'+k[0]+'.webp" width="780" height="520" alt=""'+(no>4?' loading="lazy"':' fetchpriority="high"')+'><small>'+no+(no%3===0?'A':'')+'</small><svg viewBox="0 0 200 114" preserveAspectRatio="none" aria-hidden="true"><path d="'+IZ[(no*7+ri)%4]+'"/></svg></button>'}).join('')+'</div></section>'}).join('');
function rad(ad,l,tip,ilk){return l.map(function(x,i){return '<label><input type="'+tip+'" name="'+ad+'" value="'+x[0]+'"'+(ilk===i?' checked':'')+'><span>'+x[1]+(x[2]?'<small>'+x[2]+'</small>':'')+'</span></label>'}).join('')}
$('#tur').innerHTML=rad('tur',Object.keys(TUR).map(function(k){return [k].concat(TUR[k])}),'radio',0);
$('#sure').innerHTML=rad('sure',SURE.map(function(s,i){return [i,s[0],s[1]]}),'radio',1);
$('#ek').innerHTML=rad('ek',EK.map(function(s,i){return [i,s[0],'+ '+tl(s[2])]}),'checkbox',-1);
/* örnek işaret: sayfa açılınca bir kare çizilir, ilk dokunuşta kalkar */
setTimeout(function(){var o=$('.kr[data-k=d3]');if(o&&!sec.length)o.classList.add('orn')},900);
var elle=false;
function yaz(){var n=sec.length;$('#say').textContent=n+' kare';$('#is').textContent=n?'İşaretlediğiniz '+n+' kare plana eklendi.':'Henüz kare işaretlemediniz, sorun değil.';
 if(!elle&&n){var c={};sec.forEach(function(s){c[s.t]=(c[s.t]||0)+1});var b=Object.keys(c).sort(function(a,b){return c[b]-c[a]})[0];$('#tur input[value='+b+']').checked=true}
 hesap();cubuk()}
function deger(a){var x=$('#frm input[name='+a+']:checked');return x?x.value:''}
function hesap(){var s=SURE[+deger('sure')],t=s[2],e=[];$$('#ek input:checked').forEach(function(x){var k=EK[+x.value];t+=k[2];e.push(k[0])});$('#tut').textContent=tl(t);$('#acik').textContent=s[0]+', '+s[1]+', iki haftada teslim';return {t:t,s:s,e:e}}
EL.addEventListener('click',function(e){var b=e.target.closest('.kr');if(!b)return;var o=$('.orn');if(o)o.classList.remove('orn');var n=+b.getAttribute('data-n'),i=-1;sec.forEach(function(s,j){if(s.n===n)i=j});if(i>-1)sec.splice(i,1);else sec.push({n:n,t:b.getAttribute('data-t'),a:TUM[n-1][2]});b.setAttribute('aria-pressed',i<0);yaz()});
$('#frm').addEventListener('change',function(e){if(e.target.name==='tur')elle=true;hesap()});
/* çubuk plan ya da altbilgi görünürken saklanır */
var gor=[];function cubuk(){var on=sec.length>0&&!gor.length;$('#cbk').classList.toggle('on',on);$('#cbk').setAttribute('aria-hidden',!on)}
var go=new IntersectionObserver(function(es){es.forEach(function(x){var i=gor.indexOf(x.target);if(x.isIntersecting&&i<0)gor.push(x.target);if(!x.isIntersecting&&i>-1)gor.splice(i,1)});cubuk()});[$('#plan'),$('#akis'),$('.son')].forEach(function(x){go.observe(x)});
/* büyüteç: yalnız fareyle */
if(window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine) and (min-width:900px)').matches){var M=$('#mrc'),ist=0,X=0,Y=0,su=null;
 document.body.appendChild(M);
 function ciz(){ist=0;var k=su;if(!k){M.classList.remove('on');return}var i=k.firstElementChild,r=i.getBoundingClientRect(),x=(X-r.left)/r.width,y=(Y-r.top)/r.height;if(x<0||x>1||y<0||y>1){M.classList.remove('on');return}
  var w=780,h=520,u='url("'+(i.currentSrc||i.src)+'")';if(M._u!==u){M._u=u;M.style.backgroundImage=u;M.style.backgroundSize=w+'px '+h+'px'}
  M.style.backgroundPosition=(116-x*w)+'px '+(116-y*h)+'px';M.style.transform='translate3d('+(X+scrollX-125)+'px,'+(Y+scrollY-262)+'px,0)';M.classList.add('on')}
 EL.addEventListener('pointermove',function(e){if(e.pointerType!=='mouse')return;X=e.clientX;Y=e.clientY;su=e.target.closest('.kr');if(!ist)ist=requestAnimationFrame(ciz)},{passive:true});
 EL.addEventListener('pointerleave',function(){su=null;M.classList.remove('on')});addEventListener('scroll',function(){if(su){su=null;M.classList.remove('on')}},{passive:true})}
var bug=new Date();$('#gun').min=bug.getFullYear()+'-'+('0'+(bug.getMonth()+1)).slice(-2)+'-'+('0'+bug.getDate()).slice(-2);
$('#frm').addEventListener('submit',function(e){e.preventDefault();var h=hesap(),g=$('#gun').value,a=temiz($('#ad').value,40),d='';if(g){var p=g.split('-'),t=new Date(+p[0],p[1]-1,+p[2]);d=t.getDate()+' '+AY[t.getMonth()]+' '+GUN[t.getDay()]}
 yolla('Merhaba '+BIZ.ad+', çekim planlamak istiyorum.\nTür: '+TUR[deger('tur')][0]+'\nSüre: '+h.s[0]+' ('+h.s[1]+')'+(h.e.length?'\nEk: '+h.e.join(', '):'')+(d?'\nGün: '+d:'\nGün: henüz belli değil')+(sec.length?'\nBeğendiğim kareler: '+sec.map(function(s){return s.n+' ('+s.a+')'}).join('; '):'')+'\nSayfadaki tutar: '+tl(h.t)+(a?'\nAd: '+a:''))});
yaz();
