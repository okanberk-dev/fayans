# -*- coding: utf-8 -*-
"""Dört mekân sahnesi: mutfak, banyo, giriş holü, yaşam alanı. render.py çağırır.

Hepsi aynı düzeni izler: tek nokta perspektif, solda gün ışığı, kireç badana, meşe ve
mat siyah/pirinç ayrıntı. Rengi karo taşır; eşya karonun ölçeğini gösterir.
Birim metre; x sağa, y derine, z yukarı. Kamera -y tarafından bakar.
"""
from karo import *  # noqa: F401,F403
from render import URUN, dose_urun

SAG, ARKA, SOL = (math.pi / 2, 0, -math.pi / 2), (math.pi / 2, 0, 0), (math.pi / 2, 0, math.pi / 2)


# ——— Ortak malzemeler ———
def siva(renk="#ECEAE3"):
    d = Dugum("siva")
    k = d.n("ShaderNodeTexCoord").outputs["Object"]
    a = hexd(renk)
    d.ver("Base Color", d.karistir(d.aralik(d.gurultu(k, 1.6, 4, .55), .3, .75, 0, .5), a, tuple(c * .93 for c in a[:3]) + (1,)))
    d.ver("Roughness", .9)
    n = d.kabartma(d.gurultu(k, 5, 5, .6), .16, .01)
    d.ver("Normal", d.kabartma(d.gurultu(k, 160, 3, .6), .12, .001, n))
    return d.mat


def mese(renk="#B98C5C", koyu="#8F6539", yon="x"):
    d = Dugum("mese")
    k = d.n("ShaderNodeTexCoord").outputs["Object"]
    m = d.n("ShaderNodeMapping")
    d.bag(k, m.inputs["Vector"])
    m.inputs["Scale"].default_value = {"x": (1.1, 16, 16), "y": (16, 1.1, 16), "z": (16, 16, 1.1)}[yon]
    nes = d.n("ShaderNodeObjectInfo")
    w = d.mat_("MULTIPLY", nes.outputs["Random"], 40)
    g = d.gurultu(m.outputs[0], 2.2, 6, .62, w)
    ince = d.gurultu(m.outputs[0], 14, 4, .6, w)
    r = d.karistir(d.aralik(g, .32, .70, 0, .85), hexd(renk), hexd(koyu))
    r = d.karistir(d.aralik(ince, .45, .75, 0, .35), r, hexd(koyu))
    d.ver("Base Color", r)
    d.ver("Roughness", .48)
    d.ver("Normal", d.kabartma(ince, .10, .001))
    return d.mat


def pirinc():
    return duz_mat("pirinc", hexd("#B08A4A"), .26, 1)


def siyah_metal():
    return duz_mat("siyah", hexd("#1D1E20"), .42, .4)


def kumas(renk, olcek=520, guc=.55):
    d = Dugum("kumas")
    k = d.n("ShaderNodeTexCoord").outputs["Object"]
    a = hexd(renk)
    d.ver("Base Color", d.karistir(d.aralik(d.gurultu(k, olcek * .4, 3, .6), .3, .7, 0, .35), a, tuple(c * .74 for c in a[:3]) + (1,)))
    d.ver("Roughness", .95)
    d.ver("Sheen Weight", .25)
    n = d.kabartma(d.gurultu(k, olcek, 2, .6), guc, .003)
    d.ver("Normal", d.kabartma(d.gurultu(k, 7, 2, .5), .35, .02, n))
    return d.mat


def seramik(renk, puruz=.35):
    d = Dugum("canak")
    k = d.n("ShaderNodeTexCoord").outputs["Object"]
    a = hexd(renk)
    d.ver("Base Color", d.karistir(d.aralik(d.gurultu(k, 22, 4, .6), .4, .75, 0, .3), a, tuple(c * .8 for c in a[:3]) + (1,)))
    d.ver("Roughness", puruz)
    d.ver("Normal", d.kabartma(d.gurultu(k, 60, 3, .5), .10, .002))
    return d.mat


def cam():
    d = Dugum("cam")
    d.ver("Base Color", (.94, .98, .97, 1))
    d.ver("Roughness", .0)
    d.ver("IOR", 1.45)
    d.ver("Transmission Weight", 1.0)
    # gölge ışınlarına saydam: cam arkasında karanlık leke bırakmaz
    yol = d.n("ShaderNodeLightPath")
    say = d.n("ShaderNodeBsdfTransparent")
    kar = d.n("ShaderNodeMixShader")
    d.bag(yol.outputs["Is Shadow Ray"], kar.inputs[0])
    d.bag(d.p.outputs[0], kar.inputs[1])
    d.bag(say.outputs[0], kar.inputs[2])
    d.bag(kar.outputs[0], d.cikis.inputs[0])
    return d.mat


