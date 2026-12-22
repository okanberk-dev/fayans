#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Karo yüzeylerini (doku haritalarını) üretir → dokular/*.jpg

Gerçek ürün fotoğrafları gelene kadar ürünleri temsil eden özgün yüzeylerdir.
Hepsi kenarlardan kesintisiz tekrar eder; önizleyici her karoya bu yüzeyin
başka bir parçasını verir, böylece karolar birbirinin aynısı görünmez.

    pip install numpy pillow
    python3 site/gorsel/dokular.py            # hepsi
    python3 site/gorsel/dokular.py damar-beyaz micir
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HEDEF = Path(__file__).resolve().parents[2] / "dokular"
N = 2048  # üretim boyutu
CIKTI = 1600  # kaydedilen boyut

KOBALT = (33, 64, 176)
IS = (22, 24, 28)
KREM = (238, 235, 226)


def gurultu(tohum, beta=2.6, esnet=(1.0, 1.0), alt=1.0, ust=None, n=N):
    """Kenarlardan kesintisiz tekrar eden 1/f gürültüsü (0 ortalama, 1 standart sapma)."""
    r = np.random.default_rng(tohum)
    fy = np.fft.fftfreq(n)[:, None] * n * esnet[1]
    fx = np.fft.rfftfreq(n)[None, :] * n * esnet[0]
    f = np.hypot(fx, fy)
    f[0, 0] = 1
    genlik = f ** (-beta / 2)
    genlik[f < alt] = 0
    if ust:
        genlik *= np.exp(-(f / ust) ** 2)
    faz = np.exp(2j * np.pi * r.random(genlik.shape)) * r.normal(1, .25, genlik.shape)
    g = np.fft.irfft2(genlik * faz, s=(n, n))
    return (g - g.mean()) / g.std()


def izgara(n=N):
    a = (np.arange(n) + .5) / n
    return np.meshgrid(a, a)


