# -*- coding: utf-8 -*-
"""Blender (Cycles) ile karo döşeme yardımcıları. Birim: metre. render.py kullanır."""
import math
import random
from pathlib import Path

import bpy
from mathutils import Euler, Vector

KOK = Path(__file__).resolve().parents[2]
DOKULAR = KOK / "dokular"


def dogrusal(r, g, b, a=1.0):
    """sRGB 0–255 → sahne doğrusal."""
    def f(c):
        c /= 255
        return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
    return (f(r), f(g), f(b), a)


def hexd(h):
    h = h.lstrip("#")
    return dogrusal(*(int(h[i:i + 2], 16) for i in (0, 2, 4)))


# ——— Sahne ———
def sahne_kur(gen, yuk, ornek=64, pozlama=0.0, sicrama=8):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = ornek
    s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = .015
    s.cycles.use_denoising = True
    s.cycles.denoiser = "OPENIMAGEDENOISE"
    s.cycles.max_bounces = sicrama
    s.cycles.diffuse_bounces = 5
    s.cycles.glossy_bounces = 4
    s.cycles.caustics_reflective = False
    s.cycles.caustics_refractive = False
    s.cycles.sample_clamp_indirect = 6
    s.render.resolution_x, s.render.resolution_y = gen, yuk
    s.render.resolution_percentage = 100
    s.view_settings.view_transform = "Khronos PBR Neutral"  # ürün rengine sadık ton eşleme
    s.view_settings.exposure = pozlama
    s.render.image_settings.file_format = "PNG"
    s.render.threads_mode = "AUTO"
    return s


def dunya(renk=(1, 1, 1), guc=.35, gorunen=None):
    """Ortam ışığı. gorunen: pencereden bakınca görülen gökyüzünün parlaklığı (odayı aydınlatmaz)."""
    w = bpy.data.worlds.new("dunya")
    bpy.context.scene.world = w
    w.use_nodes = True
    t = w.node_tree
    b = t.nodes.get("Background") or t.nodes.new("ShaderNodeBackground")
    b.inputs[0].default_value = (*renk, 1)
    b.inputs[1].default_value = guc
    if gorunen:
        g, k, y = t.nodes.new("ShaderNodeBackground"), t.nodes.new("ShaderNodeMixShader"), t.nodes.new("ShaderNodeLightPath")
        g.inputs[0].default_value, g.inputs[1].default_value = (.97, .985, 1, 1), gorunen
        t.links.new(y.outputs["Is Camera Ray"], k.inputs[0])
        t.links.new(b.outputs[0], k.inputs[1])
        t.links.new(g.outputs[0], k.inputs[2])
        t.links.new(k.outputs[0], (t.nodes.get("World Output") or t.nodes.new("ShaderNodeOutputWorld")).inputs[0])


def kamera(yer, hedef, odak=50, kaydir=(0, 0), dik=False, netlik=None, f=2.8):
    c = bpy.data.cameras.new("kamera")
    o = bpy.data.objects.new("kamera", c)
    bpy.context.collection.objects.link(o)
    o.location = yer
    if dik:  # mimari çekim: düşeyler düz kalır, kadraj kaydırılır
        yon = Vector(hedef) - Vector(yer)
        o.rotation_euler = Euler((math.pi / 2, 0, math.atan2(-yon.x, yon.y)))
    else:
        o.rotation_euler = (Vector(hedef) - Vector(yer)).to_track_quat("-Z", "Y").to_euler()
    c.lens = odak
    c.shift_x, c.shift_y = kaydir
    if netlik:
        c.dof.use_dof = True
        c.dof.focus_distance = netlik
        c.dof.aperture_fstop = f
    bpy.context.scene.camera = o
    return o


def alan_isik(yer, hedef, boyut, guc, renk=(1, 1, 1), kamera_gorur=False):
    l = bpy.data.lights.new("alan", "AREA")
    l.shape = "RECTANGLE"
    l.size, l.size_y = boyut
    l.energy = guc
    l.color = renk
    o = bpy.data.objects.new("alan", l)
    bpy.context.collection.objects.link(o)
    o.location = yer
    o.rotation_euler = (Vector(hedef) - Vector(yer)).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = kamera_gorur
    return o


