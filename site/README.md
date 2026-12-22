# Tayland Tiles web sitesi

Sitenin dili İngilizcedir (`en`, İngiliz yazımı); kod açıklamaları ve bu dosya Türkçedir. `site/` klasörü sitenin kaynağıdır. `docs/` üretilen, yayına hazır sitedir; elle değiştirmeyin, her üretimde yeniden yazılır.

```bash
python3 site/build.py
```

Python 3.9 ya da üzeri yeter, başka bir şey kurmanız gerekmez. Komut siteyi üretir, doldurulmayı bekleyen bilgileri listeler ve sonucu denetler. Denetimde hata çıkarsa çıkış kodu 1 olur.

Üretim hiçbir dosyayı silmez. Bir sayfanın ya da görselin adı değişirse eskisi `docs/` içinde kalır; komut bunları listeler, gerek kalmayanları siz silersiniz.

Yerelde bakmak için: `python3 -m http.server 8000 -d docs`, sonra tarayıcıda `http://localhost:8000`.

## Yayınlama

Site Coolify'dan yayınlanır: dal `main`, klasör `/docs`, `static` (nginx). **`main`'e gönderilen her değişiklik kendiliğinden yayınlanır**; gönderdikten sonra bir şey yapmanız gerekmez. Coolify yalnızca `docs/` içindekini yayınlar, bu yüzden göndermeden önce siteyi üretin.

Gönderimi Coolify'a GitHub'daki `coolify-okanberk-dev` uygulaması haber verir. Bir gönderim yayına çıkmazsa Coolify'da uygulamanın **Git Source** bölümünde bu bağlantının seçili, **Advanced › Auto Deploy** ayarının açık olduğuna bakın; beklemeden yayınlamak için **Redeploy** düğmesine basın.

Önbellek süreleri, karakter kodlaması, `/faq` → `/faq/` ve eski Türkçe adreslerden yenilerine yönlendirmeler `site/nginx.conf` dosyasındadır. Coolify bu dosyayı kendisi okumaz; değiştirirseniz uygulamanın **Custom Nginx Configuration** alanına da yapıştırıp **Redeploy** düğmesine basın.

Kendi alan adınıza geçerken:

1. Alan adının DNS kaydını sunucuya yönlendirin, uygulamanın **Domains** alanına `https://` ile yazın.
2. `site/veri/site.json` içindeki `site_url` değerini aynı adres yapıp siteyi yeniden üretin. Bütün canonical adresler, site haritası ve paylaşım etiketleri buradan gelir.
3. `main`'e gönderin.

## Doldurulacak bilgiler

Köşeli parantezli değerler yer tutucudur. Boş kalan bilgi ziyaretçiye gösterilmez, yapılandırılmış veriye de yazılmaz.

| Dosya | Alanlar | Doldurunca ne olur |
|---|---|---|
| `veri/site.json` | `telefon`, `whatsapp`, `eposta` | Üst menüde, altlıkta ve iletişim sayfasında görünür. **E-posta girilene kadar iletişim formu gönderemez**, yalnızca mesajı kopyalatır. |
| `veri/site.json` | `adres`, `konum`, `calisma_saatleri` | İletişim sayfası ve yerel işletme şeması (`HomeGoodsStore`) |
| `veri/site.json` | `kosullar`, `veri_sorumlusu`, `mersis` | Teslimat, iade ve KVKK sayfaları. Eksikken bu sayfalar arama motorlarına kapalıdır (`noindex`). Yayımlamadan önce bir hukukçuya gösterin. |
| `veri/site.json` | `sosyal` | Altlıktaki bağlantılar ve `sameAs` |
| `veri/site.json` | `dogrulama` | Google Search Console, Bing ve Yandex'in verdiği doğrulama kodları. Yalnızca kodu yazın, etiketi değil. |
| `veri/urunler.json` | `fiyat` (TL/m²), `kalinlik` (mm), `kaymazlik` (ör. `R10`) | Ürün sayfası ve `Product` şeması. Google'ın ürün zengin sonuçları için fiyat gerekir. |

## Klasörler

| Yol | İçerik |
|---|---|
| `icerik.py` | Bütün metinler: malzemeler, rehberler, sözlük, mekânlar, sorular |
| `veri/` | `site.json` ve `urunler.json` elle düzenlenir; diğer dosyaları betikler yazar |
| `sayfalar.py`, `ortak.py`, `cizim.py` | Sayfa şablonları, iskelet, tablolar ve çizimler |
| `sema.py`, `seo.py`, `denetim.py` | JSON-LD, site haritası ve llms.txt, denetim |
| `gorseller.py`, `paylasim.py` | AVIF/WebP türevleri, paylaşım görsellerinin listesi |
| `gorsel/` | Görsel üretimi: doku, Blender render'ı, oda, duvar, logo ve paylaşım görselleri |
| `static/` | CSS, JavaScript, yazı tipleri |

