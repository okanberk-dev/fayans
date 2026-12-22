/* Tayland Tiles — site etkileşimleri.
   Sayfalar bu dosya olmadan da okunur; burada yalnızca ek kolaylıklar vardır. */
(function () {
  'use strict';

  var HTML = document.documentElement;
  var KOK = HTML.getAttribute('data-kok') || './', SURUM = '?v=' + (HTML.getAttribute('data-v') || '');
  var DURGUN = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var IKI = new Intl.NumberFormat('en-GB', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  var KISA = new Intl.NumberFormat('en-GB', { maximumFractionDigits: 3 });
  var BIR = new Intl.NumberFormat('en-GB', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  var TAM = new Intl.NumberFormat('en-GB');

  function $(s, k) { return (k || document).querySelector(s); }
  function $$(s, k) { return Array.prototype.slice.call((k || document).querySelectorAll(s)); }
  function sayi(v) { var n = parseFloat(String(v).replace(',', '.')); return isFinite(n) && n > 0 ? n : 0; }
  function boyut(e) { return String(e).split('×').map(function (x) { return parseFloat(x.replace(',', '.')); }); }
  function bas(grup, secilen) { grup.forEach(function (b) { b.setAttribute('aria-pressed', b === secilen ? 'true' : 'false'); }); }
  function json(id) { var el = document.getElementById(id); if (!el) return null; try { return JSON.parse(el.textContent); } catch (e) { return null; } }
  function yaz(el, metin) { metin = metin.replace(/(\d) (?=(m²|cm|mm|kg|m)(\W|$))/g, '$1\u00a0'); if (el && el.textContent !== metin) el.textContent = metin; }
  function kac(n, tek, cok) { return TAM.format(n) + ' ' + (n === 1 ? tek : cok); }
  function kutuYaz(n) { return kac(n, 'box', 'boxes'); }
  function kutuM2Yaz(x) { return Math.abs(Math.round(x * 100) / 100 - x) < 1e-6 ? IKI.format(x) : KISA.format(x); }
  function bostayken(f) { // sayfa yüklenip tarayıcı boş kaldığında
    var g = function () { (window.requestIdleCallback || function (h) { setTimeout(h, 200); })(f, { timeout: 2500 }); };
    if (document.readyState === 'complete') g(); else window.addEventListener('load', g, { once: true });
  }
  function kutuHesap(alan, fire, kutu) {
    var fireli = alan * (1 + fire / 100);
    return { alan: alan, fireli: fireli, kutu: kutu ? Math.ceil(fireli / kutu - 1e-9) : 0 };
  }

  function acikla(s, fire, kutu) { return IKI.format(s.alan) + ' m² becomes ' + IKI.format(s.fireli) + ' m² with ' + fire + '% wastage. One box covers ' + kutuM2Yaz(kutu) + ' m².'; }

  /* ——— Yüzey çizici yalnızca gerektiğinde yüklenir ——— */
  var betikler = {};
  function betik(ad) {
    return betikler[ad] || (betikler[ad] = new Promise(function (tamam, olmadi) {
      var s = document.createElement('script');
      s.src = KOK + 'assets/' + ad + '.js' + SURUM; s.onload = tamam; s.onerror = olmadi;
      document.head.appendChild(s);
    }));
  }
  function yuzeyYukle() { return betik('surface').then(function () { return window.TaylandYuzey; }); }
  function doku(ad) { return KOK + 'assets/textures/' + ad + '.webp'; }

  // Işığı hedefe yumuşakça taşır; yerine oturunca çizim durur
  function isikSur(y, sonra) {
    var hedef = y.ayar.isik.slice(), calisiyor = false, son = 0, yavas = 0;
    function adim(t) {
      var dt = Math.min(60, t - son || 16); son = t;
      if (dt > 45 && ++yavas === 6 && y.ayar.enCokPx > 5e5) { y.ayar.enCokPx *= .55; yavas = 0; }
      var a = y.ayar.isik, k = 1 - Math.pow(.0016, dt / 1000 * 1.4), dx = hedef[0] - a[0], dy = hedef[1] - a[1];
      y.ayar.isik = [a[0] + dx * k, a[1] + dy * k];
      if (sonra) sonra(dt);
      y.ciz();
      if (Math.abs(dx) + Math.abs(dy) > y.ayar.kadraj * .0008) requestAnimationFrame(adim); else calisiyor = false;
    }
    return function (x, yy) {
      hedef = [x, yy];
      if (!calisiyor) { calisiyor = true; son = performance.now(); requestAnimationFrame(adim); }
    };
  }

  /* ——— Mobil menü ——— */
  var menuDugme = $('.menu-dugme');
  if (menuDugme) {
    var menuAyarla = function (acik) {
      document.body.classList.toggle('menu-acik', acik);
      menuDugme.setAttribute('aria-expanded', acik ? 'true' : 'false');
      menuDugme.textContent = acik ? 'Close' : 'Menu';
      [$('main'), $('.alt'), $('.konum')].forEach(function (el) { if (el) el.inert = acik; });
    };
    menuDugme.addEventListener('click', function () { menuAyarla(!document.body.classList.contains('menu-acik')); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && document.body.classList.contains('menu-acik')) { menuAyarla(false); menuDugme.focus(); } });
    window.matchMedia('(min-width: 62.5em)').addEventListener('change', function (m) { if (m.matches) menuAyarla(false); });
    window.addEventListener('pageshow', function () { menuAyarla(false); });
  }

  /* ——— Yana kayan alanlar: devamı olan kenar solar ——— */
  $$('.tablo-kutu, .oda-karolar').forEach(function (k) {
    var bak = function () { k.classList.toggle('oncesi', k.scrollLeft > 4); k.classList.toggle('devam', k.scrollWidth - k.clientWidth - k.scrollLeft > 4); };
    k.addEventListener('scroll', bak, { passive: true }); new ResizeObserver(bak).observe(k);
  });

  /* ——— Anasayfa: sırlı duvar ——— */
  var kahraman = $('[data-kahraman]');
  if (kahraman && !(navigator.connection && navigator.connection.saveData)) bostayken(function () { yuzeyYukle().then(duvarKur).catch(function () {}); });

  // Duvarın ölçüleri; site/gorsel/duvar.js sabit görseli aynı ayarla çeker
  var SIR = { // sırın kendi huyu: parçadan parçaya ton farkı, ışık gücü, altındaki yazının rengi
    'chalk-glaze': { ton: .085, guc: 1.1, yazi: '#2140B0' }, 'cobalt-glaze': { ton: .26, guc: 1, yazi: '#F4F4F1' }, 'emerald-glaze': { ton: .26, guc: 1, yazi: '#F4F4F1' }
  };
  function duvarAyari(kol, sat, sir) {
    var a = 10.28, K = kol * a, dar = kol < 9, s = SIR[sir || 'chalk-glaze'];
    return { karo: [10, 10], derz: .28, kadraj: K, kok: [-kol / 2 * a + .14, -sat / 2 * a + .14], derzRenk: '#D9D7D0', dalga: 1, parlak: 1, oyna: .035, ton: s.ton, guc: s.guc, yazi1: s.yazi, dokuCm: 34,
      pencere: dar ? [11, 15] : [17, 22], yukseklik: dar ? 56 : 70, isik: dar ? [10, 17] : [K * .12, 16] };
  }
  window.TaylandDuvarAyari = duvarAyari;

  function duvarKur(Yuzey) {
    var kutu = $('.sir-duvar', kahraman), tuval = $('canvas', kutu), yazi = $('.yazi', kahraman), stil = getComputedStyle(kahraman);
    var sir = 'chalk-glaze', olc = function () { return duvarAyari(+stil.getPropertyValue('--kol'), +stil.getPropertyValue('--sat'), sir); };
    tuval.hidden = false;
    var A = olc(); A.yavasOlur = !!window.TaylandYavasOlur; // görsel üreten betikler ekran kartı olmadan da çizdirir
    var y = Yuzey(tuval, A);
    if (!y) { tuval.hidden = true; return; }

    // H1'i aynı yazı tipi ve yerle bir tuvale çizer; çizici onu sırın altına boyar
    function yaziCiz() {
      var r = kutu.getBoundingClientRect(), o = Math.min(window.devicePixelRatio || 1, 2, 2600 / r.width), t = document.createElement('canvas');
      t.width = Math.round(r.width * o); t.height = Math.round(r.height * o);
      var c = t.getContext('2d'), s = getComputedStyle(yazi), px = parseFloat(s.fontSize), ara = parseFloat(s.letterSpacing) || 0, satir = parseFloat(s.lineHeight) || px, yr = yazi.getBoundingClientRect();
      c.scale(o, o); c.font = s.fontWeight + ' ' + px + 'px "General Sans"'; c.fillStyle = '#fff'; c.textBaseline = 'alphabetic';
      var m = c.measureText('S'), ust = m.fontBoundingBoxAscent || px * 1.01, alt = m.fontBoundingBoxDescent || px * .24;
      yazi.innerText.trim().split('\n').forEach(function (metin, i) {
        var tab = yr.top - r.top + i * satir + (satir + ust - alt) / 2; metin = metin.trim();
        for (var j = 0; j < metin.length; j++) c.fillText(metin[j], yr.left - r.left + c.measureText(metin.slice(0, j + 1)).width - c.measureText(metin[j]).width + j * ara, tab);
      });
      y.yazi(t);
    }

    Promise.all([y.doku(doku(sir)), document.fonts.load('500 100px "General Sans"', 'See')]).then(function (d) {
      y.ayar.d1 = d[0]; yaziCiz(); y.ciz();
      kahraman.classList.add('canli');
      if (DURGUN) { sirSecimi(null); return; }

      var isik = isikSur(y), ana = y.ayar.isik.slice(), dokundu = false, kayma = 0;
      var yerles = function () { isik(ana[0], ana[1] + kayma); };
      kutu.addEventListener('pointermove', function (e) {
        if (e.pointerType === 'touch') return;
        dokundu = true;
        var r = kutu.getBoundingClientRect(), k = y.ayar.kadraj / r.width;
        isik((e.clientX - r.left - r.width / 2) * k, -(e.clientY - r.top - r.height / 2) * k);
      });
      kutu.addEventListener('pointerleave', yerles);
      Yuzey.egim(kutu, function (x, yy) { dokundu = true; var K = y.ayar.kadraj; isik(ana[0] + x * K * .46, ana[1] + yy * K * .4); });
      // Kaydırınca ışık da yükselir
      window.addEventListener('scroll', function () {
        var h = kutu.offsetHeight; if (window.scrollY > h * 1.1) return;
        kayma = window.scrollY / h * y.ayar.kadraj * .16; yerles();
      }, { passive: true });
      // Tek seferlik karşılama: ışık yazının üstünden geçip yerine döner
      setTimeout(function () {
        if (dokundu || window.scrollY > 40) return;
        isik(ana[0] - y.ayar.kadraj * .46, ana[1] - 6);
        setTimeout(function () { if (!dokundu) yerles(); }, 1500);
      }, 700);
      sirSecimi(function () { return y.ayar.isik; });
      window.addEventListener('resize', yenile);
      function yenile() { clearTimeout(yenile.b); yenile.b = setTimeout(function () { var N = olc(); y.ayarla(N); ana = N.isik.slice(); yaziCiz(); y.ciz(); yerles(); }, 120); }
    }).catch(function () { tuval.hidden = true; });

    function sirSecimi() {
      var kok = $('[data-sirlar]', kahraman), bag = $('[data-sir-bag]', kahraman), grup = $$('[data-sir]', kok), surec = 0;
      kok.hidden = false;
      grup.forEach(function (b) {
        b.addEventListener('click', function () {
          var yeni = b.dataset.sir; if (yeni === sir) return;
          sir = yeni; bas(grup, b); bag.textContent = b.dataset.ad; bag.href = KOK + 'tiles/' + yeni + '/';
          var no = ++surec;
          y.doku(doku(yeni)).then(function (d) {
            if (no !== surec) return;
            var s1 = { ton: y.ayar.ton, guc: y.ayar.guc }, s2 = SIR[yeni], bit = function () { y.ayarla({ d1: d, d2: null, gecis: 0, yazi1: s2.yazi, ton: s2.ton, guc: s2.guc }); };
            if (DURGUN) { bit(); return; }
            var t0 = performance.now(); y.ayar.d2 = d; y.ayar.yazi2 = s2.yazi;
            (function ilerle(t) {
              if (no !== surec) return;
              var g = Math.min(1, (t - t0) / 1300);
              if (g >= 1) { bit(); return; }
              g = g * g * (3 - 2 * g); y.ayar.gecis = g; y.ayar.ton = s1.ton + (s2.ton - s1.ton) * g; y.ayar.guc = s1.guc + (s2.guc - s1.guc) * g;
              y.ciz(); requestAnimationFrame(ilerle);
            })(t0);
          });
        });
      });
    }
  }

  /* ——— Ürün kartı: üzerine gelince yandan görünüş ——— */
  document.addEventListener('pointerover', function (e) {
    if (e.pointerType !== 'mouse' || !e.target.closest) return;
    var a = e.target.closest('[data-yakin]'); if (!a || a.dataset.oldu) return;
    a.dataset.oldu = '1';
    var im = new Image(); im.className = 'yakin'; im.alt = ''; im.onload = function () { im.classList.add('hazir'); };
    $('.urun-gorsel', a).appendChild(im); im.src = a.dataset.yakin;
  });

  /* ——— Koleksiyon süzgeci ——— */
  var suzgec = $('[data-filtre-kok]');
  if (suzgec) {
    var ogeler = $$('[data-urun-oge]'), liste = $('[data-urun-liste]'), sirala = $('[data-sirala]');
    var secim = { renk: '', malzeme: '', yuzey: '', alan: '' }, ADRES = { renk: 'colour', malzeme: 'material', yuzey: 'finish', alan: 'use' }, dugmeler = $$('[data-filtre]', suzgec), p0 = new URLSearchParams(location.search);
    Object.keys(secim).forEach(function (k) { secim[k] = p0.get(ADRES[k]) || ''; });
    if (p0.get('sort')) sirala.value = p0.get('sort');
    if (!sirala.value) sirala.value = 'newest';
    var uygula = function () {
      var gorunen = 0, sira = sirala.value, dolu = false, p = new URLSearchParams();
      ogeler.forEach(function (o) {
        var uyar = Object.keys(secim).every(function (k) { return !secim[k] || (k === 'malzeme' ? o.dataset[k] === secim[k] : o.dataset[k].split(' ').indexOf(secim[k]) !== -1); });
        o.hidden = !uyar; if (uyar) gorunen++;
      });
      ogeler.slice().sort(function (a, b) {
        if (sira === 'largest') return sayi(b.dataset.alanCm2) - sayi(a.dataset.alanCm2);
        if (sira === 'smallest') return sayi(a.dataset.alanCm2) - sayi(b.dataset.alanCm2);
        if (sira === 'name') return a.dataset.ad.localeCompare(b.dataset.ad, 'en');
        return sayi(a.dataset.sira) - sayi(b.dataset.sira);
      }).forEach(function (o) { liste.appendChild(o); });
      dugmeler.forEach(function (b) { b.setAttribute('aria-pressed', secim[b.dataset.filtre] === b.dataset.deger ? 'true' : 'false'); });
      Object.keys(secim).forEach(function (k) { if (secim[k]) { p.set(ADRES[k], secim[k]); dolu = true; } });
      if (sira !== 'newest') p.set('sort', sira);
      yaz($('[data-sayac]'), kac(gorunen, 'tile', 'tiles'));
      $('[data-bos]').hidden = gorunen > 0;
      $('.sayac [data-temizle]').hidden = !dolu || !gorunen;
      history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : ''));
    };
    var gecisle = function () { if (document.startViewTransition && !DURGUN) document.startViewTransition(uygula); else uygula(); };
    dugmeler.forEach(function (b) { b.addEventListener('click', function () { var f = b.dataset.filtre; secim[f] = secim[f] === b.dataset.deger ? '' : b.dataset.deger; gecisle(); }); });
    sirala.addEventListener('change', gecisle);
    $$('[data-temizle]').forEach(function (b) { b.addEventListener('click', function () { Object.keys(secim).forEach(function (k) { secim[k] = ''; }); gecisle(); }); });
    var ac = $('[data-suzgec-ac]'), genislet = function () { suzgec.classList.add('acik'); ac.setAttribute('aria-expanded', 'true'); };
    ac.addEventListener('click', function () { genislet(); $('fieldset:nth-of-type(2) button', suzgec).focus(); });
    if (secim.malzeme || secim.yuzey || secim.alan || sirala.value !== 'newest') genislet();
    if (location.search) uygula();
  }

  /* ——— Canlı oda: ekrana yaklaşınca, veri tasarrufu açıksa ilk dokunuşta yüklenir ——— */
  var odaKok = $('[data-oda]');
  if (odaKok) (function () {
    var erken = null, tut = function (e) { erken = e.target.closest('button'); };
    odaKok.addEventListener('click', tut);
    function yukle() {
      yuzeyYukle().then(function () { return betik('room'); }).then(function () {
        window.TaylandOda(odaKok, KOK); odaKok.removeEventListener('click', tut);
        if (erken) erken.click(); // oda yüklenirken basılan düğme
      }).catch(function () { odaKok.classList.add('oda-yok'); });
    }
    if (navigator.connection && navigator.connection.saveData) { odaKok.addEventListener('click', yukle, { once: true }); return; }
    bostayken(function () { new IntersectionObserver(function (g, o) { if (g[0].isIntersecting) { o.disconnect(); yukle(); } }, { rootMargin: '500px 0px' }).observe(odaKok); });
  })();

  /* ——— Ürün: döşeme önizleyici ——— */
  var on = $('[data-onizleme]');
  if (on) (function () {
    var v = json('onizleme-veri'), alan = $('.onizleme-alan', on), tuval = $('canvas', alan), ayarlar = $('[data-ayarlar]', on), desenKok = $('[data-desenler]', on), mmGir = $('[data-derz-mm]', on);
    var d = { ebat: v.ebat, derzRenk: v.derzRenk, mm: v.derz * 10, desen: v.desen, uzak: 1 }, y = null, bekleyen = null, isik = null;

    // İlk ebadın döşeme düğmeleri HTML'de hazırdır; ebat değişince liste yeniden kurulur
    function desenKur() {
      var l = v.desenler[d.ebat];
      if (!l.some(function (x) { return x[0] === d.desen; })) d.desen = l[0][0];
      desenKok.closest('fieldset').hidden = l.length < 2;
      desenKok.replaceChildren.apply(desenKok, l.map(function (x) {
        var b = document.createElement('button'); b.type = 'button'; b.dataset.desen = x[0]; b.textContent = x[1]; b.setAttribute('aria-pressed', x[0] === d.desen ? 'true' : 'false');
        return b;
      }));
    }
    desenKok.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) { d.desen = b.dataset.desen; bas($$('button', desenKok), b); degis(); } });
    function ayar() {
      var ilk = d.ebat === v.ebat, b = ilk ? v.karo : boyut(d.ebat), uz = Math.max(b[0], b[1]), kis = Math.min(b[0], b[1]);
      var K0 = ilk ? v.kadraj : Math.max(v.kadraj, uz * 2.6), K = K0 * d.uzak, k = d.desen === 'vertical' ? [kis, uz] : d.desen === 'straight' ? b : [uz, kis], g = d.mm / 10;
      // Ortadaki karo yerinde kalsın: ızgara onun sol alt köşesinden kurulur
      var kok = [0, 1].map(function (i) { var a = v.karo[i] + v.derz; return ilk ? v.kok[i] + Math.floor(-v.kok[i] / a) * a : -k[i] * .4; });
      return { karo: k, derz: g, derzRenk: d.derzRenk, desen: { horizontal: 'straight', vertical: 'straight' }[d.desen] || d.desen, kadraj: K, kok: kok, parlak: v.parlak, dalga: v.dalga, oyna: v.oyna, ton: v.ton,
        dokuCm: v.dokuCm, dokuKare: v.dokuKare, kabart: v.kabart, pencere: [K0 * .27, K0 * .31], yukseklik: Math.max(55, K0 * .85) };
    }
    function anaIsik() { var K = y.ayar.kadraj; return [-K * .25, K * .16]; }
    function degis() {
      baslat().then(function () { if (y) { var i = y.ayar.isik; y.ayarla(ayar()); if (!isik) i = anaIsik(); y.ayarla({ isik: i }); goster(); if (isik) { i = anaIsik(); isik(i[0], i[1]); } } });
    }
    function goster() { on.classList.add('canli'); }
    function baslat() {
      return bekleyen || (bekleyen = yuzeyYukle().then(function (Yuzey) {
        tuval.hidden = false;
        var a = ayar(); a.yavasOlur = true; a.isik = [-a.kadraj * .25, a.kadraj * .16];
        y = Yuzey(tuval, a);
        if (!y) throw 0;
        if (y.yavas) y.ayar.enCokPx = 4e5;
        return y.doku(doku(v.doku)).then(function (t) {
          y.ayar.d1 = t; y.ciz(); goster();
          if (!y.yavas && !DURGUN) {
            isik = isikSur(y);
            alan.addEventListener('pointermove', function (e) { var r = alan.getBoundingClientRect(), k = y.ayar.kadraj / r.width; isik((e.clientX - r.left - r.width / 2) * k, -(e.clientY - r.top - r.height / 2) * k); });
            alan.addEventListener('pointerleave', function () { var i = anaIsik(); isik(i[0], i[1]); });
            Yuzey.egim(alan, function (x, yy) { var i = anaIsik(), K = y.ayar.kadraj; isik(i[0] + x * K * .5, i[1] + yy * K * .45); });
          }
          new ResizeObserver(function () { y.iste(); }).observe(alan);
        });
      }).catch(function () { y = null; tuval.hidden = true; ayarlar.classList.add('kapali'); }));
    }
    var renkler = $$('[data-derz]', on);
    renkler.forEach(function (b) { b.addEventListener('click', function () { d.derzRenk = b.dataset.derz; bas(renkler, b); degis(); }); });
    var uzaklar = $$('[data-uzak]', on);
    uzaklar.forEach(function (b) { b.addEventListener('click', function () { d.uzak = +b.dataset.uzak; bas(uzaklar, b); degis(); }); });
    var mmYaz = function () { var t = KISA.format(d.mm) + ' mm'; yaz($('[data-mm]', on), t); mmGir.setAttribute('aria-valuetext', t); };
    mmGir.addEventListener('input', function () { d.mm = +mmGir.value; mmYaz(); degis(); });
    document.addEventListener('karo:ebat', function (e) { d.ebat = e.detail; desenKur(); degis(); });
    // Ekran kartı varsa ışık hemen canlanır; yoksa ilk ayar değişene kadar sabit görsel durur
    bostayken(function () { new IntersectionObserver(function (g, o) { if (g[0].isIntersecting) { o.disconnect(); yuzeyYukle().then(function (Y) { if (!Y.yavas()) baslat(); }, function () {}); } }).observe(alan); });
  })();

  /* ——— Ürün: ebat, kutu hesabı ve iletişim bağlantısı ——— */
  var urun = json('urun-veri');
  if (urun) (function () {
    var h = $('[data-hesap]'), ebat = urun.varsayilan;
    var hesapla = function () {
      var k = urun.kutu[ebat], fire = sayi(h.elements.fire.value), s = kutuHesap(sayi(h.elements.en.value) * sayi(h.elements.boy.value), fire, k);
      yaz($('[data-sonuc="kutu"]', h), kutuYaz(s.kutu));
      yaz($('[data-sonuc="aciklama"]', h), s.alan ? acikla(s, fire, k) : 'Enter the width and height in metres.');
      $$('[data-ulas]').forEach(function (a) {
        var miktar = ebat + ' cm' + (a.dataset.ulas === 'quote' && s.kutu ? ', ' + kutuYaz(s.kutu) + ' (' + IKI.format(s.kutu * k) + ' m²)' : '');
        a.href = KOK + 'contact/?topic=' + a.dataset.ulas + '&product=' + encodeURIComponent(urun.slug) + '&quantity=' + encodeURIComponent(miktar) + '#form';
      });
    };
    $$('[data-ebat-sec]').forEach(function (b, i, grup) {
      b.addEventListener('click', function () { ebat = b.dataset.ebatSec; bas(grup, b); document.dispatchEvent(new CustomEvent('karo:ebat', { detail: ebat })); hesapla(); });
    });
    h.addEventListener('input', hesapla); h.addEventListener('submit', function (e) { e.preventDefault(); });
    hesapla();
  })();

  /* ——— Anasayfa: cümleyle hesap ——— */
  var cumle = $('[data-cumle]');
  if (cumle) {
    var cumleHesap = function () {
      var o = cumle.elements.urun.selectedOptions[0], k = sayi(o.dataset.kutu), s = kutuHesap(sayi(cumle.elements.en.value) * sayi(cumle.elements.boy.value), 10, k);
      yaz($('[data-sonuc="kutu"] strong', cumle), kutuYaz(s.kutu));
      yaz($('[data-sonuc="aciklama"]', cumle), acikla(s, 10, k));
    };
    cumle.addEventListener('input', cumleHesap); cumle.addEventListener('submit', function (e) { e.preventDefault(); });
    cumleHesap();
  }

  /* ——— Fayans hesaplama ——— */
  var SVG = 'http://www.w3.org/2000/svg';
  function sek(ad, oz, metin) { var el = document.createElementNS(SVG, ad); Object.keys(oz).forEach(function (k) { el.setAttribute(k, oz[k]); }); if (metin) el.textContent = metin; return el; }

  var tam = $('[data-tam-hesap]');
  if (tam) (function () {
    var yuzeyler = $('[data-yuzeyler]', tam), bosluklar = $('[data-bosluklar]', tam), sablon = $('#yuzey-sablon'), svg = $('[data-cizim]', tam), el = tam.elements;
    var satirlar = function (k) { return $$('.yuzey-satir', k).map(function (s) { return { ad: $('[name="ad"]', s).value.trim(), en: sayi($('[name="en"]', s).value), boy: sayi($('[name="boy"]', s).value) }; }).filter(function (s) { return s.en && s.boy; }); };
    var topla = function (l) { return l.reduce(function (t, s) { return t + s.en * s.boy; }, 0); };
    var ekle = function (hedef, ad) {
      var n = sablon.content.firstElementChild.cloneNode(true), g = $('input', n);
      g.value = ad; g.placeholder = 'Window';
      hedef.appendChild(n); g.focus(); hesapla();
    };
    function ciz(yl, bl, secenek) {
      var W = 640, H = 400, bosX = 22, yazi = Math.min(27, 15 * W / (svg.clientWidth || W)), topEn = yl.reduce(function (t, s) { return t + s.en; }, 0), enBoy = Math.max.apply(null, yl.map(function (s) { return s.boy; }).concat(.1));
      var k = Math.min((W - 40 - bosX * (yl.length - 1)) / (topEn || 1), (H - 32 - yazi * 3.6) / enBoy), x = (W - topEn * k - bosX * (yl.length - 1)) / 2, taban = H - yazi * 3.6, ic = [];
      var e = secenek && secenek.dataset.ebat ? boyut(secenek.dataset.ebat) : null, buyuk = yl.reduce(function (b, s, i) { return s.en * s.boy > yl[b].en * yl[b].boy ? i : b; }, 0);
      if (e) {
        var pw = Math.max(e[0] / 100 * k, 5), ph = Math.max(e[1] / 100 * k, 5), p = sek('pattern', { id: 'karo', width: pw, height: ph, patternUnits: 'userSpaceOnUse', y: taban });
        p.appendChild(sek('path', { d: 'M' + pw + ' 0V' + ph + 'H0', fill: 'none', stroke: '#F4F4F1', 'stroke-width': Math.min(1.2, pw * .12) })); ic.push(p);
      }
      yl.forEach(function (s, i) {
        var w = s.en * k, h = s.boy * k;
        ic.push(sek('rect', { x: x, y: taban - h, width: w, height: h, fill: secenek && secenek.dataset.renk || '#2140B0' }));
        if (e) ic.push(sek('rect', { x: x, y: taban - h, width: w, height: h, fill: 'url(#karo)' }));
        ic.push(sek('rect', { x: x, y: taban - h, width: w, height: h, fill: 'none', stroke: '#121417', 'stroke-width': 1 }));
        if (i === buyuk) { var bx = x + 14; bl.forEach(function (b) { var bw = Math.min(b.en * k, w - (bx - x) - 4), bh = Math.min(b.boy * k, h); if (bw > 2) ic.push(sek('rect', { x: bx, y: b.boy > 1.7 ? taban - bh : taban - h + (h - bh) * .4, width: bw, height: bh, fill: '#FBFBF9', stroke: '#121417', 'stroke-width': 1 })); bx += bw + 12; }); }
        var ad = s.ad || 'Surface ' + (i + 1), olcu = KISA.format(s.en) + ' × ' + KISA.format(s.boy) + ' m';
        if (Math.max(ad.length, olcu.length) * yazi * .5 < w + bosX || yl.length < 2) {
          ic.push(sek('text', { x: x + w / 2, y: taban + yazi * 1.5, 'text-anchor': 'middle', 'font-size': yazi, fill: '#121417' }, ad));
          ic.push(sek('text', { x: x + w / 2, y: taban + yazi * 2.75, 'text-anchor': 'middle', 'font-size': yazi * .92, fill: '#555A61' }, olcu));
        }
        x += w + bosX;
      });
      svg.replaceChildren.apply(svg, ic);
    }
    function hesapla() {
      var yl = satirlar(yuzeyler), bl = satirlar(bosluklar), net = Math.max(0, topla(yl) - topla(bl)), k = sayi(el.kutu.value), fire = sayi(el.fire.value), s = kutuHesap(net, fire, k), o = el.urun.selectedOptions[0];
      yaz($('[data-sonuc="kutu"]', tam), k ? kutuYaz(s.kutu) : 'Enter the m² per box');
      var ek = '';
      if (o && o.dataset.ebat && k) { var b = boyut(o.dataset.ebat); ek = ' That is about ' + TAM.format(Math.ceil(s.fireli / (b[0] * b[1] / 1e4) - 1e-9)) + ' ' + (o.dataset.birim || 'tiles') + '; the boxes you buy cover ' + IKI.format(s.kutu * k) + ' m².'; }
      yaz($('[data-sonuc="aciklama"]', tam), IKI.format(net) + ' m² net becomes ' + IKI.format(s.fireli) + ' m² with ' + fire + '% wastage.' + ek);
      var a = $('[data-ulas-tam]', tam), q = 'topic=quote';
      if (o && o.value && s.kutu) q += '&product=' + encodeURIComponent(o.value.split('|')[0]) + '&quantity=' + encodeURIComponent(o.dataset.ebat + ' cm, ' + kutuYaz(s.kutu) + ' (' + IKI.format(s.kutu * k) + ' m²)');
      a.href = KOK + 'contact/?' + q + '#form';
      ciz(yl.length ? yl : [{ ad: '', en: 1, boy: 1 }], bl, o);
    }
    el.urun.addEventListener('input', function () { var o = el.urun.selectedOptions[0]; if (o.dataset.kutu) el.kutu.value = o.dataset.kutu; }); // formdaki hesaptan önce çalışır
    el.kutu.addEventListener('input', function () { el.urun.value = ''; });
    tam.addEventListener('input', hesapla); tam.addEventListener('submit', function (e) { e.preventDefault(); });
    $('[data-yuzey-ekle]', tam).addEventListener('click', function () { ekle(yuzeyler, 'Wall ' + (yuzeyler.children.length + 1)); });
    $('[data-bosluk-ekle]', tam).addEventListener('click', function () { ekle(bosluklar, ''); });
    tam.addEventListener('click', function (olay) { var d = olay.target.closest('.sil'); if (d) { d.parentNode.remove(); hesapla(); } });
    hesapla();
  })();

  /* ——— Derz hesaplama ——— */
  var dh = $('[data-derz-hesap]');
  if (dh) (function () {
    var el = dh.elements, svg = $('[data-derz-cizim]', dh);
    function hesapla() {
      var a = sayi(el.en.value) * 10, b = sayi(el.boy.value) * 10, kal = sayi(el.kalinlik.value), dz = sayi(el.derz.value), alan = sayi(el.alan.value);
      var kg = a && b ? (a + b) / (a * b) * kal * dz * 1.6 : 0;
      yaz($('[data-sonuc="kg"]', dh), BIR.format(Math.ceil(kg * alan * 11 - 1e-9) / 10) + ' kg');
      yaz($('[data-sonuc="aciklama"]', dh), 'For ' + KISA.format(alan) + ' m², including 10% extra. 1 m² takes ' + IKI.format(kg) + ' kg.');
      // Kesit: 1 mm = 11 birim
      var o = 11, w = Math.min(dz, 16) * o, h = Math.min(kal, 13) * o, x = 160 - w / 2, u = 168 - h, ic = [], yazi = Math.min(13, 16 * 320 / (svg.clientWidth || 320));
      ic.push(sek('rect', { x: 0, y: 168, width: 320, height: 32, fill: '#E4E3DC' }));
      ic.push(sek('rect', { x: x, y: u + 5, width: w, height: h - 5, fill: '#6E7177' }));
      [[-10, x], [x + w, 330]].forEach(function (p) {
        ic.push(sek('rect', { x: p[0], y: u, width: p[1] - p[0], height: h, fill: '#C9A98C' }));
        ic.push(sek('rect', { x: p[0], y: u, width: p[1] - p[0], height: 6, fill: '#2140B0' }));
      });
      ic.push(sek('text', { x: 160, y: Math.max(16, u - 12), 'text-anchor': 'middle', 'font-size': yazi, fill: '#121417' }, KISA.format(dz) + ' mm joint'));
      ic.push(sek('text', { x: 12, y: u + h / 2 + 7, 'font-size': yazi, fill: '#121417' }, KISA.format(kal) + ' mm tile'));
      ic.push(sek('text', { x: 12, y: 184 + yazi * .35, 'font-size': yazi, fill: '#121417' }, 'adhesive'));
      svg.replaceChildren.apply(svg, ic);
    }
    el.hazir.addEventListener('change', function () { var p = el.hazir.value.split('|'); if (p.length === 4) { el.en.value = p[0]; el.boy.value = p[1]; el.kalinlik.value = p[2]; el.derz.value = p[3]; } hesapla(); });
    [el.en, el.boy].forEach(function (g) { g.addEventListener('input', function () { el.hazir.value = ''; }); });
    dh.addEventListener('input', hesapla); dh.addEventListener('submit', function (e) { e.preventDefault(); });
    hesapla();
  })();

  /* ——— İletişim formu: ürün sayfasından gelen bilgiyle dolar, e-posta ya da WhatsApp ile gider ——— */
  var form = $('[data-eposta-form]');
  if (form) (function () {
    var q = new URLSearchParams(location.search), durum = $('[data-form-durum]', form), eposta = form.dataset.eposta;
    ['topic', 'product'].forEach(function (ad) { var s = form.elements[ad], d = q.get(ad); if (d && $$('option', s).some(function (o) { return o.value === d; })) s.value = d; });
    if (q.get('quantity')) form.elements.quantity.value = q.get('quantity').slice(0, 120);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var el = form.elements, secili = function (s) { return s.value ? s.selectedOptions[0].textContent.replace(/\u00a0/g, ' ') : ''; }, satir = [];
      [['Tile', secili(el.product)], ['Size and quantity', el.quantity.value], ['Name', el.name.value], ['Phone', el.phone.value], ['Email', el.email.value]].forEach(function (s) { if (s[1].trim()) satir.push(s[0] + ': ' + s[1].trim()); });
      var konu = secili(el.topic) + (el.product.value ? ': ' + secili(el.product) : ''), metin = satir.join('\n') + '\n\n' + el.message.value.trim();
      var wa = e.submitter && e.submitter.dataset.kanal === 'whatsapp', pre = document.createElement('pre'), p = document.createElement('p'), b = document.createElement('button');
      p.textContent = wa ? 'Your message is opening in WhatsApp.' : eposta ? 'Your email app is opening. If it does not, copy the message and send it to ' + eposta + '.' : 'Your message is ready, but this site has no email address yet. You can copy the message and keep it.';
      pre.textContent = konu + '\n\n' + metin; b.type = 'button'; b.className = 'dugme kucuk'; b.textContent = 'Copy message';
      b.addEventListener('click', function () { navigator.clipboard.writeText(pre.textContent).then(function () { b.textContent = 'Copied'; }, function () { getSelection().selectAllChildren(pre); b.textContent = 'Selected, now copy it'; }); });
      durum.replaceChildren(p, pre, b); durum.hidden = false;
      if (wa) window.open(form.dataset.whatsapp + '?text=' + encodeURIComponent(konu + '\n\n' + metin), '_blank', 'noopener');
      else if (eposta) location.href = 'mailto:' + eposta + '?subject=' + encodeURIComponent(konu) + '&body=' + encodeURIComponent(metin);
    });
  })();

  /* ——— Rehber: okunan bölümü içindekilerde göster ——— */
  var ic = $$('.icindekiler li a');
  if (ic.length) {
    var hedefler = ic.map(function (a) { return document.getElementById(decodeURIComponent(a.hash.slice(1))); }), bekliyor = false;
    var gozle = function () {
      var etkin = -1; bekliyor = false;
      hedefler.forEach(function (h, i) { if (h && h.getBoundingClientRect().top < 160) etkin = i; });
      ic.forEach(function (a, i) { a.classList.toggle('etkin', i === etkin); });
    };
    window.addEventListener('scroll', function () { if (!bekliyor) { bekliyor = true; requestAnimationFrame(gozle); } }, { passive: true });
    bostayken(gozle);
  }

  /* ——— Site içi arama ——— */
  var arama = $('[data-arama]');
  if (arama) (function () {
    var girdi = $('input', arama), sonuc = $('[data-arama-sonuc]'), bilgi = $('[data-arama-bilgi]'), dizin = [];
    var norm = function (t) { return String(t).toLowerCase().replace(/×/g, 'x').normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    var ara = function () {
      var k = norm(girdi.value.trim()).split(/\s+/).filter(Boolean);
      sonuc.replaceChildren();
      if (!k.length) { yaz(bilgi, ''); return; }
      var l = dizin.map(function (d) {
        if (!k.every(function (x) { return d.m.indexOf(x) !== -1; })) return null;
        return { d: d, p: k.reduce(function (p, x) { return p + (d.n.indexOf(x) !== -1 ? 4 : 1); }, d.t === 'Product' ? 1 : 0) };
      }).filter(Boolean).sort(function (a, b) { return b.p - a.p; });
      yaz(bilgi, l.length ? kac(l.length, 'result', 'results') : 'No results. Try a shorter word: porcelain, mosaic, grout.');
      l.forEach(function (r) {
        var li = document.createElement('li'), a = document.createElement('a'), h = document.createElement('h2'), p = document.createElement('p');
        a.href = KOK + r.d.u; h.textContent = r.d.b; p.textContent = r.d.a; a.append(h, p); li.appendChild(a); sonuc.appendChild(li);
      });
      history.replaceState(null, '', location.pathname + '?q=' + encodeURIComponent(girdi.value.trim()));
    };
    fetch(KOK + 'search.json' + SURUM).then(function (r) { return r.json(); }).then(function (v) {
      dizin = v; dizin.forEach(function (d) { d.n = norm(d.b); d.m = d.n + ' ' + norm(d.a) + ' ' + norm(d.k); });
      var q = new URLSearchParams(location.search).get('q'); if (q) girdi.value = q;
      ara();
    }).catch(function () { yaz(bilgi, 'The search index did not load. Refresh the page.'); });
    girdi.addEventListener('input', ara); arama.addEventListener('submit', function (e) { e.preventDefault(); ara(); });
    $$('[data-arama-oneri] a').forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); girdi.value = a.textContent; ara(); }); });
  })();
})();