def yumusak(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def karistir(renk, hedef, m):
    return renk + (np.asarray(hedef, float) - renk) * m[..., None]


def damar(tohum, yon, salinim, genislik, kesik=.0, sert=1.0, puruz=1.0):
    """Yönlü mermer damarı: kapalı halka çizmeyen, kalınlığı ve gücü yol boyunca değişen çizgiler."""
    x, y = izgara()
    a, b = yon
    kaba, orta, ince = gurultu(tohum, 6.0), gurultu(tohum + 1, 5.2, alt=4), gurultu(tohum + 2, 4.2, alt=14)
    f = a * x + b * y + salinim * (.52 * kaba + .085 * orta + .015 * puruz * ince) + tohum * .137
    uzak = np.abs((f % 1) - .5)
    w = genislik * np.exp(.8 * gurultu(tohum + 3, 4.4, alt=3))
    guc = yumusak(kesik - .7, kesik + .7, gurultu(tohum + 4, 4.6, alt=2))
    return np.exp(-(uzak / w) ** sert) * guc


def damar_beyaz():
    taban = np.ones((N, N, 3)) * (243, 243, 240)
    taban += gurultu(11, 4.0)[..., None] * np.array([1.8, 1.6, 1.2])
    ana = damar(100, (1, 1), .36, .0080, -.55, 1.05, 1.4)
    hale = damar(100, (1, 1), .36, .070, -.55, 1.25, 1.4)
    es = damar(120, (1, 2), .34, .0042, -.1, 1.0, 1.6)
    ikinci = damar(140, (2, 1), .36, .0036, .15, 1.0, 1.8)
    kil = damar(180, (3, 2), .34, .0020, .2, 1.0, 1.6)
    capraz = damar(220, (2, -1), .30, .0022, .55, 1.0, 1.6)
    duman = hale * (.55 + .45 * yumusak(-1.2, 1.2, gurultu(31, 3.6, alt=3)))
    duman += .35 * yumusak(.6, 2.4, gurultu(32, 4.4, alt=2))
    taban = karistir(taban, (200, 203, 207), np.clip(duman, 0, 1) * .58)
    taban = karistir(taban, (112, 118, 127), ana * .80)
    taban = karistir(taban, (136, 141, 148), es * .62)
    taban = karistir(taban, (150, 154, 160), ikinci * .58)
    taban = karistir(taban, (172, 175, 179), np.maximum(kil * .55, capraz * .55))
    taban = karistir(taban, (190, 172, 140), hale * yumusak(.7, 1.9, gurultu(33, 4.2, alt=2)) * .42)
    return taban + gurultu(12, .6, alt=60)[..., None] * .5


def damar_gece():
    taban = np.ones((N, N, 3)) * (21, 22, 25)
    taban += gurultu(41, 3.4)[..., None] * np.array([1.8, 1.9, 2.3])
    ana = damar(300, (1, 1), .38, .0036, -.45, .85, 1.4)
    hale = damar(300, (1, 1), .38, .024, -.45, 1.2, 1.4)
    es = damar(320, (1, 2), .36, .0019, -.1, .85, 1.5)
    ikinci = damar(340, (2, 1), .36, .0014, .05, .9, 1.7)
    capraz = damar(380, (2, -1), .36, .0014, .3, .9, 1.7)
    kil = damar(420, (4, 3), .36, .0009, .2, .9, 2.6)
    taban = karistir(taban, (66, 68, 74), hale * .34)
    taban = karistir(taban, (236, 234, 228), ana * .94)
    taban = karistir(taban, (214, 213, 208), es * .8)
    taban = karistir(taban, (200, 200, 197), ikinci * .72)
    taban = karistir(taban, (190, 190, 188), capraz * .66)
    taban = karistir(taban, (140, 141, 144), kil * .42)
    return taban


def micir():
    s = 2
    n = N * s
    r = np.random.default_rng(7)
    taban = np.ones((N, N, 3)) * (236, 233, 225)
    taban += gurultu(51, 2.2, alt=3)[..., None] * 1.6 + gurultu(52, .5, alt=80)[..., None] * 1.3
    im = Image.fromarray(np.clip(taban, 0, 255).astype("uint8")).resize((n, n), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    renkler = [((44, 47, 52), 20), ((126, 129, 131), 22), ((172, 171, 165), 20), ((205, 193, 168), 18),
               ((178, 88, 56), 11), (KOBALT, 9)]
    havuz = [c for c, a in renkler for _ in range(a)]
    kutu = 48
    dolu = np.zeros((n // kutu, n // kutu), bool)

    def parca(cx, cy, cap, renk):
        k = r.integers(4, 7)
        aci = np.sort(r.random(k) * 2 * np.pi)
        if np.max(np.diff(np.append(aci, aci[0] + 2 * np.pi))) > 2.7:
            aci = np.linspace(0, 2 * np.pi, k, endpoint=False) + r.normal(0, .25, k)
        bas = r.uniform(.55, 1.0)
        don = r.random() * np.pi
        px = np.cos(aci) * cap * r.uniform(.72, 1.05, k)
        py = np.sin(aci) * cap * bas * r.uniform(.72, 1.05, k)
        X, Y = px * np.cos(don) - py * np.sin(don), px * np.sin(don) + py * np.cos(don)
        ton = np.array(renk) + r.normal(0, 7)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                if -cap * 2 < cx + ox < n + cap * 2 and -cap * 2 < cy + oy < n + cap * 2:
                    d.polygon([(cx + ox + a, cy + oy + b) for a, b in zip(X, Y)], fill=tuple(int(np.clip(t, 0, 255)) for t in ton))

    def yerlestir(adet, alt_, ust_, bosluk):
        g = dolu.shape[0]
        for _ in range(adet):
            for _dene in range(30):
                cx, cy = r.random(2) * n
                cap = r.uniform(alt_, ust_) * s
                m = int(np.ceil((cap + bosluk * s) / kutu))
                ix, iy = int(cx // kutu), int(cy // kutu)
                ii = [(iy + a) % g for a in range(-m, m + 1)]
                jj = [(ix + a) % g for a in range(-m, m + 1)]
                if not dolu[np.ix_(ii, jj)].any():
                    m2 = max(0, int(round(cap / kutu)))
                    dolu[np.ix_([(iy + a) % g for a in range(-m2, m2 + 1)], [(ix + a) % g for a in range(-m2, m2 + 1)])] = True
                    parca(cx, cy, cap, havuz[r.integers(len(havuz))])
                    break

    yerlestir(120, 34, 58, 10)
    yerlestir(420, 17, 30, 5)
    yerlestir(1300, 7, 14, 2)
    for _ in range(5200):
        cx, cy = r.random(2) * n
        parca(cx, cy, r.uniform(1.6, 4.2) * s, havuz[r.integers(len(havuz))])
    a = np.asarray(im.resize((N, N), Image.LANCZOS), float)
    return a + gurultu(53, 1.4, alt=20)[..., None] * 1.6


def beton():
    a = np.ones((N, N, 3)) * (158, 158, 154)
    a += gurultu(61, 3.0)[..., None] * 5.2 + gurultu(62, 2.2, alt=6)[..., None] * 3.0
    a += gurultu(63, 2.0, (.35, 1.6), alt=8)[..., None] * 1.8
    a += gurultu(64, .7, alt=60)[..., None] * 2.4
    r = np.random.default_rng(65)
    m = Image.new("L", (N, N), 0)
    d = ImageDraw.Draw(m)
    for _ in range(210):
        x, y = r.random(2) * N
        c = r.exponential(1.5) + 1.0
        for ox in (-N, 0, N):
            for oy in (-N, 0, N):
                d.ellipse((x + ox - c, y + oy - c * .8, x + ox + c, y + oy + c * .8), fill=int(r.uniform(90, 200)))
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(.8)), float) / 255
    a = karistir(a, (104, 104, 101), m)
    return a


def antrasit():
    a = np.ones((N, N, 3)) * (60, 62, 67)
    a += gurultu(71, 3.2, (.8, 1.2))[..., None] * 3.0 + gurultu(72, 2.4, (.75, 1.25), alt=8)[..., None] * 2.6
    a += gurultu(73, .9, alt=40)[..., None] * 2.6
    c = np.maximum(damar(700, (1, 2), .30, .0013, .45, 1.0, 2.0), .7 * damar(720, (3, -1), .30, .0011, .6, 1.0, 2.4))
    a = karistir(a, (44, 45, 49), yumusak(.5, 2.4, gurultu(74, 3.4, alt=3)) * .4)
    return karistir(a, (128, 131, 137), c * .42)


def traverten():
    x, y = izgara()
    kay = .016 * gurultu(81, 6.0, (1.2, .8)) + .0032 * gurultu(82, 4.6, (1, 1), alt=6)
    r = np.random.default_rng(83)

    def katman(tohum, beta, alt_):
        rr = np.random.default_rng(tohum)
        f = np.fft.rfftfreq(4096) * 4096
        f[0] = 1
        g = f ** (-beta / 2)
        g[f < alt_] = 0
        s = np.fft.irfft(g * np.exp(2j * np.pi * rr.random(f.shape)), 4096)
        s = (s - s.mean()) / s.std()
        idx = ((y + kay) % 1) * 4096
        i0 = idx.astype(int) % 4096
        t = idx - np.floor(idx)
        return s[i0] * (1 - t) + s[(i0 + 1) % 4096] * t

    kalin, ince = katman(84, 2.0, 3), katman(85, 1.3, 24)
    t = .55 + .17 * kalin + .10 * ince + .07 * gurultu(86, 3.4, (1.8, .7), alt=3)
    t = np.clip(t, 0, 1)
    ac, orta, koyu = np.array((230, 219, 199.)), np.array((216, 200, 174.)), np.array((192, 170, 139.))
    a = np.where(t[..., None] > .5, orta + (ac - orta) * ((t[..., None] - .5) * 2), koyu + (orta - koyu) * (t[..., None] * 2))
    m = Image.new("L", (N, N), 0)
    d = ImageDraw.Draw(m)
    for _ in range(26):  # gözenekler katmanlar boyunca kümelenir
        y0 = r.random() * N
        for _ in range(r.integers(8, 26)):
            x0, yy = r.random() * N, y0 + r.normal(0, 9)
            u, k = r.exponential(9) + 3, r.uniform(.9, 2.6)
            ton = int(r.uniform(70, 190))
            for ox in (-N, 0, N):
                for oy in (-N, 0, N):
                    d.ellipse((x0 + ox - u, yy + oy - k, x0 + ox + u, yy + oy + k), fill=ton)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(1.0)), float) / 255
    a = karistir(a, (150, 126, 96), m * .8)
    return a + gurultu(87, .8, alt=50)[..., None] * 1.3


def terrakota():
    a = np.ones((N, N, 3)) * (186, 100, 68)
    b = gurultu(91, 2.8)
    a += b[..., None] * np.array([7, 5.6, 4.4]) + gurultu(92, 2.0, alt=8)[..., None] * np.array([4, 3.4, 2.8])
    a += gurultu(93, .7, alt=70)[..., None] * 3
    a = karistir(a, (216, 150, 116), yumusak(.7, 2.8, gurultu(94, 3.8, alt=3)) * .42)
    a = karistir(a, (142, 70, 48), yumusak(.7, 2.8, gurultu(95, 3.8, alt=4)) * .42)
    r = np.random.default_rng(96)
    m = Image.new("L", (N, N), 0)
    d = ImageDraw.Draw(m)
    for _ in range(320):
        x, y = r.random(2) * N
        c = r.exponential(1.2) + .7
        d.ellipse((x - c, y - c, x + c, y + c), fill=int(r.uniform(60, 190)))
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(.8)), float) / 255
    return karistir(a, (96, 46, 34), m * .8)


