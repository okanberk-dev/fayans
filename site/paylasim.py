# -*- coding: utf-8 -*-
"""Paylaşım görselleri (og:image): hangi sayfada hangi görsel ve yazı durur.

Dosyaları site/gorsel/paylasim.js çizer. build.py listeyi veri/paylasim.json'a yazar; yazısı ya da görseli
değişen, bu yüzden yeniden çizilmesi gereken dosyaları söyler.
"""
import hashlib
import json

import icerik as I
from ortak import AYAR, CIKTI, KLASOR, SITE, bas_harf, gorsel_bilgi, logo_yol, sirali_urunler, tur_ad

LISTE_YOLU = SITE / "veri" / "paylasim.json"
DURUM_YOLU = SITE / "veri" / "paylasim-durum.json"  # çizilmiş dosyaların özeti; paylasim.js yazar
SURUM = 2  # paylasim.js'deki tasarım değişince artırın; görsellerin tamamı yeniden çizilir
KAROLAR = ["cobalt-glaze", "white-vein", "light-speckle", "compass", "terra", "deep-blue", "emerald-glaze", "travertine-sand"]


def _girdiler():
    """(dosya adı, arka plan görselleri, başlık, alt satır). Görselsiz girdi anasayfadaki sırlı duvardır."""
    urun = {u["slug"]: u for u in sirali_urunler()}
    yield "home", [], AYAR["slogan"], "Ceramic wall tiles, porcelain and mosaic"
    yield "tiles", [("kart", s) for s in KAROLAR if s in urun], "Wall and floor tiles", "By colour, material and use"
    yield "room-visualiser", [("odada", I.ODA_GOSTERI)], "Try tiles in a room", "Walls, floor, grout and evening light"
    yield "inspiration", [("mekan", "kitchen")], "Tile combinations", "Kitchen, bathroom, hallway and living room"
    yield "guides", [("mekan", "bathroom")], "Tile guides", "Material, size, grout and laying"
    yield "tile-calculator", [("yuzey", "emerald-glaze")], "How many boxes do I need?", "Tile calculator"
    yield "grout-calculator", [("mekan", "derz")], "How much grout do I need?", "Grout calculator"
    yield f"guide-{I.SOZLUK['slug']}", [("yuzey", "chalk-glaze")], I.SOZLUK["baslik"], f"{len(I.SOZLUK['terimler'])} terms"
    for u in urun.values():
        yield u["slug"], [("yuzey", u["slug"])], u["ad"], bas_harf(tur_ad(u))
    for k in I.KATEGORILER:
        ilk = next((u for u in urun.values() if u["kategori"] == k["slug"]), None)
        if ilk:
            yield f"material-{k['slug']}", [("kart", ilk["slug"])], k["ad"], ", ".join(u["ad"] for u in urun.values() if u["kategori"] == k["slug"])
    for r in I.REHBERLER:
        yield f"guide-{r['slug']}", [r["gorsel"][:2]], r["kisa_baslik"], "Tile guide"


def liste():
    sonuc = []
    for ad, gorseller, baslik, alt in _girdiler():
        dosyalar, ozet = [], hashlib.sha1(f"{SURUM}|{baslik}|{alt}|{AYAR['kisa_ad']}".encode())
        if not gorseller:
            ozet.update((SITE / "static" / "js" / "surface.js").read_bytes())
        for tur_, slug in gorseller:
            klasor, b = gorsel_bilgi(tur_, slug)
            en = min(b["w"], key=lambda x: abs(x - (640 if len(gorseller) > 1 else 1600)))
            dosyalar.append(f"assets/{KLASOR[klasor]}/{b['ad']}-{en}.webp")
            ozet.update(b["ozet"].encode())
        sonuc.append({"ad": ad, "gorseller": dosyalar, "baslik": baslik, "alt": alt, "ozet": ozet.hexdigest()[:12]})
    return sonuc


def alt_metin(ad):
    g = next((g for g in _girdiler() if g[0] == ad), None)
    return f"{g[2].rstrip('.')}: {g[3]}" if g else AYAR["ad"]


def yaz():
    """Listeyi yazar, yeniden çizilmesi gerekenlerin adını döndürür."""
    kayit = liste()
    LISTE_YOLU.write_text(json.dumps({"marka": AYAR["kisa_ad"], "logo": [logo_yol(0), logo_yol(1)], "liste": kayit}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    durum = json.loads(DURUM_YOLU.read_text(encoding="utf-8")) if DURUM_YOLU.exists() else {}
    og = CIKTI / "assets" / "og"
    og.mkdir(parents=True, exist_ok=True)
    return [g["ad"] for g in kayit if durum.get(g["ad"]) != g["ozet"] or not (og / f"{g['ad']}.jpg").exists()]
