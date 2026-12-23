/* derinlikli fotoğraf: tek fotoğraf + derinlik haritası (açık = yakın); fare, telefonun eğimi ve kaydırmayla bakış açısı değişir. WebGL yoksa fotoğraf kalır */
function derin(img,harita,o){o=o||{};var guc=o.guc||.03,odak=o.odak==null?.45:o.odak;
 if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 var c=D.createElement('canvas'),g=c.getContext('webgl',{alpha:false,antialias:false});if(!g)return;
 var h=new Image(),f=new Image(),n=2;h.onload=f.onload=function(){--n||bas()};
 function yuk(){h.src=harita;f.src=img.currentSrc||img.src}
 if(img.complete&&img.naturalWidth)('requestIdleCallback' in window?requestIdleCallback:setTimeout)(yuk,{timeout:1500});else img.addEventListener('load',yuk,{once:true});
 function sh(t,s){var x=g.createShader(t);g.shaderSource(x,s);g.compileShader(x);return x}
 function dok(i,b){var t=g.createTexture();g.activeTexture(g.TEXTURE0+b);g.bindTexture(g.TEXTURE_2D,t);[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]].forEach(function(p){g.texParameteri(g.TEXTURE_2D,p[0],p[1])});g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,1);g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,i)}
 function bas(){var p=g.createProgram();
  g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 a;varying vec2 v;uniform vec4 k;void main(){v=(a*.5+.5)*k.xy+k.zw;gl_Position=vec4(a,0.,1.);}'));
  g.attachShader(p,sh(g.FRAGMENT_SHADER,'precision mediump float;varying vec2 v;uniform sampler2D f,h;uniform vec2 m;uniform float o;void main(){vec2 s=m/12.;vec2 u=v+m*(1.-o);float z=1.;for(int i=0;i<13;i++){float d=texture2D(h,u).r;if(d>=z)break;u-=s;z-=1./12.;}float d1=texture2D(h,u).r,d0=texture2D(h,u+s).r;float e=(d1-z)/max(.001,(d1-z)+(z+1./12.-d0));u+=s*clamp(e,0.,1.);gl_FragColor=vec4(texture2D(f,u).rgb,1.);}'));
  g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))return;g.useProgram(p);
  var b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(p,0,'a');var la=g.getAttribLocation(p,'a');g.enableVertexAttribArray(la);g.vertexAttribPointer(la,2,g.FLOAT,false,0,0);
  dok(f,0);dok(h,1);g.uniform1i(g.getUniformLocation(p,'f'),0);g.uniform1i(g.getUniformLocation(p,'h'),1);g.uniform1f(g.getUniformLocation(p,'o'),odak);
  var K=g.getUniformLocation(p,'k'),M=g.getUniformLocation(p,'m'),as=1;
  c.setAttribute('aria-hidden','true');c.style.cssText='position:absolute;inset:0;width:100%;height:100%;opacity:0;transition:opacity .5s;pointer-events:none';img.parentNode.insertBefore(c,img.nextSibling);
  function boy(){var W=c.clientWidth,H=c.clientHeight;if(!W||!H)return;var r=Math.min(devicePixelRatio||1,Math.sqrt((innerWidth<800?7e5:1.5e6)/(W*H)),2);c.width=W*r|0;c.height=H*r|0;g.viewport(0,0,c.width,c.height);
   var ia=f.naturalWidth/f.naturalHeight,ca=W/H,sx=1,sy=1;if(ca>ia)sy=ia/ca;else sx=ca/ia;var z=1-guc*2.2;sx*=z;sy*=z;var op=(getComputedStyle(img).objectPosition||'50% 50%').split(' ').map(parseFloat);as=ca;
   g.uniform4f(K,sx,sy,(1-sx)*(isNaN(op[0])?50:op[0])/100,(1-sy)*(1-(isNaN(op[1])?50:op[1])/100));kirli=1}
  var hx=0,hy=0,x=0,y=0,gor=false,kirli=1,el=0,t0=performance.now(),kare=0;
  boy();addEventListener('resize',boy);
  addEventListener('pointermove',function(e){if(e.pointerType=='touch')return;hx=(e.clientX/innerWidth-.5)*2;hy=(e.clientY/innerHeight-.5)*2;el=performance.now()},{passive:true});
  if('DeviceOrientationEvent' in window&&matchMedia('(pointer:coarse)').matches){var b0=null;addEventListener('deviceorientation',function(e){if(e.beta==null)return;if(b0==null)b0=e.beta;b0+=(e.beta-b0)*.01;hx=Math.max(-1,Math.min(1,e.gamma/22));hy=Math.max(-1,Math.min(1,(e.beta-b0)/22));el=performance.now()},{passive:true})}
  new IntersectionObserver(function(e){var v=e[e.length-1].isIntersecting;if(v&&!gor){gor=true;requestAnimationFrame(ciz)}gor=v}).observe(c);
  function ciz(t){if(!gor)return;requestAnimationFrame(ciz);if(document.hidden)return;var bos=t-el>2500;if(bos&&(++kare&1))return;
   var qx=hx,qy=hy;if(bos){var s=(t-t0)/1000;qx=Math.sin(s*.42)*.75;qy=Math.cos(s*.31)*.5}
   x+=(qx-x)*.055;y+=(qy-y)*.055;var r=c.getBoundingClientRect(),k=(r.top+r.height/2-innerHeight/2)/innerHeight;
   g.uniform2f(M,-x*guc,(y+k*(o.kay||.6))*guc*Math.min(as,1.6));g.drawArrays(g.TRIANGLES,0,3);if(kirli){kirli=0;c.style.opacity=1}}
 }}
