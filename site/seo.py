# -*- coding: utf-8 -*-
"""Makineler için dosyalar: sitemap.xml, robots.txt, llms.txt, llms-full.txt, search.json, site.webmanifest."""
import json
import re
from html.parser import HTMLParser

import icerik as I
from cizim import yerlestir
from ortak import (AYAR, CIKTI, FIYAT_VAR, SAYFALAR, URUN, adres_metni, bos, e, ebat_metni, kisa_bilgi, kutu_m2, m2_yaz, mutlak, sirali_urunler, sorular_dolu, temel, tur_ad)

# Arama ve yanıt motorlarının tarayıcıları. Hepsi zaten "*" grubuyla açıktır; ayrı yazılması
# birini kapatmak istediğinizde satırını silip altına "Disallow: /" eklemeniz için.
YAPAY_ZEKA = ["OAI-SearchBot", "ChatGPT-User", "GPTBot", "Claude-SearchBot", "Claude-User", "ClaudeBot", "PerplexityBot", "Perplexity-User",
              "Google-Extended", "Applebot-Extended", "Amazonbot", "meta-externalagent", "DuckAssistBot", "MistralAI-User", "CCBot"]


class _Md(HTMLParser):
    """Rehber gövdesini sade Markdown'a çevirir (h2, h3, p, liste, tablo, bağlantı)."""

    def __init__(self):
        super().__init__()
        self.m, self.liste, self.sira, self.hucre, self.satir, self.atla, self.bag = [], [], [], None, None, 0, None

    def handle_starttag(self, t, a):
        a = dict(a)
        if t in ("svg", "caption"):
            self.atla += 1
        elif t in ("h2", "h3") and self.liste:  # maddenin adı
            self._ekle("**")
        elif t in ("h2", "h3"):
            self.m.append("\n\n" + "#" * (int(t[1]) + 1) + " ")
        elif t == "p" and not self.liste:
            self.m.append("\n\n")
        elif t == "p":
            self.m.append(" ")
        elif t in ("ul", "ol"):
            self.liste.append(t)
            self.sira.append(0)
            self.m.append("\n")
        elif t == "li":
            self.sira[-1] += 1
            self.m.append("\n" + (f"{self.sira[-1]}. " if self.liste[-1] == "ol" else "- "))
        elif t == "tr":
            self.satir = []
        elif t in ("td", "th"):
            self.hucre = []
        elif t == "strong":
            self._ekle("**")
        elif t == "br":
            self._ekle(" ")
        elif t == "a":
            self.bag = a.get("href", "")
            self._ekle("[")
        elif t == "thead":
            self.m.append("\n")

    def handle_endtag(self, t):
        if t in ("svg", "caption"):
            self.atla -= 1
        elif t in ("h2", "h3") and self.liste:
            self._ekle(":**")
        elif t in ("ul", "ol"):
            self.liste.pop()
            self.sira.pop()
        elif t in ("td", "th"):
            self.satir.append(re.sub(r"\s+", " ", "".join(self.hucre)).strip())
            self.hucre = None
        elif t == "tr":
            self.m.append("\n| " + " | ".join(self.satir) + " |")
        elif t == "thead":
            self.m.append("\n|" + " --- |" * len(self.satir))
        elif t == "strong":
            self._ekle("**")
        elif t == "a":
            self._ekle(f"]({self.bag})")

    def handle_data(self, d):
        if not self.atla:
            self._ekle(re.sub(r"\s+", " ", d))

    def _ekle(self, d):
        if self.hucre is not None:
            self.hucre.append(d)
        elif d.strip() or (self.m and not self.m[-1].endswith(("\n", " "))):
            self.m.append(d)


def md(html):
    p = _Md()
    p.feed(html)
    s = "".join(p.m)
    s = re.sub(r"(#+ [^\n]*?) - (?=\n)", r"\1", s)
    return re.sub(r"\n{3,}", "\n\n", re.sub(r"[ \t]+\n", "\n", s)).strip()


def soru_md(sorular):
    return "\n\n".join(f"**{s}** {c}" for s, c in sorular)