def minder(ad, boyut, yer, mat, yuvarlak=.06, sisme=.0, don=(0, 0, 0)):
    o = kutu(ad, boyut, yer, mat, pah=yuvarlak, kesit=8, don=don)
    if sisme:
        s = o.modifiers.new("alt", "SUBSURF")
        s.levels = s.render_levels = 2
        c = o.modifiers.new("sis", "CAST")
        c.factor, c.cast_type = sisme, "SPHERE"
    return o


def dal(kok, yon, boy, mat, yaprak, r, tohum, yaprak_boy=.055, adet=16):
    """Vazodaki ince dal: eğri gövde + yapraklar."""
    rr = random.Random(tohum)
    p, n = Vector(kok), []
    y = Vector(yon).normalized()
    for i in range(9):
        n.append(tuple(p))
        y = (y + Vector((rr.gauss(0, .11), rr.gauss(0, .11), rr.gauss(0, .05) - .02 * i * .25))).normalized()
        p = p + y * boy / 8
    boru("dal", n, r, mat, yuvarla=1)
    for i in range(adet):
        t = .25 + .75 * i / adet
        a = Vector(n[min(7, int(t * 8))]).lerp(Vector(n[min(8, int(t * 8) + 1)]), t * 8 % 1)
        q = Euler((rr.uniform(-1.1, 1.1), rr.uniform(-1.0, 1.0), rr.uniform(0, 6.28)))
        b = yaprak_boy * rr.uniform(.7, 1.25)
        m = bpy.data.meshes.new("yaprak")
        g = b * .30
        m.from_pydata([(0, 0, 0), (-g * .8, b * .35, .003), (-g, b * .6, .006), (0, b * 1.05, .010), (g, b * .6, .006), (g * .8, b * .35, .003), (0, b * .5, -.003)], [],
                      [(0, 6, 1), (1, 6, 2), (2, 6, 3), (3, 6, 4), (4, 6, 5), (5, 6, 0)])
        m.shade_smooth()
        m.materials.append(yaprak)
        o = bpy.data.objects.new("yaprak", m)
        bpy.context.collection.objects.link(o)
        o.location, o.rotation_euler = a, q


def pencere_golgesi(x, y0, y1, z0, z1, mat, goz=(2, 3), kalinlik=.05):
    """Sol duvarda kayıtlı pencere açıklığı; güneş buradan girer. Duvarı da örer."""
    H, D0, D1 = 3.4, -6.0, 6.0
    t = .22
    kutu("sd1", (t, y0 - D0, H), (x - t / 2, (y0 + D0) / 2, H / 2), mat, pah=0)
    kutu("sd2", (t, D1 - y1, H), (x - t / 2, (y1 + D1) / 2, H / 2), mat, pah=0)
    kutu("sd3", (t, y1 - y0, z0), (x - t / 2, (y0 + y1) / 2, z0 / 2), mat, pah=0)
    kutu("sd4", (t, y1 - y0, H - z1), (x - t / 2, (y0 + y1) / 2, (H + z1) / 2), mat, pah=0)
    c = duz_mat("dograma", hexd("#F1F0EB"), .5)
    for i in range(goz[0] + 1):
        kutu("k", (kalinlik, kalinlik, z1 - z0), (x - t / 2, y0 + (y1 - y0) * i / goz[0], (z0 + z1) / 2), c, pah=.003)
    for j in range(goz[1] + 1):
        kutu("k", (kalinlik * .9, y1 - y0 - kalinlik * .4, kalinlik), (x - t / 2, (y0 + y1) / 2, z0 + (z1 - z0) * j / goz[1]), c, pah=.003)


