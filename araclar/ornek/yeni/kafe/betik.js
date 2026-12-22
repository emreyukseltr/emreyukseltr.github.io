var RENK={telve:'#140903',kahve:'#3a1d10',espresso:'#4f2614',krema:'#c98d4b',su:'#7d4a2c',sut:'#efd9bb',kopuk:'#fffaf1',cik:'#23100a',kar:'#c8742a',krm:'#fffdf8',ton:'#e6efe9',don:'#fdeebf',tar:'#a8653a'};
/* ad, not, fiyat, ısı(1 sıcak), süt, sertlik, tat, bardak, katlar [renk, yükseklik %, yazı, miktar] alttan üste */
var K=[
['Türk kahvesi','Kumda ağır ağır pişer. Şekerini siz söyleyin.',90,1,0,3,.6,'kucuk',[['telve',20,'Telve',''],['kahve',60,'Kahve','60 ml'],['krema',20,'Köpük','']]],
['Espresso','Tek shot. Yanında soda gelir.',80,1,0,2.8,0,'kucuk',[['espresso',74,'Espresso','40 ml'],['krema',26,'Krema','']]],
['Filtre kahve','Günün çekirdeği, V60 ile demlenir.',100,1,0,1.8,0,'fincan',[['kahve',94,'Demleme','240 ml']]],
['Americano','Espressonun uzun hâli, içimi yumuşak.',110,1,0,.9,0,'fincan',[['espresso',26,'Espresso','40 ml'],['su',68,'Sıcak su','140 ml']]],
['Cortado','Yarısı kahve, yarısı süt. Küçük ama dengeli.',115,1,1.2,2.2,0,'kucuk',[['espresso',46,'Espresso','40 ml'],['sut',42,'Süt','40 ml'],['kopuk',12,'','']]],
['Flat white','İki shot, ipeksi ince köpük.',130,1,2,2,0,'fincan',[['espresso',32,'Espresso','60 ml'],['sut',54,'Süt','120 ml'],['kopuk',10,'','']]],
['Cappuccino','Kaşıkla yenecek kadar köpük.',130,1,2,1.1,.2,'fincan',[['espresso',22,'Espresso','40 ml'],['sut',34,'Süt','80 ml'],['kopuk',40,'Köpük','80 ml']]],
['Latte','Bol süt, az köpük. En yumuşağı.',135,1,3,.9,.1,'fincan',[['espresso',19,'Espresso','40 ml'],['sut',63,'Süt','200 ml'],['kopuk',14,'Köpük','']]],
['Karamelli latte','Karamelini kendimiz pişiriyoruz.',150,1,3,.5,2.6,'fincan',[['kar',13,'Karamel','20 ml'],['espresso',19,'Espresso','40 ml'],['sut',52,'Süt','180 ml'],['kopuk',12,'','']]],
['Mocha','Yüzde yetmiş bitter çikolatayla.',155,1,1.9,1.4,2.7,'fincan',[['cik',18,'Bitter çikolata','25 g'],['espresso',21,'Espresso','40 ml'],['sut',41,'Süt','140 ml'],['krm',16,'Krema','']]],
['Sahlep','Kahvesiz. Üstüne taze tarçın.',120,1,3,0,1.7,'fincan',[['krm',84,'Sahlep','220 ml'],['tar',10,'Tarçın','']]],
['Cold brew','On sekiz saat soğuk suda bekler.',140,0,0,2.7,0,'uzun',[['kahve',92,'Soğuk demleme','220 ml']]],
['Buzlu americano','Sıcak günlerin klasiği.',120,0,0,1.4,0,'uzun',[['su',58,'Soğuk su','160 ml'],['espresso',34,'Espresso','40 ml']]],
['Espresso tonik','Acı, ekşi, köpüklü. Limon kabuğuyla.',150,0,0,1.5,1.8,'uzun',[['ton',60,'Tonik','160 ml'],['espresso',32,'Espresso','40 ml']]],
['Buzlu latte','Süt altta, kahve üstte. Karıştırmadan için.',145,0,2.8,1,.1,'uzun',[['sut',62,'Soğuk süt','180 ml'],['espresso',30,'Espresso','40 ml']]],
['Buzlu mocha','Çikolatalı süt, üstüne çift shot.',165,0,2.3,1.4,2.7,'uzun',[['cik',14,'Çikolata','25 g'],['sut',50,'Soğuk süt','160 ml'],['espresso',28,'Espresso','60 ml']]],
['Affogato','Vanilyalı dondurmanın üstüne sıcak espresso.',160,0,1,2.2,3,'kucuk',[['don',58,'Dondurma','2 top'],['espresso',36,'Espresso','40 ml']]]];
var CK=[['Etiyopya, Yirgacheffe','Yasemin ve limon kabuğu',420],['Kolombiya, Huila','Karamel ve kırmızı elma',390],['Guatemala, Antigua','Kakao ve fındık',400]];
var sicak=1,sec=null,spt={},S=$('#sah'),KT=$$('#ic .kt'),et=$('#etk'),FY={};
K.forEach(function(k){FY[k[0]]=k[2]});CK.forEach(function(k){FY[k[0]+' (250 g)']=k[2]});
function goster(k){if(sec===k)return;sec=k;S.setAttribute('data-b',k[7]);var y=0,h='',bh={fincan:[168,.91],kucuk:[112,.91],uzun:[246,.91]}[k[7]],ic=bh[0]*bh[1]-9;
 KT.forEach(function(e,i){var c=k[8][i];e.style.height=(c?c[1]:0)+'%';if(c)e.style.backgroundColor=RENK[c[0]];if(c&&c[2])h+='<span style="bottom:'+Math.round(43+ic*(y+c[1]/2)/100)+'px">'+c[2]+(c[3]?'<small>'+c[3]+'</small>':'')+'</span>';if(c)y+=c[1]});
 et.innerHTML=h;$('#kAd').textContent=k[0];$('#kF').textContent=tl(k[2]);$('#kN').textContent=k[1]}
