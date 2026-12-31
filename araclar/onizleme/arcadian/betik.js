(function(){
'use strict';
var D=document,H=D.documentElement,q=function(s,k){return(k||D).querySelector(s)},qa=function(s,k){return[].slice.call((k||D).querySelectorAll(s))};
var AZ=matchMedia('(prefers-reduced-motion:reduce)'),YOL='arcadian/';
function kayit(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}}
/* etkGor: etkinlik bölümü ekranda. O sırada bildirim yalnız ekran okuyucuya gider, görünürde yazıların üstüne çıkmaz */
var soy,soyT,etkGor=false;function soyle(t){soy=soy||q('#soyle');soy.textContent=t;soy.classList.toggle('on',!etkGor);clearTimeout(soyT);soyT=setTimeout(function(){soy.classList.remove('on')},2600)}
function kopyala(t,m,b){function ok(){soyle(m);if(!b)return;var y=b.getAttribute('data-y')||b.textContent;b.setAttribute('data-y',y);b.style.minWidth=b.offsetWidth+'px';b.textContent='Copied';clearTimeout(b.zam);b.zam=setTimeout(function(){b.textContent=y;b.style.minWidth=''},2600)}function yedek(){var a=D.createElement('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';(q('dialog[open]')||D.body).appendChild(a);a.select();try{D.execCommand('copy');ok()}catch(e){}a.remove()}
  if(navigator.clipboard&&isSecureContext)navigator.clipboard.writeText(t).then(ok,yedek);else yedek()}
var para=function(n){return'$'+String(n).replace(/\B(?=(\d{3})+$)/g,',')};

/* şubeler ve Toronto saati */
var S={mi:{ad:'Mississauga',ac:780,tel:'647-615-5582',adr:'4120 Dixie Rd, ON L4W 4V8',h:'4120+Dixie+Rd+Mississauga+ON+L4W+4V8'},rh:{ad:'Richmond Hill',ac:720,tel:'289-269-2433',adr:'115 York Blvd, Unit 9, ON L4B 3B4',h:'115+York+Blvd+Unit+9+Richmond+Hill+ON+L4B+3B4'}};
var GUN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],AY=['January','February','March','April','May','June','July','August','September','October','November','December'];
function kapanis(g){return g===5||g===6?1620:1560}
function toronto(t){var p={};new Intl.DateTimeFormat('en-US',{timeZone:'America/Toronto',hourCycle:'h23',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric'}).formatToParts(t||new Date()).forEach(function(x){p[x.type]=+x.value});
  return{t:Date.UTC(p.year,p.month-1,p.day),g:new Date(Date.UTC(p.year,p.month-1,p.day)).getUTCDay(),dk:(p.hour%24)*60+p.minute}}
function saatYaz(m,k){m=((m%1440)+1440)%1440;var h=Math.floor(m/60),d=m%60,a=h<12?'am':'pm';h=h%12||12;return h+(d||!k?':'+(d<10?'0':'')+d:'')+' '+a}
function durum(s,n){var o=S[s].ac,dun=(n.g+6)%7;if(n.dk>=o&&n.dk<kapanis(n.g))return{a:1,y:'Open now · until '+saatYaz(kapanis(n.g),1)};if(n.dk+1440<kapanis(dun))return{a:1,y:'Open now · until '+saatYaz(kapanis(dun),1)};return{a:0,y:'Opens at '+saatYaz(o,1)}}
var sube=kayit('arc-sube')==='rh'?'rh':'mi',simdi=toronto();
function durumYaz(){simdi=toronto();qa('[data-durum],[data-d]').forEach(function(e){var d=durum(e.getAttribute('data-d')||sube,simdi),y=d.y.split(' · ');e.innerHTML='<span>'+y[0]+(y[1]?'<span class="uz"> · '+y[1]+'</span>':'')+'</span>';e.classList.toggle('ac',!!d.a)});}
function subeYaz(){var s=S[sube];q('#sube').value=sube;
  qa('input[name^=sube]').forEach(function(i){i.checked=i.value===sube});
  qa('.kapi').forEach(function(k){k.classList.toggle('sec-li',k.getAttribute('data-s')===sube)});
  qa('[data-ad]').forEach(function(e){e.textContent=s.ad});
  var a=q('[data-adres] a');a.textContent=s.adr;a.href='https://www.google.com/maps/search/?api=1&query='+s.h;
  qa('[data-tel] a,[data-tela],[data-telb]').forEach(function(e){e.href='tel:+1'+s.tel.replace(/-/g,'');e.textContent=e.hasAttribute('data-telb')?'Call '+s.ad:s.tel});
  q('[data-gun]').textContent=GUN[simdi.g]+' hours';q('[data-saat]').textContent=saatYaz(s.ac)+' to '+saatYaz(kapanis(simdi.g));
  durumYaz();gunler();etk()}
function subeSec(v){if(v===sube)return;sube=v;kayit('arc-sube',v);subeYaz();soyle(S[v].ad+' selected')}
D.addEventListener('change',function(e){if(e.target.id==='sube'||/^sube\d$/.test(e.target.name))subeSec(e.target.value)});

/* rezervasyon */
var BOL={loca:['Velvet booth','Curved red velvet with zebra seats.'],avize:['Under the chandelier','The middle of the room, beneath the rings of light.'],kose:['Quiet corner','Small tables beside the red blossom.'],buyuk:['The long table','One table for the whole party.']};
var bolge='',kisi=2,gun=null,sR=q('#saat');
function bolgeYaz(){qa('.isk').forEach(function(i){i.classList.toggle('yan',i.getAttribute('data-b')===bolge);i.classList.remove('on')});q('#bolge-yazi').textContent=bolge?BOL[bolge][0]+'. '+BOL[bolge][1]:'Four places to sit. Light one up.'}
qa('.bol').forEach(function(l){var i=q('input',l),im=q('.isk[data-b='+i.value+']');i.addEventListener('change',function(){bolge=i.value;bolgeYaz()});
  l.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'&&bolge!==i.value)im.classList.add('on')});l.addEventListener('pointerleave',function(){im.classList.remove('on')})});
qa('.plan .isk').forEach(function(i){i.loading='lazy'});
qa('.say button').forEach(function(b){b.addEventListener('click',function(){kisi=Math.max(1,Math.min(20,kisi+ +b.getAttribute('data-k')));q('#kisi').textContent=kisi})});
function ilkDk(t){var a=S[sube].ac;if(t===simdi.t){while(a<simdi.dk+30)a+=30}return a}
function gunler(){var k=q('#gunler'),h='',son=0;if(!k)return;if(gun===null||gun<simdi.t)gun=simdi.t;
  for(var i=0,n=0;n<14;i++){var t=simdi.t+i*864e5,d=new Date(t),g=d.getUTCDay();if(ilkDk(t)>kapanis(g)-60){if(gun===t)gun=t+864e5;continue}n++;
    h+='<label><input type="radio" name="gun" value="'+t+'"'+(t===gun?' checked':'')+' aria-label="'+GUN[g]+', '+AY[d.getUTCMonth()]+' '+d.getUTCDate()+(i===0?', today':'')+'"><span aria-hidden="true">'+(i===0?'Tonight':GUN[g].slice(0,3))+'</span><b aria-hidden="true">'+d.getUTCDate()+'</b><span aria-hidden="true">'+AY[d.getUTCMonth()].slice(0,3)+'</span></label>'}
  k.innerHTML=h;saatKur(true)}
q('#gunler').addEventListener('change',function(e){gun=+e.target.value;saatKur()});
var bas=780,dk=1200;
function saatKur(){var g=new Date(gun).getUTCDay();bas=ilkDk(gun);var son=kapanis(g)-60;sR.max=(son-bas)/30;dk=Math.max(bas,Math.min(son,dk));sR.value=(dk-bas)/30;q('#uc1').textContent=saatYaz(bas,1);q('#uc2').textContent=saatYaz(son,1);saatY()}
function dilim(){var g=new Date(gun).getUTCDay();return dk<1020?'Afternoon':dk<1440?'Evening':'After midnight, '+GUN[(g+1)%7].slice(0,3)}
function dolgu(r){r.style.setProperty('--d',(r.max>r.min?(r.value-r.min)/(r.max-r.min)*100:0)+'%')}
function saatY(){dk=bas+sR.value*30;var y=saatYaz(dk);q('#saat-b').textContent=y;q('#saat-k').textContent=dilim();sR.setAttribute('aria-valuetext',y+', '+dilim());dolgu(sR)}
sR.addEventListener('input',saatY);
qa('.saat button').forEach(function(b){b.addEventListener('click',function(){sR.value=+sR.value+ +b.getAttribute('data-t');saatY()})});
var SAYI=['','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve'],davM='';
q('#rez').addEventListener('submit',function(e){e.preventDefault();
  if(!bolge){var p=q('.plan');p.scrollIntoView({block:'center',behavior:AZ.matches?'auto':'smooth'});q('#bolge-yazi').textContent='Choose a part of the room first.';soyle('Choose a part of the room first');q('.bol input').focus({preventScroll:true});return}
  var d=new Date(gun),g=GUN[d.getUTCDay()]+', '+AY[d.getUTCMonth()]+' '+d.getUTCDate(),s=S[sube],gece=dk>=1440?' (after midnight)':'';
  q('#dv-b').textContent=kisi===1?'A table for one':'A table for '+(SAYI[kisi]||kisi);
  var L=[['Where',s.ad],['Night of',g],['Arrive at',saatYaz(dk)+gece],['Seated',BOL[bolge][0]]],kc=Object.keys(masa).length;
  if(kc)L.push(['Noted for the table',kc===1?'1 dish':kc+' dishes']);
  q('#dv').innerHTML=L.map(function(x){return'<div><dt>'+x[0]+'</dt><dd>'+x[1]+'</dd></div>'}).join('');
  davM='Arcadian '+s.ad+', '+s.adr+'\n'+g+', '+saatYaz(dk)+gece+'\n'+kisi+(kisi===1?' guest, ':' guests, ')+BOL[bolge][0]+(kc?'\n'+masaMetin():'')+'\nDemo only, no booking has been made. To book: '+s.tel;
  ac('#davet')});
q('#dv-k').addEventListener('click',function(){kopyala(davM,'Details copied')});
function ac(s){var d=q(s);if(d.showModal)d.showModal();else d.setAttribute('open','');var b=q('[tabindex="-1"]',d);if(b)b.focus({preventScroll:true});d.scrollTop=0}
qa('dialog').forEach(function(d){d.addEventListener('click',function(e){if(e.target===d||e.target.closest('[data-kapat]'))d.close?d.close():d.removeAttribute('open')})});

/* menü: sekme, arama, süzgeç */
var sek=qa('.sekme button'),pan=qa('.pan'),aktif='t-k',ara=q('#ara');
function sekSec(id,od){aktif=id;sek.forEach(function(b){var a=b.id===id;b.setAttribute('aria-selected',a);b.tabIndex=a?0:-1;if(a&&od)b.focus()});pan.forEach(function(p){p.hidden=p.getAttribute('aria-labelledby')!==id});q('#suz-ac').hidden=id!=='t-k';if(id!=='t-k')suzAc(false);suz(true);if(id!=='t-k')bosSahne()}
sek.forEach(function(b,i){b.addEventListener('click',function(){sekSec(b.id)});b.addEventListener('keydown',function(e){var n=e.key==='ArrowRight'?i+1:e.key==='ArrowLeft'?i-1:e.key==='Home'?0:e.key==='End'?2:-9;if(n===-9)return;e.preventDefault();sekSec(sek[(n+3)%3].id,true)})});
D.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-sek]');if(a){sekSec(a.getAttribute('data-sek'))}});
var acik=false;function suzAc(v){acik=v;q('#suz').hidden=!v;q('#suz-ac').setAttribute('aria-expanded',v)}
q('#suz-ac').addEventListener('click',function(){suzAc(!acik)});
var duz=function(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')},YE=qa('.ye').map(function(l){return{l:l,m:duz((q('h4',l).textContent+' '+qa('div>p:not(.tag)',l).map(function(p){return p.textContent}).join(' '))),c:(l.getAttribute('data-c')||'').split(' '),a:l.hasAttribute('data-a'),p:l.closest('.pan')}}),son=[];
function suz(hemen){var g=qa('#gizle :checked').map(function(i){return i.value}),h=q('#aci :checked').value,s=duz(ara.value.trim()).split(/\s+/).filter(Boolean),P=pan.filter(function(p){return!p.hidden})[0],n=0,top=0,k=aktif==='t-k',sayi=(k?g.length+(h?1:0):0);
  YE.forEach(function(y){if(y.p!==P)return;top++;var o=s.every(function(w){return y.m.indexOf(w)>=0});if(k){if(g.some(function(x){return y.c.indexOf(x)>=0}))o=false;if(h&&(h==='1')!==y.a)o=false}y.o=o;if(o)n++;
    clearTimeout(y.t);if(o){if(y.l.hidden){y.l.hidden=false;if(!hemen&&!AZ.matches){y.l.classList.add('sonuk');y.l.offsetWidth}}y.l.classList.remove('sonuk')}else if(!y.l.hidden){y.l.classList.add('sonuk');if(hemen||AZ.matches)y.l.hidden=true;else y.t=setTimeout(function(){y.l.hidden=true;grupla(P)},430)}});
  H.classList.toggle('suzuk',sayi>0);grupla(P);q('#suz-ac').textContent=sayi?'Filters ('+sayi+')':'Filters';
  var ad=k?'dishes':aktif==='t-b'?'drinks':'options';q('#sayim').textContent=n===top?top+' '+ad:'Showing '+n+' of '+top+' '+ad;q('#temizle').hidden=!(sayi||s.length);q('#bos').hidden=n>0}
var hepsi=false;function grupla(P){var ozet=!hepsi&&aktif==='t-k'&&!ara.value.trim()&&!H.classList.contains('suzuk');qa('.grup',P).forEach(function(g,i){g.hidden=(ozet&&i>1)||!qa('.ye',g).some(function(l){return!l.hidden})});q('#dahasi').hidden=!ozet;q('#kat').hidden=aktif!=='t-k'}
function tumu(){hepsi=true;grupla(pan[0])}
q('#dahasi').addEventListener('click',function(){tumu();var h=q('#p-k .grup:nth-child(3) .ekle');h.focus({preventScroll:true})});q('#kat').addEventListener('click',function(e){if(e.target.closest('a'))tumu()});
var aT;ara.addEventListener('input',function(){clearTimeout(aT);aT=setTimeout(suz,140)});qa('#gizle input,#aci input').forEach(function(i){i.addEventListener('change',function(){suz()})});
q('#temizle').addEventListener('click',function(){ara.value='';qa('#gizle :checked').forEach(function(i){i.checked=false});q('#aci input').checked=true;suz();q('#ara').focus()});
/* tabaktaki ışık */
var sah=q('#sahne'),sahS='Arcadian Meat Platter',genis=matchMedia('(min-width:1081px)'),sT;
function fiyatYaz(l){return l.getAttribute('data-p').split(',').map(function(x){return'$'+x.split(':').pop()}).join(' / ')}
function goster(l){qa('.ye.isikta').forEach(function(x){if(x!==l)x.classList.remove('isikta')});l.classList.add('isikta');if(!genis.matches)return;var ad=q('h4',l).textContent;if(ad===sahS)return;sahS=ad;var f=l.getAttribute('data-f'),p=q('div>p:not(.tag)',l),im=null;
  function bas_(){if(sahS!==ad)return;sah.innerHTML='';if(im)sah.appendChild(im);else{var y=D.createElement('p');y.className='yaz';y.textContent=p?p.textContent.replace(/\. Served.*$/,''):l.closest('.grup').querySelector('h3').textContent;sah.appendChild(y)}var c=D.createElement('figcaption');c.innerHTML='<b></b><span></span>';c.firstChild.textContent=ad;c.lastChild.textContent=fiyatYaz(l);sah.appendChild(c);sah.classList.remove('git')}
  sah.classList.add('git');clearTimeout(sT);sT=setTimeout(function(){if(f){im=new Image();im.alt='';im.onload=bas_;im.onerror=function(){im=null;bas_()};im.src=YOL+'d-'+f+'.webp'}else bas_()},AZ.matches?0:260)}
function bosSahne(){var P=pan.filter(function(p){return!p.hidden})[0],l=q('.ye',P);if(l&&genis.matches){goster(l);l.classList.remove('isikta')}}
var hT;qa('.menu .pan').forEach(function(p){p.addEventListener('pointerover',function(e){if(e.pointerType!=='mouse')return;var l=e.target.closest('.ye');clearTimeout(hT);if(l)hT=setTimeout(function(){goster(l)},90)});p.addEventListener('click',function(e){var l=e.target.closest('.ye');if(l)goster(l)});p.addEventListener('focusin',function(e){var l=e.target.closest('.ye');if(l)goster(l)})});
/* masam */
var masa={};try{masa=JSON.parse(sessionStorage.getItem('arc-masa')||'{}')||{}}catch(e){}
function masaTop(){return Object.keys(masa).reduce(function(t,k){return t+masa[k].f*masa[k].n},0)}
function masaMetin(){return Object.keys(masa).map(function(k){return masa[k].n+' x '+k+', '+para(masa[k].f*masa[k].n)}).join('\n')+'\nTotal '+para(masaTop())+' before tax'}
function masaYaz(){try{sessionStorage.setItem('arc-masa',JSON.stringify(masa))}catch(e){}var K=Object.keys(masa),n=K.reduce(function(t,k){return t+masa[k].n},0),b=q('#masa-ac');b.hidden=!n||etkGor;b.textContent='My table ('+n+') '+para(masaTop());
  qa('.ye').forEach(function(l){var ad=q('h4',l).textContent,v=K.some(function(k){return k===ad||k.indexOf(ad+' for ')===0}),e=q('.ekle',l);e.classList.toggle('var',v);e.setAttribute('aria-pressed',v);e.textContent=v?'✓':'+';e.setAttribute('aria-label',(v?'Remove ':'Add ')+ad+(v?' from':' to')+' my table')});
  var u=q('#ms');u.innerHTML='';K.forEach(function(k){var li=D.createElement('li');li.innerHTML='<b></b><div class="adet"><button type="button">−</button><span></span><button type="button">+</button></div><span class="not"></span>';q('b',li).textContent=k;q('.adet span',li).textContent=masa[k].n;q('.not',li).textContent=para(masa[k].f*masa[k].n);
    qa('button',li).forEach(function(x,i){x.setAttribute('aria-label',(i?'One more ':'One fewer ')+k);x.addEventListener('click',function(){masa[k].n+=i?1:-1;var bit=masa[k].n<1;if(bit)delete masa[k];masaYaz();if(!Object.keys(masa).length){q('#masam').close();return}var sir=qa('#ms li').filter(function(y){return q('b',y).textContent===k})[0];(sir?qa('button',sir)[i]:q('#ms-b')).focus()})});u.appendChild(li)});q('#ms-t').textContent=para(masaTop())}
D.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.ekle');if(!b)return;var l=b.closest('.ye'),ad=q('h4',l).textContent,p=l.getAttribute('data-p').split(',')[0].split(':'),k=p.length>1?ad+' '+p[0]:ad,v=b.classList.contains('var');
  if(v)Object.keys(masa).forEach(function(x){if(x===ad||x.indexOf(ad+' for ')===0)delete masa[x]});else masa[k]={f:+p[p.length-1],n:1};masaYaz();soyle(v?'Removed from my table':k+' noted on my table')});
q('#masa-ac').addEventListener('click',function(){ac('#masam')});
/* etkinlik bölümünde My table düğmesi yazıların üstüne biniyordu: bölüm ekrandayken hidden (tıklanmaz, klavye uğramaz), liste durur */
new IntersectionObserver(function(){var r=q('#events').getBoundingClientRect();etkGor=r.top<innerHeight&&r.bottom>0;D.documentElement.classList.toggle('etkinlikte',etkGor);if(etkGor&&soy)soy.classList.remove('on');q('#masa-ac').hidden=etkGor||!Object.keys(masa).length}).observe(q('#events'));q('#ms-k').addEventListener('click',function(){kopyala(masaMetin(),'List copied')});

/* etkinlik paketi */
var mk=q('#masa'),kat={},pkM='';
function katman(rol,ad,sinif){var var_=kat[rol];if(var_&&var_.ad===ad)return;kat[rol]={ad:ad};var eski=qa('[data-r='+rol+']',mk);
  function sil(){eski.forEach(function(x){x.style.opacity=0;setTimeout(function(){x.remove()},AZ.matches?0:850)})}
  if(!ad){sil();return}var im=new Image();im.alt='';im.className=sinif;im.setAttribute('data-r',rol);im.style.opacity=0;im.onload=function(){if(kat[rol].ad!==ad)return;if(rol==='taban'){var ilk=q('.k',mk)||q('#serit');mk.insertBefore(im,ilk)}else mk.insertBefore(im,q('#serit'));im.offsetWidth;im.style.opacity='';if(rol==='taban')setTimeout(function(){eski.forEach(function(x){x.remove()})},AZ.matches?0:850);else sil();if(sinif.indexOf('mum')>=0)setTimeout(function(){im.classList.add('can')},900)};im.src=YOL+ad}
q('img',mk).setAttribute('data-r','taban');kat.taban={ad:'m-tadim11.webp'};
var gorundu=false;
function etk(){var F=q('#etk');if(!F)return;var tur=q('#tur :checked').value,n=+q('#ek').value,y=q('#yemek :checked').value,m=+q('#mok :checked').value,sus=qa('#sus :checked').map(function(i){return i.value}),var_=function(x){return sus.indexOf(x)>=0},tad=y[0]==='t';
  q('#ek-s').textContent=n;q('#ek').setAttribute('aria-valuetext',n+' guests');dolgu(q('#ek'));q('#mok-b').textContent=tad?'An extra round of mocktails':'Mocktails for everyone';q('#mok-0').textContent=tad?'One each is included':'None';
  var L=[],t=0,ekle=function(a,f){L.push([a,f]);if(typeof f==='number')t+=f};
  if(tad){var b=+y.slice(1);ekle(n+' × Four-Course Tasting, '+(b===60?'no beef':'steak selection'),n*b)}
  else{var a4=Math.floor(n/4),r=n%4,ad=y==='pc'?'Arcadian Chicken Platter':'Arcadian Meat Platter',f4=y==='pc'?120:160,f2=y==='pc'?65:80;if(r===3){a4++;r=0}if(a4)ekle(a4+' × '+ad+' for 4',a4*f4);if(r)ekle('1 × '+ad+' for 2',f2)}
  if(m)ekle(n+' × '+(m===13?'Chilled mocktail':m===15?'The Arcadian Jewel':'Watermelon Blast'),n*m);
  var SA={mum:'candles',gul:'rose petals',neon:'flower arch with neon'},sy=sus.map(function(x){return SA[x]}).join(', ');
  if(sy)L.push([sy.charAt(0).toUpperCase()+sy.slice(1),'On request']);L.push(['Room and set-up','On request']);
  q('#pk-b').textContent=tur+' for\u00a0'+n+', '+S[sube].ad.replace(' ','\u00a0');q('#pk').innerHTML=L.map(function(x){return'<li><span>'+x[0]+'</span><span>'+(typeof x[1]==='number'?para(x[1]):x[1])+'</span></li>'}).join('');q('#tutar').textContent=para(t);q('#serit').innerHTML='<span>'+tur+' for '+n+'</span><b>'+para(t)+'</b>';
  pkM=tur+' at Arcadian '+S[sube].ad+', '+n+' guests\n'+L.map(function(x){return x[0]+': '+(typeof x[1]==='number'?para(x[1]):x[1].toLowerCase())}).join('\n')+'\nFood and drinks: '+para(t)+' (estimate only, before tax)\nPhone: '+S[sube].tel;
  var v=(tad?'tadim':'tepsi')+(var_('gul')?'1':'0')+(tad||m?'1':'0');
  mk.setAttribute('aria-label','Illustration of your table: '+(tad?'plated courses':'sharing platters')+(tad||m?' with mocktails':'')+(sy?', '+sy:'')+(var_('neon')&&(tur==='Birthday'||tur==='Anniversary')?', reading Happy '+tur:'')+'.');
  if(!gorundu)return;katman('taban','m-'+v+'.webp','');katman('mum',var_('mum')?'m-'+v+'-mum.webp':'','k mum');katman('neon',var_('neon')?'m-'+v+'-neon.webp':'','k');katman('yazi',var_('neon')?'m-'+(tur==='Birthday'?'dogum':tur==='Anniversary'?'yil':'ev')+'.webp':'','k')}
q('#etk').addEventListener('input',etk);q('#etk').addEventListener('submit',function(e){e.preventDefault()});
q('#pk-k').addEventListener('click',function(){kopyala(pkM,'Package copied',this)});
new IntersectionObserver(function(e,o){if(e[0].isIntersecting){o.disconnect();gorundu=true;etk()}},{rootMargin:'500px'}).observe(mk);

/* harita */
qa('.har').forEach(function(b){b.addEventListener('click',function(){var k=D.createElement('div');k.className='harita';var f=D.createElement('iframe');f.title='Map: '+b.getAttribute('data-q');f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';f.src='https://www.google.com/maps?q='+encodeURIComponent(b.getAttribute('data-q'))+'&output=embed';k.appendChild(f);b.replaceWith(k)})});

new IntersectionObserver(function(e){D.body.classList.toggle('ust-de',e[0].isIntersecting)},{rootMargin:'-90px 0px 0px'}).observe(q('#opening'));
/* ışık bulunduğun bölüme düşer: üst menü, alt çubuk, bölüm zemini */
(function(){var B=qa('main>section'),NV={opening:'',lounges:'lounges',reserve:'',menu:'menu',bar:'bar',events:'events',shisha:'menu',visit:'visit'},AL={menu:0,bar:0,shisha:0,events:2},T=q('#tepsi'),ta=qa('a',T),ust=qa('.bar nav a'),su=null;
  function yak(id){if(id===su)return;su=id;ust.forEach(function(a){a.getAttribute('href')==='#'+NV[id]?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')});var i=id in AL?AL[id]:1;T.style.setProperty('--i',i);ta.forEach(function(a,k){k===i?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')})}
  var o=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting)yak(x.target.id)})},{rootMargin:'-46% 0px -53%'});B.forEach(function(b){o.observe(b)});
  if(!AZ.matches){var z=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){z.unobserve(x.target);x.target.classList.remove('kapali')}})},{rootMargin:'0px 0px -38%'});qa('.sec').forEach(function(b){if(b.getBoundingClientRect().top>innerHeight*.6)b.classList.add('kapali');z.observe(b)})}
  if(matchMedia('(hover:hover)').matches)D.addEventListener('pointermove',function(e){var b=e.target.closest&&e.target.closest('.btn');if(b){var r=b.getBoundingClientRect();b.style.setProperty('--x',Math.round((1-(e.clientX-r.left)/r.width)*100))}},{passive:true});
  /* davetiye: kart imlece ve parmağa göre eğilir, yaldız parlar */
  var K=q('#davet .dav'),d=q('#davet');function eg(x,y){var r=d.getBoundingClientRect(),a=(x-r.left)/r.width,c=(y-r.top)/r.height;K.style.setProperty('--fx',a*100+'%');K.style.setProperty('--fy',c*100+'%');if(!AZ.matches){K.style.setProperty('--ey',((a-.5)*9).toFixed(2)+'deg');K.style.setProperty('--ex',((.5-c)*7).toFixed(2)+'deg')}}
  d.addEventListener('pointermove',function(e){eg(e.clientX,e.clientY)},{passive:true});d.addEventListener('touchmove',function(e){var t=e.touches[0];if(t)eg(t.clientX,t.clientY)},{passive:true});
  ['pointerleave','touchend','close'].forEach(function(n){d.addEventListener(n,function(){['--ex','--ey','--fx','--fy'].forEach(function(v){K.style.removeProperty(v)})},{passive:true})});
})();
subeYaz();masaYaz();sekSec('t-k');setInterval(durumYaz,30000);