# ——— Mutfak: Kobalt Sır + Damar Beyaz ———
def mutfak(gen, yuk, ornek):
    sahne_kur(gen, yuk, ornek, pozlama=.12)
    dunya((.86, .92, 1), .55)
    sv, me = siva("#EFEDE6"), mese()
    # zemin, arka duvar, sağ duvar, tavan
    dose_urun("white-vein", 5.6, 4.4, yer=(0, -1.9, 0), kaydir=(-.35, .02), derz_renk="#CFCFCB")
    kutu("arka", (6.4, .1, 3.4), (0, .35, 1.7), sv, pah=0)
    kutu("sag", (.1, 6, 3.4), (2.75, -2.6, 1.7), sv, pah=0)
    kutu("tavan", (6.4, 6, .1), (0, -2.6, 2.92), duz_mat("tavan", hexd("#F4F3EF"), .95), pah=0)
    pencere_golgesi(-2.45, -2.5, -.9, .95, 2.35, sv, (2, 2))
    # sırlı duvar: tezgâh üstünden rafa kadar, uçtan uca
    dose_urun("cobalt-glaze", 5.2, .92, yer=(.15, .291, 1.37), don=ARKA, kaydir=(.01, .003))
    # alt dolaplar
    dolap = duz_mat("dolap", hexd("#E7E3D8"), .42)
    kutu("govde", (5.2, .56, .74), (.15, .02, .49), duz_mat("ic", hexd("#CFCBBF"), .6), pah=0)
    kutu("baza", (5.2, .50, .12), (.15, .05, .06), duz_mat("baza", hexd("#2A2B2E"), .6), pah=0)
    gx, w = -2.45, .60
    for i in range(9):
        cx = gx + w * i + w / 2
        if i in (2, 5):  # çekmeceler meşe
            for z, h in ((.735, .20), (.51, .235), (.255, .255)):
                kutu("cek", (w - .006, .022, h), (cx, -.27, z), me, pah=.0015)
                kutu("kulp", (.16, .014, .010), (cx, -.292, z + h / 2 - .035), pirinc(), pah=.003)
        else:
            kutu("kap", (w - .006, .022, .71), (cx, -.27, .483), dolap, pah=.0015)
            for a, b in ((.0, .0),):
                kutu("cerceve", (w - .13, .006, .58), (cx, -.283, .483), duz_mat("dolap2", hexd("#DFDACD"), .45), pah=.002)
            silindir("dugme", .011, .022, (cx + (w / 2 - .035) * (1 if i % 2 else -1), -.297, .77), (math.pi / 2, 0, 0), pirinc(), pah=.003)
    # tezgâh
    kutu("tezgah", (5.24, .64, .04), (.15, -.01, .885), baski_mat("white-vein", 1.9, .30, kaydir=False, kabarti=.0, ton=.0, ayna=.5, masif=True), pah=.003)
    # raf ve üstündekiler
    kutu("raf", (3.5, .24, .036), (.55, .17, 1.855), me, pah=.003)
    for x in (-.95, .55, 2.05):
        kutu("konsol", (.022, .20, .022), (x, .19, 1.826), pirinc(), pah=.003)
    kase = [(0, .004), (.030, .004), (.034, .010), (.060, .030), (.084, .062), (.090, .078), (.086, .078), (.078, .060), (.055, .034), (.0, .020)]
    ak, ks, kb = seramik("#EFEBE1"), seramik("#C46A48", .6), seramik("#2140B0", .14)
    for i in range(3):
        torna("kase", kase, (-.62, .16, 1.873 + i * .024), ak)
    torna("kase", [(r * .78, z * .8) for r, z in kase], (-.62, .16, 1.945), kb)
    testi = [(0, .0), (.050, .0), (.060, .012), (.078, .075), (.080, .125), (.062, .185), (.036, .225), (.032, .260), (.042, .285), (.038, .285), (.028, .258), (.030, .22), (0, .2)]
    torna("testi", testi, (-.22, .17, 1.873), ks)
    torna("testi", [(r * .82, z * .72) for r, z in testi], (.02, .15, 1.873), ak)
    for i in range(6):
        silindir("tabak", .118, .008, (.62, .16, 1.878 + i * .0115), mat=ak, pah=.003)
    for i, h in enumerate((.17, .14, .11)):
        silindir("kavanoz", .043, h, (1.02 + i * .115, .16, 1.873 + h / 2), mat=seramik(("#D9D2C2", "#1F2226", "#EFEBE1")[i], .5), pah=.006)
    torna("vazo", [(r * 1.05, z * .95) for r, z in testi], (1.72, .16, 1.873), seramik("#1F2226", .55))
    # tezgâh üstü: evye bataryası, tahta, limonlar
    pm = pirinc()
    boru("batarya", [(-.35, .20, .905), (-.35, .20, 1.17), (-.35, .17, 1.245), (-.35, .08, 1.265), (-.35, -.005, 1.245), (-.35, -.02, 1.185)], .0115, pm, yuvarla=1)
    silindir("tab", .026, .02, (-.35, .20, .915), mat=pm)
    boru("kol", [(-.35, .20, .985), (-.27, .20, 1.005)], .006, pm)
    kutu("evye", (.62, .40, .012), (-.35, -.02, .9022), duz_mat("evye", hexd("#C9C6BC"), .25), pah=.004)
    kutu("evyeic", (.56, .34, .013), (-.35, -.02, .9026), duz_mat("evyeic", hexd("#6E6C66"), .35), pah=.02)
    kutu("tahta", (.30, .024, .42), (.86, .235, 1.115), mese("#A87748", "#7C5228", "z"), pah=.008, don=(-.13, 0, 0))
    kutu("tahta2", (.23, .020, .31), (1.02, .195, 1.058), mese("#C79E6E", "#9A7142", "z"), pah=.008, don=(-.17, 0, 0))
    torna("kase", [(r * 1.55, z * 1.35) for r, z in kase], (1.62, .02, .905), ak)
    li = duz_mat("limon", hexd("#E3B02F"), .45, kabarti=.25, doku=160)
    for a, b, c in ((-.05, .0, .985), (.045, .03, .985), (.02, -.055, .985), (.0, .01, 1.035)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.036, location=(1.62 + a, .02 + b, c), segments=32, ring_count=16)
        o = bpy.context.object
        o.scale, o.rotation_euler = (1.22, 1, 1), (a * 9, b * 9, c * 7)
        o.data.shade_smooth()
        o.data.materials.append(li)
    torna("bardak", testi, (-1.5, .10, .905), ak)
    yp, dl = duz_mat("yaprak", hexd("#5F7350"), .55), duz_mat("dal", hexd("#5A4632"), .7)
    for i, y in enumerate(((-.30, -.08, 1), (.05, -.12, 1), (.34, -.02, 1), (-.08, .0, 1))):
        dal((-1.5, .10, 1.15), y, .40 + .05 * i, dl, yp, .0026, 20 + i, .062, 18)
    # sarkıt
    for x in (.0, 1.25):
        torna("sarkit", [(.018, .20), (.022, .17), (.05, .13), (.115, .05), (.150, .0), (.146, .0), (.110, .046), (.046, .122), (.0, .15)], (x, -1.02, 2.02), seramik("#1F2226", .4))
        boru("kablo", [(x, -1.02, 2.2), (x, -1.02, 2.9)], .0025, siyah_metal())
    gunes((math.radians(52), 0, math.radians(-63)), 5.2, .010)
    alan_isik((-2.35, -1.7, 1.7), (1, .3, 1.0), (1.5, 1.4), 62, (.93, .97, 1))
    alan_isik((.4, -4.6, 2.5), (0, 0, 1.1), (3.2, 1.6), 52, (1, .97, .93))
    kamera((.10, -4.25, 1.38), (.10, 0, 1.38), odak=35, kaydir=(0, -.055), dik=True)