def pergel():
    """2×2 karo: köşelerde çeyrek daireler, ortada eşkenar dörtgen."""
    s = 2
    n = N * s
    k = n // 2
    zemin = np.ones((N, N, 3)) * KREM
    zemin += gurultu(101, 2.6, alt=2)[..., None] * 2.2 + gurultu(102, .8, alt=60)[..., None] * 1.4
    katman = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(katman)

    def daire(cx, cy, r_, renk):
        d.ellipse((cx - r_, cy - r_, cx + r_, cy + r_), fill=renk)

    for i in range(3):
        for j in range(3):
            daire(i * k, j * k, k * .305, KOBALT + (255,))
            daire(i * k, j * k, k * .262, KREM + (255,))
            daire(i * k, j * k, k * .234, KOBALT + (255,))
    for i in range(2):
        for j in range(2):
            cx, cy = i * k + k / 2, j * k + k / 2
            for r_, renk in ((.222, IS), (.128, KREM)):
                q = k * r_
                d.polygon([(cx, cy - q), (cx + q, cy), (cx, cy + q), (cx - q, cy)], fill=renk + (255,))
            daire(cx, cy, k * .05, KOBALT + (255,))
    katman = katman.resize((N, N), Image.LANCZOS)
    rgba = np.asarray(katman, float)
    m = rgba[..., 3] / 255 * (.985 - .03 * yumusak(.8, 2.6, gurultu(103, 1.8, alt=6)))
    boya = rgba[..., :3] + gurultu(104, 2.4, alt=3)[..., None] * 3.2 + gurultu(105, .8, alt=60)[..., None] * 1.6
    return zemin * (1 - m[..., None]) + boya * m[..., None]


