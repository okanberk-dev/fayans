#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sırlı Seramik statik site üreticisi.

Kullanım:
    python3 site/build.py                 # docs/ klasörüne üretir
    python3 site/build.py --url https://www.ornek.com/
    python3 site/build.py --gorseller     # WebP, OG ve simge görsellerini yeniden üretir

Bağımlılık yok (yalnızca Python 3.8+). Görseller için ImageMagick (`magick`) gerekir;
yoksa var olan görseller kullanılır.
"""
import argparse
import html
import importlib.util
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

KOK_DIZIN = Path(__file__).resolve().parent.parent
SITE = KOK_DIZIN / "site"
CIKTI = KOK_DIZIN / "docs"
DOKULAR = KOK_DIZIN / "dokular"


def yukle_icerik():
    spec = importlib.util.spec_from_file_location("icerik", SITE / "icerik.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


AYAR = json.loads((SITE / "veri" / "site.json").read_text(encoding="utf-8"))
URUNLER = json.loads((SITE / "veri" / "urunler.json").read_text(encoding="utf-8"))["urunler"]
I = yukle_icerik()
KATEGORI = {k["slug"]: k for k in I.KATEGORILER}
URUN = {u["slug"]: u for u in URUNLER}
YAYIN = I.YAYIN
AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]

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


# ——— Yardımcılar ———
def e(x):
    return html.escape(str(x), quote=True)


def bos(v):
    return v is None or str(v).strip() == "" or "[" in str(v)


def tarih_tr(iso):
    y, m, g = iso.split("-")
    return f"{int(g)} {AYLAR[int(m) - 1]} {y}"


def sayi_tr(x, ondalik=2):
    s = f"{x:,.{ondalik}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def ebat_sayi(ebat):
    return [float(p.replace(",", ".")) for p in ebat.split("×")]


def kutu_m2(ebat, adet):
    w, h = ebat_sayi(ebat)
    return round(w * h * adet / 10000, 4)


def ek_dir(kelime):
    """Türkçe ek-fiil: duvar seramiği → seramiğidir, karo → karodur, mozaik → mozaiktir."""
    unluler = "aıeioöuü"
    son_unlu = next((c for c in reversed(kelime.lower()) if c in unluler), "e")
    unlu = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}[son_unlu]
    sert = kelime[-1].lower() in "çfhkpsşt"
    return kelime + ("t" if sert else "d") + unlu + "r"


def bas_harf(s):
    return " ".join(w[:1].upper() + w[1:] for w in s.split(" "))


def kisalt(metin, n=155):
    metin = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", metin)).strip()
    if len(metin) <= n:
        return metin
    kes = metin[:n].rsplit(" ", 1)[0].rstrip(",;:")
    return kes + "…"


def tur(u):
    return TUR_URUN.get(u["slug"], TUR[u["kategori"]])


def alan_cumle(alanlar):
    if alanlar == ["Duvar"]:
        return "Duvarda kullanılır."
    if alanlar == ["Zemin"]:
        return "Zeminde kullanılır."
    return "Duvarda ve zeminde kullanılabilir."


def ebat_metni(u):
    ebatlar = [x["ebat"] for x in u["ebatlar"]]
    if len(ebatlar) == 1:
        return ebatlar[0]
    return ", ".join(ebatlar[:-1]) + " ve " + ebatlar[-1]


def kisa_bilgi(u):
    bas = f"{u['ad']}, {u['yuzey'].lower()} yüzeyli bir {ek_dir(tur(u))}."
    if u.get("parca"):
        olcu = f"{u['parca']} cm parçalardan oluşur ve {u['varsayilan']} cm file hâlinde gelir."
    else:
        olcu = f"{ebat_metni(u)} cm {'ölçüsünde' if len(u['ebatlar']) == 1 else 'ölçülerinde'} üretilir."
    return f"{bas} {olcu} {alan_cumle(u['alan'])}"


def sirali_urunler():
    return sorted(URUNLER, key=lambda u: u["yeni"])


TEMEL = urlparse(AYAR["site_url"]).path or "/"


def mutlak(yol):
    return AYAR["site_url"].rstrip("/") + "/" + yol.lstrip("/")


def kok_yolu(yol):
    if yol.endswith(".html") and "/" not in yol:
        return ""
    derinlik = yol.strip("/").count("/") + 1 if yol.strip("/") else 0
    return "../" * derinlik if derinlik else "./"


def gorsel(doku, boyut=640):
    return f"assets/doku/{doku}-{boyut}.webp"


LAZY = ' loading="lazy" decoding="async"'
CURRENT = ' aria-current="page"'


def img(kok, doku, alt, sizes="(min-width: 900px) 25vw, 50vw", lazy=True, cls=""):
    return (f'<img src="{kok}{gorsel(doku, 640)}" srcset="{kok}{gorsel(doku, 320)} 320w, {kok}{gorsel(doku, 640)} 640w" '
            f'sizes="{sizes}" width="640" height="640" alt="{e(alt)}"{LAZY if lazy else ""}{f" class={cls}" if cls else ""}>')


# ——— Sayfa iskeleti ———
MENU = [
    ("koleksiyonlar", "koleksiyonlar/", "Koleksiyonlar"),
    ("ilham", "ilham/", "İlham"),
    ("rehber", "rehber/", "Rehber"),
    ("hesaplama", "fayans-hesaplama/", "Hesaplama"),
    ("hakkimizda", "hakkimizda/", "Hakkımızda"),
    ("iletisim", "iletisim/", "İletişim"),
]

SAYFALAR = []  # sitemap ve arama dizini için


def logo_html(kok):
    return (f'<a class="logo" href="{kok}" aria-label="{e(AYAR["ad"])} anasayfa">'
            '<span class="logo-isaret" aria-hidden="true"><i></i><i></i><i></i><i></i></span>'
            f'<span class="logo-yazi">{e(AYAR["kisa_ad"])}</span></a>')


def iletisim_satiri(tur_, deger):
    if bos(deger):
        return f"<span>{e(deger)}</span>"
    if tur_ == "tel":
        return f'<a href="tel:{e(re.sub(r"[^0-9+]", "", deger))}">{e(deger)}</a>'
    if tur_ == "eposta":
        return f'<a href="mailto:{e(deger)}">{e(deger)}</a>'
    return e(deger)


def ust_html(kok, aktif):
    ogeler = "".join(
        f'<li><a href="{kok}{yol}"{CURRENT if anahtar == aktif else ""}>{ad}</a></li>'
        for anahtar, yol, ad in MENU)
    return f'''<a class="atla" href="#icerik">İçeriğe geç</a>
<header class="ust">
  <div class="kap ust-ic">
    {logo_html(kok)}
    <nav class="ana-menu" id="ana-menu" aria-label="Ana menü">
      <ul>{ogeler}</ul>
      <div class="mobil-menu-alt mono">
        <a href="{kok}ara/">Ara</a>
        <a href="{kok}sss/">Sık sorulanlar</a>
        {iletisim_satiri("tel", AYAR["telefon"])}
        {iletisim_satiri("eposta", AYAR["eposta"])}
      </div>
    </nav>
    <div class="ust-eylem">
      <a class="gizle-mobil" href="{kok}ara/">Ara</a>
      <a href="{kok}sepet/">Sepet (<span data-sepet-sayi>0</span>)</a>
      <button class="menu-dugme" type="button" aria-expanded="false" aria-controls="ana-menu">Menü</button>
    </div>
  </div>
</header>'''


def alt_html(kok):
    a = AYAR["adres"]
    adres = ", ".join(x for x in [a["sokak"], a["ilce"], a["il"]] if x)
    malzeme = "".join(f'<li><a href="{kok}malzeme/{k["slug"]}/">{e(k["ad"])}</a></li>' for k in I.KATEGORILER)
    rehber = "".join(f'<li><a href="{kok}rehber/{r["slug"]}/">{e(r["kisa_baslik"])}</a></li>' for r in I.REHBERLER)
    return f'''<footer class="alt">
  <div class="alt-serit" style="background-image:url('{kok}{gorsel("pergel", 320)}')" aria-hidden="true"></div>
  <div class="kap alt-ic">
    <div class="alt-marka">
      {logo_html(kok)}
      <p>{e(AYAR["slogan"])} Seramik, porselen ve mozaik; dokusu, rengi ve derziyle birlikte.</p>
      <address class="mono">{e(adres)}<br>{iletisim_satiri("tel", AYAR["telefon"])}<br>{iletisim_satiri("eposta", AYAR["eposta"])}</address>
    </div>
    <nav aria-label="Malzemeler"><h2>Malzemeler</h2><ul>{malzeme}<li><a href="{kok}koleksiyonlar/">Tüm ürünler</a></li></ul></nav>
    <nav aria-label="Rehber"><h2>Rehber</h2><ul>{rehber}<li><a href="{kok}fayans-hesaplama/">Fayans hesaplama</a></li><li><a href="{kok}ilham/">İlham</a></li></ul></nav>
    <nav aria-label="Kurumsal"><h2>Kurumsal</h2><ul>
      <li><a href="{kok}hakkimizda/">Hakkımızda</a></li><li><a href="{kok}iletisim/">İletişim</a></li>
      <li><a href="{kok}sss/">Sık sorulan sorular</a></li><li><a href="{kok}teslimat/">Teslimat</a></li>
      <li><a href="{kok}iade-ve-degisim/">İade ve değişim</a></li><li><a href="{kok}kvkk/">KVKK aydınlatma metni</a></li>
    </ul></nav>
  </div>
  <div class="kap alt-son mono"><span>© {YAYIN[:4]} {e(AYAR["ad"])}</span><span>Son güncelleme: {tarih_tr(YAYIN)}</span></div>
</footer>'''


def konum_html(kok, konum):
    if not konum:
        return ""
    ogeler = []
    for i, (ad, yol) in enumerate(konum):
        if i == len(konum) - 1:
            ogeler.append(f'<li><span aria-current="page">{e(ad)}</span></li>')
        else:
            ogeler.append(f'<li><a href="{kok}{yol}">{e(ad)}</a></li>')
    return f'<nav class="konum" aria-label="Konum"><div class="kap"><ol class="mono">{"".join(ogeler)}</ol></div></nav>'


def org_sema():
    org = {
        "@type": "Organization",
        "@id": mutlak("#org"),
        "name": AYAR["ad"],
        "url": AYAR["site_url"],
        "logo": {"@type": "ImageObject", "url": mutlak("assets/logo-512.png"), "width": 512, "height": 512},
        "description": AYAR["aciklama"],
        "slogan": AYAR["slogan"],
    }
    if not bos(AYAR["eposta"]):
        org["email"] = AYAR["eposta"]
    if not bos(AYAR["telefon"]):
        org["telephone"] = AYAR["telefon"]
    sosyal = [v for v in AYAR["sosyal"].values() if v]
    if sosyal:
        org["sameAs"] = sosyal
    return org


def adres_sema():
    a = AYAR["adres"]
    if any(bos(a[k]) for k in ("sokak", "il")):
        return None
    d = {"@type": "PostalAddress", "streetAddress": a["sokak"], "addressLocality": a["il"], "addressCountry": a["ulke"]}
    if not bos(a["ilce"]):
        d["addressRegion"] = a["ilce"]
    if not bos(a["posta_kodu"]):
        d["postalCode"] = a["posta_kodu"]
    return d


def sss_sema(sorular):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in sorular]}


def sayfa(yol, baslik, aciklama, govde, *, konum=None, semalar=None, noindex=False, og=None, og_tur="website",
          aktif=None, sayfa_turu="WebPage", arama=None, tam_baslik=None):
    kok = kok_yolu(yol)
    url = mutlak(yol if yol != "404.html" else "")
    title = tam_baslik or (f"{baslik} | {AYAR['ad']}" if baslik != AYAR["ad"] else baslik)
    og_url = mutlak(og or "assets/og/sirli.jpg")

    graf = [org_sema()]
    if yol == "":
        graf.append({"@type": "WebSite", "@id": mutlak("#website"), "url": AYAR["site_url"], "name": AYAR["ad"],
                     "inLanguage": "tr-TR", "publisher": {"@id": mutlak("#org")},
                     "potentialAction": {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": mutlak("ara/") + "?q={search_term_string}"},
                                         "query-input": "required name=search_term_string"}})
    sayfa_sema = {"@type": sayfa_turu, "@id": url + "#sayfa", "url": url, "name": title, "description": aciklama,
                  "inLanguage": "tr-TR", "isPartOf": {"@type": "WebSite", "@id": mutlak("#website"), "url": AYAR["site_url"], "name": AYAR["ad"]},
                  "dateModified": YAYIN}
    if konum:
        sayfa_sema["breadcrumb"] = {"@id": url + "#konum"}
        graf.append({"@type": "BreadcrumbList", "@id": url + "#konum", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": ad, "item": mutlak(y)} for i, (ad, y) in enumerate(konum)]})
    if not noindex:
        graf.append(sayfa_sema)
    graf.extend(semalar or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graf}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    belge = f'''<!DOCTYPE html>
<html lang="tr" class="no-js" data-kok="{kok}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(aciklama)}">
<meta name="robots" content="{robots}">
{"" if noindex else f'<link rel="canonical" href="{e(url)}">'}
<meta property="og:type" content="{og_tur}">
<meta property="og:site_name" content="{e(AYAR["ad"])}">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(aciklama)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(og_url)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4F4F1">
<link rel="icon" href="{kok}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{kok}assets/apple-touch-icon.png">
<link rel="manifest" href="{kok}site.webmanifest">
<link rel="preload" href="{kok}assets/fonts/general-sans-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{kok}assets/fonts/general-sans-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{kok}assets/sirli.css">
<script>document.documentElement.className='js'</script>
<script src="{kok}assets/sirli.js" defer></script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{ust_html(kok, aktif)}
{konum_html(kok, konum)}
<main id="icerik">
{govde(kok) if callable(govde) else govde}
</main>
{alt_html(kok)}
</body>
</html>
'''
    hedef = CIKTI / (yol if yol.endswith(".html") else yol + "index.html")
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(belge, encoding="utf-8")
    SAYFALAR.append({"yol": yol, "baslik": baslik, "aciklama": aciklama, "noindex": noindex, "arama": arama})


# ——— Ortak parçalar ———
def bolum_bas(no, etiket, baslik, ek="", alt=""):
    alt_p = f'<p class="giris">{alt}</p>' if alt else ""
    return (f'<div class="bolum-bas"><div><p class="mono soluk">{no} / {e(etiket)}</p><h2 class="h-2">{baslik}</h2>{alt_p}</div>{ek}</div>')


def urun_kart(u, kok, seviye="h3", filtre=False):
    parlak = " parlak" if u["yuzey"] in ("Parlak", "Cilalı") else ""
    rozet = '<span class="rozet mono">Yeni</span>' if u["yeni"] <= 4 else ""
    ebatlar = " · ".join(x["ebat"] for x in u["ebatlar"])
    fiyat = f"{sayi_tr(u['fiyat'], 0)} TL / m²" if isinstance(u.get("fiyat"), (int, float)) else "Fiyat teklif ile"
    veri = ""
    if filtre:
        w, h = ebat_sayi(u["varsayilan"])
        veri = (f' data-urun-oge data-malzeme="{e(u["malzeme"])}" data-yuzey="{e(u["yuzey"])}" data-alan="{e(" ".join(u["alan"]))}"'
                f' data-kategori="{u["kategori"]}" data-ad="{e(u["ad"])}" data-sira="{u["yeni"]}" data-alan-cm2="{w * h:g}"')
    return f'''<li class="urun-kart"{veri}>
  <a href="{kok}urun/{u["slug"]}/">
    <div class="doku{parlak}">{rozet}{img(kok, u["doku"], f"{u['ad']} {tur(u)} yüzeyi", "(min-width: 1200px) 25vw, (min-width: 600px) 50vw, 100vw")}</div>
    <{seviye}>{e(u["ad"])}</{seviye}>
  </a>
  <p class="mono">{e(ebatlar)} cm · {e(u["yuzey"])} · {e(u["malzeme"])}</p>
  <p class="urun-fiyat">{fiyat}</p>
</li>'''


def sss_html(sorular, acik_ilk=False):
    return '<div class="sss">' + "".join(
        f'<details{" open" if acik_ilk and i == 0 else ""}><summary>{e(s)}</summary><div class="cevap"><p>{e(c)}</p></div></details>'
        for i, (s, c) in enumerate(sorular)) + "</div>"


def onizleme_html(kok, doku, ebat, etiket, *, derz="#EDEBE4", mm=2, desen="duz", dondur=True, kontroller=False, cls="", sinif_alan="", alan_cm=None, tekrar=1):
    kontrol = ""
    if kontroller:
        renkler = "".join(
            f'<button type="button" class="derz-renk" data-derz="{r}" aria-label="{ad} derz" aria-pressed="{"true" if r == derz else "false"}" style="background:{r}"></button>'
            for r, ad in DERZ_RENK)
        genislik = "".join(
            f'<button type="button" class="hap" data-derz-mm="{m}" aria-pressed="{"true" if m == mm else "false"}">{str(m).replace(".", ",")} mm</button>'
            for m in (1.5, 2, 3, 5))
        desenler = "".join(
            f'<button type="button" class="hap" data-desen="{k}" aria-pressed="{"true" if k == desen else "false"}">{ad}</button>'
            for k, ad in (("duz", "Düz"), ("sasirtmali", "Şaşırtmalı")))
        kontrol = f'''<div class="onizleme-kontrol" data-js-gerekli>
      <fieldset><legend class="mono">Derz rengi</legend><div class="hap-grup">{renkler}</div></fieldset>
      <fieldset><legend class="mono">Derz genişliği</legend><div class="hap-grup">{genislik}</div></fieldset>
      <fieldset><legend class="mono">Döşeme</legend><div class="hap-grup">{desenler}</div></fieldset>
    </div>'''
    return f'''<div class="{cls}" data-onizleme data-ebat="{e(ebat)}" data-doku="{kok}{gorsel(doku, 320)}" data-derz="{derz}" data-mm="{mm}" data-desen="{desen}" data-dondur="{"1" if dondur else "0"}"{f' data-alan-cm="{alan_cm}"' if alan_cm else ""}{f' data-tekrar="{tekrar}"' if tekrar > 1 else ""}>
    <div class="onizleme-alan {sinif_alan}" data-onizleme-alan role="img" aria-label="{e(etiket)}">{img(kok, doku, "", "(min-width: 900px) 50vw, 100vw")}</div>
    <p class="mono soluk" data-onizleme-not>{e(ebat)} cm karo · {str(mm).replace(".", ",")} mm derz</p>
    {kontrol}
  </div>'''


# ——— Anasayfa ———
def anasayfa():
    duvar = ["kobalt-sir", "pergel", "damar-beyaz", "zumrut-sir", "micir-acik", "traverten-kum", "derin-mavi", "toprak", "damar-gece"]

    def govde(kok):
        karolar = "".join(
            f'<a href="{kok}urun/{s}/" class="doku{" parlak" if URUN[s]["yuzey"] != "Mat" else ""}">{img(kok, URUN[s]["doku"], URUN[s]["ad"] + " " + tur(URUN[s]), "(min-width: 900px) 25vw, 50vw", lazy=False)}<span class="duvar-etiket mono">{e(URUN[s]["ad"])}</span></a>'
            for i, s in enumerate(duvar))
        kategoriler = "".join(
            f'<li><a href="{kok}malzeme/{k["slug"]}/"><div class="doku">{img(kok, k["doku"], k["ad"] + " örneği")}</div>'
            f'<span class="kategori-ad">{e(k["ad"])}<span class="mono">{sum(1 for u in URUNLER if u["kategori"] == k["slug"])}</span></span></a></li>'
            for k in I.KATEGORILER)
        yeniler = "".join(urun_kart(u, kok) for u in sirali_urunler()[:4])
        derzler = "".join(
            f'<div class="secim">{onizleme_html(kok, "kobalt-sir", "10×10", f"Kobalt Sır, {ad.lower()} derzle", derz=r, mm=3, alan_cm=40)}<span>{ad} derz</span></div>'
            for r, ad in (DERZ_RENK[0], DERZ_RENK[2], DERZ_RENK[3]))
        rehberler = "".join(
            f'<li><a href="{kok}rehber/{r["slug"]}/"><span class="mono">0{i + 1}</span><span><span class="h-3">{e(r["kisa_baslik"])}</span><p>{e(kisalt(r["aciklama"], 110))}</p></span></a></li>'
            for i, r in enumerate(I.REHBERLER))
        rehberler += f'<li><a href="{kok}fayans-hesaplama/"><span class="mono">04</span><span><span class="h-3">Kaç kutu lazım?</span><p>Duvar ve zemin ölçülerinden kutu sayısını fire payıyla birlikte hesaplayın.</p></span></a></li>'
        return f'''
<section class="kahraman" aria-labelledby="kahraman-baslik">
  <div class="kahraman-yazi">
    <p class="mono">Seramik · Porselen · Mozaik</p>
    <h1 class="h-dev" id="kahraman-baslik">Sırrı yüzeyinde.</h1>
    <p class="giris">Duvar ve yer seramiği, porselen karo, mozaik ve desenli karo. Her ürünü döşenmiş hâliyle görün, derzini seçin, kaç kutu gerektiğini hemen hesaplayın.</p>
    <div class="kahraman-eylem">
      <a class="dugme" href="{kok}koleksiyonlar/">Koleksiyonları gör</a>
      <a class="bag" href="{kok}fayans-hesaplama/">Kaç kutu lazım?</a>
    </div>
  </div>
  <div class="duvar" data-duvar>
    <div class="duvar-izgara">{karolar}</div>
    <button type="button" class="duvar-karistir" data-karistir data-js-gerekli>Karıştır</button>
  </div>
</section>

<section class="bolum" aria-labelledby="ilke-baslik">
  <div class="kap">
    {bolum_bas("01", "Nasıl seçilir", '<span id="ilke-baslik">Karo, derziyle birlikte seçilir.</span>')}
    <div class="kart-izgara">
      <div><span class="mono">01</span><h3 class="h-3">Döşenmiş hâlini gör</h3><p>Her ürün sayfasında karoyu gerçek ölçüsüyle bir duvara döşüyoruz. Derz rengini, genişliğini ve döşeme düzenini siz değiştirin.</p></div>
      <div><span class="mono">02</span><h3 class="h-3">Kutuyu doğru hesapla</h3><p>Ölçülerinizi girin, kapı ve pencereleri düşün, fire payını ekleyin. Kaç kutu gerektiği anında çıkar.</p></div>
      <div><span class="mono">03</span><h3 class="h-3">Malzemeyi doğru seç</h3><p>Duvar seramiği mi porselen mi, parlak mı mat mı? Rehberlerimiz kararı kısa ve net cevaplarla verir.</p></div>
      <div><span class="mono">04</span><h3 class="h-3">Teklifi tek mesajla al</h3><p>Sepetinizi oluşturun; ürünler ve kutu sayıları hazır bir mesajla WhatsApp ya da e-posta üzerinden bize gelsin.</p></div>
    </div>
  </div>
</section>

<section class="bolum" aria-labelledby="malzeme-baslik">
  <div class="kap">
    {bolum_bas("02", "Malzemeler", '<span id="malzeme-baslik">Yedi malzeme, tek dil.</span>', f'<a class="bag" href="{kok}koleksiyonlar/">Tüm ürünler</a>')}
    <ul class="kategori-izgara">{kategoriler}<li><a href="{kok}koleksiyonlar/"><span class="kategori-tum">Tüm ürünler →</span><span class="kategori-ad">Koleksiyonlar<span class="mono">{len(URUNLER)}</span></span></a></li></ul>
  </div>
</section>

<section class="bolum" aria-labelledby="yeni-baslik">
  <div class="kap">
    {bolum_bas("03", "Yeni gelenler", '<span id="yeni-baslik">Fırından yeni çıkanlar.</span>', f'<a class="bag" href="{kok}koleksiyonlar/">Tümünü gör</a>')}
    <ul class="urun-izgara">{yeniler}</ul>
  </div>
</section>

<section class="bant" aria-labelledby="pergel-baslik">
  <div class="bant-yazi">
    <p class="mono">Desenli karo · 20×20 cm</p>
    <h2 class="h-1" id="pergel-baslik">Dört karo,<br>bir daire.</h2>
    <p>Pergel'in her karosunda dört çeyrek daire var. Karolar yan yana geldiğinde çeyrekler tamamlanır, zemin kendi desenini çizer.</p>
    <div><a class="dugme dugme-ters" href="{kok}urun/pergel/">Pergel'i incele</a></div>
  </div>
  <div class="bant-desen" style="background-image:url('{kok}{gorsel("pergel", 640)}')" role="img" aria-label="Pergel desenli karoların döşenmiş görünümü"></div>
</section>

<section class="bolum" aria-labelledby="derz-baslik">
  <div class="kap">
    {bolum_bas("04", "Derz", '<span id="derz-baslik">Aynı karo, üç derz.</span>', f'<a class="bag" href="{kok}rehber/derz-rengi-nasil-secilir/">Derz rengi rehberi</a>', "Kobalt Sır'ın 10×10 cm karoları, yalnızca derz rengi değiştirilerek döşendi. Açık derz ritmi öne çıkarır, koyu derz ızgarayı grafiğe çevirir.")}
    <div class="iki-sutun" style="grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:16px">{derzler}</div>
  </div>
</section>

<section class="bolum" aria-labelledby="rehber-baslik">
  <div class="kap">
    {bolum_bas("05", "Rehber", '<span id="rehber-baslik">Seçmeden önce bilin.</span>', f'<a class="bag" href="{kok}rehber/">Tüm rehberler</a>')}
    <ul class="rehber-izgara">{rehberler}</ul>
  </div>
</section>
'''

    sayfa("", AYAR["ad"], AYAR["aciklama"], govde,
          tam_baslik=f"{AYAR['ad']} | Duvar seramiği, porselen karo ve mozaik",
          arama={"t": "Sayfa", "k": "anasayfa seramik porselen mozaik fayans karo"})


# ——— Koleksiyonlar ———
def koleksiyonlar():
    def hap(alan, deger, ad, secili=False):
        return f'<button type="button" class="hap" data-filtre="{alan}" data-deger="{e(deger)}" aria-pressed="{"true" if secili else "false"}">{e(ad)}</button>'

    def grup(etiket, alan, degerler):
        return f'<fieldset><legend class="mono">{etiket}</legend><div class="hap-grup">{hap(alan, "", "Tümü", True)}{"".join(hap(alan, d, d) for d in degerler)}</div></fieldset>'

    def govde(kok):
        malzemeler = "".join(f'<a class="hap" href="{kok}malzeme/{k["slug"]}/">{e(k["ad"])}</a>' for k in I.KATEGORILER)
        kartlar = "".join(urun_kart(u, kok, filtre=True) for u in sirali_urunler())
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">Koleksiyonlar</p>
  <h1 class="h-1">Tüm ürünler</h1>
  <p class="giris">Duvar seramiği, porselen karo, mozaik, desenli karo ve pişmiş toprak. Malzemeye, yüzeye ve kullanım alanına göre süzün; her ürünü döşenmiş hâliyle inceleyin.</p>
  <nav aria-label="Malzemeye göre" style="margin-top:28px"><div class="hap-grup">{malzemeler}</div></nav>
</div></section>
<div class="kap">
  <div class="filtre" data-filtre-kok data-js-gerekli>
    {grup("Malzeme", "malzeme", ["Seramik", "Porselen", "Pişmiş toprak"])}
    {grup("Yüzey", "yuzey", ["Parlak", "Mat", "Cilalı"])}
    {grup("Kullanım", "alan", ["Duvar", "Zemin"])}
    <label class="sirala"><span class="mono alan-etiket">Sırala</span>
      <select data-sirala>
        <option value="yeni">Yeni gelenler</option><option value="ad">Ada göre (A–Z)</option>
        <option value="buyuk">Ebat: büyükten küçüğe</option><option value="kucuk">Ebat: küçükten büyüğe</option>
      </select></label>
  </div>
  <h2 class="gizli">Ürün listesi</h2>
  <p class="mono soluk" style="margin:20px 0 28px" data-sayac aria-live="polite">{len(URUNLER)} ürün</p>
  <ul class="urun-izgara" data-urun-liste>{kartlar}</ul>
  <div class="sonuc-yok" data-bos hidden><p class="h-3">Bu seçimle eşleşen ürün yok.</p><button type="button" class="dugme dugme-cizgi" data-temizle>Filtreleri temizle</button></div>
  <div style="height:96px"></div>
</div>'''

    liste = {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": mutlak(f"urun/{u['slug']}/"), "name": u["ad"]} for i, u in enumerate(sirali_urunler())]}
    sayfa("koleksiyonlar/", "Seramik ve porselen karo koleksiyonları",
          "Duvar seramiği, mermer ve taş görünümlü porselen, terrazzo, mozaik, desenli karo ve pişmiş toprak. Malzeme, yüzey ve kullanım alanına göre süzün.",
          govde, konum=[("Anasayfa", ""), ("Koleksiyonlar", "koleksiyonlar/")], aktif="koleksiyonlar", sayfa_turu="CollectionPage",
          semalar=[liste], arama={"t": "Sayfa", "k": "tüm ürünler koleksiyon katalog filtre"})


# ——— Malzeme sayfaları ———
def malzeme_sayfalari():
    for k in I.KATEGORILER:
        urunler = [u for u in sirali_urunler() if u["kategori"] == k["slug"]]

        def govde(kok, k=k, urunler=urunler):
            kartlar = "".join(urun_kart(u, kok, "h3") for u in urunler)
            nerede = "".join(f"<li>{e(x)}</li>" for x in k["nerede"])
            dikkat = "".join(f"<li>{e(x)}</li>" for x in k["dikkat"])
            digerleri = "".join(f'<a class="hap" href="{kok}malzeme/{d["slug"]}/">{e(d["ad"])}</a>' for d in I.KATEGORILER if d["slug"] != k["slug"])
            rehberler = "".join(f'<li><a href="{kok}rehber/{r["slug"]}/">{e(r["kisa_baslik"])}</a></li>' for r in I.REHBERLER)
            return f'''
<section class="sayfa-bas"><div class="kap iki-sutun" style="align-items:end">
  <div>
    <p class="mono">Malzeme · {len(urunler)} ürün</p>
    <h1 class="h-1">{e(k["ad"])}</h1>
    <p class="giris">{e(k["giris"])}</p>
  </div>
  <div class="ozet"><p class="mono">Kısa tanım</p><p>{e(k["tanim"])}</p></div>
</div></section>
<section class="bolum"><div class="kap">
  {bolum_bas("01", "Ürünler", f"{e(k['ad'])} modelleri", f'<a class="bag" href="{kok}koleksiyonlar/">Tüm ürünler</a>')}
  <ul class="urun-izgara">{kartlar}</ul>
</div></section>
<section class="bolum"><div class="kap iki-sutun">
  <div><p class="mono soluk">02 / Kullanım</p><h2 class="h-2" style="margin:12px 0 24px">Nerede kullanılır?</h2><div class="metin"><ul>{nerede}</ul></div></div>
  <div><p class="mono soluk">03 / Uygulama</p><h2 class="h-2" style="margin:12px 0 24px">Dikkat edilecekler</h2><div class="metin"><ul>{dikkat}</ul></div></div>
</div></section>
<section class="bolum"><div class="kap iki-sutun">
  <div><p class="mono soluk">04 / Sorular</p><h2 class="h-2" style="margin-top:12px">{e(k["ad"])} hakkında sık sorulanlar</h2>
    <p class="soluk" style="margin-top:20px">Seçim için rehberlerimize de göz atın:</p><div class="metin"><ul>{rehberler}</ul></div></div>
  {sss_html(k["sss"], True)}
</div></section>
<section class="bolum"><div class="kap"><p class="mono soluk" style="margin-bottom:16px">Diğer malzemeler</p><div class="hap-grup">{digerleri}</div></div></section>'''

        liste = {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": mutlak(f"urun/{u['slug']}/"), "name": u["ad"]} for i, u in enumerate(urunler)]}
        sayfa(f"malzeme/{k['slug']}/", f"{bas_harf(k['ad'])} modelleri ve seçim rehberi", kisalt(f"{k['tanim']} {k['giris']}"),
              govde, konum=[("Anasayfa", ""), ("Koleksiyonlar", "koleksiyonlar/"), (k["ad"], f"malzeme/{k['slug']}/")],
              aktif="koleksiyonlar", sayfa_turu="CollectionPage", og=f"assets/og/malzeme-{k['slug']}.jpg",
              semalar=[liste, sss_sema(k["sss"])], arama={"t": "Malzeme", "k": " ".join(k["nerede"])})


# ——— Ürün sayfaları ———
def urun_sayfalari():
    for u in URUNLER:
        k = KATEGORI[u["kategori"]]
        kutular = {x["ebat"]: kutu_m2(x["ebat"], x["kutu_adet"]) for x in u["ebatlar"]}
        varsayilan_m2 = kutular[u["varsayilan"]]
        fire = 15 if u["kategori"] == "desenli-karo" else 10
        alan_m2 = 3 * 2.4
        kutu_sayisi = math.ceil(alan_m2 * (1 + fire / 100) / varsayilan_m2 - 1e-9)
        ilgili = [x for x in sirali_urunler() if x["kategori"] == u["kategori"] and x["slug"] != u["slug"]]
        ilgili += [x for x in sirali_urunler() if x["slug"] != u["slug"] and x not in ilgili]
        ilgili = ilgili[:4]
        fiyat_var = isinstance(u.get("fiyat"), (int, float))

        def govde(kok, u=u, k=k, kutular=kutular, varsayilan_m2=varsayilan_m2, fire=fire, kutu_sayisi=kutu_sayisi, ilgili=ilgili, fiyat_var=fiyat_var):
            ebat_btn = "".join(
                f'<button type="button" class="hap" data-ebat-sec="{e(x["ebat"])}" aria-pressed="{"true" if x["ebat"] == u["varsayilan"] else "false"}">{e(x["ebat"])} cm</button>'
                for x in u["ebatlar"])
            kutu_satir = "<br>".join(f'{e(x["ebat"])} cm: {x["kutu_adet"]} adet · {sayi_tr(kutular[x["ebat"]])} m²' for x in u["ebatlar"])
            teknik = [("Malzeme", u["malzeme"]), ("Tür", tur(u)[:1].upper() + tur(u)[1:]), ("Yüzey", u["yuzey"]),
                      ("Ebat", " · ".join(x["ebat"] for x in u["ebatlar"]) + " cm"), ("Renk", u["renk"]),
                      ("Kullanım alanı", ", ".join(a.lower() for a in u["alan"]).capitalize())]
            if u.get("parca"):
                teknik.append(("Parça ölçüsü", f"{u['parca']} cm (file üzerinde)"))
            if u.get("seri"):
                teknik.append(("Seri", u["seri"]))
            teknik.append(("Kutu içeriği", kutu_satir))
            teknik.append(("Kalınlık", e(u["kalinlik"]) + " mm" if u.get("kalinlik") else "[KALINLIK]"))
            if "Zemin" in u["alan"]:
                teknik.append(("Kaymazlık", e(u["kaymazlik"]) if u.get("kaymazlik") else "[KAYMAZLIK SINIFI]"))
            teknik_html = "".join(f'<tr><th scope="row">{e(a)}</th><td>{d if a == "Kutu içeriği" else e(d)}</td></tr>' for a, d in teknik)
            nerede = "".join(f"<li>{e(x)}</li>" for x in k["nerede"])
            dikkat = "".join(f"<li>{e(x)}</li>" for x in k["dikkat"])
            fiyat_html = (f'<p class="h-3">{sayi_tr(u["fiyat"], 0)} TL <span class="mono soluk">/ m²</span></p>' if fiyat_var
                          else '<p class="soluk" style="margin:0">Fiyat, ürün ve kutu sayısına göre teklifle verilir.</p>')
            ilgili_html = "".join(urun_kart(x, kok, "h3") for x in ilgili)
            fire_btn = "".join(
                f'<button type="button" class="hap" data-fire="{f}" aria-pressed="{"true" if f == fire else "false"}">%{f} {ad}</button>'
                for f, ad in ((10, "düz"), (15, "çapraz / desenli")))
            return f'''
<section class="urun-duzen">
  {onizleme_html(kok, u["doku"], u["varsayilan"], f"{u['ad']} döşenmiş görünüm önizlemesi", dondur=u["kategori"] != "desenli-karo", kontroller=True, cls="urun-gorsel", tekrar=u.get("doku_tekrar", 1))}
  <div class="urun-bilgi">
    <div>
      <p class="mono"><a href="{kok}malzeme/{k["slug"]}/">{e(k["ad"])}</a> · {e(u["yuzey"])}</p>
      <h1 class="h-1">{e(u["ad"])}</h1>
      <p class="ozellik mono soluk"><span data-ebat-yazi>{e(u["varsayilan"])}</span> cm · {e(u["malzeme"])} · {e(", ".join(u["alan"]))}</p>
    </div>
    <p style="margin:0;font-size:17px">{e(u["aciklama"])}</p>
    {fiyat_html}
    {f'<div class="secim"><span>Ebat</span><div class="hap-grup">{ebat_btn}</div></div>' if len(u["ebatlar"]) > 1 else ""}
    <form class="hesap" data-hesap>
      <div class="hesap-bas"><h2>Kaç kutu lazım?</h2><span class="mono soluk">1 kutu = <span data-kutu-m2>{sayi_tr(varsayilan_m2)}</span> m²</span></div>
      <div class="hesap-alanlar">
        <label>En (m)<input name="en" type="text" inputmode="decimal" value="3" autocomplete="off"></label>
        <label>Boy (m)<input name="boy" type="text" inputmode="decimal" value="2,4" autocomplete="off"></label>
      </div>
      <fieldset><legend class="mono">Fire payı</legend><div class="hap-grup">{fire_btn}</div></fieldset>
      <div class="hesap-sonuc" aria-live="polite">
        <div><span>Alan</span><output data-sonuc="alan">{sayi_tr(3 * 2.4)} m²</output></div>
        <div><span>Fireli alan</span><output data-sonuc="fireli">{sayi_tr(3 * 2.4 * (1 + fire / 100))} m²</output></div>
        <div><span>Kutu</span><strong class="vurgu" data-sonuc="kutu">{kutu_sayisi}</strong></div>
      </div>
      <div class="eylem-satir">
        <button type="button" class="dugme" data-sepete-ekle data-js-gerekli><span>Sepete ekle · <span data-adet>{kutu_sayisi}</span> kutu</span></button>
        <a class="dugme dugme-cizgi" href="{kok}iletisim/?konu=numune">Numune iste</a>
      </div>
      <p class="duyuru" data-duyuru role="status"></p>
    </form>
  </div>
</section>
<section class="bolum"><div class="kap iki-sutun">
  <div>
    <p class="mono soluk">01 / Kısa bilgi</p>
    <h2 class="h-2" style="margin:12px 0 24px">{e(u["ad"])} nedir?</h2>
    <div class="ozet"><p>{e(kisa_bilgi(u))}</p></div>
    <h3 class="h-3" style="margin:40px 0 14px">Nerede kullanılır?</h3>
    <div class="metin"><ul>{nerede}</ul></div>
    <h3 class="h-3" style="margin:32px 0 14px">Uygulama notları</h3>
    <div class="metin"><ul>{dikkat}</ul></div>
  </div>
  <div>
    <p class="mono soluk">02 / Teknik bilgiler</p>
    <h2 class="h-2" style="margin:12px 0 24px">Özellikler</h2>
    <div class="tablo-kutu"><table class="teknik"><caption class="gizli">{e(u["ad"])} teknik bilgileri</caption><tbody>{teknik_html}</tbody></table></div>
    <p class="mono soluk" style="margin-top:14px">Karolar üretim partisine göre ton farkı gösterebilir. İhtiyacın tamamını aynı partiden alın.</p>
  </div>
</div></section>
<section class="bolum"><div class="kap iki-sutun">
  <div><p class="mono soluk">03 / Sorular</p><h2 class="h-2" style="margin-top:12px">Sık sorulanlar</h2>
    <p class="soluk" style="margin-top:16px"><a href="{kok}rehber/seramik-mi-porselen-mi/">Seramik mi porselen mi?</a> · <a href="{kok}rehber/derz-rengi-nasil-secilir/">Derz rengi nasıl seçilir?</a></p></div>
  {sss_html(k["sss"], True)}
</div></section>
<section class="bolum"><div class="kap">
  {bolum_bas("04", "Birlikte bakın", "Benzer ürünler")}
  <ul class="urun-izgara">{ilgili_html}</ul>
</div></section>
<script type="application/json" id="urun-veri">{json.dumps({"slug": u["slug"], "ad": u["ad"], "varsayilan": u["varsayilan"], "kutu": kutular}, ensure_ascii=False)}</script>'''

        urun_sema = {
            "@type": "Product", "@id": mutlak(f"urun/{u['slug']}/#urun"), "name": u["ad"], "description": u["aciklama"],
            "image": [mutlak(gorsel(u["doku"], 640)), mutlak(f"assets/og/{u['slug']}.jpg")],
            "url": mutlak(f"urun/{u['slug']}/"), "sku": u["slug"], "brand": {"@type": "Brand", "name": AYAR["ad"]},
            "category": k["ad"], "material": u["malzeme"], "color": u["renk"],
            "size": " / ".join(x["ebat"] + " cm" for x in u["ebatlar"]),
            "additionalProperty": [
                {"@type": "PropertyValue", "name": "Yüzey", "value": u["yuzey"]},
                {"@type": "PropertyValue", "name": "Kullanım alanı", "value": ", ".join(u["alan"])},
                {"@type": "PropertyValue", "name": "Tür", "value": tur(u)},
            ] + [{"@type": "PropertyValue", "name": f"Kutu içeriği ({x['ebat']} cm)", "value": kutular[x["ebat"]], "unitCode": "MTK", "unitText": "m²"} for x in u["ebatlar"]],
        }
        if u.get("kalinlik"):
            urun_sema["depth"] = {"@type": "QuantitativeValue", "value": u["kalinlik"], "unitCode": "MMT"}
        if fiyat_var:
            urun_sema["offers"] = {"@type": "Offer", "url": mutlak(f"urun/{u['slug']}/"), "priceCurrency": "TRY", "price": u["fiyat"],
                                   "priceSpecification": {"@type": "UnitPriceSpecification", "price": u["fiyat"], "priceCurrency": "TRY", "unitCode": "MTK", "referenceQuantity": {"@type": "QuantitativeValue", "value": 1, "unitCode": "MTK"}},
                                   "seller": {"@id": mutlak("#org")}}
        baslik = f"{u['ad']} {u['varsayilan']} cm {bas_harf(tur(u))}"
        sayfa(f"urun/{u['slug']}/", baslik, kisalt(f"{kisa_bilgi(u)} {u['aciklama']}"), govde,
              konum=[("Anasayfa", ""), ("Koleksiyonlar", "koleksiyonlar/"), (k["ad"], f"malzeme/{k['slug']}/"), (u["ad"], f"urun/{u['slug']}/")],
              aktif="koleksiyonlar", og=f"assets/og/{u['slug']}.jpg", og_tur="product", sayfa_turu="ItemPage",
              semalar=[urun_sema], arama={"t": "Ürün", "k": f"{u['malzeme']} {u['yuzey']} {u['renk']} {tur(u)} {' '.join(u['alan'])} {ebat_metni(u)}"})


# ——— Rehberler ———
def icindekiler(govde_html):
    basliklar = re.findall(r'<h2 id="([^"]+)">(.+?)</h2>', govde_html)
    return "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", b)}</a></li>' for i, b in basliklar)


def makale_duzen(kok, ozet, govde_html, sorular, ilgili):
    ilgili_html = "".join(urun_kart(URUN[s], kok, "h3") for s in ilgili)
    return f'''
<div class="kap metin-duzen">
  <nav class="icindekiler" aria-label="Bu sayfada"><p class="mono soluk">Bu sayfada</p><ol>{icindekiler(govde_html)}<li><a href="#sorular">Sık sorulanlar</a></li></ol></nav>
  <article class="metin">
    <div class="ozet"><p class="mono">Kısa cevap</p><p>{e(ozet)}</p></div>
    {govde_html}
    <h2 id="sorular">Sık sorulanlar</h2>
    {sss_html(sorular)}
  </article>
</div>
<section class="bolum" style="border-top:1px solid var(--derz)"><div class="kap">
  {bolum_bas("→", "Ürünler", "Bu rehberle ilgili ürünler")}
  <ul class="urun-izgara">{ilgili_html}</ul>
</div></section>'''


def rehber_sayfalari():
    for r in I.REHBERLER:
        def govde(kok, r=r):
            return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">Rehber · <time datetime="{YAYIN}">{tarih_tr(YAYIN)}</time> tarihinde güncellendi</p>
  <h1 class="h-1" style="max-width:20ch">{e(r["baslik"])}</h1>
  <p class="giris">{e(r["aciklama"])}</p>
</div></section>
{makale_duzen(kok, r["ozet"], r["govde"], r["sss"], r["ilgili"])}'''

        makale = {"@type": "Article", "@id": mutlak(f"rehber/{r['slug']}/#makale"), "headline": r["baslik"], "description": r["aciklama"],
                  "abstract": r["ozet"], "datePublished": YAYIN, "dateModified": YAYIN, "inLanguage": "tr-TR",
                  "image": mutlak(f"assets/og/rehber-{r['slug']}.jpg"), "author": {"@id": mutlak("#org")}, "publisher": {"@id": mutlak("#org")},
                  "mainEntityOfPage": mutlak(f"rehber/{r['slug']}/")}
        sayfa(f"rehber/{r['slug']}/", r["kisa_baslik"], r["aciklama"], govde,
              konum=[("Anasayfa", ""), ("Rehber", "rehber/"), (r["kisa_baslik"], f"rehber/{r['slug']}/")],
              aktif="rehber", og=f"assets/og/rehber-{r['slug']}.jpg", og_tur="article", semalar=[makale, sss_sema(r["sss"])],
              tam_baslik=f"{r['baslik']} | {AYAR['ad']}" if len(r["baslik"]) < 50 else r["baslik"],
              arama={"t": "Rehber", "k": re.sub(r"<[^>]+>", " ", r["govde"])[:600]})

    def govde(kok):
        ogeler = "".join(
            f'<li><a href="{kok}rehber/{r["slug"]}/"><span class="mono">0{i + 1}</span><span><span class="h-3">{e(r["kisa_baslik"])}</span><p>{e(r["aciklama"])}</p></span></a></li>'
            for i, r in enumerate(I.REHBERLER))
        ogeler += f'<li><a href="{kok}fayans-hesaplama/"><span class="mono">04</span><span><span class="h-3">Fayans hesaplama</span><p>{e(I.HESAP["aciklama"])}</p></span></a></li>'
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">Rehber</p>
  <h1 class="h-1">Seçmeden önce bilin.</h1>
  <p class="giris">Malzeme, derz, banyo ve hesaplama üzerine kısa ve net rehberler. Her rehber, en başta tek paragraflık bir kısa cevapla başlar.</p>
</div></section>
<section class="bolum"><div class="kap"><ul class="rehber-izgara">{ogeler}</ul></div></section>'''

    sayfa("rehber/", "Karo seçim rehberleri",
          "Seramik ile porselen farkı, derz rengi seçimi, banyo için karo seçimi ve fayans hesaplama üzerine kısa ve net rehberler.",
          govde, konum=[("Anasayfa", ""), ("Rehber", "rehber/")], aktif="rehber", sayfa_turu="CollectionPage",
          arama={"t": "Sayfa", "k": "rehber bilgi nasıl seçilir"})


# ——— Fayans hesaplama ———
def hesaplama():
    h = I.HESAP

    def govde(kok):
        secenekler = "".join(
            f'<option value="{u["slug"]}|{x["ebat"]}" data-ebat="{e(x["ebat"])}" data-kutu="{sayi_tr(kutu_m2(x["ebat"], x["kutu_adet"]))}"{" selected" if u["slug"] == "kobalt-sir" and x["ebat"] == "10×10" else ""}>{e(u["ad"])} · {e(x["ebat"])} cm</option>'
            for u in sirali_urunler() for x in u["ebatlar"])
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">Araç · <time datetime="{YAYIN}">{tarih_tr(YAYIN)}</time> tarihinde güncellendi</p>
  <h1 class="h-1">Fayans hesaplama</h1>
  <p class="giris">{e(h["aciklama"])}</p>
</div></section>
<section class="bolum"><div class="kap iki-sutun">
  <form class="hesap" data-tam-hesap data-js-gerekli>
    <div class="hesap-bas"><h2>Kaplanacak yüzeyler</h2><span class="mono soluk">metre</span></div>
    <div class="yuzey-liste" data-yuzeyler></div>
    <div><button type="button" class="hap" data-yuzey-ekle>+ Yüzey ekle</button></div>
    <div class="hesap-bas"><h2>Düşülecek boşluklar</h2><span class="mono soluk">kapı, pencere, dolap</span></div>
    <div class="yuzey-liste" data-bosluklar></div>
    <div><button type="button" class="hap" data-bosluk-ekle>+ Boşluk ekle</button></div>
    <div class="hesap-alanlar">
      <label>Ürün<select name="urun"><option value="" data-kutu="">Ürün seçmeden hesapla</option>{secenekler}</select></label>
      <label>1 kutu (m²)<input name="kutu" type="text" inputmode="decimal" value="0,50" autocomplete="off"></label>
      <label>Fire payı<select name="fire"><option value="5">%5 · geniş, sade alan</option><option value="10" selected>%10 · düz döşeme</option><option value="15">%15 · çapraz, desenli</option><option value="20">%20 · çok köşeli alan</option></select></label>
    </div>
    <div class="hesap-sonuc" aria-live="polite">
      <div><span>Net alan</span><output data-sonuc="net">5,31 m²</output></div>
      <div><span>Fireli alan</span><output data-sonuc="fireli">5,84 m²</output></div>
      <div><span>Kutu</span><strong class="vurgu" data-sonuc="kutu">12</strong></div>
    </div>
    <p class="soluk" style="margin:0" data-sonuc="adet" aria-live="polite"></p>
  </form>
  <noscript><div class="ozet"><p>Hesaplama aracı JavaScript gerektirir. Formül: (Toplam alan − Boşluklar) × (1 + Fire) ÷ Kutu m², sonuç yukarı yuvarlanır.</p></div></noscript>
  <div class="metin" style="padding-top:8px">
    <div class="ozet"><p class="mono">Kısa cevap</p><p>{e(h["ozet"])}</p></div>
  </div>
</div></section>
<template id="yuzey-sablon"><div class="yuzey-satir"><label>Ad<input name="ad" type="text" autocomplete="off"></label><label>En (m)<input name="en" type="text" inputmode="decimal" autocomplete="off"></label><label>Boy (m)<input name="boy" type="text" inputmode="decimal" autocomplete="off"></label><button type="button" class="sil" aria-label="Satırı sil">×</button></div></template>
{makale_duzen(kok, h["ozet"], h["govde"], h["sss"], ["kobalt-sir", "damar-beyaz", "pergel", "derin-mavi"]).replace('<div class="ozet"><p class="mono">Kısa cevap</p><p>' + e(h["ozet"]) + '</p></div>', "", 1)}'''

    uygulama = {"@type": "WebApplication", "name": "Fayans hesaplama", "url": mutlak("fayans-hesaplama/"), "applicationCategory": "UtilitiesApplication",
                "operatingSystem": "Tüm tarayıcılar", "inLanguage": "tr-TR", "isAccessibleForFree": True, "description": h["aciklama"],
                "offers": {"@type": "Offer", "price": 0, "priceCurrency": "TRY"}, "publisher": {"@id": mutlak("#org")}}
    sayfa("fayans-hesaplama/", "Fayans hesaplama: Kaç kutu karo lazım?", h["aciklama"], govde,
          konum=[("Anasayfa", ""), ("Rehber", "rehber/"), ("Fayans hesaplama", "fayans-hesaplama/")], aktif="hesaplama",
          og="assets/og/fayans-hesaplama.jpg", semalar=[uygulama, sss_sema(h["sss"])],
          arama={"t": "Araç", "k": "fayans hesaplama kaç kutu karo metrekare m2 fire payı"})


# ——— İlham ———
def ilham():
    def govde(kok):
        kartlar = ""
        for i, f in enumerate(I.ILHAM):
            a, b = (URUN[s] for s in f["urunler"])
            linkler = "".join(f'<li><a class="hap" href="{kok}urun/{s}/">{e(URUN[s]["ad"])}</a></li>' for s in f["urunler"])
            kartlar += f'''<li class="ilham-kart">
  <div class="kompozisyon" role="img" aria-label="{e(a["ad"])} ve {e(b["ad"])} birlikte">
    <div style="background-image:url('{kok}{gorsel(a["doku"], 320)}')"></div><div style="background-image:url('{kok}{gorsel(b["doku"], 320)}')"></div>
  </div>
  <p class="mono soluk">0{i + 1} · {e(f["mekan"])}</p>
  <h2 class="h-3">{e(f["baslik"])}</h2>
  <p style="margin:0;color:var(--tas);max-width:56ch">{e(f["metin"])}</p>
  <ul>{linkler}</ul>
</li>'''
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">İlham</p>
  <h1 class="h-1">Birlikte iyi duranlar.</h1>
  <p class="giris">Ürünlerimizi mekân mekân bir araya getirdik. Bunlar tamamlanmış projeler değil; karar verirken yan yana düşünmeniz için hazırladığımız uygulama fikirleri.</p>
</div></section>
<section class="bolum"><div class="kap"><ul class="ilham-izgara">{kartlar}</ul></div></section>'''

    sayfa("ilham/", "İlham: karo kombinasyonları ve uygulama fikirleri",
          "Mutfak, banyo, giriş ve yaşam alanı için seramik ve porselen karo kombinasyonları. Hangi karo hangisiyle iyi durur, derz nasıl seçilir?",
          govde, konum=[("Anasayfa", ""), ("İlham", "ilham/")], aktif="ilham", og="assets/og/ilham.jpg",
          arama={"t": "Sayfa", "k": "ilham kombinasyon mutfak banyo giriş salon fikir"})


# ——— Kurumsal sayfalar ———
def taslak_kutu(metin):
    return '<div class="bilgi" style="margin-bottom:28px"><strong>Taslak.</strong> Köşeli parantez içindeki bilgiler doldurulmalı ve metin yayımlanmadan önce bir hukukçuya kontrol ettirilmelidir.</div>' if "[" in metin else ""


def basit_sayfa(yol, baslik, h1, aciklama, etiket, metin_html, aktif=None, taslak=False, ek_sema=None):
    def govde(kok):
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">{e(etiket)}</p>
  <h1 class="h-1">{e(h1)}</h1>
  <p class="giris">{e(aciklama)}</p>
</div></section>
<div class="kap metin-duzen">
  <nav class="icindekiler" aria-label="Bu sayfada"><p class="mono soluk">Bu sayfada</p><ol>{icindekiler(metin_html)}</ol></nav>
  <article class="metin">{taslak_kutu(metin_html) if taslak else ""}{metin_html.replace("{kok}", kok)}</article>
</div>'''
    sayfa(yol, baslik, aciklama, govde, konum=[("Anasayfa", ""), (h1, yol)], aktif=aktif, semalar=ek_sema or [],
          arama={"t": "Sayfa", "k": re.sub(r"<[^>]+>", " ", metin_html)[:300]})


def kurumsal():
    a = AYAR["adres"]
    adres_tam = f'{a["sokak"]}, {a["ilce"]} / {a["il"]} {a["posta_kodu"]}'

    # Hakkımızda
    def hakkimizda_govde(kok):
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">Hakkımızda</p>
  <h1 class="h-1" style="max-width:18ch">Karoyu, döşendiği yerde düşünürüz.</h1>
  <p class="giris">{e(AYAR["aciklama"])}</p>
</div></section>
<section class="bolum"><div class="kap iki-sutun">
  <p class="ifade">Bir karo tek başına görünmez; derziyle, ışığıyla ve yanındaki karoyla birlikte görünür.</p>
  <div class="metin">
    <p>Karo seçmek çoğu zaman bir katalog sayfasından ya da elde tutulan tek bir parçadan yapılır. Oysa duvara ya da zemine döşendiğinde karo yüzlercesiyle yan yana gelir; derz çizgileri bir ızgara kurar, sır ışığı yakalar, desen tekrar eder.</p>
    <p>Sırlı'yı bu yüzden yüzeyi bütün olarak göstermek üzerine kurduk. Her ürünü gerçek ölçüsüyle döşenmiş hâlde gösteriyor, derzini sizinle birlikte seçiyor ve kaç kutu gerektiğini baştan hesaplıyoruz.</p>
    <p>Ürün yelpazemiz parlak sırlı duvar seramiklerinden büyük ebatlı porselen karolara, mozaikten desenli karoya ve pişmiş toprağa uzanır.</p>
  </div>
</div></section>
<section class="bolum"><div class="kap">
  {bolum_bas("01", "İlkeler", "Nasıl çalışıyoruz?")}
  <div class="kart-izgara">
    <div><span class="mono">01</span><h3 class="h-3">Önce yüzey</h3><p>Karoyu tek başına değil, döşenmiş yüzey olarak gösteririz.</p></div>
    <div><span class="mono">02</span><h3 class="h-3">Açık bilgi</h3><p>Ebat, yüzey, kutu içeriği ve kullanım alanı her ürün sayfasında aynı düzende yazar.</p></div>
    <div><span class="mono">03</span><h3 class="h-3">Doğru miktar</h3><p>Eksik karo işi durdurur, fazlası bütçeyi yorar. Hesabı fire payıyla birlikte yaparız.</p></div>
    <div><span class="mono">04</span><h3 class="h-3">Numuneyle karar</h3><p>Ekranda gördüğünüzü elinizde de görün: numune isteyin ya da bize uğrayın.</p></div>
  </div>
</div></section>
<section class="bolum"><div class="kap iki-sutun">
  <div><p class="mono soluk">02 / Firma</p><h2 class="h-2" style="margin-top:12px">Firma bilgileri</h2></div>
  <div class="tablo-kutu"><table class="teknik"><tbody>
    <tr><th scope="row">Unvan</th><td>{e(AYAR["veri_sorumlusu"])}</td></tr>
    <tr><th scope="row">Adres</th><td>{e(adres_tam)}</td></tr>
    <tr><th scope="row">Telefon</th><td>{iletisim_satiri("tel", AYAR["telefon"])}</td></tr>
    <tr><th scope="row">E-posta</th><td>{iletisim_satiri("eposta", AYAR["eposta"])}</td></tr>
    <tr><th scope="row">MERSİS</th><td>{e(AYAR["mersis"])}</td></tr>
  </tbody></table></div>
</div></section>'''

    sayfa("hakkimizda/", "Hakkımızda", f"{AYAR['ad']} hakkında: karoyu döşendiği yüzeyle, derziyle ve doğru miktarıyla birlikte seçmenize yardım ediyoruz.",
          hakkimizda_govde, konum=[("Anasayfa", ""), ("Hakkımızda", "hakkimizda/")], aktif="hakkimizda", sayfa_turu="AboutPage",
          arama={"t": "Sayfa", "k": "hakkımızda firma biz kimiz"})

    # İletişim
    def iletisim_govde(kok):
        saatler = "".join(f'<tr><th scope="row">{e(s["gunler"])}</th><td>{e(s["saat"])}</td></tr>' for s in AYAR["calisma_saatleri"])
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">İletişim</p>
  <h1 class="h-1">Teklif, numune, soru.</h1>
  <p class="giris">Ürün seçimi, kutu hesabı ya da fiyat teklifi için yazın veya arayın. Showroom'umuza uğrayıp numunelere dokunabilirsiniz.</p>
</div></section>
<section class="bolum"><div class="kap iki-sutun">
  <div>
    <div class="tablo-kutu"><table class="teknik"><caption class="gizli">İletişim bilgileri</caption><tbody>
      <tr><th scope="row">Adres</th><td><address>{e(adres_tam)}</address></td></tr>
      <tr><th scope="row">Telefon</th><td>{iletisim_satiri("tel", AYAR["telefon"])}</td></tr>
      <tr><th scope="row">WhatsApp</th><td>{e(AYAR["whatsapp"]) if bos(AYAR["whatsapp"]) else f'<a href="https://wa.me/{re.sub(r"[^0-9]", "", AYAR["whatsapp"])}">{e(AYAR["whatsapp"])}</a>'}</td></tr>
      <tr><th scope="row">E-posta</th><td>{iletisim_satiri("eposta", AYAR["eposta"])}</td></tr>
    </tbody></table></div>
    <h2 class="h-3" style="margin:36px 0 14px">Çalışma saatleri</h2>
    <div class="tablo-kutu"><table class="teknik"><caption class="gizli">Çalışma saatleri</caption><tbody>{saatler}</tbody></table></div>
  </div>
  <form class="form" data-eposta-form data-eposta="{e(AYAR["eposta"])}">
    <h2 class="h-3">Bize yazın</h2>
    <label>Konu<select name="konu"><option value="teklif">Fiyat teklifi</option><option value="numune">Numune talebi</option><option value="uygulama">Uygulama sorusu</option><option value="diger">Diğer</option></select></label>
    <label>Ad soyad<input name="ad" type="text" autocomplete="name" required></label>
    <label>Telefon<input name="telefon" type="tel" autocomplete="tel"></label>
    <label>E-posta<input name="eposta" type="email" autocomplete="email"></label>
    <label>Mesajınız<textarea name="mesaj" required></textarea></label>
    <p class="mono soluk" style="margin:0">Form, e-posta uygulamanızı açar; bilgileriniz bu siteye kaydedilmez. <a href="{kok}kvkk/">KVKK aydınlatma metni</a></p>
    <div><button class="dugme" type="submit">E-postayı hazırla</button></div>
    <p class="duyuru" data-form-durum role="status"></p>
  </form>
</div></section>'''

    semalar = []
    adres = adres_sema()
    if adres:
        is_yeri = {"@type": "HomeGoodsStore", "@id": mutlak("#magaza"), "name": AYAR["ad"], "url": AYAR["site_url"], "address": adres,
                   "image": mutlak("assets/og/sirli.jpg"), "parentOrganization": {"@id": mutlak("#org")}}
        if not bos(AYAR["telefon"]):
            is_yeri["telephone"] = AYAR["telefon"]
        if AYAR["konum"].get("enlem") is not None:
            is_yeri["geo"] = {"@type": "GeoCoordinates", "latitude": AYAR["konum"]["enlem"], "longitude": AYAR["konum"]["boylam"]}
        saatler = [{"@type": "OpeningHoursSpecification", "dayOfWeek": s["schema_gunler"], "opens": s["acilis"], "closes": s["kapanis"]}
                   for s in AYAR["calisma_saatleri"] if s.get("acilis") and s.get("kapanis")]
        if saatler:
            is_yeri["openingHoursSpecification"] = saatler
        semalar.append(is_yeri)
    sayfa("iletisim/", "İletişim ve showroom", f"{AYAR['ad']} iletişim bilgileri, showroom adresi ve çalışma saatleri. Fiyat teklifi, numune ve uygulama soruları için bize ulaşın.",
          iletisim_govde, konum=[("Anasayfa", ""), ("İletişim", "iletisim/")], aktif="iletisim", sayfa_turu="ContactPage", semalar=semalar,
          arama={"t": "Sayfa", "k": "iletişim adres telefon showroom numune teklif whatsapp"})

    # SSS
    def sss_govde(kok):
        gruplar = "".join(
            f'<section class="bolum" style="padding-block:48px"><div class="kap iki-sutun"><h2 class="h-2">{e(ad)}</h2>{sss_html(sorular, i == 0)}</div></section>'
            for i, (ad, sorular) in enumerate(I.GENEL_SSS))
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">Sık sorulan sorular</p>
  <h1 class="h-1">Kısa sorular, net cevaplar.</h1>
  <p class="giris">Ürün seçimi, hesaplama, sipariş ve teslimat hakkında en çok sorulanlar. Cevabını bulamadığınız soruyu <a href="{kok}iletisim/">bize yazın</a>.</p>
</div></section>{gruplar}'''

    tum = [s for _, sorular in I.GENEL_SSS for s in sorular]
    sayfa("sss/", "Sık sorulan sorular", "Seramik ve porselen karo seçimi, kutu hesabı, sipariş, teslimat ve iade hakkında sık sorulan sorular ve kısa cevapları.",
          sss_govde, konum=[("Anasayfa", ""), ("Sık sorulan sorular", "sss/")], semalar=[sss_sema(tum)], sayfa_turu="FAQPage",
          arama={"t": "Sayfa", "k": " ".join(s for s, _ in tum)})

    # Teslimat
    basit_sayfa("teslimat/", "Teslimat", "Teslimat", "Teslimat bölgeleri, süreleri ve teslim alırken kontrol etmeniz gerekenler.", "Kurumsal", '''
<h2 id="bolgeler">Bölgeler ve süreler</h2>
<p>Teslimat yaptığımız bölgeler: [TESLİMAT BÖLGELERİ]. Stoktaki ürünler için teslimat süresi [TESLİMAT SÜRESİ] iş günüdür. Kesin tarih, teklif onayından sonra sizinle paylaşılır.</p>
<h2 id="ucret">Teslimat ücreti</h2>
<p>[TESLİMAT ÜCRETİ VE KOŞULLARI]</p>
<h2 id="kontrol">Teslim alırken kontrol edin</h2>
<ul>
<li>Kutu sayısını irsaliyeyle karşılaştırın.</li>
<li>Kutularda ezik, ıslaklık ya da kırık sesi olup olmadığına bakın. Hasarlı kutuyu tutanakla teslim alın.</li>
<li>Kutuların üzerindeki parti ve ton bilgisinin aynı olduğunu kontrol edin.</li>
</ul>
<h2 id="saklama">Uygulamaya kadar saklama</h2>
<p>Kutuları kuru, düz bir zeminde ve mümkünse palet üzerinde saklayın. Döşemeye başlamadan önce birkaç kutuyu açıp karoları karıştırarak dizmek, doğal ton farklarının yüzeye dengeli dağılmasını sağlar.</p>
''', taslak=True)

    basit_sayfa("iade-ve-degisim/", "İade ve değişim", "İade ve değişim", "Artan ya da hatalı gelen ürünler için iade ve değişim koşulları.", "Kurumsal", '''
<h2 id="kosullar">Koşullar</h2>
<p>Açılmamış ve hasarsız kutular, teslimden itibaren [İADE SÜRESİ] gün içinde iade edilebilir. İade koşulları: [İADE KOŞULLARI].</p>
<p>Mesafeli satışlarda tüketicilerin yasal cayma hakkı saklıdır.</p>
<h2 id="hatali">Hatalı ya da hasarlı ürün</h2>
<p>Hasarlı teslim edilen ya da siparişinizle uyuşmayan ürünleri, teslimden sonra [BİLDİRİM SÜRESİ] içinde fotoğrafıyla birlikte [E-POSTA] adresine bildirin.</p>
<h2 id="uygulanan">Uygulanmış karolar</h2>
<p>Döşenmiş, kesilmiş ya da yapıştırıcıyla temas etmiş karolar iade alınamaz. Bu nedenle uygulamaya başlamadan önce ürünü, tonu ve parti bilgisini kontrol edin.</p>
''', taslak=True)

    basit_sayfa("kvkk/", "KVKK aydınlatma metni", "KVKK aydınlatma metni", "Kişisel verilerinizin hangi amaçla işlendiği ve haklarınız.", "Kurumsal", f'''
<h2 id="sorumlu">Veri sorumlusu</h2>
<p>Veri sorumlusu: [ŞİRKET UNVANI], [ADRES].</p>
<h2 id="veriler">İşlenen veriler ve amaç</h2>
<p>Teklif ya da iletişim talebinde bulunduğunuzda paylaştığınız ad soyad, telefon, e-posta ve mesaj içeriği, yalnızca talebinize yanıt vermek amacıyla işlenir. Hukuki sebep: [HUKUKİ SEBEP].</p>
<h2 id="tarayici">Tarayıcınızda kalan bilgiler</h2>
<p>Sepetiniz yalnızca tarayıcınızın yerel depolamasında (localStorage) tutulur ve bize gönderilmez. Bu site çerez kullanmaz. Yazı tipleri ve diğer tüm dosyalar bu sitenin kendi sunucusundan yüklenir; sayfalar üçüncü taraf hizmetlere bağlanmaz.</p>
<h2 id="aktarim">Aktarım</h2>
<p>[AKTARIM BİLGİSİ]</p>
<h2 id="haklar">Haklarınız</h2>
<p>6698 sayılı Kişisel Verilerin Korunması Kanunu'nun 11. maddesi uyarınca; verilerinizin işlenip işlenmediğini öğrenme, işlenmişse bilgi talep etme, düzeltilmesini ya da silinmesini isteme ve kanunda sayılan diğer haklara sahipsiniz. Başvurularınızı [E-POSTA] adresine iletebilirsiniz.</p>
''', taslak=True)


# ——— Sepet, arama, 404 ———
def sepet_ve_arama():
    katalog = {u["slug"]: {"ad": u["ad"], "url": f"urun/{u['slug']}/", "gorsel": gorsel(u["doku"], 320), "ozet": f"{u['malzeme']} · {u['yuzey']}",
                           "kutu": {x["ebat"]: kutu_m2(x["ebat"], x["kutu_adet"]) for x in u["ebatlar"]}} for u in URUNLER}
    eksik = bos(AYAR["whatsapp"]) or bos(AYAR["eposta"])

    def sepet_govde(kok):
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">Sepet</p>
  <h1 class="h-1">Teklif sepeti</h1>
  <p class="giris">Ürünleri ve kutu sayılarını kontrol edin, ardından teklifinizi tek mesajla isteyin.</p>
</div></section>
<div class="kap" style="padding-top:32px" data-sepet-sayfa data-whatsapp="{e(AYAR["whatsapp"])}" data-eposta="{e(AYAR["eposta"])}">
  <div data-sepet-dolu hidden>
    <div class="sepet-duzen">
      <ul class="sepet-liste" data-sepet-liste></ul>
      <aside class="ozet-kutu" aria-labelledby="ozet-baslik">
        <h2 id="ozet-baslik">Özet</h2>
        <div class="satir"><span>Ürün</span><span data-ozet="urun">0</span></div>
        <div class="satir"><span>Kutu</span><span data-ozet="kutu">0</span></div>
        <div class="satir"><span>Toplam alan</span><strong data-ozet="m2">0,00 m²</strong></div>
        <p class="soluk" style="margin:6px 0 0;font-size:14px">Fiyat, ürünler ve teslimat bölgesine göre teklifle verilir.</p>
        <a class="dugme" data-teklif="whatsapp" href="#" aria-disabled="true">WhatsApp ile teklif iste</a>
        <a class="dugme dugme-cizgi" data-teklif="eposta" href="#" aria-disabled="true">E-posta ile teklif iste</a>
        {'<p class="mono soluk" style="margin:0">İletişim bilgileri eklenince düğmeler etkinleşir.</p>' if eksik else ""}
        <p class="mono soluk" style="margin:0">Sepetiniz yalnızca bu tarayıcıda saklanır.</p>
      </aside>
    </div>
  </div>
  <div class="sonuc-yok" data-sepet-bos>
    <p class="h-3">Sepetiniz boş.</p>
    <p class="soluk" style="margin:0">Ürün sayfalarında kutu sayısını hesaplayıp sepete ekleyebilirsiniz.</p>
    <a class="dugme" href="{kok}koleksiyonlar/">Koleksiyonlara git</a>
  </div>
</div>
<script type="application/json" id="katalog">{json.dumps(katalog, ensure_ascii=False)}</script>'''

    sayfa("sepet/", "Teklif sepeti", "Seçtiğiniz karoları ve kutu sayılarını gözden geçirin, teklifinizi WhatsApp ya da e-posta ile isteyin.",
          sepet_govde, konum=[("Anasayfa", ""), ("Sepet", "sepet/")], noindex=True)

    def ara_govde(kok):
        return f'''
<section class="sayfa-bas"><div class="kap">
  <p class="mono">Ara</p>
  <h1 class="h-1">Ne arıyorsunuz?</h1>
  <form class="arama-form" role="search" data-arama action="{kok}ara/" style="margin-top:28px">
    <label class="gizli" for="arama-girdi">Sitede ara</label>
    <input id="arama-girdi" type="search" name="q" placeholder="Porselen, mozaik, derz, 60×120…" autocomplete="off">
    <button class="dugme" type="submit">Ara</button>
  </form>
  <p class="mono soluk" style="margin-top:16px" data-arama-bilgi aria-live="polite"></p>
</div></section>
<div class="kap"><ul class="arama-sonuc" data-arama-sonuc></ul><div style="height:96px"></div></div>'''

    sayfa("ara/", "Sitede ara", "Sırlı Seramik ürünlerinde, malzeme sayfalarında ve rehberlerde arayın: porselen, mozaik, derz, ebat…", ara_govde,
          konum=[("Anasayfa", ""), ("Ara", "ara/")], noindex=True)

    def bulunamadi(kok):
        return f'''
<section class="sayfa-bas" style="border-bottom:0"><div class="kap">
  <p class="mono">404</p>
  <h1 class="h-dev">Bu karo eksik.</h1>
  <p class="giris">Aradığınız sayfa taşınmış ya da hiç var olmamış olabilir.</p>
  <div class="kahraman-eylem" style="margin-top:32px"><a class="dugme" href="{kok}koleksiyonlar/">Koleksiyonlara git</a><a class="bag" href="{kok}ara/">Sitede ara</a></div>
</div></section>'''

    sayfa("404.html", "Sayfa bulunamadı", "Aradığınız sayfa taşınmış ya da hiç var olmamış olabilir. Koleksiyonlara dönün ya da sitede arayın.", bulunamadi, noindex=True)
    # 404 her derinlikte açılabilir; göreli yolları sitenin kök yoluna sabitle.
    p = CIKTI / "404.html"
    p.write_text(p.read_text(encoding="utf-8").replace('<meta charset="utf-8">', f'<meta charset="utf-8">\n<base href="{TEMEL}">', 1), encoding="utf-8")


# ——— SEO/GEO dosyaları ———
def seo_dosyalari():
    dizinli = [s for s in SAYFALAR if not s["noindex"]]
    oncelik = lambda y: "1.0" if y == "" else "0.8" if y.startswith(("urun/", "malzeme/", "koleksiyonlar")) else "0.7" if y.startswith(("rehber", "fayans")) else "0.5"
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for s in dizinli:
        xml.append(f"  <url><loc>{e(mutlak(s['yol']))}</loc><lastmod>{YAYIN}</lastmod><priority>{oncelik(s['yol'])}</priority></url>")
    xml.append("</urlset>")
    (CIKTI / "sitemap.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")

    (CIKTI / "robots.txt").write_text(f"""# {AYAR['ad']}
