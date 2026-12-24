/* Vana (tesisatçı sahnesi): çizilmiş kare + dönen kol + basınçlı su. Ölçü birimi: duvarda santimetre, sahne 50 x 49 cm.
   vanaKur({tuval,ek,yol,butce,dur,duzen(W,H)->{x,y,w,h},hazir,olmadi,olc(aci,su)}) -> {aci(derece,hemen),kur(aci,sn),hal}
   dosyalar: <yol>sahne-<ek>.webp (kolsuz), kol.webp (16 açı, alt alta, 0..90 derece), golge.webp (4x4, kolun gölge oranı) */
function vanaKur(o){
var cv=o.tuval,gl=cv.getContext('webgl2',{alpha:false,antialias:false,depth:false,powerPreference:'high-performance'});if(!gl){o.olmadi&&o.olmadi('webgl2');return null}
var HN=48,HD=.036,PN=o.adet||2600;
/* mil, kaçak ve boru altı: karenin oranı olarak */
var MIL=[.59478,.48358],KC=[.7560,.4545],ALT=[.7775,.5185];
var ORT='#version 300 es\nprecision highp float;';
var V1='#version 300 es\nin vec2 q;out vec2 p;void main(){p=vec2(q.x,1.-q.y);gl_Position=vec4(q*2.-1.,0.,1.);}';
var F1=ORT+`in vec2 p;out vec4 O;uniform sampler2D A,B,E;uniform vec2 C,M,K,L;uniform vec4 P;uniform float R,T,S,I,Z;
float hs(float n){return fract(sin(n*127.1)*43758.5453);}float h2(vec2 a){a=fract(a*vec2(.1031,.1030));a+=dot(a,a.yx+33.33);return fract((a.x+a.y)*a.x);}
float ns(vec2 a){vec2 i=floor(a),f=fract(a);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 a){return ns(a)*.5+ns(a*2.03+7.)*.27+ns(a*4.1+3.)*.15+ns(a*8.3)*.08;}
/* karenin altı biterse fayans sıraları yinelenir (duvar 10 cm'de bir tekrar eder) */
vec3 du(vec2 u){float s=max(0.,ceil((u.y-1.0)/.20408));if(s>0.){u.y-=.20408*s;u.x+=.2*(mod(s,2.)*2.-1.);u.x=u.x>1.?u.x-.6:u.x<0.?u.x+.6:u.x;}return texture(A,u).rgb;}
vec4 ko(vec2 c,float i,float a){float s=sin(a),k=cos(a);vec2 q=vec2(c.x*k-c.y*s,c.x*s+c.y*k);q=(q-vec2(-11.3,-1.6))/vec2(13.2,3.2);if(q.x<0.||q.x>1.||q.y<.02||q.y>.98)return vec4(0.);return texture(B,vec2(q.x,(q.y+i)/16.));}
/* duvardan süzülen su: ince, düz akıntılar ve aralarında kayan boncuklar */
float ak(vec2 c,float w){float y=0.;for(int j=0;j<2;j++){float fj=float(j),g=j==0?1.25:.7,X=c.x/g+fj*.43,ix=floor(X),r=hs(ix+fj*31.7);if(r>w*1.15)continue;float h=hs(ix*3.7+fj);float dx=(fract(X)-.5-(h-.5)*.45)*g-.10*sin(c.y*.42+h*20.)-.03*sin(c.y*1.7+h*50.);
float en=.055+.05*h,ka=.55+.45*ns(vec2(c.y*.55-T*(2.6+h*2.4),ix+fj*9.))*2.-.45;float iz=smoothstep(en*2.1,en*.35,abs(dx))*clamp(ka,.12,1.);
float hy=c.y/(3.2+h*4.)-T*(.55+h*.8),iy=floor(hy),r2=h2(vec2(ix+fj*17.,iy)),dy=(fract(hy)-.5)*(3.2+h*4.);float bo=smoothstep(.17,.05,length(vec2(dx,dy*(dy<0.?.45:.85))))*step(r2,.55);y=max(y,max(iz*.42,bo*.62));}return y;}
void main(){vec2 s=p*C,u=(s-P.xy)/P.zw,c=(u-K)*vec2(50.,49.);
float uz=c.y-1.,ge=2.2+max(0.,uz)*.34,ma=exp(-c.x*c.x/(ge*ge))*smoothstep(1.2,3.2,c.y)*step(.0,S);vec2 dl=vec2(0.);float yk=0.,pa=0.;
if(S>.01&&ma>.02){float w=S*ma*1.05,e=.05,a=ak(c,w),b=ak(c+vec2(e,0.),w),d=ak(c+vec2(0.,e),w);vec2 n=vec2(b-a,d-a)/e;yk=a;dl=n*.0021;pa=max(0.,dot(n,normalize(vec2(.62,.78))))*.052;
/* çok suda ince bir film */float fi=fb(vec2(c.x*1.6,c.y*.35-T*2.6))-.5;dl+=vec2(fi,fi*.4)*.006*S*ma;pa+=smoothstep(.10,.34,fi)*.055*S*ma;}
vec2 v=u+dl;vec3 k=du(v);
float z=R/6.,i=min(floor(z),14.),t=z-i;vec2 gu=(v-vec2(.30,.40))/vec2(.56,.58);if(gu.x>0.&&gu.x<1.&&gu.y>0.&&gu.y<1.){vec2 g2=clamp(gu,.004,.996);vec3 g0=texture(E,(g2+vec2(mod(i,4.),floor(i/4.)))/4.).rgb,g1=texture(E,(g2+vec2(mod(i+1.,4.),floor((i+1.)/4.)))/4.).rgb,go=mix(g0,g1,t)*1.5;vec2 kn=smoothstep(vec2(0.),vec2(.06),gu)*smoothstep(vec2(0.),vec2(.06),1.-gu);k*=mix(vec3(1.),go,kn.x*kn.y);}
k+=pa*vec3(.92,.96,1.)*(1.+yk);
vec2 m=(u-M)*vec2(50.,49.);float a=radians(R);vec4 k0=ko(m,i,a),k1=ko(m,i+1.,a),ks=mix(k0,k1,t);k=k*(1.-ks.a)+ks.rgb;
/* püskürmenin sisi */
if(I>.004){vec2 q=c+vec2(0.,.4);float r=length(q);float an=atan(-q.y,q.x);float ko2=smoothstep(-.35,.5,an)*smoothstep(3.5,2.7,an);float n=fb(q*.36+vec2(0.,T*1.7))*fb(q*.9+vec2(T*.8,T*2.9))*3.2;float si=(exp(-r*.13)*.25*ko2+exp(-r*.75)*.50)*n;float dus=exp(-abs(q.x)*.16)*smoothstep(0.,9.,q.y)*exp(-q.y*.055)*.075*n;k+=(si+dus)*I*vec3(.80,.90,1.);}
float kr=length((p-vec2(.5,.45))*vec2(1.,.9));k*=1.-smoothstep(.45,.95,kr)*.34*Z;k+=(h2(s+fract(T))-.5)/190.;k=k*(1.16-.16*k);O=vec4(k,1.);}`;
/* damlalar: konumları köşe programında hesaplanır; doğdukları andaki su miktarını geçmişten okurlar */
var V2='#version 300 es\nprecision highp float;'+`in vec2 q;in vec4 e;in vec4 g;out vec2 b;out vec4 r;uniform vec2 C,K,L;uniform vec4 P;uniform float T,Y,H[${HN}];
float hs(float n){return fract(sin(n*91.7+3.1)*43758.5453);}
float su(float y){float i=clamp(y/${HD},0.,${HN-2}.);int a=int(i);return mix(H[a],H[a+1],fract(i));}
void main(){float om=e.x,ph=e.y,tur=g.w;float n=floor(T/om-ph),dg=(n+ph)*om,ya=T-dg;float s1=hs(n*1.37+e.z*7.),s2=hs(n*2.11+e.w*5.),s3=hs(n*.73+e.z*3.+e.w);float f=su(ya);vec2 v,x;float G=560.,bo,en,pr;
if(tur<.5){float hz=g.y*(.86+.28*s1)*(.38+.62*sqrt(f)),an=g.x+(s2-.5)*g.z+.035*sin(T*2.1+g.x*9.);v=vec2(cos(an),-sin(an))*hz;float dr=.55+s3*.9;float ex=(1.-exp(-dr*ya))/dr;x=vec2(v.x*ex,v.y*ex+G*(ya-ex)/dr);vec2 vv=vec2(v.x*exp(-dr*ya),v.y*exp(-dr*ya)+G*(1.-exp(-dr*ya))/dr);x+=vec2(hs(e.z*9.)-.5,hs(e.w*9.)-.5)*vec2(.5,.35)*(1.+ya*3.);v=vv;
en=mix(.030,.135,pow(s1,3.5))*(1.+ya*.5);bo=length(v)*.0031*(.4+s3);pr=(.48+.70*s2*s2)*smoothstep(om,om*.72,ya)*smoothstep(.03,.15,ya+s1*.05);pr*=smoothstep(s3*.92,s3*.92+.08,f);}
else{/* borunun altından kopan iri damlalar */float bek=om*.45,w=max(0.,ya-bek);x=(L-K)*vec2(50.,49.)+vec2((e.z-.5)*2.6,.12*min(1.,ya/bek)+.5*G*w*w);v=vec2(0.,G*w);en=mix(.05,.15,min(1.,ya/bek))*(.8+.5*s1);bo=en*.35+length(v)*.007;f=su(min(ya,1.6));pr=smoothstep(0.,.25,ya/bek)*step(g.y,Y)*1.25;}
vec2 yo=length(v)>1.?normalize(v):vec2(0.,1.),di=vec2(-yo.y,yo.x);vec2 c=x+yo*q.y*(bo+en)+di*q.x*en;vec2 px=(K+c/vec2(50.,49.))*P.zw+P.xy;float ol=P.z/50.;float az=en*ol;/* bir pikselden ince olanı kalınlaştır, solgunlaştır */if(az<.62){px+=di*q.x*(.62-az);pr*=az/.62;}
b=q;r=vec4(bo/(bo+en),pr,.35+.65*s3,tur);if(pr<.01)px=vec2(-9e3);gl_Position=vec4(px/C*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}`;
var F2=ORT+`in vec2 b;in vec4 r;out vec4 O;void main(){float y=max(0.,(abs(b.y)-r.x)/max(1e-3,1.-r.x)),d=length(vec2(b.x,y));float a=smoothstep(1.,.25,d);float uc=1.-.35*abs(b.y);if(r.w>.5){float pa=smoothstep(.55,.0,length(b-vec2(-.30,-.35)))*1.1+smoothstep(.5,1.,d)*smoothstep(1.,.85,d)*.9+.10;O=vec4(vec3(.90,.95,1.)*pa*a*r.y,a*.25*r.y);return;}
float ka=smoothstep(1.05,.55,d),ic=smoothstep(.62,.0,length(b-vec2(-.28,-.22))),ke=smoothstep(.45,.85,d)*ka;float w=r.y*r.z;O=vec4(vec3(.80,.90,1.)*(ic*1.25+ke*.20+ka*.30)*w*uc,ka*w*.44);}`;
var JT=.34,V3='#version 300 es\nprecision highp float;'+`in vec2 q;in vec4 j;out vec4 r;out vec2 z;uniform vec2 C,K;uniform vec4 P;uniform float T,H[${HN}];
float su(float y){float i=clamp(y/${HD},0.,${HN-2}.);int a=int(i);return mix(H[a],H[a+1],fract(i));}
vec2 yr(float y,float f){float an=j.x+.05*sin((T-y)*2.3+j.x*9.)+.02*sin((T-y)*7.+j.x*5.),hz=j.y*(.38+.62*sqrt(f)),dr=.8,ex=(1.-exp(-dr*y))/dr;return vec2(cos(an)*hz*ex,-sin(an)*hz*ex+560.*(y-ex)/dr);}
void main(){float y=q.x*q.x*${JT},f=su(y);vec2 x=yr(y,f),d=normalize(yr(y+.004,f)-yr(max(0.,y-.0005),f)+1e-5);float g=j.z*(.35+7.5*y)*(.4+.6*f);float gp=g*P.z/50.,kn=max(gp,1.7);x+=vec2(-d.y,d.x)*g*q.y*kn/max(gp,.01);r=vec4(q.y,q.x*q.x,T-y,j.w);z=vec2(f*mix(1.,gp/kn,.8),smoothstep(1.2,4.5,gp));vec2 px=(K+x/vec2(50.,49.))*P.zw+P.xy;gl_Position=vec4(px/C*vec2(2.,-2.)+vec2(-1.,1.),0.,1.);}`;
var F3=ORT+`in vec4 r;in vec2 z;out vec4 O;float h2(vec2 a){a=fract(a*vec2(.1031,.1030));a+=dot(a,a.yx+33.33);return fract((a.x+a.y)*a.x);}
float ns(vec2 a){vec2 i=floor(a),f=fract(a);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
void main(){float e=r.x,y=r.y,t=r.z*46.+r.w*37.,s=r.w*13.;float n=ns(vec2(e*2.3+s+.5*sin(t*.21),t))*.60+ns(vec2(e*5.5+s*3.,t*2.3))*.40;float es=mix(-.22,.74,smoothstep(.04,.62+.2*r.w,y));float g=smoothstep(es,es+.20,n)*smoothstep(1.,.55,abs(e)+(.5-n)*.7*y);
float g2=smoothstep(es,es+.20,ns(vec2((e+.16)*2.3+s+.5*sin(t*.21),t))*.60+ns(vec2((e+.16)*5.5+s*3.,t*2.3))*.40);float ke=clamp(g-g2,-1.,1.);float li=pow(ns(vec2(e*7.+s*5.,t*.9)),3.)*1.5;
g=mix(smoothstep(1.,.25,abs(e)),g,max(z.y,smoothstep(.12,.3,y)));ke*=z.y;float a=g*z.x*smoothstep(.92,.5,y);float pa=.16+max(0.,ke)*.95+li*mix(.25,.62,z.y)+(1.-z.y)*.20+smoothstep(.5,.95,abs(e))*.22*(1.-y);O=vec4(vec3(.82,.91,1.)*pa*a,a*mix(.46,.26,y));}`;
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x}
function pg(v,f,ad){var x=gl.createProgram();gl.attachShader(x,sh(gl.VERTEX_SHADER,v));gl.attachShader(x,sh(gl.FRAGMENT_SHADER,f));ad.forEach(function(a,i){gl.bindAttribLocation(x,i,a)});gl.linkProgram(x);var U={};return{p:x,u:function(a){return a in U?U[a]:(U[a]=gl.getUniformLocation(x,a))}}}
var R1=pg(V1,F1,['q']),R2=pg(V2,F2,['q','e','g']),R3=pg(V3,F3,['q','j']);
function bfr(d){var x=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,x);gl.bufferData(gl.ARRAY_BUFFER,d,gl.STATIC_DRAW);return x}
var va=gl.createVertexArray();gl.bindVertexArray(va);bfr(new Float32Array([0,0,1,0,0,1,1,1]));gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
var vb=gl.createVertexArray();gl.bindVertexArray(vb);bfr(new Float32Array([-1,-1,1,-1,-1,1,1,1]));gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
/* fıskiyeler: birkaç belirgin hüzme + aralarında dağınık serpinti */
/* huzme: açı, hız (cm/sn), serpinti, pay, kalınlık */
var J=[[1.95,178,.055,6,.40],[2.29,160,.075,6,.30],[1.58,186,.05,6,.34],[1.24,152,.075,5,.28],[2.63,134,.085,4,.22],[.86,114,.10,3,.17],[2.97,92,.14,2,.15],[2.11,138,.07,4,.15],[1.42,128,.07,3,.13]];
(function(){var sd=11,R=function(){sd=(sd*16807)%2147483647;return sd/2147483647},a=new Float32Array(PN*8),top=0;J.forEach(function(j){top+=j[3]});
for(var i=0;i<PN;i++){var k=i*8;a[k+1]=R();a[k+2]=R();a[k+3]=R();if(i<26){a[k]=.95+R()*.9;a[k+4]=0;a[k+5]=R();a[k+7]=1;continue}if(i<PN*.66){var s=R()*top,n=0;while(s>J[n][3]){s-=J[n][3];n++}a[k]=.95+R()*.25;a[k+4]=J[n][0];a[k+5]=J[n][1];a[k+6]=J[n][2]}else{a[k]=.7+R()*.5;a[k+4]=.35+R()*2.75;a[k+5]=40+R()*R()*170;a[k+6]=.6}}
bfr(a);[1,2].forEach(function(l,i){gl.enableVertexAttribArray(l);gl.vertexAttribPointer(l,4,gl.FLOAT,false,32,i*16);gl.vertexAttribDivisor(l,1)})})();
var vc=gl.createVertexArray(),JN=26;gl.bindVertexArray(vc);(function(){var a=[];for(var i=0;i<=JN;i++)a.push(i/JN,-1,i/JN,1);bfr(new Float32Array(a));gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);bfr(new Float32Array(J.reduce(function(b,j,i){return b.concat([j[0],j[1],j[4],i*.37+.11])},[])));gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,4,gl.FLOAT,false,0,0);gl.vertexAttribDivisor(1,1)})();gl.bindVertexArray(null);
var L=['sahne-'+o.ek,'kol','golge'],tx=[],kal=3,W=0,H=0,Q=null,a=0,ah=0,t=20,son=0,gor=true,hz=0,ol=0,oto=0,G=new Float32Array(HN).fill(1),bir=0,isl=1,sis=1,dam=1,kd=1,pa=1,ara=0,say=-6,top2=0;
L.forEach(function(ad,i){var im=new Image();im.decoding='async';im.onload=function(){(im.decode?im.decode():Promise.resolve()).catch(function(){}).then(function(){
var x=tx[i]=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,i==1);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);if(!i)gl.generateMipmap(gl.TEXTURE_2D);
gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,i?gl.LINEAR:gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
if(!--kal){var h=[R1,R2,R3].filter(function(r){return!gl.getProgramParameter(r.p,gl.LINK_STATUS)})[0];if(h){ol=1;o.olmadi&&o.olmadi(gl.getProgramInfoLog(h.p));return}hz=1;boyut();ciz();o.hazir&&o.hazir();bas()}})};im.onerror=function(){if(!ol){ol=1;o.olmadi&&o.olmadi('resim')}};im.src=o.yol+ad+'.webp'});
function boyut(){var r=cv.getBoundingClientRect(),w=Math.round(r.width),h=Math.round(r.height);if(!w||!h)return;W=w;H=h;var d=Math.min(window.devicePixelRatio||1,2,Math.sqrt((o.butce||1.4e6)/(W*H)))*kd;cv.width=Math.round(W*d);cv.height=Math.round(H*d);Q=o.duzen(W,H);if(hz)ciz();o.olc&&o.olc(a,G[0],Q)}
/* kol açısından geçen su: küresel vana ortada hızla kısılır */
function su(d){var x=1-Math.max(0,Math.min(1,(d-6)/72));return x*x*(3-2*x)}
function ciz(){if(!hz||ol||!Q)return;gl.viewport(0,0,cv.width,cv.height);gl.disable(gl.BLEND);gl.useProgram(R1.p);tx.forEach(function(x,i){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,x);gl.uniform1i(R1.u('ABE'[i]),i)});
gl.uniform2f(R1.u('C'),W,H);gl.uniform4f(R1.u('P'),Q.x,Q.y,Q.w,Q.h);gl.uniform2fv(R1.u('M'),MIL);gl.uniform2fv(R1.u('K'),KC);gl.uniform1f(R1.u('R'),Math.max(0,Math.min(90,a)));gl.uniform1f(R1.u('T'),t%600);gl.uniform1f(R1.u('S'),isl);gl.uniform1f(R1.u('I'),sis);gl.uniform1f(R1.u('Z'),1);gl.bindVertexArray(va);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);
gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.useProgram(R3.p);gl.uniform2f(R3.u('C'),W,H);gl.uniform4f(R3.u('P'),Q.x,Q.y,Q.w,Q.h);gl.uniform2fv(R3.u('K'),KC);gl.uniform1f(R3.u('T'),t%600);gl.uniform1fv(R3.u('H[0]'),G);gl.bindVertexArray(vc);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,JN*2+2,J.length);
gl.useProgram(R2.p);gl.uniform2f(R2.u('C'),W,H);gl.uniform4f(R2.u('P'),Q.x,Q.y,Q.w,Q.h);gl.uniform2fv(R2.u('K'),KC);gl.uniform2fv(R2.u('L'),ALT);gl.uniform1f(R2.u('T'),t%600);gl.uniform1f(R2.u('Y'),dam);gl.uniform1fv(R2.u('H[0]'),G);gl.bindVertexArray(vb);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,Math.round(PN*pa));gl.bindVertexArray(null)}
function adim(dt){t+=dt;a+=(ah-a)*(1-Math.exp(-dt*16));if(Math.abs(ah-a)<.05)a=ah;var f=su(a);bir+=dt;while(bir>=HD){bir-=HD;for(var i=HN-1;i>0;i--)G[i]=G[i-1];G[0]=f}G[0]=f;
sis+=(f-sis)*(1-Math.exp(-dt*4.5));isl+=(f-isl)*(1-Math.exp(-dt*(f>isl?2.2:.34)));dam+=((f>.02?1:0)-dam)*(1-Math.exp(-dt*(f>.02?3:.30)))}
/* kareler gecikirse (zayıf ekran kartı) önce çözünürlük, sonra damla sayısı, en son kare sıklığı düşer */
function olcu(ms){if(window.EYTAM||++say<1)return;top2+=Math.min(300,ms);if(say<12)return;var o1=top2/say;say=0;top2=0;if(o1<30)return;if(kd>.55){kd*=.78;boyut();say=-2}else if(pa>.6)pa=.55;else if(o1>48)ara=70}
function sira(){if(ara)oto=setTimeout(function(){oto=requestAnimationFrame(kare)},ara);else oto=requestAnimationFrame(kare)}
function kare(z){oto=0;if(!gor||ol)return;if(!ara)olcu(z-son);var dt=Math.min(ara?.14:.05,(z-son)/1000||.016);son=z;adim(dt);/* su kesilip duvar kuruyunca sahne durur */if(a==ah&&G[0]==0&&isl<.02&&dam<.02){isl=dam=sis=0;ciz();o.olc&&o.olc(a,0,Q);return}ciz();o.olc&&o.olc(a,G[0],Q);sira()}
function bas(){if(!oto&&hz&&!ol&&!o.dur&&gor){son=performance.now();say=Math.min(say,-1);oto=requestAnimationFrame(kare)}}
if('IntersectionObserver' in window)new IntersectionObserver(function(e){gor=e[e.length-1].isIntersecting;gor&&bas()},{rootMargin:'40px'}).observe(cv);
if('ResizeObserver' in window)new ResizeObserver(boyut).observe(cv);else addEventListener('resize',boyut);
cv.addEventListener('webglcontextlost',function(e){e.preventDefault();ol=1;o.olmadi&&o.olmadi('kayip')});
function kur(d,sn){a=ah=d;var f=su(d);G.fill(f);sis=f;isl=f;dam=f>.02?1:0;if(sn!=null)t=sn;ciz();o.olc&&o.olc(a,f,Q)}
return{aci:function(d,hm){ah=Math.max(0,Math.min(90,d));if(o.dur){kur(ah);return}if(hm)a=ah;bas()},kur:kur,adim:adim,ciz:ciz,mil:MIL,hal:function(){return{a:a,ah:ah,su:G[0],isl:isl,dam:dam,oto:!!oto,kd:kd,pa:pa,ara:ara,W:W,H:H,Q:Q}}}}
