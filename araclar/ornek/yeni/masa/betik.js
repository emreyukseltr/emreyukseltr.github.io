/* --- dil: Türkçe sayfanın içinde, öbür altı dil media/dil/ornek/masa.js dosyasında --- */
var TR=%%TR%%,PD=window.eyPD||null,DL=window.eyD||'tr',TRAD={en:'İngilizce',de:'Almanca',nl:'Felemenkçe',fr:'Fransızca',it:'İtalyanca',es:'İspanyolca'},AZ=matchMedia('(prefers-reduced-motion:reduce)').matches;
function t(k){var o=DL!=='tr'&&PD&&PD[DL];return(o&&o[k])||TR[k]||k}
function f1(s,a,b){return s.replace('{0}',a).replace('{1}',b)}
function para(n){return String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g,DL==='en'?',':DL==='fr'?'\u202f':'.')+' TL'}
function kac(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function not_(){return DL==='tr'?'':'\n(Müşteri dili: '+TRAD[DL]+')'}
var ADR=Q.has('c')?temiz(Q.get('c'),90):'Zafer Mah. Köşe Sk. No: 1, Efeler / Aydın';
$$('[data-adr]').forEach(function(e){if(ADR)e.textContent=ADR;else e.remove()});

/* --- ürünler (f fiyat, k kalori, a alerjen harfleri, t tek seçim, z hazır seçim, n ekler) ve görsel ölçüleri (cm) --- */
var UL=%%URUN%%.u,OL=%%OLCU%%,U={};UL.forEach(function(u){U[u.i]=u});
/* taburelerin masadaki açıları; ilk iki kişi önde oturur */
var ACI=[-135,-45,135,45,-90,90],R=35,EN=6,COK=40;
function ms_(v){return String(v||'').replace(/[^0-9A-Za-zÇĞİÖŞÜçğıöşü]/g,'').slice(0,6)}
var MS=ms_(Q.get('masa')),AN='ey-masa|'+BIZ.ad+'|'+MS,S={n:2,k:0,ad:[],L:[],nt:'',g:[],c:0};
try{var es=JSON.parse(sessionStorage.getItem(AN)||'null');if(es&&es.L){es.L=es.L.filter(function(x){return U[x.u]&&(x.k==='o'||x.k<EN)});for(var q in S)if(es[q]!==undefined)S[q]=es[q];if(!MS&&es.ms)MS=ms_(es.ms)}}catch(e){}
function sakla(){try{S.ms=MS;sessionStorage.setItem(AN,JSON.stringify(S))}catch(e){}}
function kisi(k){return k==='o'?t('ort'):(S.ad[k]||f1(t('kis'),k+1))}
function kisiT(k){return k==='o'?TR.ort:(S.ad[k]||f1(TR.kis,k+1))}
function top_(f){return S.L.reduce(function(a,x){return a+(!f||f(x)?U[x.u].f:0)},0)}
var duyZ;function duyur(s,gz){var e=$('#duy');clearTimeout(duyZ);e.textContent='';e.className=gz?'tst':'sr';duyZ=setTimeout(function(){e.textContent=s;if(gz)duyZ=setTimeout(function(){e.className='sr'},3600)},60)}

/* --- sahne: tabureler, ürünlerin masaya dizilişi --- */
var ut=$('#ut'),org=$('#org'),shn=$('#shn'),cub=$('#cub'),gor=true;
function u_(n){return'calc(var(--u)*'+(Math.round(n*100)/100)+')'}
function res(ad,k,c){var o=OL[ad];return'<img'+(c?' class="'+c+'"':'')+' src="/media/masa/'+ad+'.webp" alt="" draggable="false" style="left:'+u_(8.7-o.x*k)+';top:'+u_(7.6-o.y*k)+';width:'+u_(o.w*k)+'">'}
function tabYaz(){$('#tbl').innerHTML=ACI.slice(0,S.n).map(function(a,k){a*=Math.PI/180;var y=-43.5*Math.sin(a)*.866;return'<label class="tb '+(y>0?'on_':'ar_')+'" style="left:'+u_(43.5*Math.cos(a))+';top:'+u_(y)+'"><input type="radio" name="kt" value="'+k+'"'+(S.k===k?' checked':'')+'>'+res('tabure',.555)+res('minder',.555,'mn')+'<b>'+(k+1)+'</b><span>'+kac(S.ad[k]||'')+'</span></label>'}).join('');
 $$('#tbl input').forEach(function(i,k){i.setAttribute('aria-label',kisi(k))});$('.dnt input').checked=S.k==='o';
 shn.setAttribute('data-n',S.n);$('#kn').textContent=S.n===1?t('kn1'):f1(t('knc'),S.n);$('#kEk').disabled=S.n<2;$('#kAr').disabled=S.n>=EN;
 var h='';for(var k=0;k<S.n;k++)h+='<label><input type="radio" name="kb" value="'+k+'"><span>'+(k+1)+'</span></label>';h+='<label class="or"><input type="radio" name="kb" value="o"><span>'+t('ort')+'</span></label>';$('#cs').innerHTML=h;$$('#cs input').forEach(function(i){var k=i.value==='o'?'o':+i.value;i.checked=S.k===k;i.setAttribute('aria-label',kisi(k))});hedYaz()}
function hed(k){if(k==='o')return[0,0];var a=ACI[k]*Math.PI/180;return[Math.cos(a)*R*.62,Math.sin(a)*R*.62]}
function hedYaz(){var h=hed(S.k),e=$('#hdf');e.style.setProperty('--x',h[0].toFixed(1));e.style.setProperty('--y',(-h[1]*.866).toFixed(1));e.classList.toggle('or_',S.k==='o')}
function sec(k){S.k=k;$$('input[name=kt],input[name=kb]').forEach(function(i){i.checked=i.value===String(k)});hedYaz();sayYaz();csKay();sakla()}
function csKay(){var c=$('#cs'),i=$('#cs input:checked');if(i&&!cub.hidden){i=i.parentNode;c.scrollLeft=i.offsetLeft-c.offsetLeft-(c.clientWidth-i.offsetWidth)/2}}
shn.addEventListener('change',function(e){if(e.target.name==='kt')sec(e.target.value==='o'?'o':+e.target.value)});
cub.addEventListener('change',function(e){if(e.target.name==='kb')sec(e.target.value==='o'?'o':+e.target.value)});
$('#kAr').addEventListener('click',function(){if(S.n<EN){S.n++;S.k=S.n-1;tabYaz();ciz()}});
$('#kEk').addEventListener('click',function(){if(S.n<2)return;S.n--;var k=S.n;S.ad.length=Math.min(S.ad.length,k);S.L.forEach(function(x){if(x.k===k)x.k='o'});if(S.k===k)S.k=k-1;tabYaz();ciz()});
/* her ürün kişinin önüne çekilir, birbirini iter, masadan taşmaz; masa doldukça hepsi küçülür */
function diz(){var L=S.L,a=0,say={},P,s,E=[{x:-25.5,y:1.5,r:7},{x:26,y:0,r:5.6}];if(!L.length)return[];
 L.forEach(function(x){a+=OL[x.u].r*OL[x.u].r});s=Math.max(.36,Math.min(1,Math.sqrt(.42*R*R/a)));
 P=L.map(function(x){var r=OL[x.u].r*s,h=hed(x.k),c=say[x.k]=(say[x.k]||0)+1,b=c*2.399+(x.k==='o'?0:x.k),m=c>1?r*Math.sqrt(c)*.7:0;return{x:h[0]+Math.cos(b)*m,y:h[1]+Math.sin(b)*m,a:h[0],b:h[1],r:r,s:s,i:x}});
 for(var z=0;z<180;z++){var g=.05*(1-z/180);P.forEach(function(p,i){p.x+=(p.a-p.x)*g;p.y+=(p.b-p.y)*g;
  for(var j=i+1;j<P.length;j++){var o=P[j],dx=o.x-p.x,dy=o.y-p.y,d=Math.hypot(dx,dy)||.01,m=(p.r+o.r)*.97;if(d<m){if(d<.02){dx=Math.cos(i*7+j);dy=Math.sin(i*7+j);d=1}var w=(m-d)/2/d;p.x-=dx*w;p.y-=dy*w;o.x+=dx*w;o.y+=dy*w}}
  E.forEach(function(o){var dx=p.x-o.x,dy=p.y-o.y,d=Math.hypot(dx,dy)||.01,m=p.r+o.r;if(d<m){p.x+=dx/d*(m-d);p.y+=dy/d*(m-d)}});
  var d=Math.hypot(p.x,p.y),m=R-1.2-p.r*.92;if(d>m){p.x*=m/d;p.y*=m/d}})}
 return P}
function ciz(yeni){var P=diz(),var_={};P.forEach(function(p){var x=p.i,o=OL[x.u],e=$('.sp[data-i="'+x.i+'"]',ut),y=-p.y*.866;var_[x.i]=1;
  if(!e){e=D.createElement('button');e.type='button';e.className='sp'+(yeni&&yeni[x.i]?' yk':'');e.setAttribute('data-i',x.i);['ox','oy','ow','oh','w'].forEach(function(k){e.style.setProperty('--'+k,o[k])});e.style.setProperty('--bx',o.x);e.style.setProperty('--by',o.y);e.innerHTML='<img src="/media/masa/'+x.u+'.webp" alt="" draggable="false">';ut.appendChild(e)}
  e.style.setProperty('--x',p.x.toFixed(2));e.style.setProperty('--y',y.toFixed(2));e.style.setProperty('--s',p.s.toFixed(3));e.style.zIndex=100+Math.round(y*2);
  e.setAttribute('aria-label',t('n_'+x.u)+', '+kisi(x.k)+'. '+t('dzn'));if(x.s&&!$('i',e))e.insertAdjacentHTML('beforeend','<i></i>');if(!x.s&&$('i',e))$('i',e).remove()});
 $$('.sp',ut).forEach(function(e){if(!var_[e.getAttribute('data-i')])e.remove()});
 org.classList.toggle('dolu',!!S.L.length);var T=para(top_());$$('.tp').forEach(function(e){e.textContent=T});$('#hs').hidden=$('#cA').hidden=!S.L.length;sayYaz();sakla()}
function sayYaz(){var n={};S.L.forEach(function(x){if(x.k===S.k&&!x.s)n[x.u]=(n[x.u]||0)+1});$$('.koy').forEach(function(b){var a=$('.ar',b),c=n[b.getAttribute('data-u')];if(c)a.setAttribute('data-n',c);else a.removeAttribute('data-n')})}

/* --- masaya koyma: ürün dokunulan yerden masaya (ya da alt şeritteki kişiye) uçar --- */
function koy(u,sec_,r0,ad){var y={},son;ad=ad||1;if(S.L.length+ad>COK){duyur(t('dDol'),1);return}
 var o=U[u],k=sec_&&sec_.k!==undefined?sec_.k:S.k,tt=sec_?sec_.t:(o.z!==undefined?o.t[o.z]:''),n=sec_?sec_.n:[];
 for(var i=0;i<ad;i++){son={i:++S.c,u:u,k:k,t:tt,n:n.slice(),s:0};S.L.push(son);y[son.i]=1}
 var ucan=!AZ&&r0&&D.body.animate;ciz(ucan&&gor?y:null);duyur(f1(t('dKon'),t('n_'+u),para(top_())));if(!ucan)return;
 if(gor)Object.keys(y).forEach(function(i,j){var e=$('.sp[data-i="'+i+'"]',ut);requestAnimationFrame(function(){var im=$('img',e),q=son1(e,im);uc(u,r0,q,j*90,function(){e.classList.remove('yk')})})});
 else{var c=$('#cs input[value="'+k+'"]');if(c){c=c.parentNode;var b=c.getBoundingClientRect();uc(u,r0,{left:b.left+b.width/2-15,top:b.top+b.height/2-15,width:30},0,function(){if(c.animate)c.animate([{transform:'scale(1)'},{transform:'scale(1.18)'},{transform:'scale(1)'}],{duration:260})},1)}}}
/* sprite geçiş halindeyken varacağı yeri hesapla */
function son1(e,im){var o=org.getBoundingClientRect(),u=shn.getBoundingClientRect().height/(+getComputedStyle(shn).getPropertyValue('--tp')+ +getComputedStyle(shn).getPropertyValue('--bt')),g=function(k){return+e.style.getPropertyValue('--'+k)},s=g('s');return{left:o.left+(g('x')-g('bx')*s)*u,top:o.top+(g('y')-g('by')*s)*u,width:g('w')*s*u}}
function uc(u,a,b,bek,bit,son){var e=D.createElement('div'),k=b.width/a.width,ust=Math.min(a.top,b.top)-Math.min(90,40+Math.abs(a.left-b.left)*.12),mk=(1+k)/2;e.className='uc';e.style.width=a.width+'px';e.innerHTML='<img src="/media/masa/'+u+'.webp" alt="">';D.body.appendChild(e);var im=e.firstChild;im.style.transformOrigin='0 0';
 var op={duration:560,delay:bek,fill:'both'};e.animate([{transform:'translateX('+a.left+'px)'},{transform:'translateX('+b.left+'px)'}],{duration:560,delay:bek,fill:'both',easing:'cubic-bezier(.35,0,.55,1)'});
 var an=im.animate([{transform:'translateY('+a.top+'px) scale(1)',opacity:1,easing:'cubic-bezier(.2,.7,.5,1)'},{transform:'translateY('+ust+'px) scale('+mk+')',opacity:1,offset:.45,easing:'cubic-bezier(.5,0,.85,.6)'},{transform:'translateY('+b.top+'px) scale('+k+')',opacity:son?.2:1}],op);
 var z=0,f=function(){if(z)return;z=1;bit();e.remove()};an.onfinish=f;setTimeout(f,900+bek)}
$('#menu').addEventListener('click',function(e){var b=e.target.closest('.koy'),i=e.target.closest('.bil');if(b)koy(b.getAttribute('data-u'),null,$('img',b).getBoundingClientRect());else if(i)urunAc(i.getAttribute('data-b'))});
ut.addEventListener('click',function(e){var b=e.target.closest('.sp');if(!b)return;var x=S.L.filter(function(x){return x.i===+b.getAttribute('data-i')})[0];if(x&&x.s)adisAc();else if(x)urunAc(x.u,x)});

/* --- pencereler --- */
function ac(d){if(d.open)return;D.documentElement.classList.add('kl');if(d.showModal)d.showModal();else d.setAttribute('open','')}
function kapa(d){if(d.close)d.close();else{d.removeAttribute('open');D.documentElement.classList.remove('kl')}}
$$('dialog').forEach(function(d){d.addEventListener('close',function(){D.documentElement.classList.remove('kl')});d.addEventListener('click',function(e){if(e.target===d){var r=d.getBoundingClientRect();if(e.clientY<r.top||e.clientY>r.bottom||e.clientX<r.left||e.clientX>r.right)kapa(d)}if(e.target.closest('.kp'))kapa(d)})});
function kpH(){return'<button type="button" class="kp" aria-label="'+t('kap')+'"></button>'}
function rad(ad,L,sec__,tip){return'<div class="sc">'+L.map(function(x){return'<label><input type="'+(tip||'radio')+'" name="'+ad+'" value="'+x[0]+'"'+((tip?sec__.indexOf(x[0])>=0:String(sec__)===String(x[0]))?' checked':'')+'><span>'+kac(x[1])+'</span></label>'}).join('')+'</div>'}
function kisiler(){var L=[];for(var k=0;k<S.n;k++)L.push([k,kisi(k)]);L.push(['o',t('ort')]);return L}
function msH(){return MS?'':'<label class="lb" for="mn_">'+t('msn')+'</label><input class="mni" id="mn_" inputmode="numeric" autocomplete="off" maxlength="6" aria-describedby="mnY"><p class="gn" id="mnY">'+t('msh')+'</p>'}
function msAl(kok){if(MS)return true;var i=$('#mn_',kok),v=ms_(i&&i.value);if(!v){i.setAttribute('aria-invalid','true');i.focus();return false}MS=v;kartYaz();return true}

/* ürün: içindekiler, alerjenler, seçenekler; masadaki ürüne dokununca düzenleme */
function urunAc(u,x){var o=U[u],d=$('#dU'),f=$('#uF'),adt=1,al=o.a.split('').filter(Boolean).map(function(a){return t('a_'+a)}).join(', ')||t('yok');
 f.innerHTML=kpH()+'<div class="uu"><img src="/media/masa/'+u+'.webp" width="'+Math.round(OL[u].w*20)+'" height="'+Math.round(OL[u].h*20)+'" alt=""></div><div class="pn"><div class="uf"><h2 id="uA" style="padding:0">'+t('n_'+u)+'</h2><b>'+para(o.f)+'</b></div><dl class="ub"><dt>'+t('icn')+'</dt><dd>'+t('i_'+u)+'</dd><dt>'+t('alr')+'</dt><dd>'+al+'</dd><dt>'+t('prs')+'</dt><dd>'+f1(t('prv'),o.k)+'</dd></dl>'
 +(o.t||o.n?'<h3 id="uN">'+t('nas')+'</h3><div role="group" aria-labelledby="uN" style="display:grid;gap:8px">'+(o.t?rad('ut',o.t.map(function(k){return[k,t('o_'+k)]}),x?x.t:(o.z!==undefined?o.t[o.z]:'')):'')+(o.n?rad('un',o.n.map(function(k){return[k,t('o_'+k)]}),x?x.n:[],'checkbox'):'')+'</div>':'')
 +'<h3 id="uK">'+t('kmo')+'</h3><div role="group" aria-labelledby="uK">'+rad('uk',kisiler(),x?x.k:S.k)+'</div>'
 +'<div class="al">'+(x?'<button type="button" class="dg sil">'+t('kal')+'</button><button type="submit" class="dg">'+t('kay')+'</button>':'<div class="ade" role="group" aria-label="'+t('adt')+'"><button type="button" data-d="-1" aria-label="'+t('baz')+'" disabled>−</button><b>1</b><button type="button" data-d="1" aria-label="'+t('bra')+'">+</button></div><button type="submit" class="dg"><span>'+t('koy')+'</span></button>')+'</div></div>';
 f.onclick=function(e){var b=e.target.closest('[data-d]');if(b){adt=Math.max(1,Math.min(9,adt+ +b.getAttribute('data-d')));$('.ade b',f).textContent=adt;$('[data-d="-1"]',f).disabled=adt<2;$('.uf b',f).textContent=para(o.f*adt)}if(e.target.closest('.sil')){S.L=S.L.filter(function(y){return y!==x});kapa(d);ciz();duyur(f1(t('dKal'),t('n_'+u),para(top_())))}
  var r=e.target;if(r.name==='ut'&&o.z===undefined){if(r.dataset.o==='1'){r.checked=false;r.dataset.o=''}else{$$('[name=ut]',f).forEach(function(q){q.dataset.o=''});r.dataset.o='1'}}};
 if(x&&o.z===undefined)$$('[name=ut]',f).forEach(function(q){if(q.checked)q.dataset.o='1'});
 f.onsubmit=function(e){e.preventDefault();var k=$('[name=uk]:checked',f).value,c={k:k==='o'?'o':+k,t:($('[name=ut]:checked',f)||{}).value||'',n:$$('[name=un]:checked',f).map(function(i){return i.value})},r=$('.uu img',f).getBoundingClientRect();kapa(d);if(x){x.k=c.k;x.t=c.t;x.n=c.n;ciz()}else koy(u,c,r,adt)};
 ac(d);d.scrollTop=0}

/* --- adisyon --- */
function acik(x,T){var a=[];if(x.t&&x.t!=='norm')a.push(x.t);a=a.concat(x.n);return a.map(function(k){return T?TR['o_'+k]:t('o_'+k)}).join(', ')}
function satir(L){var G=[],I={};L.forEach(function(x){var k=x.u+'|'+x.t+'|'+x.n.join();if(!I[k]){I[k]={x:x,n:0};G.push(I[k])}I[k].n++;I[k].k=k});return G}
function kbasi(){var or=top_(function(x){return x.k==='o'})/S.n,A=[];for(var k=0;k<S.n;k++){var v=top_(function(x){return x.k===k})+or;if(v)A.push(kisi(k)+' '+para(v))}return A.length>1?A:[]}
function adisYaz(){var F=$('#aF'),od=D.activeElement&&D.activeElement.getAttribute&&D.activeElement.getAttribute('data-f'),ym=S.L.filter(function(x){return!x.s}),h=kpH()+'<div class="pn"><h2 id="aA">'+t('ads')+'</h2><p class="abs"><b>'+(MS?f1(t('mas'),kac(MS)):kac(BIZ.ad))+'</b><span>'+new Date().toLocaleDateString(DL,{day:'numeric',month:'long',year:'numeric'})+'</span></p>';
 if(!S.L.length)h+='<p class="ntk">'+t('bos')+'</p>';
 kisiler().forEach(function(p){var k=p[0],L=ym.filter(function(x){return x.k===k});if(!L.length)return;var a=L.reduce(function(a,x){return a+U[x.u].f},0);
  h+='<section class="kis_"><div class="bs">'+(k==='o'?'<b>'+t('ort')+'</b>':'<input data-ad_="'+k+'" data-f="a'+k+'" value="'+kac(S.ad[k]||'')+'" placeholder="'+f1(t('kis'),k+1)+'" aria-label="'+f1(t('isi'),k+1)+'" maxlength="24" autocomplete="off">')+'<span>'+para(a)+'</span></div>'+satir(L).map(function(g){var x=g.x,ek=acik(x),f=k+g.k;return'<div class="st"><div class="ade" role="group" aria-label="'+t('n_'+x.u)+'"><button type="button" data-ek="-1" data-x="'+x.i+'" data-f="e'+f+'" aria-label="'+t('baz')+'">−</button><b>'+g.n+'</b><button type="button" data-ek="1" data-x="'+x.i+'" data-f="r'+f+'" aria-label="'+t('bra')+'">+</button></div><button type="button" class="du" data-du="'+x.i+'">'+t('n_'+x.u)+(ek?'<small>'+ek+'</small>':'')+'</button><span>'+para(U[x.u].f*g.n)+'</span></div>'}).join('')+'</section>'});
 if(S.L.length){var kb=kbasi();if(ym.length)h+='<p class="tpl"><span>'+t('top')+'</span><span>'+para(top_(function(x){return!x.s}))+'</span></p>';if(kb.length&&ym.length===S.L.length)h+='<p class="kbs">'+t('bol')+': '+kac(kb.join(', '))+'</p>'}
 if(ym.length)h+='<label class="lb" for="nt_">'+t('ntm')+'</label><textarea id="nt_" rows="2" maxlength="240" data-f="nt" placeholder="'+t('ntp')+'">'+kac(S.nt)+'</textarea>'+msH()+'<div class="al"><button type="button" class="dg" id="gon">'+t('gon')+'</button></div><p class="ntk">'+t('ode')+'</p>';
 S.g.slice().reverse().forEach(function(g,i){var L=S.L.filter(function(x){return x.s===g.n});if(!L.length)return;h+='<section class="kis_"'+(i||ym.length?' style="margin-top:14px"':'')+'><div class="bs"><b>'+f1(t('gnd'),g.t)+'</b><span>'+para(L.reduce(function(a,x){return a+U[x.u].f},0))+'</span></div>'+satir(L).map(function(q){return'<p class="gn">'+q.n+' × '+t('n_'+q.x.u)+(acik(q.x)?' ('+acik(q.x)+')':'')+'</p>'}).join('')+(i?'':'<button type="button" class="ln" id="geri_">'+t('ger')+'</button>')+'</section>'});
 if(S.g.length){var kb2=kbasi();h+='<p class="tpl"><span>'+t('top')+'</span><span>'+para(top_())+'</span></p>'+(kb2.length?'<p class="kbs">'+t('bol')+': '+kac(kb2.join(', '))+'</p>':'')+'<div class="al"><button type="button" class="dg'+(ym.length?' ac_':'')+'" id="hsI">'+t('hes')+'</button></div>'}
 F.innerHTML=h+'</div>';if(od){var e=$$('[data-f]',F).filter(function(e){return e.getAttribute('data-f')===od})[0];if(e)e.focus()}}
function adisAc(){adisYaz();ac($('#dA'));$('#dA').scrollTop=0}
$('#aF').addEventListener('input',function(e){var k=e.target.getAttribute('data-ad_');if(k!==null){S.ad[+k]=temiz(e.target.value,24);tabYaz();sakla()}else if(e.target.id==='nt_'){S.nt=e.target.value;sakla()}});
$('#aF').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var i=+(b.getAttribute('data-x')||b.getAttribute('data-du')||0),x=S.L.filter(function(x){return x.i===i})[0];
 if(b.hasAttribute('data-ek')&&x){if(b.getAttribute('data-ek')==='1'){if(S.L.length<COK)S.L.push({i:++S.c,u:x.u,k:x.k,t:x.t,n:x.n.slice(),s:0})}else S.L=S.L.filter(function(y){return y!==x});ciz();adisYaz();duyur(t('top')+' '+para(top_()))}
 else if(b.hasAttribute('data-du')&&x){kapa($('#dA'));urunAc(x.u,x)}
 else if(b.id==='gon')gonder();
 else if(b.id==='geri_'){var g=S.g.pop();S.L.forEach(function(x){if(x.s===g.n)x.s=0});S.nt=g.y||'';ciz();adisYaz()}
 else if(b.id==='hsI'){kapa($('#dA'));garAc(1)}});
