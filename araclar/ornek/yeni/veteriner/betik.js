/* hafta, aşı, açıklama. 52 = bir yaş */
var P={kedi:[[8,'İlk muayene ve parazit ilacı','Tartılır, kulak ve diş kontrolü yapılır.'],[9,'Karma aşı, 1. doz','Gençlik hastalığı ve kedi nezlesine karşı.'],[12,'Karma aşı, 2. doz','İlk dozdan üç dört hafta sonra.'],[13,'Kuduz aşısı','Üç ayını doldurunca, sonra her yıl.'],[16,'Karma aşı, 3. doz','Yavruluk aşıları bununla tamamlanır.'],[68,'Yıllık tekrar','Karma ve kuduz, genel kontrolle birlikte.']],
kopek:[[7,'İlk muayene ve parazit ilacı','Tartılır, kulak ve diş kontrolü yapılır.'],[8,'Karma aşı, 1. doz','Gençlik hastalığı ve parvoya karşı.'],[10,'Bordetella aşısı','Köpek öksürüğüne karşı, parka çıkacaklara.'],[12,'Karma aşı, 2. doz','İlk dozdan üç dört hafta sonra.'],[13,'Kuduz aşısı','Üç ayını doldurunca, sonra her yıl.'],[16,'Karma aşı, 3. doz','Yavruluk aşıları bununla tamamlanır.'],[68,'Yıllık tekrar','Karma ve kuduz, genel kontrolle birlikte.']]};
var PATI='<svg viewBox="0 0 64 64" aria-hidden="true"><ellipse cx="32" cy="43" rx="13" ry="11"/><circle cx="14" cy="31" r="6"/><circle cx="25" cy="19" r="6.5"/><circle cx="40" cy="19" r="6.5"/><circle cx="51" cy="31" r="6"/></svg>';
var tur='kedi',mu={},kendi='',DT=$('#dt'),AD=$('#isim');
var bug=new Date();bug=new Date(bug.getFullYear(),bug.getMonth(),bug.getDate());
function ekle(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)}
function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function tar(s){var p=s.split('-');return new Date(+p[0],p[1]-1,+p[2])}
function uz(d,y){return d.getDate()+' '+AY[d.getMonth()]+(y?' '+d.getFullYear():' '+GUN[d.getDay()])}
DT.max=iso(bug);DT.min=iso(ekle(bug,-365*22));DT.value=iso(ekle(bug,-80));mu={0:1,1:1};
function ek(n){var u=(n.toLocaleLowerCase('tr-TR').match(/[aıoueiöü]/g)||['e']).pop(),v={a:'ı','ı':'ı',o:'u',u:'u',e:'i',i:'i','ö':'ü','ü':'ü'}[u],s=/[aıoueiöüâîû]$/i.test(n)||/İ$/.test(n);return n+"'"+(s?'n':'')+v+'n'}
function isim(){return temiz(AD.value,24)||'Zeytin'}
function yas(d){var g=Math.round((bug-d)/864e5),a=(bug.getFullYear()-d.getFullYear())*12+bug.getMonth()-d.getMonth();if(bug.getDate()<d.getDate())a--;return g<0?'Doğum tarihi ileride olamaz':a<1?g+' günlük':a<24?a+' aylık':Math.floor(a/12)+' yaşında'}
var sirada=null;
function ciz(){var d=DT.value?tar(DT.value):bug,L=P[tur].slice(),h;sirada=null;
 var son=L.length-1; /* yıllık tekrar geçmişse bu yılın gününe taşınır */
 $('#yas').textContent=DT.value?yas(d):'';$('#kB').textContent=ek(isim())+' aşıları';
 h=L.map(function(a,i){var t=ekle(d,a[0]*7);if(i===son)while(ekle(t,30)<bug)t=new Date(t.getFullYear()+1,t.getMonth(),t.getDate());var ok=!!mu[i],gec=!ok&&t<bug,s='';if(!ok&&!sirada){sirada={a:a[1],t:t,gec:gec,i:i};s=' sir'}
  return '<li class="'+(gec?'gec':'')+s+'"><div><b>'+a[1]+'</b><small>'+a[2]+'</small><time datetime="'+iso(t)+'">'+(gec?'Günü geçti: ':'')+uz(t,1)+'</time></div><button class="muh" type="button" data-i="'+i+'" aria-pressed="'+ok+'" aria-label="'+a[1]+' yapıldı">'+PATI+'<span>'+(ok?'Yapıldı':'Yapıldıysa basın')+'</span></button></li>'}).join('');
 $('#asi').innerHTML=h;
 $('#sira').textContent=sirada?'Sırada: '+sirada.a+', '+(sirada.gec||sirada.t<=ekle(bug,2)?'günü geldi':uz(sirada.t,1)):'Bütün aşıları tamam. Genel kontrol için gün seçebilirsiniz.';$('#srA').textContent=sirada?sirada.a:'Bütün aşıları tamam';$('#srT').textContent=sirada?(sirada.gec||sirada.t<=ekle(bug,2)?'Günü geldi':uz(sirada.t,1)):'Genel kontrol zamanı';gunler()}
