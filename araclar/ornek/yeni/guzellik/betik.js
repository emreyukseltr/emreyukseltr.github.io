/* bölgeler ve bakımlar: [ad, açıklama, dakika, ücret] */
var B={
kas:{t:'Kaş',a:'Yüzün çerçevesi. En çok istenen bakımımız.',l:[['Kaş alma ve şekil','Yüz hattınıza göre ölçü alınır.',30,450],['Kaş laminasyonu','Asi kaşlar yatırılır, dolgun görünür. 6 hafta kalır.',60,1400],['Kaş boyama','Bitkisel boya, saç renginize göre.',25,400]]},
kirpik:{t:'Kirpik',a:'Maskara sürmeden uyanmak isteyenlere.',l:[['Kirpik lifting','Kendi kirpiğiniz kıvrılır, boyanır. 7 hafta kalır.',60,1500],['İpek kirpik','Tek tek uygulama, doğal görünüm.',110,2200],['İpek kirpik bakımı','Üç haftada bir eksikler tamamlanır.',60,1100]]},
cilt:{t:'Cilt',a:'Cilt tipinize göre ürün seçilir.',l:[['Klasik cilt bakımı','Buhar, temizlik, maske ve masaj.',75,1800],['Derin temizlik','Su jetiyle gözenek temizliği.',60,2400],['Nem bakımı','Kuru ve gergin ciltler için.',50,1600]]},
dudak:{t:'Dudak',a:'Kuruluk ve renk eşitsizliği için.',l:[['Dudak peelingi ve nem','Yumuşak peeling, ardından yoğun nem.',25,450],['Dudak üstü temizliği','İple alma, soğuk kompresle biter.',15,250]]},
boyun:{t:'Boyun',a:'Yüz kadar bakım ister, çoğu kez unutulur.',l:[['Boyun ve dekolte bakımı','Peeling, maske ve masaj.',45,1500],['Omuz ve boyun masajı','Masa başı yorgunluğu için.',30,900]]}};
var DG=[{t:'El ve ayak',g:'el',alt:'Eldivenli bir uzman manikür yapıyor',l:[['Manikür','Tırnak eti bakımı ve törpü.',40,500],['Kalıcı oje','İki hafta parlak kalır.',60,750],['Pedikür','Sıcak su, topuk bakımı ve masaj.',60,850]]},
{t:'Vücut',g:'masaj',alt:'Sırta masaj yapan eller',l:[['Rahatlama masajı','Sıcak yağla tüm vücut.',60,1900],['Sırt bakımı','Temizlik, peeling ve maske.',50,1400],['Ağda, yarım bacak','Tek kullanımlık malzeme.',30,600]]},
{t:'Makyaj',g:'allik',alt:'Elde tutulan pembe allık kutusu',l:[['Günlük makyaj','Davet ve fotoğraf çekimi için.',45,1500],['Gelin makyajı provası','Düğünden önce bir saatlik deneme.',75,2500],['Birebir makyaj dersi','Kendi malzemelerinizle.',90,2200]]}];
var T={},secili=[],bolge='kas';
[].concat(Object.keys(B).map(function(k){return B[k]}),DG).forEach(function(x){x.l.forEach(function(b){T[b[0]]=b})});
function satir(b){return '<label class="bk"><b>'+b[0]+'</b><small>'+b[1]+'</small><em>'+b[2]+' dk, '+tl(b[3])+'</em><input type="checkbox" value="'+b[0]+'"'+(secili.indexOf(b[0])>-1?' checked':'')+'><i aria-hidden="true"></i></label>'}
function ac(k){bolge=k;var x=B[k];$('#pan').innerHTML='<h2>'+x.t+'</h2><p>'+x.a+'</p>'+x.l.map(satir).join('');$$('.nk').forEach(function(n){n.setAttribute('aria-pressed',n.getAttribute('data-b')===k)})}
$$('.nk').forEach(function(n){n.addEventListener('click',function(){ac(n.getAttribute('data-b'));if(innerWidth<900){var r=$('#pan').getBoundingClientRect();if(r.top>innerHeight*.72)scrollBy({top:r.top-innerHeight*.52,behavior:'smooth'})}})});
$('#dgr').innerHTML=DG.map(function(x){return '<section><img src="media/guzellik/'+x.g+'.webp" width="900" height="675" alt="'+x.alt+'" loading="lazy"><h3>'+x.t+'</h3>'+x.l.map(satir).join('')+'</section>'}).join('');
D.addEventListener('change',function(e){var c=e.target;if(!c.matches('.bk input'))return;var i=secili.indexOf(c.value);if(c.checked&&i<0)secili.push(c.value);if(!c.checked&&i>-1)secili.splice(i,1);yaz()});
function top_(){var d=0,u=0;secili.forEach(function(s){d+=T[s][2];u+=T[s][3]});return[d,u]}
function yaz(){var t=top_(),n=secili.length;
 $('#sec').innerHTML=n?'<ul>'+secili.map(function(s){return '<li><span>'+s+'</span><button type="button" data-cik="'+s+'">Çıkar</button></li>'}).join('')+'</ul><p class="top">'+t[0]+' dk, '+tl(t[1])+'</p>':'<p class="bos">Henüz bakım seçmediniz. <a href="#basla">Yüzden seçin</a> ya da yalnız gün belirleyip bize danışın.</p>';
 $('#cbkY').innerHTML='<b>'+n+' bakım</b><span>'+t[0]+' dk, '+tl(t[1])+'</span>';cubuk()}
