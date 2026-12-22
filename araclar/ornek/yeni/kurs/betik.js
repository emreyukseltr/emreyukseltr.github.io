/* 2027 sınav günleri (MEB ve ÖSYM duyuruları); geçince kutu kendiliğinden kalkar */
var SINAV=[['LGS',2027,5,13,'13 Haziran Pazar'],['YKS',2027,5,19,'19 Haziran Cumartesi']];
(function(){var b=new Date(),h='';b=Date.UTC(b.getFullYear(),b.getMonth(),b.getDate());SINAV.forEach(function(s){var g=Math.round((Date.UTC(s[1],s[2],s[3])-b)/864e5);if(g>=0)h+='<div><b>'+g+'</b><span>'+s[0]+"'ye kalan gün"+'</span><small>'+s[4]+'</small></div>'});$('#say').innerHTML=h;if(!h)$('#say').hidden=true})();
/* ders: ad, kısa, kalem rengi */
var D_={mat:['Matematik','Mat.','#ffe27a'],fen:['Fen bilimleri','Fen','#bdeba4'],tur:['Türkçe','Tür.','#ffc2cf'],ink:['İnkılap tarihi','İnkılap','#ffd09a'],ing:['İngilizce','İng.','#dccbff'],fiz:['Fizik','Fiz.','#a9dcff'],kim:['Kimya','Kim.','#a5eadb'],biy:['Biyoloji','Biyo.','#bdeba4'],ede:['Edebiyat','Edeb.','#ffc2cf'],sos:['Tarih, coğrafya','Tar. Coğ.','#ffd09a']};
var SN=[['5–7. sınıf',{mat:2,fen:2,tur:1,ing:1}],['8. sınıf, LGS',{mat:3,fen:2,tur:2,ink:1,ing:1}],['9–11. sınıf',{mat:2,fiz:1,kim:1,biy:1,ede:1}],['12 ve mezun, YKS',{mat:4,fiz:2,kim:1,biy:1,tur:2,sos:1}]];
var GN=['Pzt','Sal','Çar','Per','Cum','Cmt','Paz'],GU=['Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi','Pazar'];
var HI=['16.30','17.40','18.50'],HS=['10.00','11.10','13.00','14.10'],UCR=420;
var snf=1,bos=[0,2,4,5],drs={};
function cog(o){var r={};for(var k in o)r[k]=o[k];return r}
drs=cog(SN[snf][1]);
function plan(){var g=bos.map(function(i){return {i:i,s:i>4?HS:HI,d:[]}}),q=[],k=Object.keys(drs),en=0,ac=[];k.forEach(function(x){en=Math.max(en,drs[x])});
 for(var t=0;t<en;t++)k.forEach(function(x){if(drs[x]>t)q.push(x)});
 q.forEach(function(x){var a=g.filter(function(y){return y.d.length<y.s.length&&y.d.indexOf(x)<0});if(!a.length)a=g.filter(function(y){return y.d.length<y.s.length});if(!a.length){ac.push(x);return}a.sort(function(m,n){return m.d.length/m.s.length-n.d.length/n.s.length||m.i-n.i});a[0].d.push(x)});
 return {g:g,ac:ac,n:q.length-ac.length}}
function yaz(){var p=plan(),m=0;p.g.forEach(function(y){m=Math.max(m,y.d.length)});
 $('#dB').textContent=SN[snf][0]+' planı';
 $('#tbl').style.gridTemplateColumns='repeat('+Math.max(1,p.g.length)+',1fr)';
 $('#tbl').innerHTML=p.g.map(function(y){var h='<div><h4>'+GN[y.i]+'</h4>';for(var i=0;i<Math.max(m,1);i++){var x=y.d[i];h+=x?'<div class="dk" style="background:'+D_[x][2]+'"><span class="k">'+D_[x][1]+'</span><span class="u">'+D_[x][0]+'</span><small>'+y.s[i]+'</small></div>':'<div class="dk bo">boş</div>'}return h+'</div>'}).join('')||'<p>Önce en az bir gün seç.</p>';
 $('#oS').textContent='Haftada '+p.n+' saat, ayda '+tl(p.n*4*UCR);
 $('#oN').textContent=p.ac.length?p.ac.length+' saat yer bulamadı, bir gün daha aç.':p.n>14?'Yoğun bir hafta, bir akşamı boş bırakmayı unutma.':'Bütün dersler sığdı.';return p}
$('#snf').innerHTML=SN.map(function(s,i){return '<button type="button" aria-pressed="'+(i===snf)+'">'+s[0]+'</button>'}).join('');
$('#gun').innerHTML=GN.map(function(s,i){return '<button type="button" aria-label="'+GU[i]+'" aria-pressed="'+(bos.indexOf(i)>-1)+'">'+s+'</button>'}).join('');
function liste(){$('#drs').innerHTML=Object.keys(drs).map(function(k){return '<li><b><i style="background:'+D_[k][2]+'"></i>'+D_[k][0]+'</b><div class="adt"><button type="button" data-e="'+k+'" aria-label="'+D_[k][0]+' azalt">−</button><span>'+drs[k]+'</span><button type="button" data-a="'+k+'" aria-label="'+D_[k][0]+' artır">+</button></div></li>'}).join('')}
$('#snf').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;snf=$$('#snf button').indexOf(b);$$('#snf button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});drs=cog(SN[snf][1]);liste();yaz()});
$('#gun').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var i=$$('#gun button').indexOf(b),j=bos.indexOf(i);if(j>-1)bos.splice(j,1);else bos.push(i);bos.sort();b.setAttribute('aria-pressed',j<0);yaz()});
$('#drs').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var a=b.getAttribute('data-a'),z=b.getAttribute('data-e'),k=a||z;drs[k]=Math.min(6,Math.max(0,drs[k]+(a?1:-1)));b.parentNode.children[1].textContent=drs[k];yaz()});
$('#frm').addEventListener('submit',function(e){e.preventDefault();var p=yaz();if(!p.n){$('#hata').textContent='Önce en az bir gün ve bir ders seç.';return}$('#hata').textContent='';var a=temiz($('#ad').value,40);
 yolla('Merhaba '+BIZ.ad+', deneme dersi istiyoruz.\n'+(a?'Öğrenci: '+a+'\n':'')+'Sınıf: '+SN[snf][0]+'\nPlan:\n'+p.g.filter(function(y){return y.d.length}).map(function(y){return GU[y.i]+': '+y.d.map(function(x,i){return y.s[i]+' '+D_[x][0]}).join('; ')}).join('\n')+'\nHaftada '+p.n+' saat. Sayfadaki aylık tutar: '+tl(p.n*4*UCR))});
liste();yaz();
