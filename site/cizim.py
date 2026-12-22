# -*- coding: utf-8 -*-
"""Döşeme düzeni çizimleri (satır içi SVG) ve hesaplanan tablolar."""
import math

import icerik as I
from ortak import e, ebat_sayi, kutu_m2, m2_tr, sayi_kisa, sayi_tr, sirali_urunler, tablo

W, H = 288, 192


def _svg(ad, parcalar, vurgu=()):
    """parcalar: (x, y, en, boy, açı). vurgu: kobaltla boyanan birim."""
    ic = []
    for i, p in enumerate(parcalar):
        x, y, w, h, a = p if len(p) == 5 else (*p, 0)
        don = f' transform="rotate({a} {x + w / 2:g} {y + h / 2:g})"' if a else ""
        cls = ' class="v"' if i in vurgu else ""
        ic.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"{cls}{don}/>')
    return f'<svg class="cizim" viewBox="0 0 {W} {H}" role="img" aria-label="{e(ad)}">{"".join(ic)}</svg>'


def _sirali(w, h, d, kay=0, adim=1):
    """Düz ya da kaydırmalı sıralar. kay: her sıradaki kaydırma oranı."""
    p, satir = [], math.ceil(H / (h + d)) + 1
    for r in range(satir):
        k = ((r % adim) * kay) * (w + d)
        x = -k
        while x < W:
            p.append((x, r * (h + d), w, h))
            x += w + d
    return p


def _yakin(p, *noktalar):
    """Verilen noktayı kaplayan parçaların sırası."""
    s = []
    for nx, ny in noktalar:
        for i, q in enumerate(p):
            x, y, w, h = q[:4]
            a = math.radians(-(q[4] if len(q) == 5 else 0))
            dx, dy = nx - x - w / 2, ny - y - h / 2
            u, v = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
            if abs(u) <= w / 2 and abs(v) <= h / 2:
                s.append(i)
                break
    return s


def cizim(ad, etiket):
    if ad == "duz":
        p = _sirali(69, 33, 3)
        return _svg(etiket, p, _yakin(p, (108, 90), (108, 126)))
    if ad == "sasirtmali":
        p = _sirali(69, 33, 3, .5, 2)
        return _svg(etiket, p, _yakin(p, (108, 90), (144, 126)))
    if ad == "ucte":
        p = _sirali(93, 33, 3, 1 / 3, 3)
        return _svg(etiket, p, _yakin(p, (90, 54), (120, 90), (150, 20)))
    if ad == "dikey":
        p = _sirali(27, 93, 3)
        return _svg(etiket, p, _yakin(p, (105, 48), (135, 48)))
    if ad == "capraz":
        p, b = [], 47.0
        ad_ = b + 3
        for i in range(-6, 8):
            for j in range(-6, 8):
                cx, cy = W / 2 + (i - j) * ad_ / math.sqrt(2), H / 2 + (i + j) * ad_ / math.sqrt(2)
                if -b < cx < W + b and -b < cy < H + b:
                    p.append((cx - b / 2, cy - b / 2, b, b, 45))
        return _svg(etiket, p, _yakin(p, (W / 2, H / 2)))
    if ad == "baliksirti":
        # n×1 birimlik karolar; ızgara 45° döndürülür
        n, u, d = 3, 24.0, 3
        p, k = [], math.sqrt(.5)
        for r in range(-14, 16):
            for c in range(-14, 16):
                m = (c - r) % (2 * n)
                if m == 0:
                    x, y, w, h = c * u, r * u, n * u - d, u - d
                elif m == 2 * n - 1:
                    x, y, w, h = c * u, r * u, u - d, n * u - d
                else:
                    continue
                cx, cy = x + w / 2, y + h / 2
                X, Y = W / 2 + (cx - cy) * k, H / 2 + (cx + cy) * k
                if -80 < X < W + 80 and -80 < Y < H + 80:
                    p.append((X - w / 2, Y - h / 2, w, h, 45))
        return _svg(etiket, p, _yakin(p, (W / 2 - 14, H / 2 + 6), (W / 2 + 22, H / 2 + 6)))
    if ad == "sepet":
        p, b = [], 48
        for r in range(-1, 5):
            for c in range(-1, 7):
                x, y = c * b, r * b
                p += [(x, y, b - 3, b / 2 - 3), (x, y + b / 2, b - 3, b / 2 - 3)] if (r + c) % 2 else [(x, y, b / 2 - 3, b - 3), (x + b / 2, y, b / 2 - 3, b - 3)]
        return _svg(etiket, p, _yakin(p, (108, 60), (132, 60), (160, 56), (160, 82)))
    if ad == "hali":
        p, b = [], 24
        for r in range(8):
            for c in range(12):
                p.append((c * b, r * b, b - 2, b - 2))
        ic = [i for i, q in enumerate(p) if 2 * b <= q[0] < 10 * b and 2 * b <= q[1] < 6 * b]
        return _svg(etiket, p, ic)
    raise KeyError(ad)


