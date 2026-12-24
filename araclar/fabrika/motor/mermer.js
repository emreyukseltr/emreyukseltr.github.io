/* mermer: mutfak fotoğrafındaki tezgâhı seçilen taşla kaplar (WebGL2). Taş parmakla kayar, yeni taş tezgâhın önünden arkaya akar.
   mermerKur({tuval,kat,yol,tur,taslar,ilk,az,gor(en,boy)->[x,y,w,h],hazir,olmadi}) -> sec(ad) kaydir(dx,dy) don() duvar(v) nokta(x,y) hal() */
function mermerKur(o){
var c=o.tuval,g=c.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'high-performance'}),K=o.kat,T={},ad=null,eski=null,hed=o.ilk,OL=.85,L=[3-K.boy*OL,1.8-K.en*OL],B=o.bas||{},YR={},p=[.35,.18],q=[.35,.18],r=0,rA=0,pA=[.35,.18],tt=1,du=0,dh=0,G=[0,0,1,1],kir=1,goz=1,isl=0,son=0,Fh=0,Ih=0;
if(!g){o.olmadi&&o.olmadi();return null}
var V='#version 300 es\nin vec2 a;out vec2 u;void main(){u=vec2(a.x,1.-a.y);gl_Position=vec4(a*2.-1.,0,1);}',
F='#version 300 es\nprecision highp float;in vec2 u;out vec4 c;uniform sampler2D f,i,ta,tb;uniform vec4 G,R,S;uniform vec2 O,qa,qb;uniform float ra,rb,t,d;uniform mat3 Hz,Hd,C;'+
'vec3 l(vec3 v){return mix(v/12.92,pow((v+.055)/1.055,vec3(2.4)),step(.04045,v));}vec3 s(vec3 v){v=clamp(v,0.,1.);return mix(v*12.92,1.055*pow(v,vec3(1./2.4))-.055,step(.0031308,v));}'+
'vec2 yer(vec2 w,vec2 o,float r){vec2 k=(w*.85+o)/vec2(3.,1.8);return r>.5?1.-k:k;}'+
'vec3 tas(vec2 w,float e){vec2 a=yer(w,qa,ra),b=yer(w,qb,rb);vec3 B=texture(tb,b).rgb;if(t>=1.)return l(B);float k=smoothstep(-.10,.10,t*4.9-.2-e+dot(B,vec3(.33))*.5-.25);return l(mix(texture(ta,a).rgb,B,k));}'+
'void main(){vec2 p=G.xy+u*G.zw;vec3 P=l(texture(f,p).rgb);vec2 q=(p-R.xy)/(R.zw-R.xy),z=(p-S.xy)/(S.zw-S.xy);float m=0.,D=0.,n=0.,E=0.;'+
'vec2 b=step(vec2(0),q)*step(q,vec2(1));if(b.x*b.y>.5){q.y=clamp(q.y,.004,.996);m=texture(i,vec2(q.x,q.y*O.x)).r;D=texture(i,vec2(q.x,(1.+q.y)*O.x)).r;D*=D;m=clamp((m-.03)/.94,0.,1.);}'+
'b=step(vec2(0),z)*step(z,vec2(1));if(b.x*b.y>.5&&d>0.){vec2 y=clamp(z,.004,.996);n=texture(i,vec2(y.x*O.y,2.*O.x+y.y*(1.-2.*O.x))).r;E=texture(i,vec2(O.y+y.x*(1.-O.y),2.*O.x+y.y*(1.-2.*O.x))).r;E*=E;n=clamp((n-.03)/.94,0.,1.)*smoothstep(0.,.18,d*1.18-z.x);}'+
'vec3 o=P;vec3 h=Hz*vec3(p,1.);vec2 w=h.xy/h.z;h=Hd*vec3(p,1.);vec2 v=h.xy/h.z;'+
'if(m>0.){vec3 k=C*vec3(1.,p);vec3 r=max(P/k-D,0.);r=mix(vec3(dot(r,vec3(.3,.55,.15))),r,.45);r*=.46+.44*clamp(r*4.,0.,1.);o=mix(o,tas(w,min(length(w-vec2(2.55,0.)),4.4))*D/.80*k+r+.004,m);}'+
'if(n>0.)o=mix(o,tas(vec2(v.x,v.y)*.88+vec2(.12,.42),3.6)*E/.62+.012,n);c=vec4(s(o),1.);}';
function sh(t,k){var s=g.createShader(t);g.shaderSource(s,k);g.compileShader(s);if(!g.getShaderParameter(s,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(s));return s}
var P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,V));g.attachShader(P,sh(g.FRAGMENT_SHADER,F));g.linkProgram(P);g.useProgram(P);
var b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),g.STATIC_DRAW);var A=g.getAttribLocation(P,'a');g.enableVertexAttribArray(A);g.vertexAttribPointer(A,2,g.FLOAT,false,0,0);
var U=function(n){return U[n]||(U[n]=g.getUniformLocation(P,n))},an=g.getExtension('EXT_texture_filter_anisotropic'),tr=function(m){return[m[0],m[3],m[6],m[1],m[4],m[7],m[2],m[5],m[8]]};
['f','i','ta','tb'].forEach(function(n,k){g.uniform1i(U(n),k)});g.uniform4fv(U('R'),K.r);g.uniform4fv(U('S'),K.s);g.uniform2fv(U('O'),K['o'+o.tur]);g.uniformMatrix3fv(U('Hz'),false,tr(K.hz));g.uniformMatrix3fv(U('Hd'),false,tr(K.hd));g.uniformMatrix3fv(U('C'),false,[K.rc[0][0],K.rc[0][1],K.rc[0][2],K.rc[1][0],K.rc[1][1],K.rc[1][2],K.rc[2][0],K.rc[2][1],K.rc[2][2]]);
function dok(im,tas){var t=g.createTexture();g.activeTexture(g.TEXTURE7);g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);var w=tas?g.MIRRORED_REPEAT:g.CLAMP_TO_EDGE;g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,w);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,g.LINEAR);
if(tas){g.generateMipmap(g.TEXTURE_2D);if(an)g.texParameterf(g.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(8,g.getParameter(an.MAX_TEXTURE_MAX_ANISOTROPY_EXT)))}g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,tas?g.LINEAR_MIPMAP_LINEAR:g.LINEAR);return t}
function yuk(u){return new Promise(function(k,h){var i=new Image();i.onload=function(){(i.decode?i.decode().catch(function(){}):Promise.resolve()).then(function(){k(i)})};i.onerror=h;i.src=u})}
function tas(a){return T[a]&&T[a].then?T[a]:T[a]=yuk(o.yol+a+'-'+o.tur+'.webp').then(function(i){return dok(i,1)},function(){delete T[a];throw 0})}
function boyut(){var w=c.clientWidth,h=c.clientHeight;if(!w||!h)return;var d=Math.min(devicePixelRatio||1,2),s=Math.min(1,Math.sqrt(26e5/(w*h*d*d)),2100/(w*d));c.width=Math.round(w*d*s);c.height=Math.round(h*d*s);g.viewport(0,0,c.width,c.height);G=o.gor(w,h);uyan()}
function uyan(){if(!isl&&goz){isl=1;requestAnimationFrame(ciz)}}
function ciz(z){isl=0;if(!Fh||!Ih||!ad||!goz)return;var dt=Math.min(.05,(z-son)/1000||.016);son=z;var k=1-Math.exp(-dt*(o.az?99:11)),s=0;
for(var i=0;i<2;i++){var e=q[i]-p[i];if(Math.abs(e)>2e-4){p[i]+=e*k;s=1}else p[i]=q[i]}
if(tt<1){tt=Math.min(1,tt+dt/(o.az?.001:1.25));s=1}if(Math.abs(dh-du)>1e-3){du+=Math.sign(dh-du)*Math.min(Math.abs(dh-du),dt/(o.az?.001:.7));s=1}else du=dh;
g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_2D,Fh);g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,Ih);g.activeTexture(g.TEXTURE2);g.bindTexture(g.TEXTURE_2D,eski||ad.t);g.activeTexture(g.TEXTURE3);g.bindTexture(g.TEXTURE_2D,ad.t);
g.uniform4fv(U('G'),G);g.uniform2fv(U('qa'),pA);g.uniform2fv(U('qb'),p);g.uniform1f(U('ra'),rA);g.uniform1f(U('rb'),r);var y=tt<1?tt*tt*(3-2*tt)*.35+tt*.65:1;g.uniform1f(U('t'),y);g.uniform1f(U('d'),du);g.drawArrays(g.TRIANGLE_STRIP,0,4);if(s)uyan()}
function sec(a){hed=a;return tas(a).then(function(t){if(hed!==a)return;if(ad&&ad.a===a)return;var y=YR[a]||B[a]||[.35,.18,0];if(ad){YR[ad.a]=[q[0],q[1],r];eski=ad.t;pA=p.slice();rA=r;tt=0}ad={a:a,t:t};q=[y[0],y[1]];p=eski||o.az?q.slice():[y[0]+(y[0]>.4?-.34:.34),y[1]];r=y[2];son=performance.now();uyan()})}
function sik(){q[0]=Math.max(0,Math.min(L[0],q[0]));q[1]=Math.max(0,Math.min(L[1],q[1]))}
function yer(x,y){var u=G[0]+x*G[2],v=G[1]+y*G[3],m=K.hz,d=m[6]*u+m[7]*v+m[8],a=(m[0]*u+m[1]*v+m[2])/d,e=(m[3]*u+m[4]*v+m[5])/d;return{a:a,b:e,ic:d>0==(m[6]*.5+m[7]*.75+m[8]>0)&&a>-.05&&a<K.boy+.05&&e>-.08&&e<K.en+.05}}
if('IntersectionObserver' in window)new IntersectionObserver(function(e){goz=e[0].isIntersecting;if(goz){son=performance.now();uyan()}}).observe(c);
if('ResizeObserver' in window)new ResizeObserver(boyut).observe(c);else addEventListener('resize',boyut);
c.addEventListener('webglcontextlost',function(e){e.preventDefault();goz=0;o.olmadi&&o.olmadi()});
Promise.all([yuk(o.yol+'mutfak-'+o.tur+'.webp'),yuk(o.yol+'isik-'+o.tur+'.webp'),sec(o.ilk)]).then(function(x){Fh=dok(x[0]);Ih=dok(x[1]);boyut();uyan();requestAnimationFrame(function(){requestAnimationFrame(function(){o.hazir&&o.hazir()})})}).catch(function(){o.olmadi&&o.olmadi()});
return{sec:sec,on:function(a){tas(a).catch(function(){})},kaydir:function(x,y){q[0]-=x*OL;q[1]-=y*OL;sik();uyan()},don:function(){eski=ad.t;pA=p.slice();rA=r;r=1-r;tt=0;son=performance.now();uyan()},duvar:function(v){dh=v?1:0;son=performance.now();uyan()},nokta:yer,hal:function(){return{a:ad&&ad.a,p:q.map(function(v){return+v.toFixed(3)}),r:r,d:dh,t:+tt.toFixed(2),w:c.width,h:c.height}}}
}
