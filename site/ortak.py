# -*- coding: utf-8 -*-
"""Ayarlar, yardımcılar ve sayfa iskeleti: <head>, üst bölüm, konum satırı, alt bölüm."""
import hashlib
import html
import json
import os
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

import icerik as I

KOK_DIZIN = Path(__file__).resolve().parent.parent
SITE = KOK_DIZIN / "site"
CIKTI = KOK_DIZIN / "docs"

AYAR = json.loads((SITE / "veri" / "site.json").read_text(encoding="utf-8"))
URUNLER = json.loads((SITE / "veri" / "urunler.json").read_text(encoding="utf-8"))["urunler"]
KATEGORI = {k["slug"]: k for k in I.KATEGORILER}
URUN = {u["slug"]: u for u in URUNLER}
REHBER = {r["slug"]: r for r in I.REHBERLER}
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
BUGUN = os.environ.get("SIRLI_TARIH") or date.today().isoformat()

TUR = {
    "duvar-seramigi": "duvar seramiği",
    "mermer-gorunumlu-porselen": "mermer görünümlü porselen karo",
    "terrazzo-gorunumlu-porselen": "terrazzo görünümlü porselen karo",
    "beton-ve-tas-gorunumlu-porselen": "taş görünümlü porselen karo",
    "desenli-karo": "desenli seramik karo",
    "mozaik": "seramik mozaik",
    "pismis-toprak": "pişmiş toprak karo",
}
TUR_URUN = {
    "beton-gri": "beton görünümlü porselen karo",
    "traverten-kum": "traverten görünümlü porselen karo",
}
DERZ_RENK = [("#EDEBE4", "Kireç beyazı"), ("#BDBCB6", "Açık gri"), ("#6E7177", "Koyu gri"), ("#1B1C1E", "Siyah")]

GORSEL = {}      # veri/gorsel.json; build.py doldurur
SURUM = {"v": ""}  # CSS ve JS'in içerik özeti; tarayıcı önbelleği güncellemede tazelenir
SAYFALAR = []    # site haritası, arama dizini ve llms dosyaları için
EKSIK = set()    # site.json'da doldurulmayı bekleyen alanlar


# ——— Metin ve sayı ———
def e(x):
    return html.escape(str(x), quote=True)


def bos(v):
    return v is None or str(v).strip() == "" or "[" in str(v)


def tarih_tr(iso):
    y, a, g = iso.split("-")
    return f"{int(g)} {AYLAR[int(a) - 1]} {y}"


def sayi_tr(x, ondalik=2):
    s = f"{x + 1e-9:,.{ondalik}f}"  # 0,495 → 0,50 (ikili kayan nokta aşağı yuvarlamasın)
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def sayi_kisa(x, en_cok=4):
    """Gereksiz sıfırları atar: 0,0100 → 0,01."""
    s = sayi_tr(x, en_cok)
    return s.rstrip("0").rstrip(",") if "," in s else s


def m2_tr(x):
    """Kutu alanı: 0,50 ama 0,495."""
    return sayi_tr(x) if abs(round(x, 2) - x) < 1e-6 else sayi_kisa(x)


def ebat_sayi(ebat):
    return [float(p.replace(",", ".")) for p in ebat.split("×")]


def ebat_x(ebat):
    """Başlıklarda insanların arattığı biçim: 60x120."""
    return ebat.replace("×", "x")


def kutu_m2(ebat, adet):
    w, h = ebat_sayi(ebat)
    return round(w * h * adet / 10000, 4)


def bas_harf(s):
    """Cümle düzeni: yalnızca ilk harf büyük (i → İ)."""
    return ("İ" if s[:1] == "i" else s[:1].upper()) + s[1:]


def ek_dir(kelime):
    """Türkçe ek-fiil: duvar seramiği → seramiğidir, karo → karodur, mozaik → mozaiktir."""
    son_unlu = next((c for c in reversed(kelime.lower()) if c in "aıeioöuü"), "e")
    unlu = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}[son_unlu]
    sert = kelime[-1].lower() in "çfhkpsşt"
    return kelime + ("t" if sert else "d") + unlu + "r"


