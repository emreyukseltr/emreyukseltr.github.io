/* rota: bacaklar (yol parçası) ve duraklar. dakika = 10.30'dan sonra */
var NS='http://www.w3.org/2000/svg',B=[[0,45,'M120 168C130 240 180 290 240 262S288 205 300 178'],[105,120,'M300 178C312 250 372 290 372 360S350 430 336 462'],[195,225,'M336 462C318 540 420 610 520 590S650 490 716 470'],[285,315,'M716 470C650 440 610 380 570 320S520 230 520 166'],[390,450,'M520 166C510 250 460 330 380 330S180 330 150 260 124 200 120 168']];
var DR=[[120,168],[300,178],[336,462],[716,470],[520,166]];
/* metin: durakta / yolda; resim sırası */
var MT=[['Limandan çıkış','Çaylar demli, güneş arkada. İlk koya 45 dakika.',0],['Çam Koyu','Bir saat yüzme. Dip kum, derinlik 4 metre. Çocuklar için en rahat koy.',1],['Taş Ada\'ya geçiş','On beş dakika. Mutfaktan ızgara kokusu gelir.',0],['Taş Ada','Öğle yemeği, 75 dakika mola. Tekne adanın rüzgâr almayan yanında durur.',2],['Açık deniz','Yarım saat yol. Yunus görmek için en iyi yer burası.',0],['Mavi Mağara','Bir saat. Mağaraya şnorkelle girilir, su 25 derece.',3],['Kuzeye dönüş','Yarım saat. Üst güvertede gölge var.',0],['İncir Koyu','Son yüzme, 75 dakika. Kıyıda gölge ve taş iskele.',3],['Dönüş','Güneş alçalır. 18.00\'de limandayız.',4]];
$('#yll').innerHTML=B.map(function(b){return '<path class="rtc" d="'+b[2]+'"/>'}).join('')+B.map(function(b){return '<path class="gid" d="'+b[2]+'"/>'}).join('');
var GD=$$('.gid'),UZ=GD.map(function(p){var l=p.getTotalLength();p.style.strokeDasharray=l+' '+(l+50);p.style.strokeDashoffset=l;return l});
$('#dgn').innerHTML=DR.map(function(d){return '<circle class="dgn" cx="'+d[0]+'" cy="'+d[1]+'" r="10"/>'}).join('');
$('#drn').innerHTML=[[200,300,18],[440,250,24],[610,300,9],[470,400,46],[420,500,52],[655,344,31],[130,340,33],[70,430,41],[330,600,58],[480,660,67],[540,644,49],[350,240,15],[60,240,12],[250,640,61],[712,392,14],[520,300,28],[430,574,22]].map(function(d){return '<text class="dr" x="'+d[0]+'" y="'+d[1]+'">'+d[2]+'</text>'}).join('');
var im=$$('.fto img'),son=-1,TK=$('#tkn'),sg=$('#sgt'),oy=0;
function resim(i){if(im[i].getAttribute('data-s')){im[i].src=im[i].getAttribute('data-s');im[i].removeAttribute('data-s')}im.forEach(function(x,j){x.classList.toggle('ac',i===j)})}
function git(t){var bacak=-1,i,p,a,ek,ds=DR[0],yon=170;for(i=0;i<5;i++){var b=B[i],o=t<=b[0]?0:t>=b[1]?1:(t-b[0])/(b[1]-b[0]);GD[i].style.strokeDashoffset=UZ[i]*(1-o);if(t>=b[0]&&(i===4||t<B[i+1][0]||t<b[1])){if(t<b[1]||i===4)bacak=i;p=GD[i].getPointAtLength(UZ[i]*o);a=GD[i].getPointAtLength(Math.max(0,UZ[i]*o-3));ek=GD[i].getPointAtLength(Math.min(UZ[i],UZ[i]*o+3));yon=Math.atan2(ek.y-a.y,ek.x-a.x)*57.2958+90;ds=[p.x,p.y]}}
 var s=innerWidth<700?1.55:1.05;TK.setAttribute('transform','translate('+ds[0].toFixed(1)+' '+ds[1].toFixed(1)+') rotate('+yon.toFixed(1)+') scale('+s+')');
 var n=bacak>=0?bacak*2:0;if(bacak<0)for(i=0;i<4;i++)if(t>=B[i][1])n=i*2+1;if(t===0)n=0;
 $$('.dgn').forEach(function(d,j){d.setAttribute('class','dgn'+(t>=(j?B[j-1][1]:0)?' ac':''))});
 $('#aks').setAttribute('opacity',Math.max(0,Math.min(.34,(t-330)/320)).toFixed(3));
 var m=630+t;$('#saat').textContent=('0'+Math.floor(m/60)).slice(-2)+'.'+('0'+m%60).slice(-2);
 if(n!==son){son=n;$('#ynr').textContent=MT[n][0];$('#yzi').textContent=MT[n][1];resim(MT[n][2])}}
