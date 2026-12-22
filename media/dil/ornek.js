/* Türkçe örnek siteleri yabancı ziyaretçiye İngilizce gösterir. Metinler media/dil/ornek/<sayfa>.js içinde (Türkçe → İngilizce).
   Sayfanın kendi betiği Türkçe çalışmaya devam eder; bu yüzden WhatsApp mesajları işletmeye Türkçe gider.
   Sayfa sonradan yeni yazı eklerse o da çevrilir. Sözlükte olmayan metin olduğu gibi kalır. */
(function(){
var G={'← EY Studios örnek çalışma':'← EY Studios sample work','EY Studios örnek çalışma':'EY Studios sample work'},K=[];
var W={Ocak:'January','Şubat':'February',Mart:'March',Nisan:'April','Mayıs':'May',Haziran:'June',Temmuz:'July','Ağustos':'August','Eylül':'September',Ekim:'October','Kasım':'November','Aralık':'December',
Pazartesi:'Monday','Salı':'Tuesday','Çarşamba':'Wednesday','Perşembe':'Thursday',Cuma:'Friday',Cumartesi:'Saturday',Pazar:'Sunday',
Oca:'Jan','Şub':'Feb',Mar:'Mar',Nis:'Apr',May:'May',Haz:'Jun',Tem:'Jul','Ağu':'Aug',Eyl:'Sep',Eki:'Oct',Kas:'Nov',Ara:'Dec',Pzt:'Mon',Sal:'Tue','Çar':'Wed',Per:'Thu',Cum:'Fri',Cmt:'Sat',Paz:'Sun','Bugün':'Today','bugün':'today','Yarın':'Tomorrow','yarın':'tomorrow','Açılış':'Opens','Kapanış':'Closes'};
var ay=/^(\d{1,2} )?([A-ZÇĞİÖŞÜa-zçğıöşü]+)( \d{4})?(,? [A-ZÇĞİÖŞÜa-zçğıöşü]+)?(,? ?\d{1,2}[:.]\d{2})?$/;
function n(x){return x.replace(/\s+/g,' ').trim()}
function p(t){
  if(Object.prototype.hasOwnProperty.call(G,t))return G[t];
  for(var i=0;i<K.length;i++)if(K[i][0].test(t))return t.replace(K[i][0],function(){var a=arguments;return K[i][1].replace(/\$(\d)/g,function(x,n){return a[n]==null?'':p(a[n])||a[n]})});
  var m;
  if(m=/^([^\d]*?)([+~]?)(\d{1,3}(?:\.\d{3})+|\d+)( TL)( ?\/ kişi)?$/.exec(t)){var b=m[1].trim(),e=b?(p(b.replace(/:$/,''))||b.replace(/:$/,''))+(/:$/.test(b)?': ':' '):'';return e+m[2]+m[3].replace(/\./g,',')+m[4]+(m[5]?' / person':'')}
  if(m=/^₺\d{1,3}(\.\d{3})+$/.exec(t))return t.replace(/\./g,',');
  if(m=/^(\d+) ürün$/.exec(t))return m[1]+(m[1]=='1'?' item':' items');
  if(m=/^(\d+) kişi$/.exec(t))return m[1]+' guests';
  if(m=/^(\d+) (saat|gün)$/.exec(t))return m[1]+(m[2]=='saat'?' hours':' days');
  if((m=ay.exec(t))&&(W[m[2]]||(m[4]&&W[m[4].replace(/^,? /,'')])))return t.replace(/[A-ZÇĞİÖŞÜa-zçğıöşü]+/g,function(w){return W[w]||w});
  return null;
}
function c(t){
  var k=n(t);if(!k||!/[A-Za-zÇĞİÖŞÜçğıöşü₺]/.test(k))return null;
  var r=p(k);
  if(r==null&&/ [·–|×] /.test(k)){var d=0,s=k.split(/( [·–|×] )/).map(function(x,i){if(i%2)return x;var y=p(x.trim());if(y!=null){d=1;return y}return x}).join('');if(d)r=s}
  if(r==null&&(k.charAt(0)=='·'||/:$/.test(k))){var z=k.replace(/^· ?|:$/g,''),y=p(z);if(y!=null)r=(k.charAt(0)=='·'?'· ':'')+y+(/:$/.test(k)?':':'')}
  return r==null||r===k?null:(/^\s/.test(t)?' ':'')+r+(/\s$/.test(t)?' ':'');
}
var A=['placeholder','aria-label','alt','title'];
function yaz(d){var q=d.parentNode;if(!q||/^(SCRIPT|STYLE|TEXTAREA|NOSCRIPT)$/.test(q.nodeName)||q.closest&&q.closest('[data-tr-kal]'))return;var r=c(d.data);if(r==null)return;
  if(q.nodeName=='OPTION'&&!q.hasAttribute('value'))q.setAttribute('value',n(d.data));
  if(q.childNodes.length==1)q.setAttribute('data-tr',n(d.data));d.data=r}
function oz(e){for(var i=0;i<4;i++){var v=e.getAttribute(A[i]),r=v&&c(v);if(r!=null&&r)e.setAttribute(A[i],r.trim())}}
function gez(k){if(k.nodeType==3)return yaz(k);if(k.nodeType!=1)return;oz(k);var w=document.createTreeWalker(k,5),x;while(x=w.nextNode())x.nodeType==3?yaz(x):oz(x)}
window.eyOrnek=function(s,k){for(var i in s)G[i]=s[i];K=(k||[]).map(function(x){return[new RegExp(x[0]),x[1]]});
  function b(){var h=document.documentElement;h.lang='en';var t=c(document.title);if(t)document.title=t.trim();gez(document.body);
    new MutationObserver(function(L){L.forEach(function(m){if(m.type=='childList')[].forEach.call(m.addedNodes,gez);else if(m.type=='characterData')yaz(m.target);else oz(m.target)})}).observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:A});
    h.classList.remove('ey-wait')}
  document.readyState=='loading'?addEventListener('DOMContentLoaded',b):b()};
})();