# Arama motorlarına ve yapay zekâ yanıt motorlarına açıktır.
User-agent: *
Allow: {TEMEL}
Disallow: {TEMEL}sepet/
Disallow: {TEMEL}ara/

User-agent: GPTBot
Allow: {TEMEL}

User-agent: OAI-SearchBot
Allow: {TEMEL}

User-agent: ChatGPT-User
Allow: {TEMEL}

User-agent: ClaudeBot
Allow: {TEMEL}

User-agent: Claude-SearchBot
Allow: {TEMEL}

User-agent: PerplexityBot
Allow: {TEMEL}

User-agent: Google-Extended
Allow: {TEMEL}

User-agent: Applebot-Extended
Allow: {TEMEL}

Sitemap: {mutlak('sitemap.xml')}
""", encoding="utf-8")

    satirlar = [f"# {AYAR['ad']}", "", f"> {AYAR['aciklama']}", "",
                "- Ürünler: duvar seramiği, mermer/terrazzo/beton ve taş görünümlü porselen karo, desenli karo, mozaik, pişmiş toprak.",
                "- Fiyatlar teklif ile verilir; teklif sepet sayfasından WhatsApp ya da e-posta ile istenir.",
                "- Her ürün sayfasında ebat, yüzey, kullanım alanı, kutu içeriği (m²) ve kutu hesaplayıcı bulunur.",
                f"- Son güncelleme: {YAYIN}", "", "## Ürünler", ""]
    for u in sirali_urunler():
        satirlar.append(f"- [{u['ad']}]({mutlak('urun/' + u['slug'] + '/')}): {kisa_bilgi(u)}")
    satirlar += ["", "## Malzemeler", ""]
    for k in I.KATEGORILER:
        satirlar.append(f"- [{k['ad']}]({mutlak('malzeme/' + k['slug'] + '/')}): {k['tanim']}")
    satirlar += ["", "## Rehberler", ""]
    for r in I.REHBERLER:
        satirlar.append(f"- [{r['kisa_baslik']}]({mutlak('rehber/' + r['slug'] + '/')}): {r['ozet']}")
    satirlar.append(f"- [Fayans hesaplama]({mutlak('fayans-hesaplama/')}): {I.HESAP['ozet']}")
    satirlar += ["", "## Kurumsal", "",
                 f"- [Hakkımızda]({mutlak('hakkimizda/')})", f"- [İletişim ve showroom]({mutlak('iletisim/')})",
                 f"- [Sık sorulan sorular]({mutlak('sss/')})", f"- [Teslimat]({mutlak('teslimat/')})", f"- [İade ve değişim]({mutlak('iade-ve-degisim/')})", ""]
    (CIKTI / "llms.txt").write_text("\n".join(satirlar), encoding="utf-8")

    dizin = [{"t": s["arama"]["t"], "b": s["baslik"], "a": s["aciklama"], "k": re.sub(r"\s+", " ", s["arama"].get("k", "")), "u": s["yol"]}
             for s in dizinli if s.get("arama")]
    (CIKTI / "arama.json").write_text(json.dumps(dizin, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    (CIKTI / "site.webmanifest").write_text(json.dumps({
        "name": AYAR["ad"], "short_name": AYAR["kisa_ad"], "lang": "tr", "start_url": "./", "display": "browser",
        "background_color": "#F4F4F1", "theme_color": "#F4F4F1",
        "icons": [{"src": "assets/logo-512.png", "sizes": "512x512", "type": "image/png"},
                  {"src": "assets/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}]}, ensure_ascii=False, indent=2), encoding="utf-8")
    (CIKTI / ".nojekyll").write_text("", encoding="utf-8")


# ——— Görseller ———
LOGO_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#F4F4F1"/><rect x="12" y="12" width="19" height="19" fill="#121417"/><rect x="33" y="12" width="19" height="19" fill="#2140B0"/><rect x="12" y="33" width="19" height="19" fill="#121417"/><rect x="33" y="33" width="19" height="19" fill="#121417"/></svg>'''


def magick(*args):
    subprocess.run(["magick", *map(str, args)], check=True, capture_output=True)


# Paylaşım görsellerinde General Sans: ImageMagick WOFF2 okumadığı için TrueType sürümü gerekir.
# Bu dosyalar herkese açık repoya konmaz (.gitignore); yoksa Arial kullanılır.
OG_FONT = SITE / ".og-fontlari"


def og_font(agirlik):
    yol = OG_FONT / f"general-sans-{agirlik}.ttf"
    return str(yol) if yol.exists() else ("Arial-Bold" if agirlik == 500 else "Arial")


def gorselleri_uret(zorla=False):
    hedef = CIKTI / "assets"
    (hedef / "doku").mkdir(parents=True, exist_ok=True)
    (hedef / "og").mkdir(parents=True, exist_ok=True)
    (CIKTI / "favicon.svg").write_text(LOGO_SVG, encoding="utf-8")
    if not shutil.which("magick"):
        print("Uyarı: ImageMagick bulunamadı, görseller üretilmedi.", file=sys.stderr)
        return
    for jpg in sorted(DOKULAR.glob("*.jpg")):
        for b in (320, 640):
            cikti = hedef / "doku" / f"{jpg.stem}-{b}.webp"
            if zorla or not cikti.exists():
                magick(jpg, "-resize", f"{b}x{b}", "-quality", "80", cikti)
    for ad, boyut in (("apple-touch-icon.png", 180), ("logo-512.png", 512)):
        cikti = hedef / ad
        if zorla or not cikti.exists():
            magick("-background", "none", "-density", "600", CIKTI / "favicon.svg", "-resize", f"{boyut}x{boyut}", cikti)

    def og(cikti, dokular, baslik, alt):
        if cikti.exists() and not zorla:
            return
        argv = ["-size", "1200x630", "xc:#F4F4F1", "(", "-size", "630x630", "xc:#D6D5CF", ")", "-geometry", "+570+0", "-composite"]
        for i, d in enumerate(dokular[:4]):
            x, y = 576 + (i % 2) * 312, 6 + (i // 2) * 312
            argv += ["(", DOKULAR / f"{d}.jpg", "-resize", "306x306^", "-gravity", "center", "-extent", "306x306", ")", "-gravity", "northwest", "-geometry", f"+{x}+{y}", "-composite"]
        argv += ["-fill", "#121417", "-draw", "rectangle 64,64 85,85", "-draw", "rectangle 64,88 85,109", "-draw", "rectangle 88,88 109,109",
                 "-fill", "#2140B0", "-draw", "rectangle 88,64 109,85",
                 "-fill", "#121417", "-font", og_font(500), "-pointsize", "36", "-annotate", "+124+100", AYAR["kisa_ad"],
                 "(", "-size", "470x260", "-background", "none", "-fill", "#121417", "-font", og_font(500), "-kerning", "-1.5", "-pointsize", "62" if len(baslik) < 16 else "54",
                 "-gravity", "southwest", f"caption:{baslik}", ")", "-gravity", "northwest", "-geometry", "+64+170", "-composite",
                 "(", "-size", "480x80", "-background", "none", "-fill", "#5A5F66", "-font", og_font(400), "-pointsize", "26",
                 f"caption:{alt}", ")", "-gravity", "northwest", "-geometry", "+64+448", "-composite",
                 "-fill", "#2140B0", "-draw", "rectangle 64,520 164,526", "-strip", "-quality", "84", "-sampling-factor", "4:2:0", cikti]
        magick(*argv)

    og(hedef / "og" / "sirli.jpg", ["kobalt-sir", "damar-beyaz", "pergel", "micir"], "Sırrı yüzeyinde.", "Seramik · Porselen · Mozaik")
    for u in URUNLER:
        og(hedef / "og" / f"{u['slug']}.jpg", [u["doku"]] * 4, u["ad"], f"{u['varsayilan']} cm · {tur(u)}")
    for k in I.KATEGORILER:
        og(hedef / "og" / f"malzeme-{k['slug']}.jpg", [k["doku"]] * 4, k["ad"], f"{sum(1 for u in URUNLER if u['kategori'] == k['slug'])} ürün · Sırlı Seramik")
    for r in I.REHBERLER:
        og(hedef / "og" / f"rehber-{r['slug']}.jpg", [URUN[s]["doku"] for s in r["ilgili"]], r["kisa_baslik"], "Rehber · Sırlı Seramik")
    og(hedef / "og" / "fayans-hesaplama.jpg", ["kobalt-sir", "damar-beyaz", "pergel", "mozaik"], "Kaç kutu lazım?", "Fayans hesaplama aracı")
    og(hedef / "og" / "ilham.jpg", ["zumrut-sir", "micir", "traverten", "antrasit"], "Birlikte iyi duranlar.", "İlham · Uygulama fikirleri")


def main():
    global AYAR, TEMEL
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--url", help="Sitenin yayın adresi (site.json'daki site_url yerine)")
    p.add_argument("--gorseller", action="store_true", help="Görselleri yeniden üret")
    a = p.parse_args()
    if a.url:
        AYAR["site_url"] = a.url if a.url.endswith("/") else a.url + "/"
        TEMEL = urlparse(AYAR["site_url"]).path or "/"

    # Görseller dışında eski çıktıyı temizle
    if CIKTI.exists():
        for yol in CIKTI.iterdir():
            if yol.name == "assets":
                continue
            shutil.rmtree(yol) if yol.is_dir() else yol.unlink()
    CIKTI.mkdir(exist_ok=True)
    gorselleri_uret(a.gorseller)
    shutil.copy(SITE / "static" / "css" / "sirli.css", CIKTI / "assets" / "sirli.css")
    shutil.copy(SITE / "static" / "js" / "sirli.js", CIKTI / "assets" / "sirli.js")
    if (CIKTI / "assets" / "fonts").exists():
        shutil.rmtree(CIKTI / "assets" / "fonts")
    shutil.copytree(SITE / "static" / "fonts", CIKTI / "assets" / "fonts")

    anasayfa()
    koleksiyonlar()
    malzeme_sayfalari()
    urun_sayfalari()
    rehber_sayfalari()
    hesaplama()
    ilham()
    kurumsal()
    sepet_ve_arama()
    seo_dosyalari()
    print(f"{len(SAYFALAR)} sayfa üretildi → {CIKTI.relative_to(KOK_DIZIN)}/  ({AYAR['site_url']})")


if __name__ == "__main__":
    main()
