# -*- coding: utf-8 -*-
"""Paylaşım görselleri (og:image): hangi sayfada hangi görsel ve yazı durur.

Dosyaları site/gorsel/paylasim.js çizer. build.py listeyi veri/paylasim.json'a yazar; yazısı ya da görseli
değişen, bu yüzden yeniden çizilmesi gereken dosyaları söyler.
"""
import hashlib
import json

import icerik as I
from ortak import AYAR, CIKTI, KLASOR, SITE, bas_harf, gorsel_bilgi, sirali_urunler, tur_ad

LISTE_YOLU = SITE / "veri" / "paylasim.json"
DURUM_YOLU = SITE / "veri" / "paylasim-durum.json"  # çizilmiş dosyaların özeti; paylasim.js yazar
SURUM = 1  # paylasim.js'deki tasarım değişince artırın; görsellerin tamamı yeniden çizilir
KAROLAR = ["kobalt-sir", "damar-beyaz", "micir-acik", "pergel", "toprak", "derin-mavi", "zumrut-sir", "traverten-kum"]


def _girdiler():
    """(dosya adı, arka plan görselleri, başlık, alt satır). Görselsiz girdi anasayfadaki sırlı duvardır."""
    urun = {u["slug"]: u for u in sirali_urunler()}
    yield "sirli", [], "Sırrı yüzeyinde.", "Duvar seramiği, porselen karo ve mozaik"
    yield "koleksiyonlar", [("kart", s) for s in KAROLAR if s in urun], "Karo ve fayans modelleri", "Renge, malzemeye ve kullanım yerine göre"
    yield "odada-dene", [("odada", I.ODA_GOSTERI)], "Karoyu odada deneyin", "Duvar, zemin, derz ve akşam ışığı"
    yield "ilham", [("mekan", "mutfak")], "Karo kombinasyonları", "Mutfak, banyo, giriş ve salon"
    yield "rehber", [("mekan", "banyo")], "Karo ve fayans rehberi", "Malzeme, ebat, derz ve döşeme"
    yield "fayans-hesaplama", [("yuzey", "zumrut-sir")], "Kaç kutu fayans gerekir?", "Fayans hesaplama aracı"
    yield "derz-hesaplama", [("mekan", "derz")], "Kaç kilo derz gerekir?", "Derz dolgusu hesaplama aracı"
    yield f"rehber-{I.SOZLUK['slug']}", [("yuzey", "kirec-sir")], I.SOZLUK["baslik"], f"{len(I.SOZLUK['terimler'])} terim"
    for u in urun.values():
        yield u["slug"], [("yuzey", u["slug"])], u["ad"], bas_harf(tur_ad(u))
    for k in I.KATEGORILER:
        ilk = next((u for u in urun.values() if u["kategori"] == k["slug"]), None)
        if ilk:
            yield f"malzeme-{k['slug']}", [("kart", ilk["slug"])], k["ad"], ", ".join(u["ad"] for u in urun.values() if u["kategori"] == k["slug"])
    for r in I.REHBERLER:
        yield f"rehber-{r['slug']}", [r["gorsel"][:2]], r["kisa_baslik"], "Karo ve fayans rehberi"


def liste():
    sonuc = []
    for ad, gorseller, baslik, alt in _girdiler():
        dosyalar, ozet = [], hashlib.sha1(f"{SURUM}|{baslik}|{alt}|{AYAR['kisa_ad']}".encode())
        if not gorseller:
            ozet.update((SITE / "static" / "js" / "yuzey.js").read_bytes())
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
    LISTE_YOLU.write_text(json.dumps({"marka": AYAR["kisa_ad"], "liste": kayit}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    durum = json.loads(DURUM_YOLU.read_text(encoding="utf-8")) if DURUM_YOLU.exists() else {}
    og = CIKTI / "assets" / "og"
    og.mkdir(parents=True, exist_ok=True)
    return [g["ad"] for g in kayit if durum.get(g["ad"]) != g["ozet"] or not (og / f"{g['ad']}.jpg").exists()]