# ——— Banyo: Zümrüt Sır + Mıcır Açık ———
def banyo(gen, yuk, ornek):
    sahne_kur(gen, yuk, ornek, pozlama=.18)
    dunya((.88, .93, 1), .5)
    sv, pm = siva("#EDEBE4"), pirinc()
    dose_urun("light-speckle", 4.6, 4.4, yer=(0, -1.75, 0), kaydir=(-.1, .02))
    H = 2.75
    # arka duvar: dikey zümrüt, sağa dönüp nişli duvara bağlanır
    def nis(cx, cy):
        return not (.62 < cx < 1.13 and .02 - 1.375 + 1.02 < cy < -1.375 + 1.35)
    dose_urun("emerald-glaze", 3.5, H, yer=(.35, .45, H / 2), don=ARKA, kaydir=(.0, .0))
    dose_urun("emerald-glaze", 2.0, H, yer=(1.75, -.55, H / 2), don=(math.pi / 2, 0, -math.pi / 2), kaydir=(.0, .0), tohum=5)
    kutu("arka2", (4.8, .1, 3.2), (0, .52, 1.6), sv, pah=0)
    kutu("sag2", (.1, 6, 3.2), (1.83, -2.4, 1.6), sv, pah=0)
    kutu("tavan", (6, 6, .1), (0, -2.4, H + .05), duz_mat("tavan", hexd("#F4F3EF"), .95), pah=0)
    pencere_golgesi(-2.05, -2.35, -1.0, 1.15, 2.35, sv, (2, 2))
    # duvar önü oturma çıkıntısı (karo kaplı değil; terrazzo tabla)
    mic = baski_mat("speckle", .8, .42, kaydir=False, kabarti=0, ton=0, ayna=.5, masif=True)
    kutu("ban", (1.35, .36, .42), (1.05, .25, .21), mic, pah=.004)
    # duş: tavandan pirinç tepe, kumanda, el duşu
    boru("kol", [(.42, .43, 2.20), (.42, .10, 2.20)], .011, pm)
    silindir("tepe", .135, .012, (.42, .06, 2.175), mat=pm, pah=.004)
    silindir("tepe2", .018, .03, (.42, .06, 2.195), mat=pm)
    silindir("roz", .034, .012, (.42, .44, 2.20), (math.pi / 2, 0, 0), pm)
    boru("ray", [(.42, .415, 1.02), (.42, .415, 2.20)], .009, pm)
    kutu("karma", (.26, .045, .040), (.42, .405, 1.06), pm, pah=.012)
    for x in (.30, .54):
        silindir("vol", .024, .05, (x, .395, 1.06), (0, math.pi / 2, 0), pm, pah=.004)
    silindir("el", .038, .018, (.55, .35, 1.62), (math.radians(68), 0, .4), pm, pah=.005)
    boru("eltut", [(.55, .36, 1.61), (.545, .39, 1.45)], .009, pm)
    boru("hortum", [(.545, .39, 1.45), (.60, .37, 1.15), (.56, .36, .80), (.46, .37, .86), (.42, .39, 1.03)], .0065, pm, yuvarla=1)
    # cam panel
    kutu("cam", (.010, 1.05, 2.10), (-.36, -.075, 1.05), cam(), pah=.001)
    kutu("camtut", (.022, .03, 2.10), (-.36, .435, 1.05), pm, pah=.002)
    boru("gergi", [(-.36, -.55, 2.08), (1.70, -.55, 2.08)], .007, pm)
    # lavabo: asma terrazzo tezgâh, çanak, ayna
    kutu("tezgah", (.92, .46, .09), (-1.24, .215, .84), mic, pah=.004)
    torna("canak", [(0, .012), (.10, .012), (.155, .030), (.185, .085), (.190, .125), (.182, .125), (.172, .085), (.140, .042), (.0, .030)], (-1.24, .20, .885), seramik("#F4F2EC", .18))
    boru("lb", [(-1.24, .455, 1.12), (-1.24, .30, 1.12), (-1.24, .285, 1.09)], .011, pm)
    silindir("lbr", .026, .012, (-1.24, .452, 1.12), (math.pi / 2, 0, 0), pm)
    for x in (-1.36, -1.12):
        silindir("lbv", .019, .045, (x, .43, 1.12), (math.pi / 2, 0, 0), pm, pah=.004)
    silindir("ayna", .36, .016, (-1.24, .425, 1.66), (math.pi / 2, 0, 0), duz_mat("ayna", (.93, .94, .94, 1), .015, 1), pah=.002, dilim=128)
    silindir("aynac", .368, .014, (-1.24, .432, 1.66), (math.pi / 2, 0, 0), pm, pah=.003, dilim=128)
    # havlu, tabure, sabunluk, dal
    hv = kumas("#E9E3D6", 300, .8)
    minder("havlu", (.36, .24, .07), (1.02, .24, .455), hv, .028)
    minder("havlu", (.34, .23, .06), (1.03, .24, .52), kumas("#C4694A", 300, .8), .026)
    me = mese("#B88856", "#8C6034", "x")
    silindir("tab", .165, .035, (-.02 - .72, -.62, .455), mat=me, pah=.006)
    for i in range(3):
        a = i * 2.094 + .5
        boru("bacak", [(-.74 + .10 * math.cos(a), -.62 + .10 * math.sin(a), .44), (-.74 + .165 * math.cos(a), -.62 + .165 * math.sin(a), .0)], .013, me)
    silindir("sise", .032, .15, (-.79, -.60, .55), mat=seramik("#1F2226", .5), pah=.008)
    silindir("sise2", .008, .05, (-.79, -.60, .645), mat=pm)
    minder("sabun", (.085, .055, .028), (-.68, -.66, .487), duz_mat("sabun", hexd("#D8C7A4"), .5), .012)
    vz = [(0, 0), (.045, 0), (.062, .02), (.070, .08), (.050, .14), (.022, .175), (.020, .20), (.026, .21), (.022, .21), (.015, .19), (0, .17)]
    torna("vazo", vz, (-.92, .27, .885), seramik("#EFEBE1", .5))
    yp, dl = duz_mat("yaprak", hexd("#64784F"), .55), duz_mat("dal", hexd("#5A4632"), .7)
    for i, y in enumerate(((.10, -.05, 1), (.30, -.03, 1), (-.12, -.06, 1))):
        dal((-.92, .27, 1.08), y, .34 + .05 * i, dl, yp, .0022, 40 + i, .050, 15)
    gunes((math.radians(56), 0, math.radians(-60)), 4.6, .012)
    alan_isik((-1.98, -1.7, 1.8), (.8, .4, 1.1), (1.3, 1.2), 54, (.93, .97, 1))
    alan_isik((0, -4.2, 2.3), (0, 0, 1.1), (2.6, 1.6), 44, (1, .97, .93))
    kamera((-.12, -4.05, 1.34), (-.12, 0, 1.34), odak=35, kaydir=(0, -.03), dik=True)


