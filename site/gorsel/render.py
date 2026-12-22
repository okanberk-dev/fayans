#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ürün ve mekân görsellerini Blender (Cycles) ile üretir → gorseller/

    python3.13 -m venv ortam && ortam/bin/pip install bpy pillow
    ortam/bin/python site/gorsel/render.py kart cobalt-glaze    # döşenmiş karonun önden çekimi
    ortam/bin/python site/gorsel/render.py yuzey compass        # ışığı yalayan yakın çekim
    ortam/bin/python site/gorsel/render.py mekan kitchen        # döşenmiş oda (kitchen, bathroom, hallway, living-room, derz, eksik)
    ortam/bin/python site/gorsel/render.py oda                  # canlı odanın ışık katmanları (oda.py)
    ortam/bin/python site/gorsel/render.py --hizli kart compass # küçük deneme
    ortam/bin/python site/gorsel/render.py hepsi

Görseller fotoğraf değil, üç boyutlu görselleştirmedir. Gerçek ürün fotoğrafı geldiğinde
gorseller/<tur>/<slug>.jpg dosyasını değiştirip `python3 site/build.py --gorseller` çalıştırın.
"""
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from karo import *  # noqa: E402,F403
from olcu import OLCU  # noqa: E402

CIKTI = KOK / "gorseller"

MOZAIK = [(hexd(h), a) for h, a in (("#142870", .20), ("#2140B0", .30), ("#3A62CE", .22), ("#6C98E0", .15), ("#AAC8EE", .09), ("#E2EAF4", .04))]

# Malzeme ve ışık ayarı; karo ölçüsü, derz ve kadraj olcu.py'dedir (site önizleyicisi de oradan okur)
MALZEME = {
    "cobalt-glaze": dict(mat=lambda: sir_mat(hexd("#2443BC"), hexd("#10236F"), hexd("#4A70DE"))),
    "emerald-glaze": dict(mat=lambda: sir_mat(hexd("#12664C"), hexd("#06382A"), hexd("#3C9A76"))),
    "chalk-glaze": dict(mat=lambda: sir_mat(hexd("#F2EFE8"), hexd("#E4DFD5"), hexd("#FBFAF6"), golge=.5)),
    "white-vein": dict(mat=lambda: baski_mat("white-vein", 1.5, .42, kabarti=.02, ton=.03)),
    "night-vein": dict(mat=lambda: baski_mat("night-vein", 1.5, .10, parlak=True, ton=.06), yansi=4, isilti=27),
    "light-speckle": dict(mat=lambda: baski_mat("speckle", .8, .5, kabarti=.02, ton=.03)),
    "concrete-grey": dict(mat=lambda: baski_mat("concrete", 1.8, .55, kabarti=.12, ton=.08)),
    "anthracite": dict(mat=lambda: baski_mat("anthracite", 1.2, .5, kabarti=.16, ton=.10)),
    "travertine-sand": dict(mat=lambda: baski_mat("travertine", 1.35, .5, kabarti=.10, ton=.05)),
    "compass": dict(mat=lambda: baski_mat("compass", .404, .6, kaydir=False, kabarti=.05, ton=.05)),
    "deep-blue": dict(mat=lambda: sir_mat(None, hexd("#10236F"), hexd("#8FB0EC"), cogul=MOZAIK, dalga=.7, golge=.6)),
    "terra": dict(mat=lambda: baski_mat("terracotta", .8, .72, kabarti=.35, ton=.26, ayna=.2)),
}
URUN = {s: {**OLCU[s], **m} for s, m in MALZEME.items()}


def dose_urun(slug, gen, yuk, **k):
    u = URUN[slug]
    ayar = dict(kalin=u.get("kalin", .009), egim=u["oyna"], derz_renk=u["renk"], pah=u.get("pah", .0021), kaydir=u["kay"])
    ayar.update(k)
    return dose(gen, yuk, ayar.pop("karo", u["karo"]), ayar.pop("derz", u["derz"]), u["mat"](), **ayar)


def kart(slug, px, ornek):
    """Önden, kare: ürün kartı ve önizleyicinin JavaScript'siz hâli."""
    u = URUN[slug]
    A = u["kadraj"]
    k, D = A / .5, 3.0 * A
    sahne_kur(px, px, ornek)
    dunya((.93, .95, 1), .52 if u["parlak"] else .62)
    dose_urun(slug, A * 1.05, A * 1.05)
    kamera((0, 0, D), (0, 0, 0), odak=36 * D / A)
    if u["parlak"]:
        pencere((-.26 * k, .30 * k, D), (0, 0, 0), (.50 * k, .74 * k), u.get("yansi", 8.5) * k * k)
    alan_isik((-1.25 * k, 1.05 * k, 1.05 * k), (0, 0, 0), (.7 * k, .7 * k), 31 * k * k, (1, .97, .93))