Canlı çizimler (WebGL) yalnızca gerektiğinde yüklenir. WebGL ya da JavaScript yoksa aynı yerde sabit görsel durur.

- `static/js/surface.js`: ana sayfadaki sırlı duvar, ürün sayfasındaki derz ve döşeme önizleyicisi. Telefonda ekran eğildikçe ışık yer değiştirir.
- `static/js/room.js`: "Try tiles in a room" odası. Duvarın ve zeminin karosu, derzi, döşemesi ve gündüz–akşam ışığı değişir. Seçim adresin `#` bölümünde durur, bu yüzden bağlantı paylaşılabilir ve arama motorları tek bir sayfa görür. Hangi ürünün hangisiyle eşleştiği `icerik.py` içindeki `ODADA` listesindedir.

## Görseller

Ürün ve mekân görselleri fotoğraf değil, üç boyutlu görselleştirmedir; site bunu altlıkta ve sık sorulan sorularda söyler.

| Klasör | İçerik | Üreten |
|---|---|---|
| `dokular/` | Karo yüzeyleri, 1600×1600 | `gorsel/dokular.py` |
| `gorseller/kart`, `yuzey`, `mekan` | Döşenmiş karo, yakın çekim, odalar | `gorsel/render.py` (Blender) |
| `gorseller/oda` | Canlı odanın ışık katmanları: gündüz, lamba, yansıma, maske | `gorsel/render.py oda` (Blender) |
| `gorseller/odada` | Aynı odada her karonun sabit görseli | `gorsel/odada.js` |
| `gorseller/duvar` | Ana sayfa duvarının sabit hâli | `gorsel/duvar.js` |
| `docs/assets/og` | Paylaşım görselleri, 1200×630 | `gorsel/paylasim.js` |

**Gerçek fotoğraf eklemek için** `gorseller/kart/<ürün>.jpg` (kare, en az 1080 px) ya da `gorseller/yuzey/<ürün>.jpg` (yatay, en az 1600 px) dosyasını değiştirip siteyi üretin. Bu adım Pillow ister: `pip install pillow`. Sonra `node site/gorsel/paylasim.js` ile paylaşım görsellerini yenileyin; bu da Playwright ister. Hangi görselin eskidiğini `build.py` söyler.

**Yeni ürün eklerken** `veri/urunler.json`, `gorsel/olcu.py` ve `icerik.py` içindeki `ODADA` listesine satırını yazın. Siteyi üretin, `node site/gorsel/odada.js <ürün>` ile oda görselini çekin ve siteyi bir kez daha üretin.

Render'ları yeniden almak için gereken kurulum `gorsel/render.py` dosyasının başında yazar.

## Logo

İşaret beş karodan kurulmuş bir "T"dir, sağ üst karosu kobalttır. Çizimi tek yerde, `ortak.py` içindeki `LOGO_KARO` listesindedir; üst menü, `favicon.svg` ve paylaşım görselleri oradan çizilir. Değiştirirseniz siteyi üretip `node site/gorsel/logo.js` ile `logo-512.png` ve `apple-touch-icon.png` dosyalarını yenileyin.

## Arama ve yanıt motorları

- Her sayfada özgün başlık ve açıklama, canonical, paylaşım görseli ve tek bir JSON-LD grafiği var. Grafikte yalnızca sayfada görünen bilgi bulunur.
- "Try tiles in a room" ve hesaplama sayfaları `WebApplication` olarak tanımlıdır; araç çalışmasa da sayfanın metni ve görselleri okunur.
- Rehberler "Short answer" ile başlar; tablolar, sorular ve hesap örnekleri düz HTML'dir. Böylece JavaScript çalıştırmayan tarayıcılar da hepsini okur.
- Denetim, sayfalarda Türkçe harf kalırsa hata verir; `site.json` içindeki adres ve şirket adı bunun dışındadır.
- `sitemap.xml` görselleri de içerir. `lastmod` yalnızca sayfanın metni gerçekten değiştiğinde güncellenir (`veri/tarihler.json`).
- `llms.txt` sitenin özetini, `llms-full.txt` rehberlerin ve ürün verisinin tamamını taşır.
- `robots.txt` arama ve yapay zekâ tarayıcılarına açıktır. Birini kapatmak için `seo.py` içindeki listeden çıkarıp altına `Disallow: /` ekleyin.

`robots.txt` ve `llms.txt` yalnızca alan adının kökünde okunur. Siteyi bir alt klasörde yayınlarsanız etkisiz kalırlar.

## Yazı tipleri

General Sans (metin ve başlık) ve IBM Plex Mono (ölçüler) sitenin kendi sunucusundan yüklenir; üçüncü taraf istek yoktur. Lisanslar `static/fonts/LICENSES.md` dosyasındadır.
