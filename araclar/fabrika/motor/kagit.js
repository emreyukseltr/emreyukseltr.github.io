/* Buruşuk kâğıt (WebGL2): her fiş akordeon katlarla buruşur, açılınca izleri kalır; gölgesi masaya düşer. Tuval saydamdır, masa arkada kalır.
 kagitKur({tuval,doku:[canvas…],hazir,olmadi}) -> {koy(i,{x,y,w,h,a,c,z,o}),git(i,{…},ms,gecikme,bitti),bul(x,y)->i|-1,hal(i),doku([canvas…]),boya()}
 x,y merkez (CSS px), a açı, c buruşukluk 0..1, z yükseklik px, o görünürlük; çizim sırası s (büyük üstte) */
function kagitKur(o){
var cv=o.tuval,gl=cv.getContext('webgl2',{alpha:true,premultipliedAlpha:true,antialias:true,preserveDrawingBuffer:!!window.EYTAM});if(!gl){o.olmadi&&o.olmadi();return null}
var KAT=`uniform vec2 S;uniform float K,X;uniform vec4 F[6],B;uniform float Bz;float hs(float n){return fract(sin(n*127.1+X*311.7)*43758.5453);}
vec3 kat(vec2 u,out float iz){vec2 q=(u-.5)*S;float R=length(S)*.5,z=0.;iz=0.;vec2 P=q;
for(int i=0;i<6;i++){float f=float(i),a=F[i].x,L=F[i].y,ki=clamp(K*1.5-.1*(5.-f)*(1.-K),0.,1.),th=ki*(1.02-.07*f)+.055*(1.-ki);vec2 n=vec2(cos(a),sin(a));
float s=dot(P,n),t=s/L+F[i].z;t+=.16*sin(t*2.7+F[i].w);float fr=fract(t),zg=(abs(fr-.5)-.25)*L;
float d=min(abs(fr-.5),min(fr,1.-fr))*L;iz+=smoothstep(1.5,0.,d)*(.25+.75*hs(f*3.+floor(t*2.)));
z+=zg*sin(th);P+=n*s*(cos(th)-1.)+vec2(-n.y,n.x)*zg*sin(th)*.62;}
float w=smoothstep(.45,1.,K);P=mix(P,mat2(B)*P,w);z*=mix(1.,Bz,w);float r=length(P)/(R*.42);z+=K*R*.20*(1.-min(r*r,1.6));z+=(1.-K)*S.y*.055*pow(abs(u.y-.5)*2.,3.);return vec3(P,z+K*R*.16);}`;
var V='#version 300 es\nin vec2 p;out vec2 u;out float hz;uniform vec2 C;uniform vec4 T;uniform vec4 G;'+KAT+`
void main(){float iz;u=p;vec3 q=kat(p,iz);hz=q.z;float z=max(q.z,0.)+T.w;float c=cos(T.z),s=sin(T.z);vec2 w=vec2(c*q.x-s*q.y,s*q.x+c*q.y);
if(G.x>.5)w+=z*vec2(.46,.52)+G.yz*(3.+z*.16)+vec2(1.5,2.);else w*=1.+z/1500.;w+=T.xy;
gl_Position=vec4(w/C*vec2(2.,-2.)+vec2(-1.,1.),G.x>.5?G.w:clamp(-q.z/900.,-.95,.95),1.);}`;
var F='#version 300 es\nprecision highp float;in vec2 u;in float hz;out vec4 O;uniform sampler2D R;uniform vec4 T,G;uniform float A;uniform vec2 C;'+KAT+`
void main(){if(G.x>.5){O=vec4(0.,0.,0.,A);return;}
float iz,j;vec3 a=kat(u,iz),bx=kat(u+vec2(.8/S.x,0.),j),by=kat(u+vec2(0.,.8/S.y),j);vec3 n=normalize(cross(bx-a,by-a));if(n.z<0.)n=-n;
float c=cos(T.z),s=sin(T.z);n.xy=vec2(c*n.x-s*n.y,s*n.x+c*n.y);
vec3 L=normalize(vec3(-.56,-.60,.62));float d=max(dot(n,L),0.),e=max(dot(n,normalize(vec3(.6,-.35,.72))),0.);
vec3 t=texture(R,u).rgb;t=mix(t,vec3(.97,.965,.95),clamp(iz,0.,1.)*.42);
float H=length(S)*.5,ao=mix(1.,smoothstep(-.10,.40,a.z/H)*.62+.40,K);
vec2 g=gl_FragCoord.xy/vec2(textureSize(R,0));vec3 r=t*ao*(vec3(.30,.325,.365)+vec3(1.04,.955,.82)*d*1.04+vec3(.10,.13,.18)*e);
r+=pow(max(dot(n,normalize(L+vec3(0.,0.,1.))),0.),30.)*vec3(.07,.065,.055);
r*=mix(1.05,.86,clamp(length((T.xy-C*vec2(.12,.05))/C)*.85,0.,1.));O=vec4(pow(clamp(r,0.,1.),vec3(1.04)),1.)*A;}`;
function sh(t,s){var x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(x));return x}
var P,U={};try{P=gl.createProgram();gl.attachShader(P,sh(gl.VERTEX_SHADER,V));gl.attachShader(P,sh(gl.FRAGMENT_SHADER,F));gl.bindAttribLocation(P,0,'p');gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(P))}catch(e){window.EYHATA=e.message;o.olmadi&&o.olmadi();return null}
gl.useProgram(P);['S','K','X','F','B','Bz','C','T','G','R','A'].forEach(function(k){U[k]=gl.getUniformLocation(P,k)});
function ag(nx,ny){var v=[],e=[],i,j;for(j=0;j<=ny;j++)for(i=0;i<=nx;i++)v.push(i/nx,j/ny);for(j=0;j<ny;j++)for(i=0;i<nx;i++){var a=j*(nx+1)+i,b=a+nx+1;e.push(a,b,a+1,a+1,b,b+1)}var A=gl.createVertexArray();gl.bindVertexArray(A);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(e),gl.STATIC_DRAW);return{a:A,n:e.length}}
var M=ag(72,128),N=ag(26,46),ext=gl.getExtension('EXT_texture_filter_anisotropic'),W=0,H=0,raf=0,gor=1,Q=[],son=0;
var TX=o.doku.map(function(k){var t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,k);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);if(ext)gl.texParameterf(gl.TEXTURE_2D,ext.TEXTURE_MAX_ANISOTROPY_EXT,8);return t});
var L=o.doku.map(function(k,i){return{x:0,y:0,w:200,h:380,a:0,c:1,z:0,o:1,s:i,t:i*1.37+.6}});
function kur(k){var a=k.t*977+13,rn=function(){a=(a*16807+11)%2147483647;return a/2147483647},i,f=[];a=Math.floor(a);for(i=0;i<8;i++)rn();for(i=0;i<6;i++)f.push((i%3<2?1.5708:0)+(rn()-.5)*1.5,(.98-.13*i)*(.8+.4*rn()),rn(),rn()*6.28);k.f=f}
function olc(k){var f=k.f,F=new Float32Array(24),i,j,m,xx=0,yy=0,xy=0,zz=0,n=0,sx=0,sy=0,sz=0,N=[];for(i=0;i<24;i++)F[i]=i%4==1?f[i]*k.w:f[i];k.F=F;for(i=0;i<=14;i++)for(j=0;j<=26;j++){var x=(i/14-.5)*k.w,y=(j/26-.5)*k.h,z=0;for(m=0;m<6;m++){var c=Math.cos(F[m*4]),s=Math.sin(F[m*4]),L=F[m*4+1],th=1.02-.07*m,q=x*c+y*s,t=q/L+F[m*4+2];t+=.16*Math.sin(t*2.7+F[m*4+3]);var g=(Math.abs(t-Math.floor(t)-.5)-.25)*L,e=Math.sin(th);z+=g*e;x+=c*q*(Math.cos(th)-1)-s*g*e*.62;y+=s*q*(Math.cos(th)-1)+c*g*e*.62}N.push([x,y,z]);sx+=x;sy+=y;sz+=z;n++}
sx/=n;sy/=n;sz/=n;N.forEach(function(p){var a=p[0]-sx,b=p[1]-sy;xx+=a*a;yy+=b*b;xy+=a*b;zz+=(p[2]-sz)*(p[2]-sz)});xx/=n;yy/=n;xy/=n;zz/=n;var o=Math.atan2(2*xy,xx-yy)/2,c=Math.cos(o),s=Math.sin(o),l1=xx*c*c+2*xy*c*s+yy*s*s,l2=xx*s*s-2*xy*c*s+yy*c*c,h=Math.hypot(k.w,k.h)*.105,a=h/Math.sqrt(l1),b=h/Math.sqrt(l2);k.B=[a*c*c+b*s*s,(a-b)*c*s,(a-b)*c*s,a*s*s+b*c*c];k.Bz=h*.85/Math.sqrt(zz);k.olcu=k.w+'x'+k.h}
L.forEach(kur);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LESS);
function boyut(){var r=cv.getBoundingClientRect(),w=r.width,h=r.height;if(!w||!h)return;W=w;H=h;var d=Math.min(devicePixelRatio||1,2);d=Math.min(d,Math.sqrt(3.2e6/(w*h)));var a=Math.round(w*d),b=Math.round(h*d);if(cv.width!=a||cv.height!=b){cv.width=a;cv.height=b}uyan()}
function ciz(){gl.viewport(0,0,cv.width,cv.height);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.uniform2f(U.C,W,H);
L.slice().sort(function(a,b){return a.s-b.s}).forEach(function(k){if(k.o<.01)return;if(k.olcu!=k.w+'x'+k.h)olc(k);gl.uniform4fv(U.F,k.F);gl.uniform4fv(U.B,k.B);gl.uniform1f(U.Bz,k.Bz);gl.uniform2f(U.S,k.w,k.h);gl.uniform1f(U.K,k.c);gl.uniform1f(U.X,k.t);gl.uniform4f(U.T,k.x,k.y,k.a,k.z);
gl.bindVertexArray(N.a);gl.clear(gl.DEPTH_BUFFER_BIT);for(var i=0;i<9;i++){var a=i*2.4,r=Math.sqrt(i/9);gl.uniform4f(U.G,1,Math.cos(a)*r,Math.sin(a)*r,.9-i*.1);gl.uniform1f(U.A,.085*k.o);gl.drawElements(gl.TRIANGLES,N.n,gl.UNSIGNED_SHORT,0)}
gl.clear(gl.DEPTH_BUFFER_BIT);gl.bindVertexArray(M.a);gl.uniform4f(U.G,0,0,0,0);gl.uniform1f(U.A,k.o);gl.bindTexture(gl.TEXTURE_2D,TX[L.indexOf(k)]);gl.drawElements(gl.TRIANGLES,M.n,gl.UNSIGNED_SHORT,0)})}
function kare(z){raf=0;if(!gor||!W)return;var dt=Math.min(50,z-son||16);son=z;Q=Q.filter(function(q){q.g-=dt;if(q.g>0)return true;if(!q.b){q.b={};for(var k in q.h)q.b[k]=q.k[k]}q.t+=dt;var u=Math.min(1,q.t/q.m),e=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;for(var k in q.h)q.k[k]=q.b[k]+(q.h[k]-q.b[k])*e;if(u==1){q.f&&setTimeout(q.f,0);return false}return true});ciz();if(Q.length)uyan()}
function uyan(){if(!raf&&gor)raf=requestAnimationFrame(kare)}
var X={koy:function(i,h){Q=Q.filter(function(q){return q.k!=L[i]});for(var k in h)L[i][k]=h[k];uyan()},git:function(i,h,m,g,f){Q=Q.filter(function(q){return q.k!=L[i]});Q.push({k:L[i],h:h,m:Math.max(1,m),g:g||0,t:0,f:f});son=performance.now();uyan()},bul:function(x,y){var b=-1,bs=-1e9;L.forEach(function(k,i){var kk=k.c>.5?.36:1,c=Math.cos(-k.a),s=Math.sin(-k.a),dx=x-k.x,dy=y-k.y,u=c*dx-s*dy,v=s*dx+c*dy,rx=Math.max(k.w*.5*kk,34),ry=Math.max(k.h*.5*kk*(k.c>.5?.8:1),34);if(k.o>.5&&Math.abs(u)<rx&&Math.abs(v)<ry&&k.s>bs){b=i;bs=k.s}});return b},hal:function(i){return L[i]},doku:function(a){a.forEach(function(k,i){gl.bindTexture(gl.TEXTURE_2D,TX[i]);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,k);gl.generateMipmap(gl.TEXTURE_2D)});uyan()},boya:uyan,boyut:boyut};
new ResizeObserver(boyut).observe(cv);new IntersectionObserver(function(e){gor=e[e.length-1].isIntersecting;if(gor)uyan()}).observe(cv);
cv.addEventListener('webglcontextlost',function(e){e.preventDefault();o.olmadi&&o.olmadi()});boyut();o.hazir&&setTimeout(o.hazir,0);return X}