/* ---- WebGL ortak ---- */
function gl_(c,alfa,fs){var g=c.getContext('webgl',{alpha:alfa,antialias:false,premultipliedAlpha:true,powerPreference:'high-performance'});if(!g)return null;
  function s(t,k){var o=g.createShader(t);g.shaderSource(o,k);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS)){console.warn(g.getShaderInfoLog(o));return null}return o}
  var p=g.createProgram(),v=s(g.VERTEX_SHADER,'attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x,1.-a.y);gl_Position=vec4(a*2.-1.,0,1);}'),f=s(g.FRAGMENT_SHADER,'#ifdef GL_FRAGMENT_PRECISION_HIGH\nprecision highp float;\n#else\nprecision mediump float;\n#endif\nvarying vec2 v;'+fs);if(!v||!f)return null;
  g.attachShader(p,v);g.attachShader(p,f);g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))return null;g.useProgram(p);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),g.STATIC_DRAW);var l=g.getAttribLocation(p,'a');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
  var U={};return{g:g,u:function(n){return U[n]||(U[n]=g.getUniformLocation(p,n))},doku:function(b,im,tekrar){var t=g.createTexture();g.activeTexture(g.TEXTURE0+b);g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);var w=tekrar?g.REPEAT:g.CLAMP_TO_EDGE;g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);if(im)g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);return t},ciz:function(){g.drawArrays(g.TRIANGLE_STRIP,0,4)}}}
