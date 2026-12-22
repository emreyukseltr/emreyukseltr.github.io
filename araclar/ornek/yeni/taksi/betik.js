/* --- dil: Türkçe sayfanın içinde, öbür altı dil media/dil/ornek/taksi.js dosyasında --- */
var TR=%%TR%%,PD=window.eyPD||null,DL=window.eyD||'tr',TRAD={en:'İngilizce',de:'Almanca',nl:'Felemenkçe',fr:'Fransızca',it:'İtalyanca',es:'İspanyolca'},ADV=!!temiz(Q.get('m'),48),AZ=matchMedia('(prefers-reduced-motion:reduce)').matches;
function t(k){var o=DL!=='tr'&&PD&&PD[DL];return(o&&o[k])||TR[k]||k}
function f2(s,a,b){return s.replace('{0}',a).replace('{1}',b)}
function bin(n){return String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g,DL==='en'?',':DL==='fr'?'\u202f':'.')}
/* --- örnek tarife: açılış, km başına, en az --- */
var AC=55,KM=36,EN=175,HM=Q.get('s')==='hastane',
YER=HM?[['y_hst',3],['y_tip',5],['y_otg',4],['y_car',2],['y_hvl',28],['y_bsk',0]]:[['y_otg',4],['y_car',2],['y_hst',3],['y_uni',7],['y_hvl',28],['y_bsk',0]],
S={y:0,k:YER[0][1],yer:''},G={k:0,u:AC,d:0},gk=0;
function ucret(k){return Math.max(EN,AC+Math.round(k)*KM)}
function sure(k){return Math.max(3,Math.round(Math.min(k,15)/.55+Math.max(0,k-15)/1.25))}
function vKm(v){return Math.round(1+179*Math.pow(v/1000,2.2))}
function kmV(k){return Math.round(1000*Math.pow((k-1)/179,1/2.2))}
/* --- yedi parçalı rakamlar --- */
var PR='<path class="a" d="M10 2h40l-8 9H18z"/><path class="b" d="M52 4v43l-4 3-5-5V13z"/><path class="c" d="M52 96V53l-4-3-5 5v32z"/><path class="d" d="M10 98h40l-8-9H18z"/><path class="e" d="M8 96V53l4-3 5 5v32z"/><path class="f" d="M8 4v43l4 3 5-5V13z"/><path class="g" d="M14 50l5-5h22l5 5-5 5H19z"/>';
function haneKur(e,t,o){var h='',i;for(i=0;i<t;i++)h+='<svg viewBox="4 0 52 100">'+PR+'</svg>';if(o){h+='<i></i>';for(i=0;i<o;i++)h+='<svg class="k" viewBox="4 0 52 100">'+PR+'</svg>'}e.innerHTML=h;e.r=$$('svg',e);e.n=t}
function haneYaz(e,tam,on){tam=String(tam);while(tam.length<e.n)tam=' '+tam;var s=(tam+(on||'')).split('');e.r.forEach(function(x,i){if(x.z!==s[i]){x.z=s[i];x.setAttribute('data-r',s[i])}})}
var hT=$('#hT'),hK=$('#hK'),hD=$('#hD');haneKur(hT,5,2);haneKur(hK,3,1);haneKur(hD,3,0);
function yaz(){var u=G.u.toFixed(2).split('.'),k=G.k.toFixed(1).split('.');haneYaz(hT,u[0],u[1]);haneYaz(hK,k[0],k[1]);haneYaz(hD,Math.round(G.d))}
function sayac(an){cancelAnimationFrame(gk);var a={k:G.k,u:G.u,d:G.d},b={k:S.k,u:ucret(S.k),d:sure(S.k)},t0=performance.now(),N=an&&!AZ?Math.min(1500,420+Math.abs(b.u-a.u)*1.3):0;
 (function f(z){var q=N?Math.max(0,Math.min(1,(z-t0)/N)):1;q=1-Math.pow(1-q,3);for(var n in G)G[n]=q<1?a[n]+(b[n]-a[n])*q:b[n];yaz();if(q<1)gk=requestAnimationFrame(f)})(t0)}
