/* --- dil: Türkçe sayfanın içinde, öbür altı dil media/dil/ornek/optik.js dosyasında --- */
var TR=%%TR%%,PD=window.eyPD||null,DL=window.eyD||'tr',TRAD={en:'İngilizce',de:'Almanca',nl:'Felemenkçe',fr:'Fransızca',it:'İtalyanca',es:'İspanyolca'},AZ=matchMedia('(prefers-reduced-motion:reduce)').matches;
function t(k){var o=DL!=='tr'&&PD&&PD[DL];return(o&&o[k])||TR[k]||k}
function kck(s){return DL==='de'?s:s.toLocaleLowerCase(DL)}
function f1(s,a){return s.replace('{0}',a)}
function bin(n){return String(Math.round(n)).replace(/\B(?=(\d{3})+$)/g,DL==='en'?',':DL==='fr'?'\u202f':'.')}
function onda(v,n){var s=Math.abs(v).toFixed(n);return DL==='en'?s:s.replace('.',',')}
function isr(v){return(v<0?'−':v>0?'+':'')+onda(v,2)}
/* mesajlar işletmeye her zaman Türkçe gider */
function isT(v){return(v<0?'-':v>0?'+':'')+Math.abs(v).toFixed(2).replace('.',',')}
function not_(){return DL==='tr'?'':'\n(Müşteri dili: '+TRAD[DL]+')'}
var ADR=Q.has('c')?temiz(Q.get('c'),90):'Hükümet Blv. No: 22, Efeler / Aydın';
$$('[data-adr]').forEach(function(e){if(ADR)e.textContent=ADR;else e.remove()});$('[data-adk]').textContent=ADR.split(',').pop().trim();

/* --- çerçeveler: fiyat, ölçü, renkler, cam genişliğinin yarısı ve çerçeve kalınlığı (mm) --- */
var M={derya:{ad:'Derya',f:1450,o:'52-18-145',r:['siyah','havana','buz'],w:26,k:4.6},ada:{ad:'Ada',f:1650,o:'48-21-142',r:['altin','gumus','mat'],w:24,k:1.7},selin:{ad:'Selin',f:1900,o:'52-18-142',r:['bordo','pudra','siyah'],w:26.2,k:4.6},defne:{ad:'Defne',f:2100,o:'47-22-145',r:['bal','yesil','havana'],w:23.6,k:4.6},kaptan:{ad:'Kaptan',f:2250,o:'54-15-140',r:['altin','gumus','mat'],w:27.2,k:1.7}},
ML=['derya','ada','selin','defne','kaptan'],CAM=%%CAM%%,
RK={siyah:'#141416',havana:'radial-gradient(circle at 30% 35%,#2a1208 0 18%,transparent 34%),radial-gradient(circle at 72% 66%,#2a1208 0 20%,transparent 38%),#b8651f',buz:'#a3c5da',altin:'linear-gradient(135deg,#f6dfa8,#b78a3f)',gumus:'linear-gradient(135deg,#f3f5f7,#9aa1a9)',mat:'#33343a',bordo:'#8c1328',pudra:'#d9a99c',bal:'#c98f22',yesil:'#1c5a3e'},
S={m:'selin',r:{},d:-2.25,tur:0,ix:0,el:0,ek:[0,0,0],yuz:0};
ML.forEach(function(m){S.r[m]=M[m].r[0]});
function gor(tip,m,k){return'media/optik/g/'+tip+'_'+m+'_'+(k||S.r[m])+'.webp'}
function ucS(m){return gor('uc',m).replace('.webp','-s.webp')+' 560w,'+gor('uc',m)+' 1200w'}
function secHtml(ad){return ML.map(function(m){return'<label title="'+M[m].ad+'"><input type="radio" name="'+ad+'" value="'+m+'"'+(m===S.m?' checked':'')+'><img src="'+gor('kc',m)+'" width="240" height="103" alt="'+M[m].ad+'"></label>'}).join('')}
function renkHtml(m,ad){return M[m].r.map(function(r){return'<label title="'+t('r_'+r)+'"><input type="radio" name="'+ad+'" data-m="'+m+'" value="'+r+'"'+(S.r[m]===r?' checked':'')+'><i style="background:'+RK[r]+'"></i><span class="sr">'+t('r_'+r)+'</span></label>'}).join('')}

