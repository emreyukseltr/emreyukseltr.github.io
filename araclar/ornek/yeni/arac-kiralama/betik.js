/* araçlar: ad, özellik, günlük fiyat, çizim, renk, doluluk oranı */
var AR=[['Küçük','Manuel, benzin',1450,'h','#f4b72f',.1],['Küçük otomatik','Otomatik, benzin',1750,'h','#2a9d8f',.36],['Sedan','Otomatik, dizel',2150,'s','#5c7fa3',.2],['SUV','Otomatik, dizel',2900,'u','#c9452a',0],['Üstü açık','Otomatik, benzin',4200,'c','#e63e6d',.42],['Pikap','Manuel, dizel',3100,'p','#5b7d3a',.24],['Dokuz kişilik','Manuel, dizel',3900,'m','#8c98a4',.14],['Elektrikli','Otomatik, 400 km',2700,'h','#3f7ee8',.3]];
var KD=[[1,0,'1–2 gün'],[3,.1,'3–6 gün'],[7,.2,'7–13 gün'],[14,.3,'14+ gün']],YR=[['Ofisten','Ücretsiz',0],['Otele getirin','400 TL',400],['Bodrum Havalimanı','1.200 TL',1200]],EK=[['Çocuk koltuğu',100],['Ek sürücü',150],['Tam kasko',350]];
var G=864e5,bg=new Date(),B0=Math.round(Date.UTC(bg.getFullYear(),bg.getMonth(),bg.getDate())/G),a=B0+3,n=3,sec=-1,yr=0,ek={},sal=-1;
function d_(g){var d=new Date(g*G);return new Date(d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate())}
function iso(g){return new Date(g*G).toISOString().slice(0,10)}
function gn(v){var p=v.split('-');return Math.round(Date.UTC(+p[0],p[1]-1,+p[2])/G)}
function kisa(g){var d=d_(g);return d.getDate()+' '+AY[d.getMonth()]}
/* doluluk her araç için takvime bağlı sabit üretilir, sayfa yenilenince değişmez */
function h_(x){x=Math.imul(x^x>>>15,2246822519);x=Math.imul(x^x>>>13,3266489917);return ((x^x>>>16)>>>0)/4294967296}
function dolu(i,g){var b=Math.floor((g+i*3)/8),r=h_(b*97+i*7919+5);if(r>=AR[i][5])return 0;var u=(b*8-i*3)+Math.floor(r*40)%3,l=3+Math.floor(r*90)%4;return g>=u&&g<u+l?u+l:0}
function durum(i){var x=dolu(i,a),g;if(x){while((g=dolu(i,x))>0)x=g;return['Yolda',kisa(x)+' günü döner']}for(g=a+1;g<a+n;g++)if(dolu(i,g))return['Kısa boşluk',(g-a)+' gün boş'];return null}
function ind(){var r=0;KD.forEach(function(k){if(n>=k[0])r=k[1]});return r}
function fy(i){return Math.round(AR[i][2]*(1-ind())/10)*10}
$('#mrd').innerHTML=KD.map(function(k){return '<button type="button"><b>'+(k[1]?'−%'+k[1]*100:'Tam')+'</b><span>'+k[2]+'</span></button>'}).join('');
$('#yer').innerHTML=YR.map(function(y){return '<button type="button">'+y[0]+'<span>'+y[1]+'</span></button>'}).join('');
$('#eks').innerHTML=EK.map(function(e){return '<button type="button" aria-pressed="false">'+e[0]+'<span>günde '+e[1]+' TL</span></button>'}).join('');
function yaz(){$('#al').value=iso(a);$('#ve').value=iso(a+n);$('#al').min=iso(B0);$('#ve').min=iso(a+1);var kn=-1;KD.forEach(function(k,i){if(n>=k[0])kn=i});$$('#mrd button').forEach(function(b,i){b.setAttribute('aria-pressed',i===kn)});
 if(sec>-1&&durum(sec))sec=-1;if(sec<0)for(var j=0;j<AR.length;j++)if(!durum(j)){sec=j;break}
 $('#pno').innerHTML=AR.map(function(x,i){var o=durum(i);return '<li><button type="button" class="ank'+(i===sal?' s':'')+'"'+(o?' disabled':' aria-pressed="'+(i===sec)+'"')+'><span class="kn"></span>'+(o?'<span class="nt"><b>'+x[0]+'</b><span>'+o[1]+'</span></span>':'<span class="sl"><svg class="ah" aria-hidden="true"><use href="#ah"/></svg><span class="ek_"><svg aria-hidden="true" style="--ar:'+x[4]+'"><use href="#'+x[3]+'"/></svg><b>'+x[0]+'</b><span>'+x[1]+'</span><span>günde '+tl(fy(i))+'</span></span></span>')+'</button></li>'}).join('');sal=-1;
 $$('#yer button').forEach(function(b,i){b.setAttribute('aria-pressed',i===yr)});hsp()}