D.addEventListener('click',function(e){var b=e.target.closest('[data-cik]');if(!b)return;var s=b.getAttribute('data-cik');secili.splice(secili.indexOf(s),1);$$('.bk input').forEach(function(c){if(c.value===s)c.checked=false});yaz()});
/* seçim çubuğu: randevu bölümü ya da altbilgi görünürken saklanır */
var gizle=0;function cubuk(){var on=secili.length>0&&!gizle;$('#cbk').classList.toggle('on',on);$('#cbk').setAttribute('aria-hidden',!on)}
var gor=[];new IntersectionObserver(function(es){es.forEach(function(x){var i=gor.indexOf(x.target);if(x.isIntersecting&&i<0)gor.push(x.target);if(!x.isIntersecting&&i>-1)gor.splice(i,1)});gizle=gor.length;cubuk()}).observe($('#randevu'));
/* gün ve saat */
var gun='',saat='',bug=new Date(),G=[];for(var i=0;G.length<7&&i<12;i++){var x=new Date(bug.getFullYear(),bug.getMonth(),bug.getDate()+i);if(x.getDay()===1||(i===0&&bug.getHours()>=18))continue;G.push([i===0?'Bugün':i===1?'Yarın':GUN[x.getDay()],x.getDate()+' '+AY[x.getMonth()],x.getDate()+' '+AY[x.getMonth()]+' '+GUN[x.getDay()],i])}
$('#gun').innerHTML=G.map(function(g,i){return '<button type="button" aria-pressed="false" data-g="'+i+'"><span>'+g[0]+'</span><br><small>'+g[1]+'</small></button>'}).join('');
function saatler(){var bugun=gun!==''&&G[gun][3]===0;$('#saat').innerHTML=['10.00','11.30','13.00','14.30','16.00','17.30','19.00'].filter(function(s){return !bugun||parseInt(s,10)>bug.getHours()}).map(function(s){return '<button type="button" aria-pressed="'+(s===saat)+'" data-s="'+s+'">'+s+'</button>'}).join('')}
$('#gun').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;gun=+b.getAttribute('data-g');$$('#gun button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});saatler();if(!$('#saat [aria-pressed=true]'))saat='';$('#hata').textContent=''});
$('#saat').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;saat=b.getAttribute('data-s');$$('#saat button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});$('#hata').textContent=''});
$('#frm').addEventListener('submit',function(e){e.preventDefault();var h=gun===''?'Lütfen bir gün seçin.':!saat?'Lütfen bir saat seçin.':'';$('#hata').textContent=h;if(h)return;var t=top_(),ad=temiz($('#ad').value,50);
 yolla('Merhaba '+BIZ.ad+', randevu almak istiyorum.\n'+(secili.length?'Bakımlar: '+secili.join(', ')+'\nToplam: '+t[0]+' dk, '+tl(t[1])+'\n':'Hangi bakımın uygun olduğunu danışmak istiyorum.\n')+'Gün: '+G[gun][2]+', saat '+saat+(ad?'\nAd: '+ad:''))});
ac('kas');yaz();saatler();
