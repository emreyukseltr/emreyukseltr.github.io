/* Dalış (WebGL2): derine indikçe suyun yuttuğu renkler gider (kırmızı önce), fener yakındaki yüzeye gerçek rengi geri getirir; iskandil (kurşun + halat) aynı ışığın içinde durur.
 dalisKur({tuval,doku:{taban,derin,ip},butce,duzen(W,H)->{x,y,w,h, ix,iy0,iy1,iu, fr, fx,fy},hazir,olmadi}) -> {derinlik(m,hemen),fener(x,y),yak(0|1),bas(),dur(),kur(m,yak,x,y,t),hal()}
 duzen: x,y,w,h fotoğrafın ekrandaki yeri; ix halatın yeri; iy0/iy1 kurşunun altı 0 ve 30 m'de; iu iskandil birimi (px); fr fener yarıçapı; fx,fy fenerin beklediği yer */
function dalisKur(o){
var cv=o.tuval,gl=cv.getContext('webgl2',{alpha:false,antialias:false,preserveDrawingBuffer:!!window.EYTAM});if(!gl){o.olmadi&&o.olmadi();return null}
var F=`#version 300 es
precision highp float;uniform vec2 C,F;uniform vec4 P,L;uniform float M,Y,T,R,DP;uniform sampler2D A,D,I;in vec2 p;out vec4 O;
float hs(vec2 q){q=fract(q*vec2(123.34,456.21));q+=dot(q,q+45.32);return fract(q.x*q.y);}
float gu(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
const vec3 K=vec3(.34,.082,.052);
float ag(vec2 q){float a=1.;for(int i=0;i<3;i++){float f=float(i);q+=vec2(sin(q.y*1.3+T*.55+f*2.),cos(q.x*1.2-T*.48+f*1.7))*.55;a=min(a,abs(sin(q.x+f)*cos(q.y-f)));q*=1.27;}return pow(1.-a,9.);}
float kar(vec2 s,float b,float hiz){vec2 q=s/b+vec2(T*.010*hiz,-T*.022*hiz);q.x+=sin(q.y*1.7+T*.13)*.2;vec2 i=floor(q),f=fract(q)-.5;float h=hs(i);if(h<.52)return 0.;vec2 k=vec2(hs(i+3.1),hs(i+7.7))*.7-.35;float r=.018+.034*hs(i+1.3);return smoothstep(r*1.5,r*.4,length(f-k))*(h-.4);}
void main(){vec2 s=p*C;float m=min(C.x,C.y)/800.;
vec2 sl=vec2(sin(T*.31),cos(T*.23))*C.y*.006;vec2 u=(s-P.xy-sl)/P.zw;float d0=texture(D,u).r;u-=sl*(d0-.35)*1.9/P.zw;float d=texture(D,u).r;
float ust=smoothstep(.0,.30,u.y);float Z=mix(10.,1.5,pow(clamp(d,0.,1.),.62));
vec3 E=exp(-K*M);float ko=pow(dot(E,vec3(.22,.60,.18)),-.56);vec3 or=E*ko;
float yk=1.-s.y/C.y;vec3 W=vec3(.045,.30,.37)*exp(-K*M*vec3(1.,.95,.62))*ko*(.26+yk*yk*1.05*(.5+.7*exp(-M/11.)));
vec3 a=texture(A,u).rgb;a*=a;
vec2 e=vec2(.006,.008);vec3 n=normalize(vec3((texture(D,u-vec2(e.x,0.)).r-texture(D,u+vec2(e.x,0.)).r)*-5.2,(texture(D,u-vec2(0.,e.y)).r-texture(D,u+vec2(0.,e.y)).r)*-5.2,1.));
float am=.72+.42*(-n.y)*-1.;am=clamp(am,.45,1.25);
float sg=exp(-M/7.5);float ka=ag((u*vec2(1.33,1.)*7.+d*1.5)*1.)*sg*1.5*(.55+.45*am);
vec3 g=exp(-K*Z*.42);vec3 c=a*or*(am*1.02+ka)*g+W*(1.-exp(-vec3(.085,.075,.07)*Z));
vec2 fv=(F-s)/R;float q=length(fv);float ko2=smoothstep(1.,.52,q)*(.52+.42*exp(-q*q*2.6));
vec3 l=normalize(vec3(fv*.95,.62));float la=max(0.,dot(n,l))*1.25;
float uz=1./(1.+pow(Z/4.6,2.4));vec3 fi=vec3(1.,.90,.74)*ko2*Y*uz*2.9;
a=mix(vec3(dot(a,vec3(.3,.58,.12))),a,1.16);c=mix(c,c*.55,ko2*Y*uz);c+=max(a,0.)*fi*la*exp(-K*Z*vec3(.22,.8,1.4));
float pr=pow(max(0.,dot(n,normalize(l+vec3(0,0,1)))),46.);c+=fi*pr*.07*smoothstep(.3,.6,d);c=mix(W*1.02,c,ust);c=mix(W*vec3(.10,.12,.17),c,smoothstep(1.,.84,u.y));
/* fenerin sudaki ışığı */
vec2 b0=vec2(F.x*.5+C.x*.27,C.y*1.22),bd=F-b0;float bt=clamp(dot(s-b0,bd)/dot(bd,bd),0.,1.),bg=length(s-b0-bd*bt)/(R*(.10+.80*bt));
c+=vec3(.30,.55,.58)*Y*exp(-bg*bg*2.1)*(.012+.055*(1.-bt))*(.75+.5*gu(s/(46.*m)+vec2(T*.12,-T*.3)));
/* yüzeyden süzülen ışık */
float ac=(s.x-C.x*.62)/(s.y+C.y*.55);float is=gu(vec2(ac*13.+T*.05,T*.09))*gu(vec2(ac*27.-T*.07,3.));c+=vec3(.42,.82,.86)*E*ko*is*exp(-M/13.)*pow(yk,1.5)*.62;
/* iskandil */
float iu=L.w,sx=sin(T*.42+s.y/C.y*2.1)*iu*.05*(1.-s.y/C.y*.35),z=(L.y-s.y)/iu-.06,x=(s.x-L.x-sx)/iu;
if(abs(x)<.5&&z>-.06){vec2 t;if(z<3.)t=vec2(x+.5,(3.-z)/3.06);else{float k=floor(z/2.0944),f=fract(z/2.0944);t=vec2(x+.5+(k>1.5&&z<30.?2.:1.),(1.-f)*544./795.);}
t.x=(t.x)/3.;vec4 i=textureLod(I,t,z<3.?log2(260./iu/DP*1.):log2(260./iu/DP)*.8);if(i.a>.01){vec3 r=i.rgb/max(i.a,.01);r*=r;float kr=step(z,2.05);vec3 y=r*mix(or,vec3(dot(or,vec3(.25,.5,.25))),kr*.42)*mix(.97,.80,kr)+W*.02;y+=r*vec3(1.,.95,.86)*ko2*Y*2.1;c=mix(c,y,i.a);}}
/* askıdaki tanecikler */
float ta=kar(s,58.*m,1.)*.55+kar(s+91.,104.*m,1.8)*.8+kar(s+37.,190.*m,3.)*.7;c+=ta*(W*.55+vec3(.95,.97,.9)*ko2*Y*.85+vec3(.5,.7,.7)*Y*exp(-bg*bg*2.)*.18);
float v=length((p-.5)*vec2(1.,.9));c*=1.-smoothstep(.36,.86,v)*mix(.12,.52,1.-exp(-M/12.));
c=1.-exp(-c*1.9);c=pow(c,vec3(1./2.1));c+=(hs(s+fract(T))-.5)/190.;O=vec4(c,1.);}`;
var V='#version 300 es\nin vec2 q;out vec2 p;void main(){p=vec2(q.x,1.-q.y);gl_Position=vec4(q*2.-1.,0.,1.);}';
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);return x}
var G=gl.createProgram();gl.attachShader(G,sh(gl.VERTEX_SHADER,V));gl.attachShader(G,sh(gl.FRAGMENT_SHADER,F));gl.bindAttribLocation(G,0,'q');gl.linkProgram(G);
var U={};function un(a){return a in U?U[a]:(U[a]=gl.getUniformLocation(G,a))}
var bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
var tx={},kal=3,W=0,H=0,DP=1,Q=null,m=3,mh=3,y=0,yh=0,fx=0,fy=0,hx=0,hy=0,el=0,t=20,son=0,gor=true,hz=0,ol=0,oto=0;
function res(ad,src){var im=new Image();im.decoding='async';im.onload=function(){(im.decode?im.decode():Promise.resolve()).catch(function(){}).then(function(){
var x=tx[ad]=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,ad=='ip');gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);
gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,ad=='derin'?gl.LINEAR:gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
if(!--kal){if(!gl.getProgramParameter(G,gl.LINK_STATUS)){ol=1;o.olmadi&&o.olmadi(gl.getProgramInfoLog(G));return}hz=1;boyut();ciz();o.hazir&&o.hazir();bas0()}})};im.onerror=function(){o.olmadi&&o.olmadi('resim')};im.src=src}
function boyut(){var r=cv.getBoundingClientRect(),w=Math.round(r.width),h=Math.round(r.height);if(!w||!h)return;var ilk=!W;W=w;H=h;DP=Math.min(window.devicePixelRatio||1,2,Math.sqrt((o.butce||1.1e6)/(W*H)));cv.width=Math.round(W*DP);cv.height=Math.round(H*DP);Q=o.duzen(W,H);if(ilk||!el){fx=hx=Q.fx;fy=hy=Q.fy}if(hz)ciz()}
function iy(){return Q.iy0+(Q.iy1-Q.iy0)*m/30}
function ciz(){if(!hz||ol||!Q)return;gl.viewport(0,0,cv.width,cv.height);gl.useProgram(G);
['taban','derin','ip'].forEach(function(a,i){gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,tx[a]);gl.uniform1i(un('ADI'[i]),i)});
gl.uniform2f(un('C'),W,H);gl.uniform2f(un('F'),fx,fy);gl.uniform4f(un('P'),Q.x,Q.y,Q.w,Q.h);gl.uniform4f(un('L'),Q.ix,iy(),0,Q.iu);gl.uniform1f(un('M'),m);gl.uniform1f(un('Y'),y);gl.uniform1f(un('T'),t);gl.uniform1f(un('R'),Q.fr);gl.uniform1f(un('DP'),DP);
gl.drawArrays(gl.TRIANGLE_STRIP,0,4);o.olc&&o.olc(m,y,iy())}
function adim(dt){t+=dt;var a=mh-m,hiz=el==2?14:3.2;m+=a*(1-Math.exp(-dt*hiz));if(Math.abs(a)<.01)m=mh;y+=(yh-y)*(1-Math.exp(-dt*(yh>y?9:12)));if(Math.abs(yh-y)<.004)y=yh;
if(!el||performance.now()-son0>5200){el=el==2?2:0;hx=Q.fx+Math.sin(t*.55)*Q.fr*.62;hy=Q.fy+Math.sin(t*.83+1.)*Q.fr*.42}
var k=1-Math.exp(-dt*(el?11:1.6));fx+=(hx-fx)*k;fy+=(hy-fy)*k}
var son0=0;function kare(z){oto=0;if(!gor||ol)return;var dt=Math.min(.05,(z-son)/1000||.016);son=z;adim(dt);ciz();oto=requestAnimationFrame(kare)}
function bas0(){if(!oto&&gor&&hz&&!ol&&!o.dur){son=performance.now();oto=requestAnimationFrame(kare)}}
if('IntersectionObserver' in window)new IntersectionObserver(function(e){gor=e[0].isIntersecting;bas0()}).observe(cv);
document.addEventListener('visibilitychange',function(){gor=!document.hidden&&cv.getBoundingClientRect().bottom>0;bas0()});
cv.addEventListener('webglcontextlost',function(e){e.preventDefault();ol=1;o.olmadi&&o.olmadi('kayip')});
if('ResizeObserver' in window)new ResizeObserver(boyut).observe(cv);else addEventListener('resize',boyut);
res('taban',o.doku.taban);res('derin',o.doku.derin);res('ip',o.doku.ip);
return{derinlik:function(v,hemen){mh=Math.max(0,Math.min(30,v));el=hemen?2:(el==2?1:el);if(o.dur){m=mh;ciz()}},birak:function(){el=1;son0=performance.now()},fener:function(x,z){hx=x;hy=z;el=el==2?2:1;son0=performance.now();if(o.dur){fx=x;fy=z;ciz()}},yak:function(v){yh=v;if(o.dur){y=v;ciz()}},
kur:function(d,v,x,z,s){m=mh=d;y=yh=v;if(x!=null){fx=hx=x;fy=hy=z;el=1;son0=1e12}if(s!=null)t=s;ciz()},it:function(s){for(var i=0;i<s*60;i++)adim(1/60);ciz()},hal:function(){return{m:m,mh:mh,y:y,fx:fx,fy:fy,iy:Q&&iy(),Q:Q,W:W,H:H,DP:DP,ol:ol}},ciz:ciz}}
