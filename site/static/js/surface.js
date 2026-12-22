/* Tayland Tiles — döşenmiş yüzey çizicisi (WebGL).
   Anasayfadaki sırlı duvar ve ürün sayfasındaki döşeme önizleyici aynı çiziciyi kullanır.
   Yalnızca gerektiğinde çizer; ekran kartı yoksa sayfa sabit görselle kalır. */
(function () {
  'use strict';

  var TEPE = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';

  // Döşeme: karoların yeri ve dokusu. room.js de bu parçayı kullanır. Uzunluk birimi cm; y yukarı.
  var ORTAK = [
    'precision highp float;',
    'uniform vec2 uKaro,uKok;',
    'uniform float uDerz,uDesen,uDokuCm,uDokuKare;',

    'float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}',
    'vec2 h2(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.xx+q.yz)*q.zy);}',
    // değer gürültüsü ve türevi: xy = eğim, z = değer
    'vec3 gur(vec2 x){vec2 i=floor(x),f=x-i,u=f*f*f*(f*(f*6.-15.)+10.),d=30.*f*f*(f*(f-2.)+1.);',
    'float a=h1(i),b=h1(i+vec2(1,0)),c=h1(i+vec2(0,1)),e=h1(i+vec2(1,1));',
    'return vec3(d*(vec2(b-a,c-a)+(a-b-c+e)*u.yx),mix(mix(a,b,u.x),mix(c,e,u.x),u.y));}',
    'vec3 dogru(vec3 c){return pow(c,vec3(2.2));}',

    // Khronos PBR Neutral: ürün rengini koruyan ton eşleme
    'vec3 ton(vec3 c){float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));',
    'if(p<.76)return c;float d=.24,n=1.-d*d/(p+d-.76);c*=n/p;float g=1.-1./(.15*(p-n)+1.);return mix(c,vec3(n),g);}',

    // döşeme düzeni: karo kimliği, karo içi konum, yarı boyut, dönme
    'void dose(vec2 p,out vec2 no,out vec2 q,out vec2 yari,out mat2 R){',
    'R=mat2(1.);vec2 k=uKaro;',
    'if(uDesen>2.5&&uDesen<3.5){R=mat2(0.,1.,-1.,0.);p=p*R;}',                       // dikey
    'if(uDesen>3.5){R=mat2(.70711,.70711,-.70711,.70711);p=p*R;}',                   // çapraz, balıksırtı
    'if(uDesen>4.5){',                                                               // balıksırtı
    'float b=min(k.x,k.y)+uDerz,n=floor(max(k.x,k.y)/min(k.x,k.y)+.5);vec2 h=floor(p/b);float m=mod(h.x-h.y,2.*n);',
    'float uz=n*b-uDerz;',
    'if(m<n){vec2 s=vec2(h.x-m,h.y);no=s+vec2(.5,.13);yari=vec2(uz,b-uDerz)*.5;q=p-(s*b+vec2(n*b,b)*.5);}',
    'else{vec2 s=vec2(h.x,h.y-(2.*n-1.-m));no=s+vec2(.17,.71);yari=vec2(uz,b-uDerz)*.5;vec2 t=p-(s*b+vec2(b,n*b)*.5);q=vec2(t.y,-t.x);R=R*mat2(0.,1.,-1.,0.);}',
    'return;}',
    'vec2 a=k+uDerz;vec2 r=p-uKok;float s=floor(r.y/a.y);',
    'if(uDesen>.5&&uDesen<1.5)r.x+=mod(s,2.)*a.x*.5;',
    'if(uDesen>1.5&&uDesen<2.5)r.x+=mod(s,3.)*a.x/3.;',
    'no=floor(r/a);q=r-(no+.5)*a;yari=k*.5;}',

    'vec3 renk(sampler2D d,vec2 no,vec2 q,vec2 yari,vec2 ras){',
    'if(uDokuKare>0.){vec2 c=mod(no,uDokuKare);return dogru(texture2D(d,(c+q/(2.*yari)+.5)/uDokuKare).rgb);}',   // desenli karo
    'if(uDokuKare<0.){return dogru(texture2D(d,(mod(no,12.)+.5)/12.).rgb);}',                                       // mozaik: parça tek renk
    'return dogru(texture2D(d,q/uDokuCm+ras).rgb);}'
  ].join('\n');

  // Yüzeyin ortası (0,0)
  var PARCA = ORTAK + '\n' + [
    'uniform vec2 uPx,uIsik,uPencere;',
    'uniform float uCm,uParlak,uDalga,uKabart,uOyna,uTon,uYukseklik,uGecis,uYaziVar,uGuc;',
    'uniform vec3 uDerzRenk,uYazi1,uYazi2;',
    'uniform sampler2D uDoku,uDoku2,uYazi;',

    // kayıtlı pencerenin yansıması
    'float pencere(vec2 u,float y){vec2 a=abs(u);float d=(1.-smoothstep(1.-y,1.+y,a.x))*(1.-smoothstep(1.-y,1.+y,a.y));',
    'float ka=smoothstep(0.,.03+y*.5,a.x-.012)*smoothstep(0.,.03+y*.5,abs(a.y-.334)-.010);',
    'return d*mix(ka,1.,clamp(y*3.,0.,.7));}',

    'void main(){',
    'vec2 p=(gl_FragCoord.xy-.5*uPx)*uCm;vec2 no,q,yari;mat2 R;dose(p,no,q,yari,R);',
    'vec2 ras=h2(no+vec2(11.3,4.7));float r1=h1(no+vec2(3.1,9.2)),r2=h1(no*1.7+vec2(8.3,2.9));',
    'float kn=.5*uCm;mat2 M=mat2(.8,.6,-.6,.8);',
    // karo kenarı: hafif yuvarlak köşe
    'float kr=min(.12,min(yari.x,yari.y)*.12);vec2 e=abs(q)-yari+kr;float me=length(max(e,0.))+min(max(e.x,e.y),0.)-kr;',
    'float icte=1.-smoothstep(-kn,kn,me);',
    // normal: karonun duruşu + sırın dalgası + kenar kırığı
    'vec2 nn=(ras-.5)*2.*uOyna;float en=min(yari.x,yari.y);',
    'if(uDalga>0.){vec2 w=q+ras*61.;nn+=(q/yari.x*vec2(1.,yari.x/yari.y))*(.018+.075*r2*r2)*uDalga;',
    'nn+=(gur(w*.16).xy*.030+gur(M*w*.55+7.).xy*M*.0125+gur(w*M*2.1).xy*.0020)*uDalga;}',
    'float pah=max(mix(.10,.20,uParlak)*min(1.,en*.4+.2),2.2*uCm);float kd=smoothstep(-pah,0.,me);',
    'vec2 yon=e.x>e.y?vec2(sign(q.x),0.):vec2(0.,sign(q.y));nn+=yon*kd*kd*.55;',
    'vec2 ny=R*nn;',
    // renk
    'float gec=smoothstep(0.,.06,uGecis*1.5-(length((p-uIsik)/(uPx*uCm))*.55+r2*.42));',
    'vec3 c=renk(uDoku,no,q,yari,ras);if(gec>0.)c=mix(c,renk(uDoku2,no,q,yari,ras),gec);',
    'c*=1.+(r1-.5)*uTon;',
    'if(uDalga>0.){float g3=gur(q*.5+ras*40.).z,ko=1.-.80*smoothstep(.22,.62,dot(c,vec3(.33)));',            // açık sırda kenar daha az koyulaşır
    'c*=1.-.34*ko*uDalga*smoothstep(-en*.46,-.05*en,me+(g3-.5)*en*.35);c*=mix(vec3(1.),vec3(.86,1.04,1.10),(r2-.4)*uTon*2.*ko);',
    'c=mix(c,c*1.9+.025,smoothstep(-max(.12,1.8*uCm),0.,me)*.42*uDalga);}',
    // sıraltı yazı: karo parçasına boyanmış, sırın altından kırılarak görünür
    'if(uYaziVar>0.){vec2 t=(p-ny*.9)/(uPx*uCm)+.5;float y=texture2D(uYazi,t).a;y=mix(y,texture2D(uYazi,t+vec2(.0008,-.0012)).a,.4);',
    'vec3 yr=mix(uYazi1,uYazi2,gec);float gm=gur(M*(q+ras*30.)*.42).z*.65+gur((q+ras*17.)*M*1.1).z*.35;c=mix(c,yr*(.93+.09*gm)*(1.-.22*smoothstep(-.6,-.02,me)),y*.965*uYaziVar);}',
    // ışık
    'vec3 L=vec3(uIsik-p,uYukseklik);float uz2=dot(L,L)/(uYukseklik*uYukseklik);vec3 l=normalize(L),n=normalize(vec3(ny,1.));',
    'if(uKabart>0.&&uDokuKare>=0.){float s0=dot(c,vec3(.33));vec2 o=vec2(.12,0.);',
    'float sx=dot(renk(uDoku,no,q+o,yari,ras),vec3(.33)),sy=dot(renk(uDoku,no,q+o.yx,yari,ras),vec3(.33));n=normalize(n+vec3(R*vec2(s0-sx,s0-sy)*uKabart,0.));}',
    'float dz=pow(1./uz2,mix(.62,.5,uParlak)),nl=max(dot(n,l),0.);',
    'vec3 ortam=vec3(.60,.63,.68),gun=vec3(1.04,1.0,.94);',
    'vec3 s=c*(ortam*(.90+.10*n.y)+gun*dz*nl*.62*uGuc);',
    'if(uParlak>0.){',
    // sır: pencere yansıması + odadan gelen geniş, yumuşak parlaklık
    'vec2 yer=p+2.*ny*uYukseklik;vec2 u=(yer-uIsik)/uPencere;',
    'float gz=.07+.10*r1;float f=.046+.30*pow(1.-clamp(n.z,0.,1.),2.);',
    'float v=pencere(u,gz)*(.72+.28*clamp(u.y,-1.,1.));',
    'float hale=exp(-dot(u,u)*.55)*.075+exp(-dot(u,u)*.10)*.030;',
    'float gok=smoothstep(-.9,1.5,ny.y*7.+(p.y-uIsik.y)/(uPx.x*uCm)*1.4)*.020;',
    's+=(vec3(1.,.985,.955)*(v*f*15.5+hale)+vec3(.86,.93,1.)*gok)*uGuc*mix(.55,1.,uDalga)*uParlak;}',
    'else{vec3 h=normalize(l+vec3(0.,0.,1.));s+=gun*pow(max(dot(n,h),0.),26.)*.028*dz*uGuc;}',
    // derz: mat, çukurda, karonun gölgesinde
    'float dg=gur(p*9.).z*.6+gur(p*31.).z*.4;vec3 dr=uDerzRenk*(.86+.20*dg);',
    'float gl=smoothstep(0.,uDerz*.5+.02,me);vec2 iy=R*(-yon);float gol=.5+.5*clamp(dot(normalize(L.xy+.001),iy),-1.,1.);',
    'dr*=(ortam*.92+gun*dz*.60*uGuc)*mix(.62,1.,gl)*mix(1.,.80,gol*(1.-gl));',
    'vec3 o=ton(mix(dr,s,icte));gl_FragColor=vec4(pow(max(o,0.),vec3(1./2.2)),1.);}'
  ].join('\n');

  function hex(h) { // #RRGGBB → doğrusal
    var n = parseInt(String(h).replace('#', ''), 16);
    return [n >> 16 & 255, n >> 8 & 255, n & 255].map(function (c) { return Math.pow(c / 255, 2.2); });
  }

  var DESEN = { straight: 0, 'half-offset': 1, 'third-offset': 2, vertical: 3, diagonal: 4, herringbone: 5 };

  // Ekran kartı yoksa tarayıcı WebGL'i işlemciyle çizer (SwiftShader, llvmpipe). Orada canlı çizim sayfayı ağırlaştırır.
  var yavas;
  function yavasMi() {
    if (yavas === undefined) {
      var gl = document.createElement('canvas').getContext('webgl', { failIfMajorPerformanceCaveat: true }), ad = gl ? String(gl.getParameter(gl.RENDERER)) : '', ek;
      if (gl && /^WebKit/.test(ad) && (ek = gl.getExtension('WEBGL_debug_renderer_info'))) ad = gl.getParameter(ek.UNMASKED_RENDERER_WEBGL);
      yavas = !gl || /swiftshader|llvmpipe|softpipe|software|basic render/i.test(ad);
      if (gl && (ek = gl.getExtension('WEBGL_lose_context'))) ek.loseContext();
    }
    return yavas;
  }

  // ayar.yavasOlur: ekran kartı yokken de çiz (önizleyicide tek tek kareler için)
  function Yuzey(tuval, ayar) {
    if (yavasMi() && !ayar.yavasOlur) return;
    var gl = tuval.getContext('webgl', { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: 'low-power' });
    if (!gl) return;
    this.yavas = yavas;
    var kosut = gl.getExtension('KHR_parallel_shader_compile'), pr = gl.createProgram();
    [[gl.VERTEX_SHADER, TEPE], [gl.FRAGMENT_SHADER, PARCA]].forEach(function (s) {
      var o = gl.createShader(s[0]); gl.shaderSource(o, s[1]); gl.compileShader(o); gl.attachShader(pr, o);
    });
    gl.bindAttribLocation(pr, 0, 'a'); gl.linkProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    // Derleme arka planda sürer; sonucu erken sormak sayfayı kilitler
    var derlendi = new Promise(function (tamam, olmadi) {
      (function bak() {
        if (kosut && !gl.isContextLost() && !gl.getProgramParameter(pr, kosut.COMPLETION_STATUS_KHR)) { setTimeout(bak, 16); return; }
        if (gl.getProgramParameter(pr, gl.LINK_STATUS)) { gl.useProgram(pr); tamam(); } else olmadi(new Error(gl.getProgramInfoLog(pr) || 'derlenemedi'));
      })();
    });

    var yerler = {}, kendi = this, bekliyor = 0, dokular = {}, bos = null, kayip = false;
    function yer(ad) { return ad in yerler ? yerler[ad] : (yerler[ad] = gl.getUniformLocation(pr, ad)); }
    var A = kendi.ayar = {
      karo: [10, 10], derz: .25, derzRenk: '#EDEBE4', desen: 'straight', kadraj: 60, kok: [0, 0], isik: [0, 0], yukseklik: 60, pencere: [12, 16],
      parlak: 1, dalga: 1, kabart: 0, oyna: .03, ton: .1, dokuCm: 30, dokuKare: 0, gecis: 0, guc: 1, yazi: null, yazi1: '#F4F4F1', yazi2: '#F4F4F1', enCokPx: 2.6e6
    };

    function dokuKur(birim, kaynak, tekrar) {
      var t = gl.createTexture();
      gl.activeTexture(gl.TEXTURE0 + birim); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, kaynak);
      var iki = function (n) { return (n & (n - 1)) === 0; }, w = kaynak.naturalWidth || kaynak.width, h = kaynak.naturalHeight || kaynak.height;
      if (iki(w) && iki(h)) { gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); }
      else gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
      var s = tekrar && iki(w) && iki(h) ? gl.REPEAT : gl.CLAMP_TO_EDGE;
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, s); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, s);
      return t;
    }
    function bagla(birim, t, ad) { gl.activeTexture(gl.TEXTURE0 + birim); gl.bindTexture(gl.TEXTURE_2D, t); gl.uniform1i(yer(ad), birim); }

    kendi.doku = function (url) { // görseli yükler, bir kez; çizici de hazır olunca döner
      if (!dokular[url]) dokular[url] = new Promise(function (tamam, olmadi) {
        var im = new Image(); im.decoding = 'async';
        im.onload = function () { try { tamam(dokuKur(0, im, true)); } catch (x) { olmadi(x); } };
        im.onerror = olmadi; im.src = url;
      });
      return derlendi.then(function () { return dokular[url]; });
    };
    kendi.yazi = function (tuval2) { if (A.yazi) gl.deleteTexture(A.yazi); A.yazi = tuval2 ? dokuKur(2, tuval2, false) : null; };
    kendi.boyutla = function () {
      var r = tuval.getBoundingClientRect(), o = Math.min(window.devicePixelRatio || 1, 2);
      if (!r.width || !r.height) return false;
      o = Math.min(o, Math.sqrt(A.enCokPx / (r.width * r.height)));
      var w = Math.round(r.width * o), h = Math.round(r.height * o);
      if (tuval.width !== w || tuval.height !== h) { tuval.width = w; tuval.height = h; }
      return true;
    };
    kendi.ciz = function () {
      bekliyor = 0;
      if (kayip || !A.d1 || !kendi.boyutla()) return;
      var w = tuval.width, h = tuval.height, cm = A.kadraj / w, dr = hex(A.derzRenk), y1 = hex(A.yazi1), y2 = hex(A.yazi2);
      gl.viewport(0, 0, w, h);
      if (!bos) { bos = document.createElement('canvas'); bos.width = bos.height = 1; bos = dokuKur(2, bos, false); }
      bagla(0, A.d1, 'uDoku'); bagla(1, A.d2 || A.d1, 'uDoku2'); bagla(2, A.yazi || bos, 'uYazi');
      gl.uniform2f(yer('uPx'), w, h); gl.uniform1f(yer('uCm'), cm);
      gl.uniform2f(yer('uKaro'), A.karo[0], A.karo[1]); gl.uniform1f(yer('uDerz'), A.derz); gl.uniform2f(yer('uKok'), A.kok[0], A.kok[1]);
      gl.uniform1f(yer('uDesen'), DESEN[A.desen] || 0); gl.uniform3f(yer('uDerzRenk'), dr[0], dr[1], dr[2]);
      gl.uniform1f(yer('uDokuCm'), A.dokuCm); gl.uniform1f(yer('uDokuKare'), A.dokuKare);
      gl.uniform1f(yer('uParlak'), A.parlak); gl.uniform1f(yer('uDalga'), A.dalga); gl.uniform1f(yer('uKabart'), A.kabart);
      gl.uniform1f(yer('uOyna'), A.oyna); gl.uniform1f(yer('uTon'), A.ton); gl.uniform1f(yer('uYukseklik'), A.yukseklik);
      gl.uniform2f(yer('uPencere'), A.pencere[0], A.pencere[1]); gl.uniform2f(yer('uIsik'), A.isik[0], A.isik[1]);
      gl.uniform1f(yer('uGecis'), A.gecis); gl.uniform1f(yer('uGuc'), A.guc);
      gl.uniform1f(yer('uYaziVar'), A.yazi ? 1 : 0); gl.uniform3f(yer('uYazi1'), y1[0], y1[1], y1[2]); gl.uniform3f(yer('uYazi2'), y2[0], y2[1], y2[2]);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
    kendi.iste = function () { if (!bekliyor) bekliyor = requestAnimationFrame(kendi.ciz); };
    kendi.ayarla = function (yeni) { Object.keys(yeni).forEach(function (k) { A[k] = yeni[k]; }); kendi.iste(); return kendi; };
    tuval.addEventListener('webglcontextlost', function (e) { e.preventDefault(); kayip = true; tuval.hidden = true; });
    kendi.hazir = true;
  }

  window.TaylandYuzey = function (tuval, ayar) {
    try { var y = new Yuzey(tuval, ayar); return y.hazir ? y.ayarla(ayar) : null; } catch (x) { return null; }
  };
  /* Telefonda ışık: ekran eğildikçe yer değiştirir. cagir(x, y): −1…1, ışığın kayacağı yön (x sağ, y yukarı).
     Işık odada sabittir, eğilen karodur; bu yüzden kalkan kenara doğru kayar. iPhone izin ister, o zaman küçük bir düğme çıkar. */
  var egimIzin = null;
  window.TaylandYuzey.egim = function (kutu, cagir) {
    var D = window.DeviceOrientationEvent, orta = null, son = [0, 0], gorunur = false;
    if (!D || yavasMi() || !window.matchMedia('(hover: none) and (pointer: coarse)').matches || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    new IntersectionObserver(function (g) { gorunur = g[0].isIntersecting; orta = null; }).observe(kutu);
    function dinle() {
      window.addEventListener('deviceorientation', function (e) {
        if (!gorunur || e.beta === null || e.gamma === null) return;
        // "Yukarı"nın ekrandaki izdüşümü; ekran yan dönünce eksenler de döner
        var b = e.beta * Math.PI / 180, g = e.gamma * Math.PI / 180, a = ((window.screen.orientation ? window.screen.orientation.angle : window.orientation) || 0) * Math.PI / 180;
        var ux = -Math.cos(b) * Math.sin(g), uy = Math.sin(b), x = ux * Math.cos(a) - uy * Math.sin(a), y = ux * Math.sin(a) + uy * Math.cos(a);
        if (!orta) orta = [x, y];
        orta = [orta[0] + (x - orta[0]) * .01, orta[1] + (y - orta[1]) * .01]; // elin yeni duruşu yavaşça "düz" sayılır
        x = Math.max(-1, Math.min(1, (x - orta[0]) / .3)); y = Math.max(-1, Math.min(1, (y - orta[1]) / .3));
        if (Math.abs(x - son[0]) + Math.abs(y - son[1]) < .015) return; // elin titremesi çizim başlatmaz
        son = [x, y]; cagir(x, y);
      });
    }
    if (typeof D.requestPermission !== 'function') { dinle(); return; }
    if (!egimIzin) { egimIzin = {}; egimIzin.soz = new Promise(function (t) { egimIzin.ver = t; }); }
    var d = document.createElement('button'); d.type = 'button'; d.className = 'egim'; d.textContent = 'Tilt to move the light';
    d.addEventListener('click', function (e) { e.stopPropagation(); D.requestPermission().then(egimIzin.ver, function () { egimIzin.ver('denied'); }); });
    ['pointerdown', 'pointerup'].forEach(function (t) { d.addEventListener(t, function (e) { e.stopPropagation(); }); });
    kutu.appendChild(d);
    egimIzin.soz.then(function (s) { d.remove(); if (s === 'granted') dinle(); });
  };
  window.TaylandYuzey.yavas = yavasMi;
  window.TaylandYuzey.ortak = { glsl: ORTAK, tepe: TEPE, desen: DESEN, hex: hex };
})();