/* --- yol: taksiyi sürükleyince kilometre değişir --- */
var kmE=$('#km'),serit=$('#serit'),yk=0;
serit.style.setProperty('--oto',"url(\"data:image/svg+xml,"+encodeURIComponent("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 96 50'><rect x='4' y='7' width='89' height='41' rx='13' opacity='.45'/><rect x='2' y='3' width='90' height='42' rx='13' fill='#ffc703' stroke='#15120a' stroke-width='2'/><path d='M63 8q8 5 8 16t-8 16l-8-4V12z' fill='#2c3a42'/><path d='M21 9q-6 5-6 15t6 15l6-4V13z' fill='#2c3a42'/><path d='M30 7h23l-2 4H32zM30 41h23l-2-4H32z' fill='#2c3a42'/><rect x='36' y='13' width='11' height='22' rx='3' fill='#fffdf2' stroke='#15120a' stroke-width='2'/><path d='M85 9h5v8h-5zM85 31h5v8h-5z' fill='#fff6d6'/><path d='M3.500 11h4v7h-4zM3.500 30h4v7h-4z' fill='#e0351c'/></svg>")+"\")");
function yolYaz(v){kmE.value=v;serit.style.setProperty('--p',v/1000);kmE.setAttribute('aria-valuetext',S.k+' km')}
function yolGit(v){cancelAnimationFrame(yk);var a=+kmE.value,t0=performance.now();if(AZ){yolYaz(v);return}(function f(z){var q=Math.max(0,Math.min(1,(z-t0)/800));q=q<.5?2*q*q:1-Math.pow(-2*q+2,2)/2;yolYaz(a+(v-a)*q);if(q<1)yk=requestAnimationFrame(f)})(t0)}
/* --- fiş --- */
$('.yuva').addEventListener('scroll',function(){this.scrollTop=0});
function satir(d,a,b){return '<div'+(d?' class="'+d+'"':'')+'><dt>'+a+'</dt><dd>'+b+'</dd></div>'}
function fisYaz(bas){var k=S.k,u=ucret(k),ham=AC+k*KM,y=YER[S.y][0],h='';
 h+=y==='y_bsk'?satir('yz','<label for="adr">'+t('f1')+'</label>','<input id="adr" maxlength="70" autocomplete="off" placeholder="'+t('adrP')+'">'):satir('',t('f1'),t(y));
 h+=satir('',t('f5'),f2(t('dkk'),bin(sure(k))))+satir('',t('f2'),bin(AC)+' TL')+satir('',f2(t('f3'),bin(k)),bin(k*KM)+' TL');if(ham<EN)h+=satir('',t('f4'),bin(EN)+' TL');
 $('#fl').innerHTML=h;var a=$('#adr');if(a){a.value=S.yer;a.addEventListener('input',function(){S.yer=a.value})}
 $('#fT').textContent=bin(u)+' TL';$('#fN').textContent=t(k>=50?'fn2':'fn1');$('#mtr').classList.remove('dolu');
 if(bas&&!AZ){var f=$('#fis');f.classList.remove('bas_');void f.offsetWidth;f.classList.add('bas_')}}
var dz=0;function duyur(){clearTimeout(dz);dz=setTimeout(function(){$('#drm').textContent=S.k+' km, '+f2(t('dkk'),sure(S.k))+', '+t('yak')+' '+bin(ucret(S.k))+' TL'},700)}
function yerYaz(){$('#nere').innerHTML=YER.map(function(y,i){return '<label><input type="radio" name="y" value="'+i+'"'+(i===S.y?' checked':'')+'><span>'+t(y[0])+(y[1]?'<small>'+y[1]+' km</small>':'')+'</span></label>'}).join('')}
$('#nere').addEventListener('change',function(e){S.y=+e.target.value;var k=YER[S.y][1];if(k){S.k=k;yolGit(kmV(k))}sayac(1);fisYaz(1);duyur()});
kmE.addEventListener('input',function(){cancelAnimationFrame(yk);var b=S.y;S.k=vKm(+kmE.value);S.y=5;serit.style.setProperty('--p',kmE.value/1000);kmE.setAttribute('aria-valuetext',S.k+' km');if(b!==5){var r=$('#nere input[value="5"]');if(r)r.checked=true}var a=$('#adr');if(!a||b!==5)fisYaz(0);else{S.yer=a.value;var od=D.activeElement===a;fisYaz(0);if(od)$('#adr').focus()}sayac(0);duyur()});
/* klavyeyle her basış bir kilometre */
kmE.addEventListener('keydown',function(e){var d={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1,PageUp:10,PageDown:-10}[e.key];if(!d)return;e.preventDefault();kmE.value=kmV(Math.max(1,Math.min(180,S.k+d)));kmE.dispatchEvent(new Event('input',{bubbles:true}))});
/* mesaj işletmeye her zaman Türkçe gider */
function not_(){return DL==='tr'?'':'\n(Müşteri dili: '+TRAD[DL]+')'}
$('#cagir').addEventListener('click',function(){var b=this,y=YER[S.y][0],n=y==='y_bsk'?temiz(S.yer,70)||'yolda söyleyeceğim':TR[y],m='Merhaba '+BIZ.ad+', taksi istiyorum.\nNereye: '+n+'\nMesafe: yaklaşık '+S.k+' km\nTutar: yaklaşık '+tl(ucret(S.k))+' (sitedeki hesap)';
 function son(x){b.disabled=false;b.textContent=t('cagir');$('#mtr').classList.add('dolu');var u=wa(m+x+not_()),w=window.open(u,'_blank');if(w)try{w.opener=null}catch(e){}else location.href=u}
 if(!$('#kon').checked||!navigator.geolocation){yolla(m+'\nBulunduğum yer: yazacağım'+not_());$('#mtr').classList.add('dolu');return}
 /* izin sorusu bu sekmede çıksın diye WhatsApp, konum alındıktan sonra açılır */
 b.disabled=true;b.textContent=t('bekle');
 navigator.geolocation.getCurrentPosition(function(p){son('\nKonumum: https://maps.google.com/?q='+p.coords.latitude.toFixed(6)+','+p.coords.longitude.toFixed(6))},function(){son('\nKonumumu buradan paylaşacağım.')},{timeout:7000,maximumAge:60000,enableHighAccuracy:true})});
