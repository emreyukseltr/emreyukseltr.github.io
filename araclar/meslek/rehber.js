(function(){
  var D=document,q=function(s){return D.querySelector(s)},W='https://wa.me/905306284284?text=';
  function alan(v){v=(v||'').trim();if(!v)return '';if(!/^https?:\/\//i.test(v))v='https://'+v;try{var h=new URL(v).hostname.toLowerCase().replace(/\.$/,'').replace(/^www\./,'');return /^[a-z0-9.-]+\.[a-z0-9-]{2,}$/.test(h)?h:''}catch(e){return ''}}
  function yaz(e,t,d){e.textContent=t;e.setAttribute('data-d',d||0)}
  function kopya(t,b){var ilk=b.textContent;function ok(){b.textContent='Kopyalandı';setTimeout(function(){b.textContent=ilk},1800)}
    function yedek(){var a=D.createElement('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';D.body.appendChild(a);a.select();try{D.execCommand('copy');ok()}catch(e){}a.remove()}
    navigator.clipboard?navigator.clipboard.writeText(t).then(ok,yedek):yedek()}
  var s=q('#f-site');if(s)s.addEventListener('submit',function(e){e.preventDefault();var h=alan(s.elements.a.value),r=q('#s-site');if(!h)return yaz(r,'Adresi isletmeniz.com biçiminde yazın.',2);yaz(r,'');open('https://www.google.com/search?q='+encodeURIComponent('site:'+h),'_blank','noopener')});
  var d=q('#f-dns');if(d)d.addEventListener('submit',function(e){e.preventDefault();var h=alan(d.elements.a.value),r=q('#s-dns');if(!h)return yaz(r,'Adresi isletmeniz.com biçiminde yazın.',2);yaz(r,'Kontrol ediliyor…');
    function sor(t){return fetch('https://dns.google/resolve?name='+encodeURIComponent(h)+'&type='+t).then(function(x){return x.json()})}
    Promise.all([sor('A'),sor('NS')]).then(function(c){var a=c[0],n=c[1];
      if(a.Status===3)return yaz(r,h+' kayıtlarda bulunamadı. Süresi dolmuş ya da yanlış yazılmış olabilir. Alan adı firmanızın paneline bakın.',2);
      if(a.Status===2)return yaz(r,h+' kayıtlı görünüyor, ancak DNS sunucusu yanıt vermiyor. Alan adı askıda ya da ad sunucusu ayarı hatalı olabilir.',2);
      if(!(a.Answer||[]).some(function(x){return x.type===1}))return yaz(r,(n.Answer?h+' kayıtlı, ancak bir sunucuya bağlanmamış.':h+' için sunucu kaydı bulunamadı.')+' DNS ayarındaki A kaydını kontrol edin.',2);
      var dur=new Promise(function(o){setTimeout(function(){o(0)},8000)});
      return Promise.race([fetch('https://'+h+'/',{mode:'no-cors',cache:'no-store'}).then(function(){return 1},function(){return 0}),dur]).then(function(ok){
        ok?yaz(r,'Alan adı çalışıyor ve sunucu yanıt veriyor. Site yine de düzgün görünmüyorsa sorun yazılımda ya da içeriktedir; aşağıdaki hata tablosuna bakın.',1):yaz(r,'Alan adı çalışıyor, ancak sunucuya güvenli bağlantı kurulamadı. Sorun büyük olasılıkla barındırmada ya da SSL sertifikasındadır.',2)})
    }).catch(function(){yaz(r,'Şu an kontrol edilemedi. İnternet bağlantınıza bakıp yeniden deneyin.',2)})});
  var l=q('#f-lis');if(l){var wb=q('#l-wa');function metin(){var v=[],y=[];[].forEach.call(l.querySelectorAll('input'),function(i){(i.checked?v:y).push('• '+i.value)});return (v.length?'Tamam olanlar:\n'+v.join('\n'):'')+(v.length&&y.length?'\n\n':'')+(y.length?'Eksik olanlar:\n'+y.join('\n'):'')}
    function g(){wb.href=W+encodeURIComponent('Merhaba, bilgi almak istiyorum.\nKonu: '+D.body.getAttribute('data-ad')+'\n\n'+metin())}l.addEventListener('change',g);g();q('#l-kop').addEventListener('click',function(){kopya(metin(),this)})}
  var m=q('#m-kop');if(m)m.addEventListener('click',function(){kopya(q('#m-met').textContent,m)});
})();