# Sırlı karolar için önizleyici ve render, rengi yordamla üretir; bu dosyalar düz sır örneğidir.
def sir(tohum, renk, koyu, acik):
    def uret():
        a = np.ones((N, N, 3)) * renk
        g = gurultu(tohum, 5.0) * .75 + gurultu(tohum + 1, 4.2, alt=5) * .45
        a = karistir(a, koyu, yumusak(.2, 2.6, g) * .75)
        a = karistir(a, acik, yumusak(.2, 2.6, -g) * .6)
        return a + gurultu(tohum + 2, 1.2, alt=30)[..., None] * 1.0
    return uret


def mozaik():
    r = np.random.default_rng(121)
    adet, h = 12, N / 12
    derz = h * .075
    palet = [((20, 40, 112), 22), ((33, 64, 176), 30), ((58, 98, 206), 22), ((108, 152, 224), 14), ((170, 200, 238), 8), ((226, 234, 244), 4)]
    havuz = [c for c, a in palet for _ in range(a)]
    im = Image.new("RGB", (N, N), (206, 205, 199))
    d = ImageDraw.Draw(im)
    for i in range(adet):
        for j in range(adet):
            c = np.array(havuz[r.integers(len(havuz))]) + r.normal(0, 5)
            d.rounded_rectangle((i * h + derz / 2, j * h + derz / 2, (i + 1) * h - derz / 2, (j + 1) * h - derz / 2), h * .05,
                                fill=tuple(int(np.clip(t, 0, 255)) for t in c))
    return np.asarray(im, float) + gurultu(122, 2.6, alt=6)[..., None] * 2.4


DOKULAR = {
    "white-vein": damar_beyaz, "night-vein": damar_gece, "speckle": micir, "concrete": beton, "anthracite": antrasit,
    "travertine": traverten, "terracotta": terrakota, "compass": pergel, "mosaic": mozaik,
    "cobalt-glaze": sir(131, (33, 62, 172), (17, 36, 118), (62, 98, 212)),
    "emerald-glaze": sir(141, (16, 92, 68), (7, 54, 42), (44, 134, 100)),
    "chalk-glaze": sir(151, (240, 237, 230), (232, 229, 223), (247, 245, 240)),
}


def uret(ad):
    a = np.clip(DOKULAR[ad](), 0, 255).astype("uint8")
    HEDEF.mkdir(exist_ok=True)
    Image.fromarray(a).resize((CIKTI, CIKTI), Image.LANCZOS).save(HEDEF / f"{ad}.jpg", quality=90, subsampling=0, optimize=True)
    return ad


if __name__ == "__main__":
    adlar = sys.argv[1:] or list(DOKULAR)
    with ProcessPoolExecutor(4) as h:
        for ad in h.map(uret, adlar):
            print("✓", ad)