function tpl(){if(sec<0)return 0;var t=fy(sec)*n+YR[yr][2];EK.forEach(function(e,i){if(ek[i])t+=e[1]*n});return t}
function hsp(){var L=[];if(sec>-1){L.push(['<span>'+AR[sec][0]+'</span> <span>'+n+' gün</span>',tl(fy(sec)*n)]);if(ind())L.push(['Uzun süre indirimi','−%'+ind()*100+' dahil']);L.push([YR[yr][0],YR[yr][2]?tl(YR[yr][2]):'Ücretsiz']);EK.forEach(function(e,i){if(ek[i])L.push([e[0],tl(e[1]*n)])})}
 $('#fis').innerHTML='<li><span>'+kisa(a)+' – '+kisa(a+n)+'</span><b>'+n+' gün</b></li>'+L.map(function(x){return '<li><span>'+x[0]+'</span><b>'+x[1]+'</b></li>'}).join('');$('#tp').textContent=sec<0?'Boş araç yok':tl(tpl())}
$('#mrd').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;n=[2,3,7,14][$$('#mrd button').indexOf(b)];yaz()});
$('#al').addEventListener('change',function(){if(!this.value)return;a=Math.max(B0,gn(this.value));yaz()});
$('#ve').addEventListener('change',function(){if(!this.value)return;n=Math.max(1,Math.min(60,gn(this.value)-a));yaz()});
$('#pno').addEventListener('click',function(e){var b=e.target.closest('button');if(!b||b.disabled)return;var i=$$('#pno button').indexOf(b);sec=i;$$('#pno button').forEach(function(x,j){if(!x.disabled)x.setAttribute('aria-pressed',i===j);x.classList.remove('s')});void b.offsetWidth;b.classList.add('s');hsp()});
$('#yer').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;yr=$$('#yer button').indexOf(b);$$('#yer button').forEach(function(x,i){x.setAttribute('aria-pressed',i===yr)});hsp()});
$('#eks').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var i=$$('#eks button').indexOf(b);ek[i]=!ek[i];b.setAttribute('aria-pressed',!!ek[i]);hsp()});
$('#frm').addEventListener('submit',function(e){e.preventDefault();if(sec<0){$('#hata').textContent='Bu günlerde boş araç yok. Tarihi biraz değiştirin.';return}$('#hata').textContent='';var x=EK.filter(function(z,i){return ek[i]}).map(function(z){return z[0].toLocaleLowerCase('tr-TR')}),ad=temiz($('#ad').value,40),f=function(g){var d=d_(g);return d.getDate()+' '+AY[d.getMonth()]+' '+d.getFullYear()+' '+GUN[d.getDay()]};
 yolla('Merhaba '+BIZ.ad+', araç kiralamak istiyorum.\nAraç: '+AR[sec][0]+' ('+AR[sec][1].toLocaleLowerCase('tr-TR')+')\nAlış: '+f(a)+'\nDönüş: '+f(a+n)+' ('+n+' gün)\nTeslim: '+YR[yr][0]+(x.length?'\nEk: '+x.join(', '):'')+(ad?'\nAd: '+ad:'')+'\nSayfadaki toplam: '+tl(tpl()))});
yaz();
/* açılışta seçili anahtar bir kez sallanır */
setTimeout(function(){var b=$('#pno .ank[aria-pressed=true]');if(b)b.classList.add('s')},700);
