# -*- coding: utf-8 -*-
"""Odada deneyin sahnesi: karosu ziyaretçinin seçtiği aydınlık bir banyo. render.py çağırır.

Duvar ve zemin burada nötr gri çizilir; site/static/js/oda.js seçilen karoyu bu katmanların
üstüne gerçek ölçüsüyle döşer. Işık toplanabilir: gündüzden akşama geçiş, iki katmanın ağırlığıdır.

    gun, lamba          nötr yüzeylere düşen ışık (yalnızca güneş ve gökyüzü / yalnızca aplikler)
    gunyansi, lambayansi  karo ayna olsaydı ne görürdü
    maske               kırmızı: duvar karosu, yeşil: zemin karosu, mavi: aynada öbür karolu yüzey görünüyor (karsi katmanı)

Birim metre; x sağa, y derine, z yukarı. Arka duvar y = 0, zemin z = 0. Kamera -y tarafından bakar.
"""
import json

import numpy as np

from karo import *  # noqa: F401,F403
from mekan import SOL, kumas, mese, minder, pirinc, seramik, siva

BOYUT = (2400, 1500)
YANSI_BOYUT = (1024, 512)       # mipmap için ikinin kuvveti
EN, TAVAN, DERIN = 4.2, 2.75, 5.6
KAMERA = dict(yer=(0, -5.0, 1.55), odak=32, kaydir=(0, -.137))
NOTR = .60                      # nötr yüzeyin yansıtma oranı
PENCERE = (-.80, .80, .98, 2.24)  # arka duvardaki pencere: x0, x1, z0, z1
OLCEK = {"gun": 2.5, "lamba": 4, "gunyansi": 16, "lambayansi": 16}  # 8 bite sığan en yüksek parlaklık
KATMAN = ("gun", "lamba", "gunyansi", "lambayansi", "maske", "karsi")


# ——— Malzemeler ———
def yuzey_mat(ad, ayna):
    """Nötr mat yüzey. ayna=True → kameradan bakınca kusursuz ayna, öbür ışınlara yine mat."""
    d = Dugum(ad)
    m = d.n("ShaderNodeBsdfDiffuse")
    m.inputs[0].default_value = (NOTR, NOTR, NOTR, 1)
    if not ayna:
        d.bag(m.outputs[0], d.cikis.inputs[0])
        return d.mat
    g, k, y = d.n("ShaderNodeBsdfAnisotropic"), d.n("ShaderNodeMixShader"), d.n("ShaderNodeLightPath")
    g.inputs["Color"].default_value, g.inputs["Roughness"].default_value = (1, 1, 1, 1), 0
    d.bag(y.outputs["Is Camera Ray"], k.inputs[0])
    d.bag(m.outputs[0], k.inputs[1])
    d.bag(g.outputs[0], k.inputs[2])
    d.bag(k.outputs[0], d.cikis.inputs[0])
    return d.mat


def isima(ad, renk, guc=1.0):
    d = Dugum(ad)
    i = d.n("ShaderNodeEmission")
    i.inputs[0].default_value, i.inputs[1].default_value = renk, guc
    d.bag(i.outputs[0], d.cikis.inputs[0])
    return d.mat


def yaprak_mat(renk="#8C9C78", arka="#BCC6AC"):
    """İnce yaprak: ışığın bir kısmını geçirir."""
    d = Dugum("yaprak")
    nes = d.n("ShaderNodeObjectInfo")
    d.ver("Base Color", d.karistir(nes.outputs["Random"], hexd(renk), hexd(arka)))
    d.ver("Roughness", .5)
    g, k = d.n("ShaderNodeBsdfTranslucent"), d.n("ShaderNodeMixShader")
    g.inputs[0].default_value = hexd("#A8BC6A")
    k.inputs[0].default_value = .34
    d.bag(d.p.outputs[0], k.inputs[1])
    d.bag(g.outputs[0], k.inputs[2])
    d.bag(k.outputs[0], d.cikis.inputs[0])
    return d.mat