/* --- göz tablosu: harfler numaraya göre bulanıklaşır, gözlüğün arkasındaki kopyaları nettir --- */
var lv=$('#levha'),gz=$('#gz'),bul=$('#bul'),MR=[$('#m0'),$('#m1')],NT=[$('#n0'),$('#n1')],B={W:0,g:0,h:0,s:[]},P={x:0,y:0,a:0},H={x:0,y:0},dg=0,son=0,kul=0,parmak=0;
function satirlar(){var a=ADR.split(/\s*,\s*/),b=a.shift()||'';if(b.length>30)b=b.slice(0,30).replace(/\s\S*$/,'');
 var h=[t('s1'),t('s2'),t('s3'),BIZ.ad.toLocaleUpperCase('tr'),b.toLocaleUpperCase('tr'),a.join(' ').toLocaleUpperCase('tr').slice(0,34)].filter(Boolean).map(function(s,i){var n=0,c=s.split('').map(function(x){if(x===' '){n+=.5;return'<i></i>'}n+=/[İI1.,:'’]/.test(x)?.55:1;return'<b>'+(x==='&'?'&amp;':x)+'</b>'}).join('');return'<p class="s'+(i+1)+'" style="--n:'+n.toFixed(2)+'">'+c+'</p>'}).join('');
 bul.innerHTML=h;NT.forEach(function(e){e.innerHTML=h})}
function olc(){B.W=lv.clientWidth;B.g=B.W*.86;B.k=lv.getBoundingClientRect().left;B.h=B.g*620/1440;gz.style.width=B.g+'px';gz.style.height=B.h+'px';B.s=$$('p',bul).map(function(p){return p.offsetTop+p.offsetHeight/2})}
function bosta(){var b=$$('p:first-child b',bul),o=function(e){return e.offsetLeft+e.offsetWidth/2};H.x=sinir((o(b[0])+o(b[1]))/2);H.y=B.s[0]+B.h*.045}
function sinir(x){var a=B.g*.465-B.k+10;return Math.max(a,Math.min(B.W-a,x))}
function ciz(){var c=Math.cos(P.a),s=Math.sin(P.a),z=1/(1-S.d*.03),k=CAM[S.m].c[0]/100,i,lx,ly=B.h/2,X=B.g/2;
 gz.style.transform='translate3d('+(P.x-X).toFixed(2)+'px,'+(P.y-ly).toFixed(2)+'px,0) rotate('+P.a.toFixed(4)+'rad)';
 for(i=0;i<2;i++){lx=B.g*(i?k:1-k);NT[i].style.transform='matrix('+(z*c)+','+(-z*s)+','+(z*s)+','+(z*c)+','+(lx+z*(X-lx)-z*(c*P.x+s*P.y))+','+(ly-z*(-s*P.x+c*P.y))+')'}}
function adim(z){var d=Math.min(50,z-son||16),k=1-Math.exp(-d/95),a;son=z;var ex=H.x-P.x,ey=H.y-P.y;P.x+=ex*k;P.y+=ey*k;a=Math.max(-.13,Math.min(.13,ex*.0011));P.a+=(a-P.a)*(1-Math.exp(-d/120));
 if(Math.abs(ex)+Math.abs(ey)<.3&&Math.abs(P.a)<.002){P.x=H.x;P.y=H.y;P.a=0;ciz();dg=0;return}ciz();dg=requestAnimationFrame(adim)}
function git(){if(AZ){P.x=H.x;P.y=H.y;P.a=0;ciz();return}if(!dg){son=performance.now();dg=requestAnimationFrame(adim)}}
function hedef(e,otur){var r=lv.getBoundingClientRect(),y=e.clientY-r.top;if(otur)y=B.s.reduce(function(a,b){return Math.abs(b-y)<Math.abs(a-y)?b:a});H.x=sinir(e.clientX-r.left);H.y=Math.max(0,Math.min(r.height,y));kul=1;git()}
lv.addEventListener('pointermove',function(e){if(e.pointerType==='mouse'||parmak)hedef(e)});
lv.addEventListener('pointerdown',function(e){if(e.pointerType!=='mouse')parmak=1});
['pointerup','pointercancel'].forEach(function(n){lv.addEventListener(n,function(){parmak=0})});
lv.addEventListener('click',function(e){if(e.pointerType!=='mouse')hedef(e,1)});
/* dokunmatik ekranda gözlük satırları bir kez kendi gezer */
function gezdir(){if(AZ||!matchMedia('(hover:none)').matches)return;var i=0;(function f(){if(kul||scrollY>lv.offsetHeight*.7||D.hidden)return;i++;if(i>3){bosta();git();return}H.y=B.s[Math.min(i,B.s.length-1)];H.x=i===2?B.W*.56:B.W*.44;git();setTimeout(f,1500)})()}

/* --- numara: iki kaydırıcı aynı değeri taşır --- */
function numara(v,ilk){S.d=v;bul.style.filter=v?'blur('+(Math.abs(v)*B.W*.0062).toFixed(2)+'px)':'';
 $$('.nO').forEach(function(e){e.textContent=v?isr(v):onda(0,2)});$$('.dcm').forEach(function(e){e.className='dcm '+(v<0?'e':v>0?'a':'s')});$$('.nP').forEach(function(e){e.textContent=t(v<0?'nE':v>0?'nA':'n0')});
 $$('.nS').forEach(function(e){e.value=v*4;e.style.setProperty('--o',((v+8)/12*100)+'%');e.setAttribute('aria-valuetext',v?isr(v):'0')});
 if(!S.el){var a=Math.abs(v);S.ix=a>=6?3:a>=4?2:a>=2.5?1:0}if(!ilk){ciz();camYaz()}}
$$('.nS').forEach(function(e){e.addEventListener('input',function(){kul=1;numara(e.value/4)})});

/* --- çerçeve ve renk seçimi her yerde birlikte değişir --- */
var gI=$('#gzI'),crc=$('#crc');
function kes(){var p=CAM[S.m].p,y=function(q,f){return'polygon('+q.map(function(a){return(f?100-a[0]:a[0]).toFixed(2)+'% '+a[1]+'%'}).join(',')+')'};MR[1].style.clipPath=y(p);MR[0].style.clipPath=y(p,1);$('#glg').style.backgroundImage='url(media/optik/g/gl_'+S.m+'.webp)'}
function cerceve(m,r){var y=gor('on',m,r);S.m=m;if(r)S.r[m]=r;
 $$('.sec input').forEach(function(e){e.checked=e.value===m;e.nextSibling.src=gor('kc',e.value)});
 var i=new Image();i.onload=function(){if(S.m!==m||gor('on',m)!==y)return;gI.src=crc.src=y;kes();ciz()};i.src=y;
 var a=$('#u_'+m);if(a){a.srcset=ucS(m);a.src=gor('uc',m);$$('input[name="r_'+m+'"]').forEach(function(e){e.checked=e.value===S.r[m]});$('#ra_'+m).textContent=t('r_'+S.r[m])}
 secili();camYaz()}
function secili(){var m=S.m;$('#scA').textContent=M[m].ad;$('#scR').textContent=t('r_'+S.r[m])+', '+bin(M[m].f)+' TL';$('#scK').innerHTML=renkHtml(m,'r2');$('#scK').setAttribute('aria-label',f1(t('renk'),M[m].ad));crc.alt=M[m].ad}
$$('.sec').forEach(function(e){e.addEventListener('change',function(x){cerceve(x.target.value)})});
D.addEventListener('change',function(e){var m=e.target.getAttribute&&e.target.getAttribute('data-m');if(!m)return;var o=e.target.name==='r2',v=e.target.value;cerceve(m,v);if(o){var y=$('#scK input[value="'+v+'"]');if(y)y.focus()}});

/* --- raf --- */
function rafYaz(){$('#rfl').innerHTML=ML.map(function(m,i){var a=M[m];return'<article class="u"><button type="button" class="sh" data-dene="'+m+'" aria-label="'+a.ad+': '+t('dene')+'"><img id="u_'+m+'" src="'+gor('uc',m)+'" srcset="'+ucS(m)+'" sizes="'+(i?'(min-width:760px) 33vw,50vw':'(min-width:1280px) 640px,(min-width:760px) 50vw,100vw')+'" width="1200" height="630" alt="" loading="lazy" decoding="async"></button><div class="et"><h3>'+a.ad+'</h3><p class="fy">'+bin(a.f)+' TL</p><p class="tp">'+t(m+'_t')+'</p><p class="ol">'+a.o+'</p><div class="rk" role="radiogroup" aria-label="'+f1(t('renk'),a.ad)+'">'+renkHtml(m,'r_'+m)+'</div><p class="ra" id="ra_'+m+'">'+t('r_'+S.r[m])+'</p><button type="button" class="ln" data-dene="'+m+'">'+t('dene')+'</button></div></article>'}).join('')}
$('#rfl').addEventListener('click',function(e){var b=e.target.closest('[data-dene]');if(!b)return;cerceve(b.getAttribute('data-dene'));$('#deneyin').scrollIntoView({behavior:AZ?'auto':'smooth'})});

/* --- yüzünüzde deneyin: göz bebekleri hep aynı iki noktaya gelir, çerçeve gerçek ölçüsüyle oraya oturur --- */
var YO={x1:.36,x2:.64,y:.44},dny=$('#deneyin'),ay=$('#ayna'),vd=$('#vd'),cv=$('#cv'),Y={mod:'yuz',pd:63,src:null,p:[],T:null,akis:null},HL=[$('#hl0'),$('#hl1')],ONR=['derya','derya','ada','defne'],
YP=['M43 106c0 45 13 80 41 105 13 11 44 11 57 0 28-25 41-60 41-105 0-34-28-62-69.500-62S43 72 43 106z','M39 110c0 50 20 87 52 98 14 5 29 5 43 0 32-11 52-48 52-98 0-40-31-66-73.500-66S39 70 39 110z','M43 100l2 60c2 22 14 39 34 53 12 8 55 8 67 0 20-14 32-31 34-53l2-60c0-32-26-56-69.500-56S43 68 43 100z','M37 100c1 40 18 72 44 102 12 14 22 22 31.500 22S132 216 144 202c26-30 43-62 44-102 0-38-31-60-75.500-60S37 62 37 100z'];
function goster(o){for(var k in o)$('#'+k).hidden=!o[k]}
function modYaz(m){Y.mod=m;dny.setAttribute('data-mod',m);var y=m==='yuz',k=m==='kam',i=m==='isr',f=m==='foto';
 goster({yuzS:y,vd:k,cv:i||f,bKam:y,bFot:y||f,bCek:k,bKay:f,bYen:f,bKap:!y,ysk:y,pdk:k||f,crc:!i,ync:k||i,hl0:k,hl1:k});
 if(k){$('#ync').textContent=t('g1');halka(0,YO.x1,YO.y);halka(1,YO.x2,YO.y)}if(i)$('#ync').textContent=t(Y.p.length?'g3':'g2');boy()}
function halka(i,x,y){HL[i].hidden=false;HL[i].style.left=x*100+'%';HL[i].style.top=y*100+'%'}
function boy(){var o=Y.mod==='yuz'?63:Y.pd,w=(YO.x2-YO.x1)/o*150;crc.style.width=w*100+'%';crc.style.top='calc('+YO.y*100+'% + '+(3/150*w*ay.clientWidth).toFixed(1)+'px)';$('#pdO').textContent=Y.pd+' mm'}
$('#pdS').addEventListener('input',function(){Y.pd=+this.value;boy()});
function yuzYaz(){$('#ysl').innerHTML=YP.map(function(d,i){return'<label><input type="radio" name="yz" value="'+i+'"'+(i===S.yuz?' checked':'')+'><span><svg viewBox="28 34 169 196" aria-hidden="true"><path d="'+d+'"/></svg>'+t('y'+i)+'</span></label>'}).join('');yuzGor()}
function yuzGor(){$$('.yz').forEach(function(g,i){g.style.display=i===S.yuz?'':'none'});$('#ysP').textContent=t('o'+S.yuz)}
$('#ysl').addEventListener('change',function(e){S.yuz=+e.target.value;yuzGor();cerceve(ONR[S.yuz])});
function uyar(k){$('#uy').textContent=k?t(k):''}
function kapat(){if(Y.akis){Y.akis.getTracks().forEach(function(x){x.stop()});Y.akis=null;vd.srcObject=null}}
$('#bKam').addEventListener('click',function(){uyar();var n=navigator.mediaDevices;if(!n||!n.getUserMedia){uyar('izn');return}
 n.getUserMedia({video:{facingMode:'user',width:{ideal:1280},height:{ideal:960}},audio:false}).then(function(s){Y.akis=s;vd.srcObject=s;vd.play();modYaz('kam');ay.scrollIntoView({block:'nearest',behavior:AZ?'auto':'smooth'})},function(){uyar('izn')})});
$('#bKap').addEventListener('click',function(){kapat();Y.src=null;Y.p=[];modYaz('yuz');$('#bKam').focus()});
$('#bFot').addEventListener('click',function(){uyar();$('#dosya').click()});
$('#bCek').addEventListener('click',function(){if(!vd.videoWidth)return;var q=Math.min(2,devicePixelRatio||1),c=D.createElement('canvas'),x=c.getContext('2d'),k,w,h;c.width=ay.clientWidth*q;c.height=ay.clientHeight*q;k=Math.max(c.width/vd.videoWidth,c.height/vd.videoHeight);w=vd.videoWidth*k;h=vd.videoHeight*k;x.translate(c.width,0);x.scale(-1,1);x.drawImage(vd,(c.width-w)/2,(c.height-h)/2,w,h);
 kapat();Y.src=c;Y.p=[];Y.T={k:1/q,a:0,x:0,y:0};modYaz('foto');tuval()});
$('#dosya').addEventListener('change',function(){var f=this.files[0],u,i=new Image();this.value='';if(!f)return;u=URL.createObjectURL(f);
 i.onload=function(){var k=Math.min(1,1800/Math.max(i.naturalWidth,i.naturalHeight)),c=D.createElement('canvas');c.width=Math.round(i.naturalWidth*k);c.height=Math.round(i.naturalHeight*k);c.getContext('2d').drawImage(i,0,0,c.width,c.height);URL.revokeObjectURL(u);kapat();Y.src=c;isaretle();ay.scrollIntoView({block:'nearest',behavior:AZ?'auto':'smooth'})};
 i.onerror=function(){URL.revokeObjectURL(u);uyar('fhy')};i.src=u});
function isaretle(){var w=ay.clientWidth,h=ay.clientHeight,c=Y.src,k=Math.min(w/c.width,h/c.height);Y.p=[];Y.T={k:k,a:0,x:(w-c.width*k)/2,y:(h-c.height*k)/2};modYaz('isr');tuval()}
$('#bYen').addEventListener('click',isaretle);
function tuval(){var q=Math.min(2,devicePixelRatio||1),w=Y.w=ay.clientWidth,h=ay.clientHeight,x=cv.getContext('2d'),T=Y.T,c=Math.cos(T.a)*T.k*q,s=Math.sin(T.a)*T.k*q;if(cv.width!==Math.round(w*q)||cv.height!==Math.round(h*q)){cv.width=Math.round(w*q);cv.height=Math.round(h*q)}x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cv.width,cv.height);x.setTransform(c,s,-s,c,T.x*q,T.y*q);x.drawImage(Y.src,0,0)}
ay.addEventListener('click',function(e){if(Y.mod!=='isr')return;var r=ay.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,T=Y.T;halka(Y.p.length,x/r.width,y/r.height);Y.p.push([(x-T.x)/T.k,(y-T.y)/T.k]);
 if(Y.p.length<2){$('#ync').textContent=t('g3');return}
 var a=Y.p[0],b=Y.p[1],z;if(a[0]>b[0]){z=a;a=b;b=z}var dx=b[0]-a[0],dy=b[1]-a[1],u=Math.sqrt(dx*dx+dy*dy);if(u*T.k<8){Y.p=[];HL[0].hidden=HL[1].hidden=true;$('#ync').textContent=t('g2');return}
 var k1=(YO.x2-YO.x1)*r.width/u,a1=-Math.atan2(dy,dx),mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,X0=T.x+mx*T.k,Y0=T.y+my*T.k,X1=(YO.x1+YO.x2)/2*r.width,Y1=YO.y*r.height,k0=T.k,t0=performance.now();HL[0].hidden=HL[1].hidden=true;
 (function f(n){var q=AZ?1:Math.max(0,Math.min(1,(n-t0)/650));q=1-Math.pow(1-q,3);var k=k0*Math.pow(k1/k0,q),g=a1*q,c=Math.cos(g)*k,s=Math.sin(g)*k;Y.T={k:k,a:g,x:X0+(X1-X0)*q-(c*mx-s*my),y:Y0+(Y1-Y0)*q-(s*mx+c*my)};tuval();if(q<1)requestAnimationFrame(f);else modYaz('foto')})(t0)});
$('#bKay').addEventListener('click',function(){var w=ay.clientWidth,h=ay.clientHeight,k=1080/w,c=D.createElement('canvas'),x=c.getContext('2d'),gw=crc.offsetWidth*k,gh=gw*620/1440,cx=w/2*k;c.width=1080;c.height=Math.round(h*k);x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(cv,0,0,c.width,c.height);x.shadowColor='rgba(0,0,0,.35)';x.shadowBlur=8;x.shadowOffsetY=6;x.drawImage(crc,cx-gw/2,(YO.y*h+3/150*crc.offsetWidth)*k-gh/2,gw,gh);x.shadowColor='transparent';
 x.fillStyle='#2fd07c';x.fillRect(0,c.height-84,c.width,84);x.fillStyle='#000';x.font='700 38px "Atkinson Hyperlegible Next",sans-serif';x.textBaseline='middle';x.fillText(M[S.m].ad+', '+kck(t('r_'+S.r[S.m])),32,c.height-41);x.textAlign='right';x.fillText(BIZ.ad,1048,c.height-41,620);
 c.toBlob(function(b){var ad=M[S.m].ad.toLowerCase()+'.jpg',f;try{f=new File([b],ad,{type:'image/jpeg'})}catch(e){}if(f&&matchMedia('(hover:none)').matches&&navigator.canShare&&navigator.canShare({files:[f]})){navigator.share({files:[f]}).catch(function(){});return}var u=URL.createObjectURL(b),a=D.createElement('a');a.href=u;a.download=ad;D.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},4000)},'image/jpeg',.9)});
$('#sor').addEventListener('click',function(){yolla('Merhaba '+BIZ.ad+', '+M[S.m].ad+' çerçevesini sormak istiyorum.\nRenk: '+TR['r_'+S.r[S.m]].toLocaleLowerCase('tr')+'\nÖlçü: '+M[S.m].o+'\nFiyat: '+tl(M[S.m].f)+' (sitede yazan)\nMağazada deneyebilir miyim?'+not_())});
/* sayfadan ya da bölümden çıkınca kamera kapanır */
D.addEventListener('visibilitychange',function(){if(D.hidden&&Y.mod==='kam'){kapat();modYaz('yuz')}});
if('IntersectionObserver'in window)new IntersectionObserver(function(e){if(!e[0].isIntersecting&&Y.mod==='kam'){kapat();modYaz('yuz')}}).observe(dny);

/* --- cam kalınlığı ve fiyat --- */
var CF=[[900,1600,2600,4200],[800,1400,2400,3900],[4500,6500,8500,11000]],KN=[1.5,1.6,1.67,1.74],EF=[600,1400,1200];
function kalin(i){var r=M[S.m].w,p=S.d,g=r*r*Math.abs(p)/(2000*(KN[i]-1));return p<0?{o:1.8,k:1.8+g}:p>0?{o:1+g,k:1}:{o:1.8,k:1.8}}
function kesit(i){var r=M[S.m].w,q=kalin(i),cr=M[S.m].k,on=S.d>0?2.6:1.1,u=[],a=[],j,x,z;for(j=0;j<=24;j++){x=-1+j/12;z=on*x*x;u.push((30+x*r).toFixed(2)+' '+(1+z).toFixed(2));a.unshift((30+x*r).toFixed(2)+' '+(1+z+q.o+(q.k-q.o)*x*x).toFixed(2))}
 var y=(1+on-.5).toFixed(2),h=Math.max(cr,1.7).toFixed(2);return'<svg viewBox="0 0 60 13" aria-hidden="true"><path class="cg" d="M'+u.join('L')+'L'+a.join('L')+'z"/><path class="cr" d="M'+(30-r-2.6)+' '+y+'h3.200v'+h+'h-3.200zM'+(30+r-.6)+' '+y+'h3.200v'+h+'h-3.200z"/></svg>'}
function camYaz(){var h='',i,q,a=Math.abs(S.d),o=a>=6?3:a>=4?2:a>=2.5?1:0,od=D.activeElement&&D.activeElement.name==='ix';
 for(i=0;i<4;i++){q=kalin(i);h+='<label class="kl"><input type="radio" name="ix" value="'+i+'"'+(i===S.ix?' checked':'')+'><span><b>'+t('i'+i)+' <small>'+onda(KN[i],2)+'</small>'+(i===o?'<em>'+t('onr')+'</em>':'')+'</b><strong>'+bin(CF[S.tur][i])+' TL</strong>'+kesit(i)+'<small class="mm">'+f1(t(S.d>0?'ot':'kn'),onda(S.d>0?q.o:q.k,1))+'</small></span></label>'}
 $('#ksl').innerHTML=h;if(od){i=$('#ksl input:checked');if(i)i.focus()}
 q=kalin(S.ix);var ta=q.k-M[S.m].k+.5;$('#tas').textContent=ta>.25?f1(t('ts'),onda(ta,1)):t('tsY');
 var H_=[[M[S.m].ad+', '+kck(t('r_'+S.r[S.m])),M[S.m].f],[t('tcm')+(DL==='fr'?'\u00a0: ':': ')+kck(t('c'+S.tur))+', '+onda(KN[S.ix],2),CF[S.tur][S.ix]]],s=0;S.ek.forEach(function(v,j){if(v)H_.push([t('e'+j),EF[j]])});
 $('#hsp').innerHTML=H_.map(function(x){s+=x[1];return'<div><dt>'+x[0]+'</dt><dd>'+bin(x[1])+' TL</dd></div>'}).join('')+'<div class="tp_"><dt>'+t('top')+'</dt><dd>'+bin(s)+' TL</dd></div>';S.top=s}
$('#ksl').addEventListener('change',function(e){S.ix=+e.target.value;S.el=1;camYaz()});
function turYaz(){$('#tur').innerHTML=[0,1,2].map(function(i){return'<label><input type="radio" name="tr" value="'+i+'"'+(i===S.tur?' checked':'')+'><span><b>'+t('c'+i)+'</b>'+t('c'+i+'d')+'</span></label>'}).join('');$('#ek').innerHTML=[0,1,2].map(function(i){return'<label><input type="checkbox" value="'+i+'"'+(S.ek[i]?' checked':'')+'><span>'+t('e'+i)+' <small>+'+bin(EF[i])+' TL</small></span></label>'}).join('')}
$('#tur').addEventListener('change',function(e){S.tur=+e.target.value;camYaz()});
$('#ek').addEventListener('change',function(e){S.ek[+e.target.value]=e.target.checked?1:0;camYaz()});
$('#hspB').addEventListener('click',function(){var e=S.ek.map(function(v,i){return v?TR['e'+i].toLocaleLowerCase('tr')+' ('+tl(EF[i])+')':''}).filter(Boolean);
 yolla('Merhaba '+BIZ.ad+', sitenizde hesapladığım gözlüğü sormak istiyorum.\nÇerçeve: '+M[S.m].ad+', '+TR['r_'+S.r[S.m]].toLocaleLowerCase('tr')+' ('+tl(M[S.m].f)+')\nNumara: '+(S.d?isT(S.d):'0')+'\nCam: '+TR['c'+S.tur].toLocaleLowerCase('tr')+', '+TR['i'+S.ix].toLocaleLowerCase('tr')+' '+String(KN[S.ix].toFixed(2)).replace('.',',')+' ('+tl(CF[S.tur][S.ix])+')'+(e.length?'\nEk: '+e.join(', '):'')+'\nToplam: '+tl(S.top)+' (sitedeki örnek hesap)'+not_())});

/* --- reçete --- */
function secenek(a,b,art){var h='<option value="">–</option>',v,L=[];for(v=a;v<=b+.001;v+=.25)L.push(v);if(!art)L.sort(function(x,y){return Math.abs(x)-Math.abs(y)||x-y});return h+L.map(function(v){return'<option value="'+v+'">'+(v?isr(v):onda(0,2))+'</option>'}).join('')}
function tabloYaz(){var e={};$$('#tbl [id]').forEach(function(x){e[x.id]=x.value});var K=[['SPH',secenek(-12,8)],['CYL',secenek(-6,6)],['AX'],['ADD',secenek(.75,3.5,1)]];
 $('#tbl').innerHTML='<span></span>'+K.map(function(k){return'<b aria-hidden="true">'+k[0]+'</b>'}).join('')+['sag','sol'].map(function(g,i){return'<span>'+t(g)+'</span>'+K.map(function(k,j){var a='id="r'+i+j+'" aria-label="'+t(g)+' '+k[0]+'"';return k[1]?'<select '+a+'>'+k[1]+'</select>':'<input '+a+' type="text" inputmode="numeric" maxlength="3" placeholder="–" autocomplete="off">'}).join('')}).join('');
 for(var x in e)if($('#'+x))$('#'+x).value=e[x];eksen()}
function eksen(){[0,1].forEach(function(i){var s=$('#a'+i),a=$('#r'+i+2).value,v=a===''?null:Math.max(0,Math.min(180,+a||0));if(!s.firstChild){var h='<path d="M10 60a50 50 0 0 1 100 0z"/>',g,c,z,r;for(g=0;g<=180;g+=10){c=Math.cos(g*Math.PI/180);z=Math.sin(g*Math.PI/180);r=g%30?46:43;h+='<path d="M'+(60+50*c).toFixed(1)+' '+(60-50*z).toFixed(1)+'L'+(60+r*c).toFixed(1)+' '+(60-r*z).toFixed(1)+'"/>'}s.innerHTML=h+'<g><path class="ek_" d="M60 60h48"/><circle cx="60" cy="60" r="3.500"/></g><text x="112" y="69">0</text><text x="60" y="7">90</text><text x="4" y="69">180</text>'}
 var l=$('g',s);l.style.transform='rotate('+(-(v===null?0:v))+'deg)';s.classList.toggle('bos_',v===null)})}
$('#tbl').addEventListener('input',function(e){$('#hata').textContent='';if(/2$/.test(e.target.id)){var v=e.target.value.replace(/\D/g,'');if(+v>180)v='180';if(v!==e.target.value)e.target.value=v;eksen()}});
$('#rf').addEventListener('submit',function(e){e.preventDefault();var L=[],ad=temiz($('#isim').value,40);['Sağ göz','Sol göz'].forEach(function(g,i){var v=[0,1,2,3].map(function(j){return $('#r'+i+j).value});if(v[0]==='')return;L.push(g+': SPH '+(+v[0]?isT(+v[0]):'0')+(v[1]!==''&&+v[1]?', CYL '+isT(+v[1]):'')+(v[2]!==''?', AX '+v[2]:'')+(v[3]!==''?', ADD '+isT(+v[3]):''))});
 if(!L.length){$('#hata').textContent=t('hata');$('#r00').focus();return}
 yolla('Merhaba '+BIZ.ad+', reçetem için cam seçeneği ve fiyat almak istiyorum.\n'+L.join('\n')+'\nBeğendiğim çerçeve: '+M[S.m].ad+', '+TR['r_'+S.r[S.m]].toLocaleLowerCase('tr')+(ad?'\nAd: '+ad:'')+not_())});

/* --- mağaza saatleri: Türkiye saatine göre açık mı --- */
var SA=[null,['09.30','19.30'],['09.30','19.30'],['09.30','19.30'],['09.30','19.30'],['09.30','19.30'],['10.00','18.00']];
function sa(s){return DL==='tr'?s:s.replace('.',':')}
function saatYaz(){var d=new Date();try{d=new Date(d.toLocaleString('en-US',{timeZone:'Europe/Istanbul'}))}catch(e){}var g=d.getDay(),n=d.getHours()*60+d.getMinutes(),b=SA[g],dk=function(s){return+s.slice(0,2)*60+ +s.slice(3)},a=b&&n>=dk(b[0])&&n<dk(b[1]);
 $('#st').innerHTML=[['gHI',SA[1],g>0&&g<6],['gC',SA[6],g===6],['gP',null,g===0]].map(function(x){return'<div'+(x[2]?' class="bg"':'')+'><dt>'+t(x[0])+'</dt><dd>'+(x[1]?sa(x[1][0])+' – '+sa(x[1][1]):t('kpl'))+'</dd></div>'}).join('');$('#ac').textContent=a?f1(t('acA'),sa(b[1])):t('acK')}

/* --- dil uygula --- */
function dilUygula(){D.documentElement.lang=DL;$('#dlk').textContent=DL.toUpperCase();$$('[data-i]').forEach(function(e){e.textContent=t(e.getAttribute('data-i'))});$$('[data-ia]').forEach(function(e){e.getAttribute('data-ia').split(';').forEach(function(p){p=p.split(':');e.setAttribute(p[0],t(p[1]))})});
 D.title=BIZ.ad+' | '+t('h1');$('#dil').value=DL;$('.demo-back').textContent=t('geri');
 satirlar();$$('.sec').forEach(function(e){e.innerHTML=secHtml(e.id)});rafYaz();yuzYaz();secili();turYaz();tabloYaz();saatYaz();modYaz(Y.mod);olc();numara(S.d,1);camYaz();if(!kul){bosta();if(basla){P.x=H.x;P.y=H.y}}ciz();
 D.documentElement.classList.remove('ey-wait')}
function dilSec(l,kay){function son(){DL=l;if(kay)try{localStorage.setItem('ey-lang',l)}catch(e){}dilUygula()}if(l==='tr'||PD)son();else{window.eyPU=function(){PD=window.eyPD;son()};if(!window.eyPD&&!$('#eypd')){var s=D.createElement('script');s.id='eypd';s.src=window.eyPJ;s.onerror=function(){s.remove();$('#dil').value=DL};D.head.appendChild(s)}else if(window.eyPD)window.eyPU()}}
$('#dil').addEventListener('change',function(){dilSec(this.value,1)});
$('#map').href='https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(BIZ.ad+' '+ADR);
$('#wp').href=wa('Merhaba '+BIZ.ad+', bilgi almak istiyorum.');$('#ftg').href=wa('Merhaba '+BIZ.ad+', gözlük reçetemin fotoğrafını gönderiyorum. Cam seçeneklerini ve fiyatı yazar mısınız?');
var basla=0,hd=DL;kes();if(DL!=='tr'&&!PD){DL='tr';dilUygula();dilSec(hd)}else dilUygula();
/* açılış: gözlük yukarıdan gelir, ilk satırın üstüne oturur */
if(AZ){bosta();P.x=H.x;P.y=H.y;ciz()}else{P.x=B.W*.98;P.y=-B.h*.9;P.a=.5;ciz();setTimeout(function(){bosta();git()},250)}basla=1;gz.classList.add('var_');setTimeout(gezdir,3200);
var gW=innerWidth;addEventListener('resize',function(){olc();if(innerWidth!==gW){gW=innerWidth;bosta()}P.x=H.x=sinir(H.x);P.y=H.y;numara(S.d);boy();var r=ay.clientWidth/(Y.w||1);if(Y.src&&Y.T&&Math.abs(r-1)>.002){Y.T.k*=r;Y.T.x*=r;Y.T.y*=r;tuval()}});
if(BIZ.ad.length>22)$('.ad b').style.fontSize='1rem';
