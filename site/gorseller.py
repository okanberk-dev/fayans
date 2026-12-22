# -*- coding: utf-8 -*-
"""Görsel türevleri: gorseller/ ve dokular/ altındaki büyük JPEG'lerden AVIF ve WebP boyları üretir.

Çıktı docs/assets/ altına yazılır ve depoda tutulur; siteyi üretmek için Pillow gerekmez.
Pillow yalnızca bir kaynak görsel değiştiğinde ya da eklendiğinde gerekir (`pip install pillow`).
Boy, dosya adı ve ortalama renk bilgisi veri/gorsel.json'da durur; şablonlar oradan okur.
"""
import hashlib
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import icerik as I

KOK_DIZIN = Path(__file__).resolve().parent.parent
KAYNAK = Path(os.environ.get("TAYLAND_GORSELLER", KOK_DIZIN / "gorseller"))
DOKULAR = KOK_DIZIN / "dokular"
ASSETS = KOK_DIZIN / "docs" / "assets"
LISTE = KOK_DIZIN / "site" / "veri" / "gorsel.json"

# tür: (çıktı klasörü, genişlikler)
TUR = {
    "kart": ("tiles", (320, 480, 640, 1080)),
    "yuzey": ("surfaces", (640, 1080, 1600)),
    "mekan": ("rooms", (640, 1080, 1600, 2400)),
    "duvar": ("walls", (720, 1080, 1600, 2400)),
    "odada": ("in-room", (480, 640, 1080, 1600, 2400)),
}
AVIF_KALITE, WEBP_KALITE = 66, 80
AVIF_RENK = "4:4:4"                    # renk tam çözünürlükte: koyu karo ile açık derzin sınırı keskin kalır
ORNEK_BOY = 176                        # seçicilerdeki küçük karo
ODA_BOY = (1200, 2400)                 # canlı odanın ışık katmanları; yansımalar tek boydur
ODA_KATMAN = {"gun": "jpg", "lamba": "jpg", "maske": "png", "gunyansi": "jpg", "lambayansi": "jpg"}
ODA_AD = {"gun": "day", "lamba": "evening", "maske": "mask", "gunyansi": "day-reflection", "lambayansi": "evening-reflection"}  # yayındaki adı; oda.js da kullanır

HARF = str.maketrans("çğıöşüâîûÇĞİÖŞÜ", "cgiosuaiucgiosu")


def slug_yap(metin):
    return re.sub(r"[^a-z0-9]+", "-", metin.translate(HARF).lower()).strip("-")


def dosya_adi(tur, slug):
    """Dosya adı görselde ne olduğunu söyler: cobalt-glaze-blue-ceramic-wall-tile."""
    if tur in ("kart", "yuzey"):
        ad = I.URUN_EK.get(slug, {}).get("ad", "")
        return slug + ("-" + slug_yap(ad) if ad else "")
    if tur == "mekan":
        m = next((m for m in I.MEKANLAR if m["slug"] == slug), None)
        if m:
            return f"{slug}-{slug_yap(m['baslik'])}"
        return {"derz": "cobalt-tiles-three-grout-colours", "eksik": "wall-with-one-missing-tile"}.get(slug, slug)
    if tur == "odada":
        ad = I.URUN_EK.get(slug, {}).get("ad", "")
        return f"{slug}-{slug_yap(ad)}-in-bathroom" if ad else f"bathroom-{slug}"
    return "off-white-tile-wall-" + {"genis": "wide", "orta": "medium", "dar": "tall"}.get(slug, slug)


def _ozet(yol, ayar=""):
    """Kaynağın özeti; sıkıştırma ayarı da katılır ki ayar değişince türevler yenilensin."""
    return hashlib.sha1(yol.read_bytes() + ayar.encode()).hexdigest()[:12]


def _uret(is_):
    from PIL import Image
    tur, slug, jpg, ozet = is_
    klasor, boylar = TUR[tur]
    ad = dosya_adi(tur, slug)
    hedef = ASSETS / klasor
    hedef.mkdir(parents=True, exist_ok=True)
    im = Image.open(jpg).convert("RGB")
    genislik = [w for w in boylar if w <= im.width] or [im.width]
    if im.width not in genislik and im.width < max(boylar):
        genislik.append(im.width)
    for w in genislik:
        k = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        k.save(hedef / f"{ad}-{w}.avif", quality=AVIF_KALITE, subsampling=AVIF_RENK, speed=6)
        k.save(hedef / f"{ad}-{w}.webp", quality=WEBP_KALITE, method=6)
    r, g, b = im.resize((1, 1), Image.BOX).getpixel((0, 0))
    return f"{tur}/{slug}", {"ad": ad, "en": im.width, "boy": im.height, "w": genislik, "renk": f"#{r:02X}{g:02X}{b:02X}", "ozet": ozet}


def _doku(is_):
    from PIL import Image
    jpg, hedef, ozet = is_
    im = Image.open(jpg).convert("RGB")
    im.resize((1024, 1024), Image.LANCZOS).save(hedef, quality=84, method=6)
    r, g, b = im.resize((1, 1), Image.BOX).getpixel((0, 0))
    return jpg.stem, {"ozet": ozet, "renk": f"#{r:02X}{g:02X}{b:02X}"}


def _ornek(is_):
    from PIL import Image
    jpg, hedef = is_
    hedef.parent.mkdir(parents=True, exist_ok=True)
    Image.open(jpg).convert("RGB").resize((ORNEK_BOY, ORNEK_BOY), Image.LANCZOS).save(hedef, quality=80, method=6)