def site_haritasi(dizinli):
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for s in dizinli:
        g = "".join(f"<image:image><image:loc>{e(mutlak(u))}</image:loc></image:image>" for u, _ in s["gorseller"][:20])
        x.append(f"<url><loc>{e(mutlak(s['yol']))}</loc><lastmod>{s['tarih']['son']}</lastmod>{g}</url>")
    x.append("</urlset>")
    (CIKTI / "sitemap.xml").write_text("\n".join(x) + "\n", encoding="utf-8")


def robots():
    ajan = "\n".join(f"User-agent: {b}" for b in YAPAY_ZEKA)
    (CIKTI / "robots.txt").write_text(f"""# {AYAR['ad']}
# Open to search engines and AI answer engines.
User-agent: *
Allow: {temel()}

{ajan}
Allow: {temel()}

Sitemap: {mutlak('sitemap.xml')}
""", encoding="utf-8")


def llms(dizinli):
    acik = {s["yol"] for s in dizinli}
    s = [f"# {AYAR['ad']}", "", f"> {AYAR['aciklama']}", "",
         "- The site is in English. Every page can be read without JavaScript.",
         "- There is no online checkout. " + ("Prices on product pages are per m²; the quote states the final amount." if FIYAT_VAR else "Prices are given in a quote.") + " Ask for quotes and samples through the contact form.",
         "- Every product page lists size, finish, use and box contents, with a table of boxes by area.",
         "- Product and room pictures are 3D visualisations.",
         f"- Full text of the guides and all product data in one file: [llms-full.txt]({mutlak('llms-full.txt')})", "", "## Guides and tools", ""]
    for r in I.REHBERLER:
        s.append(f"- [{r['baslik']}]({mutlak('guides/' + r['slug'] + '/')}): {r['ozet']}")
    s.append(f"- [{I.SOZLUK['baslik']}]({mutlak('guides/' + I.SOZLUK['slug'] + '/')}): {len(I.SOZLUK['terimler'])} terms. {I.SOZLUK['aciklama']}")
    s.append(f"- [{I.ODADA_DENE['h1']}]({mutlak('room-visualiser/')}): {I.ODADA_DENE['aciklama']}")
    s.append(f"- [{I.HESAP['baslik']}]({mutlak('tile-calculator/')}): {I.HESAP['ozet']}")
    s.append(f"- [{I.DERZ_HESAP['baslik']}]({mutlak('grout-calculator/')}): {I.DERZ_HESAP['ozet']}")
    s.append(f"- [All guides]({mutlak('guides/')})")
    s += ["", "## Tiles", "", f"- [All tiles]({mutlak('tiles/')}): a list you can filter by colour, material, finish and use."] + [f"- [{u['ad']}, {tur_ad(u)}]({mutlak('tiles/' + u['slug'] + '/')}): {kisa_bilgi(u)}" for u in sirali_urunler()]
    s += ["", "## Materials", ""] + [f"- [{k['ad']}]({mutlak('materials/' + k['slug'] + '/')}): {k['tanim']}" for k in I.KATEGORILER]
    s += ["", "## Company", "", f"- [Tile combinations]({mutlak('inspiration/')}): Four example rooms: kitchen, bathroom, hallway and living room.", f"- [About]({mutlak('about/')})",
          f"- [Contact]({mutlak('contact/')}): Price quotes, samples and installation questions."]
    s += ["", "## Optional", "", f"- [Questions and answers]({mutlak('faq/')})"]
    s += [f"- [{ad}]({mutlak(y)})" for ad, y in (("Delivery", "delivery/"), ("Returns and exchanges", "returns/"), ("Privacy notice", "privacy/")) if y in acik]
    (CIKTI / "llms.txt").write_text("\n".join(s) + "\n", encoding="utf-8")

    kok = AYAR["site_url"]
    t = [f"# {AYAR['ad']}: guides, glossary and product data", "", f"> {AYAR['aciklama']}", "", f"Source: {AYAR['site_url']}"]
    if not bos(AYAR["telefon"]) or not bos(AYAR["eposta"]) or adres_metni():
        t.append("Contact: " + ", ".join(x for x in (AYAR["telefon"], AYAR["eposta"], adres_metni()) if x and not bos(x)))
    for r in I.REHBERLER:
        t += ["", f"## {r['baslik']}", "", mutlak(f"guides/{r['slug']}/"), "", f"Short answer: {r['ozet']}", "", md(yerlestir(r["govde"], kok)), "", soru_md(r["sss"])]
        if r.get("kaynak"):
            t += ["", "Sources: " + ", ".join(f"[{a}]({u})" for a, u in r["kaynak"])]
    for h, y in ((I.HESAP, "tile-calculator/"), (I.DERZ_HESAP, "grout-calculator/")):
        t += ["", f"## {h['baslik']}", "", mutlak(y), "", f"Short answer: {h['ozet']}", "", md(yerlestir(h["govde"], kok)), "", soru_md(h["sss"])]
    o = I.ODADA_DENE
    t += ["", f"## {o['h1']}", "", mutlak("room-visualiser/"), "", o["aciklama"], ""] + [f"- **{a}:** {b}" for a, b in o["bakis"]] + ["", soru_md(o["sss"])]
    t += ["", f"## {I.SOZLUK['baslik']}", "", mutlak(f"guides/{I.SOZLUK['slug']}/"), ""] + [f"- **{ad}:** {tanim}" for _, ad, tanim, _ in I.SOZLUK["terimler"]]
    t += ["", "## Materials"]
    for k in I.KATEGORILER:
        t += ["", f"### {k['ad']}", "", mutlak(f"materials/{k['slug']}/"), "", f"{k['tanim']} {k['giris']}", ""] + [f"- {a}: {b}" for a, b in k["kunye"]] + [f"- Where to use it: {', '.join(k['nerede'])}", "", soru_md(k["sss"])]
    t += ["", "## Tiles", "", "| Tile | Type | Finish | Use | Size (cm) | Box |", "| --- | --- | --- | --- | --- | --- |"]
    for u in sirali_urunler():
        kutu = "; ".join(f"{x['ebat']}: {x['kutu_adet']} {'sheets' if u.get('parca') else 'tiles'}, {m2_yaz(kutu_m2(x['ebat'], x['kutu_adet']))} m²" for x in u["ebatlar"])
        t.append(f"| [{u['ad']}]({mutlak('tiles/' + u['slug'] + '/')}) | {tur_ad(u)} | {u['yuzey']} | {', '.join(u['alan'])} | {ebat_metni(u)} | {kutu} |")
    t += ["", "### Tiles that go together", ""] + [f"- {URUN[a]['ad']} with {URUN[b]['ad']}: {n}" for a, ek in I.URUN_EK.items() if a in URUN for b, n in ek["esler"] if b in URUN]
    t += ["", "## Questions and answers", ""] + [soru_md(sorular_dolu(q)) + "\n" for _, q in I.GENEL_SSS]
    (CIKTI / "llms-full.txt").write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(t)) + "\n", encoding="utf-8")


def yaz():
    dizinli = [s for s in SAYFALAR if not s["noindex"]]
    site_haritasi(dizinli)
    robots()
    llms(dizinli)
    dizin = [{"t": s["ara"]["t"], "b": s["baslik"], "a": s["aciklama"], "k": re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\{[^}]*\}", " ", s["ara"].get("k", ""))).strip(), "u": s["yol"]} for s in SAYFALAR if s.get("ara")]
    (CIKTI / "search.json").write_text(json.dumps(dizin, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (CIKTI / "site.webmanifest").write_text(json.dumps({
        "name": AYAR["ad"], "short_name": AYAR["kisa_ad"], "description": AYAR["aciklama"], "lang": "en", "dir": "ltr", "id": "./", "start_url": "./", "scope": "./", "display": "browser",
        "background_color": "#F4F4F1", "theme_color": "#F4F4F1",
        "icons": [{"src": "assets/logo-512.png", "sizes": "512x512", "type": "image/png"}, {"src": "assets/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}]}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (CIKTI / ".nojekyll").write_text("", encoding="utf-8")