# ——— Eşya ———
def kuvet(yer, boy, en, yuk, mat, us=2.5, dilim=160):
    """Ayaklı küvet: üst elips kesitli halkalar; dışta hafif bel, üstte yuvarlak dudak, içte düz taban."""
    A, B = boy / 2, en / 2
    #        ölçek, yükseklik
    halka = [(0, 0), (.70, 0), (.735, .006), (.75, .03), (.775, .16), (.82, .33), (.885, .48), (.955, .575), (.985, .597), (1.0, .612), (.998, .624), (.985, .630),
             (.968, .624), (.955, .610), (.92, .52), (.86, .36), (.80, .21), (.74, .13), (.62, .095), (.30, .088), (0, .086)]
    v, f, n = [], [], len(halka)
    for i in range(dilim):
        a = 2 * math.pi * i / dilim
        c, s = math.cos(a), math.sin(a)
        x, y = math.copysign(abs(c) ** (2 / us), c), math.copysign(abs(s) ** (2 / us), s)
        for o, z in halka:
            v.append((A * o * x, (B - A * (1 - o) * .62) * y if o else 0, z * yuk / .63))
    for i in range(dilim):
        for j in range(n - 1):
            a, b = i * n + j, ((i + 1) % dilim) * n + j
            f.append((a, b, b + 1, a + 1))
    m = bpy.data.meshes.new("kuvet")
    m.from_pydata(v, [], f)
    m.shade_smooth()
    m.materials.append(mat)
    o = bpy.data.objects.new("kuvet", m)
    bpy.context.collection.objects.link(o)
    o.location = yer
    o.modifiers.new("yumusat", "SUBSURF").render_levels = 1
    return o


def yaprak_orgusu(boy=.062, en=.0085):
    """Tek zeytin yaprağı; bütün yapraklar bu örgüyü paylaşır."""
    v, f, N = [], [], 7
    for i in range(N + 1):
        t = i / N
        g = en * (math.sin(math.pi * min(1, t * 1.02)) ** .75 if 0 < t < 1 else .02)
        z = -.012 * t * t
        v += [(-g, boy * t, z + g * .25), (0, boy * t, z), (g, boy * t, z + g * .25)]
    for i in range(N):
        a = i * 3
        f += [(a, a + 1, a + 4, a + 3), (a + 1, a + 2, a + 5, a + 4)]
    m = bpy.data.meshes.new("yaprak")
    m.from_pydata(v, [], f)
    m.shade_smooth()
    return m


def dallan(kok, yon, boy, r, orgu, gr, rr, kat=0, sik=30):
    """Eğri dal + iki sıra yaprak; ana daldan ince sürgünler ayrılır."""
    p, y, n = Vector(kok), Vector(yon).normalized(), []
    for _ in range(12):
        n.append(tuple(p))
        y = (y + Vector((rr.gauss(0, .10), rr.gauss(0, .10), rr.gauss(.01, .05)))).normalized()
        p = p + y * boy / 11
    boru("dal", n, r, gr, yuvarla=1)
    yer = lambda t: Vector(n[min(10, int(t * 11))]).lerp(Vector(n[min(11, int(t * 11) + 1)]), t * 11 % 1)
    if kat < 2:
        for i in range(5 if kat == 0 else 3):
            t = .30 + .62 * (i + rr.random() * .6) / (5 if kat == 0 else 3)
            a = rr.uniform(0, 6.283)
            dallan(yer(t), (math.cos(a) * .75, math.sin(a) * .75, .75), boy * rr.uniform(.34, .50), r * .55, orgu, gr, rr, kat + 1, sik)
    if kat:
        for i in range(sik):
            t = .12 + .88 * i / sik
            o = bpy.data.objects.new("yaprak", orgu)
            bpy.context.collection.objects.link(o)
            o.location = yer(t)
            o.rotation_euler = Euler((rr.uniform(-.7, .9), rr.uniform(-.9, .9), rr.uniform(0, 6.283)))
            o.scale = (1, 1, 1) if rr.random() > .3 else (.8, .72, .8)