# ——— Giriş holü: Pergel + Toprak ———
def giris(gen, yuk, ornek):
    sahne_kur(gen, yuk, ornek, pozlama=.10)
    dunya((.90, .94, 1), .5, gorunen=1.25)
    sv = siva("#F0EEE7")
    W, D = 3.20, 5.2
    a = .202
    # ortada 9×20 karoluk Pergel halısı; pişmiş toprak aynı ızgarayı kapıya ve duvarlara taşır
    pg, orta = 4.5 * a, -1.97
    dose_urun("compass", 9 * a, 20 * a, yer=(0, orta, 0), kaydir=(.001, .001))
    dose_urun("terra", 17 * a, 32 * a, yer=(0, orta, 0), derz=.002, derin=.0024, kaydir=(.001, .001), tohum=3,
              sec=lambda cx, cy: abs(cx) > pg or abs(cy) > 10 * a)
    # duvarlar ve lambri
    kutu("arka", (W + 1, .1, 3.3), (0, .72, 1.65), sv, pah=0)
    kutu("sag", (.1, 7, 3.3), (W / 2 + .05, -2.4, 1.65), sv, pah=0)
    kutu("tavan", (W + 2, 7, .1), (0, -2.4, 2.98), duz_mat("tavan", hexd("#F5F4F0"), .95), pah=0)
    pencere_golgesi(-W / 2, -2.75, -1.35, .75, 2.45, sv, (2, 3))
    by = duz_mat("supurge", hexd("#F3F1EB"), .45)
    kutu("sup", (W, .022, .14), (0, .66, .07), by, pah=.004)
    kutu("sup", (.022, 6, .14), (W / 2 - .011, -2.3, .07), by, pah=.004)
    kutu("sup", (.022, 6, .14), (-W / 2 + .011, -2.3, .07), by, pah=.004)
    # kapı: kobalta çalan koyu mavi, üstü camlı
    kap = duz_mat("kapi", hexd("#1D3079"), .34)
    kutu("kasa", (1.12, .10, 2.42), (0, .665, 1.21), by, pah=.004)
    kutu("kapi", (.94, .05, 2.28), (0, .615, 1.14), kap, pah=.003)
    for z, h in ((.42, .56), (1.02, .44)):
        for x in (-.215, .215):
            kutu("tabla", (.33, .012, h), (x, .586, z), kap, pah=.006)
            kutu("tabla2", (.25, .012, h - .08), (x, .578, z), kap, pah=.005)
    isik = Dugum("buzlu")
    isik.ver("Base Color", (.9, .95, 1, 1))
    isik.ver("Roughness", .3)
    isik.ver("Emission Color", (.90, .95, 1, 1))
    isik.ver("Emission Strength", 1.25)
    for x in (-.215, .215):
        kutu("cam", (.33, .012, .78), (x, .588, 1.78), isik.mat, pah=.002)
        kutu("cc", (.014, .02, .78), (x, .580, 1.78), kap, pah=.002)
    pm = pirinc()
    silindir("tok", .030, .03, (.405, .575, 1.05), (math.pi / 2, 0, 0), pm, pah=.004)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.030, location=(.405, .530, 1.05), segments=48, ring_count=24)
    bpy.context.object.data.shade_smooth()
    bpy.context.object.data.materials.append(pm)
    kutu("mektup", (.26, .010, .050), (0, .584, 1.285), pm, pah=.003)
    # sağda sıra, askı, şapka; solda vazo
    me = mese()
    kutu("sira", (.36, 1.35, .045), (W / 2 - .20, -.70, .455), me, pah=.006)
    for y in (-1.27, -.13):
        kutu("ay", (.30, .045, .43), (W / 2 - .20, y, .217), me, pah=.004)
    minder("mind", (.32, .52, .055), (W / 2 - .20, -.95, .50), kumas("#D9D0BD"), .024)
    kutu("aski", (.024, 1.35, .10), (W / 2 - .013, -.70, 1.62), me, pah=.004)
    for i in range(5):
        y = -.70 - .54 + i * .27
        silindir("askid", .013, .075, (W / 2 - .06, y, 1.62), (0, math.pi / 2, 0), me, pah=.004)
    sp = kumas("#CDB588", 700, .7)
    torna("sapka", [(0, .10), (.055, .102), (.082, .090), (.092, .03), (.098, .008), (.185, .0), (.187, .003), (.100, .014), (.0, .09)], (W / 2 - .085, -.43, 1.60), sp, don=(0, math.radians(-82), 0))
    boru("canta", [(W / 2 - .085, -1.02, 1.62), (W / 2 - .08, -1.10, 1.30), (W / 2 - .08, -1.16, 1.12)], .006, duz_mat("sap", hexd("#7A4A2B"), .5), yuvarla=1)
    boru("canta", [(W / 2 - .085, -.94, 1.62), (W / 2 - .08, -.86, 1.30), (W / 2 - .08, -.80, 1.12)], .006, duz_mat("sap", hexd("#7A4A2B"), .5), yuvarla=1)
    minder("cantag", (.075, .40, .34), (W / 2 - .085, -.98, .97), kumas("#C9BFA9", 260, .7), .03)
    for y, r in ((-.33, 0), (-.44, .06)):
        minder("ayakkabi", (.27, .092, .075), (W / 2 - .22, y, .045), duz_mat("deri", hexd("#5B3522"), .42), .032, don=(0, 0, r))
    vz = [(0, 0), (.11, 0), (.135, .03), (.175, .18), (.170, .30), (.115, .42), (.075, .47), (.070, .52), (.085, .545), (.078, .545), (.060, .51), (.062, .46), (0, .40)]
    torna("kup", vz, (-W / 2 + .30, .30, 0), seramik("#C46A48", .72))
    yp, dl = duz_mat("yaprak", hexd("#66774F"), .55), duz_mat("dal", hexd("#5A4632"), .7)
    for i, y in enumerate(((.10, -.18, 1), (.28, -.10, 1), (-.02, -.05, 1), (.16, .02, 1), (.34, -.28, 1))):
        dal((-W / 2 + .30, .30, .50), y, .95 + .07 * i, dl, yp, .005, 60 + i, .105, 22)
    # sarkıt lamba
    torna("sarkit", [(.02, .22), (.03, .20), (.10, .17), (.16, .10), (.175, .02), (.165, -.02), (.158, -.02), (.166, .02), (.15, .095), (.0, .18)], (0, -1.55, 2.32), seramik("#F1EEE6", .3))
    boru("kablo", [(0, -1.55, 2.5), (0, -1.55, 2.95)], .003, siyah_metal())
    gunes((math.radians(50), 0, math.radians(-68)), 4.4, .010)
    alan_isik((-W / 2 + .06, -2.05, 1.6), (.6, 0, .6), (1.3, 1.6), 58, (.93, .97, 1))
    alan_isik((0, -5.0, 2.6), (0, -.5, .6), (2.4, 1.4), 50, (1, .97, .93))
    kamera((0, -5.05, 1.55), (0, 0, 1.55), odak=33, kaydir=(0, -.145), dik=True)