/* gün: aşının gününden başlayarak altı gün (pazar kapalı) */
var G=[],gun=-1,saat='';
function gunler(){var b=sirada&&sirada.t>bug?sirada.t:ekle(bug,1);G=[];for(var i=0;G.length<6;i++){var x=ekle(b,i);if(x.getDay())G.push(x)}gun=-1;$('#gun').innerHTML=G.map(function(g,i){return '<button type="button" data-g="'+i+'" aria-pressed="false">'+GUN[g.getDay()]+'<br><small>'+g.getDate()+' '+AY[g.getMonth()]+'</small></button>'}).join('')}
$('#asi').addEventListener('click',function(e){var b=e.target.closest('.muh');if(!b)return;var i=b.getAttribute('data-i');if(mu[i])delete mu[i];else mu[i]=1;ciz();var y=$('.muh[data-i="'+i+'"]');if(y)y.focus({preventScroll:true})});
$('#tur').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;tur=b.getAttribute('data-t');$$('#tur button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});if(!kendi)$('#fImg').src='media/veteriner/foto-'+tur+'.webp';otomatik();ciz()});
function otomatik(){var d=DT.value?tar(DT.value):bug;mu={};P[tur].forEach(function(a,i){if(ekle(d,a[0]*7+10)<bug&&i<2)mu[i]=1})}
DT.addEventListener('change',function(){if(DT.value&&tar(DT.value)>bug)DT.value=iso(bug);otomatik();ciz()});
AD.addEventListener('input',function(){$('#kB').textContent=ek(isim())+' aşıları'});
$('#dos').addEventListener('change',function(){var f=this.files[0];if(!f||!/^image\//.test(f.type))return;if(kendi)URL.revokeObjectURL(kendi);kendi=URL.createObjectURL(f);$('#fImg').src=kendi});
$('#gun').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;gun=+b.getAttribute('data-g');$$('#gun button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});$('#hata').textContent=''});
$('#saat').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var i=$$('#saat button').indexOf(b);saat=['sabah 09–12','öğleden sonra 12–17','akşam 17–20'][i];$$('#saat button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});$('#hata').textContent=''});
$('#frm').addEventListener('submit',function(e){e.preventDefault();if(gun<0||!saat){$('#hata').textContent=gun<0?'Lütfen bir gün seçin.':'Lütfen saat aralığı seçin.';return}
 var d=DT.value?tar(DT.value):null,s=temiz($('#sahip').value,40),yap=P[tur].filter(function(a,i){return mu[i]}).map(function(a){return a[1]});
 yolla('Merhaba '+BIZ.ad+', randevu almak istiyorum.\n'+(tur==='kedi'?'Kedi':'Köpek')+': '+(temiz(AD.value,24)||'adı yazılmadı')+(d?'\nDoğum tarihi: '+uz(d,1)+' ('+yas(d)+')':'')+'\nİstediğim: '+(sirada?sirada.a:'genel kontrol')+(yap.length?'\nYapılanlar: '+yap.join('; '):'')+'\nGün: '+uz(G[gun])+', '+saat+(s?'\nAd: '+s:''))});
$('#aclB').href=wa('ACİL: Merhaba '+BIZ.ad+', dostum için hemen yardıma ihtiyacım var. Durumu: ');
ciz();
