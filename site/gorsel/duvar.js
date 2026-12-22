// Anasayfadaki sırlı duvarın sabit görselini çeker: node site/gorsel/duvar.js
// Sayfa önce bu görselle açılır, WebGL hazır olunca aynı ölçüdeki canlı çizim üstüne gelir.
const fs = require('fs'), path = require('path');

require('./sunucu')(async ({ adres, tarayici, KOK }) => {
  const hedef = path.join(KOK, 'gorseller', 'duvar'); fs.mkdirSync(hedef, { recursive: true });
  const s = await tarayici.newPage({ deviceScaleFactor: 1 });
  await s.goto(adres);
  await s.addScriptTag({ url: 'assets/surface.js' });
  for (const [ad, kol, sat, w, h] of [['genis', 16, 6, 2400, 900], ['orta', 12, 6, 1800, 900], ['dar', 6, 6, 1080, 1080]]) {
    const v = await s.evaluate(async ([kol, sat, w, h]) => {
      const t = document.createElement('canvas');
      t.style.cssText = `position:fixed;left:0;top:0;z-index:99;width:${w}px;height:${h}px;max-width:none`; document.body.append(t);
      const y = window.TaylandYuzey(t, Object.assign(window.TaylandDuvarAyari(kol, sat), { yavasOlur: true, enCokPx: 1e8 }));
      y.ayar.d1 = await y.doku('assets/textures/chalk-glaze.webp'); y.ciz();
      const v = t.toDataURL('image/jpeg', .96); t.remove(); return v;
    }, [kol, sat, w, h]);
    fs.writeFileSync(path.join(hedef, ad + '.jpg'), Buffer.from(v.split(',')[1], 'base64'));
    console.log(ad, w + '×' + h);
  }
});
