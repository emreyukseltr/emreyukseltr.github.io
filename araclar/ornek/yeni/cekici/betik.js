/* gökyüzü ve saat */
var SH=$('#cagir');(function(){var d=new Date(),h=d.getHours()+d.getMinutes()/60,z=h>=19||h<6?'gece':h<7.5||h>=17?'alaca':'gunduz';SH.setAttribute('data-z',z);$('#saat').textContent='Saat '+('0'+d.getHours()).slice(-2)+'.'+('0'+d.getMinutes()).slice(-2)+', açığız';var m=$('meta[name=theme-color]');if(m)m.content={gece:'#0d1836',alaca:'#263563',gunduz:'#79bbe8'}[z]})();
/* işletme adı kasanın yanında */
$('#tn').textContent=BIZ.ad;$('#tn').style.fontSize=Math.min(21,170/(BIZ.ad.length*.54)).toFixed(1)+'px';
var V=[['Otomobil',1],['SUV',1.15],['Motosiklet',.8],['Minibüs',1.35],['Karavan',1.3]],S=['Çalışmıyor','Lastik patladı','Akü bitti','Kaza yaptım','Yakıt bitti','Anahtar içeride kaldı'],v=0,s=0,yer=null;
var KT=[[90,40,290,122],[90,40,290,122],[90,40,290,122],[72,34,316,128],[82,34,316,128]];
$('#yuk').innerHTML=V.map(function(x,i){var k=KT[i];return '<g class="arc'+(i?'':' ac')+'" style="--ar:#2c78b8"><use href="#v'+i+'" x="'+k[0]+'" y="'+(k[1]-1)+'" width="'+k[2]+'" height="'+k[3]+'"/></g>'}).join('');
$('#vs').innerHTML=V.map(function(x,i){return '<button type="button" aria-pressed="'+!i+'"><svg aria-hidden="true"><use href="#v'+i+'"/></svg>'+x[0]+'</button>'}).join('');
$('#srn').innerHTML=S.map(function(x,i){return '<button type="button" aria-pressed="'+!i+'">'+x+'</button>'}).join('');
function sec(q,f){$(q).addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var L=$$(q+' button');L.forEach(function(x){x.setAttribute('aria-pressed',x===b)});f(L.indexOf(b))})}
sec('#vs',function(i){v=i;$$('.arc').forEach(function(g,j){g.classList.toggle('ac',i===j)});var h=$('#hln');h.classList.remove('ac');setTimeout(function(){h.setAttribute('d',i===2?'M426 146L322 132':'M426 146L372 138');h.classList.add('ac')},60);ucr()});
sec('#srn',function(i){s=i});$('#hln').classList.add('ac');
/* konum: ilk dokunuş bulur, ikincisi mesajı açar */
var K=$('#knm'),dr=$('#dur');
function oldu(p){yer=[p.coords.latitude.toFixed(5),p.coords.longitude.toFixed(5)];var a=Math.max(1,Math.round(p.coords.accuracy||0));dr.textContent=a<1500?'Konumunuz bulundu, '+a+' metre hassasiyetle.':'Konumunuz bulundu ama kaba. Yeri aşağıda tarif edin.';K.disabled=false;K.textContent="WhatsApp'tan çağır";SH.classList.add('git');setTimeout(function(){SH.classList.remove('git')},9000);$('#hata').textContent=''}
function olmadi(e){K.disabled=false;K.textContent='Konumumu bul';dr.textContent=e&&e.code===1?'Konum izni kapalı. Yeri aşağıya yazın.':'Konum bulunamadı. Yeri aşağıya yazın.';$('#trf').focus({preventScroll:true});$('#frm').scrollIntoView({behavior:'smooth'})}
K.addEventListener('click',function(){if(yer){gonder();return}if(!navigator.geolocation){olmadi();return}K.disabled=true;K.textContent='Aranıyor';dr.textContent='Telefonunuz izin isterse "İzin ver" deyin.';navigator.geolocation.getCurrentPosition(oldu,olmadi,{enableHighAccuracy:true,timeout:12000,maximumAge:30000})});
/* ücret */
var km=$('#kmS'),dk=0;function tut(){var n=+km.value;return Math.round((1750+Math.max(0,n-10)*55)*V[v][1]/50)*50}
function ucr(){$('#ne').innerHTML='<span>'+V[v][0]+'</span>, <span>'+km.value+' km</span>';$('#tut').textContent=tl(tut())}
km.addEventListener('input',function(){dk=1;ucr()});ucr();
function gonder(){var t=temiz($('#trf').value,90);if(!yer&&!t){$('#hata').textContent='Önce konumunuzu bulun ya da yeri tarif edin.';return}$('#hata').textContent='';
 yolla('Merhaba '+BIZ.ad+', yolda kaldım, çekici lazım.\nAraç: '+V[v][0]+'\nSorun: '+S[s]+(yer?'\nKonum: https://maps.google.com/?q='+yer.join(','):'')+(t?'\nTarif: '+t:'')+(dk?'\nGidilecek mesafe: '+km.value+' km, sayfadaki tutar '+tl(tut()):''))}
$('#frm').addEventListener('submit',function(e){e.preventDefault();gonder()});
/* süreler Söke'ye göre; başka şehir adıyla açılırsa gösterme */
if(Q.get('c')){$('#sureler').hidden=true;$$('nav a')[2].hidden=true}
