(function(){
  var D=document,ad=D.getElementById('ad'),adr=D.getElementById('adr'),yol=D.getElementById('yol'),lis=D.getElementById('lis'),mes=D.body.getAttribute('data-ad'),ilk=adr.textContent;
  var H={'ç':'c','ğ':'g','ı':'i','ö':'o','ş':'s','ü':'u','â':'a','î':'i','û':'u','&':'ve'};
  function al(){return ad.value.replace(/[<>\\{}|*]/g,'').replace(/\s+/g,' ').trim().slice(0,40)}
  function yaz(){
    var a=al(),s=a.toLocaleLowerCase('tr-TR').replace(/[çğıöşüâîû&]/g,function(c){return H[c]}).replace(/[^a-z0-9]/g,'').slice(0,28);
    adr.textContent=s?'www.'+s+'.com.tr':ilk;
    try{a?sessionStorage.setItem('ey-ad',a):sessionStorage.removeItem('ey-ad')}catch(e){}
    [].forEach.call(D.querySelectorAll('[data-o]'),function(l){l.href=l.getAttribute('href').split('?')[0]+(a?'?m='+encodeURIComponent(a):'')});
    ileti();
  }
  function ileti(){
    var v=[],y=[];[].forEach.call(lis.querySelectorAll('input'),function(i){(i.checked?v:y).push(i.value)});
    var a=al(),t='Merhaba, '+(a?a+' için ':'')+'bilgi almak istiyorum.\nKonu: '+mes+(v.length?'\n\nHazır olanlar:\n'+v.map(function(i){return '• '+i}).join('\n')+(y.length?'\n\nEksik olanlar:\n'+y.map(function(i){return '• '+i}).join('\n'):''):'');
    yol.href='https://wa.me/905306284284?text='+encodeURIComponent(t);
  }
  try{var k=sessionStorage.getItem('ey-ad');if(k)ad.value=k}catch(e){}
  ad.addEventListener('input',yaz);lis.addEventListener('change',ileti);lis.addEventListener('submit',function(e){e.preventDefault()});
  D.getElementById('ac').addEventListener('submit',function(e){e.preventDefault();var a=al(),f=this,m=f.elements.masa,q=[];if(m)q.push('masa='+m.value);if(a)q.push('m='+encodeURIComponent(a));location.href=f.getAttribute('action')+(q.length?'?'+q.join('&'):'')});
  addEventListener('pageshow',yaz);yaz();
})();
