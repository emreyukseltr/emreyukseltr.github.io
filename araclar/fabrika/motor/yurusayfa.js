/* yuru.js'i sayfaya bağlar: ilk resim → tuval geçişi, kaydırma payı, yazılar, telefon/bilgisayar sahne listesi, tabela, ses düğmesi, hareketsiz görünüm.
   yuruSayfa({yer:'/media/x/',sn:{d,m},ad:'Asıl ad',yazi:'60px Kurale',soz:[[a,b],...],tabela(en,boy),ses(),her(v),ust}) ; sayfada #film #sahne #ilk .soz #ses bulunur */
function yuruSayfa(o){var H=D.documentElement,az=matchMedia('(prefers-reduced-motion:reduce)').matches,DK=matchMedia('(max-aspect-ratio:1/1)'),film=$('#film'),sh=$('#sahne'),SZ=$$('.soz'),U=0,V=0,LZ=0,M=null,SES=null,Y=o.yer;
 function bir(K){return K.s.filter(function(s){return s.a==0})[0].r}
 if(BIZ.ad!=o.ad&&o.tabela){$('#sahne source').srcset=Y+bir(o.sn.m);$('#ilk').src=Y+bir(o.sn.d)}
 function dus(){M=null;var c=$('#sahne canvas');c&&c.remove();film.classList.remove('hz');H.classList.add('duz')}
 function kur(){var c=D.createElement('canvas'),K=JSON.parse(JSON.stringify(o.sn[DK.matches?'m':'d'])),S=K.s;c.setAttribute('aria-hidden','true');$('#sahne picture').after(c);S.forEach(function(s){s.r=Y+s.r;s.z=Y+s.z});
  M=yuruKur({tuval:c,aci:50,sirali:1,ust:o.ust==null?.2:o.ust,ag:DK.matches?260:320,yol:K.yol,sahneler:S,her:function(z){var d=Math.min(60,z-LZ);LZ=z;V+=(U-V)*(1-Math.exp(-d*.0072));if(Math.abs(U-V)<.0004)V=U;SES&&SES.yak(V);o.her&&o.her(V);return V},olmadi:dus});if(!M)return;
  var B=S.filter(function(s){return s.a==0}),n=B.length;B.forEach(function(s){M.al(s,function(){if(--n)return;(D.fonts&&D.fonts.load?D.fonts.load(o.yazi,BIZ.ad+'aİş').catch(function(){}):Promise.resolve()).then(function(){if(!M)return;var tk;if(o.tabela)S.forEach(function(s){var t=s.tab;if(t)M.tabela(s,tk=tk||o.tabela(t.en,t.boy))});V=U;M.bas();requestAnimationFrame(function(){requestAnimationFrame(function(){film.classList.add('hz')})});setTimeout(function(){/* gerisi sırayla, ikişer ikişer iner */var R=S.filter(function(s){return s.a>0}).sort(function(a,b){return a.a-b.a}),ilk=M,sir=function(){var s=M==ilk&&R.shift();s&&M.al(s,sir)};sir();sir()},200)})})});
  new IntersectionObserver(function(e){M&&M.gor(e[e.length-1].isIntersecting)}).observe(sh)}
 function olc(){var r=film.getBoundingClientRect(),y=r.height-innerHeight,g=0;U=y>0?Math.max(0,Math.min(1,-r.top/y)):0;SZ.forEach(function(s,i){var v=U>=o.soz[i][0]&&U<o.soz[i][1];g|=v;s.classList.toggle('ac',v)});film.classList.toggle('yz',!!g)}
 if(az)H.classList.add('duz');else{addEventListener('scroll',olc,{passive:true});addEventListener('resize',olc);var bs=function(){olc();kur()};'requestIdleCallback' in window?requestIdleCallback(bs,{timeout:900}):setTimeout(bs,250);
  addEventListener('pointermove',function(e){if(e.pointerType!='touch'&&M)M.bak((e.clientX/innerWidth-.5)*2,(e.clientY/innerHeight-.5)*-2)},{passive:true});
  DK.addEventListener&&DK.addEventListener('change',function(){if(!M)return;M.gor(0);$('#sahne canvas').remove();film.classList.remove('hz');M=null;kur()})}
 var b=$('#ses');if(b){if(!o.ses||!(window.AudioContext||window.webkitAudioContext))b.remove();else b.onclick=function(){SES=SES||o.ses();if(!SES)return b.remove();var a=b.getAttribute('aria-pressed')!='true';b.setAttribute('aria-pressed',a);SES.ac(a);SES.yak(V)}}
 return{az:az}}
