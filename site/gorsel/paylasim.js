/* Paylaşım görsellerini (og:image, 1200×630) çizer: node site/gorsel/paylasim.js [--hepsi]
   Liste site/veri/paylasim.json'dan gelir (build.py yazar). Yalnızca yazısı ya da görseli değişenler yeniden çizilir. */
const fs = require('fs'), yol = require('path');

require('./sunucu')(async ({ adres, tarayici, KOK, DOCS }) => {
  const veri = yol.join(KOK, 'site', 'veri'), durumYolu = yol.join(veri, 'paylasim-durum.json');
  const { marka, liste } = JSON.parse(fs.readFileSync(yol.join(veri, 'paylasim.json'), 'utf8'));
  const durum = fs.existsSync(durumYolu) && !process.argv.includes('--hepsi') ? JSON.parse(fs.readFileSync(durumYolu, 'utf8')) : {};
  const og = yol.join(DOCS, 'assets', 'og');
  const ctx = await tarayici.newContext({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
  const kac = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const logo = '<svg viewBox="0 0 41 41"><path d="M0 0h19v19H0zM0 22h19v19H0zM22 22h19v19H22z"/><path fill="#2140B0" d="M22 0h19v19H22z"/></svg>';
  const stil = `@font-face{font-family:GS;src:url(${adres}assets/fonts/general-sans-500.woff2);font-weight:500}@font-face{font-family:GS;src:url(${adres}assets/fonts/general-sans-400.woff2);font-weight:400}
    *{box-sizing:border-box}body{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;background:#D6D5CF;color:#121417;font-family:GS;-webkit-font-smoothing:antialiased}
    .duvar{position:absolute;inset:0;display:grid;gap:6px}.duvar img{width:100%;height:100%;object-fit:cover;min-width:0;min-height:0}
    .plaka{position:absolute;left:0;bottom:0;max-width:1000px;padding:38px 56px 44px 52px;background:#F4F4F1}
    h1{margin:0;font-weight:500;font-size:84px;line-height:1;letter-spacing:-.042em}p{margin:16px 0 0;font-size:34px;line-height:1.2;letter-spacing:-.012em;color:#555A61}
    .marka{position:absolute;right:0;top:0;display:flex;align-items:center;gap:14px;padding:22px 30px 22px 26px;background:#F4F4F1;font-weight:500;font-size:36px;line-height:1;letter-spacing:-.045em}.marka svg{width:36px;height:36px;fill:#121417}`;

  const isaret = `<div class="marka">${logo}${kac(marka)}</div>`;

  // Anasayfa: başlığın sırın altında durduğu duvarın kendisi, 16 karo eninde
  async function duvar(sayfa) {
    await sayfa.addInitScript(() => { window.SirliYavasOlur = true; addEventListener('DOMContentLoaded', () => {
      const s = document.createElement('style');
      s.textContent = '.ust,main>:not(.kahraman),.alt{display:none!important}.kahraman-alt{opacity:0;height:0;padding:0!important}.kahraman{--kol:16!important;--sat:8.4!important}';
      document.head.append(s);
    }); });
    await sayfa.goto(adres, { waitUntil: 'load' });
    await sayfa.waitForSelector('.kahraman.canli', { timeout: 60000 });
    await sayfa.addStyleTag({ content: stil.slice(stil.indexOf('.marka{')) });
    await sayfa.evaluate(h => document.body.insertAdjacentHTML('beforeend', h), isaret);
    await sayfa.waitForTimeout(1200);
  }

  let n = 0;
  for (const g of liste) {
    const hedef = yol.join(og, g.ad + '.jpg');
    if (durum[g.ad] === g.ozet && fs.existsSync(hedef)) continue;
    const sayfa = await ctx.newPage();
    if (!g.gorseller.length) await duvar(sayfa);
    else {
      await sayfa.goto(adres + 'robots.txt');
      const cok = g.gorseller.length > 1, boy = g.baslik.length > 24 ? 66 : g.baslik.length > 18 ? 74 : 84;
      await sayfa.setContent(`<!doctype html><meta charset="utf-8"><style>${stil}</style><div class="duvar" style="grid-template-columns:repeat(${cok ? 4 : 1},1fr);grid-template-rows:repeat(${cok ? 2 : 1},1fr)">`
        + g.gorseller.map(x => `<img src="${adres}${x}">`).join('') + `</div>${isaret}<div class="plaka"><h1 style="font-size:${boy}px">${kac(g.baslik)}</h1><p>${kac(g.alt)}</p></div>`, { waitUntil: 'networkidle' });
      await sayfa.evaluate(() => document.fonts.ready);
    }
    let kalite = 86, resim;
    do { resim = await sayfa.screenshot({ type: 'jpeg', quality: kalite }); kalite -= 6; } while (resim.length > 220000 && kalite > 50);
    fs.writeFileSync(hedef, resim);
    durum[g.ad] = g.ozet; n++;
    await sayfa.close();
  }
  const temiz = Object.fromEntries(liste.filter(g => durum[g.ad]).map(g => [g.ad, durum[g.ad]]));
  fs.writeFileSync(durumYolu, JSON.stringify(temiz, null, 1) + '\n');
  console.log(`${n} paylaşım görseli çizildi, ${liste.length - n} tanesi güncel.`);
});