function bul(){var a=+$('#sut').value,b=+$('#sert').value,c=+$('#tat').value,en=1e9,s;K.forEach(function(k){if(k[3]!==sicak)return;var d=Math.pow(k[4]-a,2)*1.4+Math.pow(k[5]-b,2)+Math.pow(k[6]-c,2)*1.2;if(d<en){en=d;s=k}});goster(s)}
['sut','sert','tat'].forEach(function(i){$('#'+i).addEventListener('input',bul)});
function isi(n){sicak=n;$$('#isi button').forEach(function(b,i){b.setAttribute('aria-pressed',(i===0)===(n===1))})}
$('#isi').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;isi(b===$('#isi button')?1:0);bul()});
function mini(k){var y=0;return 'linear-gradient(to top,'+k[8].map(function(c){var a=y;y+=c[1];return RENK[c[0]]+' '+a+'% '+y+'%'}).join(',')+',transparent '+y+'%)'}
$('#menu').innerHTML=[['Sıcak',1],['Soğuk',0]].map(function(g){return '<section><h3>'+g[0]+'</h3>'+K.map(function(k,i){return k[3]!==g[1]?'':'<button class="sat'+(k[7]==='uzun'?' sgk':'')+'" type="button" data-k="'+i+'"><span class="mn" style="background:'+mini(k)+'"></span><span><b>'+k[0]+'</b><small>'+k[1]+'</small></span><em>'+tl(k[2])+'</em></button>'}).join('')+'</section>'}).join('');
$('#menu').addEventListener('click',function(e){var b=e.target.closest('.sat');if(!b)return;var k=K[+b.getAttribute('data-k')];isi(k[3]);$('#sut').value=k[4];$('#sert').value=k[5];$('#tat').value=k[6];goster(k);$('#bul').scrollIntoView({behavior:'smooth'})});
$('#cekL').innerHTML=CK.map(function(k){return '<button class="sat" type="button" data-c="'+k[0]+' (250 g)"><span><b>'+k[0]+'</b><small>'+k[1]+'</small></span><em>'+tl(k[2])+'</em></button>'}).join('');
$('#cekL').addEventListener('click',function(e){var b=e.target.closest('.sat');if(!b)return;var a=b.getAttribute('data-c');spt[a]=(spt[a]||0)+1;yaz();$('#gel').scrollIntoView({behavior:'smooth'})});
$('#ekle').addEventListener('click',function(){spt[sec[0]]=(spt[sec[0]]||0)+1;yaz();var b=this;b.textContent='Eklendi';clearTimeout(b._t);b._t=setTimeout(function(){b.textContent='Siparişe ekle'},1300);if(innerWidth>=900||Object.keys(spt).length===1&&spt[sec[0]]===1)$('#gel').scrollIntoView({behavior:'smooth'})});
function yaz(){var a=Object.keys(spt),t=0;$('#spt').innerHTML=a.length?a.map(function(x){t+=FY[x]*spt[x];return '<li><div><b>'+x+'</b><span>'+tl(FY[x]*spt[x])+'</span></div><div class="adt"><button type="button" data-e="'+x+'" aria-label="'+x+' azalt">−</button><span>'+spt[x]+'</span><button type="button" data-a="'+x+'" aria-label="'+x+' artır">+</button></div></li>'}).join(''):'<li class="bosl" style="display:block">Siparişiniz boş. <a href="#bul">Kahvenizi bulun</a> ya da <a href="#liste">listeden seçin</a>.</li>';$('#top').textContent=tl(t);return t}
$('#spt').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var x=b.getAttribute('data-e'),y=b.getAttribute('data-a');if(y)spt[y]++;if(x&&--spt[x]<1)delete spt[x];yaz()});
var sutS='Günlük süt',zam='10 dk sonra';
[['#sutT',function(t){sutS=t}],['#zmn',function(t){zam=t}]].forEach(function(p){$$(p[0]+' button').forEach(function(b){b._t=b.textContent;b.addEventListener('click',function(){p[1](b._t);$$(p[0]+' button').forEach(function(x){x.setAttribute('aria-pressed',x===b)})})})});
$('#frm').addEventListener('submit',function(e){e.preventDefault();var a=Object.keys(spt);if(!a.length){$('#hata').textContent='Önce bir içecek ekleyin.';return}$('#hata').textContent='';
 var s=a.some(function(x){return K.some(function(k){return k[0]===x&&k[4]>.5&&x!=='Affogato'})}),n=temiz($('#ad').value,24);
 yolla('Merhaba '+BIZ.ad+', gel al siparişim var.\n'+a.map(function(x){return spt[x]+' x '+x}).join('\n')+(s?'\nSüt: '+sutS:'')+'\nAlış: '+zam+(n?'\nAd: '+n:'')+'\nToplam: '+tl(yaz()))});
/* açık mı */
(function(){var d=new Date(),g=d.getDay(),h=d.getHours()+d.getMinutes()/60,hs=g===0||g===6,a=hs?9:8,k=hs?23:22;$('#acikmi').textContent=h>=a&&h<k?'Açık, '+k+'.00 kapanış':h<a?'Kapalı, '+(a<10?'0':'')+a+'.00 açılış':'Kapalı, yarın açığız'})();
$('#hrt').href='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(BIZ.il);
bul();yaz();
