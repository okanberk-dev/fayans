#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tayland Tiles statik site üreticisi.

Kullanım:
    python3 site/build.py                            # docs/ klasörüne üretir, sonra denetler (denetim.py)
    python3 site/build.py --url https://www.ornek.com/
    python3 site/build.py --gorseller                # AVIF/WebP türevlerinin tamamını yeniden üretir

Siteyi üretmek için yalnızca Python 3.9+ gerekir. gorseller/ ya da dokular/ altındaki bir görsel
değiştiğinde türevleri üretmek için Pillow da gerekir (pip install pillow).
"""
import argparse
import hashlib
import json
import re
import shutil
import sys

sys.dont_write_bytecode = True

import denetim  # noqa: E402
import gorseller  # noqa: E402
import icerik  # noqa: E402
import ortak  # noqa: E402
import paylasim  # noqa: E402
import sayfalar  # noqa: E402
import seo  # noqa: E402
from ortak import AYAR, CIKTI, EKSIK, KOK_DIZIN, SAYFALAR, SITE, bos  # noqa: E402

LOGO_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#F4F4F1"/>'
            f'<path fill="#121417" d="{ortak.logo_yol(0, 8, 8, 1.2)}"/><path fill="#2140B0" d="{ortak.logo_yol(1, 8, 8, 1.2)}"/></svg>\n')


def kucult(metin):
    """CSS ve JS'ten yorum satırlarını, boş satırları ve girintiyi atar; kodun kendisine dokunmaz."""
    metin = re.sub(r"^[ \t]*/\*.*?\*/[ \t]*\n?", "", metin, flags=re.S | re.M)
    return "".join(s.strip() + "\n" for s in metin.splitlines() if s.strip() and not s.strip().startswith("//"))


SABIT = {"favicon.svg", "sitemap.xml", "robots.txt", "llms.txt", "llms-full.txt", "search.json", "site.webmanifest", ".nojekyll", "CNAME",
         "assets/site.css", "assets/site.js", "assets/surface.js", "assets/room.js", "assets/logo-512.png", "assets/apple-touch-icon.png"}


def artiklar():
    """docs/ içinde bu üretimin yazmadığı dosyalar: adı değişen ya da kaldırılan sayfa ve görsellerden kalanlar."""
    bilinen = SABIT | {s["yol"] if s["yol"].endswith(".html") else s["yol"] + "index.html" for s in SAYFALAR}
    bilinen |= {f"assets/{x}" for x in gorseller.dosyalar(ortak.GORSEL)} | {f"assets/og/{g['ad']}.jpg" for g in paylasim.liste()}
    bilinen |= {f"assets/fonts/{f.name}" for f in (SITE / "static" / "fonts").iterdir()}
    return sorted({f.relative_to(CIKTI).as_posix() for f in CIKTI.rglob("*") if f.is_file() and not denetim.DOGRULAMA_DOSYASI.fullmatch(f.name)} - bilinen)


def eksikler():
    """Ziyaretçiye gösterilmeyen, doldurulmayı bekleyen bilgiler."""
    def gez(v, yol):
        if isinstance(v, dict):
            for k, x in v.items():
                if not k.startswith("_"):
                    gez(x, f"{yol}.{k}" if yol else k)
        elif isinstance(v, list):
            for i, x in enumerate(v):
                gez(x, f"{yol}[{i}]")
        elif isinstance(v, str) and "[" in v and bos(v):
            EKSIK.add(yol)
    gez(AYAR, "")
    return sorted(EKSIK)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--url", help="Sitenin yayın adresi (site.json'daki site_url yerine)")
    p.add_argument("--gorseller", action="store_true", help="Görsel türevlerinin tamamını yeniden üret")
    a = p.parse_args()
    if a.url:
        AYAR["site_url"] = a.url.rstrip("/") + "/"

    # Dosyaların üzerine yazar, hiçbirini silmez; docs/ içindeki CNAME gibi dosyalar yerinde kalır
    assets = CIKTI / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    ortak.GORSEL.update(gorseller.uret(a.gorseller))

    ozet = hashlib.sha1()
    for f in (SITE / "static" / "css" / "site.css", *(SITE / "static" / "js" / f"{x}.js" for x in ("site", "surface", "room"))):
        (assets / f.name).write_text(kucult(f.read_text(encoding="utf-8")), encoding="utf-8")
        ozet.update(f.read_bytes())
    ortak.SURUM["v"] = ozet.hexdigest()[:8]
    shutil.copytree(SITE / "static" / "fonts", assets / "fonts", dirs_exist_ok=True)
    (CIKTI / "favicon.svg").write_text(LOGO_SVG, encoding="utf-8")

    sayfalar.hepsi()
    (SITE / "veri" / "odada.json").write_text(json.dumps({"boyut": ortak.GORSEL["_oda"]["boyut"], "esler": icerik.ODADA}, indent=1) + "\n", encoding="utf-8")  # gorsel/odada.js okur
    seo.yaz()
    ortak.tarihleri_yaz()

    print(f"{len(SAYFALAR)} sayfa üretildi: {CIKTI.relative_to(KOK_DIZIN)}/  ({AYAR['site_url']})")
    eski = paylasim.yaz()
    if eski:
        print(f"{len(eski)} paylaşım görseli güncel değil. Çizmek için: node site/gorsel/paylasim.js")
    kalan = artiklar()
    if kalan:
        print(f"\ndocs/ içinde bu üretimin yazmadığı {len(kalan)} dosya var. Gerek kalmadıysa silebilirsiniz:")
        for x in kalan:
            print("  -", x)
    if eksikler():
        print("\nDoldurulmayı bekleyen bilgiler (site/veri/site.json). Bunlar ziyaretçiye gösterilmiyor:")
        for x in eksikler():
            print("  -", x)
    kapali = [s["yol"] for s in SAYFALAR if s["noindex"] and s["yol"] not in ("search/", "404.html")]
    if kapali:
        print("Bilgisi eksik olduğu için arama motorlarına kapalı sayfalar:", ", ".join(kapali))
    print()
    sys.exit(0 if denetim.yazdir() else 1)


if __name__ == "__main__":
    main()
