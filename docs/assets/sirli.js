/* Sırlı Seramik — site etkileşimleri.
   Sayfa JS olmadan da okunur; bu dosya yalnızca ek kolaylık getirir. */
(function () {
  'use strict';

  var KOK = document.documentElement.getAttribute('data-kok') || './';
  var SAYI = new Intl.NumberFormat('tr-TR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  var TAM = new Intl.NumberFormat('tr-TR');

  function $(s, k) { return (k || document).querySelector(s); }
  function $$(s, k) { return Array.prototype.slice.call((k || document).querySelectorAll(s)); }
  function sayi(v) { var n = parseFloat(String(v).replace(',', '.')); return isFinite(n) && n > 0 ? n : 0; }
  function boyut(e) { return String(e).split('×').map(function (x) { return parseFloat(x.replace(',', '.')); }); }
  function yerTutucu(v) { return !v || String(v).indexOf('[') !== -1; }
  function bas(grup, secilen) { grup.forEach(function (b) { b.setAttribute('aria-pressed', b === secilen ? 'true' : 'false'); }); }
  function json(id) { var el = document.getElementById(id); if (!el) return null; try { return JSON.parse(el.textContent); } catch (e) { return null; } }

  /* ——— Mobil menü ——— */
  var menuDugme = $('.menu-dugme');
  if (menuDugme) {
    var kapat = function () {
      document.body.classList.remove('menu-acik');
      menuDugme.setAttribute('aria-expanded', 'false');
      menuDugme.textContent = 'Menü';
    };
    menuDugme.addEventListener('click', function () {
      var acik = document.body.classList.toggle('menu-acik');
      menuDugme.setAttribute('aria-expanded', acik ? 'true' : 'false');
      menuDugme.textContent = acik ? 'Kapat' : 'Menü';
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && document.body.classList.contains('menu-acik')) { kapat(); menuDugme.focus(); } });
    window.matchMedia('(min-width: 901px)').addEventListener('change', function (m) { if (m.matches) kapat(); });
  }

  /* ——— Sepet (tarayıcıda saklanır, sunucuya gitmez) ——— */
  var ANAHTAR = 'sirli-sepet-v1';
  function sepetOku() { try { return JSON.parse(localStorage.getItem(ANAHTAR)) || {}; } catch (e) { return {}; } }
  function sepetYaz(s) { try { localStorage.setItem(ANAHTAR, JSON.stringify(s)); } catch (e) { /* gizli mod */ } sayacGuncelle(); }
  function sayacGuncelle() {
    var n = Object.keys(sepetOku()).length;
    $$('[data-sepet-sayi]').forEach(function (el) { el.textContent = n; });
  }
  function sepeteEkle(slug, ebat, adet) {
    var s = sepetOku(), k = slug + '|' + ebat;
    s[k] = { slug: slug, ebat: ebat, adet: (s[k] ? s[k].adet : 0) + adet };
    sepetYaz(s);
  }
  sayacGuncelle();
  window.addEventListener('storage', sayacGuncelle);

  /* ——— Anasayfa: karo duvarını karıştır ——— */
  $$('[data-karistir]').forEach(function (d) {
    var izgara = $('.duvar-izgara', d.closest('[data-duvar]'));
    d.addEventListener('click', function () {
      var ogeler = Array.prototype.slice.call(izgara.children);
      for (var i = ogeler.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = ogeler[i]; ogeler[i] = ogeler[j]; ogeler[j] = t; }
      ogeler.forEach(function (o) { izgara.appendChild(o); });
    });
  });

  /* ——— Koleksiyon filtreleri ——— */
  var filtreKok = $('[data-filtre-kok]');
  if (filtreKok) {
    var ogeler = $$('[data-urun-oge]');
    var liste = $('[data-urun-liste]');
    var secim = { malzeme: '', yuzey: '', alan: '', kategori: '' };
    var sira = 'yeni';
    var params = new URLSearchParams(location.search);
    Object.keys(secim).forEach(function (k) { if (params.get(k)) secim[k] = params.get(k); });
    if (params.get('sirala')) sira = params.get('sirala');

    var uygula = function () {
      var gorunen = 0;
      ogeler.forEach(function (o) {
        var uyar = (!secim.malzeme || o.dataset.malzeme === secim.malzeme) &&
          (!secim.yuzey || o.dataset.yuzey === secim.yuzey) &&
          (!secim.alan || o.dataset.alan.split(' ').indexOf(secim.alan) !== -1) &&
          (!secim.kategori || o.dataset.kategori === secim.kategori);
        o.hidden = !uyar;
        if (uyar) gorunen++;
      });
      var sirali = ogeler.slice().sort(function (a, b) {
        if (sira === 'buyuk') return sayi(b.dataset.alanCm2) - sayi(a.dataset.alanCm2);
        if (sira === 'kucuk') return sayi(a.dataset.alanCm2) - sayi(b.dataset.alanCm2);
        if (sira === 'ad') return a.dataset.ad.localeCompare(b.dataset.ad, 'tr');
        return sayi(a.dataset.sira) - sayi(b.dataset.sira);
      });
      sirali.forEach(function (o) { liste.appendChild(o); });
      $$('[data-sayac]').forEach(function (el) { el.textContent = gorunen + ' ürün'; });
      var bos = $('[data-bos]'); if (bos) bos.hidden = gorunen > 0;
      $$('[data-filtre]', filtreKok).forEach(function (b) { b.setAttribute('aria-pressed', secim[b.dataset.filtre] === b.dataset.deger ? 'true' : 'false'); });
      var sel = $('[data-sirala]'); if (sel) sel.value = sira;
      var p = new URLSearchParams();
      Object.keys(secim).forEach(function (k) { if (secim[k]) p.set(k, secim[k]); });
      if (sira !== 'yeni') p.set('sirala', sira);
      var q = p.toString();
      history.replaceState(null, '', location.pathname + (q ? '?' + q : ''));
    };
    $$('[data-filtre]', filtreKok).forEach(function (b) {
      b.addEventListener('click', function () { secim[b.dataset.filtre] = b.dataset.deger; uygula(); });
    });
    var sel = $('[data-sirala]');
    if (sel) sel.addEventListener('change', function () { sira = sel.value; uygula(); });
    $$('[data-temizle]').forEach(function (b) { b.addEventListener('click', function () { Object.keys(secim).forEach(function (k) { secim[k] = ''; }); uygula(); }); });
    uygula();
  }

  /* ——— Ürün: döşeme önizleyici ——— */
  function rast(n) { var x = Math.sin(n + 1) * 10000; return x - Math.floor(x); }
  $$('[data-onizleme]').forEach(function (kok) {
    var alan = $('[data-onizleme-alan]', kok);
    var not = $('[data-onizleme-not]', kok);
    var durum = { ebat: kok.dataset.ebat, doku: kok.dataset.doku, derz: kok.dataset.derz || '#EDEBE4', mm: sayi(kok.dataset.mm) || 2, desen: kok.dataset.desen || 'duz' };
    var dondur = kok.dataset.dondur !== '0';
    var tekrar = Math.max(1, Math.round(sayi(kok.dataset.tekrar)) || 1);
    var ciz = function () {
      var b = boyut(durum.ebat), w = b[0], h = b[1];
      var A = sayi(kok.dataset.alanCm) || Math.max(60, Math.round(2 * Math.max(w, h)));
      var W = alan.clientWidth; if (!W) return;
      var k = W / A, g = Math.max(1, durum.mm / 10 * k), tw = w * k, th = h * k;
      var sut = Math.ceil(W / (tw + g)) + 2, sat = Math.ceil(W / (th + g)) + 1;
      var kare = dondur && Math.abs(w - h) < 0.01, parca = document.createDocumentFragment();
      alan.style.backgroundColor = durum.derz;
      for (var r = 0; r < sat; r++) {
        var kay = (durum.desen === 'sasirtmali' && r % 2) ? -(tw + g) / 2 : 0;
        for (var c = 0; c < sut; c++) {
          var d = document.createElement('span'), s = rast(r * 7919 + c * 104729);
          d.className = 'karo';
          d.style.cssText = 'left:' + (kay + c * (tw + g)) + 'px;top:' + (r * (th + g)) + 'px;width:' + tw + 'px;height:' + th + 'px;background-image:url("' + durum.doku + '")';
          if (tekrar > 1) {
            d.style.backgroundSize = (tekrar * 100) + '% ' + (tekrar * 100) + '%';
            d.style.backgroundPosition = ((c % tekrar) / (tekrar - 1) * 100) + '% ' + ((r % tekrar) / (tekrar - 1) * 100) + '%';
          }
          if (dondur) d.style.transform = kare ? 'rotate(' + (Math.floor(s * 4) * 90) + 'deg)' : 'scale(' + (s < 0.5 ? 1 : -1) + ',' + (rast(s * 1e4) < 0.5 ? 1 : -1) + ')';
          parca.appendChild(d);
        }
      }
      alan.replaceChildren(parca);
      if (not) not.textContent = A + '×' + A + ' cm alan · ' + durum.ebat + ' cm karo · ' + String(durum.mm).replace('.', ',') + ' mm derz · ' + (durum.desen === 'duz' ? 'düz' : 'şaşırtmalı');
    };
    [['derz', 'derz'], ['derzMm', 'mm'], ['desen', 'desen']].forEach(function (cift) {
      var sec = '[data-' + cift[0].replace(/[A-Z]/g, function (m) { return '-' + m.toLowerCase(); }) + ']';
      var grup = $$(sec, kok);
      grup.forEach(function (b) {
        b.addEventListener('click', function () {
          durum[cift[1]] = cift[1] === 'mm' ? sayi(b.dataset[cift[0]]) : b.dataset[cift[0]];
          bas(grup, b); ciz();
        });
      });
    });
    document.addEventListener('sirli:ebat', function (e) { durum.ebat = e.detail; ciz(); });
    var bekle; new ResizeObserver(function () { clearTimeout(bekle); bekle = setTimeout(ciz, 60); }).observe(alan);
    ciz();
  });

  /* ——— Ürün: ölçü seçimi, kutu hesabı, sepete ekle ——— */
  var urun = json('urun-veri');
  if (urun) {
    var ebat = urun.varsayilan;
    var hesap = $('[data-hesap]');
    var basiliFire = hesap && $('[data-fire][aria-pressed="true"]', hesap);
    var fire = basiliFire ? sayi(basiliFire.dataset.fire) : 10;
    var hesapla = function () {
      if (!hesap) return 0;
      var en = sayi($('[name="en"]', hesap).value), boy = sayi($('[name="boy"]', hesap).value);
      var kutuM2 = urun.kutu[ebat] || 0;
      var alanM2 = en * boy, fireli = alanM2 * (1 + fire / 100), kutu = kutuM2 ? Math.ceil(fireli / kutuM2 - 1e-9) : 0;
      $('[data-sonuc="alan"]', hesap).textContent = SAYI.format(alanM2) + ' m²';
      $('[data-sonuc="fireli"]', hesap).textContent = SAYI.format(fireli) + ' m²';
      $('[data-sonuc="kutu"]', hesap).textContent = TAM.format(kutu);
      $$('[data-kutu-m2]').forEach(function (el) { el.textContent = SAYI.format(kutuM2); });
      $$('[data-sepete-ekle] [data-adet]').forEach(function (el) { el.textContent = TAM.format(kutu); });
      return kutu;
    };
    $$('[data-ebat-sec]').forEach(function (b, i, grup) {
      b.addEventListener('click', function () {
        ebat = b.dataset.ebatSec; bas(grup, b);
        $$('[data-ebat-yazi]').forEach(function (el) { el.textContent = ebat; });
        document.dispatchEvent(new CustomEvent('sirli:ebat', { detail: ebat }));
        hesapla();
      });
    });
    if (hesap) {
      $$('input', hesap).forEach(function (inp) { inp.addEventListener('input', hesapla); });
      var fireGrup = $$('[data-fire]', hesap);
      fireGrup.forEach(function (b) { b.addEventListener('click', function () { fire = sayi(b.dataset.fire); bas(fireGrup, b); hesapla(); }); });
      hesap.addEventListener('submit', function (e) { e.preventDefault(); });
    }
    var duyuru = $('[data-duyuru]');
    $$('[data-sepete-ekle]').forEach(function (b) {
      b.addEventListener('click', function () {
        var kutu = hesapla() || 1;
        sepeteEkle(urun.slug, ebat, kutu);
        if (duyuru) duyuru.textContent = urun.ad + ' (' + ebat + ' cm), ' + kutu + ' kutu sepete eklendi.';
      });
    });
    hesapla();
  }

  /* ——— Tam hesaplayıcı ——— */
  var tam = $('[data-tam-hesap]');
  if (tam) {
    var yuzeyler = $('[data-yuzeyler]', tam), bosluklar = $('[data-bosluklar]', tam);
    var sablon = $('#yuzey-sablon');
    var satirEkle = function (hedef, ad, en, boy) {
      var dugum = sablon.content.firstElementChild.cloneNode(true);
      $('[name="ad"]', dugum).value = ad || ''; $('[name="en"]', dugum).value = en || ''; $('[name="boy"]', dugum).value = boy || '';
      $('[name="ad"]', dugum).placeholder = hedef === bosluklar ? 'Kapı, pencere…' : 'Duvar, zemin…';
      $('.sil', dugum).addEventListener('click', function () { dugum.remove(); hesapla2(); });
      $$('input', dugum).forEach(function (i) { i.addEventListener('input', hesapla2); });
      hedef.appendChild(dugum);
    };
    var topla = function (k) { return $$('.yuzey-satir', k).reduce(function (t, s) { return t + sayi($('[name="en"]', s).value) * sayi($('[name="boy"]', s).value); }, 0); };
    var urunSec = $('[name="urun"]', tam), kutuGir = $('[name="kutu"]', tam), fireSec = $('[name="fire"]', tam);
    var hesapla2 = function () {
      var net = Math.max(0, topla(yuzeyler) - topla(bosluklar));
      var f = sayi(fireSec.value), fireli = net * (1 + f / 100), kutuM2 = sayi(kutuGir.value);
      var kutu = kutuM2 ? Math.ceil(fireli / kutuM2 - 1e-9) : 0;
      $('[data-sonuc="net"]', tam).textContent = SAYI.format(net) + ' m²';
      $('[data-sonuc="fireli"]', tam).textContent = SAYI.format(fireli) + ' m²';
      $('[data-sonuc="kutu"]', tam).textContent = kutuM2 ? TAM.format(kutu) : '—';
      var opt = urunSec.selectedOptions[0], adetEl = $('[data-sonuc="adet"]', tam);
      if (opt && opt.dataset.ebat && kutuM2) {
        var b = boyut(opt.dataset.ebat), karo = b[0] * b[1] / 10000;
        adetEl.textContent = 'Yaklaşık ' + TAM.format(Math.ceil(fireli / karo)) + ' karo · ' + TAM.format(kutu) + ' kutu = ' + SAYI.format(kutu * kutuM2) + ' m²';
      } else { adetEl.textContent = kutuM2 ? TAM.format(kutu) + ' kutu = ' + SAYI.format(kutu * kutuM2) + ' m²' : 'Kutu m² değerini girin.'; }
    };
    urunSec.addEventListener('change', function () { var o = urunSec.selectedOptions[0]; if (o && o.dataset.kutu) kutuGir.value = o.dataset.kutu; hesapla2(); });
    [kutuGir, fireSec].forEach(function (el) { el.addEventListener('input', hesapla2); el.addEventListener('change', hesapla2); });
    $('[data-yuzey-ekle]', tam).addEventListener('click', function () { satirEkle(yuzeyler); hesapla2(); });
    $('[data-bosluk-ekle]', tam).addEventListener('click', function () { satirEkle(bosluklar); hesapla2(); });
    tam.addEventListener('submit', function (e) { e.preventDefault(); });
    satirEkle(yuzeyler, 'Duvar 1', '3', '2,4');
    satirEkle(bosluklar, 'Kapı', '0,9', '2,1');
    hesapla2();
  }

  /* ——— Sepet sayfası ——— */
  var sepetKok = $('[data-sepet-sayfa]');
  if (sepetKok) {
    var katalog = json('katalog') || {};
    var listeEl = $('[data-sepet-liste]', sepetKok), doluEl = $('[data-sepet-dolu]', sepetKok), bosEl = $('[data-sepet-bos]', sepetKok);
    var wa = sepetKok.dataset.whatsapp, ep = sepetKok.dataset.eposta;
    var mesajOlustur = function (s) {
      var satirlar = Object.keys(s).map(function (k) { var o = s[k], u = katalog[o.slug] || { ad: o.slug }; return '- ' + u.ad + ' ' + o.ebat + ' cm: ' + o.adet + ' kutu'; });
      return 'Merhaba, aşağıdaki ürünler için fiyat teklifi almak istiyorum:\n' + satirlar.join('\n');
    };
    var ciz2 = function () {
      var s = sepetOku(), anahtarlar = Object.keys(s).filter(function (k) { return katalog[s[k].slug]; });
      listeEl.replaceChildren();
      var topM2 = 0, topKutu = 0;
      anahtarlar.forEach(function (k) {
        var o = s[k], u = katalog[o.slug], m2 = (u.kutu[o.ebat] || 0) * o.adet;
        topM2 += m2; topKutu += o.adet;
        var li = document.createElement('li'); li.className = 'sepet-satir';
        li.innerHTML = '<a class="doku" href="' + KOK + u.url + '"><img src="' + KOK + u.gorsel + '" alt="" width="112" height="112" loading="lazy"></a>' +
          '<div class="sepet-satir-bilgi"><a href="' + KOK + u.url + '" style="font-size:18px;font-weight:500;text-decoration:none"></a>' +
          '<span class="mono soluk"></span><div><span class="adet"><button type="button" data-a="-">−</button><span aria-live="polite"></span><button type="button" data-a="+">+</button></span></div></div>' +
          '<div style="display:flex;flex-direction:column;align-items:flex-end;gap:8px"><span>' + SAYI.format(m2) + ' m²</span><button type="button" class="kaldir">Kaldır</button></div>';
        $('.sepet-satir-bilgi a', li).textContent = u.ad;
        $('.mono', li).textContent = o.ebat + ' cm · ' + u.ozet;
        $('.adet span', li).textContent = o.adet + ' kutu';
        $('[data-a="-"]', li).setAttribute('aria-label', u.ad + ': bir kutu azalt');
        $('[data-a="+"]', li).setAttribute('aria-label', u.ad + ': bir kutu ekle');
        $('.kaldir', li).setAttribute('aria-label', u.ad + ' ürününü sepetten kaldır');
        $('[data-a="-"]', li).addEventListener('click', function () { var t = sepetOku(); if (t[k]) { t[k].adet = Math.max(1, t[k].adet - 1); sepetYaz(t); ciz2(); } });
        $('[data-a="+"]', li).addEventListener('click', function () { var t = sepetOku(); if (t[k]) { t[k].adet += 1; sepetYaz(t); ciz2(); } });
        $('.kaldir', li).addEventListener('click', function () { var t = sepetOku(); delete t[k]; sepetYaz(t); ciz2(); });
        listeEl.appendChild(li);
      });
      doluEl.hidden = anahtarlar.length === 0; bosEl.hidden = anahtarlar.length > 0;
      $('[data-ozet="urun"]', sepetKok).textContent = anahtarlar.length;
      $('[data-ozet="kutu"]', sepetKok).textContent = TAM.format(topKutu);
      $('[data-ozet="m2"]', sepetKok).textContent = SAYI.format(topM2) + ' m²';
      var mesaj = mesajOlustur(s), waBtn = $('[data-teklif="whatsapp"]', sepetKok), epBtn = $('[data-teklif="eposta"]', sepetKok);
      if (!yerTutucu(wa)) { waBtn.href = 'https://wa.me/' + wa.replace(/\D/g, '') + '?text=' + encodeURIComponent(mesaj); waBtn.removeAttribute('aria-disabled'); }
      if (!yerTutucu(ep)) { epBtn.href = 'mailto:' + ep + '?subject=' + encodeURIComponent('Fiyat teklifi talebi') + '&body=' + encodeURIComponent(mesaj); epBtn.removeAttribute('aria-disabled'); }
    };
    $$('[aria-disabled="true"]', sepetKok).forEach(function (a) { a.addEventListener('click', function (e) { if (a.getAttribute('aria-disabled') === 'true') e.preventDefault(); }); });
    ciz2();
  }

  /* ——— İletişim: ?konu= ile konu ön seçimi ——— */
  var konuSec = $('select[name="konu"]');
  if (konuSec) {
    var konu = new URLSearchParams(location.search).get('konu');
    if (konu && $('option[value="' + konu.replace(/[^a-z-]/g, '') + '"]', konuSec)) konuSec.value = konu;
  }

  /* ——— E-posta ile iletişim formu (sunucu gerekmez) ——— */
  $$('[data-eposta-form]').forEach(function (f) {
    var durumEl = $('[data-form-durum]', f);
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var ep = f.dataset.eposta;
      if (yerTutucu(ep)) { durumEl.textContent = 'İletişim e-postası henüz eklenmedi. Lütfen telefonla ulaşın.'; return; }
      var veri = new FormData(f), govde = [];
      veri.forEach(function (v, k) { if (k !== 'konu') govde.push(k.charAt(0).toUpperCase() + k.slice(1) + ': ' + v); });
      location.href = 'mailto:' + ep + '?subject=' + encodeURIComponent(veri.get('konu') || 'Web sitesi iletişim') + '&body=' + encodeURIComponent(govde.join('\n'));
      durumEl.textContent = 'E-posta uygulamanız açılıyor…';
    });
  });

  /* ——— Site içi arama ——— */
  var aramaKok = $('[data-arama]');
  if (aramaKok) {
    var girdi = $('input', aramaKok), sonucEl = $('[data-arama-sonuc]'), bilgi = $('[data-arama-bilgi]');
    var norm = function (t) { return String(t).toLocaleLowerCase('tr-TR').replace(/ı/g, 'i').replace(/ş/g, 's').replace(/ğ/g, 'g').replace(/ü/g, 'u').replace(/ö/g, 'o').replace(/ç/g, 'c').replace(/â/g, 'a').replace(/î/g, 'i').replace(/û/g, 'u'); };
    var dizin = [];
    var ara = function () {
      var q = norm(girdi.value.trim()), kelimeler = q.split(/\s+/).filter(Boolean);
      sonucEl.replaceChildren();
      if (!kelimeler.length) { bilgi.textContent = ''; return; }
      var bulunan = dizin.map(function (d) {
        var b = norm(d.b), metin = b + ' ' + norm(d.a) + ' ' + norm(d.k || '');
        if (!kelimeler.every(function (k) { return metin.indexOf(k) !== -1; })) return null;
        var puan = kelimeler.reduce(function (p, k) { return p + (b.indexOf(k) !== -1 ? 3 : 1); }, 0);
        return { d: d, p: puan };
      }).filter(Boolean).sort(function (x, y) { return y.p - x.p; }).slice(0, 30);
      bilgi.textContent = bulunan.length ? bulunan.length + ' sonuç' : 'Sonuç bulunamadı. Başka bir kelime deneyin: porselen, mozaik, derz…';
      bulunan.forEach(function (r) {
        var li = document.createElement('li'), a = document.createElement('a');
        a.href = KOK + r.d.u;
        var tur = document.createElement('span'); tur.className = 'mono soluk'; tur.textContent = r.d.t;
        var st = document.createElement('strong'); st.textContent = r.d.b;
        var p = document.createElement('p'); p.textContent = r.d.a;
        a.appendChild(tur); a.appendChild(document.createElement('br')); a.appendChild(st); a.appendChild(p);
        li.appendChild(a); sonucEl.appendChild(li);
      });
      history.replaceState(null, '', location.pathname + '?q=' + encodeURIComponent(girdi.value.trim()));
    };
    fetch(KOK + 'arama.json').then(function (r) { return r.json(); }).then(function (v) {
      dizin = v;
      var q = new URLSearchParams(location.search).get('q'); if (q) girdi.value = q;
      ara();
    }).catch(function () { bilgi.textContent = 'Arama dizini yüklenemedi.'; });
    girdi.addEventListener('input', ara);
    aramaKok.addEventListener('submit', function (e) { e.preventDefault(); ara(); });
  }
})();