/* --- havalimanı: şehre en yakın olanlar önce --- */
var HV=[[/isparta|yalva|burdur|eğirdir/i,['Isparta','Antalya','Konya']],[/konya|karaman/i,['Konya','Ankara Esenboğa','Antalya']],[/ayd[ıi]n|efeler|kuşadas|didim|söke|nazilli/i,['İzmir Adnan Menderes','Milas-Bodrum','Denizli Çardak']],[/izmir|manisa/i,['İzmir Adnan Menderes','Balıkesir Koca Seyit']],[/muğla|bodrum|milas|marmaris|fethiye|datça/i,['Milas-Bodrum','Dalaman']],[/antalya|alanya|manavgat|serik|kemer/i,['Antalya','Gazipaşa-Alanya']],[/denizli/i,['Denizli Çardak','Antalya','İzmir Adnan Menderes']],[/ankara/i,['Ankara Esenboğa']],[/istanbul|kocaeli|gebze/i,['İstanbul','Sabiha Gökçen']]],
HL=(HV.filter(function(x){return x[0].test(BIZ.il)})[0]||[0,['İstanbul','Antalya','İzmir Adnan Menderes']])[1],F={yn:0,p:2,v:2};
function hvAd(x){return DL==='en'?x+' Airport':DL==='de'?'Flughafen '+x:DL==='nl'?'Luchthaven '+x:DL==='fr'?'Aéroport '+(/^[AEIOUÉİI]/i.test(x)?'d’':'de ')+x:DL==='it'?'Aeroporto di '+x:DL==='es'?'Aeropuerto de '+x:x+' Havalimanı'}
var ARC=[['a1','sd',4,3],['a2','gn',6,6],['a3','mn',14,14]];
function arac(){return F.p<=4&&F.v<=3?0:F.p<=6&&F.v<=6?1:2}
function levha(){var a=temiz($('#isim').value,40)||t('orn'),b=$('#lad'),u=Math.max.apply(0,a.split(' ').map(function(x){return x.length})),g=b.parentNode.clientWidth-48;$('#hos').textContent=t(F.yn?'kap':'hos');b.textContent=a;b.style.fontSize=Math.max(20,Math.min(58,g/(u*.8),a.length>22?40:99))+'px'}
function hvYaz(){var s=$('#hv'),v=s.value;s.innerHTML=HL.map(function(x,i){return '<option value="'+i+'">'+hvAd(x)+'</option>'}).join('')+'<option value="x">'+t('hvB')+'</option>';if(v)s.value=v;
 $('#nyL').textContent=t('fny'+F.yn);$('#stL').textContent=t('fst'+F.yn);$('#p').textContent=F.p;$('#v').textContent=F.v;var i=arac(),A=ARC[i];$('#aS').setAttribute('href','#'+A[1]);$('#aA').textContent=t(A[0]);$('#aB').textContent=f2(t('aD'),A[2],A[3]);levha()}