def _oda(is_):
    """Canlı odanın bir katmanı (gorsel/oda.py). Maske kayıpsız saklanır; yansımalar ikinin kuvveti boyunda kalır."""
    from PIL import Image
    ad, kaynak, hedef = is_
    hedef.mkdir(parents=True, exist_ok=True)
    im = Image.open(kaynak).convert("RGB")
    if ad.endswith("yansi"):
        im.save(hedef / f"{ODA_AD[ad]}.webp", quality=84, method=6)
        return
    for w in oda_boylari(im.width):
        k = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.BOX if ad == "maske" else Image.LANCZOS)
        k.save(hedef / f"{ODA_AD[ad]}-{w}.webp", **({"lossless": True, "method": 6} if ad == "maske" else {"quality": 86, "method": 6}))


def oda_boylari(en):
    return [w for w in ODA_BOY if w <= en] or [en]


def uret(zorla=False):
    """Kaynağı değişen görsellerin türevlerini üretir. Pillow yoksa var olan türevlerle devam eder."""
    liste = json.loads(LISTE.read_text(encoding="utf-8")) if LISTE.exists() else {}
    isler = []
    for tur in TUR:
        for jpg in sorted((KAYNAK / tur).glob("*.jpg")):
            anahtar, ozet = f"{tur}/{jpg.stem}", _ozet(jpg, f"{AVIF_KALITE} {AVIF_RENK} {WEBP_KALITE}")
            eski = liste.get(anahtar)
            klasor = ASSETS / TUR[tur][0]
            boylar = [w for w in TUR[tur][1] if eski and w <= eski["en"]]
            tam = eski and eski["ozet"] == ozet and eski["ad"] == dosya_adi(tur, jpg.stem) and set(boylar) <= set(eski["w"]) and all(
                (klasor / f"{eski['ad']}-{w}.{u}").exists() for w in eski["w"] for u in ("avif", "webp"))
            if zorla or not tam:
                isler.append((tur, jpg.stem, jpg, ozet))
    dokular = []
    (ASSETS / "textures").mkdir(parents=True, exist_ok=True)
    doku_bilgi = liste.setdefault("_doku", {})
    for jpg in sorted(DOKULAR.glob("*.jpg")):
        hedef, ozet = ASSETS / "textures" / f"{jpg.stem}.webp", _ozet(jpg)
        eski = doku_bilgi.get(jpg.stem)
        if zorla or not hedef.exists() or not isinstance(eski, dict) or eski["ozet"] != ozet:
            dokular.append((jpg, hedef, ozet))
    ornekler = [(KAYNAK / "kart" / f"{b.split('/')[1]}.jpg", ASSETS / "tiles" / "swatches" / f"{b.split('/')[1]}.webp") for b in sorted(set(liste) | {f"{t}/{s}" for t, s, *_ in isler}) if b.startswith("kart/")]
    degisen = {s for t, s, *_ in isler if t == "kart"}
    ornekler = [(j, h) for j, h in ornekler if j.exists() and (not h.exists() or j.stem in degisen)]
    oda = []
    katmanlar = {ad: KAYNAK / "oda" / f"{ad}.{u}" for ad, u in ODA_KATMAN.items()}
    if all(f.exists() for f in katmanlar.values()):
        ozet = hashlib.sha1("".join(_ozet(f) for f in katmanlar.values()).encode() + (KAYNAK / "oda" / "oda.json").read_bytes()).hexdigest()[:12]
        eski = liste.get("_oda", {})
        if zorla or eski.get("ozet") != ozet or not all((ASSETS / x).exists() for x in oda_dosyalari(liste)):
            oda = [(ad, f, ASSETS / "room") for ad, f in katmanlar.items()]
    if isler or dokular or ornekler or oda:
        try:
            import PIL  # noqa: F401
        except ImportError:
            print(f"Uyarı: Pillow yok; {len(isler) + len(dokular) + len(ornekler) + len(oda)} görselin türevi üretilmedi (pip install pillow).")
            return liste
        with ThreadPoolExecutor() as h:
            for anahtar, bilgi in h.map(_uret, isler):
                liste[anahtar] = bilgi
            doku_bilgi.update(h.map(_doku, dokular))
            list(h.map(_ornek, ornekler))
            list(h.map(_oda, oda))
        if oda:
            from PIL import Image
            with Image.open(katmanlar["gun"]) as im:
                liste["_oda"] = {"ozet": ozet, "boylar": oda_boylari(im.width), **json.loads((KAYNAK / "oda" / "oda.json").read_text(encoding="utf-8"))}
        LISTE.write_text(json.dumps(liste, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print(f"{len(isler)} görsel, {len(dokular)} doku{', canlı odanın katmanları' if oda else ''} yeniden üretildi.")
    return liste


def oda_dosyalari(liste):
    b = liste.get("_oda", {}).get("boylar", [])
    return {f"room/{y}.webp" if ad.endswith("yansi") else f"room/{y}-{w}.webp" for ad, y in ODA_AD.items() for w in b}


def dosyalar(liste):
    """Listedeki görsellerin docs/assets/ altındaki dosya yolları."""
    return ({f"{TUR[a.split('/')[0]][0]}/{b['ad']}-{w}.{u}" for a, b in liste.items() if a[0] != "_" for w in b["w"] for u in ("avif", "webp")}
            | {f"textures/{ad}.webp" for ad in liste.get("_doku", {})} | {f"tiles/swatches/{a.split('/')[1]}.webp" for a in liste if a.startswith("kart/")} | oda_dosyalari(liste))


if __name__ == "__main__":
    import sys
    uret("--zorla" in sys.argv)
