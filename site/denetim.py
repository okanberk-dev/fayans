#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""docs/ klasörünü yayından önce denetler: python3 site/denetim.py

build.py her üretimin sonunda çalıştırır; hata varsa çıkış kodu 1 olur. Dış bağımlılığı yoktur, ağa çıkmaz.
Baktıkları: dil, başlık ve açıklamalar, başlık sırası, canonical ve robots, iç bağlantılar ve çapalar, görseller,
paylaşım etiketleri, JSON-LD, site haritası, llms.txt, unutulmuş yer tutucular.
"""
import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urljoin, urlparse

DOCS = Path(__file__).resolve().parent.parent / "docs"
GEREKLI = {  # Google'ın ilgili sonuç türü için beklediği alanlar ve bizim her zaman yazdıklarımız
    "Organization": ("name", "url", "logo"), "WebSite": ("name", "url"), "BreadcrumbList": ("itemListElement",), "FAQPage": ("mainEntity",),
    "Product": ("name", "image", "description", "brand", "sku"), "Article": ("headline", "image", "datePublished", "dateModified", "author"),
    "ImageObject": ("contentUrl",), "ItemList": ("itemListElement", "numberOfItems"), "DefinedTermSet": ("hasDefinedTerm",), "WebApplication": ("name", "applicationCategory"),
}
DOGRULAMA_DOSYASI = re.compile(r"(google\w+|yandex_\w+)\.html|BingSiteAuth\.xml")  # arama motorlarının sahiplik dosyaları; sayfa değildir
YER_TUTUCU = re.compile(r"\[[A-ZÇĞİÖŞÜ][^\]]{2,}\](?!\()|\{(?!search_term_string)[A-Za-zçğıöşü_:]+\}|\b(?:undefined|NaN|None|Lorem ipsum)\b")
TURKCE = re.compile(r"\w*[çğıöşüÇĞİÖŞÜ]\w*")  # site İngilizcedir; Türkçe harf çevrilmemiş metin demektir
OZEL_AD = set(TURKCE.findall((Path(__file__).resolve().parent / "veri" / "site.json").read_text(encoding="utf-8")))  # adres ve şirket adı Türkçe kalır


SATIR_ICI = {"a", "span", "strong", "em", "b", "i", "small", "sup", "sub"}  # metni bölmeyen etiketler


class Sayfa(HTMLParser):
    def __init__(self, dosya):
        super().__init__()
        self.dosya, self.meta, self.link, self.basliklar, self.idler, self.baglar, self.gorseller, self.ld = dosya, defaultdict(list), defaultdict(list), [], [], [], [], []
        self.title, self.lang, self.taban, self.metin, self.main_baglar = [], None, None, [], set()
        self._yigin, self._betik, self._baslik = [], None, None
        self.ham = dosya.read_text(encoding="utf-8")
        self.feed(self.ham)

    def handle_starttag(self, t, a):
        a = dict(a)
        if t not in SATIR_ICI:
            self.metin.append(" ")
        if a.get("id"):
            self.idler.append(a["id"])
        if t in ("main", "title"):
            self._yigin.append(t)
        if t == "html":
            self.lang = a.get("lang")
        elif t == "base":
            self.taban = a.get("href")
        elif t == "meta":
            self.meta[a.get("name") or a.get("property") or ("charset" if "charset" in a else "")].append(a.get("content") or a.get("charset") or "")
        elif t == "link":
            self.link[a.get("rel", "")].append(a.get("href", ""))
        elif re.fullmatch("h[1-6]", t):
            self._baslik = [int(t[1]), ""]
        elif t in ("script", "style"):
            self._betik = [a.get("type", ""), ""]
            if a.get("src"):
                self.baglar.append(a["src"])
        elif t == "img":
            self.gorseller.append(a)
        elif t == "a" and a.get("href"):
            self.baglar.append(a["href"])
            if "main" in self._yigin:
                self.main_baglar.add(a["href"])
        for aday in (a.get("srcset") or "").split(","):
            if aday.strip():
                self.baglar.append(aday.split()[0])
        if t == "img" and a.get("src"):
            self.baglar.append(a["src"])

    def handle_endtag(self, t):
        if t not in SATIR_ICI:
            self.metin.append(" ")
        if t in ("main", "title") and t in self._yigin:
            self._yigin.remove(t)
        elif re.fullmatch("h[1-6]", t) and self._baslik:
            self.basliklar.append((self._baslik[0], " ".join(self._baslik[1].split())))
            self._baslik = None
        elif t in ("script", "style") and self._betik:
            if self._betik[0] == "application/ld+json":
                self.ld.append(self._betik[1])
            self._betik = None

    def handle_data(self, d):
        if self._betik:
            self._betik[1] += d
            return
        if "title" in self._yigin:
            self.title.append(d)
            return
        if self._baslik:
            self._baslik[1] += d
        self.metin.append(d)


def duz(s):
    return " ".join(s.replace("\u00a0", " ").translate(str.maketrans("’“”", "'\"\"")).split())


def jpeg_boyut(yol):
    v = yol.read_bytes()
    i = 2
    while i < len(v) - 9:
        if v[i] == 0xFF and v[i + 1] in (0xC0, 0xC1, 0xC2):
            boy, en = struct.unpack(">HH", v[i + 5:i + 9])
            return en, boy
        i += 2 + struct.unpack(">H", v[i + 2:i + 4])[0]


def dugumler(x):
    """JSON-LD içindeki bütün sözlükler."""
    if isinstance(x, dict):
        yield x
        for v in x.values():
            yield from dugumler(v)
    elif isinstance(x, list):
        for v in x:
            yield from dugumler(v)


def denetle(docs=DOCS):
    hata, uyari = [], []
    sayfalar = {f.relative_to(docs).as_posix(): Sayfa(f) for f in sorted(docs.rglob("*.html")) if not DOGRULAMA_DOSYASI.fullmatch(f.name)}
    if "index.html" not in sayfalar:
        return ["docs/index.html yok"], [], 0
    kok = sayfalar["index.html"].link["canonical"][0]
    temel = urlparse(kok).path
    adres = {ad: urljoin(kok, "" if ad == "index.html" else re.sub(r"index\.html$", "", ad)) for ad in sayfalar}
    ters = {v: k for k, v in adres.items()}
    basliklar, aciklamalar, tum_id, gonderme, gelen = defaultdict(list), defaultdict(list), set(), [], Counter()

    def coz(sayfa_ad, h):
        """Site içi bağlantıyı (docs yolu, çapa) yapar; dış bağlantıda None."""
        tam = urljoin(urljoin(adres[sayfa_ad], sayfalar[sayfa_ad].taban or ""), h) if sayfa_ad else h
        if not tam.startswith(kok):
            return None
        p = urlparse(tam)
        return unquote(p.path[len(temel):]), unquote(p.fragment)

    def var_mi(yol):
        d = docs / yol
        return (d / "index.html").is_file() if yol == "" or yol.endswith("/") else d.is_file()

    for ad, s in sayfalar.items():
        h = lambda m, ad=ad: hata.append(f"{ad}: {m}")  # noqa: E731
        w = lambda m, ad=ad: uyari.append(f"{ad}: {m}")  # noqa: E731
        ozel = ad == "404.html"
        title, acik, robots = duz("".join(s.title)), duz((s.meta["description"] or [""])[0]), (s.meta["robots"] or [""])[0]
        kapali = "noindex" in robots

        if s.lang != "en":
            h("<html lang=\"en\"> yok")
        if not s.meta["viewport"] or not s.meta["charset"]:
            h("viewport ya da charset yok")
        if not 10 <= len(title) <= 62:
            h(f"başlık {len(title)} karakter: {title}")
        if not 70 <= len(acik) <= 160 and not ozel:
            h(f"açıklama {len(acik)} karakter: {acik}")
        basliklar[title].append(ad)
        aciklamalar[acik].append(ad)

        seviyeler = [x for x, _ in s.basliklar]
        if seviyeler.count(1) != 1:
            h(f"{seviyeler.count(1)} tane h1 var")
        for (a, _), (b, metin) in zip(s.basliklar, s.basliklar[1:]):
            if b > a + 1:
                h(f"başlık sırası h{a} → h{b} atlıyor: {metin}")
        for metin in (m for _, m in s.basliklar if not m):
            h("boş başlık")

        can = s.link["canonical"]
        if kapali and can:
            h("noindex sayfada canonical var")
        elif not kapali and can != [adres[ad]]:
            h(f"canonical {can}, beklenen {adres[ad]}")
        if not robots:
            h("robots etiketi yok")

        for i, n in Counter(s.idler).items():
            if n > 1:
                h(f"id iki kez kullanılmış: {i}")
        for g in s.gorseller:
            if "alt" not in g:
                h(f"alt yok: {g.get('src')}")
            if not (g.get("width") and g.get("height")):
                h(f"genişlik ya da yükseklik yok: {g.get('src')}")

        for b in s.baglar:
            if re.match(r"(mailto|tel|https?://wa\.me)", b):
                continue
            c = coz(ad, b)
            if c is None:
                if b.startswith("http:"):
                    h(f"güvensiz bağlantı: {b}")
                continue
            yol, capa = c
            if not var_mi(yol):
                h(f"kırık bağlantı: {b}")
                continue
            hedef = "index.html" if yol == "" else yol + "index.html" if yol.endswith("/") else yol
            if "=" in capa:  # odaya yüklenecek karolar: room-visualiser/#wall=…&floor=…
                for yer, karo in parse_qsl(capa):
                    if yer in ("wall", "floor") and not var_mi(f"tiles/{karo}/"):
                        h(f"odada olmayan karo: {b}")
            elif capa and hedef in sayfalar and capa not in sayfalar[hedef].idler:
                h(f"olmayan çapa: {b}")
            if b in s.main_baglar and hedef != ad:
                gelen[hedef] += 1

        if not ozel:
            for e in ("og:title", "og:description", "og:url", "og:image", "og:image:alt", "og:type"):
                if not (s.meta[e] or [""])[0]:
                    h(f"{e} yok")
            og = coz(None, (s.meta["og:image"] or [""])[0])
            if not og or not var_mi(og[0]):
                h("og:image dosyası yok")
            elif jpeg_boyut(docs / og[0]) != (1200, 630):
                h(f"og:image 1200×630 değil: {og[0]}")

        metin = duz("".join(s.metin))
        for m in set(YER_TUTUCU.findall(metin + " " + title + " " + acik)):
            h(f"yer tutucu kalmış: {m}")
        for m in set(TURKCE.findall(" ".join([metin, title, acik, *(g.get("alt") or "" for g in s.gorseller)]))) - OZEL_AD:
            h(f"çevrilmemiş söz: {m}")
        if len(s.ham) > 160_000:
            w(f"HTML {len(s.ham) // 1024} KB")

        # Yapılandırılmış veri
        if ozel:
            continue
        if len(s.ld) != 1:
            h(f"{len(s.ld)} JSON-LD bloğu var")
            continue
        try:
            graf = json.loads(s.ld[0])
        except ValueError as x:
            h(f"JSON-LD okunamadı: {x}")
            continue
        if YER_TUTUCU.search(s.ld[0]):
            h(f"JSON-LD'de yer tutucu: {YER_TUTUCU.search(s.ld[0])[0]}")
        ana = next((d["contentUrl"] for d in graf["@graph"] if d.get("@id") == adres[ad] + "#image"), None)
        if ana and coz(None, ana)[0] not in s.ham[s.ham.index("</head>"):]:
            h(f"sayfanın ana görseli sayfada yok: {ana}")
        for d in dugumler(graf):
            if set(d) == {"@id"}:
                gonderme.append((ad, d["@id"]))
                continue
            if "@id" in d:
                tum_id.add(d["@id"])
            for alan in GEREKLI.get(d.get("@type"), ()):
                if not d.get(alan) and not (d["@type"] == "Product" and d.get("@id", "").split("#")[0] != adres[ad]):
                    h(f"{d['@type']}.{alan} boş")
            for alan in ("url", "contentUrl", "logo", "image", "item"):
                for v in d[alan] if isinstance(d.get(alan), list) else [d.get(alan)]:
                    if isinstance(v, str):
                        c = coz(None, v)
                        if c and not var_mi(c[0]):
                            h(f"JSON-LD {alan} bulunamadı: {v}")
            if d.get("@id") == adres[ad] + "#product" and ana not in d["image"]:
                h(f"sayfanın ana görseli başka bir ürüne ait: {ana}")
            if d.get("@type") == "Question":
                if duz(d["name"]) not in metin or duz(d["acceptedAnswer"]["text"]) not in metin:
                    h(f"sayfada görünmeyen soru: {d['name']}")
            if d.get("@type") in ("BreadcrumbList", "ItemList") and [x["position"] for x in d["itemListElement"]] != list(range(1, len(d["itemListElement"]) + 1)):
                h(f"{d['@type']} sırası bozuk")

    for kume, tur in ((basliklar, "başlık"), (aciklamalar, "açıklama")):
        for k, v in kume.items():
            if len(v) > 1:
                hata.append(f"aynı {tur}: {', '.join(v)}")
    hata += [f"{ad}: JSON-LD @id tanımsız: {i}" for ad, i in gonderme if i not in tum_id]

    # Site haritası dizine açık sayfalarla birebir aynı olmalı
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "i": "http://www.google.com/schemas/sitemap-image/1.1"}
    agac = ET.parse(docs / "sitemap.xml")
    harita = [x.text for x in agac.findall("s:url/s:loc", ns)]
    acik_sayfa = {adres[ad] for ad, s in sayfalar.items() if "noindex" not in (s.meta["robots"] or ["noindex"])[0]}
    hata += [f"site haritasında yok: {u}" for u in sorted(acik_sayfa - set(harita))] + [f"site haritasında fazla: {u}" for u in sorted(set(harita) - acik_sayfa)]
    hata += [f"site haritasındaki görsel yok: {x.text}" for x in agac.findall(".//i:loc", ns) if not var_mi(coz(None, x.text)[0])]
    hata += [f"lastmod hatalı: {x.text}" for x in agac.findall("s:url/s:lastmod", ns) if not re.fullmatch(r"\d{4}-\d\d-\d\d", x.text)]
    if f"Sitemap: {kok}sitemap.xml" not in (docs / "robots.txt").read_text(encoding="utf-8"):
        hata.append("robots.txt site haritasını göstermiyor")
    uyari += [f"{ters[u]}: içerikten bağlantı almıyor" for u in sorted(acik_sayfa) if not gelen[ters[u]] and ters[u] != "index.html"]

    for ad in ("llms.txt", "llms-full.txt"):
        t = (docs / ad).read_text(encoding="utf-8")
        for u in set(re.findall(r"\]\((https?://[^)\s]+)\)", t)):
            c = coz(None, u)
            if c and (not var_mi(c[0]) or (c[1] and c[1] not in sayfalar[(c[0] or "") + "index.html"].idler)):
                hata.append(f"{ad}: kırık bağlantı {u}")
        if YER_TUTUCU.search(t):
            hata.append(f"{ad}: yer tutucu {YER_TUTUCU.search(t)[0]}")
    dizin = (docs / "llms.txt").read_text(encoding="utf-8")
    uyari += [f"llms.txt içinde yok: {u}" for u in sorted(acik_sayfa) if f"({u})" not in dizin and ters[u] != "index.html"]
    for d in json.loads((docs / "search.json").read_text(encoding="utf-8")):
        if not var_mi(d["u"].split("#")[0]):
            hata.append(f"search.json: kırık bağlantı {d['u']}")
    return hata, uyari, len(sayfalar)


def yazdir():
    hata, uyari, n = denetle()
    for x in hata:
        print("  HATA ", x)
    for x in uyari:
        print("  uyarı", x)
    print(f"Denetim: {n} sayfa, {len(hata)} hata, {len(uyari)} uyarı.")
    return not hata


if __name__ == "__main__":
    sys.exit(0 if yazdir() else 1)