def yuzey(slug, gen, yuk, ornek):
    """Işığı yalayan yakın çekim: karo kalınlığı, derz ve parlaklık okunur."""
    u = URUN[slug]
    A = u["kadraj"] * (1.25 if max(u["karo"]) > .3 else 1.15)
    sahne_kur(gen, yuk, ornek)
    dunya((.90, .94, 1), .34)
    dose_urun(slug, A * 4.2, A * 4.6)
    kamera((-.10 * A, -1.42 * A, .92 * A), (.02 * A, -.02 * A, 0), odak=46, netlik=1.62 * A, f=5.6 if A > .8 else 9)
    pencere((-.95 * A, 2.9 * A, 1.95 * A), (math.radians(-60), 0, 0), (2.2 * A, 1.9 * A), (u.get("isilti", 44) if u["parlak"] else 95) * A * A, goz=(3, 2), yaygin=True)
    alan_isik((-2.4 * A, .3 * A, 1.5 * A), (0, 0, 0), (1.0 * A, 1.0 * A), 60 * A * A, (1, .94, .86))


def calistir(tur, slug, hizli=False):
    t = time.time()
    if tur == "kart":
        kart(slug, *((420, 20) if hizli else (1200, 48)))
    elif tur == "yuzey":
        yuzey(slug, *((560, 350, 20) if hizli else (1600, 1000, 48)))
    else:
        import mekan
        gen, yuk = mekan.OLCU.get(slug, (1920, 1200))
        mekan.SAHNE[slug](*((640, 640 * yuk // gen, 18) if hizli else (gen, yuk, 64)))
    yol = Path(tempfile.gettempdir()) / ("tayland-deneme" if hizli else "tayland-render") / tur / f"{slug}.png"
    yol.parent.mkdir(parents=True, exist_ok=True)
    render(yol)
    if not hizli:
        from PIL import Image
        hedef = CIKTI / tur / f"{slug}.jpg"
        hedef.parent.mkdir(parents=True, exist_ok=True)
        Image.open(yol).convert("RGB").save(hedef, quality=92, subsampling=0, optimize=True)
    print(f"✓ {tur}/{slug} {time.time() - t:.0f} sn", flush=True)


if __name__ == "__main__":
    arg = sys.argv[1:]
    hizli = "--hizli" in arg
    arg = [a for a in arg if a != "--hizli"]
    if arg[:1] in (["oda"], ["hepsi"]):
        import oda
        oda.calistir(CIKTI, hizli, arg[1:] or oda.KATMAN)
        if arg[0] == "oda":
            sys.exit()
    if arg == ["hepsi"]:
        import mekan
        isler = [(t, s) for t in ("kart", "yuzey") for s in URUN] + [("mekan", s) for s in mekan.SAHNE]
    else:
        isler = [(arg[0], s) for s in (arg[1:] or URUN)]
    for t, s in isler:
        calistir(t, s, hizli)