/* sipariş metni işletmeye her zaman Türkçe gider */
function gonder(){if(!msAl($('#aF')))return;var ym=S.L.filter(function(x){return!x.s}),m='Merhaba '+BIZ.ad+',\n*Masa '+MS+(S.g.length?' ek siparişi*':' siparişi*');
 kisiler().forEach(function(p){var L=ym.filter(function(x){return x.k===p[0]});if(!L.length)return;m+='\n\n'+kisiT(p[0])+':'+satir(L).map(function(g){var ek=acik(g.x,1);return'\n'+g.n+' x '+TR['n_'+g.x.u]+(ek?' ('+ek+')':'')+', '+tl(U[g.x.u].f*g.n)}).join('')});
 m+='\n\n*Toplam '+tl(top_(function(x){return!x.s}))+'*';var nt=S.nt.replace(/\s+/g,' ').trim();if(nt)m+='\nMutfağa not: '+nt;
 yolla(m+not_());var no=S.g.length?S.g[S.g.length-1].n+1:1,d=new Date();S.g.push({n:no,t:('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2),y:S.nt});ym.forEach(function(x){x.s=no});S.nt='';ciz();adisYaz();$('#dA').scrollTop=0}

/* --- garson zili ve hesap --- */
function garAc(hs){var F=$('#gF'),z=$('#zil');z.classList.remove('cal');void z.offsetWidth;z.classList.add('cal');
 F.innerHTML=kpH()+'<div class="pn"><h2 id="gA">'+t(hs?'hes':'gar')+'</h2>'+(hs?'':'<h3 id="gL">'+t('laz')+'</h3><div role="group" aria-labelledby="gL">'+rad('gl',[0,1,2,3,4].map(function(i){return[String(i),t('g'+i)]}),[],'checkbox')+'</div>'+msH()+'<div class="al"><button type="button" class="dg" id="gCa">'+t('cag')+'</button></div><div class="hsb">')
 +'<h3 id="hS">'+t('hsN')+'</h3><div role="group" aria-labelledby="hS">'+rad('hb',[['B',t('hB')],['A',t('hA')]],'B')+'</div><h3 id="hO">'+t('hO')+'</h3><div role="group" aria-labelledby="hO">'+rad('ho',[['K',t('hK')],['N',t('hN')]],'K')+'</div>'+(hs?msH():'')+'<div class="al"><button type="button" class="dg'+(hs?'':' ac_')+'" id="gHe">'+t('hes')+'</button></div>'+(hs?'':'</div>')+'</div>';ac($('#dG'));$('#dG').scrollTop=0}
$('#zil').addEventListener('click',function(){garAc(0)});
$('#gF').addEventListener('click',function(e){var F=this,b=e.target.closest('button');if(!b||(b.id!=='gCa'&&b.id!=='gHe')||!msAl(F))return;var m='*Masa '+MS+'*: ';
 if(b.id==='gCa'){var v=$$('[name=gl]:checked',F).map(function(i){return+i.value}),a=v.filter(function(i){return i<3}).map(function(i){return TR['g'+i]}),c=[];if(a.length)c.push((a.length>1?a.slice(0,-1).join(', ')+' ve ':'')+a[a.length-1]+' rica ediyoruz.');if(v.indexOf(3)>=0)c.push((c.length?'Masanın':'masanın')+' silinmesini rica ediyoruz.');if(v.indexOf(4)>=0)c.push((c.length?'Sözlü':'sözlü')+' sipariş vermek istiyoruz.');m+=c.join(' ')||'garson rica ediyoruz.'}
 else{var hb=$('[name=hb]:checked',F).value,ho=$('[name=ho]:checked',F).value;m+='hesabı rica ediyoruz, '+(hb==='B'?'birlikte':'ayrı ayrı')+', '+(ho==='K'?'kartla':'nakit')+'.';if(S.L.length)m+='\nToplam '+tl(top_())}
 yolla(m+not_());kapa($('#dG'))});

/* --- masa kartı: karekod bu masanın adresini taşır --- */
var QRGen=%%KAREKOD%%;
function qAdr(no){var u=/^http/.test(location.protocol)?location.origin+location.pathname.replace(/\.html$/,''):'https://eystudios.com.tr/masa',p=new URLSearchParams();p.set('masa',no);['m','c','w','ig'].forEach(function(k){if(Q.get(k))p.set(k,Q.get(k))});return u+'?'+p}
function qCiz(c,no,px){var q=QRGen.encode(qAdr(no)),n=q.size,s=Math.max(1,Math.floor(px/n)),x=c.getContext('2d');c.width=c.height=n*s;x.fillStyle='#fff';x.fillRect(0,0,n*s,n*s);x.fillStyle='#1e2110';q.modules.forEach(function(r,j){r.forEach(function(v,i){if(v)x.fillRect(i*s,j*s,s,s)})})}
function kartYaz(){var b=$('#no');b.textContent=MS||'?';b.className=MS.length>2?'uz':'';qCiz($('#qk'),MS||'1',120);qCiz($('#qo'),MS||'1',420)}
function qAc(){var no=MS||'1',F=$('#qF');F.innerHTML=kpH().replace('kp"','kp yok_"')+'<div class="pn"><h2 id="qH" class="yok_">'+t('qK')+'</h2><div class="qkr"><b>'+kac(BIZ.ad)+'</b><strong></strong><canvas width="200" height="200" role="img"></canvas><p>'+t('qO')+'</p></div><div class="qns yok_"><span id="qnL">'+t('qN')+'</span><div class="ade" role="group" aria-labelledby="qnL"><button type="button" data-q="-1" aria-label="'+t('baz')+'">−</button><b></b><button type="button" data-q="1" aria-label="'+t('bra')+'">+</button></div></div><div class="al yok_"><button type="button" class="dg ac_" id="qRs">'+t('qR')+'</button><button type="button" class="dg" id="qYz">'+t('qY')+'</button></div></div>';
 function y(){$('strong',F).textContent=f1(t('mas'),no);$('.qns b',F).textContent=no;var c=$('canvas',F);qCiz(c,no,600);c.setAttribute('aria-label',f1(t('mas'),no));$('[data-q="-1"]',F).disabled=!(+no>1)}
 y();F.onclick=function(e){var b=e.target.closest('button');if(!b)return;if(b.hasAttribute('data-q')){no=String(Math.max(1,Math.min(200,(parseInt(no,10)||0)+ +b.getAttribute('data-q'))));y()}
  else if(b.id==='qYz'){D.documentElement.classList.add('yzd');window.print();setTimeout(function(){D.documentElement.classList.remove('yzd')},600)}
  else if(b.id==='qRs'){var c=D.createElement('canvas'),x=c.getContext('2d'),q=$('canvas',F),ff=getComputedStyle(D.body).fontFamily;c.width=1000;c.height=1400;x.fillStyle='#fff';x.fillRect(0,0,1000,1400);x.strokeStyle='#666d33';x.lineWidth=22;x.strokeRect(46,46,908,1308);x.fillStyle='#1e2110';x.textAlign='center';var p=62;do{x.font='800 '+p+'px '+ff;p-=2}while(x.measureText(BIZ.ad).width>800&&p>24);x.fillText(BIZ.ad,500,190);x.font='800 128px '+ff;x.fillText(f1(t('mas'),no),500,350);x.imageSmoothingEnabled=false;x.drawImage(q,170,430,660,660);x.font='600 48px '+ff;x.fillText(t('qO'),500,1235);var a=D.createElement('a');a.download='masa-'+no+'.png';a.href=c.toDataURL('image/png');D.body.appendChild(a);a.click();a.remove()}};ac($('#dQ'));$('#dQ').scrollTop=0}
$('#krt').addEventListener('click',qAc);
D.addEventListener('click',function(e){var b=e.target.closest('[data-ac]');if(!b)return;if(b.getAttribute('data-ac')==='dA')adisAc();else qAc()});

/* --- süzgeç, bölüm başlıkları, alt şerit --- */
$('#fil').addEventListener('change',function(){var v=$$('input:checked',this).map(function(i){return i.value}),g=0;$$('.kr').forEach(function(e){var a=U[e.getAttribute('data-u')].a,s=v.some(function(h){return a.indexOf(h)>=0});e.hidden=s;if(s)g++});$$('.bl').forEach(function(b){var bos=!$('.kr:not([hidden])',b);b.hidden=bos;$('#sek a[href="#'+b.id+'"]').hidden=bos});gizY(g)});
function gizY(g){$('#giz').textContent=g?f1(t('giz'),g):''}
if('IntersectionObserver'in window){new IntersectionObserver(function(e){e.forEach(function(x){gor=x.intersectionRatio>=.45||innerWidth>=1000;cub.hidden=gor;if(!gor)csKay();D.documentElement.classList.toggle('cb',!gor)})},{threshold:[0,.45,.6]}).observe(shn);
 var gz=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting)$$('#sek a').forEach(function(a){if(a.getAttribute('href')==='#'+x.target.id)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})})},{rootMargin:'-90px 0px -68% 0px'});$$('.bl').forEach(function(b){gz.observe(b)})}