sg.addEventListener('input',function(){cancelAnimationFrame(oy);git(+sg.value)});
git(0);
/* açılışta tekne ilk koya bir kez kendi gider */
if(!(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches))setTimeout(function(){var t0=0;if(+sg.value)return;(function f(t){if(!t){oy=requestAnimationFrame(f);return}if(!t0)t0=t;var p=Math.min(1,(t-t0)/2600),v=Math.round(50*(p<.5?2*p*p:1-Math.pow(2-2*p,2)/2)/5*5);sg.value=v;git(v);if(p<1)oy=requestAnimationFrame(f)})()},900);
addEventListener('load',function(){setTimeout(function(){im.forEach(function(x){var s=x.getAttribute('data-s');if(s){x.src=s;x.removeAttribute('data-s')}})},2500)});
/* sezon 1 Mayıs – 31 Ekim */
var bg=new Date(),Y=bg.getMonth()>9?bg.getFullYear()+1:bg.getFullYear(),ac=new Date(Y,4,1),yr=new Date(bg.getFullYear(),bg.getMonth(),bg.getDate()+1),mn=yr>ac?yr:ac,ym=function(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)};
$('#trh').min=ym(mn);$('#trh').max=Y+'-10-31';$('#szn').textContent=bg<ac?Y+" sezonu 1 Mayıs'ta açılıyor. Şimdiden yer ayırtabilirsiniz.":"Her gün 10.30'da çıkarız, sezon 31 Ekim'de biter.";
var K=[2,0],oz=0;function hsp(){var n=K[0]+K[1];return oz?38000+Math.max(0,n-20)*1200:K[0]*1450+K[1]*725}
function yaz(){$$('.syc div').forEach(function(d,i){d.children[1].textContent=K[i]});var n=K[0]+K[1],t=hsp();$('#top').textContent=tl(t);$('#kb').textContent=oz?'Kişi başı '+tl(t/n):n>=24?'Size özel tekne bu sayıda daha uygun olabilir':n+' kişi için'}
$('#frm').addEventListener('click',function(e){var b=e.target.closest('.syc button');if(!b)return;var i=+b.parentNode.getAttribute('data-k'),y=K[i]+(b===b.parentNode.firstElementChild?-1:1);if(y<(i?0:1)||K[1-i]+y>35)return;K[i]=y;yaz()});
$('#tur').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;oz=$$('#tur button').indexOf(b);$$('#tur button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});yaz()});
$('#frm').addEventListener('submit',function(e){e.preventDefault();var t=$('#trh').value;if(!t){$('#hata').textContent='Lütfen bir gün seçin.';return}var p=t.split('-'),d=new Date(+p[0],p[1]-1,+p[2]);if(d<mn||d.getMonth()>9||d.getMonth()<4){$('#hata').textContent='Turlar 1 Mayıs ile 31 Ekim arasında. Başka bir gün seçin.';return}$('#hata').textContent='';var a=temiz($('#ad').value,40);
 yolla('Merhaba '+BIZ.ad+', tekne turu için yer ayırtmak istiyorum.\nTur: '+(oz?'Size özel tekne':'Ortak tur')+'\nGün: '+d.getDate()+' '+AY[d.getMonth()]+' '+d.getFullYear()+' '+GUN[d.getDay()]+'\nKişi: '+K[0]+' yetişkin'+(K[1]?', '+K[1]+' çocuk':'')+(a?'\nAd: '+a:'')+'\nSayfadaki tutar: '+tl(hsp()))});
yaz();
