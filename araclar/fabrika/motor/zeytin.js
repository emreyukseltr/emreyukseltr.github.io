/* Zeytin (WebGL2): aynı sahnenin iki çekimi (kara zeytin + yeşil yağ, ak zeytin + altın yağ) doğrusal ışıkta birleşir; zeytinin rengi her tane için ayrı, güneşe bakan yandan başlayarak olgunlaşır.
 zeytinKur({tuval,ek:'d'|'m',yol,butce,dur,duzen(W,H)->{x,y,w,h},hazir,olmadi}) -> {gun(t 0..1,hemen),dokun(x,y),kur(t),hal(),ciz()}   t: hasat günü (0 erken, 1 geç) */
function zeytinKur(o){
var cv=o.tuval,gl=cv.getContext('webgl2',{alpha:false,antialias:false,preserveDrawingBuffer:!!window.EYTAM});if(!gl){o.olmadi&&o.olmadi();return null}
var F=`#version 300 es
precision highp float;uniform vec2 C;uniform vec4 P;uniform vec4 N[4];uniform float G,T;uniform sampler2D A,B,D,E;in vec2 p;out vec4 O;
float hs(vec3 q){q=fract(q*vec3(.1031,.1030,.0973));q+=dot(q,q.yxz+33.33);return fract((q.x+q.y)*q.z);}
float gu(vec3 q){vec3 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);vec2 e=vec2(0,1);return mix(mix(mix(hs(i),hs(i+e.yxx),f.x),mix(hs(i+e.xyx),hs(i+e.yyx),f.x),f.y),mix(mix(hs(i+e.xxy),hs(i+e.yxy),f.x),mix(hs(i+e.xyy),hs(i+e.yyy),f.x),f.y),f.z);}
float fb(vec3 q){return gu(q)*.52+gu(q*2.1+7.)*.27+gu(q*4.3+3.)*.14+gu(q*8.7)*.07;}
vec3 dg(vec3 a){return pow(a,vec3(2.2));}
void main(){vec2 s=p*C,u=(s-P.xy)/P.zw;vec4 e=texture(E,u);
/* yağın yüzeyi: ağır, koyu halkalar */
vec2 dl=vec2(0.);float pr=0.;if(e.g>.02){dl+=vec2(sin(u.y*31.+T*.5),cos(u.x*27.-T*.43))*.0007;for(int i=0;i<4;i++){vec4 n=N[i];if(n.w<=0.)continue;vec2 d=(u-n.xy)*vec2(P.z/P.w,1.)*vec2(1.,1.12);float r=length(d)+1e-4,t=n.z,z=exp(-t*1.15)*smoothstep(t*.13+.03,t*.13-.015,r)*exp(-r*7.)*n.w;float f=cos(r*150.-t*13.);dl+=d/r*f*z*.010;pr+=f*z*dot(d/r,vec2(-.7,-.7));}}
vec2 v=u+dl*smoothstep(.5,1.,texture(E,u+dl).g);vec3 k=dg(texture(A,v).rgb),w=dg(texture(B,v).rgb),c=mix(k,w,.18);
float g=smoothstep(.02,.98,G);vec3 y=mix(k,w,g);y*=1.+pr*1.5;y+=vec3(.9,.8,.5)*max(0.,pr)*.16;c=mix(c,y,e.g);
if(e.b>.01){ivec2 bo=textureSize(D,0);vec3 q=texelFetch(D,clamp(ivec2(u*vec2(bo)),ivec2(0),bo-1),0).rgb*3.2-1.6;float id=floor(texelFetch(E,clamp(ivec2(u*vec2(bo)),ivec2(0),bo-1),0).r*15.94+.5);
float ge=fract(id*.618+.13),r=clamp((G*1.42-ge*.52)/.86,0.,1.);vec3 z=q+id*5.3;
float n=fb(z*1.35),n2=fb(z*3.1+9.),yn=.5+.5*dot(normalize(q),normalize(vec3(.75,.35,.62)));
vec3 a=mix(vec3(.155,.235,.022),vec3(.40,.41,.075),smoothstep(0.,.42,r)*(.65+.7*n));a*=.80+.42*n2;
vec3 h=fract(z*5.2)-.5;vec3 hi=floor(z*5.2);float be=smoothstep(.20,.10,length(h-vec3(hs(hi)-.5,hs(hi+3.)-.5,hs(hi+5.)-.5)*.5))*step(.45,hs(hi+9.));a=mix(a,vec3(.52,.55,.26),be*.34*(1.-smoothstep(.4,.8,r)));
float on=r*1.75-.42,f1=smoothstep(-.10,.16,on-(1.-yn)*.62-(n-.5)*1.25),f2=smoothstep(-.16,.30,on-.46-(1.-yn)*.50-(n2-.5)*.8);
a=mix(a,mix(vec3(.30,.045,.035),vec3(.145,.012,.040),f1),f1);a=mix(a,vec3(.020,.010,.018),f2);a+=vec3(.040,.050,.078)*smoothstep(.42,.66,fb(z*2.2+4.))*f2*.9;a+=vec3(.05,.02,.03)*be*f2*.5;
vec3 kz=dg(texture(A,u).rgb),wz=dg(texture(B,u).rgb);c=mix(c,kz+max(wz-kz,0.)*a*1.25,e.b);}
c=mix(c,vec3(.006,.022,.036),smoothstep(.93,1.,u.y)*step(1.9,P.w/P.z));c*=1.12;c=c*(1.+c*.22)/(1.+c*.34);c=pow(c,vec3(1./2.2));c+=(hs(vec3(s,1.))-.5)/200.;O=vec4(c,1.);}`;
var V='#version 300 es\nin vec2 q;out vec2 p;void main(){p=vec2(q.x,1.-q.y);gl_Position=vec4(q*2.-1.,0.,1.);}';
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x}
var R=gl.createProgram();gl.attachShader(R,sh(gl.VERTEX_SHADER,V));gl.attachShader(R,sh(gl.FRAGMENT_SHADER,F));gl.bindAttribLocation(R,0,'q');gl.linkProgram(R);
var U={};function un(a){return a in U?U[a]:(U[a]=gl.getUniformLocation(R,a))}
var bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
var L=['kara','ak','yer','kim'],tx=[],kal=4,W=0,H=0,Q=null,g=0,gh=0,t=3,son=0,gor=true,hz=0,ol=0,oto=0,hl=[0,1,2,3].map(function(){return{x:0,y:0,t:9,g:0}}),hi=0;
L.forEach(function(ad,i){var im=new Image();im.decoding='async';im.onload=function(){(im.decode?im.decode():Promise.resolve()).catch(function(){}).then(function(){
var x=tx[i]=gl.createTexture(),v=i==2;gl.bindTexture(gl.TEXTURE_2D,x);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);if(i<2)gl.generateMipmap(gl.TEXTURE_2D);
gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,v?gl.NEAREST:i<2?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,v?gl.NEAREST:gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
if(!--kal){if(!gl.getProgramParameter(R,gl.LINK_STATUS)){ol=1;o.olmadi&&o.olmadi(gl.getProgramInfoLog(R));return}hz=1;boyut();ciz();o.hazir&&o.hazir();bas()}})};im.onerror=function(){if(!ol){ol=1;o.olmadi&&o.olmadi('resim')}};im.src=o.yol+ad+'-'+o.ek+'.webp'});
function boyut(){var r=cv.getBoundingClientRect(),w=Math.round(r.width),h=Math.round(r.height);if(!w||!h)return;W=w;H=h;var d=Math.min(window.devicePixelRatio||1,2,Math.sqrt((o.butce||1.4e6)/(W*H)));cv.width=Math.round(W*d);cv.height=Math.round(H*d);Q=o.duzen(W,H);if(hz)ciz()}
function ciz(){if(!hz||ol||!Q)return;gl.viewport(0,0,cv.width,cv.height);gl.useProgram(R);tx.forEach(function(x,i){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,x);gl.uniform1i(un('ABDE'[i]),i)});
gl.uniform2f(un('C'),W,H);gl.uniform4f(un('P'),Q.x,Q.y,Q.w,Q.h);gl.uniform1f(un('G'),g);gl.uniform1f(un('T'),t);var a=[];hl.forEach(function(h){a.push(h.x,h.y,h.t,h.t<4.5?h.g:0)});gl.uniform4fv(un('N[0]'),a);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);o.olc&&o.olc(g)}
/* yağ çok yavaş kıpırdar: tarih ve halka durunca saniyede 12 kare yeter */
var br=0;function kare(z){oto=0;if(!gor||ol)return;var dt=Math.min(.05,(z-son)/1000||.016);son=z;t+=dt;var ak=0;hl.forEach(function(h){if(h.t<4.5){h.t+=dt;ak=1}});var d=gh-g;if(d){g+=d*(1-Math.exp(-dt*5));if(Math.abs(gh-g)<.0008)g=gh;ak=1}br+=dt;if(ak||br>.08){br=0;ciz()}oto=requestAnimationFrame(kare)}
function bas(){if(!oto&&hz&&!ol&&!o.dur&&gor){son=performance.now();oto=requestAnimationFrame(kare)}}
if('IntersectionObserver' in window)new IntersectionObserver(function(e){gor=e[e.length-1].isIntersecting;gor&&bas()},{rootMargin:'60px'}).observe(cv);
if('ResizeObserver' in window)new ResizeObserver(boyut).observe(cv);else addEventListener('resize',boyut);
cv.addEventListener('webglcontextlost',function(e){e.preventDefault();ol=1;o.olmadi&&o.olmadi('kayip')});
return{gun:function(v,hm){gh=Math.max(0,Math.min(1,v));if(hm||o.dur){g=gh;ciz()}},dokun:function(x,y,gu){if(!Q||o.dur)return;var h=hl[hi++%4];h.x=(x-Q.x)/Q.w;h.y=(y-Q.y)/Q.h;h.t=0;h.g=gu||1},kur:function(v,sn){g=gh=v;if(sn!=null)t=sn;ciz()},hal:function(){return{g:g,gh:gh,W:W,H:H,Q:Q}},ciz:ciz}}