def zeytin(yer, boy, orgu, gr, tohum=4, govde=5, sik=30):
    rr = random.Random(tohum)
    for i in range(govde):
        a = 6.283 * i / govde + rr.uniform(-.4, .4)
        e_ = rr.uniform(.10, .42)
        dallan((yer[0] + .02 * math.cos(a), yer[1] + .02 * math.sin(a), yer[2]), (math.cos(a) * e_, math.sin(a) * e_, 1), boy * rr.uniform(.72, 1.0), .0075, orgu, gr, rr, 0, sik)


# ——— Sahne ———
def kur(katman, gen, yuk, ornek):
    gece, ayna, maske = katman.startswith("lamba"), katman.endswith("yansi"), katman in ("maske", "karsi")
    s = sahne_kur(gen, yuk, ornek)
    s.view_settings.view_transform = "Standard"
    s.render.image_settings.file_format = "OPEN_EXR"
    s.render.image_settings.color_depth = "16"
    s.cycles.sample_clamp_indirect = 8
    dunya((.88, .93, 1), 0 if gece or maske else 1.0, gorunen=None if gece or maske else 2.3)

    X, W = EN / 2, PENCERE
    dv, zm = yuzey_mat("duvar", ayna), yuzey_mat("zemin", ayna)
    for a, b, c, d in ((-X, W[0], 0, TAVAN), (W[1], X, 0, TAVAN), (W[0], W[1], 0, W[2]), (W[0], W[1], W[3], TAVAN)):
        duzlem("duvar", b - a, d - c, ((a + b) / 2, 0, (c + d) / 2), (math.pi / 2, 0, 0), dv)
    duzlem("zemin", EN, DERIN, (0, -DERIN / 2, 0), mat=zm)

    sv, bey = siva("#F3F1EB"), duz_mat("dograma", hexd("#F5F4F0"), .45)
    kutu("tavan", (EN + 1, DERIN + 1, .1), (0, -DERIN / 2 + .3, TAVAN + .05), duz_mat("tavan", hexd("#F7F6F2"), .95), pah=0)
    kutu("sag", (.1, DERIN + 1, TAVAN + .4), (X + .05, -DERIN / 2 + .3, TAVAN / 2), sv, pah=0)
    kutu("geri", (EN + 1, .1, TAVAN + .4), (0, -DERIN - .05, TAVAN / 2), sv, pah=0)
    # sol duvarda güneşin girdiği pencere (kadrajın dışında)
    t, y0, y1, z0, z1 = .20, -3.55, -1.62, .42, 2.36
    for yy0, yy1, zz0, zz1 in ((-DERIN - .1, y0, -.1, TAVAN + .2), (y1, .3, -.1, TAVAN + .2), (y0, y1, -.1, z0), (y0, y1, z1, TAVAN + .2)):
        kutu("sol", (t, yy1 - yy0, zz1 - zz0), (-X - t / 2, (yy0 + yy1) / 2, (zz0 + zz1) / 2), sv, pah=0)
    for i in range(4):
        kutu("kayit", (.05, .045, z1 - z0), (-X - t / 2, y0 + (y1 - y0) * i / 3, (z0 + z1) / 2), bey, pah=.003)
    for j in range(4):
        kutu("kayit", (.045, y1 - y0, .045), (-X - t / 2, (y0 + y1) / 2, z0 + (z1 - z0) * j / 3), bey, pah=.003)

    # arka duvardaki pencere: beyaz derinlik, taş denizlik, ince kayıtlar
    d_ = .24
    kutu("ust", (W[1] - W[0] + .04, d_ - .001, .04), (0, d_ / 2 + .001, W[3] + .02), sv, pah=0)
    for x in (W[0] - .02, W[1] + .02):
        kutu("yan", (.04, d_ - .001, W[3] - W[2] + .078), (x, d_ / 2 + .001, (W[2] + W[3]) / 2), sv, pah=0)
    kutu("denizlik", (W[1] - W[0] - .002, d_ + .035, .032), (0, d_ / 2 - .0175, W[2] + .016), duz_mat("denizlik", hexd("#EFEDE7"), .28), pah=.005)
    yc = d_ - .05
    for x in (W[0] + .024, 0, W[1] - .024):
        kutu("kayit", (.048 if x else .062, .050, W[3] - W[2] - .032), (x, yc, (W[2] + W[3] + .032) / 2), bey, pah=.004)
    for z in (W[2] + .056, W[3] - .024):
        kutu("kayit", (W[1] - W[0] - .004, .042, .048), (0, yc, z), bey, pah=.004)
    kutu("kol", (.014, .03, .10), (.018, yc - .034, 1.52), pirinc(), pah=.004)

    # dışarıda zeytin dalları: pencereden görünen yeşil ve sol pencereden duvara düşen yaprak gölgesi
    orgu = yaprak_orgusu()
    orgu.materials.append(yaprak_mat())
    gr = duz_mat("govde", hexd("#8A7B66"), .8)
    if not maske:
        disari = yaprak_orgusu(.085, .012)
        disari.materials.append(yaprak_mat("#8CA172", "#B5C49C"))
        for k_, b, h in (((-1.05, 1.55, .35), 1.9, 11), ((.95, 1.9, .2), 2.1, 12), ((.1, 2.9, .1), 2.2, 13)):
            zeytin(k_, b, disari, gr, h, 5, 34)
        # arkada alçak, düzensiz bir çalı sırası: ufuk çizgisini kapatır, üstünde gök kalır
        cali = yaprak_orgusu(.12, .024)
        cali.materials.append(yaprak_mat("#7F9466", "#A6B78A"))
        for i, x in enumerate((-2.3, -1.45, -.62, .15, .92, 1.75, 2.5)):
            zeytin((x, 4.3 + .5 * (i % 2), -.45), 1.55 + .22 * ((i * 5) % 3), cali, gr, 31 + i, 7, 30)
        for k_, b, h in (((-2.95, -2.2, .7), 1.7, 21), ((-3.1, -3.3, .5), 1.7, 22)):
            zeytin(k_, b, disari, gr, h, 4, 26)
        kutu("bahce", (14, 5, .1), (0, 5.2, -.6), duz_mat("cim", hexd("#7F8F66"), .95), pah=0)
        kutu("cit", (14, .3, 1.7), (0, 6.2, .1), duz_mat("cit", hexd("#66764E"), .95), pah=0)

    # küvet ve pirinç batarya
    pm, KY = pirinc(), -.98
    kuvet((0, KY, 0), 1.70, .80, .60, duz_mat("emaye", hexd("#F4F3EF"), .16))
    for y, h in ((KY - .055, .80), (KY + .055, .80)):
        boru("ayak", [(-1.02, y, 0), (-1.02, y, h)], .0105, pm)
        silindir("roz", .036, .010, (-1.02, y, .005), mat=pm, pah=.003)
    kutu("govde", (.042, .19, .042), (-1.02, KY, .80), pm, pah=.012)
    boru("agiz", [(-1.02, KY, .82), (-1.02, KY, .93), (-.97, KY, .985), (-.86, KY, .985), (-.805, KY, .94), (-.80, KY, .87)], .0110, pm, yuvarla=1)
    for y in (KY - .115, KY + .115):
        silindir("vol", .022, .032, (-1.02, y, .80), (math.pi / 2, 0, 0), pm, pah=.005)
    silindir("el", .030, .015, (-1.03, KY - .02, 1.055), (math.radians(20), math.radians(50), 0), pm, pah=.004)
    boru("eltut", [(-1.04, KY - .02, 1.05), (-1.055, KY - .02, .90)], .0072, pm)
    boru("hortum", [(-1.055, KY - .02, .90), (-1.10, KY - .05, .62), (-1.12, KY - .02, .34), (-1.07, KY + .03, .54), (-1.02, KY + .02, .78)], .0056, pm, yuvarla=1)
    # küvet tepsisi: meşe tahta, fincan, mum
    me = mese("#C39A6B", "#99714A", "y")
    kutu("tepsi", (.17, .86, .018), (.36, KY, .612), me, pah=.006)
    ak = seramik("#F1EEE6", .4)
    torna("fincan", [(0, .004), (.022, .004), (.030, .014), (.037, .060), (.038, .072), (.034, .072), (.032, .058), (.025, .018), (0, .012)], (.35, KY - .16, .621), ak)
    silindir("mum", .030, .062, (.37, KY + .16, .652), mat=duz_mat("mum", hexd("#EFE7D6"), .6), pah=.004)

    # tabure, havlular, sabunluk
    tb, (TX, TY) = mese("#BE9464", "#946B43", "x"), (-1.55, -1.42)
    silindir("tabla", .175, .034, (TX, TY, .463), mat=tb, pah=.007)
    for i in range(3):
        a = i * 2.094 + .5
        boru("bacak", [(TX + .10 * math.cos(a), TY + .10 * math.sin(a), .45), (TX + .175 * math.cos(a), TY + .175 * math.sin(a), 0)], .0135, tb)
    for i, (r, g) in enumerate((("#F2EEE4", .0), ("#DAD6C6", .02), ("#F2EEE4", -.01))):
        minder("havlu", (.27 - i * .008, .20 - i * .006, .052), (TX + g * .4, TY + .01, .508 + i * .049), kumas(r, 300, .8), .023, don=(0, 0, .25 + g))

    # zeytin ağacı
    S = (1.52, -.62)
    torna("saksi", [(0, 0), (.135, 0), (.150, .012), (.178, .16), (.196, .31), (.205, .335), (.203, .350), (.188, .350), (.180, .330), (.165, .30), (0, .30)], (*S, 0), seramik("#E4DDCF", .8))
    silindir("toprak", .176, .02, (*S, .306), mat=duz_mat("toprak", hexd("#5B4A3B"), .95, kabarti=.5, doku=60), pah=0)
    zeytin((*S, .30), 1.30, orgu, gr, 7, 6, 30)

    # aplikler: pirinç kol, opal küre
    for x in (-1.20, 1.20):
        silindir("plaka", .046, .014, (x, -.007, 1.80), (math.pi / 2, 0, 0), pm, pah=.003)
        boru("kol", [(x, -.01, 1.80), (x, -.15, 1.80)], .008, pm)
        silindir("yuva", .024, .034, (x, -.15, 1.812), mat=pm, pah=.004)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.088, location=(x, -.15, 1.905), segments=64, ring_count=32)
        k_ = bpy.context.object
        k_.data.shade_smooth()
        k_.data.materials.append(isima("opal", (1, .80, .56, 1), 5.2) if gece else duz_mat("opal", hexd("#F7F4EC"), .22))
        if gece:
            k_.visible_shadow = k_.visible_diffuse = False
            l = bpy.data.lights.new("ampul", "POINT")
            l.energy, l.color, l.shadow_soft_size = 17, (1, .78, .52), .088
            o = bpy.data.objects.new("ampul", l)
            bpy.context.collection.objects.link(o)
            o.location = (x, -.15, 1.905)
            o.visible_camera = o.visible_glossy = False

    if gece:
        alan_isik((0, -2.3, TAVAN - .02), (0, -2.3, 0), (2.4, 2.4), 26, (1, .82, .60)).visible_glossy = False
    elif not maske:
        gunes((math.radians(69), 0, math.radians(-33)), 6.5, .011, (1, .90, .77))
        alan_isik((-X + .02, -2.58, 1.40), (.6, -.6, 1.0), (1.8, 1.8), 84, (.93, .97, 1))
        # arkadaki geniş pencere: yalnızca parlak sırda görünür
        pencere((-.95, -DERIN + .02, 1.62), (math.pi / 2, 0, 0), (1.5, 1.7), 190, goz=(3, 3), kayit=.10)
        alan_isik((.6, -DERIN + .1, 1.9), (0, 0, 1.0), (2.6, 1.4), 52, (1, .98, .95)).visible_glossy = False

    kamera(KAMERA["yer"], (KAMERA["yer"][0], 0, KAMERA["yer"][2]), odak=KAMERA["odak"], kaydir=KAMERA["kaydir"], dik=True)
    if maske:
        s.cycles.use_denoising = s.cycles.use_adaptive_sampling = False
        kara, isik = isima("kara", (0, 0, 0, 1)), {}
        if katman == "karsi":  # kameradan bakınca ayna, öbür ışınlara beyaz: aynanın karolu yüzeyi gördüğü yerler parlar
            d = Dugum("karsi")
            g, b, k, y = d.n("ShaderNodeBsdfAnisotropic"), d.n("ShaderNodeEmission"), d.n("ShaderNodeMixShader"), d.n("ShaderNodeLightPath")
            g.inputs["Color"].default_value, g.inputs["Roughness"].default_value = (1, 1, 1, 1), 0
            d.bag(y.outputs["Is Camera Ray"], k.inputs[0])
            d.bag(b.outputs[0], k.inputs[1])
            d.bag(g.outputs[0], k.inputs[2])
            d.bag(k.outputs[0], d.cikis.inputs[0])
            isik = {"duvar": d.mat, "zemin": d.mat}
        else:
            isik = {"duvar": isima("m1", (1, 0, 0, 1)), "zemin": isima("m2", (0, 1, 0, 1))}
        for o in bpy.data.objects:
            if o.type in ("MESH", "CURVE"):
                o.data.materials.clear()
                o.data.materials.append(isik.get(o.name.split(".")[0], kara))
    return s