function boy(c,but){var r=c.getBoundingClientRect(),o=Math.min(devicePixelRatio||1,2),k=Math.min(o,Math.sqrt(but/Math.max(1,r.width*r.height))),w=Math.max(2,Math.round(r.width*k)),h=Math.max(2,Math.round(r.height*k));if(c.width!==w||c.height!==h){c.width=w;c.height=h}return r}
function kapla(W,h,iw,ih,px,py){var s=Math.max(W/iw,h/ih),cx=W/(iw*s),cy=h/(ih*s);return[cx,cy,(1-cx)*px,(1-cy)*py]}
var yum=function(a,b,x){x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};

/* ---- açılış: ışığı ziyaretçi taşır ---- */
(function(){
  var hero=q('#opening'),c=q('#isik'),im=q('#salon'),sal=q('#salter'),gec=q('#gec'),ilk=H.classList.contains('intro');
  function bitir(){H.classList.remove('intro');H.classList.remove('bas');gec.hidden=true;kayit('arc-lit','1')}
  if(AZ.matches){H.classList.remove('intro');return}
  var X=gl_(c,false,'uniform sampler2D S,I,M,A;uniform vec4 C,Q;uniform vec2 P,W;uniform float a,K,L,V,B,F;uniform vec3 N;'+
  'void main(){vec2 s=v*vec2(a,1.),d=s-P;float r2=dot(d,d);vec2 u=v*C.xy+C.zw;vec4 i=texture2D(I,u);vec3 c=texture2D(S,u).rgb;c*=c;'+
  'vec2 e=vec2(.0035,0.);float zx=texture2D(I,u+e.xy).r-texture2D(I,u-e.xy).r,zy=texture2D(I,u+e.yx).r-texture2D(I,u-e.yx).r;vec3 n=normalize(vec3(-zx*5.,-zy*5.,1.));'+
  'float f=1./(1.+r2*W.x+(i.r-.4)*(i.r-.4)*1.6);f*=f;float g=max(dot(n,normalize(vec3(-d,.32))),0.);'+
  'float t=L-i.g,on=smoothstep(-.02,.13,t)*(1.+.55*exp(-pow((t-.10)*13.,2.)));vec3 sicak=vec3(1.,.74,.45);'+
  'vec3 o=c*on*B+c*sicak*f*(.25+g)*K*4.2+c*i.b*on*(1.-B)*.85;'+
  'if(V<1.){vec2 q=v*Q.xy+Q.zw;vec3 m=texture2D(M,q).rgb;m*=m;float dam=smoothstep(.015,.22,m.r-m.b*.4);float ff=1./(1.+r2*W.y);ff*=ff;vec3 mo=m*(.02+ff*2.6*K)+m*vec3(1.,.8,.5)*dam*pow(max(0.,1.-sqrt(r2)*1.25),3.)*3.*K;o=mix(mo,o,V);}'+
  'if(F>0.){vec2 l=vec2((s.x-N.x)/(N.z*.686)+.5,(s.y-N.y)/N.z+.5);if(l.x>0.&&l.x<1.&&l.y>0.&&l.y<1.){vec4 z=texture2D(A,l);vec3 k=z.rgb*z.rgb;vec2 h=vec2(.006,.004);float gx=dot(texture2D(A,l+vec2(h.x,0.)).rgb-texture2D(A,l-vec2(h.x,0.)).rgb,vec3(.4)),gy=dot(texture2D(A,l+vec2(0.,h.y)).rgb-texture2D(A,l-vec2(0.,h.y)).rgb,vec3(.4));vec3 nn=normalize(vec3(-gx,-gy,.8));float ff=1./(1.+r2*5.);float sp=pow(max(dot(nn,normalize(vec3(-d,.22))),0.),14.);vec3 li=k*(.07+ff*ff*1.5*K)+vec3(1.,.76,.4)*sp*ff*.9*K*(.2+k);o=mix(o,li,z.a*F);}}'+
  'o=o/(1.+max(o-.75,0.)*.6);float gr=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);gl_FragColor=vec4(sqrt(max(o,0.))+(gr-.5)/255.,1.);}');
  if(!X){H.classList.remove('intro');return}
  var g=X.g,dik=/salon-m/.test(im.currentSrc||'')||(innerWidth<=760&&innerHeight>innerWidth),hazir=0,kayip=false,kare=0,gor=true,t0=0,r,DU={x:.2,y:.8,hx:.2,hy:.8,k:0,hk:0,L:ilk?0:1.3,V:ilk?0:1,B:1,hB:1,F:ilk?1:0},dokun=false,sicB=0,istedi=performance.now();
  if(ilk){gec.hidden=false;gec.addEventListener('click',function(){atla()})}
  var R=['salon-'+(dik?'m':'d'),'isik-'+(dik?'m':'d')].concat(ilk?['mermer'+(dik?'-m':''),'aslan']:[]),G=[],bek=R.length,iptal=false;
  function yukle(){R.forEach(function(n,i){var x=new Image();x.onload=function(){G[i]=x;if(!--bek)basla()};x.onerror=function(){iptal=true;bitir()};x.src=YOL+n+'.webp'})}
  function basla(){if(iptal)return;if(ilk&&performance.now()-istedi>2600){DU.V=1;DU.L=1.3;DU.F=0;ilk=false;bitir()}
    G.forEach(function(x,i){X.doku(i,x)});['S','I','M','A'].forEach(function(n,i){g.uniform1i(X.u(n),i<G.length?i:0)});hazir=1;olc();t0=performance.now();c.classList.add('on');sal.hidden=false;iste()}
  function olc(){r=boy(c,matchMedia('(pointer:coarse)').matches?1100000:1600000);g.viewport(0,0,c.width,c.height);var a=r.width/r.height;g.uniform1f(X.u('a'),a);var C=dik?kapla(r.width,r.height,1000,1361,.5,.5):kapla(r.width,r.height,2000,1333,.34,.5);DU.C=C;DU.a=a;g.uniform4fv(X.u('C'),C);g.uniform4fv(X.u('Q'),dik?kapla(r.width,r.height,640,1152,.5,.5):kapla(r.width,r.height,1400,840,.5,.5));g.uniform2f(X.u('W'),a<1?15:9,a<1?11:6.5);im.style.objectPosition=dik?'50% 50%':'';kir=1}
  var kir=0;
  function iste(){if(!kare&&gor&&hazir&&!kayip)kare=requestAnimationFrame(ciz)}
  function atla(){if(!ilk)return;t0=-1e9;iste()}
  function ciz(n){kare=0;var devam=false;
    if(ilk){var t=(n-t0)/1000;devam=true;DU.L=yum(.95,2.35,t)*1.25;DU.V=yum(.85,1.55,t);DU.F=1-yum(1.35,2.05,t);if(!dokun){var y=yum(0,.8,t);DU.x=DU.a*(.12+.40*y);DU.y=.86-.5*Math.sin(y*1.35);DU.k=yum(0,.25,t)*(1-yum(1.5,2.3,t))*1.15}else DU.k=1.15;
      if(t>1.45&&!H.classList.contains('bas'))H.classList.add('bas');
      if(t>=2.4){ilk=false;DU.F=0;DU.V=1;DU.L=1.3;DU.hk=dokun?.3:0;bitir()}}
    var hiz=.16;DU.x+=(DU.hx*(dokun||!ilk?1:0)+(dokun||!ilk?0:DU.x)-DU.x)*hiz;DU.y+=((dokun||!ilk?DU.hy:DU.y)-DU.y)*hiz;if(!ilk){DU.k+=(DU.hk-DU.k)*.09;DU.B+=(DU.hB-DU.B)*.055;if(Math.abs(DU.hx-DU.x)+Math.abs(DU.hy-DU.y)+Math.abs(DU.hk-DU.k)+Math.abs(DU.hB-DU.B)>.004)devam=true}
    var C=DU.C,tx=dik?.41:.336,ty=.39,y1=yum(.9,2,(n-t0)/1000),px=(tx-C[2])/C[0]*DU.a,py=(ty-C[3])/C[1],bx=DU.a/2,by=dik?.36:.42,bh=dik?.36:.5,lh=.15/C[1];
    g.uniform3f(X.u('N'),bx+(px-bx)*y1,by+(py-by)*y1,bh+(lh-bh)*y1);
    g.uniform2f(X.u('P'),DU.x,DU.y);g.uniform1f(X.u('K'),DU.k);g.uniform1f(X.u('L'),DU.L);g.uniform1f(X.u('V'),DU.V);g.uniform1f(X.u('B'),DU.B);g.uniform1f(X.u('F'),DU.F);X.ciz();if(devam||kir){kir=0;iste()}}
  function yer(x,y){var b=hero.getBoundingClientRect();DU.hx=(x-b.left)/b.height;DU.hy=(y-b.top)/b.height;if(!dokun&&!ilk&&DU.k<.02){DU.x=DU.hx;DU.y=DU.hy}dokun=true;DU.hk=sicB?1.25:.34;iste()}
  hero.addEventListener('pointermove',function(e){if(e.pointerType==='mouse')yer(e.clientX,e.clientY)},{passive:true});
  hero.addEventListener('pointerleave',function(){dokun=false;DU.hk=sicB?.8:0;iste()});
  ['touchstart','touchmove'].forEach(function(o){hero.addEventListener(o,function(e){var t=e.touches[0];if(t)yer(t.clientX,t.clientY)},{passive:true})});
  hero.addEventListener('touchend',function(){DU.hk=sicB?1.1:0;dokun=false;iste()},{passive:true});
  sal.addEventListener('click',function(){sicB=!sicB;sal.setAttribute('aria-pressed',sicB);q('span',sal).textContent=sicB?'Turn the lights up':'Turn the lights down';DU.hB=sicB?.035:1;DU.hk=sicB?1.2:0;if(sicB){DU.hx=DU.a*(dik?.5:.42);DU.hy=.42;if(DU.k<.05){DU.x=DU.hx;DU.y=DU.hy}}iste();if(sicB)soyle(matchMedia('(hover:none)').matches?'Move your finger to carry the light':'Move the pointer to carry the light')});
  new IntersectionObserver(function(e){gor=e[0].isIntersecting;iste()}).observe(hero);
  var bT;addEventListener('resize',function(){clearTimeout(bT);bT=setTimeout(function(){if(hazir){olc();iste()}},120)});
  c.addEventListener('webglcontextlost',function(e){e.preventDefault();kayip=true;c.classList.remove('on');bitir()});
  ilk?yukle():(D.readyState==='complete'?yukle():addEventListener('load',yukle));
})();

