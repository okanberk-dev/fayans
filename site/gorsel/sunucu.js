// docs/ klasörünü yerel bir adresten sunar ve tarayıcıyı açar; duvar.js ile paylasim.js kullanır.
// Playwright gerekir: npm i -g playwright && npx playwright install chromium
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');

const KOK = path.resolve(__dirname, '../..'), DOCS = path.join(KOK, 'docs');
const TUR = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.txt': 'text/plain; charset=utf-8', '.xml': 'application/xml', '.png': 'image/png', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.avif': 'image/avif', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };

module.exports = async function (is) {
  const s = http.createServer((q, y) => {
    let d = path.normalize(path.join(DOCS, decodeURIComponent(q.url.split('?')[0])));
    if (!d.startsWith(DOCS)) { y.writeHead(403).end(); return; }
    if (d.endsWith(path.sep)) d = path.join(d, 'index.html');
    fs.readFile(d, (hata, veri) => { if (hata) y.writeHead(404).end(); else y.writeHead(200, { 'Content-Type': TUR[path.extname(d)] || 'application/octet-stream' }).end(veri); });
  });
  await new Promise(t => s.listen(0, '127.0.0.1', t));
  // Ekran kartı olmayan makinede de WebGL çalışsın
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  try { await is({ adres: `http://127.0.0.1:${s.address().port}/`, tarayici: b, KOK, DOCS }); }
  finally { await b.close(); s.close(); }
};
