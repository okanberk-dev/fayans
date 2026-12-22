/* "Aynı oda, on iki karo" görsellerini canlı odanın kendisinden çeker: node site/gorsel/odada.js [ürün …]
   Önce odanın ışık katmanları (render.py oda) ve site üretilmiş olmalı. Eşler icerik.py'deki ODADA'dan gelir. */
const fs = require('fs'), path = require('path');

require('./sunucu')(async ({ adres, tarayici, KOK }) => {
  const hedef = path.join(KOK, 'gorseller', 'odada'); fs.mkdirSync(hedef, { recursive: true });
  const istenen = process.argv.slice(2), { boyut, esler } = JSON.parse(fs.readFileSync(path.join(KOK, 'site', 'veri', 'odada.json'), 'utf8'));
  const isler = Object.entries(esler).filter(([ad]) => !istenen.length || istenen.includes(ad));
  // İki sayfa yan yana çalışır
  await Promise.all([0, 1].map(async no => {
    const s = await tarayici.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
    await s.addInitScript(() => { window.TaylandYavasOlur = true; Object.defineProperty(window, 'innerWidth', { value: 4000 }); }); // en büyük katmanlar yüklensin
    for (const [i, [ad, [duvar, zemin]]] of isler.entries()) {
      if (i % 2 !== no) continue;
      await s.goto('about:blank'); // yalnızca # değişince tarayıcı sayfayı yeniden yüklemez
      await s.goto(`${adres}room-visualiser/#wall=${duvar}&floor=${zemin}`);
      await s.waitForSelector('[data-oda].canli', { timeout: 90000 });
      const v = await s.evaluate(async boy => {
        const o = document.querySelector('[data-oda]').taylandOda.cizici(); o.boy = boy; o.ciz();
        return document.querySelector('[data-oda] canvas').toDataURL('image/jpeg', .93);
      }, boyut);
      fs.writeFileSync(path.join(hedef, ad + '.jpg'), Buffer.from(v.split(',')[1], 'base64'));
      console.log(ad, boyut.join('×'));
    }
  }));
});