DUZENLER = [
    ("duz", "Düz", "Derzler iki yönde de üst üste gelir. En hızlı uygulanan ve en az kesim isteyen düzendir; küçük ölçü farkını saklamaz, bu yüzden kalibresi eşit karo ister."),
    ("sasirtmali", "Yarım şaşırtmalı", "Her sıra karonun yarısı kadar kayar. Klasik metro ve tuğla görünümü verir. Küçük ve orta boy karolar içindir."),
    ("ucte", "Üçte bir şaşırtmalı", "Her sıra karo boyunun üçte biri kadar kayar. Uzun ve büyük karolarda yarım kaydırmanın yerini alır."),
    ("dikey", "Dikey", "Dikdörtgen karo dik durur, derzler hizalıdır. Gözü yukarı taşır; alçak tavanlı banyo ve dar tezgah arası için iyi bir seçimdir."),
    ("capraz", "Çapraz", "Kare karolar 45° döner. Dar mekânda köşegen çizgiler alanı geniş gösterir; duvar diplerinde üçgen kesim çıkar."),
    ("baliksirti", "Balıksırtı", "Dikdörtgen karolar birbirine dik oturur ve zikzak kurar. Her karo iki yönden hizalandığı için uygulaması yavaştır."),
    ("sepet", "Sepet örgü", "Yatay ve dikey ikililer sırayla dizilir, dokuma gibi görünür. Niş, giriş ve küçük zeminlerde güzel durur."),
    ("hali", "Halı", "Desenli karo ortada kalır, düz karo çerçeve olur. Çerçevenin genişliği duvar dibindeki kesimi karşılar."),
]


def desenler_html():
    return '<ul class="cizimler">' + "".join(
        f'<li id="{ad}">{cizim(ad, f"{baslik} döşeme düzeninin çizimi")}<h3>{baslik}</h3><p>{metin}</p></li>' for ad, baslik, metin in DUZENLER) + "</ul>"


# ——— Hesaplanan tablolar: sayılar elle yazılmaz ———
EBATLAR = ["7,5×15", "7,5×30", "10×10", "10×20", "15×15", "20×20", "20×60", "25×40", "30×30", "30×60", "30×90", "40×40", "45×45", "60×60", "60×120", "80×80", "90×90", "100×100", "120×120", "120×240"]


def tablo_ebat():
    s = []
    for eb in EBATLAR:
        w, h = ebat_sayi(eb)
        m2 = w * h / 10000
        adet = 1 / m2
        s.append((f"{eb} cm", f"{sayi_kisa(m2)} m²", sayi_tr(adet, 0 if abs(adet - round(adet)) < 1e-6 else 2), sayi_tr(math.ceil(11 / m2 - 1e-9), 0)))
    return tablo("Karo ebatlarına göre 1 metrekaredeki adet", ["Ebat", "1 karonun alanı", "1 m²'deki adet", "10 m² için, %10 fireyle"], s, "sayi")


def tablo_tezgah():
    s = []
    for ad, h, d in (("10×10 cm", 10, .25), ("7,5×15 cm, yatay", 7.5, .25), ("7,5×30 cm, dikey", 30, .25), ("15×15 cm", 15, .25), ("20×20 cm", 20, .2), ("30×30 cm mozaik file", 30, .15), ("60×120 cm, yatay", 60, 0)):
        huc = []
        for bosluk in (50, 55, 60):
            n = (bosluk + d) / (h + d)
            tam = abs(n - round(n)) <= .13 and round(n) >= 1
            huc.append(f"<strong>{sayi_tr(n, 1)}</strong>" if tam else sayi_tr(n, 1))
        s.append((ad, *huc))
    return tablo("Tezgah arası yüksekliğine göre karo sırası sayısı", ["Karo", "50 cm boşluk", "55 cm boşluk", "60 cm boşluk"], s, "sayi")


def tablo_kutu():
    kutular = {}
    for u in sirali_urunler():
        for x in u["ebatlar"]:
            kutular.setdefault(kutu_m2(x["ebat"], x["kutu_adet"]), []).append(x["ebat"])
    alanlar = (3, 5, 10, 15, 20, 30, 50)
    s = [(", ".join(dict.fromkeys(sorted(kutular[k], key=ebat_sayi))) + " cm", f"{m2_tr(k)} m²", *[math.ceil(a * 1.1 / k - 1e-9) for a in alanlar])
         for k in sorted(kutular, key=lambda k: min(map(ebat_sayi, kutular[k])))]
    return tablo("Ebada ve net alana göre kutu sayısı, yüzde 10 fire dahil", ["Ebat", "Bir kutu"] + [f"{a} m²" for a in alanlar], s, "sayi")


def derz_kg(a, b, kalinlik, derz):
    """a, b cm; kalınlık ve derz mm → kg/m²"""
    return (a * 10 + b * 10) / (a * 10 * b * 10) * kalinlik * derz * 1.6


def tablo_derz():
    s = []
    for eb, kal in (("2,5×2,5", 5), ("7,5×15", 8), ("10×10", 8), ("15×15", 8), ("20×20", 8), ("30×60", 9), ("60×60", 9), ("60×120", 9), ("80×80", 10)):
        a, b = ebat_sayi(eb)
        s.append((f"{eb} cm", f"{kal} mm", *[f"{sayi_tr(derz_kg(a, b, kal, d))} kg" for d in (2, 3, 5)]))
    return tablo("Karo ebadına ve derz genişliğine göre 1 metrekare için derz sarfiyatı", ["Karo", "Kalınlık", "2 mm derz", "3 mm derz", "5 mm derz"], s, "sayi")


def yerlestir(govde, kok):
    """Rehber metnindeki {kok}, {desenler} ve {tablo:…} yerlerini doldurur."""
    for ad, f in (("{desenler}", desenler_html), ("{tablo:ebat}", tablo_ebat), ("{tablo:tezgah}", tablo_tezgah), ("{tablo:kutu}", tablo_kutu), ("{tablo:derz}", tablo_derz)):
        if ad in govde:
            govde = govde.replace(ad, f())
    return govde.replace('<div class="tablo-kutu"><table>', '<div class="tablo-kutu" tabindex="0" role="group" aria-label="Tablo"><table>').replace("{kok}", kok)