def ek_dan(ad, kesme=True):
    """Ayrılma hâli: Kobalt Sır'dan, Damar Beyaz'dan, Toprak'tan, Beton Gri'den."""
    son_unlu = next((c for c in reversed(ad.lower()) if c in "aıeioöuü"), "e")
    return ad + ("'" if kesme else "") + ("t" if ad[-1].lower() in "çfhkpsşt" else "d") + ("a" if son_unlu in "aıou" else "e") + "n"


def ek_da(ad, kesme=True):
    return ek_dan(ad, kesme)[:-1]


def duz_metin(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


_BIRIM = re.compile(r"(?<=\d) (?=(?:m²|cm|mm|kg|m|TL)(?![^\W_]))")
_ARALIK = re.compile(r"\d+(?:,\d+)?–\d+(?:,\d+)?\u00a0(?:mm|cm|m²|kg|m)(?![^\W_])")
_KESME = re.compile(r"(?<=[^\W_])(?:'|&#x27;)(?=[^\W_])")
_YANYANA = re.compile(r"(<(script|style|svg|textarea|select)\b.*?</\2>)|(</(?:a|button|strong|span|small)>)(?=<(?:a|button|strong|span|small)\b)", re.S)
_TIRNAK = re.compile(r'(?:"|&quot;)(?=\S)([^"&<>]{1,90}?)(?<=\S)(?:"|&quot;)')


def kesme(metin):
    """Sır'ın → Sır’ın"""
    return _KESME.sub("’", metin)


def tipografi(h):
    """Kesme işaretlerini ve tırnakları kıvırır, sayıyı biriminden ayırmaz, "2–3 mm" satır sonunda bölünmez. Betiklere dokunmaz.
    Yan yana ögelerin arasına boşluk koyar: metni düz okuyan tarayıcılar "ulaşınNumune" diye birleştirmesin."""
    def duzelt(m):
        if m[1]:
            return m[1]
        if m[2]:
            return kesme(m[2])
        return _BIRIM.sub("\u00a0", _TIRNAK.sub(r"“\1”", kesme(m[3])))
    h = re.sub(r"(<(?:script|style)\b.*?</(?:script|style)>)|(<[^>]+>)|([^<]+)", duzelt, h, flags=re.S)
    h = _YANYANA.sub(lambda m: m[1] or m[3] + " ", h)
    return re.sub(r"(<(script|style|title|option|textarea|svg)\b.*?</\2>|<[^>]+>)|([^<]+)",
                  lambda m: m[1] or _ARALIK.sub(r'<span class="bolunmez">\g<0></span>', m[3]), h, flags=re.S)


def kisalt(metin, n=155):
    metin = duz_metin(metin)
    if len(metin) <= n:
        return metin
    parca = metin[:n + 1]
    cumle = max(parca.rfind(". "), parca.rfind("? "), parca.rfind("! "))
    if cumle > n * .55:
        return metin[:cumle + 1]
    return parca.rsplit(" ", 1)[0].rstrip(",;:.") + "…"


# ——— Ürün metinleri ———
def tur(u):
    return TUR_URUN.get(u["slug"], TUR[u["kategori"]])


def tur_ad(u):
    """Renkli ve aranan ad: mavi duvar seramiği."""
    return I.URUN_EK.get(u["slug"], {}).get("ad") or tur(u)


def alan_cumle(alanlar):
    if alanlar == ["Duvar"]:
        return "Duvarda kullanılır."
    if alanlar == ["Zemin"]:
        return "Zeminde kullanılır."
    return "Duvarda ve zeminde kullanılabilir."


def ebat_metni(u):
    ebatlar = [x["ebat"] for x in u["ebatlar"]]
    return ebatlar[0] if len(ebatlar) == 1 else ", ".join(ebatlar[:-1]) + " ve " + ebatlar[-1]


def kisa_bilgi(u):
    # "mat yüzeyli, mermer görünümlü bir porselen karodur" ama "parlak yüzeyli bir duvar seramiğidir"
    sifat, ayrac, ad = tur(u).rpartition("görünümlü " if "görünümlü " in tur(u) else "desenli ")
    bas = f"{u['ad']}, {u['yuzey'].lower()} yüzeyli{', ' if ayrac else ' '}{sifat}{ayrac}bir {ek_dir(ad)}."
    if u.get("parca"):
        olcu = f"{u['parca']} cm parçalardan oluşur ve {u['varsayilan']} cm file hâlinde gelir."
    else:
        olcu = f"{ebat_metni(u)} cm {'ölçüsünde' if len(u['ebatlar']) == 1 else 'ölçülerinde'} üretilir."
    return f"{bas} {olcu} {alan_cumle(u['alan'])}"


def sirali_urunler():
    return sorted(URUNLER, key=lambda u: u["yeni"])


def fire_orani(u):
    return 15 if u["kategori"] == "desenli-karo" else 10


KOSUL_BIRIM = {"teslimat_suresi": "iş günü", "iade_suresi": "gün"}  # cümlede zaten yazan birimler
FIYAT_VAR = any(isinstance(u.get("fiyat"), (int, float)) for u in URUNLER)


def kosul(ad):
    """site.json'daki "kosullar" alanı; boşsa None döner ve eksikler listesine yazılır.

    Cümlenin içine yerleşir: sondaki nokta ve cümlede zaten geçen birim ("3–5 iş günü") atılır.
    """
    v = AYAR["kosullar"].get(ad)
    if bos(v):
        EKSIK.add(f"kosullar.{ad}")
        return None
    v = str(v).strip().rstrip(".")
    return re.sub(rf"\s*{KOSUL_BIRIM[ad]}$", "", v) if ad in KOSUL_BIRIM else v


def sorular_dolu(sorular):
    """İçinde {alan} geçen cevapları doldurur; alan boşsa soruyu atlar. Fiyat girilmişse fiyatsızlık sorusu da atlanır."""
    sonuc = []
    for s, c in sorular:
        if FIYAT_VAR and s == I.FIYATSIZ_SORU:
            continue
        alanlar = re.findall(r"\{(\w+)\}", c)
        degerler = {a: kosul(a) for a in alanlar}
        if all(degerler.values()):
            sonuc.append((s, c.format(**degerler) if alanlar else c))
    return sonuc


# ——— Adresler ———
def temel():
    return urlparse(AYAR["site_url"]).path or "/"


def mutlak(yol):
    return AYAR["site_url"].rstrip("/") + "/" + yol.lstrip("/")


def kok_yolu(yol):
    if yol.endswith(".html") and "/" not in yol:
        return ""
    derinlik = yol.strip("/").count("/") + 1 if yol.strip("/") else 0
    return "../" * derinlik if derinlik else "./"


# ——— Görseller ———
KLASOR = {"kart": "karo", "yuzey": "yuzey", "mekan": "mekan", "duvar": "duvar", "odada": "odada"}
_sayfa_gorselleri = []


def gorsel_bilgi(tur_, slug):
    b = GORSEL.get(f"{tur_}/{slug}")
    if not b:  # render yoksa aynı ürünün diğer görseli
        for yedek in ("kart", "yuzey"):
            b = GORSEL.get(f"{yedek}/{slug}")
            if b:
                tur_ = yedek
                break
    if not b:
        raise SystemExit(f"Görsel bulunamadı: {tur_}/{slug}. Önce `python3 site/gorsel/render.py {tur_} {slug}` ya da gorseller/{tur_}/{slug}.jpg")
    return tur_, b


def gorsel_url(tur_, slug, en=1080, uzanti="webp"):
    tur_, b = gorsel_bilgi(tur_, slug)
    w = min(b["w"], key=lambda x: (x < en, abs(x - en)))
    return f"assets/{KLASOR[tur_]}/{b['ad']}-{w}.{uzanti}"


def karo_renk(u):
    """Dokunun ortalama rengi: renk düğmeleri ve hesaplama çizimi için."""
    return GORSEL["_doku"][u["doku"]]["renk"]


def srcset(kok, tur_, slug, uzanti):
    tur_, b = gorsel_bilgi(tur_, slug)
    return ", ".join(f"{kok}assets/{KLASOR[tur_]}/{b['ad']}-{w}.{uzanti} {w}w" for w in b["w"])


def resim(kok, tur_, slug, alt, sizes, *, oncelik=False, cls="", odak="", kutu=None):
    """AVIF + WebP, boyutları belli (kayma yapmaz), yüklenene kadar ortalama rengiyle durur.
    sizes kutunun enidir. kutu (en/boy) verilir de görsel ondan genişse, kırpılmadan önceki en de hesaba katılır."""
    _, b = gorsel_bilgi(tur_, slug)
    kat = b["en"] / b["boy"] / kutu if kutu else 1
    if kat > 1.02:
        sizes = re.sub(r"[\d.]+(?=vw)", lambda m: f"{float(m[0]) * kat:.0f}", sizes)
    if alt:
        _sayfa_gorselleri.append((gorsel_url(tur_, slug, 1600), alt))
    yukle = 'fetchpriority="high"' if oncelik else 'loading="lazy" decoding="async"'
    stil = f"background-color:{b['renk']}" + (f";object-position:{odak}" if odak else "")
    return (f'<picture{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>'
            f'<source type="image/avif" srcset="{srcset(kok, tur_, slug, "avif")}" sizes="{sizes}">'
            f'<img src="{kok}{gorsel_url(tur_, slug, 640)}" srcset="{srcset(kok, tur_, slug, "webp")}" sizes="{sizes}" '
            f'width="{b["en"]}" height="{b["boy"]}" alt="{e(alt)}" style="{stil}" {yukle}></picture>')


# ——— Sayfa tarihleri: yalnızca içerik gerçekten değişince güncellenir ———
TARIH_YOLU = SITE / "veri" / "tarihler.json"
TARIHLER = json.loads(TARIH_YOLU.read_text(encoding="utf-8")) if TARIH_YOLU.exists() else {}
_tarih_yeni = {}


def sayfa_tarihi(yol, icerik, ilk):
    ozet = hashlib.sha1(icerik.encode()).hexdigest()[:12]
    eski = TARIHLER.get(yol)
    if eski and eski["ozet"] == ozet:
        _tarih_yeni[yol] = eski
    else:
        _tarih_yeni[yol] = {"ilk": eski["ilk"] if eski else ilk, "son": BUGUN, "ozet": ozet}
    return _tarih_yeni[yol]


def tarihleri_yaz():
    TARIH_YOLU.write_text(json.dumps(_tarih_yeni, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")


# ——— Sayfa iskeleti ———
MENU = [
    ("koleksiyonlar", "koleksiyonlar/", "Koleksiyonlar"),
    ("odada", "odada-dene/", "Odada deneyin"),
    ("ilham", "ilham/", "Mekânlar"),
    ("rehber", "rehber/", "Rehber"),
    ("hesaplama", "fayans-hesaplama/", "Hesaplama"),
    ("hakkimizda", "hakkimizda/", "Hakkımızda"),
]
CURRENT = ' aria-current="page"'
ARA_IKON = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13Zm5 11.5L21 21" fill="none" stroke="currentColor" stroke-width="1.75"/></svg>'


def logo_html(kok):
    return (f'<a class="logo" href="{kok}" aria-label="{e(AYAR["ad"])} ana sayfa">'
            '<svg class="logo-isaret" viewBox="0 0 41 41" aria-hidden="true"><path d="M0 0h19v19H0zM0 22h19v19H0zM22 22h19v19H22z"/><path class="mavi" d="M22 0h19v19H22z"/></svg>'
            f'<span>{e(AYAR["kisa_ad"])}</span></a>')


def telefon_bag(v):
    return f'<a href="tel:{e(re.sub(r"[^0-9+]", "", v))}">{e(v)}</a>'


def eposta_bag(v):
    return f'<a href="mailto:{e(v)}">{e(v)}</a>'


def whatsapp_url():
    v = AYAR["whatsapp"]
    return None if bos(v) else "https://wa.me/" + re.sub(r"[^0-9]", "", v)


def adres_metni():
    a = AYAR["adres"]
    if bos(a["sokak"]) or bos(a["il"]):
        return None
    ilce_il = " / ".join(x for x in (a["ilce"], a["il"]) if not bos(x))
    return f'{a["sokak"]}, {ilce_il}' + ("" if bos(a["posta_kodu"]) else f' {a["posta_kodu"]}')


def ust_html(kok, aktif):
    ogeler = "".join(f'<li><a href="{kok}{yol}"{CURRENT if anahtar == aktif else ""}>{ad}</a></li>' for anahtar, yol, ad in MENU)
    alt = [f'<a href="{kok}ara/">Sitede ara</a>', f'<a href="{kok}sss/">Sık sorulan sorular</a>']
    if not bos(AYAR["telefon"]):
        alt.append(telefon_bag(AYAR["telefon"]))
    if not bos(AYAR["eposta"]):
        alt.append(eposta_bag(AYAR["eposta"]))
    return f'''<a class="atla" href="#icerik">İçeriğe geç</a>
<header class="ust">
  <div class="kap ust-ic">
    {logo_html(kok)}
    <nav class="ana-menu" id="ana-menu" aria-label="Ana menü">
      <ul>{ogeler}</ul>
      <div class="menu-alt">{"".join(alt)}</div>
    </nav>
    <div class="ust-eylem">
      <a class="ikon" href="{kok}ara/" aria-label="Sitede ara">{ARA_IKON}</a>
      <a class="dugme kucuk" href="{kok}iletisim/#form">Bize ulaşın</a>
      <button class="menu-dugme" type="button" aria-expanded="false" aria-controls="ana-menu">Menü</button>
    </div>
  </div>
</header>'''


def alt_html(kok):
    iletisim = [x for x in (e(adres_metni() or ""), "" if bos(AYAR["telefon"]) else telefon_bag(AYAR["telefon"]), "" if bos(AYAR["eposta"]) else eposta_bag(AYAR["eposta"])) if x]
    malzeme = "".join(f'<li><a href="{kok}malzeme/{k["slug"]}/">{e(k["ad"])}</a></li>' for k in I.KATEGORILER)
    rehber = "".join(f'<li><a href="{kok}rehber/{r["slug"]}/">{e(r["kisa_baslik"])}</a></li>' for r in I.REHBERLER + [I.SOZLUK])
    sosyal = "".join(f'<li><a href="{e(v)}" rel="me noopener">{e(k.capitalize())}</a></li>' for k, v in AYAR["sosyal"].items() if v)
    return f'''<footer class="alt">
  <div class="bordur" aria-hidden="true"></div>
  <div class="kap alt-ic">
    <div class="alt-marka">
      {logo_html(kok)}
      <p>Duvar seramiği, porselen karo ve mozaik. Dokusu, rengi ve derziyle birlikte.</p>
      {f"<address>{'<br>'.join(iletisim)}</address>" if iletisim else ""}
      <p><a class="bag" href="{kok}iletisim/#form">Bize ulaşın</a></p>
    </div>
    <nav aria-label="Malzemeler"><h2>Malzemeler</h2><ul>{malzeme}<li><a href="{kok}koleksiyonlar/">Tüm ürünler</a></li></ul></nav>
    <nav aria-label="Rehber ve araçlar"><h2>Rehber ve araçlar</h2><ul>{rehber}<li><a href="{kok}odada-dene/">Karoyu odada deneyin</a></li><li><a href="{kok}fayans-hesaplama/">Fayans hesaplama</a></li><li><a href="{kok}derz-hesaplama/">Derz hesaplama</a></li></ul></nav>
    <nav aria-label="Kurumsal"><h2>Kurumsal</h2><ul>
      <li><a href="{kok}hakkimizda/">Hakkımızda</a></li><li><a href="{kok}iletisim/">İletişim</a></li><li><a href="{kok}ilham/">Mekânlar</a></li>
      <li><a href="{kok}sss/">Sık sorulan sorular</a></li><li><a href="{kok}teslimat/">Teslimat</a></li>
      <li><a href="{kok}iade-ve-degisim/">İade ve değişim</a></li><li><a href="{kok}kvkk/">KVKK aydınlatma metni</a></li>{sosyal}
    </ul></nav>
  </div>
  <div class="kap alt-son"><p>© {BUGUN[:4]} {e(AYAR["ad"])}</p><p>Ürün ve mekân görselleri üç boyutlu görselleştirmedir.</p></div>
</footer>'''


def konum_html(kok, konum):
    if not konum:
        return ""
    ogeler = [f'<li><a href="{kok}{yol}">{e(ad)}</a></li>' for ad, yol in konum[:-1]] + [f'<li><span aria-current="page">{e(konum[-1][0])}</span></li>']
    return f'<nav class="konum" aria-label="Konum"><div class="kap"><ol>{"".join(ogeler)}</ol></div></nav>'


# Site sahipliğini doğrulayan etiketler: site.json'daki "dogrulama" alanı, yalnızca anasayfada
DOGRULAMA = {"google": "google-site-verification", "bing": "msvalidate.01", "yandex": "yandex-verification"}

# Bağlantının üzerine gelince sayfayı arka planda hazırlar; destekleyen tarayıcıda geçiş anında olur.
HIZLI_GECIS = ('<script type="speculationrules">{"prerender":[{"where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":"/*\\\\?*"}},{"not":{"selector_matches":"[rel~=nofollow],[download]"}}]},"eagerness":"moderate"}]}</script>')


def sayfa(yol, *, baslik, aciklama, govde, sema=None, konum=None, noindex=False, og=None, og_tur="website", aktif=None, tur_="WebPage",
          ara=None, sinif="", ilk=None, marka=True, ana_gorsel=None):
    """Tek sayfayı yazar. Sığıyorsa (60 karakter) başlığın sonuna marka adı eklenir."""
    import paylasim
    from sema import graf
    kok = kok_yolu(yol)
    _sayfa_gorselleri.clear()
    ic = govde(kok)
    # Sayfadaki sıraya göre: ilki sayfanın ana görselidir (şablon parçaları başka sırada üretilir)
    gorseller = sorted({u: (u, alt) for u, alt in reversed(_sayfa_gorselleri) if u in ic}.values(), key=lambda g: ic.index(g[0]))
    if ana_gorsel:
        ana = (gorsel_url(ana_gorsel[0], ana_gorsel[1], 1600), ana_gorsel[2])
        gorseller = [ana] + [g for g in gorseller if g[0] != ana[0]]
    title = f"{baslik} | {AYAR['ad']}" if marka and len(baslik) + len(AYAR["ad"]) + 3 <= 60 else baslik
    tarih = sayfa_tarihi(yol, f"{title}\n{aciklama}\n{duz_metin(ic)}", ilk or I.YAYIN) if yol != "404.html" else {"ilk": BUGUN, "son": BUGUN}
    ic = ic.replace("{SON}", tarih["son"]).replace("{SON_TR}", tarih_tr(tarih["son"]))
    url = mutlak("" if yol == "404.html" else yol)
    og = og if og and (CIKTI / "assets" / "og" / f"{og}.jpg").exists() else "sirli"
    ld = "" if yol == "404.html" else json.dumps(
        {"@context": "https://schema.org", "@graph": graf(yol=yol, url=url, title=title, aciklama=aciklama, konum=konum, tur=tur_, tarih=tarih, gorseller=gorseller, ek=sema, kelime=len(duz_metin(ic).split()))},
        ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    ld = kesme(ld)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"
    v = f"?v={SURUM['v']}"
    ust_etiket = "" if noindex else f'<link rel="canonical" href="{e(url)}">\n'
    makale = f'<meta property="article:published_time" content="{tarih["ilk"]}">\n<meta property="article:modified_time" content="{tarih["son"]}">\n' if og_tur == "article" else ""
    dogrulama = "" if yol else "".join(f'<meta name="{DOGRULAMA[k]}" content="{e(v)}">\n' for k, v in AYAR.get("dogrulama", {}).items() if k in DOGRULAMA and not bos(v))
    belge = f'''<!DOCTYPE html>
<html lang="tr" data-kok="{kok}" data-v="{SURUM["v"]}">
<head>
<meta charset="utf-8">{f"{chr(10)}<base href={chr(34)}{temel()}{chr(34)}>" if yol == "404.html" else ""}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(aciklama)}">
<meta name="robots" content="{robots}">
{ust_etiket}<meta property="og:type" content="{og_tur}">
<meta property="og:site_name" content="{e(AYAR["ad"])}">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(aciklama)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(mutlak(f"assets/og/{og}.jpg"))}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(paylasim.alt_metin(og))}">
{makale}{dogrulama}<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4F4F1">
<link rel="icon" href="{kok}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{kok}assets/apple-touch-icon.png">
<link rel="manifest" href="{kok}site.webmanifest">
<link rel="preload" href="{kok}assets/fonts/general-sans-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{kok}assets/fonts/general-sans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{kok}assets/sirli.css{v}">
<script>document.documentElement.className='js'</script>
<script src="{kok}assets/sirli.js{v}" defer></script>
{f'<script type="application/ld+json">{ld}</script>' if ld else ""}
{HIZLI_GECIS}
</head>
<body{f' class="{sinif}"' if sinif else ""}>
{ust_html(kok, aktif)}
{konum_html(kok, konum)}
<main id="icerik">
{ic}
</main>
{alt_html(kok)}
</body>
</html>
'''
    hedef = CIKTI / (yol if yol.endswith(".html") else yol + "index.html")
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(tipografi(belge), encoding="utf-8")
    SAYFALAR.append({"yol": yol, "baslik": baslik, "aciklama": aciklama, "noindex": noindex, "ara": ara, "gorseller": gorseller, "tarih": tarih})


# ——— Ortak parçalar ———
def bolum_bas(baslik, bag=None, giris="", kimlik=""):
    k = f' id="{kimlik}"' if kimlik else ""
    g = f"<p>{giris}</p>" if giris else ""
    b = f'<a class="bag" href="{bag[1]}">{e(bag[0])}</a>' if bag else ""
    return f'<div class="bolum-bas"><h2{k}>{baslik}</h2>{g}{b}</div>'


def ebatlar_kisa(u):
    return ", ".join(x["ebat"] for x in u["ebatlar"])


def urun_kart(u, kok, seviye="h3", filtre=False, neden="", sizes="(min-width: 1100px) 25vw, (min-width: 640px) 33vw, 50vw", oncelik=False):
    veri = ""
    if filtre:
        w, h = ebat_sayi(u["varsayilan"])
        veri = (f' data-urun-oge data-malzeme="{e(u["malzeme"])}" data-yuzey="{e(u["yuzey"])}" data-alan="{e(" ".join(u["alan"]))}" data-renk="{e(" ".join(u["renkler"]))}"'
                f' data-ad="{e(u["ad"])}" data-sira="{u["yeni"]}" data-alan-cm2="{w * h:g}"')
    fiyat = f'<p class="fiyat">{sayi_tr(u["fiyat"], 0)} TL / m²</p>' if isinstance(u.get("fiyat"), (int, float)) else ""
    yakin = f' data-yakin="{kok}{gorsel_url("yuzey", u["slug"], 640, "avif")}"' if f"yuzey/{u['slug']}" in GORSEL else ""
    alt_satir = f"<p>{e(neden)}</p>" if neden else f'<p>{e(bas_harf(tur_ad(u)))}</p><p class="olcu">{e(ebatlar_kisa(u))} cm, {e(u["yuzey"].lower())}</p>'
    return f'''<li class="urun"{veri}>
  <a href="{kok}urun/{u["slug"]}/"{yakin}>
    <span class="urun-gorsel" style="view-transition-name:urun-{u["slug"]}">{resim(kok, "kart", u["slug"], f"{u['ad']}: {tur_ad(u)}, döşenmiş yüzey", sizes, oncelik=oncelik)}</span>
    <{seviye}>{e(u["ad"])}</{seviye}>
  </a>
  {alt_satir}{fiyat}
</li>'''


def sss_html(sorular, acik_ilk=False):
    return '<div class="sss">' + "".join(
        f'<details{" open" if acik_ilk and i == 0 else ""}><summary><h3>{e(s)}</h3></summary><p>{e(c)}</p></details>'
        for i, (s, c) in enumerate(sorular)) + "</div>"


def tablo(baslik, basliklar, satirlar, cls=""):
    """Erişilebilir tablo: ilk sütun satır başlığıdır."""
    bas = "".join(f'<th scope="col">{b}</th>' for b in basliklar)
    ic = "".join("<tr>" + "".join((f'<th scope="row">{h}</th>' if i == 0 else f"<td>{h}</td>") for i, h in enumerate(s)) + "</tr>" for s in satirlar)
    return f'<div class="tablo-kutu"{f" data-{cls}" if cls else ""} tabindex="0" role="group" aria-label="{e(baslik)}"><table><caption class="gizli">{e(baslik)}</caption><thead><tr>{bas}</tr></thead><tbody>{ic}</tbody></table></div>'


def kunye_html(satirlar):
    return '<dl class="kunye">' + "".join(f"<div><dt>{e(a)}</dt><dd>{b if str(b).startswith('<') else e(b)}</dd></div>" for a, b in satirlar) + "</dl>"


def icindekiler(govde_html, ekler=()):
    basliklar = re.findall(r'<h2 id="([^"]+)">(.+?)</h2>', govde_html) + list(ekler)
    return "".join(f'<li><a href="#{i}">{duz_metin(b)}</a></li>' for i, b in basliklar)