/* ---- duman: kaydırdıkça açılır, parmak ve fare de dağıtır ---- */
(function(){
  var bol=q('#bar'),sis=q('#sis'),c=q('canvas',sis),h2=q('h2',sis),son=q('.son',sis),res=q('picture img',sis);if(AZ.matches){c.remove();return}
  var X=null,g,kare=0,gor=false,p=0,hp=0,r,t0=performance.now(),sd=D.createElement('canvas'),sx=sd.getContext('2d'),kirli=true,izT=0;sd.width=sd.height=96;sx.fillStyle='#000';sx.fillRect(0,0,96,96);
  function gurultu(){var n=256,o=new Uint8Array(n*n*4),T=[];for(var k=0;k<2;k++){var a=new Float32Array(n*n);[[4,.5],[8,.27],[16,.14],[32,.07],[64,.03]].forEach(function(q_){var m=q_[0],z=[];for(var i=0;i<m*m;i++)z.push(Math.random());for(var y=0;y<n;y++)for(var x=0;x<n;x++){var u=x/n*m,w=y/n*m,xi=u|0,yi=w|0,fx=u-xi,fy=w-yi;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);var x2=(xi+1)%m,y2=(yi+1)%m;a[y*n+x]+=q_[1]*((z[yi*m+xi]*(1-fx)+z[yi*m+x2]*fx)*(1-fy)+(z[y2*m+xi]*(1-fx)+z[y2*m+x2]*fx)*fy)}});T.push(a)}
    for(var i=0;i<n*n;i++){o[i*4]=Math.max(0,Math.min(255,(T[0][i]-.5)*430+128));o[i*4+1]=Math.max(0,Math.min(255,(T[1][i]-.5)*430+128));o[i*4+3]=255}return o}
  function kur(){X=gl_(c,true,'uniform sampler2D N,W;uniform float a,p,t;uniform vec2 K;void main(){vec2 s=v*vec2(a,1.)*max(1.,.62/a);vec2 b=K*vec2(a,1.)*max(1.,.62/a);'+
    'vec2 w=texture2D(N,s*.32+vec2(.012,-.02)*t).rg-.5;float f=texture2D(N,s*.42+w*.32+vec2(-.008,.026)*t).r;float f2=texture2D(N,s*1.15+w*.5+vec2(.015,.034)*t).g;f=f*.68+f2*.32;'+
    'vec2 d=(s-b)*vec2(.92,1.05);float r=length(d);float ac=p*1.75;float m=smoothstep(ac-.62,ac+.10,r+(f-.5)*.85+.04);float y=mix(.52+.62*f,1.02,(1.-p)*(1.-p)*.35);float yo=clamp(m*y*1.12,0.,1.);'+
    'float dip=smoothstep(.70,1.05,v.y)*smoothstep(.35,.8,f)*.42;yo=max(yo,dip*(1.-m));float el=texture2D(W,v).r;yo*=1.-el*.94;'+
    'float is=exp(-r*r*(5.5-p*2.));vec3 k=mix(vec3(.075,.052,.043),vec3(.70,.43,.24),is*(.34+.62*f))+vec3(.17,.125,.095)*pow(f,2.2)*(.6+is*.7);float kon=smoothstep(.35,.75,f);k*=.55+.7*kon;gl_FragColor=vec4(k*yo,yo);}');
    if(!X){c.remove();h2.style.top='';return false}g=X.g;var u=gurultu(),tx=g.createTexture();g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,tx);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,256,256,0,g.RGBA,g.UNSIGNED_BYTE,u);['WRAP_S','WRAP_T'].forEach(function(k){g.texParameteri(g.TEXTURE_2D,g['TEXTURE_'+k],g.REPEAT)});g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);X.doku(1,sd);g.uniform1i(X.u('N'),0);g.uniform1i(X.u('W'),1);olc();return true}
  function olc(){r=boy(c,260000);g.viewport(0,0,c.width,c.height);var a=r.width/r.height;g.uniform1f(X.u('a'),a);if(a<1)g.uniform2f(X.u('K'),.47,.60);else g.uniform2f(X.u('K'),.47,.62)}
  function oku(){var b=bol.getBoundingClientRect(),v=innerHeight;hp=Math.max(0,Math.min(1,(-b.top+v*.12)/Math.max(1,b.height-v*1.12)))}
  function ciz(n){kare=0;if(!gor)return;p+=(hp-p)*.12;var ac=yum(.02,.86,p);
    h2.style.transform='translateY(calc(-50% - '+(yum(.12,.62,p)*Math.min(30,50-11800/innerHeight)).toFixed(2)+'vh)) scale('+(1-.34*yum(.12,.62,p)).toFixed(4)+')';son.style.opacity=yum(.5,.8,p).toFixed(3);son.style.visibility=p>.45?'visible':'hidden';res.style.transform='scale('+(1.14-.14*ac).toFixed(4)+')';
    if(n-izT>30){izT=n;sx.fillStyle='rgba(0,0,0,.035)';sx.fillRect(0,0,96,96);g.activeTexture(g.TEXTURE1);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,sd)}
    g.uniform1f(X.u('p'),ac);g.uniform1f(X.u('t'),((n-t0)/1000)%4000);X.ciz();kare=requestAnimationFrame(ciz)}
  function sur(x,y){var b=c.getBoundingClientRect(),u=(x-b.left)/b.width*96,w=(y-b.top)/b.height*96,a=b.width/b.height,R=a<1?26:15;sx.save();sx.translate(u,w);sx.scale(1,a<1?a:a);var gr=sx.createRadialGradient(0,0,0,0,0,R);gr.addColorStop(0,'rgba(255,255,255,.34)');gr.addColorStop(1,'rgba(255,255,255,0)');sx.fillStyle=gr;sx.fillRect(-R,-R,2*R,2*R);sx.restore()}
  sis.addEventListener('pointermove',function(e){if(e.pointerType==='mouse')sur(e.clientX,e.clientY)},{passive:true});
  ['touchstart','touchmove'].forEach(function(o){sis.addEventListener(o,function(e){var t=e.touches[0];if(t)sur(t.clientX,t.clientY)},{passive:true})});
  addEventListener('scroll',function(){if(gor)oku()},{passive:true});
  new IntersectionObserver(function(e){gor=e[0].isIntersecting;if(gor){if(!X&&kur()===false){gor=false;return}oku();if(!kare)kare=requestAnimationFrame(ciz)}}).observe(bol);
  addEventListener('resize',function(){if(X&&g){olc();oku()}});
  c.addEventListener('webglcontextlost',function(e){e.preventDefault();gor=false;c.remove()});
})();
})();