/* --- dil uygula --- */
function dilUygula(){D.documentElement.lang=DL;$('#dlk').textContent=DL.toUpperCase();$$('[data-i]').forEach(function(e){if(!e.classList.contains('sp'))e.textContent=t(e.getAttribute('data-i'))});$$('[data-ia]').forEach(function(e){e.getAttribute('data-ia').split(';').forEach(function(p){p=p.split(':');e.setAttribute(p[0],t(p[1]))})});
 D.title=BIZ.ad+' | '+t('h1');$('#dil').value=DL;$('.demo-back').textContent=t('geri');tabYaz();ciz();gizY($$('.kr[hidden]').length);D.documentElement.classList.remove('ey-wait')}
function dilSec(l,kay){function son(){DL=l;if(kay)try{localStorage.setItem('ey-lang',l)}catch(e){}dilUygula()}if(l==='tr'||PD)son();else{window.eyPU=function(){PD=window.eyPD;son()};if(!window.eyPD&&!$('#eypd')){var s=D.createElement('script');s.id='eypd';s.src=window.eyPJ;s.onerror=function(){s.remove();$('#dil').value=DL};D.head.appendChild(s)}else if(window.eyPD)window.eyPU()}}
$('#dil').addEventListener('change',function(){dilSec(this.value,1)});
kartYaz();var hd=DL;if(DL!=='tr'&&!PD){DL='tr';dilUygula();dilSec(hd)}else dilUygula();