# ——— Katmanları 8 bite çevir ———
def oku(yol):
    im = bpy.data.images.load(str(yol))
    w, h = im.size
    a = np.empty(w * h * 4, np.float32)
    im.pixels.foreach_get(a)
    return a.reshape(h, w, 4)[::-1, :, :3].copy()


def doldur(a, m):
    """Maskenin dışını komşu değerlerle doldurur; bulanık örneklemede eşya kenarı yansımaya sızmaz."""
    if min(a.shape[:2]) <= 2:
        return a * 0 + (a * m[..., None]).sum((0, 1)) / max(1e-6, m.sum())
    h, w = a.shape[0] // 2 * 2, a.shape[1] // 2 * 2
    p, q = (a * m[..., None])[:h, :w], m[:h, :w]
    k = lambda x: x[0::2, 0::2] + x[1::2, 0::2] + x[0::2, 1::2] + x[1::2, 1::2]
    t = k(q)
    alt = doldur(k(p) / np.maximum(t, 1e-6)[..., None], np.minimum(t, 1))
    ust = np.repeat(np.repeat(alt, 2, 0), 2, 1)
    tam = np.zeros_like(a)
    tam[:h, :w] = ust
    tam[h:], tam[:, w:] = tam[h - 1:h], tam[:, w - 1:w]
    return a * m[..., None] + tam * (1 - m[..., None])


