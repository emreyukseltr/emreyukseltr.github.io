/* tabela: gerçek cephe fotoğrafına yazılan adı üç boyutlu harf olarak takar, gündüzden akşama alır (WebGL2).
   Kamera ve ışık haritaları uret/tabela_isik.py'den. Birim cm, başlangıç panonun sağ alt köşesi.
   tabelaKur({tuval,yol,tur,F:[x,y,w,h],gor(w,h)->[x,y,w,h],az,hazir,olmadi,degis(e)}) -> yaz({metin,font,mono,boy,tip,renk}) aksam(e,hiz) foto(w,h,[x,y,w,h],e) hal() */
function tabelaKur(o){
var c=o.tuval,g=c.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'high-performance'});if(!g||!g.getExtension('OES_texture_float_linear')&&!g.getExtension('EXT_color_buffer_half_float')&&0){o.olmadi&&o.olmadi();return null}
var CM=[270.65,-130.15,836.39],M=[.0002735,0,-.0001083,-.0000107,-.0002927,-.0000271,-.6326591,.4735481,-.7796999],A=[-470,-90,540,290],GW=270,GH=145,EN=372,OR=-197,
G=[0,0,2048,2560],B=[0,0,1,1],T=[0,0],S={metin:'',font:'sans-serif',mono:0,boy:34,tip:0,renk:[1,.9,.75]},gb=0,ge=0,e=0,eh=0,hz=0,on=0,yn=null,isl=0,goz=1,son=0,hazir=0,W3=[0,0,0],kal=1,dt=[],ta=0;
var V='#version 300 es\nin vec2 a;out vec2 u;void main(){u=vec2(a.x,1.-a.y);gl_Position=vec4(a*2.-1.,0,1);}',
F='#version 300 es\nprecision highp float;in vec2 u;out vec4 c;uniform sampler2D f,s,k,t,b;uniform vec4 G,Fr,B,A;uniform mat3 M;uniform vec3 C,L,W;uniform vec2 T;uniform float e,on,px;uniform int ti,mo;'+
'vec3 li(vec3 v){return mix(v/12.92,pow((v+.055)/1.055,vec3(2.4)),step(.04045,v));}vec3 sr(vec3 v){v=clamp(v,0.,1.);return mix(v*12.92,1.055*pow(v,vec3(1./2.4))-.055,step(.0031308,v));}'+
'float sd(vec2 w){vec2 q=(w-B.xy)/B.zw,z=clamp(q,vec2(0),vec2(1));return texture(t,vec2(z.x,1.-z.y)).r+length((q-z)*B.zw);}'+
'vec4 gl(vec2 w){vec2 q=(w-A.xy)/A.zw;vec4 v=texture(b,vec2(q.x,1.-q.y));vec2 m=smoothstep(vec2(0),vec2(.06),q)*smoothstep(vec2(1),vec2(.94),q);return v*v*m.x*m.y;}'+
'vec2 ny(vec2 w){vec2 h=vec2(.35,0);vec2 n=vec2(sd(w+h)-sd(w-h),sd(w+h.yx)-sd(w-h.yx));return n/max(length(n),1e-4);}'+
'float hs(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}'+
'float fi(vec2 w){float y=w.y*7.;return mix(hs(vec2(floor(y),1.)),hs(vec2(floor(y)+1.,1.)),smoothstep(0.,1.,fract(y)));}'+
'vec3 mt(vec3 al,vec2 w,vec3 am){float y=(w.y-B.y)/B.w,q=.46+.34*smoothstep(.1,.95,y)+.22*exp(-pow((y-.34+w.x*.0009)*7.,2.))+.07*(fi(w)-.5);return al*q*am;}'+
'void main(){vec2 p=G.xy+u*G.zw;vec3 P=li(texture(f,(p-Fr.xy)/Fr.zw).rgb);vec2 q=p/vec2(2048.,2560.);vec3 I=texture(s,q).rgb,K=texture(k,q).rgb;I*=I;K.g*=K.g;'+
'vec3 D=M*vec3(p,1.);vec2 r=D.xy/D.z;float zf=T.x+T.y;vec2 w0=C.xy-r*C.z,wb=w0+r*T.x,wf=w0+r*zf;'+
'vec3 ge=mix(vec3(1.),vec3(.075,.105,.185),e);float si=on*mix(.10,1.,e),ic=smoothstep(.12,.7,e);'+
'vec3 ak=ge+vec3(1.55,1.02,.60)*K.r*ic*1.15+vec3(1.,.62,.30)*K.g*ic*.95;'+
'vec4 g0=gl(w0),gu=gl(w0+vec2(-1.5,.55*zf+1.));float go=1.-(ti==2?.16:.55)*clamp(gu.r*1.15,0.,1.)*(1.-.55*e);ak*=mix(1.,go,K.b);'+
'vec3 LL=L;float ha=ti==0?g0.r*.10+g0.g*.30+g0.b*.35:ti==1?g0.r*3.4+g0.g*4.2+g0.b*2.4:ti==2?g0.r*1.7+g0.g*1.9+g0.b*1.3:0.;'+
'float iz=dot(I,W);ak+=LL*si*(ha*K.b+iz*(ti==0?.42:ti==1?.34:ti==2?.50:0.)*(1.-K.b));vec3 o=P*ak;'+
/* harfler */
'if(ti==2){float rr=mo==1?1.:.95;vec2 wy=w0-r*(-zf);float ay=sd(wy);vec2 w=w0+r*(T.x+rr);float x=sd(w),ds=mo==1?x:abs(x+rr*1.15)-rr,pr=mo==1?clamp(-x/1.05,0.,1.):clamp(-ds/rr,0.,1.),a=clamp(.5-ds/px,0.,1.);'+
'float yd=mo==1?ay:abs(ay+rr*1.15)-rr;o+=LL*si*.05*clamp(.5-yd/2.4,0.,1.)*K.b;'+
'vec3 so=mix(vec3(.80,.79,.77),LL,.22)*(.42+.55*sqrt(pr))*ge+.05*ge,ya=mix(LL*1.25,vec3(1.35)*mix(vec3(1.),LL,.12),smoothstep(.10,.85,pr));o=mix(o,so*(1.-on)+ya*on*mix(.62,1.,e)+so*on*.4*(1.-e),a);}'+
'else{vec2 dr=wb-wf;float ln=length(dr),x0=sd(wf),y=0.,mn=x0;vec2 dd=dr/max(ln,1e-4);if(x0>0.){for(int i=0;i<22;i++){float z=sd(wf+dd*y);mn=min(mn,z);if(z<.04||y>ln)break;y+=max(z,.06);}}'+
'float af=clamp(.5-x0/px,0.,1.),as=x0>0.&&y<=ln?clamp(.5-(mn-.04)/px,0.,1.):0.;vec2 ws=wf+dd*min(y,ln),n=ny(ws);float dz=1.-min(y,ln)/ln;'+
'vec3 yn=ti==0?mix(vec3(.62),L,.55)*.62:ti==1?vec3(.50,.51,.53):vec3(.72,.47,.17);float is=.34+.40*max(n.y,0.)+.20*max(n.x,0.)+.06*dz;'+
'vec3 k1=yn*is*ge;k1+=yn*(ti==1?LL*si*.75*exp(-dz*2.2):vec3(0.))+yn*ti0(0.);'+
'vec3 k2;if(ti==0){float kn=smoothstep(-.95,-.55,-abs(x0+.0)-0.)*step(-1.2,x0);vec3 so=mix(L,vec3(.9),.015)*(.80+.10*clamp((wf.y-B.y)/B.w,0.,1.))*ge+.012*ge;vec3 ya=mix(L*1.15,vec3(1.1),.012+.075*smoothstep(-1.,-6.,x0))*(1.-.22*exp(min(x0,0.)*.55));k2=mix(so,ya*mix(.86,1.,e)+so*.25*(1.-e),on);k2=mix(k2,yn*.9*ge+L*on*si*.12,smoothstep(-.85,-.45,x0));}'+
'else{vec3 al=ti==1?vec3(.60,.61,.63)*mix(1.,.5,e):vec3(.93,.64,.25);vec2 nn=ny(wf);float bv=smoothstep(-.7,-.1,x0);k2=mt(al,wf,ge)*(1.+bv*(nn.y*.55-nn.x*.15))+al*vec3(1.,.72,.42)*K.g*ic*.05+al*ge*e*.25;}'+
'o=mix(o,k1,as);o=mix(o,k2,af);}'+
'vec4 gg=gl(wf);o+=L*on*mix(.05,1.,e)*(ti==0?gg.g*.05+gg.b*.16+gg.a*.13:ti==1?gg.b*.08+gg.a*.08:ti==2?gg.g*.10+gg.b*.14+gg.a*.10:0.);'+
'o=mix(o,.72+.28*(1.-exp(-(o-.72)/.28)),step(.72,o));vec3 y=sr(o);c=vec4(y+(hs(gl_FragCoord.xy)-.5)/200.,1.);}';
F=F.replace('+yn*ti0(0.)','');
function sh(y,k){var s=g.createShader(y);g.shaderSource(s,k);g.compileShader(s);if(!g.getShaderParameter(s,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(s));return s}
var P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,V));g.attachShader(P,sh(g.FRAGMENT_SHADER,F));g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS))throw Error(g.getProgramInfoLog(P));g.useProgram(P);
var bf=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,bf);g.bufferData(g.ARRAY_BUFFER,new Float32Array([0,0,1,0,0,1,1,1]),g.STATIC_DRAW);var at=g.getAttribLocation(P,'a');g.enableVertexAttribArray(at);g.vertexAttribPointer(at,2,g.FLOAT,false,0,0);
var U=function(n){return U[n]||(U[n]=g.getUniformLocation(P,n))};['f','s','k','t','b'].forEach(function(n,i){g.uniform1i(U(n),i)});g.uniformMatrix3fv(U('M'),false,M);g.uniform3fv(U('C'),CM);g.uniform4fv(U('Fr'),o.F);g.uniform4fv(U('A'),A);
function dok(i){var t=g.createTexture();g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,t);[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_MIN_FILTER,g.LINEAR]].forEach(function(x){g.texParameteri(g.TEXTURE_2D,x[0],x[1])});return t}
[0,1,2,3,4].forEach(dok);
function resim(i,u){return new Promise(function(k,h){var m=new Image();m.onload=function(){(m.decode?m.decode().catch(function(){}):Promise.resolve()).then(function(){g.activeTexture(g.TEXTURE0+i);g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,m);if(!i){g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR)}k()})};m.onerror=h;m.src=u})}
/* yazı -> uzaklık alanı (Felzenszwalb) */
var tv=document.createElement('canvas'),tx=tv.getContext('2d',{willReadFrequently:true});
function edt(d,w,h){var n=Math.max(w,h),f=new Float32Array(n),v=new Uint16Array(n),z=new Float32Array(n+1),x,y;function bir(b,s,n){v[0]=0;z[0]=-1e20;z[1]=1e20;for(var q=0;q<n;q++)f[q]=d[b+q*s];for(var q=1,k=0,p=0;q<n;q++){do{var r=v[k];p=(f[q]-f[r]+q*q-r*r)/(q-r)/2}while(p<=z[k]&&--k>-1);k++;v[k]=q;z[k]=p;z[k+1]=1e20}for(var q=0,k=0;q<n;q++){while(z[k+1]<q)k++;var r=v[k];d[b+q*s]=f[r]+(q-r)*(q-r)}}
for(x=0;x<w;x++)bir(x,w,h);for(y=0;y<h;y++)bir(y*w,1,w)}
function yazi(){var m=S.metin||' ',k=o.tur=='m'?3:4,f0=100;tx.font=S.font.replace('%',f0+'px');var hh=tx.measureText('H').actualBoundingBoxAscent||70,q=tx.measureText(m),en=(q.actualBoundingBoxRight+q.actualBoundingBoxLeft)/hh,yu=q.actualBoundingBoxAscent/hh,as=q.actualBoundingBoxDescent/hh;
gb=Math.min(S.boy,EN/Math.max(en,.2),86/Math.max(yu+as,.2));ge=en*gb;var fp=f0*gb*k/hh,pay=6,w=Math.ceil((ge+pay*2)*k),h=Math.ceil(((yu+as)*gb+pay*2)*k);tv.width=w;tv.height=h;tx.font=S.font.replace('%',fp+'px');tx.fillStyle='#fff';q=tx.measureText(m);tx.fillText(m,pay*k+q.actualBoundingBoxLeft,pay*k+q.actualBoundingBoxAscent);
var a=tx.getImageData(0,0,w,h).data,n=w*h,di=new Float32Array(n),ic=new Float32Array(n),i,v,x,y;for(i=0;i<n;i++){v=a[i*4+3]/255;if(v==0){di[i]=1e20;ic[i]=0}else if(v==1){di[i]=0;ic[i]=1e20}else{var t=.5-v;di[i]=t>0?t*t:0;ic[i]=t<0?t*t:0}}
edt(di,w,h);edt(ic,w,h);var s=new Float32Array(n);for(i=0;i<n;i++)s[i]=(Math.sqrt(di[i])-Math.sqrt(ic[i]))/k;
g.activeTexture(g.TEXTURE3);g.pixelStorei(g.UNPACK_ALIGNMENT,4);g.texImage2D(g.TEXTURE_2D,0,g.R16F,w,h,0,g.RED,g.FLOAT,s);
var or=46+(yu>1.25||as>.18?(as-(yu-1)*.55)*gb*.5:0),y0=or-gb/2-as*gb-pay;y0=Math.max(2-pay,Math.min(y0,95-h/k+pay));B=[OR-w/k/2,y0,w/k,h/k];
/* parıltı */var gr=new Float32Array(GW*GH),hu=k*2,wt=[0,0,0],top=0,cx,cy;for(y=0;y<h;y++){cy=Math.floor((A[1]+A[3]-(B[1]+B[3]-y/k))/2);if(cy<0||cy>=GH)continue;for(x=0;x<w;x++){v=a[(y*w+x)*4+3];if(!v)continue;cx=Math.floor((B[0]+x/k-A[0])/2);if(cx<0||cx>=GW)continue;v/=255*hu*hu;gr[cy*GW+cx]+=v;var X=B[0]+x/k;wt[X<-262?0:X<-132?1:2]+=v;top+=v}}
var px=new Uint8Array(GW*GH*4),b=gr;[1,3,8,21].forEach(function(r,j){var z=Float32Array.from(b);for(var t=0;t<3;t++){kut(z,GW,GH,r,1);kut(z,GW,GH,r,0)}for(var i=0;i<z.length;i++)px[i*4+j]=Math.min(255,Math.sqrt(Math.max(0,z[i]))*255+.5)});
g.activeTexture(g.TEXTURE4);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,GW,GH,0,g.RGBA,g.UNSIGNED_BYTE,px);var ol=S.tip==2?.7:1;W3=wt.map(function(v){return v/420*ol})}
function kut(a,w,h,r,yat){var n=yat?w:h,m=yat?h:w,s=yat?1:w,q=yat?w:1,t=new Float32Array(n),d=2*r+1;for(var j=0;j<m;j++){var b=j*q,top=0,i;for(i=0;i<=r&&i<n;i++)top+=a[b+i*s];for(i=0;i<n;i++){t[i]=top/d;if(i+r+1<n)top+=a[b+(i+r+1)*s];if(i-r>=0)top-=a[b+(i-r)*s]}for(i=0;i<n;i++)a[b+i*s]=t[i]}}
function boyut(){var w=c.clientWidth,h=c.clientHeight;if(!w||!h)return;var d=Math.min(devicePixelRatio||1,2)*kal,s=Math.min(1,Math.sqrt(24e5/(w*h*d*d)));c.width=Math.max(2,Math.round(w*d*s));c.height=Math.max(2,Math.round(h*d*s));G=o.gor(w,h);uyan()}
function uyan(){if(!isl&&goz){isl=1;requestAnimationFrame(kare)}}
function bas(w,h,gg,ev,yk){g.viewport(0,0,w,h);g.uniform4fv(U('G'),gg);g.uniform4fv(U('B'),B);g.uniform3fv(U('W'),W3);g.uniform3fv(U('L'),S.renk);g.uniform1i(U('ti'),S.tip);g.uniform1i(U('mo'),S.mono?1:0);g.uniform2fv(U('T'),[[1,9],[4,5],[2.5,2],[.6,2.6]][S.tip]);g.uniform1f(U('e'),ev);g.uniform1f(U('on'),S.tip==3?0:yk);g.uniform1f(U('px'),gg[2]/w*.262);g.drawArrays(g.TRIANGLE_STRIP,0,4)}
var KIR=[[0,0],[.06,.9],[.12,.1],[.2,.15],[.26,1],[.34,.25],[.4,.3],[.46,1],[.52,.7],[.6,1]],LED=[[0,0],[.35,1]];
function yanma(d){if(yn){ta+=d;var K=S.tip==2?KIR:LED,i=0;while(i<K.length-1&&K[i+1][0]<=ta)i++;var a=K[i],b=K[Math.min(i+1,K.length-1)];on=b==a?a[1]:a[1]+(b[1]-a[1])*Math.min(1,(ta-a[0])/(b[0]-a[0]));if(ta>=K[K.length-1][0]){on=1;yn=0}return 1}return 0}
function kare(z){isl=0;if(!hazir||!goz)return;var d=Math.min(.05,(z-son)/1000||.016),s=0;son=z;if(Math.abs(eh-e)>1e-4){var x=eh-e;e+=hz<0?x:hz>0?Math.sign(x)*Math.min(Math.abs(x),hz*d):x*(1-Math.exp(-d*10));if(Math.abs(eh-e)<=1e-4)e=eh;s=1;o.degis&&o.degis(e)}
if(e>.40&&on==0&&!yn){if(hz<0||o.az){on=1}else{yn=1;ta=0}}if(e<.34&&(on||yn)){on=0;yn=0;s=1}if(yanma(d))s=1;
bas(c.width,c.height,G,e,on);if(s&&!o.az){dt.push(d);if(dt.length>14){dt.sort(function(a,b){return a-b});if(dt[7]>.034&&kal>.55){kal*=.82;boyut()}dt=[]}}if(s)uyan()}
if('IntersectionObserver' in window)new IntersectionObserver(function(x){goz=x[0].isIntersecting;if(goz){son=performance.now();uyan()}}).observe(c);
if('ResizeObserver' in window)new ResizeObserver(boyut).observe(c);else addEventListener('resize',boyut);
c.addEventListener('webglcontextlost',function(x){x.preventDefault();goz=0;hazir=0;o.olmadi&&o.olmadi()});
Promise.all([resim(0,o.yol+'cephe-'+o.tur+'.webp'),resim(1,o.yol+'isik.webp'),resim(2,o.yol+'maske.webp')]).then(function(){hazir=1;yazi();boyut();uyan();requestAnimationFrame(function(){requestAnimationFrame(function(){o.hazir&&o.hazir()})})}).catch(function(x){o.olmadi&&o.olmadi(x)});
return{yaz:function(n){for(var a in n)S[a]=n[a];if(hazir)yazi();else{}if(n.tip!=null&&e>.4&&!o.az&&hazir){on=0;yn=0}uyan()},aksam:function(v,h){eh=v;hz=h||0;son=performance.now();uyan()},foto:function(w,h,gg,ev){if(!hazir)return'';var a=c.width,b=c.height;c.width=w;c.height=h;bas(w,h,gg,ev,ev>.4?1:0);var u=c.toDataURL('image/webp',.86);c.width=a;c.height=b;bas(a,b,G,e,on);return u},hal:function(){return{e:e,on:on,boy:gb,en:ge,isl:isl,w:c.width,h:c.height,kal:kal,B:B}}}
}