def pencere(merkez, don, boyut, guc, goz=(2, 2), kayit=.12, renk=(1, .985, .96), yaygin=False):
    """Kayıtlı pencere: parlak sırda bölünmüş pencere yansıması bırakır. yaygin=False → yalnızca yansımada görünür.
    don: Euler; (0, 0, 0) iken pencere -z'ye bakar ve kenarları eksenlere paraleldir."""
    q = Euler(don).to_quaternion()
    gw, gh = boyut[0] / goz[0], boyut[1] / goz[1]
    for i in range(goz[0]):
        for j in range(goz[1]):
            yer = Vector(merkez) + q @ Vector(((i + .5) * gw - boyut[0] / 2, (j + .5) * gh - boyut[1] / 2, 0))
            o = alan_isik(yer, yer + q @ Vector((0, 0, -1)), (gw * (1 - kayit), gh * (1 - kayit)), guc / (goz[0] * goz[1]), renk)
            o.rotation_euler = q.to_euler()
            o.visible_diffuse = yaygin


def gunes(aci, guc, yumusak=.012, renk=(1, .93, .84)):
    l = bpy.data.lights.new("gunes", "SUN")
    l.energy, l.angle, l.color = guc, yumusak, renk
    o = bpy.data.objects.new("gunes", l)
    bpy.context.collection.objects.link(o)
    o.rotation_euler = aci
    return o