def kodla(a, olcek):
    return (np.clip(a / olcek, 0, 1) ** (1 / 2.2) * 255 + .5).astype(np.uint8)


def bilgi(gen, yuk):
    """oda.js için kamera: görüntü konumundan bakış ışınına."""
    k = KAMERA
    return {"boyut": [gen, yuk], "kamera": list(k["yer"]), "yari": [18 / k["odak"], 18 / k["odak"] * yuk / gen], "kaydir": [k["kaydir"][0] * 36 / k["odak"], k["kaydir"][1] * 36 / k["odak"]],
            "sinir": round(1 - ufuk_(k, yuk / gen), 5),
            "duvar": [-EN / 2, 0, EN, TAVAN], "zemin": [-EN / 2, -2.4, EN, 2.4], "notr": NOTR, "olcek": OLCEK}


def calistir(cikti, hizli=False, katmanlar=KATMAN, ornek=None):
    import tempfile
    import time
    from pathlib import Path

    from PIL import Image
    gecici = Path(tempfile.gettempdir()) / ("tayland-oda-deneme" if hizli else "tayland-oda")
    gecici.mkdir(parents=True, exist_ok=True)
    cikti = gecici if hizli else cikti / "oda"
    cikti.mkdir(parents=True, exist_ok=True)
    gen, yuk = (640, 400) if hizli else BOYUT
    for k in katmanlar:
        t = time.time()
        yansi = k.endswith("yansi")  # yansımalar bulanık okunur, yarı boy yeter
        g, y = (gen // 2, yuk // 2) if yansi and not hizli else (gen, yuk)
        kur(k, g, y, ornek or (16 if hizli else 32 if k in ("maske", "karsi") else 64))
        render(gecici / f"{k}.exr")
        a = oku(gecici / f"{k}.exr")
        np.save(gecici / f"{k}.npy", a.astype(np.float32))
        if k in ("gun", "lamba"):
            Image.fromarray(kodla(a, OLCEK[k])).save(cikti / f"{k}.jpg", quality=95, subsampling=0, optimize=True)
        print(f"✓ oda/{k} {time.time() - t:.0f} sn", flush=True)
    if all((gecici / f"{k}.npy").exists() for k in KATMAN):
        birlestir(gecici, cikti, gen, yuk)


def birlestir(gecici, cikti, gen, yuk):
    """karsi katmanı maskenin mavi kanalına girer; yansımalar kenarları doldurulup küçültülür."""
    from PIL import Image
    m = np.clip(np.load(gecici / "maske.npy"), 0, 1)
    karsi = np.clip(np.load(gecici / "karsi.npy")[..., 0], 0, 1)
    for k in ("gunyansi", "lambayansi"):
        a = np.load(gecici / f"{k}.npy")
        h, w = a.shape[:2]
        # duvar ve zemin ayrı doldurulur ki birleştikleri yerde birbirine karışmasın
        kanal = [np.asarray(Image.fromarray((m[..., i] * 255).astype(np.uint8)).resize((w, h), Image.BOX), np.float32) / 255 for i in (0, 1)]
        dolu = [doldur(a, (c > .985).astype(np.float32)) for c in kanal]
        im = kodla(np.where(np.arange(h)[:, None, None] / h < ufuk_(KAMERA, yuk / gen), dolu[0], dolu[1]), OLCEK[k])
        Image.fromarray(im).resize(YANSI_BOYUT, Image.LANCZOS).save(cikti / f"{k}.jpg", quality=95, subsampling=0, optimize=True)
    cik = np.dstack([m[..., 0], m[..., 1], karsi])
    Image.fromarray((cik * 255 + .5).astype(np.uint8)).save(cikti / "maske.png", optimize=True)
    (cikti / "oda.json").write_text(json.dumps(bilgi(gen, yuk), indent=1) + "\n", encoding="utf-8")


def ufuk_(k, oran):
    """Duvarla zeminin birleştiği satır (0 üst, 1 alt)."""
    return .5 - (-k["yer"][2] / -k["yer"][1] - k["kaydir"][1] * 36 / k["odak"]) / (36 / k["odak"] * oran)