# ——— Yaşam alanı: Traverten Kum + Antrasit ———
def yasam(gen, yuk, ornek):
    sahne_kur(gen, yuk, ornek, pozlama=.12)
    dunya((.90, .94, 1), .42)
    sv = siva("#EFECE4")
    dose_urun("anthracite", 6.4, 4.8, karo=(1.20, .60), yer=(0, -1.9, 0), kaydir=(-.3, .0), derz_renk="#2F3033")
    dose_urun("travertine-sand", 5.6, 3.0, yer=(.3, .45, 1.5), don=ARKA, kaydir=(-.45, .0))
    kutu("sag", (.1, 6, 3.3), (2.95, -2.2, 1.65), sv, pah=0)
    kutu("tavan", (8, 7, .1), (0, -2.4, 3.02), duz_mat("tavan", hexd("#F5F4F0"), .95), pah=0)
    pencere_golgesi(-2.5, -2.5, -.35, .12, 2.55, sv, (2, 2))
    # alçak koltuk: gövde, sırt, minder
    ku, me = kumas("#E6DFD0", 260, .9), mese("#7A5230", "#4E3119")
    X = .62
    kutu("kaide", (2.10, .86, .05), (X, -.30, .115), me, pah=.006)
    for x in (X - .95, X + .95):
        for y in (-.62, .02):
            kutu("ayak", (.05, .05, .09), (x, y, .045), me, pah=.004)
    minder("alt", (2.14, .92, .20), (X, -.30, .235), ku, .07)
    minder("sirt", (2.14, .24, .52), (X, .04, .50), ku, .09)
    for x in (X - .52, X + .52):
        minder("otur", (1.03, .68, .16), (x, -.40, .385), ku, .065)
    for x, r, m in ((X - .70, .10, kumas("#C1694A", 300, .8)), (X + .66, -.13, kumas("#2B448F", 300, .7))):
        minder("yastik", (.47, .20, .45), (x, -.13, .66), m, .05, sisme=.30, don=(-.34, r, r * .8))
    # sehpa: traverten silindir + pişmiş toprak kâse
    tv = baski_mat("travertine", .9, .45, kaydir=False, kabarti=.05, ton=0, ayna=.4, masif=True)
    silindir("sehpa", .36, .30, (-.78, -.98, .15), mat=tv, pah=.008, dilim=128)
    kase = [(0, .004), (.045, .004), (.052, .012), (.095, .040), (.140, .078), (.150, .092), (.144, .092), (.130, .076), (.088, .046), (.0, .028)]
    torna("kase", kase, (-.72, -1.02, .30), seramik("#2140B0", .14))
    kutu("kitap", (.27, .20, .026), (-.90, -.86, .313), duz_mat("kitap", hexd("#E9E4D8"), .7), pah=.002, don=(0, 0, .28))
    kutu("kitap", (.24, .18, .022), (-.90, -.86, .337), duz_mat("kitap2", hexd("#B25A3C"), .7), pah=.002, don=(0, 0, .12))
    # yerde küp vazo ve dallar
    vz = [(0, 0), (.10, 0), (.125, .03), (.165, .20), (.155, .34), (.095, .46), (.055, .52), (.052, .57), (.066, .595), (.060, .595), (.042, .56), (.044, .51), (0, .45)]
    torna("kup", vz, (-1.55, .06, 0), seramik("#22252A", .62))
    yp, dl = duz_mat("yaprak", hexd("#6B7A52"), .55), duz_mat("dal", hexd("#4E3B2A"), .7)
    for i, y in enumerate(((-.22, -.10, 1), (.10, -.14, 1), (.34, -.06, 1), (.0, .02, 1), (.52, -.12, 1), (-.40, -.02, 1))):
        dal((-1.55, .06, .55), y, 1.05 + .06 * i, dl, yp, .0055, 80 + i, .115, 24)
    # ayaklı lamba
    sm = siyah_metal()
    silindir("taban", .15, .022, (2.10, -.02, .011), mat=sm, pah=.005)
    boru("govde", [(2.10, -.02, .02), (2.10, -.02, 1.55)], .009, sm)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.135, location=(2.10, -.02, 1.67), segments=64, ring_count=32)
    k = Dugum("kure")
    k.ver("Base Color", (1, .96, .9, 1))
    k.ver("Emission Color", (1, .84, .64, 1))
    k.ver("Emission Strength", 2.1)
    bpy.context.object.data.shade_smooth()
    bpy.context.object.data.materials.append(k.mat)
    gunes((math.radians(57), 0, math.radians(-57)), 5.0, .010)
    alan_isik((-2.4, -1.5, 1.5), (.8, .3, 1.0), (2.0, 2.2), 66, (.94, .97, 1))
    alan_isik((.4, -4.8, 2.6), (.2, 0, .9), (3.2, 1.6), 46, (1, .97, .93))
    kamera((.12, -4.75, 1.32), (.12, 0, 1.32), odak=33, kaydir=(0, -.072), dik=True)