# ——— Geometri ———
def kutu(ad, boyut, yer=(0, 0, 0), mat=None, pah=.002, kesit=3, don=(0, 0, 0)):
    """Kenarları kırılmış kutu; yer = merkez."""
    x, y, z = (b / 2 for b in boyut)
    m = bpy.data.meshes.new(ad)
    m.from_pydata([(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)], [],
                  [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    o = bpy.data.objects.new(ad, m)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler = yer, don
    if pah:
        b = o.modifiers.new("pah", "BEVEL")
        b.width, b.segments, b.limit_method = pah, kesit, "NONE"
        b.harden_normals = False
        m.shade_smooth()
        n = o.modifiers.new("normal", "WEIGHTED_NORMAL")
        n.keep_sharp = True
    if mat:
        m.materials.append(mat)
    return o


def duzlem(ad, gen, yuk, yer=(0, 0, 0), don=(0, 0, 0), mat=None):
    m = bpy.data.meshes.new(ad)
    m.from_pydata([(-gen / 2, -yuk / 2, 0), (gen / 2, -yuk / 2, 0), (gen / 2, yuk / 2, 0), (-gen / 2, yuk / 2, 0)], [], [(0, 1, 2, 3)])
    u = m.uv_layers.new(name="uv")
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
        u.data[i].uv = c
    o = bpy.data.objects.new(ad, m)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler = yer, don
    if mat:
        m.materials.append(mat)
    return o


def silindir(ad, r, h, yer=(0, 0, 0), don=(0, 0, 0), mat=None, dilim=64, pah=.0015):
    bpy.ops.mesh.primitive_cylinder_add(vertices=dilim, radius=r, depth=h, location=yer, rotation=don)
    o = bpy.context.object
    o.name = ad
    if pah:
        b = o.modifiers.new("pah", "BEVEL")
        b.width, b.segments, b.limit_method, b.angle_limit = pah, 3, "ANGLE", math.radians(40)
    o.data.shade_smooth()
    n = o.modifiers.new("normal", "WEIGHTED_NORMAL")
    n.keep_sharp = True
    if mat:
        o.data.materials.append(mat)
    return o


def torna(ad, profil, yer=(0, 0, 0), mat=None, dilim=96, don=(0, 0, 0)):
    """Profili z ekseni çevresinde döndürür: vazo, kase, lamba…"""
    v, f = [], []
    n = len(profil)
    for i in range(dilim):
        a = 2 * math.pi * i / dilim
        v += [(r * math.cos(a), r * math.sin(a), z) for r, z in profil]
    for i in range(dilim):
        for j in range(n - 1):
            a, b = i * n + j, ((i + 1) % dilim) * n + j
            f.append((a, b, b + 1, a + 1))
    m = bpy.data.meshes.new(ad)
    m.from_pydata(v, [], f)
    m.shade_smooth()
    o = bpy.data.objects.new(ad, m)
    bpy.context.collection.objects.link(o)
    o.location, o.rotation_euler = yer, don
    s = o.modifiers.new("yumusat", "SUBSURF")
    s.levels = s.render_levels = 1
    if mat:
        m.materials.append(mat)
    return o


def boru(ad, noktalar, r, mat=None, yuvarla=.0):
    c = bpy.data.curves.new(ad, "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution, c.use_fill_caps = "3D", r, 8, True
    sp = c.splines.new("BEZIER" if yuvarla else "POLY")
    if yuvarla:
        sp.bezier_points.add(len(noktalar) - 1)
        for p, k in zip(sp.bezier_points, noktalar):
            p.co = k
            p.handle_left_type = p.handle_right_type = "AUTO"
    else:
        sp.points.add(len(noktalar) - 1)
        for p, k in zip(sp.points, noktalar):
            p.co = (*k, 1)
    o = bpy.data.objects.new(ad, c)
    bpy.context.collection.objects.link(o)
    if mat:
        c.materials.append(mat)
    return o


# ——— Malzemeler ———
class Dugum:
    """Kısa düğüm kurucu."""

    def __init__(self, ad):
        self.mat = bpy.data.materials.new(ad)
        self.mat.use_nodes = True
        self.t = self.mat.node_tree
        for n in list(self.t.nodes):
            self.t.nodes.remove(n)
        self.cikis = self.n("ShaderNodeOutputMaterial")
        self.p = self.n("ShaderNodeBsdfPrincipled")
        self.bag(self.p.outputs[0], self.cikis.inputs[0])

    def n(self, tur, **k):
        d = self.t.nodes.new(tur)
        for a, v in k.items():
            setattr(d, a, v)
        return d

    def bag(self, a, b):
        self.t.links.new(a, b)

    def ver(self, girdi, v):
        i = self.p.inputs[girdi]
        if hasattr(v, "links"):
            self.bag(v, i)
        else:
            i.default_value = v

    def mat_(self, islem, a, b=None, c=None, kirp=False):
        d = self.n("ShaderNodeMath", operation=islem, use_clamp=kirp)
        for i, v in enumerate((a, b, c)):
            if v is None:
                continue
            if hasattr(v, "links"):
                self.bag(v, d.inputs[i])
            else:
                d.inputs[i].default_value = v
        return d.outputs[0]

    def aralik(self, v, a, b, c, d_):
        d = self.n("ShaderNodeMapRange", interpolation_type="SMOOTHSTEP", clamp=True)
        self.bag(v, d.inputs[0])
        for i, x in enumerate((a, b, c, d_)):
            d.inputs[i + 1].default_value = x
        return d.outputs[0]

    def karistir(self, oran, a, b, tur="MIX"):
        d = self.n("ShaderNodeMix", data_type="RGBA", blend_type=tur)
        for i, v in ((0, oran), (6, a), (7, b)):
            if hasattr(v, "links"):
                self.bag(v, d.inputs[i])
            else:
                d.inputs[i].default_value = v
        return d.outputs[2]

    def gurultu(self, konum, olcek, detay=3, puruz=.5, w=None):
        d = self.n("ShaderNodeTexNoise", noise_dimensions="4D" if w is not None else "3D")
        self.bag(konum, d.inputs["Vector"])
        d.inputs["Scale"].default_value = olcek
        d.inputs["Detail"].default_value = detay
        d.inputs["Roughness"].default_value = puruz
        if w is not None:
            self.bag(w, d.inputs["W"])
        return d.outputs[0]

    def kabartma(self, yukseklik, guc, mesafe, normal=None):
        d = self.n("ShaderNodeBump")
        d.inputs["Strength"].default_value = guc
        d.inputs["Distance"].default_value = mesafe
        self.bag(yukseklik, d.inputs["Height"])
        if normal is not None:
            self.bag(normal, d.inputs["Normal"])
        return d.outputs[0]


def duz_mat(ad, renk, puruz=.6, metal=0, doku=None, kabarti=0):
    d = Dugum(ad)
    d.ver("Base Color", renk)
    d.ver("Roughness", puruz)
    d.ver("Metallic", metal)
    if kabarti:
        k = d.n("ShaderNodeTexCoord").outputs["Object"]
        d.ver("Normal", d.kabartma(d.gurultu(k, doku or 40, 4, .6), kabarti, .002))
    return d.mat


def derz_mat(renk):
    d = Dugum("derz")
    k = d.n("ShaderNodeTexCoord").outputs["Object"]
    g = d.gurultu(k, 900, 3, .6)
    d.ver("Base Color", d.karistir(d.aralik(d.gurultu(k, 14, 3), .3, .7, 0, .22), renk, tuple(c * .72 for c in renk[:3]) + (1,)))
    d.ver("Roughness", .95)
    d.ver("Normal", d.kabartma(g, .35, .0006))
    return d.mat


def sir_mat(taban, koyu, acik, *, cogul=None, dalga=1.0, puruz=.055, golge=1.0):
    """Sırlı yüzey: karodan karoya ton farkı, kenarda incelen sır, dalgalı parlaklık."""
    d = Dugum("sir")
    kon = d.n("ShaderNodeTexCoord")
    nes = d.n("ShaderNodeObjectInfo")
    w = d.mat_("MULTIPLY", nes.outputs["Random"], 137.0)
    o = kon.outputs["Object"]
    # karodan karoya ton
    if cogul:
        rmp = d.n("ShaderNodeValToRGB")
        rmp.color_ramp.interpolation = "CONSTANT"
        el = rmp.color_ramp.elements
        yer = 0
        for i, (r, a) in enumerate(cogul):
            if i < 2:
                el[i].position, el[i].color = yer, r
            else:
                x = el.new(yer)
                x.color = r
            yer += a
        d.bag(nes.outputs["Random"], rmp.inputs[0])
        renk = rmp.outputs[0]
        renk = d.karistir(d.aralik(d.gurultu(o, 26, 3, .5, w), .35, .75, 0, .28), renk, (.0, .0, .02, 1), "MIX")
    else:
        rast2 = d.mat_("FRACT", d.mat_("MULTIPLY", nes.outputs["Random"], 53.17))
        renk = d.karistir(d.mat_("MULTIPLY", d.mat_("POWER", nes.outputs["Random"], 1.6), .62), taban, koyu)
        renk = d.karistir(d.mat_("MULTIPLY", d.mat_("POWER", rast2, 2.2), .42), renk, acik)
        renk = d.karistir(d.aralik(d.gurultu(o, 9, 1.5, .4, w), .42, .78, 0, .55), renk, acik)
        renk = d.karistir(d.aralik(d.gurultu(o, 14, 1.5, .4, d.mat_("ADD", w, 40)), .46, .80, 0, .55 * golge), renk, koyu)
    # kenar: sır pahın üstünde incelir, altındaki gövde rengi açılır
    ay = d.n("ShaderNodeSeparateXYZ")
    d.bag(kon.outputs["Generated"], ay.inputs[0])
    kx = d.mat_("ABSOLUTE", d.mat_("SUBTRACT", ay.outputs[0], .5))
    ky = d.mat_("ABSOLUTE", d.mat_("SUBTRACT", ay.outputs[1], .5))
    kenar = d.mat_("ADD", d.mat_("MAXIMUM", kx, ky), d.mat_("MULTIPLY", d.mat_("SUBTRACT", d.gurultu(o, 60, 2, .5, w), .5), .03))
    renk = d.karistir(d.aralik(kenar, .36, .486, 0, .55 * golge), renk, koyu)
    renk = d.karistir(d.aralik(kenar, .482, .5, 0, .55), renk, acik)
    d.ver("Base Color", renk)
    d.ver("Roughness", d.aralik(d.gurultu(o, 70, 3, .5, w), .3, .8, puruz * .7, puruz * 1.9))
    d.ver("IOR", 1.52)
    n = d.kabartma(d.gurultu(o, 13, 2, .45, w), .55 * dalga, .0042)
    n = d.kabartma(d.gurultu(o, 48, 2, .5, w), .30 * dalga, .0011, n)
    d.ver("Normal", n)
    return d.mat


def baski_mat(doku, levha, puruz=.5, *, kaydir=True, kabarti=.12, parlak=False, ton=.10, ayna=.32, masif=False):
    """Dijital baskılı porselen / çimento karo: her karo levhanın başka bir parçasını taşır.
    masif=True → doku her yüze ayrı oturur (tezgâh, sehpa gibi hacimler)."""
    d = Dugum("baski-" + doku)
    kon, nes = d.n("ShaderNodeTexCoord"), d.n("ShaderNodeObjectInfo")
    hrt = d.n("ShaderNodeMapping")
    d.bag(kon.outputs["Object"], hrt.inputs["Vector"])
    hrt.inputs["Scale"].default_value = (1 / levha, 1 / levha, 1 / levha if masif else 1)
    if kaydir:
        d.bag(nes.outputs["Color"], hrt.inputs["Location"])
    else:
        hrt.inputs["Location"].default_value = (.25, .25, 0)
    im = d.n("ShaderNodeTexImage")
    im.image = bpy.data.images.load(str(DOKULAR / f"{doku}.jpg"), check_existing=True)
    im.interpolation = "Cubic"
    if masif:
        im.projection, im.projection_blend = "BOX", .15
    d.bag(hrt.outputs[0], im.inputs[0])
    renk = im.outputs[0]
    parla = d.n("ShaderNodeHueSaturation")
    ayr = d.n("ShaderNodeSeparateColor")
    d.bag(nes.outputs["Color"], ayr.inputs[0])
    d.bag(d.aralik(ayr.outputs[2], 0, 1, 1 - ton, 1 + ton * .35), parla.inputs["Value"])
    d.bag(renk, parla.inputs["Color"])
    d.ver("Base Color", parla.outputs[0])
    if not parlak:
        d.ver("Specular IOR Level", ayna)
    gri = d.n("ShaderNodeRGBToBW")
    d.bag(renk, gri.inputs[0])
    if parlak:
        d.ver("Roughness", puruz)
        d.ver("IOR", 1.54)
        d.ver("Normal", d.kabartma(d.gurultu(kon.outputs["Object"], 3, 2, .4), .04, .003))
    else:
        d.ver("Roughness", d.aralik(gri.outputs[0], 0, 1, puruz + .06, puruz - .06))
        d.ver("Normal", d.kabartma(d.mat_("ADD", gri.outputs[0], d.mat_("MULTIPLY", d.gurultu(kon.outputs["Object"], 420, 3, .6), .35)), kabarti, .0012))
    return d.mat


# ——— Döşeme ———
def dose(gen, yuk, karo, derz, mat, *, kalin=.009, desen="duz", yer=(0, 0, 0), don=(0, 0, 0), derz_renk="#D9D7D0", egim=.0, dondur=False,
         pah=.0012, tohum=1, kaydir=(0, 0), sec=None, taban=True, derin=None):
    """gen×yuk (m) yüzeyi karoyla kaplar; yüzey +z'ye bakar, sonra yer/don ile yerleşir. sec(cx, cy) → karo konsun mu."""
    r = random.Random(tohum)
    ust = bpy.data.objects.new("dose", None)
    bpy.context.collection.objects.link(ust)
    kw, kh = karo
    orn = kutu("karo", (kw, kh, kalin), mat=None, pah=pah, kesit=3)
    bpy.context.view_layer.update()
    mesh = bpy.data.meshes.new_from_object(orn.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(orn)
    mesh.materials.append(mat)
    ax, ay = kw + derz, kh + derz
    sut, sat = int(gen / ax) + 3, int(yuk / ay) + 3
    z = derin if derin is not None else min(.0016, kalin * .3)  # derzin karo yüzeyinden derinliği
    for j in range(-1, sat):
        kay = {"duz": 0, "sasirtmali": (j % 2) * ax / 2, "ucte": (j % 3) * ax / 3}[desen]
        for i in range(-1, sut):
            cx = -gen / 2 + kaydir[0] + i * ax + kw / 2 - kay
            cy = -yuk / 2 + kaydir[1] + j * ay + kh / 2
            if cx - kw / 2 > gen / 2 or cx + kw / 2 < -gen / 2 or cy - kh / 2 > yuk / 2 or cy + kh / 2 < -yuk / 2:
                continue
            if sec and not sec(cx, cy):
                continue
            o = bpy.data.objects.new("k", mesh)
            bpy.context.collection.objects.link(o)
            o.parent = ust
            o.color = ((i * .382 + j * .236 + r.random() * .12) % 1, (i * .271 + j * .618 + r.random() * .12) % 1, r.random(), 1)
            dz = r.gauss(0, .00018) if egim else 0
            kx, ky = (min(max(r.gauss(0, 1), -1.8), 1.8) * egim * .001 for _ in (kh, kw))  # egim: köşe oynaması (mm)
            oran = min(1, (z * .72 + dz) / max(1e-9, abs(kx) + abs(ky)))  # en alçak köşe derzin üstünde kalsın
            ex, ey = kx * oran / (kh / 2), ky * oran / (kw / 2)
            o.location = (cx, cy, -kalin / 2 + dz)
            o.rotation_euler = (ex, ey, (r.randrange(4) * math.pi / 2 if dondur else 0) + (r.gauss(0, .0016) * min(1, .1 / max(kw, kh)) if egim else 0))
    if taban:
        t = duzlem("derz", gen, yuk, (0, 0, -z), mat=derz_mat(hexd(derz_renk)))
        t.parent = ust
    ust.location, ust.rotation_euler = yer, don
    return ust


def render(yol):
    s = bpy.context.scene
    s.render.filepath = str(yol)
    bpy.ops.render.render(write_still=True)