$$('input[name=yn]').forEach(function(r){r.addEventListener('change',function(){F.yn=+this.value;hvYaz()})});
$('#isim').addEventListener('input',levha);
$$('[data-s]').forEach(function(b){b.addEventListener('click',function(){var a=b.getAttribute('data-s').split(',');F[a[0]]=Math.max(a[0]==='p'?1:0,Math.min(14,F[a[0]]+ +a[1]));hvYaz()})});
function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
(function(){var d=new Date();$('#tr').min=iso(d);d.setDate(d.getDate()+1);$('#tr').value=iso(d)})();
$('#f').addEventListener('input',function(){$('#hata').textContent=''});
$('#f').addEventListener('submit',function(e){e.preventDefault();var a=temiz($('#isim').value,40),n=temiz($('#ny').value,90),d=$('#tr').value,h=$('#hv').value;
 if(!a||!n||!d){$('#hata').textContent=t('hata');(!a?$('#isim'):!n?$('#ny'):$('#tr')).focus();return}
 var g=d.split('-'),z=new Date(+g[0],g[1]-1,+g[2]),hv=h==='x'?'başka bir havalimanı (yazacağım)':HL[+h]+' Havalimanı',u=temiz($('#ucus').value,10);
 yolla('Merhaba '+BIZ.ad+', transfer fiyatı almak istiyorum.\n'+(F.yn?'Nereden: '+n+'\nNereye: '+hv:'Nereden: '+hv+'\nNereye: '+n)+'\nTarih: '+z.getDate()+' '+AY[z.getMonth()]+' '+GUN[z.getDay()]+($('#st').value?'\n'+(F.yn?'Alınma':'İniş')+' saati: '+$('#st').value.replace(':','.'):'')+(u?'\nUçuş: '+u.toUpperCase():'')+'\nKişi: '+F.p+', bavul: '+F.v+' ('+TR[ARC[arac()][0]].toLocaleLowerCase('tr')+')'+($('#kol').checked?'\nÇocuk koltuğu gerekli':'')+'\nAd: '+a+not_())});
/* --- dil uygula --- */
function dilUygula(){D.documentElement.lang=DL;$('#dlk').textContent=DL.toUpperCase();$$('[data-i]').forEach(function(e){e.textContent=t(e.getAttribute('data-i'))});$$('[data-ia]').forEach(function(e){e.getAttribute('data-ia').split(';').forEach(function(p){p=p.split(':');e.setAttribute(p[0],t(p[1]))})});
 if(HM){$('#h1').textContent=t('h1h');$('#lead').textContent=t('leadh')}
 D.title=BIZ.ad+' | '+t(HM?'h1h':'n2');$('#dil').value=DL;$('.demo-back').textContent=t('geri');
 $('#bl').innerHTML=(HM?['b6']:[]).concat(['b1','b2','b3','b4','b5']).map(function(k){return '<div><dt>'+t(k)+'</dt><dd>'+t(k+'d')+'</dd></div>'}).join('');
 yerYaz();fisYaz(0);hvYaz();kmE.setAttribute('aria-valuetext',S.k+' km');D.documentElement.classList.remove('ey-wait')}
function dilSec(l,kay){function son(){DL=l;if(kay)try{localStorage.setItem('ey-lang',l)}catch(e){}dilUygula()}if(l==='tr'||PD)son();else{window.eyPU=function(){PD=window.eyPD;son()};if(!window.eyPD&&!$('#eypd')){var s=D.createElement('script');s.id='eypd';s.src=window.eyPJ;s.onerror=function(){s.remove();$('#dil').value=DL};D.head.appendChild(s)}else if(window.eyPD)window.eyPU()}}
$('#dil').addEventListener('change',function(){dilSec(this.value,1)});
if(Q.has('c')&&!temiz(Q.get('c'),40))$$('[data-il]').forEach(function(e){e.remove()});
$('#map').href='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(BIZ.ad+' '+(Q.has('c')?temiz(Q.get('c'),40):BIZ.il));
$('#wp').href=wa('Merhaba '+BIZ.ad+', bilgi almak istiyorum.');
yolYaz(kmV(S.k));yaz();
var hd=DL;if(DL!=='tr'&&!PD){DL='tr';dilUygula();dilSec(hd)}else dilUygula();
addEventListener('resize',levha);if(D.fonts&&D.fonts.ready)D.fonts.ready.then(levha);
/* açılışta taksimetre bir kez çalışır, fiş basılır */
setTimeout(function(){sayac(1);if(!AZ)$('#fis').classList.add('bas_')},AZ?0:350);
if(BIZ.ad.length>22)$('.ad b').style.fontSize='.86rem';
