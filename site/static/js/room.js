/* Tayland Tiles — canlı oda (WebGL). surface.js'ten sonra yüklenir.
   Odanın ışığı önceden katman katman çizilmiştir (site/gorsel/oda.py). Seçilen karo önce düz bir levhaya döşenir,
   sonra duvarın ve zeminin perspektifine oturtulup o ışıkla çarpılır; parlak sırda odanın yansıması görünür.
   Yalnızca bir şey değişince çizer. */
(function () {
  'use strict';
  var Y = window.TaylandYuzey, O = Y && Y.ortak;
  if (!O) return;
  var DURGUN = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ——— 1. Levha: düz döşeme. uKat 0 → renk (alfa: karo 1, derz 0), 1 → karonun eğimi ———
  var LEVHA = O.glsl + '\n' + [
    'uniform vec2 uPx;uniform vec4 uAlan,uTum;uniform float uKat,uDalga,uOyna,uTon,uParlak,uGecis;uniform vec3 uDerzRenk;uniform sampler2D uDoku;',
    'void main(){',
    'vec2 cm=uAlan.zw/uPx;float uCm=max(cm.x,cm.y);',
    'vec2 p=uAlan.xy+gl_FragCoord.xy*cm,no,q,yari;mat2 R;dose(p,no,q,yari,R);',
    'vec2 ras=h2(no+vec2(11.3,4.7));float r1=h1(no+vec2(3.1,9.2)),r2=h1(no*1.7+vec2(8.3,2.9));',
    // yeni karo soldan sağa, karo karo döşenir
    'if(uGecis<1.){vec2 o=(p-R*q-uTum.xy)/uTum.zw;if(uGecis*1.22<dot(clamp(o,0.,1.),vec2(.76,.24))+r2*.2)discard;}',
    'float kn=.5*uCm;mat2 M=mat2(.8,.6,-.6,.8);',
    'float kr=min(.12,min(yari.x,yari.y)*.12);vec2 e=abs(q)-yari+kr;float me=length(max(e,0.))+min(max(e.x,e.y),0.)-kr;',
    'float icte=1.-smoothstep(-kn,kn,me),en=min(yari.x,yari.y);',
    'if(uKat>.5){',
    'vec2 nn=(ras-.5)*2.*uOyna;',
    'if(uDalga>0.){vec2 w=q+ras*61.;nn+=(q/yari.x*vec2(1.,yari.x/yari.y))*(.018+.075*r2*r2)*uDalga;',
    'nn+=(gur(w*.16).xy*.030+gur(M*w*.55+7.).xy*M*.0125)*uDalga;}',
    'float pah=max(mix(.10,.20,uParlak)*min(1.,en*.4+.2),2.2*uCm),kd=smoothstep(-pah,0.,me);',
    'vec2 yon=e.x>e.y?vec2(sign(q.x),0.):vec2(0.,sign(q.y));nn+=yon*kd*kd*.30;',
    'gl_FragColor=vec4((R*nn)*icte*1.25+.5,r1,1.);return;}',
    'vec3 c=renk(uDoku,no,q,yari,ras);c*=1.+(r1-.5)*uTon;',
    'if(uDalga>0.){float g3=gur(q*.5+ras*40.).z,ko=1.-.80*smoothstep(.22,.62,dot(c,vec3(.33)));',
    'c*=1.-.34*ko*uDalga*smoothstep(-en*.46,-.05*en,me+(g3-.5)*en*.35);c*=mix(vec3(1.),vec3(.86,1.04,1.10),(r2-.4)*uTon*2.*ko);',
    'c=mix(c,c*1.9+.025,smoothstep(-max(.12,1.8*uCm),0.,me)*.42*uDalga);}',
    'vec3 dr=uDerzRenk*(.92+.12*gur(p*9.).z)*mix(.66,1.,smoothstep(0.,uDerz*.5+.02,me));',
    'gl_FragColor=vec4(pow(max(mix(dr,c,icte),0.),vec3(1./2.2)),icte);}'
  ].join('\n');

  // ——— 2. Oda: ışık katmanları × karo + yansıma ———
  var ODA = [
    'precision highp float;',
    'uniform vec2 uPx,uGoz,uOlc;uniform vec4 uKirp,uMer,uBD,uBZ;uniform vec3 uKam,uGun,uLam,uOrt,uTD,uTZ;uniform float uNotr,uPoz,uSinir;',
    'uniform sampler2D uG,uL,uGY,uLY,uM,uDA,uDN,uZA,uZN;',
    'vec3 dogru(vec3 c){return pow(c,vec3(2.2));}',
    'float h1(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}',
    // Khronos PBR Neutral, surface.js ile aynı
    'vec3 ton(vec3 c){float x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));',
    'if(p<.76)return c;float d=.24,n=1.-d*d/(p+d-.76);c*=n/p;float g=1.-1./(.15*(p-n)+1.);return mix(c,vec3(n),g);}',
    'void main(){',
    'vec2 uv=uKirp.xy+gl_FragCoord.xy/uPx*uKirp.zw;vec3 m=texture2D(uM,uv).rgb;',
    // aplik dibindeki ışık karoda patlamasın diye yumuşatılır; kürenin kendisi parlak kalır
    'float t=min(m.r+m.g,1.);vec3 lm=dogru(texture2D(uL,uv).rgb)*uOlc.y*uLam;lm/=1.+.34*max(lm.r,max(lm.g,lm.b))*t;',
    'vec3 isik=dogru(texture2D(uG,uv).rgb)*uOlc.x*uGun+lm;',
    // bakış ışını; duvar y = 0, zemin z = 0
    'vec3 r=vec3((uv-.5)*2.*uMer.xy+uMer.zw,1.).xzy;float du=step(uSinir,uv.y);',
    'vec3 pd=uKam-r*uKam.y,pz=uKam+r*(uKam.z/max(-r.z,.02));',
    'vec4 a=mix(texture2D(uZA,(pz.xy*100.-uBZ.xy)/uBZ.zw),texture2D(uDA,(pd.xz*100.-uBD.xy)/uBD.zw),du);',
    'vec3 n=mix(texture2D(uZN,(pz.xy*100.-uBZ.xy)/uBZ.zw).xyz,texture2D(uDN,(pd.xz*100.-uBD.xy)/uBD.zw).xyz,du);',
    'vec2 ny=(n.xy-.5)*.8;vec3 T=mix(uTZ,uTD,du),A=dogru(a.rgb);',
    'float ka=mix(-r.z,1.,du)/length(r),F=.045+.955*pow(1.-clamp(ka,0.,1.),5.);',
    // gündüz ışığı soldan gelir; sırın dalgası onu yakalar
    'float kb=clamp(1.+dot(ny,mix(vec2(-.9,-.5),vec2(-1.1,.5),du))*T.z,.4,1.7);',
    // parlak yüzeyde odanın yansıması; karşıdaki karolu yüzey kendi rengiyle görünür
    'vec2 ur=uv+ny*vec2(.62,.95)*T.x/uMer.xy*.62+uGoz*vec2(.016,.012)*T.x;float b=T.y+(n.z-.5)*.8;',
    'vec3 ya=(dogru(texture2D(uGY,ur,b).rgb)*uGun+dogru(texture2D(uLY,ur,b).rgb)*uLam)*16.;',
    'float sd=pd.z/max(-r.z,.001),sz=-pz.y;vec2 vz=vec2(pd.x+r.x*sd,-sd)+ny*vec2(1.6,0.),vd=vec2(pz.x+r.x*sz,-r.z*sz)+ny*vec2(1.6,1.6);',
    'vec3 ks=mix(texture2D(uDA,(vd*100.-uBD.xy)/uBD.zw,1.+T.y).rgb,texture2D(uZA,(vz*100.-uBZ.xy)/uBZ.zw,1.+T.y).rgb,du);',
    'ya*=mix(vec3(1.),dogru(ks)/uNotr,m.b);',
    'vec3 c=isik*mix(uOrt,A/uNotr*kb,t)+ya*F*T.x*a.a*t;',
    'c=pow(max(ton(c*uPoz),0.),vec3(1./2.2));gl_FragColor=vec4(c+(h1(gl_FragCoord.xy)-.5)/255.,1.);}'
  ].join('\n');

  function kar(a, b, t) { return a + (b - a) * t; }
  function yumusak(a, b, x) { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }

  function derle(gl, parca) {
    var kosut = gl.getExtension('KHR_parallel_shader_compile'), pr = gl.createProgram(), yer = {};
    [[gl.VERTEX_SHADER, O.tepe], [gl.FRAGMENT_SHADER, parca]].forEach(function (s) { var o = gl.createShader(s[0]); gl.shaderSource(o, s[1]); gl.compileShader(o); gl.attachShader(pr, o); });
    gl.bindAttribLocation(pr, 0, 'a'); gl.linkProgram(pr);
    return new Promise(function (tamam, olmadi) {
      (function bak() {
        if (kosut && !gl.isContextLost() && !gl.getProgramParameter(pr, kosut.COMPLETION_STATUS_KHR)) { setTimeout(bak, 16); return; }
        if (gl.getProgramParameter(pr, gl.LINK_STATUS)) tamam({ p: pr, u: function (ad) { return ad in yer ? yer[ad] : (yer[ad] = gl.getUniformLocation(pr, ad)); } });
        else olmadi(new Error(gl.getProgramInfoLog(pr) || 'derlenemedi'));
      })();
    });
  }

  function Oda(tuval, V, kok) {
    var gl = tuval.getContext('webgl', { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: 'low-power' });
    if (!gl || gl.getParameter(gl.MAX_TEXTURE_IMAGE_UNITS) < 9) return null;
    var yavas = Y.yavas(), kendi = { yavas: yavas }, kayip = false, bekliyor = 0, enCokPx = yavas ? 6e5 : 2.6e6, dokular = {}, P1, P2, K = {};
    var LG = Math.min(screen.width, screen.height) < 600 ? 1024 : 2048, LY = 1024, ek = gl.getExtension('EXT_texture_filter_anisotropic');
    var S = { duvar: {}, zemin: {} }, kadraj = { z: 1, x: .5, y: .5 }, gece = 0, goz = [0, 0];
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    tuval.addEventListener('webglcontextlost', function (e) { e.preventDefault(); kayip = true; tuval.hidden = true; });

    function doku(url, tekrar) {
      return dokular[url] || (dokular[url] = new Promise(function (tamam, olmadi) {
        var im = new Image(); im.decoding = 'async'; im.onerror = olmadi;
        im.onload = function () {
          var t = gl.createTexture(), iki = function (n) { return (n & (n - 1)) === 0; }, ust = iki(im.naturalWidth) && iki(im.naturalHeight);
          gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
          gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, im);
          if (ust) gl.generateMipmap(gl.TEXTURE_2D);
          gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, ust ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR);
          gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, tekrar && ust ? gl.REPEAT : gl.CLAMP_TO_EDGE);
          gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, tekrar && ust ? gl.REPEAT : gl.CLAMP_TO_EDGE);
          tamam(t);
        };
        im.src = kok + url;
      }));
    }

    ['duvar', 'zemin'].forEach(function (ad) { // her yüzeyin renk ve eğim levhası
      S[ad].t = [0, 1].map(function () {
        var t = gl.createTexture(), f = gl.createFramebuffer();
        gl.bindTexture(gl.TEXTURE_2D, t);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, LG, LY, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
        gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
        if (ek) gl.texParameteri(gl.TEXTURE_2D, ek.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(8, gl.getParameter(ek.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
        gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0);
        return { t: t, f: f };
      });
    });
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);

    // Tuvalin gösterdiği bölge (görüntünün 0–1 koordinatı, y yukarı). Oda kutuyu kaplar; dar ekranda ortası görünür
    function kirp(k) {
      var r = tuval.width / tuval.height, R = V.boyut[0] / V.boyut[1], w = Math.min(1, r / R) / k.z, h = Math.min(1, R / r) / k.z, g = function (v, b) { return Math.min(1 - b / 2, Math.max(b / 2, v)); };
      return [g(k.x, w) - w / 2, g(k.y, h) - h / 2, w, h];
    }
    // Görüntüdeki noktadan duvarın ya da zeminin noktasına (cm)
    function nokta(ad, u, v) {
      var rx = (u - .5) * 2 * V.yari[0] + V.kaydir[0], rz = (v - .5) * 2 * V.yari[1] + V.kaydir[1], c = V.kamera;
      if (ad === 'duvar') return [(c[0] - rx * c[1]) * 100, (c[2] - rz * c[1]) * 100];
      var t = c[2] / Math.max(-rz, .02); return [(c[0] + rx * t) * 100, (c[1] + t) * 100];
    }
    // Levha yalnızca görünen bölgeyi kaplar: yakınlaşınca derz ve doku keskin kalır
    function bolge(ad, k) {
      var b = kirp(k), T = V[ad].map(function (x) { return x * 100; }), x0 = b[0], x1 = b[0] + b[2], y0 = b[1], y1 = b[1] + b[3], p;
      if (ad === 'duvar') p = [nokta(ad, x0, Math.max(y0, V.sinir)), nokta(ad, x1, Math.max(y1, V.sinir + .01))];
      else { var alt = nokta(ad, x0, Math.min(y0, V.sinir - .01)), uz = Math.min(y1, V.sinir - .001); p = [[Math.min(nokta(ad, x0, uz)[0], alt[0]), alt[1]], [Math.max(nokta(ad, x1, uz)[0], nokta(ad, x1, Math.min(y0, V.sinir - .01))[0]), nokta(ad, x1, uz)[1]]]; }
      var a = Math.max(T[0], p[0][0] - 6), c = Math.max(T[1], p[0][1] - 6), d = Math.min(T[0] + T[2], p[1][0] + 6), f = Math.min(T[1] + T[3], p[1][1] + 6);
      return [a, c, Math.max(20, d - a), Math.max(20, f - c)];
    }

    function levha(ad, gecis) {
      var s = S[ad], k = s.k, d = O.hex(k.derzRenk), u = P1.u, a = [k.karo[0] + k.derz, k.karo[1] + k.derz];
      gl.useProgram(P1.p); gl.viewport(0, 0, LG, LY);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, s.doku); gl.uniform1i(u('uDoku'), 0);
      gl.uniform2f(u('uPx'), LG, LY); gl.uniform4fv(u('uAlan'), s.b); gl.uniform4fv(u('uTum'), s.b);
      gl.uniform2f(u('uKaro'), k.karo[0], k.karo[1]); gl.uniform1f(u('uDerz'), k.derz); gl.uniform1f(u('uDesen'), O.desen[k.desen] || 0);
      gl.uniform2f(u('uKok'), ad === 'zemin' && k.dokuKare > 1 ? 0 : -a[0] / 2, 0); // bir karo odanın eksenine ortalanır, sıra duvarın dibinden başlar
      gl.uniform1f(u('uDokuCm'), k.dokuCm); gl.uniform1f(u('uDokuKare'), k.dokuKare); gl.uniform1f(u('uDalga'), k.dalga); gl.uniform1f(u('uParlak'), k.parlak);
      gl.uniform1f(u('uOyna'), k.oyna); gl.uniform1f(u('uTon'), k.ton); gl.uniform3fv(u('uDerzRenk'), d); gl.uniform1f(u('uGecis'), gecis);
      s.t.forEach(function (h, i) { gl.bindFramebuffer(gl.FRAMEBUFFER, h.f); gl.uniform1f(u('uKat'), i); gl.drawArrays(gl.TRIANGLES, 0, 3); });
      gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      s.t.forEach(function (h) { gl.bindTexture(gl.TEXTURE_2D, h.t); gl.generateMipmap(gl.TEXTURE_2D); });
    }

    function boyutla() {
      if (kendi.boy) { tuval.width = kendi.boy[0]; tuval.height = kendi.boy[1]; return true; } // görsel üreten betik ölçüyü kendi verir
      var r = tuval.getBoundingClientRect(), o = Math.min(window.devicePixelRatio || 1, 2);
      if (!r.width || !r.height) return false;
      o = Math.min(o, Math.sqrt(enCokPx / (r.width * r.height)));
      var w = Math.round(r.width * o), h = Math.round(r.height * o);
      if (tuval.width !== w || tuval.height !== h) { tuval.width = w; tuval.height = h; }
      return true;
    }

    // Günün ışığı azaldıkça ısınır, sonra maviye döner; aplikler o sırada yanar
    function isiklar() {
      var g = gece, a = Math.pow(1 - g, 1.7), s = yumusak(0, .55, g), al = yumusak(.45, 1, g);
      return { gun: [a * kar(1, 1.02, s) + .016 * al, a * kar(1, .66, s) + .026 * al, a * kar(1, .40, s) + .056 * al], lam: yumusak(.22, .92, g), poz: kar(.94, 1.25, g) };
    }

    kendi.ciz = function () {
      bekliyor = 0;
      if (kayip || !kendi.hazir || !boyutla()) return;
      ['duvar', 'zemin'].forEach(function (ad) { // bölge değiştiyse levha yenilenir
        var s = S[ad], b = bolge(ad, kadraj);
        if (s.b && !s.eski && (kendi.oynuyor ? s.b[2] >= b[2] * .999 && s.b[0] <= b[0] + .1 && s.b[0] + s.b[2] >= b[0] + b[2] - .1 && s.b[1] <= b[1] + .1 && s.b[1] + s.b[3] >= b[1] + b[3] - .1 : b.every(function (x, i) { return Math.abs(x - s.b[i]) < .5; }))) return;
        s.b = b; s.eski = false; levha(ad, 1);
      });
      var u = P2.u, I = isiklar(), ort = function (i) {
        var n = V.notr, c = (n * .46 + S.duvar.k.ort[i] * .32 + S.zemin.k.ort[i] * .22) / n; return Math.min(1.16, Math.max(.62, kar(1, c, .42)));
      }, T = function (k) { return [k.parlak ? 1 : .42, k.parlak ? (k.dalga ? .4 : .2) : 4.2, k.dalga ? (k.ort[1] > .45 ? 1.3 : 2.6) : 1.2]; }; // açık renkte karodan karoya ton farkı daha sakin
      gl.useProgram(P2.p); gl.viewport(0, 0, tuval.width, tuval.height);
      [['uG', K.gun], ['uL', K.lamba], ['uGY', K.gunyansi], ['uLY', K.lambayansi], ['uM', K.maske], ['uDA', S.duvar.t[0].t], ['uDN', S.duvar.t[1].t], ['uZA', S.zemin.t[0].t], ['uZN', S.zemin.t[1].t]]
        .forEach(function (x, i) { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, x[1]); gl.uniform1i(u(x[0]), i); });
      gl.uniform2f(u('uPx'), tuval.width, tuval.height); gl.uniform4fv(u('uKirp'), kirp(kadraj)); gl.uniform4f(u('uMer'), V.yari[0], V.yari[1], V.kaydir[0], V.kaydir[1]);
      gl.uniform4fv(u('uBD'), S.duvar.b); gl.uniform4fv(u('uBZ'), S.zemin.b); gl.uniform3fv(u('uKam'), V.kamera); gl.uniform2fv(u('uGoz'), goz);
      gl.uniform2f(u('uOlc'), V.olcek.gun, V.olcek.lamba); gl.uniform3fv(u('uGun'), I.gun); gl.uniform3f(u('uLam'), I.lam, I.lam, I.lam); gl.uniform1f(u('uPoz'), I.poz);
      gl.uniform3f(u('uOrt'), ort(0), ort(1), ort(2)); gl.uniform3fv(u('uTD'), T(S.duvar.k)); gl.uniform3fv(u('uTZ'), T(S.zemin.k));
      gl.uniform1f(u('uNotr'), V.notr); gl.uniform1f(u('uSinir'), V.sinir);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
    kendi.iste = function () { if (!bekliyor) bekliyor = requestAnimationFrame(kendi.ciz); };

    // Süre boyunca her karede çağırır; yavaş kalırsa çözünürlüğü düşürür
    var suren = {};
    function oynat(ad, ms, adim) {
      var no = suren[ad] = (suren[ad] || 0) + 1;
      return new Promise(function (bitti) {
        if (DURGUN || yavas) { adim(1); kendi.ciz(); bitti(); return; }
        var t0 = performance.now(), son = t0, agir = 0;
        kendi.oynuyor = true;
        (function kare(t) {
          if (suren[ad] !== no) { bitti(); return; }
          if (t - son > 48 && ++agir === 5 && enCokPx > 7e5) { enCokPx *= .55; agir = 0; }
          son = t; var g = Math.min(1, Math.max(0, (t - t0) / ms));
          if (g >= 1) kendi.oynuyor = false;
          adim(g); kendi.ciz();
          if (g < 1) requestAnimationFrame(kare); else bitti();
        })(t0);
      });
    }

    kendi.dose = function (ad, k) { // karoyu, derzi ya da düzeni değiştirir; karo değişince yenisi sırayla döşenir
      var s = S[ad], no = s.no = (s.no || 0) + 1;
      return Promise.all([doku('assets/textures/' + k.doku + '.webp', true), kendi.yuklendi]).then(function (d) {
        if (no !== s.no) return;
        var ilk = !s.k; s.k = k; s.doku = d[0];
        if (ilk || !kendi.hazir || !s.b) { s.eski = true; return; }
        return oynat('dose-' + ad, 1100, function (g) { levha(ad, g < 1 ? g : 1); });
      });
    };
    kendi.isik = function (g, surec) {
      if (!surec) { suren.isik = (suren.isik || 0) + 1; gece = g; kendi.iste(); return; }
      var a = gece; return oynat('isik', surec, function (t) { gece = kar(a, g, t * t * (3 - 2 * t)); });
    };
    kendi.goz = function (x, y) { goz = [x, y]; kendi.iste(); };
    kendi.git = function (h, surec) { // kadrajı taşır: z yakınlık, x ve y odanın neresi
      if (!surec) { kadraj = h; kendi.iste(); return; }
      var a = { z: kadraj.z, x: kadraj.x, y: kadraj.y };
      return oynat('kadraj', surec, function (t) { var g = t * t * t * (t * (t * 6 - 15) + 10); kadraj = { z: a.z * Math.pow(h.z / a.z, g), x: kar(a.x, h.x, g), y: kar(a.y, h.y, g) }; });
    };
    kendi.kadraj = function () { return kadraj; };
    kendi.kirp = function () { return kirp(kadraj); };
    kendi.yer = function (px, py) { // tuvaldeki nokta (0–1, y aşağı) hangi yüzeyde ve odanın neresinde
      var b = kirp(kadraj), u = b[0] + px * b[2], v = b[1] + (1 - py) * b[3]; return { yuzey: v > V.sinir ? 'duvar' : 'zemin', x: u, y: v };
    };
    kendi.kaydet = function (f) { kendi.ciz(); tuval.toBlob(f, 'image/jpeg', .92); };

    var boy = window.innerWidth * Math.min(window.devicePixelRatio || 1, 2) > 1300 ? V.boylar[V.boylar.length - 1] : V.boylar[0];
    kendi.yuklendi = Promise.all([derle(gl, LEVHA), derle(gl, ODA)].concat(['day', 'evening', 'mask'].map(function (k) { return doku('assets/room/' + k + '-' + boy + '.webp' + V.surum); }), ['day-reflection', 'evening-reflection'].map(function (k) { return doku('assets/room/' + k + '.webp' + V.surum); })))
      .then(function (l) { P1 = l[0]; P2 = l[1]; K = { gun: l[2], lamba: l[3], maske: l[4], gunyansi: l[5], lambayansi: l[6] }; });
    return kendi;
  }

  // ——— Sayfadaki oda: seçiciler, tıklama, ışık, yakınlaşma ———
  function $$(s, k) { return Array.prototype.slice.call(k.querySelectorAll(s)); }
  function bas(grup, secilen) { grup.forEach(function (b) { b.setAttribute('aria-pressed', b === secilen ? 'true' : 'false'); }); }

  window.TaylandOda = function (kutu, kok) {
    var V = JSON.parse(document.getElementById('oda-veri').textContent), U = V.karolar, sahne = kutu.querySelector('[data-oda-sahne]'), tuval = sahne.querySelector('canvas');
    var form = kutu.querySelector('[data-oda-ayar]'), el = function (s) { return kutu.querySelector(s); }, tam = kutu.classList.contains('oda-tam');
    var ADRES = { duvar: 'wall', zemin: 'floor' };
    var d = { duvar: { u: V.secili.duvar }, zemin: { u: V.secili.zemin }, yuzey: 'duvar', gece: 0 }, oda = null, bekleyen = null;

    function karo(ad) { // bir yüzeyin çizici ayarı
      var s = d[ad], u = U[s.u], b = u.karo, uz = Math.max(b[0], b[1]), kis = Math.min(b[0], b[1]), ds = s.desen || u.desen;
      return { doku: u.doku, karo: ds === 'vertical' ? [kis, uz] : ds === 'straight' ? b : [uz, kis], derz: u.derz, derzRenk: s.derz || u.derzRenk, desen: { horizontal: 'straight', vertical: 'straight' }[ds] || ds,
        parlak: u.parlak, dalga: u.dalga, oyna: u.oyna, ton: u.ton, dokuCm: u.dokuCm, dokuKare: u.dokuKare, ort: O.hex(u.renk) };
    }
    function adresten() { // bağlantıdaki seçim: #wall=…&floor=…&light=evening
      var q = new URLSearchParams(location.hash.slice(1)), var_ = false;
      ['duvar', 'zemin'].forEach(function (ad) {
        var y = ADRES[ad], s = q.get(y), r = q.get(y + '-grout'), g = q.get(y + '-layout');
        if (!s || !U[s] || U[s].yer.indexOf(ad) === -1) return;
        d[ad] = { u: s }; var_ = true;
        if (/^[0-9a-f]{6}$/i.test(r || '')) d[ad].derz = '#' + r.toUpperCase();
        if (g && U[s].desenler.some(function (x) { return x[0] === g; })) d[ad].desen = g;
      });
      if (q.has('light')) { d.gece = q.get('light') === 'evening' ? 1 : 0; var_ = true; }
      return var_;
    }
    var ilkHal = !tam || !adresten();

    function ac() { // çiziciyi bir kez kurar
      return bekleyen || (bekleyen = new Promise(function (tamam, olmadi) {
        tuval.hidden = false;
        oda = Oda(tuval, V, kok);
        if (!oda) { olmadi(); return; }
        Promise.all([oda.dose('duvar', karo('duvar')), oda.dose('zemin', karo('zemin'))]).then(function () {
          oda.hazir = true; oda.isik(d.gece); oda.ciz(); kutu.classList.add('canli'); kutu.dispatchEvent(new CustomEvent('oda:hazir'));
          new ResizeObserver(oda.iste).observe(sahne);
          tamam(oda);
        }, olmadi);
      })).catch(function () { tuval.hidden = true; kutu.classList.add('oda-yok'); throw 0; });
    }
    function bos() {}

    // ——— Seçiciler ———
    var yuzeyler = $$('[data-yuzey]', form), listeler = $$('[data-karolar]', form), derzler = $$('[data-derz]', form), desenKok = form.querySelector('[data-desenler]'), isik = el('[data-isik]'), gorus = el('.oda-gorus');
    function ozet() {
      ['duvar', 'zemin'].forEach(function (ad) {
        $$('[data-oda-ad="' + ad + '"]', kutu).forEach(function (a) { a.textContent = U[d[ad].u].ad; });
      });
      if (!tam) return;
      var s = d[d.yuzey].u; el('[data-oda-secili="ad"]').textContent = U[s].ad; el('[data-oda-secili="ebat"]').textContent = U[s].ebat + '\u00a0cm'; el('[data-oda-secili="bag"]').href = kok + 'tiles/' + s + '/';
      var p = new URLSearchParams({ wall: d.duvar.u, floor: d.zemin.u });
      ['duvar', 'zemin'].forEach(function (ad) { if (d[ad].derz && d[ad].derz !== U[d[ad].u].derzRenk) p.set(ADRES[ad] + '-grout', d[ad].derz.slice(1)); if (d[ad].desen && d[ad].desen !== U[d[ad].u].desen) p.set(ADRES[ad] + '-layout', d[ad].desen); });
      if (d.gece > .5) p.set('light', 'evening');
      history.replaceState(null, '', location.pathname + '#' + p);
      var m = ['duvar', 'zemin'].map(function (ad) { var u = U[d[ad].u]; return (ad === 'duvar' ? 'Wall: ' : 'Floor: ') + u.ad + ' ' + u.ebat + ' cm'; }).join(', ');
      $$('[data-oda-ulas]', kutu).forEach(function (a) { a.href = kok + 'contact/?topic=' + a.dataset.odaUlas + '&product=' + d[d.yuzey].u + '&quantity=' + encodeURIComponent(m) + '#form'; });
    }
    var kaydi = false;
    function paneli() { // düğmeleri etkin yüzeye göre gösterir
      var s = d[d.yuzey], u = U[s.u];
      bas(yuzeyler, yuzeyler.filter(function (b) { return b.dataset.yuzey === d.yuzey; })[0]);
      listeler.forEach(function (l) { l.hidden = l.dataset.karolar !== d.yuzey; $$('button', l).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.karo === d[l.dataset.karolar].u ? 'true' : 'false'); }); });
      var l = listeler.filter(function (x) { return !x.hidden; })[0], b = $$('[aria-pressed="true"]', l)[0]; // dar ekranda şerit seçili karoyu ortalar
      if (b) { var r = b.getBoundingClientRect(), k = l.getBoundingClientRect(); l.scrollTo({ left: l.scrollLeft + r.left - k.left - (k.width - r.width) / 2, behavior: kaydi && !DURGUN ? 'smooth' : 'instant' }); }
      kaydi = true;
      if (derzler.length) {
        var r = (s.derz || u.derzRenk).toUpperCase(), x = derzler.filter(function (b) { return b.dataset.derz.toUpperCase() === r; })[0] || derzler.filter(function (b) { return !s.derz && b.dataset.derz === u.derzYakin; })[0];
        bas(derzler, x);
      }
      if (desenKok) {
        desenKok.closest('fieldset').hidden = u.desenler.length < 2;
        desenKok.replaceChildren.apply(desenKok, u.desenler.map(function (y) {
          var b = document.createElement('button'); b.type = 'button'; b.dataset.desen = y[0]; b.textContent = y[1]; b.setAttribute('aria-pressed', y[0] === (s.desen || u.desen) ? 'true' : 'false'); return b;
        }));
      }
    }
    function yenile() { paneli(); ozet(); ac().then(function () { oda.dose(d.yuzey, karo(d.yuzey)); }, bos); }
    function yuzeySec(ad) { if (d.yuzey !== ad) { d.yuzey = ad; paneli(); if (tam) ozet(); } }

    yuzeyler.forEach(function (b) { b.addEventListener('click', function () { yuzeySec(b.dataset.yuzey); }); });
    listeler.forEach(function (l) { l.addEventListener('click', function (e) { var b = e.target.closest('button'); if (!b) return; d.yuzey = l.dataset.karolar; d[d.yuzey] = { u: b.dataset.karo }; yenile(); }); });
    derzler.forEach(function (b) { b.addEventListener('click', function () { d[d.yuzey].derz = b.dataset.derz; yenile(); }); });
    if (desenKok) desenKok.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) { d[d.yuzey].desen = b.dataset.desen; yenile(); } });
    function isikYaz(v) { // çubuk ve ekran okuyucunun okuyacağı karşılığı
      if (v !== undefined) isik.value = v;
      v = +isik.value; isik.setAttribute('aria-valuetext', v < 4 ? 'Day' : v > 96 ? 'Evening' : Math.round(v) + '% evening');
    }
    if (isik) {
      isikYaz(d.gece * 100);
      isik.addEventListener('input', function () { isikYaz(); d.gece = isik.value / 100; ac().then(function () { oda.isik(d.gece); }, bos); });
      isik.addEventListener('change', ozet);
      $$('[data-isik-git]', gorus).forEach(function (b) { b.addEventListener('click', function () {
        d.gece = +b.dataset.isikGit; var a = +isik.value, t0 = performance.now(), ms = 2200;
        ac().then(function () { oda.isik(d.gece, ms); }, bos); ozet();
        (function kay(t) { var g = DURGUN || (oda && oda.yavas) ? 1 : Math.min(1, Math.max(0, (t - t0) / ms)); isikYaz(kar(a, d.gece * 100, g * g * (3 - 2 * g))); if (g < 1) requestAnimationFrame(kay); })(t0);
      }); });
    }

    // ——— Odaya dokunma: yüzey seçer; sürükleyince gezdirir; düğmeyle yakınlaşır ———
    var bas0 = null, suruklendi = false, yakin = el('[data-oda-yakin]');
    function gezinir() { var b = oda.kirp(); return b[2] < .995; }
    function yakinGoster() { if (yakin) { var a = oda && oda.kadraj().z > 1.05; yakin.textContent = a ? 'Zoom out' : 'Zoom in'; sahne.classList.toggle('gezer', !!oda && gezinir()); } }
    function yaklas(x, y) {
      var a = oda.kadraj().z > 1.05; // ikinci basış odanın tamamına döner
      oda.git(a ? { z: 1, x: .5, y: .5 } : { z: 2.4, x: x, y: y }, 1100).then(yakinGoster); setTimeout(yakinGoster, 60);
    }
    if (yakin) yakin.addEventListener('click', function () { ac().then(function () { var z = d.yuzey === 'zemin'; yaklas(z ? .30 : .30, z ? .16 : .60); }, bos); });
    sahne.addEventListener('pointerdown', function (e) { bas0 = { x: e.clientX, y: e.clientY, k: oda && oda.hazir ? oda.kadraj() : null, id: e.pointerId }; suruklendi = false; });
    sahne.addEventListener('pointermove', function (e) {
      var r = sahne.getBoundingClientRect();
      if (bas0 && bas0.k && gezinir()) {
        var dx = e.clientX - bas0.x, dy = e.clientY - bas0.y;
        if (!suruklendi && Math.abs(dx) + Math.abs(dy) > 7) { suruklendi = true; try { sahne.setPointerCapture(bas0.id); } catch (x) {} }
        if (suruklendi) { var b = oda.kirp(), h = { z: bas0.k.z, x: bas0.k.x - dx / r.width * b[2], y: bas0.k.y + dy / r.height * b[3] }; h.x = Math.min(1 - b[2] / 2, Math.max(b[2] / 2, h.x)); h.y = Math.min(1 - b[3] / 2, Math.max(b[3] / 2, h.y)); oda.git(h); return; }
      }
      if (e.pointerType === 'mouse' && oda && oda.hazir && !oda.yavas && !DURGUN) gozSur((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2);
    });
    function birak(e) {
      if (!bas0) return;
      var r = sahne.getBoundingClientRect(), t = !suruklendi && e.type === 'pointerup'; bas0 = null;
      if (t) { var px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height; ac().then(function () { yuzeySec(oda.yer(px, py).yuzey); }, bos); }
    }
    sahne.addEventListener('pointerup', birak); sahne.addEventListener('pointercancel', birak);
    sahne.addEventListener('dblclick', function (e) { var r = sahne.getBoundingClientRect(); if (oda && oda.hazir) { var y = oda.yer((e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height); yaklas(y.x, y.y); } });

    // Bakış kıpırdadıkça parlak yüzeylerdeki yansıma da kayar
    var gh = [0, 0], g0 = [0, 0], surer = false;
    function gozSur(x, y) {
      gh = [x, y]; if (surer) return; surer = true;
      (function kare() { g0 = [g0[0] + (gh[0] - g0[0]) * .10, g0[1] + (gh[1] - g0[1]) * .10]; oda.goz(g0[0], g0[1]); if (Math.abs(gh[0] - g0[0]) + Math.abs(gh[1] - g0[1]) > .004) requestAnimationFrame(kare); else surer = false; })();
    }

    Y.egim(sahne, function (x, y) { if (oda && oda.hazir && !oda.yavas) gozSur(-x, -y); });

    // ——— Paylaşma ———
    var kopya = el('[data-oda-kopyala]'), indir = el('[data-oda-indir]');
    if (kopya) kopya.addEventListener('click', function () {
      ozet(); var eski = kopya.textContent, son = function (t) { kopya.textContent = t; setTimeout(function () { kopya.textContent = eski; }, 2200); };
      (navigator.clipboard ? navigator.clipboard.writeText(location.href) : Promise.reject()).then(function () { son('Copied'); }, function () { son('Copy it from the address bar'); });
    });
    if (indir) indir.addEventListener('click', function () {
      ac().then(function () { oda.kaydet(function (b) { var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'tayland-tiles-room-' + d.duvar.u + '-' + d.zemin.u + '.jpg'; a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000); }); }, bos);
    });

    // Sayfadaki "aynı oda, on iki karo" bağlantıları ve elle değişen adres odaya yüklenir
    if (tam) window.addEventListener('hashchange', function () {
      if (!adresten()) return;
      paneli(); ozet(); isikYaz(d.gece * 100); kutu.scrollIntoView({ block: 'start', behavior: DURGUN ? 'auto' : 'smooth' });
      ac().then(function () { oda.isik(d.gece); return Promise.all([oda.dose('duvar', karo('duvar')), oda.dose('zemin', karo('zemin'))]); }, bos);
    });

    paneli(); if (!ilkHal) ozet();
    kutu.classList.add('oda-hazir');
    // Ekran kartı varsa oda görünür görünmez canlanır; yoksa ilk seçime ya da farklı bir bağlantıyla gelinene kadar sabit görsel durur
    if (!Y.yavas() || !ilkHal || window.TaylandYavasOlur) ac().then(yakinGoster, bos);
    // Anasayfada bir kez: oda ekrana gelince duvar, ardından zemin yeniden döşenir. Dokunan olursa karışmaz
    if (V.gosteri && !DURGUN && !Y.yavas()) ac().then(function () {
      var dokundu = false, dur = function () { dokundu = true; };
      ['pointerdown', 'keydown', 'input'].forEach(function (t) { kutu.addEventListener(t, dur, { once: true, capture: true }); });
      new IntersectionObserver(function (g, o) {
        if (!g[0].isIntersecting) return;
        o.disconnect();
        ['duvar', 'zemin'].forEach(function (ad, i) { setTimeout(function () { if (dokundu) return; d[ad] = { u: V.gosteri[ad] }; paneli(); ozet(); oda.dose(ad, karo(ad)); }, 900 + i * 900); });
      }, { threshold: .55 }).observe(sahne);
    }, bos);
    kutu.taylandOda = { ac: ac, cizici: function () { return oda; } }; // site/gorsel/odada.js buradan çeker
  };
})();