# ——— Aynı karo, üç derz: tek duvar, soldan sağa açık, koyu gri, siyah ———
def derz(gen, yuk, ornek):
    sahne_kur(gen, yuk, ornek)
    dunya((.93, .95, 1), .50)
    a, g = .1025, 1.23
    h = g * yuk / gen
    for i, r in enumerate(("#EDEBE4", "#6E7177", "#17181A")):
        dose_urun("cobalt-glaze", 4 * a, h * 1.1, yer=((i - 1) * 4 * a, 0, 0), kaydir=(.00125, -.02), derz_renk=r, tohum=21 + i)
    kamera((0, 0, 3.6), (0, 0, 0), odak=36 * 3.6 / (12 * a))
    pencere((-.40, .34, 3.6), (0, 0, 0), (.62, .60), 12, goz=(2, 2))
    pencere((.62, .20, 3.6), (0, 0, 0), (.40, .46), 5, goz=(1, 2))
    alan_isik((-1.7, 1.5, 1.6), (0, 0, 0), (1, 1), 62, (1, .97, .93))


# ——— 404: duvarda yeri boş kalan karo ———
def eksik(gen, yuk, ornek):
    sahne_kur(gen, yuk, ornek)
    dunya((.93, .95, 1), .46)
    a, g = .1025, 12 * .1025
    h = g * yuk / gen
    bosluk = (3.5 * a, -.5 * a)
    dose_urun("cobalt-glaze", g * 1.02, h * 1.1, kaydir=(g * .01 + .00125, (h * .55) % a - a + .00125), taban=False,
              sec=lambda x, y: abs(x - bosluk[0]) > .06 or abs(y - bosluk[1]) > .06)
    dm, y_ = derz_mat(hexd("#DEDCD5")), a / 2  # derz, boşluğun çevresinde dört parça
    for x0, x1, y0, y1 in ((-1, bosluk[0] - y_, -1, 1), (bosluk[0] + y_, 1, -1, 1), (bosluk[0] - y_, bosluk[0] + y_, bosluk[1] + y_, 1), (bosluk[0] - y_, bosluk[0] + y_, -1, bosluk[1] - y_)):
        duzlem("derz", x1 - x0, y1 - y0, ((x0 + x1) / 2, (y0 + y1) / 2, -.0016), mat=dm)
    # boşlukta taraklanmış yapıştırıcı
    d = Dugum("yapistirici")
    k = d.n("ShaderNodeTexCoord").outputs["Object"]
    w = d.n("ShaderNodeTexWave", wave_type="BANDS", bands_direction="Y", wave_profile="SIN")
    d.bag(k, w.inputs["Vector"])
    w.inputs["Scale"].default_value, w.inputs["Distortion"].default_value, w.inputs["Detail"].default_value = 42, .7, 2
    d.ver("Base Color", d.karistir(d.aralik(d.gurultu(k, 60, 3), .3, .7, 0, .5), hexd("#BDB9AF"), hexd("#A39F95")))
    d.ver("Roughness", .95)
    d.ver("Normal", d.kabartma(d.gurultu(k, 700, 2), .3, .0004, d.kabartma(w.outputs[1], 1.0, .0030)))
    duzlem("yap", .118, .118, (bosluk[0], bosluk[1], -.0066), mat=d.mat)
    kamera((0, 0, 3.6), (0, 0, 0), odak=36 * 3.6 / g)
    pencere((-.36, .24, 3.6), (0, 0, 0), (.62, .60), 11, goz=(2, 2))
    alan_isik((-1.5, 1.6, 1.3), (0, 0, 0), (.8, .8), 62, (1, .97, .93))


SAHNE = {"kitchen": mutfak, "bathroom": banyo, "hallway": giris, "living-room": yasam, "derz": derz, "eksik": eksik}
OLCU = {"derz": (2400, 1000), "eksik": (2000, 1000)}
