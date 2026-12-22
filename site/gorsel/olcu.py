# -*- coding: utf-8 -*-
"""Ürünlerin döşeme ölçüleri: Blender çekimi (render.py) ve sitedeki önizleyici (yuzey.js) aynı sayıları kullanır.

Böylece sabit görselle canlı önizleme üst üste oturur. Uzunluklar metre, derz genişliği metre.
Burada olmayan bir ürün için `varsayilan()` karonun ölçüsünden ve yüzeyinden bir ayar çıkarır.
"""

# karo (en, boy) · derz · kadraj: karenin kenarı · kay: ilk karonun sol alt köşesi · levha: dokunun kapladığı uzunluk
OLCU = {
    "cobalt-glaze": dict(karo=(.10, .10), derz=.0025, kadraj=.50, kay=(-.02, -.02), renk="#DEDCD5", oyna=.5, parlak=1, dalga=1.0, levha=.34),
    "emerald-glaze": dict(karo=(.075, .30), derz=.0025, kadraj=.68, kay=(-.03, -.11), renk="#D9D7CF", oyna=.45, parlak=1, dalga=1.0, levha=.34),
    "chalk-glaze": dict(karo=(.10, .10), derz=.0025, kadraj=.50, kay=(-.05, -.05), renk="#C9C6BC", oyna=.55, parlak=1, dalga=1.0, levha=.34),
    "white-vein": dict(karo=(.60, 1.20), derz=.002, kadraj=1.62, kay=(-.33, -.4), renk="#D8D8D4", oyna=.05, parlak=0, pah=.0008, levha=1.5),
    "night-vein": dict(karo=(.60, .60), derz=.002, kadraj=1.45, kay=(-.12, -.12), renk="#3A3B3E", oyna=.08, parlak=1, pah=.0008, levha=1.5),
    "light-speckle": dict(karo=(.40, .40), derz=.0025, kadraj=1.05, kay=(-.09, -.09), renk="#D2CFC5", oyna=.08, parlak=0, pah=.0009, levha=.8),
    "concrete-grey": dict(karo=(.80, .80), derz=.0025, kadraj=1.95, kay=(-.18, -.18), renk="#8F8E89", oyna=.06, parlak=0, pah=.0009, levha=1.8),
    "anthracite": dict(karo=(.60, 1.20), derz=.0025, kadraj=1.62, kay=(-.33, -.4), renk="#2B2C2F", oyna=.06, parlak=0, pah=.0009, levha=1.2),
    "travertine-sand": dict(karo=(1.20, .60), derz=.002, kadraj=1.62, kay=(-.55, -.13), renk="#CDBFA5", oyna=.06, parlak=0, pah=.0009, levha=1.35),
    "compass": dict(karo=(.20, .20), derz=.002, kadraj=.84, kay=(-.183, -.183), renk="#DAD7CD", oyna=.12, parlak=0, pah=.0008, levha=.404, kare=2),
    "deep-blue": dict(karo=(.0235, .0235), derz=.0015, kadraj=.31, kay=(-.006, -.006), renk="#D5D4CE", oyna=.22, parlak=1, dalga=.7, pah=.0011, kalin=.005, levha=.3, kare=-1),
    "terra": dict(karo=(.20, .20), derz=.005, kadraj=.92, kay=(-.06, -.06), renk="#C9B9A3", oyna=.55, parlak=0, pah=.0026, levha=.8, kabart=1.4),
}


def varsayilan(ebat_cm, yuzey="Matt"):
    """Listede olmayan ürün: karo ölçüsünden makul bir kadraj."""
    w, h = (x / 100 for x in ebat_cm)
    uzun = max(w, h)
    kadraj = max(.5, round(uzun * (4.6 if uzun <= .15 else 2.6 if uzun <= .4 else 1.6), 2))
    return dict(karo=(w, h), derz=.0025, kadraj=kadraj, kay=(-w * .3, -h * .3), renk="#D9D7D0", oyna=.1,
                parlak=1 if yuzey in ("Gloss", "Polished") else 0, dalga=.6 if yuzey == "Gloss" else 0, levha=max(.6, uzun * 1.6))


def olcu(slug, ebat_cm=None, yuzey="Matt"):
    return OLCU.get(slug) or varsayilan(ebat_cm or (30, 30), yuzey)
