# Sırlı Seramik — web sitesi

`site/` klasörü sitenin kaynağıdır; `docs/` klasörü üretilen, yayına hazır sitedir.
Bağımlılık yoktur: Python 3.8+ yeter. Görseller (WebP, paylaşım görselleri, simgeler) için ImageMagick kullanılır.

```bash
python3 site/build.py
```

Yerelde bakmak için `docs/` klasörünü bir HTTP sunucusuyla açın. Bağlantılar göreli olduğu için alt klasörde de çalışır.

## Yazı tipleri

- **General Sans** (başlık ve metin) ve **IBM Plex Mono** (etiketler) `site/static/fonts/` klasöründen, sitenin kendi sunucusundan yüklenir; Google Fonts ya da başka bir üçüncü taraf kullanılmaz. Lisanslar: `site/static/fonts/LICENSES.md`.
- Paylaşım görsellerinde de General Sans kullanmak için yazı tipinin TrueType (`.ttf`) sürümü `site/.og-fontlari/` klasörüne konur. Bu klasör herkese açık repoya gönderilmez (`.gitignore`); yoksa görseller Arial ile üretilir.

## Doldurulacak bilgiler

Köşeli parantezli her değer bir yer tutucudur. Doldurulmayan değerler sayfada görünür ama yapılandırılmış veriye (JSON-LD) eklenmez.

| Dosya | Alanlar |
|---|---|
| `site/veri/site.json` | `site_url`, telefon, WhatsApp, e-posta, adres, konum (enlem/boylam), çalışma saatleri (`acilis`/`kapanis` 24 saat biçiminde), sosyal medya, şirket unvanı, MERSİS |
| `site/veri/urunler.json` | Ürün adları, ebatlar, kutu içi adet, açıklamalar, `fiyat` (TL/m²), `kalinlik` (mm), `kaymazlik` (ör. `R10`) |
| `site/icerik.py` | Teslimat, iade ve KVKK metinlerindeki yer tutucular, SSS cevaplarındaki süreler |

- `fiyat` girildiğinde ürün şemasına teklif (`Offer`) eklenir. Google'ın ürün zengin sonuçları için fiyat gerekir.
- Adres doldurulunca iletişim sayfasına yerel işletme (`HomeGoodsStore`) şeması eklenir.
- Sitede sepet ve online satış yoktur; tek dönüşüm noktası iletişim formudur. E-posta doldurulunca form, ürün, ebat ve kutu sayısıyla hazırlanmış bir e-postayı açar.
- Teslimat, iade ve KVKK sayfaları şablondur; yer tutucular kaldıkça sayfada "Taslak" uyarısı görünür. Yayından önce bir hukukçuya kontrol ettirin.
- Doku görselleri `dokular/` klasöründedir. Gerçek ürün fotoğrafı eklerken aynı adla 640×640 JPG koyup `python3 site/build.py --gorseller` çalıştırın.

## Yayınlama (GitHub Pages)

Repo ayarlarında **Settings › Pages › Deploy from a branch** seçip dal olarak `main`, klasör olarak `/docs` seçin.
Site `https://okanberk-dev.github.io/fayans/` adresinde açılır.

Kendi alan adınızı kullanırsanız `site.json` içindeki `site_url` değerini değiştirip yeniden üretin
(ya da `python3 site/build.py --url https://www.alanadiniz.com/`).

## SEO ve GEO

- Her sayfada benzersiz başlık ve açıklama, canonical, Open Graph görseli ve `BreadcrumbList` var.
- Ürünlerde `Product`, malzeme sayfalarında `CollectionPage` + `ItemList` + `FAQPage`, rehberlerde `Article` + `FAQPage`, hesaplamada `WebApplication` şeması bulunur.
- Rehberler ve ürünler, yapay zekâ yanıt motorlarının alıntılayabileceği kısa bir "Kısa cevap / Kısa bilgi" paragrafıyla başlar; tablolar ve tarihler düz HTML'dir, JavaScript gerektirmez.
- `sitemap.xml`, `robots.txt` (GPTBot, ClaudeBot, PerplexityBot, Google-Extended vb. açık) ve `llms.txt` üretilir.
- **Not:** `robots.txt` ve `llms.txt` yalnızca alan adının kökünde okunur. `okanberk-dev.github.io/fayans/` gibi bir alt klasörde etkisizdir; kendi alan adınıza geçtiğinizde çalışır. Site haritasını Google Search Console'a elle gönderebilirsiniz.
