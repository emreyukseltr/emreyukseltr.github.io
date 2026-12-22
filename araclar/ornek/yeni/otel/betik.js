/* odalar: ad, kişi, m², gecelik, fotoğraf, açıklama satırları, doluluk düzeni [kayma, dönem, dolu gün] */
var O=[
{ad:'Nar',k:2,m:18,f:3200,g:'oda1',alt:'Pembe perdeli pencereden dağ manzarası, dağınık beyaz yatak',l:['Dağa bakan geniş pencere','Çift kişilik yatak','Duş, saç kurutma makinesi'],d:[2,13,5]},
{ad:'İncir',k:2,m:16,f:2900,g:'oda2',alt:'Dantel örtülü eski demir karyola',l:['Dedemizden kalma demir karyola','Avluya bakan pencere','Duş, saç kurutma makinesi'],d:[7,11,4]},
{ad:'Zeytin',k:3,m:22,f:3900,g:'oda3',alt:'İki yanı pencereli, keten örtülü ferah oda',l:['İki cepheden ışık alır','Çift kişilik yatak ve bir sedir','Çalışma masası'],d:[0,15,4]},
{ad:'Defne',k:2,m:17,f:3000,g:'oda4',alt:'Beyaz örtülü çift kişilik yatak ve komodin lambaları',l:['Evin en serin odası','Çift kişilik yatak','Okuma lambaları'],d:[5,12,6]},
{ad:'Limon',k:4,m:30,f:5200,g:'oda5',alt:'Aydınlık aile odası, geniş yatak ve pencere',l:['Aile odası, iki ayrı bölüm','Bir çift, iki tek yatak','Küvetli banyo'],d:[9,17,6]},
{ad:'Kekik',k:4,m:32,f:5600,g:'teras',alt:'Begonvilli, beyaz sandalyeli teras',l:['Çatı katı, kendi terası var','Bir çift, iki tek yatak','Küçük mutfak'],d:[3,14,5]}];
var kisi=2,sec=-1,G=$('#g'),C=$('#c');
function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function tar(s){var p=s.split('-');return new Date(+p[0],p[1]-1,+p[2])}
function no(d){return Math.round(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/864e5)}
function ekle(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)}
function yazt(d,g){return d.getDate()+' '+AY[d.getMonth()]+(g?' '+GUN[d.getDay()]:'')}
var bug=new Date();bug=new Date(bug.getFullYear(),bug.getMonth(),bug.getDate());
var ilk=ekle(bug,(5-bug.getDay()+7)%7||7);G.min=iso(bug);G.value=iso(ilk);C.value=iso(ekle(ilk,2));C.min=iso(ekle(ilk,1));G.max=C.max=iso(ekle(bug,365));
function dolu(o,n){return (n+o.d[0])%o.d[1]<o.d[2]}
function durum(o,g,n){if(o.k<kisi)return 'kucuk';for(var i=0;i<n;i++)if(dolu(o,g+i))return 'dolu';return 'bos'}
function gece(){return Math.max(1,no(tar(C.value))-no(tar(G.value)))}
$('#duv').innerHTML=O.map(function(o,i){return '<button class="pn" type="button" data-o="'+i+'" aria-pressed="false"><span class="cr" aria-hidden="true"><i class="cam"></i><i class="kp a"></i><i class="kp b"></i></span><b>'+o.ad+'</b><small></small></button>'}).join('');
function ciz(){var n=gece(),g=no(tar(G.value)),b=0;$$('.pn').forEach(function(p,i){var o=O[i],d=durum(o,g,n);if(d==='bos')b++;p.className='pn '+d;$('small',p).textContent=d==='bos'?tl(o.f*n):d==='dolu'?'Dolu':'En çok '+o.k+' kişi';p.setAttribute('aria-pressed',i===sec)});
 $('#dur').textContent=(b?b+' oda boş':'Bu tarihlerde boş oda yok')+', '+n+' gece.';if(sec>-1)oda()}
function oda(){var o=O[sec],n=gece(),g=no(tar(G.value)),d=durum(o,g,n),alt='';
 if(d==='bos')alt='<p class="ttr">'+n+' gece '+tl(o.f*n)+'</p><p class="not">Gecelik '+tl(o.f)+'. Kahvaltı dahil.</p><button class="dgm" type="button" id="iste">WhatsApp\'tan bu odayı iste</button>';
 else if(d==='dolu'){for(var i=1;i<60;i++)if(durum(o,g+i,n)==='bos')break;var y=ekle(tar(G.value),i);alt='<p class="ttr">Bu tarihlerde dolu</p><p class="not">En yakın boş giriş: '+yazt(y,1)+'.</p><button class="dgm" type="button" id="kay" data-n="'+i+'">Tarihi buna getir</button>'}
 else alt='<p class="ttr">En çok '+o.k+' kişi kalabilir</p><p class="not">Işığı yanan diğer odalara bakabilirsiniz.</p>';
 $('#oda').innerHTML='<div class="kap"><img src="media/otel/'+o.g+'.webp" width="900" height="675" alt="'+o.alt+'"><div><h3>'+o.ad+' odası</h3><ul><li>'+o.k+' kişilik, '+o.m+' m²</li>'+o.l.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul>'+alt+'</div></div>'}
$('#duv').addEventListener('click',function(e){var b=e.target.closest('.pn');if(!b)return;sec=+b.getAttribute('data-o');ciz();var r=$('#oda').getBoundingClientRect();if(r.top>innerHeight*.45)scrollBy({top:r.top-innerHeight*.32,behavior:'smooth'})});
$('#kisi').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;kisi=+b.textContent;$$('#kisi button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});ciz()});
G.addEventListener('change',function(){if(!G.value||tar(G.value)<bug)G.value=iso(bug);var y=ekle(tar(G.value),1);C.min=iso(y);if(!C.value||tar(C.value)<y)C.value=iso(ekle(y,1));ciz()});
C.addEventListener('change',function(){var y=ekle(tar(G.value),1);if(!C.value||tar(C.value)<y)C.value=iso(y);ciz()});
$('#srg').addEventListener('submit',function(e){e.preventDefault()});
$('#oda').addEventListener('click',function(e){var o=O[sec],n=gece();if(e.target.id==='kay'){var i=+e.target.getAttribute('data-n'),y=ekle(tar(G.value),i);G.value=iso(y);C.min=iso(ekle(y,1));C.value=iso(ekle(y,n));ciz()}
 if(e.target.id==='iste')yolla('Merhaba '+BIZ.ad+', oda sormak istiyorum.\nOda: '+o.ad+' ('+o.k+' kişilik)\nGiriş: '+yazt(tar(G.value),1)+'\nÇıkış: '+yazt(tar(C.value),1)+' ('+n+' gece)\nKişi: '+kisi+'\nSayfadaki tutar: '+tl(o.f*n)+', kahvaltı dahil')});
$('#hrt').href='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(BIZ.il);
ciz();
