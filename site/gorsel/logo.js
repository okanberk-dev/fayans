// Sekme simgesinden (docs/favicon.svg) PNG simgeleri çizer: node site/gorsel/logo.js
// İşaretin kendisi ortak.py'deki LOGO_KARO'dan gelir; değişince önce build.py çalışmalı.
const fs = require('fs'), path = require('path');

require('./sunucu')(async ({ adres, tarayici, DOCS }) => {
  for (const [ad, boy] of [['logo-512', 512], ['apple-touch-icon', 180]]) {
    const s = await tarayici.newPage({ viewport: { width: boy, height: boy }, deviceScaleFactor: 1 });
    await s.goto(adres + 'robots.txt');
    await s.setContent(`<style>body{margin:0}img{display:block;width:${boy}px;height:${boy}px}</style><img src="${adres}favicon.svg">`, { waitUntil: 'networkidle' });
    fs.writeFileSync(path.join(DOCS, 'assets', ad + '.png'), await s.screenshot({ type: 'png' }));
    console.log(ad, boy + '×' + boy);
    await s.close();
  }
});
