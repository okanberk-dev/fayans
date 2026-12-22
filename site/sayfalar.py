# -*- coding: utf-8 -*-
"""Sayfa şablonları. Her işlev bir ya da daha çok sayfa üretir; metinler icerik.py'de durur."""
import json
import math
import re

import icerik as I
import sema as S
from cizim import derz_kg, yerlestir
from gorsel.olcu import olcu
from ortak import (AYAR, DERZ_RENK, GORSEL, KATEGORI, REHBER, URUN, URUNLER, adres_metni, bas_harf, bolum_bas, bos, e, ebat_metni, ebat_sayi, ebat_x,
                   cogul, eposta_bag, fire_orani, gorsel_url, icindekiler, karo_renk, kisa_bilgi, kisalt, kosul, kunye_html, kutu_m2, m2_yaz, resim, sayfa, sayi_kisa, sayi_yaz,
                   sirali_urunler, sorular_dolu, sss_html, srcset, tablo, telefon_bag, tur, tur_ad, urun_kart, whatsapp_url)

ANA = ("Home", "")


def kutu_yaz(n):
    return f"{sayi_yaz(n, 0)} {'box' if n == 1 else 'boxes'}"


def alan_yaz(u):
    """Künyedeki kullanım yeri: Walls, Floors, Walls and floors."""
    return " and ".join(a.lower() + "s" for a in u["alan"]).capitalize()


def ve(sluglar):
    return " and ".join(URUN[x]["ad"] for x in sluglar)


def js_veri(kimlik, veri):
    return f'<script type="application/json" id="{kimlik}">{json.dumps(veri, ensure_ascii=False, separators=(",", ":")).replace("</", "<" + chr(92) + "/")}</script>'


def levha(ad, alt=""):
    """Görselin altındaki yazı."""
    return f'<span class="levha"><strong>{e(ad)}</strong>{f"<small>{e(alt)}</small>" if alt else ""}</span>'


# ——— Anasayfa ———
DUVAR_SECENEK = [("genis", "(min-width: 1000px)"), ("orta", "(min-width: 640px)"), ("dar", None)]


def kahraman_resim(kok):
    p = []
    for slug, medya in DUVAR_SECENEK:
        b = GORSEL.get(f"duvar/{slug}")
        if not b:
            return resim(kok, "kart", "chalk-glaze", "", "100vw", oncelik=True)
        for u in ("avif", "webp"):
            if slug == "dar" and u == "webp":
                continue
            m = f' media="{medya}"' if medya else ""
            p.append(f'<source{m} type="image/{u}" srcset="{srcset(kok, "duvar", slug, u)}" sizes="100vw" width="{b["en"]}" height="{b["boy"]}">')
    d = GORSEL["duvar/dar"]
    return ('<picture>' + "".join(p) + f'<img src="{kok}{gorsel_url("duvar", "dar", 1080)}" width="{d["en"]}" height="{d["boy"]}" '
            'alt="Wall of off-white 10×10 cm gloss ceramic tiles in window light" fetchpriority="high"></picture>')


MALZEME_GORSEL = {"ceramic-wall-tiles": "emerald-glaze", "marble-effect-porcelain": "white-vein", "terrazzo-effect-porcelain": "light-speckle", "concrete-and-stone-effect-porcelain": "travertine-sand",
                  "patterned-tiles": "compass", "mosaic-tiles": "deep-blue", "terracotta-tiles": "terra"}


def malzemeler(kok):
    """Anasayfadaki malzeme galerisi; son kutu kararsız kalanı rehbere götürür."""
    p = []
    for k in I.KATEGORILER:
        adlar = ", ".join(u["ad"] for u in sirali_urunler() if u["kategori"] == k["slug"])
        p.append(f'<li><a href="{kok}materials/{k["slug"]}/">{resim(kok, "yuzey", MALZEME_GORSEL[k["slug"]], "", "(min-width: 900px) 22vw, 44vw", kutu=.8)}{levha(k["ad"], adlar)}</a></li>')
    r = REHBER["ceramic-or-porcelain"]
    p.append(f'<li class="soru"><a href="{kok}guides/{r["slug"]}/"><span>Not sure yet?</span><strong>{e(r["kisa_baslik"])}</strong></a></li>')
    return f'<ul class="galeri malzemeler">{"".join(p)}</ul>'


def kutu_secenekleri(secili=("cobalt-glaze", "10×10")):
    return "".join(
        f'<option value="{u["slug"]}|{x["ebat"]}" data-ebat="{e(x["ebat"])}" data-renk="{karo_renk(u)}" data-kutu="{m2_yaz(kutu_m2(x["ebat"], x["kutu_adet"]))}"{' data-birim="sheets"' if u.get("parca") else ""}{" selected" if (u["slug"], x["ebat"]) == secili else ""}>{e(u["ad"])}, {e(x["ebat"])} cm</option>'
        for u in sirali_urunler() for x in u["ebatlar"])


# İki ve üç ürünlük listelerde kart daha geniştir (site.css, .az-2 ve .az-3)
KART_BOY = {2: {"sizes": "(min-width: 1120px) 504px, 47vw"}, 3: {"sizes": "(min-width: 640px) 30vw, 48vw"}}


def rehber_kartlari(kok, rehberler):
    boy = "(min-width: 640px) 31vw, 100vw" if len(rehberler) == 3 else "(min-width: 900px) 31vw, (min-width: 640px) 46vw, 100vw"
    return "".join(
        f'<li><a href="{kok}guides/{r["slug"]}/">{resim(kok, *r["gorsel"][:2], "", boy, kutu=1.6)}<h3>{e(r["kisa_baslik"])}</h3></a><p>{e(r["aciklama"])}</p></li>'
        for r in rehberler)


# ——— Canlı oda (static/js/room.js) ———
def en_yakin_derz(renk):
    return min(DERZ_RENK, key=lambda d: abs(int(d[0][3:5], 16) - int(renk[3:5], 16)))[0]


def oda_verisi(duvar, zemin, gosteri=None):
    """Odanın kamerası, ışık katmanları ve bütün karoların döşeme ayarı. gosteri: ekrana gelince bir kez döşenecek eş."""
    b = GORSEL["_oda"]
    karolar = {}
    for u in sirali_urunler():
        on = onizleme_ayari(u)
        karolar[u["slug"]] = {"ad": u["ad"], "ebat": u["varsayilan"], "yer": [{"Wall": "duvar", "Floor": "zemin"}[a] for a in u["alan"]], "renk": karo_renk(u),
                              "desenler": on["desenler"][u["varsayilan"]], "derzYakin": en_yakin_derz(on["derzRenk"]),
                              **{k: on[k] for k in ("doku", "karo", "derz", "derzRenk", "desen", "parlak", "dalga", "oyna", "ton", "dokuCm", "dokuKare")}}
    return {**{k: b[k] for k in ("boyut", "kamera", "yari", "kaydir", "sinir", "duvar", "zemin", "notr", "olcek", "boylar")}, "surum": f"?v={b['ozet'][:8]}",
            "secili": {"duvar": duvar, "zemin": zemin}, "karolar": karolar, **({"gosteri": dict(zip(("duvar", "zemin"), gosteri))} if gosteri else {})}


def oda_alt(slug):
    d, z = (URUN[x] for x in I.ODADA[slug])
    yer = f"{d['ad']} on the walls and {z['ad']} on the floor" if d is not z else f"{d['ad']} on the walls and floor"
    return f"Bathroom with a bathtub and a window, {yer}"


# Araç sayfasındaki odanın görsel boyu: sahnenin yüksekliği ekrana bağlıdır (site.css, .oda-tam .oda-sahne), görsel 1,6 oranındadır
ODA_BOY = "(min-width: 1100px) max(72vw, 160vh - 218px), max(100vw, 74vh)"


def oda_bileseni(kok, tam=False):
    """Canlı oda ve seçicileri. tam=False → anasayfadaki sade hâli (derz ve döşeme yok)."""
    duvar, zemin = I.ODADA[I.ODA_ILK]

    def karolar(alan, yer, secili):
        return (f'<div class="oda-karolar" role="group" aria-label="{alan} tile" data-karolar="{yer}"{"" if yer == "duvar" else " hidden"}>' + "".join(
            f'<button type="button" data-karo="{u["slug"]}" aria-pressed="{"true" if u["slug"] == secili else "false"}"><img src="{kok}assets/tiles/swatches/{u["slug"]}.webp" width="176" height="176" alt="" loading="lazy" decoding="async"><span>{e(u["ad"])}</span></button>'
            for u in sirali_urunler() if alan in u["alan"]) + "</div>")
    ek = ""
    if tam:
        on = onizleme_ayari(URUN[duvar])
        derzler = "".join(f'<button type="button" class="renkli" style="--c:{r}" data-derz="{r}" aria-pressed="{"true" if r == en_yakin_derz(on["derzRenk"]) else "false"}">{ad}</button>' for r, ad in DERZ_RENK)
        desen_sec = "".join(f'<button type="button" data-desen="{d}" aria-pressed="{"true" if d == on["desen"] else "false"}">{ad}</button>' for d, ad in on["desenler"][URUN[duvar]["varsayilan"]])
        ek = f'''
    <p class="oda-secili"><strong data-oda-secili="ad">{e(URUN[duvar]["ad"])}</strong> <span data-oda-secili="ebat">{e(URUN[duvar]["varsayilan"])} cm</span> <a href="{kok}tiles/{duvar}/" data-oda-secili="bag">Product page</a></p>
    <div class="oda-ince ayarlar"><fieldset><legend>Grout colour</legend><div>{derzler}</div></fieldset><fieldset><legend>Layout</legend><div data-desenler>{desen_sec}</div></fieldset></div>
    <p class="eylem oda-eylem"><a class="dugme" href="{kok}contact/#form" data-oda-ulas="quote">Get a quote for this choice</a><button type="button" class="bag" data-oda-kopyala>Copy link</button><button type="button" class="bag" data-oda-indir>Save image</button></p>'''
    return f'''<div class="oda{" oda-tam" if tam else ""}" data-oda>
  <div class="oda-gorus">
    <div class="oda-sahne" data-oda-sahne>{resim(kok, "odada", I.ODA_ILK, oda_alt(I.ODA_ILK), ODA_BOY if tam else "(min-width: 768px) 100vw, max(100vw, 90vh)", oncelik=tam)}<canvas aria-hidden="true" hidden></canvas></div>
    <div class="oda-isik" role="group" aria-label="Light in the room"><button type="button" data-isik-git="0">Day</button><input type="range" min="0" max="100" step="1" value="0" aria-label="From day to evening" aria-valuetext="Day" data-isik autocomplete="off"><button type="button" data-isik-git="1">Evening</button><button type="button" data-oda-yakin>Zoom in</button></div>
  </div>
  <form class="oda-ayar" data-oda-ayar autocomplete="off">
    <div class="oda-yuzey" role="group" aria-label="Surface to change">
      <button type="button" data-yuzey="duvar" aria-pressed="true">Wall <span data-oda-ad="duvar">{e(URUN[duvar]["ad"])}</span></button>
      <button type="button" data-yuzey="zemin" aria-pressed="false">Floor <span data-oda-ad="zemin">{e(URUN[zemin]["ad"])}</span></button>
    </div>
    <div class="oda-liste">{karolar("Wall", "duvar", duvar)}{karolar("Floor", "zemin", zemin)}</div>{ek}
  </form>
  {js_veri("oda-veri", oda_verisi(duvar, zemin, None if tam else I.ODADA[I.ODA_GOSTERI]))}
</div>'''


def odada_dene():
    o = I.ODADA_DENE

    def govde(kok):
        kareler = "".join(
            f'''<li><a href="#wall={I.ODADA[u["slug"]][0]}&amp;floor={I.ODADA[u["slug"]][1]}">{resim(kok, "odada", u["slug"], oda_alt(u["slug"]), "(min-width: 900px) 31vw, 47vw")}</a><h3><a href="{kok}tiles/{u["slug"]}/">{e(u["ad"])}</a></h3><p>{"On the walls and floor" if len(set(I.ODADA[u["slug"]])) == 1 else f"With {e(URUN[I.ODADA[u['slug']][1]]['ad'])} on the floor" if I.ODADA[u["slug"]][0] == u["slug"] else f"With {e(URUN[I.ODADA[u['slug']][0]]['ad'])} on the walls"}</p></li>'''
            for u in sirali_urunler() if u["slug"] in I.ODADA)
        bakis = "".join(f"<li><h3>{e(b)}</h3><p>{e(m)}</p></li>" for b, m in o["bakis"])
        return f'''
<div class="sayfa-bas tek-satir"><div class="kap">
  <h1>{e(o["h1"])}</h1>
  <p class="giris">{e(o["giris"])}</p>
</div></div>
{oda_bileseni(kok, True)}
<section class="bolum" aria-labelledby="bakis-baslik"><div class="kap">
  <h2 id="bakis-baslik">What to look for</h2>
  <ul class="tanimlar">{bakis}</ul>
</div></section>
<section class="bolum" aria-labelledby="kareler-baslik"><div class="kap">
  {bolum_bas("One room, twelve tiles" if len(I.ODADA) == 12 else "One room, every tile", ("All tiles", f"{kok}tiles/"), "The room and the light stay the same; only the tile changes. Tap a picture to load it into the room above.", "kareler-baslik")}
  <ul class="rehberler oda-kareler">{kareler}</ul>
</div></section>
<section class="bolum" aria-labelledby="sss-baslik"><div class="kap iki">
  <div><h2 id="sss-baslik">Common questions</h2><ul class="baglar"><li><a class="bag" href="{kok}guides/choosing-bathroom-tiles/">Choosing bathroom tiles</a></li><li><a class="bag" href="{kok}guides/how-to-choose-grout-colour/">How to choose a grout colour</a></li><li><a class="bag" href="{kok}tile-calculator/">How many boxes do I need?</a></li></ul></div>
  {sss_html(o["sss"], True)}
</div></section>'''

    sayfa("room-visualiser/", baslik=o["baslik"], aciklama=o["aciklama"], govde=govde, konum=[ANA, ("Try in a room", "room-visualiser/")], aktif="room", og="room-visualiser", ilk="2026-12-22",
          sema=S.birlikte(S.ek_arac("Tile visualiser", o["aciklama"], ["Choose wall and floor tiles", "Tiles and joints at real size", "Grout colour and layout", "Daylight and evening light"]), S.ek_sss(o["sss"])),
          ara={"t": "Tool", "k": "room visualiser visualizer bathroom design planner simulator live room wall floor tile grout evening light"})


def anasayfa():
    sorular = [(s, c) for _, grup in I.GENEL_SSS for s, c in grup if s in I.ANA_SORULAR]
    sorular = sorular_dolu(sorted(sorular, key=lambda x: I.ANA_SORULAR.index(x[0])))
    sirlar = ["chalk-glaze", "cobalt-glaze", "emerald-glaze"]

    def govde(kok):
        dugmeler = "".join(
            f'<button type="button" data-sir="{s}" data-ad="{e(URUN[s]["ad"])}" aria-pressed="{"true" if i == 0 else "false"}" style="--c:{karo_renk(URUN[s])}">{e(URUN[s]["renk"])}</button>'
            for i, s in enumerate(sirlar))
        mekan = {m["slug"]: m for m in I.MEKANLAR}

        def oda(slug, boy):
            m = mekan[slug]
            return (f'<li><a href="{kok}inspiration/#{slug}">{resim(kok, "mekan", slug, m["alt"], boy)}'
                    f'{levha(m["mekan"], ve(m["urunler"]))}</a></li>')
        return f'''
<section class="kahraman" data-kahraman>
  <div class="sir-duvar">{kahraman_resim(kok)}<canvas aria-hidden="true" hidden></canvas></div>
  <div class="kap kahraman-alt">
    <h1><span class="yazi">See it <br>on the wall.</span> <span class="h1-alt">Ceramic wall tiles, porcelain and mosaic</span></h1>
    <div class="kahraman-metin">
      <p>A single tile tells you very little; a tiled wall tells you everything. We lay every tile at its real size, you choose the grout, and the page works out how many boxes you need.</p>
      <p class="eylem"><a class="dugme" href="{kok}tiles/">See the tiles</a><a class="bag" href="{kok}room-visualiser/">Try tiles in a room</a></p>
    </div>
    <div class="sirlar"><p>On the wall: <a href="{kok}tiles/chalk-glaze/" data-sir-bag>Chalk Glaze</a></p><div class="sir-sec" role="group" aria-label="Change the glaze on the wall" data-sirlar hidden>{dugmeler}</div></div>
  </div>
</section>

<section class="bolum" aria-labelledby="oda-baslik">
  <div class="kap">{bolum_bas("Try tiles in a room", ("Choose grout and layout too", f"{kok}room-visualiser/"), "Tap the wall or the floor and change its tile. Then turn the light to evening.", "oda-baslik")}</div>
  {oda_bileseni(kok)}
</section>

<section class="bolum" aria-labelledby="malzeme-baslik">
  <div class="kap">{bolum_bas("Tiles by material", ("All tiles", f"{kok}tiles/"), "Seven materials, from glazed ceramic to porcelain. Each page covers where to use it, which grout it needs and how much wastage to allow.", "malzeme-baslik")}
  {malzemeler(kok)}</div>
</section>

<section class="bolum uc-derz" aria-labelledby="derz-baslik">
  <div class="kap">{bolum_bas("One tile, three grouts", ("How to choose a grout colour", f"{kok}guides/how-to-choose-grout-colour/"), "All three show Cobalt Glaze; only the grout changes. Try it with your own tile on its product page.", "derz-baslik")}</div>
  <figure>
    <div class="uclu">{resim(kok, "mekan", "derz", "The same cobalt blue tile with three grout colours: off-white, dark grey and black", "(min-width: 640px) 100vw, 160vw")}</div>
    <figcaption><ul>
      <li style="--c:#EDEBE4"><strong>Off-white</strong> The grid stands out and you see every tile.</li>
      <li style="--c:#6E7177"><strong>Dark grey</strong> The grid steps back and the colour gains weight.</li>
      <li style="--c:#17181A"><strong>Black</strong> The surface looks like one piece and the glaze glows.</li>
    </ul></figcaption>
  </figure>
</section>

<section class="bolum" aria-labelledby="mekan-baslik">
  <div class="kap">{bolum_bas("In the kitchen, bathroom and hallway", ("All rooms", f"{kok}inspiration/"), "Four rooms that show how the tiles look side by side.", "mekan-baslik")}
  <ul class="galeri odalar">{oda("kitchen", "(min-width: 900px) 64vw, 120vw")}{oda("bathroom", "(min-width: 900px) 69vw, 120vw")}{oda("hallway", "(min-width: 900px) 69vw, 120vw")}{oda("living-room", "(min-width: 900px) 64vw, 120vw")}</ul></div>
</section>

<section class="bolum" aria-labelledby="yeni-baslik"><div class="kap">
  {bolum_bas("New arrivals", ("All tiles", f"{kok}tiles/"), "", "yeni-baslik")}
  <ul class="urunler">{"".join(urun_kart(u, kok) for u in sirali_urunler()[:4])}</ul>
</div></section>

<section class="bolum siva" aria-labelledby="hesap-baslik"><div class="kap">
  <h2 id="hesap-baslik">How many boxes do you need?</h2>
  <form class="cumle" data-cumle autocomplete="off">
    <p>To cover a surface <label><span class="gizli">Width of the wall in metres</span><input name="en" value="3" inputmode="decimal" autocomplete="off" size="3"></label> m wide and
    <label><span class="gizli">Height of the wall in metres</span><input name="boy" value="2.4" inputmode="decimal" autocomplete="off" size="3"></label> m high with
    <label><span class="gizli">Tile</span><select name="urun">{kutu_secenekleri()}</select></label>, you need
    <output data-sonuc="kutu"><strong>16 boxes</strong></output>.</p>
    <p class="not" data-sonuc="aciklama">7.20 m² becomes 7.92 m² with 10% wastage. One box covers 0.50 m².</p>
  </form>
  <p><a class="bag" href="{kok}tile-calculator/">Take off doors and add more walls</a></p>
</div></section>

<section class="bolum" aria-labelledby="rehber-baslik"><div class="kap">
  {bolum_bas("Read before you choose", ("All guides", f"{kok}guides/"), "", "rehber-baslik")}
  <ul class="rehberler">{rehber_kartlari(kok, I.REHBERLER[:3])}</ul>
</div></section>

<section class="bolum" aria-labelledby="sss-baslik"><div class="kap iki">
  <div>{bolum_bas("Common questions", ("All questions", f"{kok}faq/"), "", "sss-baslik")}</div>
  {sss_html(sorular)}
</div></section>'''

    sayfa("", baslik="Tayland Tiles: ceramic wall tiles, porcelain and mosaic", marka=False,
          aciklama="See ceramic wall tiles, porcelain, mosaic and patterned tiles laid on a wall. Try grout colours, view them in a room and work out how many boxes you need.",
          govde=govde, sema=S.ek_sss(sorular), ana_gorsel=("mekan", "kitchen", mekan_alt("kitchen")), sinif="ana",
          ara={"t": "Page", "k": "home homepage ceramic porcelain mosaic tile tiles"})


def mekan_alt(slug):
    return next(m["alt"] for m in I.MEKANLAR if m["slug"] == slug)


# ——— Koleksiyonlar ———
RENK = [("White", "#EFEDE6"), ("Beige", "#D9C7A6"), ("Grey", "#8E8E8A"), ("Black", "#17181C"), ("Blue", "#2140B0"), ("Green", "#14694E"), ("Terracotta", "#C4562B")]


def koleksiyonlar():
    def hap(alan, deger, renk=""):
        c = f' class="renkli" style="--c:{renk}"' if renk else ""
        return f'<button type="button"{c} data-filtre="{alan}" data-deger="{e(deger)}" aria-pressed="false">{e(deger)}</button>'

    def grup(etiket, alan, haplar):
        return f'<fieldset><legend>{etiket}</legend><div>{"".join(haplar)}</div></fieldset>'

    def govde(kok):
        kartlar = "".join(urun_kart(u, kok, "h2", filtre=True, oncelik=i < 2) for i, u in enumerate(sirali_urunler()))
        malzemeler = "".join(f'<li><a href="{kok}materials/{k["slug"]}/"><h3>{e(k["ad"])}</h3></a><p>{e(k["tanim"])}</p></li>' for k in I.KATEGORILER)
        return f'''
<div class="sayfa-bas"><div class="kap">
  <h1>All tiles</h1>
  <p class="giris">Ceramic wall tiles, porcelain, mosaic, patterned tiles and terracotta. Filter by colour, material or use, and see every tile laid with its grout.</p>
</div></div>
<div class="kap">
  <div class="suzgec" data-filtre-kok>
    {grup("Colour", "renk", [hap("renk", r, c) for r, c in RENK])}
    <button type="button" class="bag suzgec-ac" aria-expanded="false" data-suzgec-ac>More filters: material, finish and use</button>
    {grup("Material", "malzeme", [hap("malzeme", x) for x in ("Ceramic", "Porcelain", "Terracotta")])}
    {grup("Finish", "yuzey", [hap("yuzey", x) for x in ("Gloss", "Matt", "Polished")])}
    {grup("Use", "alan", [hap("alan", x) for x in ("Wall", "Floor")])}
  </div>
  <div class="sayac-satir">
    <p class="sayac" role="status"><span data-sayac>{len(URUNLER)} tiles</span> <button type="button" class="bag" data-temizle hidden>Clear filters</button></p>
    <label class="sirala">Sort by<select data-sirala>
      <option value="newest">Newest first</option><option value="name">Name</option>
      <option value="largest">Size, large to small</option><option value="smallest">Size, small to large</option>
    </select></label>
  </div>
  <ul class="urunler" data-urun-liste>{kartlar}</ul>
  <div class="sonuc-yok" data-bos hidden><h2>No tiles match these filters</h2><p>Remove a filter or clear them all.</p><button type="button" class="dugme" data-temizle>Clear filters</button></div>
</div>
<section class="bolum" aria-labelledby="malzemeler"><div class="kap">
  {bolum_bas("Which material is right for you?", ("Ceramic or porcelain?", f"{kok}guides/ceramic-or-porcelain/"), "", "malzemeler")}
  <ul class="tanimlar">{malzemeler}</ul>
</div></section>'''

    sayfa("tiles/", baslik="Wall and floor tiles by colour and material",
          aciklama="Blue, green, white, black and beige ceramic, porcelain and mosaic tiles. Filter by colour, material, finish and use, and see each one laid with its grout.",
          govde=govde, konum=[ANA, ("Tiles", "tiles/")], aktif="tiles", tur_="CollectionPage", og="tiles",
          sema=S.ek_urun_listesi(sirali_urunler(), "Wall and floor tiles"), ara={"t": "Page", "k": "all tiles products collection catalogue filter colour blue green white black grey beige terracotta"})


# ——— Malzeme sayfaları ———
MALZEME_UST = {"ceramic-wall-tiles": "cobalt-glaze", "marble-effect-porcelain": "night-vein", "terrazzo-effect-porcelain": "light-speckle", "concrete-and-stone-effect-porcelain": "travertine-sand",
               "patterned-tiles": "compass", "mosaic-tiles": "deep-blue", "terracotta-tiles": "terra"}
MALZEME_REHBER = {
    "ceramic-wall-tiles": ["kitchen-splashback-tiles", "how-to-choose-grout-colour", "tile-laying-patterns"],
    "marble-effect-porcelain": ["ceramic-or-porcelain", "tile-sizes", "tile-laying-patterns"],
    "terrazzo-effect-porcelain": ["choosing-bathroom-tiles", "ceramic-or-porcelain", "tile-sizes"],
    "concrete-and-stone-effect-porcelain": ["ceramic-or-porcelain", "tile-laying-patterns", "tile-sizes"],
    "patterned-tiles": ["tile-laying-patterns", "how-to-choose-grout-colour", "kitchen-splashback-tiles"],
    "mosaic-tiles": ["choosing-bathroom-tiles", "how-to-choose-grout-colour", "kitchen-splashback-tiles"],
    "terracotta-tiles": ["tile-laying-patterns", "how-to-choose-grout-colour", "ceramic-or-porcelain"],
}


def tek_urun_html(u, kok):
    """Malzemenin tek ürünü varsa kart yerine geniş tanıtım."""
    birim = "sheets" if u.get("parca") else "tiles"
    x = u["ebatlar"][0]
    bilgi = [("Size", f"{ebat_metni(u)} cm" + (f" sheets of {u['parca']} cm pieces" if u.get("parca") else "")), ("Finish", u["yuzey"]), ("Colour", u["renk"]),
             ("Use", alan_yaz(u)), ("Box", f"{x['kutu_adet']} {birim}, {m2_yaz(kutu_m2(x['ebat'], x['kutu_adet']))} m²")]
    return f'''<div class="tek-urun">
    <a href="{kok}tiles/{u["slug"]}/" tabindex="-1" aria-hidden="true">{resim(kok, "kart", u["slug"], "", "(min-width: 900px) 56vw, 100vw")}</a>
    <div>
      <h3><a href="{kok}tiles/{u["slug"]}/">{e(u["ad"])}</a></h3>
      <p>{e(u["aciklama"])}</p>
      {kunye_html(bilgi)}
      <p class="eylem"><a class="dugme" href="{kok}tiles/{u["slug"]}/">See this tile</a><a class="bag" href="{kok}contact/?topic=sample&amp;product={u["slug"]}#form" rel="nofollow">Ask for a sample</a></p>
    </div>
  </div>'''


def malzeme_sayfalari():
    for k in I.KATEGORILER:
        urunler = [u for u in sirali_urunler() if u["kategori"] == k["slug"]]
        g = MALZEME_UST.get(k["slug"], urunler[0]["slug"] if urunler else URUNLER[0]["slug"])
        g_alt = f"{URUN[g]['ad']}: {tur_ad(URUN[g])} in raking light"
        oda = next((m for m in I.MEKANLAR if any(u["slug"] in m["urunler"] for u in urunler)), None)
        rehberler = [REHBER[x] for x in MALZEME_REHBER.get(k["slug"], []) if x in REHBER]

        def govde(kok, k=k, urunler=urunler, g=g, g_alt=g_alt, oda=oda, rehberler=rehberler):
            digerleri = "".join(
                f'<li><a href="{kok}materials/{d["slug"]}/">{resim(kok, "yuzey", MALZEME_GORSEL[d["slug"]], "", "(min-width: 1100px) 14vw, (min-width: 900px) 30vw, 44vw", kutu=.8)}{levha(d["ad"])}</a></li>'
                for d in I.KATEGORILER if d["slug"] != k["slug"])
            oda_html = "" if not oda else f'''
<section class="bolum tek-oda" aria-label="In a room"><a href="{kok}inspiration/#{oda["slug"]}">{resim(kok, "mekan", oda["slug"], oda["alt"], "max(100vw, 480px)")}{levha(oda["baslik"], ve(oda["urunler"]))}</a></section>'''
            return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>{e(k["h1"])}</h1>
  <p class="giris"><strong>{e(k["tanim"])}</strong> {e(k["giris"])}</p>
</div></div>
<div class="genis">{resim(kok, "yuzey", g, g_alt, "max(100vw, 416px)", oncelik=True)}</div>
<section class="bolum" aria-labelledby="urunler"><div class="kap">
  {bolum_bas("Tiles in this range" if len(urunler) > 1 else "The tile in this range", ("All tiles", f"{kok}tiles/"), "", "urunler")}
  {tek_urun_html(urunler[0], kok) if len(urunler) == 1 else f'<ul class="urunler az-{len(urunler)}">{"".join(urun_kart(u, kok, **KART_BOY.get(len(urunler), {})) for u in urunler)}</ul>'}
</div></section>
<section class="bolum siva"><div class="kap iki">
  <h2>At a glance</h2>
  {kunye_html(k["kunye"])}
</div></section>
<section class="bolum"><div class="kap yarim">
  <div class="metin"><h2>Where to use it</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in k["nerede"])}</ul></div>
  <div class="metin"><h2>What to check before you choose</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in k["dikkat"])}</ul></div>
</div></section>{oda_html}
<section class="bolum"><div class="kap iki">
  <div><h2>Common questions</h2><ul class="baglar">{"".join(f'<li><a class="bag" href="{kok}guides/{r["slug"]}/">{e(r["kisa_baslik"])}</a></li>' for r in rehberler)}</ul></div>
  {sss_html(k["sss"], True)}
</div></section>
<section class="bolum" aria-labelledby="diger"><div class="kap"><h2 id="diger">Other materials</h2>
  <ul class="galeri serit">{digerleri}</ul>
</div></section>'''

        yol = f"materials/{k['slug']}/"
        sayfa(yol, baslik=k["baslik"], aciklama=k["meta"], govde=govde, konum=[ANA, ("Tiles", "tiles/"), (k["ad"], yol)], aktif="tiles",
              tur_="CollectionPage", og=f"material-{k['slug']}", ana_gorsel=("yuzey", g, g_alt),
              sema=S.birlikte(S.ek_urun_listesi(urunler, k["baslik"]), S.ek_sss(k["sss"])),
              ara={"t": "Material", "k": " ".join([k["ad"], k["tanim"], *k["nerede"], *[s for s, _ in k["sss"]]])})


# ——— Ürün sayfaları ———
def desenler(ebat, kare):
    """Bu ebatla yapılabilen döşemeler: (betikteki adı, düğmedeki adı). kare: dokunun kendi ızgarası (desenli 1 ve üstü, mozaik -1)."""
    if kare:
        return [("straight", "Straight")] + ([("diagonal", "Diagonal")] if kare > 0 else [])
    kisa, uzun = sorted(ebat_sayi(ebat))
    if kisa == uzun:
        return [("straight", "Straight"), ("half-offset", "Half offset"), ("diagonal", "Diagonal")]
    tam_kat = abs(uzun / kisa - round(uzun / kisa)) < .01
    return [("horizontal", "Horizontal"), ("vertical", "Vertical"), ("half-offset", "Half offset") if uzun < 38 else ("third-offset", "Third offset")] + ([("herringbone", "Herringbone")] if tam_kat else [])


def onizleme_ayari(u):
    """surface.js ayarı; Blender çekimiyle aynı ölçüler (gorsel/olcu.py)."""
    o = olcu(u["slug"], ebat_sayi(u["varsayilan"]), u["yuzey"])
    K = o["kadraj"] * 100
    karo = [x * 100 for x in o["karo"]]
    desen = "straight" if abs(karo[0] - karo[1]) < .01 else "vertical" if karo[0] < karo[1] else "horizontal"
    return {"desen": desen, "desenler": {x["ebat"]: desenler(x["ebat"], o.get("kare", 0)) for x in u["ebatlar"]},
            "doku": u["doku"], "karo": [round(x, 3) for x in karo], "ebat": u["varsayilan"], "derz": round(o["derz"] * 100, 3), "derzRenk": o["renk"], "kadraj": round(K, 2),
            "kok": [round(-.525 * K + o["kay"][0] * 100, 3), round(-.525 * K + o["kay"][1] * 100, 3)], "parlak": o["parlak"], "dalga": o.get("dalga", 0),
            "oyna": .035 if o.get("dalga") else .004, "ton": round(o["oyna"] * .5, 3), "dokuCm": round(o["levha"] * 100, 1), "dokuKare": o.get("kare", 0), "kabart": o.get("kabart", 0)}


def urun_sorulari(u, k):
    ek = I.URUN_EK.get(u["slug"], {})
    s = list(ek.get("sss", []))
    x = next(x for x in u["ebatlar"] if x["ebat"] == u["varsayilan"])
    w, h = ebat_sayi(x["ebat"])
    adet, kutu = 10000 / (w * h), kutu_m2(x["ebat"], x["kutu_adet"])
    fire = fire_orani(u)
    on = math.ceil(10 * (1 + fire / 100) / kutu - 1e-9)
    birim = "sheets" if u.get("parca") else "tiles"
    adet_yazi = sayi_yaz(adet, 0 if abs(adet - round(adet)) < 1e-6 else 2)
    s.append((f"How many sheets of {u['ad']} do I need for 1 m²?" if u.get("parca") else f"How many {u['ad']} tiles do I need for 1 m²?",
              f"At {x['ebat']} cm you need {adet_yazi} {birim} for 1 m². One box holds {x['kutu_adet']} {birim} and covers {m2_yaz(kutu)} m². For 10 m², buy {kutu_yaz(on)}; that includes {fire}% wastage."))
    derz = dict(k["kunye"]).get("Grout")
    if derz:
        s.append((f"What grout should I use with {u['ad']}?", f"We suggest a joint of {derz[:1].lower() + derz[1:]}. You can try the colour in the preview above: light grout brings out the grid, and a tone close to the tile makes the surface look like one piece."))
    return s


def urun_sayfalari():
    for u in URUNLER:
        k = KATEGORI[u["kategori"]]
        ek = I.URUN_EK.get(u["slug"], {})
        fire = fire_orani(u)
        kutular = {x["ebat"]: kutu_m2(x["ebat"], x["kutu_adet"]) for x in u["ebatlar"]}
        sorular = urun_sorulari(u, k)
        odalar = [m for m in I.MEKANLAR if u["slug"] in m["urunler"]]
        yol = f"tiles/{u['slug']}/"

        def govde(kok, u=u, k=k, ek=ek, fire=fire, kutular=kutular, sorular=sorular, odalar=odalar):
            vars_kutu = kutular[u["varsayilan"]]
            kutu_n = math.ceil(3 * 2.4 * (1 + fire / 100) / vars_kutu - 1e-9)
            ebat_sec = "".join(f'<button type="button" data-ebat-sec="{e(x)}" aria-pressed="{"true" if x == u["varsayilan"] else "false"}">{e(x)} cm</button>' for x in kutular)
            on = onizleme_ayari(u)
            ilk_derz = min(DERZ_RENK, key=lambda d: abs(int(d[0][3:5], 16) - int(on["derzRenk"][3:5], 16)))[0]  # görseldekine en yakın ton
            derzler = "".join(f'<button type="button" class="renkli" style="--c:{r}" data-derz="{r}" aria-pressed="{"true" if r == ilk_derz else "false"}">{ad}</button>' for r, ad in DERZ_RENK)
            desen_sec = "".join(f'<button type="button" data-desen="{d}" aria-pressed="{"true" if d == on["desen"] else "false"}">{ad}</button>' for d, ad in on["desenler"][u["varsayilan"]])
            derz_mm = sayi_kisa(on["derz"] * 10)
            fiyat = f'<p class="fiyat">{sayi_yaz(u["fiyat"], 0)} TL <span>per m²</span></p>' if isinstance(u.get("fiyat"), (int, float)) else ""
            birim = "sheets" if u.get("parca") else "tiles"
            teknik = [("Material", u["malzeme"]), ("Finish", u["yuzey"]), ("Colour", u["renk"]), ("Use", alan_yaz(u)),
                      ("Size", f"{ebat_metni(u)} cm" + (f" sheets of {u['parca']} cm pieces" if u.get("parca") else ""))]
            teknik += [("Box" if len(kutular) == 1 else f"Box, {x['ebat']}", f"{x['kutu_adet']} {birim}, {m2_yaz(kutular[x['ebat']])} m²") for x in u["ebatlar"]]
            if u.get("kalinlik"):
                teknik.append(("Thickness", f"{sayi_kisa(u['kalinlik'])} mm"))
            if u.get("kaymazlik"):
                teknik.append(("Slip rating", u["kaymazlik"]))
            teknik += [(a, b) for a, b in k["kunye"] if a in ("Grout", "Care")]
            def kac(a, m):
                return math.ceil(a * (1 + fire / 100) / m - 1e-9)
            alanlar = (3, 5, 10, 15, 20, 30, 50)
            if len(kutular) == 1:
                adet = u["ebatlar"][0]["kutu_adet"]
                basliklar, satirlar = ["Net area", "Boxes", bas_harf(birim)], [(f"{a} m²", kac(a, vars_kutu), sayi_yaz(kac(a, vars_kutu) * adet, 0)) for a in alanlar]
            else:
                basliklar, satirlar = ["Net area"] + [f"{x} cm" for x in kutular], [(f"{a} m²", *[kutu_yaz(kac(a, m)) for m in kutular.values()]) for a in alanlar]
            miktar = tablo(f"Boxes of {u['ad']} by net area, including {fire}% wastage", basliklar, satirlar, "sayi")
            esler = "".join(urun_kart(URUN[s], kok, neden=n, **KART_BOY[3]) for s, n in ek.get("esler", []) if s in URUN)
            od, oz = I.ODADA[u["slug"]]
            oda_bag = f"{kok}room-visualiser/#wall={od}&amp;floor={oz}"
            oda_giris = f"{e(u['ad'])} on the walls and the floor." if od == oz else f"{e(URUN[od]['ad'])} on the walls, {e(URUN[oz]['ad'])} on the floor."
            oda_html = "".join(
                f'<li><a href="{kok}inspiration/#{m["slug"]}">{resim(kok, "mekan", m["slug"], m["alt"], "(min-width: 900px) 50vw, 100vw")}{levha(m["mekan"], "Together with " + ve(x for x in m["urunler"] if x != u["slug"]))}</a></li>'
                for m in odalar[:1])
            yakin = "<li>" + resim(kok, "yuzey", u["slug"], f"{u['ad']}: {tur_ad(u)} in raking light", "(min-width: 900px) 50vw, 100vw" if odalar else "100vw") + levha("In raking light", "The thickness, the joint and the shine of the tile") + "</li>"
            kart_alt = f"{u['ad']}: {u['varsayilan']} cm {tur_ad(u)}, laid with grout"
            return f'''{js_veri("urun-veri", {"slug": u["slug"], "ad": u["ad"], "varsayilan": u["varsayilan"], "kutu": kutular})}
<div class="kap urun-ust">
  <h1>{e(u["ad"])} <span>{e(bas_harf(tur_ad(u)))}</span></h1>
  <div class="onizleme" data-onizleme>
    <div class="onizleme-alan" style="view-transition-name:urun-{u["slug"]}">{resim(kok, "kart", u["slug"], kart_alt, "(min-width: 1000px) 56vw, 100vw", oncelik=True)}<canvas aria-hidden="true" hidden></canvas></div>
    <div class="ayarlar" data-ayarlar>
      <fieldset><legend>Grout colour</legend><div>{derzler}</div></fieldset>
      <fieldset{" hidden" if len(on["desenler"][u["varsayilan"]]) < 2 else ""}><legend>Layout</legend><div data-desenler>{desen_sec}</div></fieldset>
      <label class="kaydir">Joint width <span data-mm aria-hidden="true">{derz_mm} mm</span><input type="range" aria-valuetext="{derz_mm} mm" min="1.5" max="8" step="0.5" value="{on["derz"] * 10:g}" data-derz-mm autocomplete="off"></label>
      <fieldset><legend>Distance</legend><div><button type="button" data-uzak="1" aria-pressed="true">Close</button><button type="button" data-uzak="2.2" aria-pressed="false">Wide</button></div></fieldset>
    </div>
    {js_veri("onizleme-veri", on)}
  </div>
  <div class="urun-bilgi">
    <p>{e(u["aciklama"])}</p>{fiyat}
    <form class="hesap" data-hesap autocomplete="off">
      <fieldset class="secim"><legend>Size</legend><div>{ebat_sec}</div></fieldset>
      <fieldset class="olcu-gir"><legend>Area to cover</legend>
        <label>Width, m<input name="en" value="3" inputmode="decimal" autocomplete="off"></label>
        <label>Height, m<input name="boy" value="2.4" inputmode="decimal" autocomplete="off"></label>
        <label>Wastage<select name="fire"><option value="5"{" selected" if fire == 5 else ""}>5%</option><option value="10"{" selected" if fire == 10 else ""}>10%</option><option value="15"{" selected" if fire == 15 else ""}>15%</option></select></label>
      </fieldset>
      <p class="hesap-sonuc" role="status"><strong data-sonuc="kutu">{kutu_yaz(kutu_n)}</strong> <span data-sonuc="aciklama">{sayi_yaz(7.2)} m² becomes {sayi_yaz(7.2 * (1 + fire / 100))} m² with {fire}% wastage. One box covers {m2_yaz(vars_kutu)} m².</span></p>
      <p class="eylem"><a class="dugme" href="{kok}contact/#form" data-ulas="quote">Contact us</a><a class="dugme ikincil" href="{kok}contact/#form" data-ulas="sample">Ask for a sample</a></p>
      <p class="not">The size and the number of boxes you choose are added to the contact form. {"The quote states the final price." if fiyat else "We give prices in a quote."}</p>
    </form>
  </div>
</div>
<section class="bolum oda-bolum" aria-labelledby="in-a-room"><div class="kap">
  {bolum_bas(f"{e(u['ad'])} in a room", ("Change the grout and the light", oda_bag), f"{oda_giris} The tiles are shown at their real size.", "in-a-room")}</div>
  <a class="oda-kare" href="{oda_bag}" aria-label="Try {e(u["ad"])} in a room">{resim(kok, "odada", u["slug"], oda_alt(u["slug"]), "max(100vw, 480px)")}</a>
  <div class="kap"><ul class="galeri ikili{"" if oda_html else " tek"}">{yakin}{oda_html}</ul></div>
</section>
<section class="bolum"><div class="kap yarim">
  <div><h2 id="details">Product details</h2><p>{e(kisa_bilgi(u))}</p>{kunye_html(teknik)}</div>
  <div><h2 id="quantity">How many boxes do I need?</h2><p>The figures include {fire}% wastage. <a href="{kok}tile-calculator/">Calculate for several surfaces.</a></p>{miktar}</div>
</div></section>
<section class="bolum" aria-labelledby="esler"><div class="kap">
  {bolum_bas("What goes well with it?", ("See tiles in rooms", f"{kok}inspiration/"), "", "esler")}
  <ul class="urunler az-3">{esler}</ul>
</div></section>
<section class="bolum"><div class="kap iki">
  <div><h2>Common questions</h2><ul class="baglar"><li><a class="bag" href="{kok}materials/{k["slug"]}/">About {e(k["ad"][:1].lower() + k["ad"][1:])}</a></li><li><a class="bag" href="{kok}guides/how-to-choose-grout-colour/">How to choose a grout colour</a></li></ul></div>
  {sss_html(sorular, True)}
</div></section>'''

        sayfa(yol, baslik=f"{u['ad']} {ebat_x(u['varsayilan'])} cm {tur_ad(u)}", aciklama=kisalt(f"{u['ad']} {tur_ad(u)}, {ebat_x(ebat_metni(u))} cm. {u['aciklama']}", 158),
              govde=govde, konum=[ANA, ("Tiles", "tiles/"), (k["ad"], f"materials/{k['slug']}/"), (u["ad"], yol)], aktif="tiles",
              og=u["slug"], og_tur="product", tur_="ItemPage", sema=S.birlikte(S.ek_urun(u), S.ek_sss(sorular)),
              ara={"t": "Product", "k": f"{u['malzeme']} {u['yuzey']} {u['renk']} {' '.join(u['renkler'])} {tur(u)} {tur_ad(u)} {' '.join(u['alan'])} {ebat_metni(u)} {ebat_x(ebat_metni(u))} tile {cogul(tur_ad(u))}"})


# ——— Rehberler ———
def makale(kok, r, *, ust="", kisa=True, ekler=()):
    govde = yerlestir(r["govde"], kok)
    kaynak = ""
    if r.get("kaynak"):
        kaynak = '<h2 id="sources">Sources</h2><ul class="kaynaklar">' + "".join(f'<li><a href="{e(u)}" rel="noopener">{e(a)}</a></li>' for a, u in r["kaynak"]) + "</ul>"
    ek_bas = [("questions", "Common questions")] + ([("sources", "Sources")] if kaynak else [])
    return f'''
<div class="kap yazi-duzen">
  <nav class="icindekiler" aria-label="On this page"><h2>On this page</h2><ol>{icindekiler(r["govde"], ek_bas)}</ol></nav>
  <article class="metin">{ust}
    {f'<div class="ozet" id="short-answer"><h2>Short answer</h2><p>{e(r["ozet"])}</p></div>' if kisa else ""}
    {govde}
    <h2 id="questions">Common questions</h2>
    {sss_html(r["sss"])}
    {kaynak}
    <p class="kunye-satir">Written by {e(AYAR["ad"])}. Last updated: <time datetime="{{SON}}">{{SON_YAZI}}</time></p>
  </article>
</div>'''


def ilgili_urunler(kok, baslik, sluglar):
    return f'''<section class="bolum siva" aria-labelledby="ilgili"><div class="kap">
  {bolum_bas(baslik, ("All tiles", f"{kok}tiles/"), "", "ilgili")}
  <ul class="urunler">{"".join(urun_kart(URUN[s], kok) for s in sluglar if s in URUN)}</ul>
</div></section>'''


def rehber_sayfalari():
    for i, r in enumerate(I.REHBERLER):
        sonraki = I.REHBERLER[(i + 1) % len(I.REHBERLER)]

        def govde(kok, r=r, sonraki=sonraki):
            return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>{e(r["baslik"])}</h1>
  <p class="giris">{e(r["aciklama"])}</p>
</div></div>
<div class="genis alcak">{resim(kok, *r["gorsel"], "max(100vw, 528px)" if r["gorsel"][1] == "derz" else "100vw", oncelik=True)}</div>
{makale(kok, r)}
{ilgili_urunler(kok, "Tiles in this guide", r["ilgili"])}
<section class="bolum sonraki"><div class="kap"><a href="{kok}guides/{sonraki["slug"]}/"><span>Next guide</span><strong>{e(sonraki["baslik"])}</strong></a></div></section>'''

        yol = f"guides/{r['slug']}/"
        sayfa(yol, baslik=r["seo"], aciklama=r["meta"], govde=govde, konum=[ANA, ("Guides", "guides/"), (r["kisa_baslik"], yol)], aktif="guides", og=f"guide-{r['slug']}",
              og_tur="article", ilk=r.get("ilk"), ana_gorsel=r["gorsel"], sema=S.birlikte(S.ek_makale(r), S.ek_sss(r["sss"])),
              ara={"t": "Guide", "k": " ".join([r["ozet"], *[s for s, _ in r["sss"]]]) + " " + re.sub(r"<[^>]+>|\{[^}]*\}", " ", r["govde"])[:1400].rsplit(" ", 1)[0]})

    # Sözlük
    z = I.SOZLUK

    def sozluk(kok):
        harfler = {}
        sirali = sorted(z["terimler"], key=lambda t: t[1].casefold())
        for t in sirali:
            harfler.setdefault(t[1][0].upper(), []).append(t)
        nav = "".join(f'<li><a href="#{ts[0][0]}">{h}</a></li>' for h, ts in harfler.items())
        govde = "".join(
            f'<div class="terim" id="{i}"><dt><dfn>{e(ad)}</dfn></dt><dd>{e(tanim)}{"".join(f" <a href={chr(34)}{kok}{y}{chr(34)}>{e(b)}</a>" for b, y in bag)}</dd></div>'
            for ts in harfler.values() for i, ad, tanim, bag in ts)
        return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>{e(z["baslik"])}</h1>
  <p class="giris">{e(z["aciklama"])}</p>
</div></div>
<div class="kap yazi-duzen">
  <nav class="harfler" aria-label="Jump to a letter"><ol>{nav}</ol></nav>
  <div><dl class="sozluk">{govde}</dl>
  <h2 id="questions">Common questions</h2>{sss_html(z["sss"])}
  <p class="kunye-satir">Written by {e(AYAR["ad"])}. Last updated: <time datetime="{{SON}}">{{SON_YAZI}}</time></p></div>
</div>'''

    yol = f"guides/{z['slug']}/"
    sayfa(yol, baslik=z["seo"], aciklama=z["meta"], govde=sozluk, konum=[ANA, ("Guides", "guides/"), (z["kisa_baslik"], yol)], aktif="guides", og=f"guide-{z['slug']}", ilk=z["ilk"],
          sema=S.birlikte(S.ek_sozluk(z), S.ek_sss(z["sss"])), ara={"t": "Guide", "k": " ".join(f"{a} {t[:80].rsplit(' ', 1)[0]}" for _, a, t, _ in z["terimler"])})

    # Rehber listesi
    def liste(kok):
        terimler = "".join(f'<li><a href="{kok}guides/{z["slug"]}/#{i}">{e(ad)}</a></li>' for i, ad, _, _ in z["terimler"] if i in ("c2te", "calibre", "faience", "glaze", "grout", "pei", "porcelain", "rectified", "shade", "slip-rating", "terrazzo", "wastage"))
        return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>Guides to choosing tiles</h1>
  <p class="giris">Six guides on material, size, grout and laying. Each one opens with a short answer in a single paragraph, then explains it with tables and examples.</p>
</div></div>
<section class="bolum ilk"><div class="kap"><h2 class="gizli">Guides</h2><ul class="rehberler">{rehber_kartlari(kok, I.REHBERLER)}</ul></div></section>
<section class="bolum siva" aria-labelledby="araclar"><div class="kap">
  {bolum_bas("Calculators", None, "", "araclar")}
  <ul class="tanimlar iki-sutun"><li><a href="{kok}tile-calculator/"><h3>{e(I.HESAP["baslik"])}</h3></a><p>{e(I.HESAP["aciklama"])}</p></li><li><a href="{kok}grout-calculator/"><h3>{e(I.DERZ_HESAP["baslik"])}</h3></a><p>{e(I.DERZ_HESAP["aciklama"])}</p></li></ul>
</div></section>
<section class="bolum" aria-labelledby="sozluk"><div class="kap">
  {bolum_bas("Tile glossary", (f"All {len(z['terimler'])} terms", f"{kok}guides/{z['slug']}/"), "", "sozluk")}
  <ul class="terimler">{terimler}</ul>
</div></section>'''

    sayfa("guides/", baslik="Tile guides: how to choose, lay and measure",
          aciklama="Ceramic or porcelain, which grout, which tile for a bathroom, how many tiles in 1 m²? Tile guides with tables, a glossary and calculators.",
          govde=liste, konum=[ANA, ("Guides", "guides/")], aktif="guides", tur_="CollectionPage", og="guides",
          sema=S.ek_sayfa_listesi([(r["baslik"], f"guides/{r['slug']}/") for r in I.REHBERLER + [z]] + [(I.HESAP["baslik"], "tile-calculator/"), (I.DERZ_HESAP["baslik"], "grout-calculator/")], "Tile guides"),
          ara={"t": "Page", "k": "guides advice how to choose glossary"})


# ——— Hesaplama araçları ———
def yuzey_satiri(ad="", en="", boy=""):
    """Tek yüzey ya da boşluk satırı. İlk satırlar HTML'de hazır durur, yenilerini betik <template>'ten kopyalar."""
    return (f'<div class="yuzey-satir"><label>Name<input name="ad" value="{ad}" autocomplete="off"></label><label>Width, m<input name="en" value="{en}" inputmode="decimal" autocomplete="off"></label>'
            f'<label>Height, m<input name="boy" value="{boy}" inputmode="decimal" autocomplete="off"></label><button type="button" class="sil" aria-label="Remove this row">'
            '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><path d="m5 5 10 10M15 5 5 15" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></button></div>')


def hesaplama():
    h = I.HESAP

    def govde(kok):
        return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>{e(h["baslik"])}</h1>
  <p class="giris">{e(h["aciklama"])}</p>
</div></div>
<div class="kap">
  <form class="arac" data-tam-hesap autocomplete="off">
    <div class="arac-giris">
      <fieldset><legend>Surfaces to cover</legend><div data-yuzeyler>{yuzey_satiri("Wall 1", "3", "2.4")}</div><button type="button" class="bag" data-yuzey-ekle>Add a surface</button></fieldset>
      <fieldset><legend>Openings to take off</legend><div data-bosluklar>{yuzey_satiri("Door", "0.9", "2.1")}</div><button type="button" class="bag" data-bosluk-ekle>Add an opening</button></fieldset>
      <fieldset class="arac-urun"><legend>Tile</legend>
        <label>Product<select name="urun"><option value="" data-kutu="">Another tile</option>{kutu_secenekleri()}</select></label>
        <label>One box, m²<input name="kutu" value="0.50" inputmode="decimal" autocomplete="off"></label>
        <label>Wastage<select name="fire"><option value="5">5% large, simple area</option><option value="10" selected>10% straight layout</option><option value="15">15% diagonal, patterned</option><option value="20">20% many corners</option></select></label>
      </fieldset>
    </div>
    <div class="arac-sonuc">
      <figure><svg data-cizim viewBox="0 0 640 400" role="img" aria-label="Scale drawing of the surfaces you entered"></svg><figcaption>All surfaces are drawn to the same scale.</figcaption></figure>
      <p class="hesap-sonuc" role="status"><strong data-sonuc="kutu">12 boxes</strong> <span data-sonuc="aciklama">5.31 m² net becomes 5.84 m² with 10% wastage. That is about 585 tiles; the boxes you buy cover 6.00 m².</span></p>
      <p class="eylem"><a class="dugme" href="{kok}contact/#form" data-ulas-tam>Contact us</a></p>
    </div>
  </form>
  <noscript><p class="ozet">The calculator needs JavaScript. The formula is (total area − openings) × (1 + wastage) ÷ m² per box, rounded up.</p></noscript>
</div>
<template id="yuzey-sablon">{yuzey_satiri()}</template>
{makale(kok, h)}
{ilgili_urunler(kok, "Start your calculation with these tiles", ["cobalt-glaze", "white-vein", "compass", "deep-blue"])}'''

    sayfa("tile-calculator/", baslik=h["seo"], aciklama=h["aciklama"], govde=govde, konum=[ANA, ("Tile calculator", "tile-calculator/")], aktif="calculator", og="tile-calculator",
          sema=S.birlikte(S.ek_arac(h["baslik"], h["aciklama"], ["Several surfaces", "Doors and windows taken off", "Wastage", "Number of boxes and tiles"]), S.ek_sss(h["sss"])),
          ara={"t": "Tool", "k": "tile calculator how many boxes tiles square metre m2 wastage area"})

    d = I.DERZ_HESAP

    def derz(kok):
        hazir = "".join(f'<option value="{a}|{b}|{k}|{m}"{" selected" if ad == "10×10" else ""}>{ad} cm</option>' for ad, a, b, k, m in (
            ("2.5×2.5", "2.5", "2.5", 5, 2), ("7.5×15", "7.5", 15, 8, 2), ("7.5×30", "7.5", 30, 8, 2), ("10×10", 10, 10, 8, 3), ("15×15", 15, 15, 8, 3), ("20×20", 20, 20, 8, 3), ("30×60", 30, 60, 9, 2), ("40×40", 40, 40, 9, 3), ("60×60", 60, 60, 9, 2), ("60×120", 60, 120, 9, 2), ("80×80", 80, 80, 10, 2)))
        kg = derz_kg(10, 10, 8, 3)
        return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>{e(d["baslik"])}</h1>
  <p class="giris">{e(d["aciklama"])}</p>
</div></div>
<div class="kap">
  <form class="arac derz-arac" data-derz-hesap autocomplete="off">
    <div class="arac-giris">
      <fieldset class="arac-urun"><legend>Area and tile</legend>
        <label>Area, m²<input name="alan" value="10" inputmode="decimal" autocomplete="off"></label>
        <label>Common size<select name="hazir">{hazir}<option value="">Another size</option></select></label>
        <label>Tile width, cm<input name="en" value="10" inputmode="decimal" autocomplete="off"></label>
        <label>Tile length, cm<input name="boy" value="10" inputmode="decimal" autocomplete="off"></label>
        <label>Tile thickness, mm<input name="kalinlik" value="8" inputmode="decimal" autocomplete="off"></label>
        <label>Joint width, mm<input name="derz" value="3" inputmode="decimal" autocomplete="off"></label>
      </fieldset>
      <p class="hesap-sonuc" role="status"><strong data-sonuc="kg">{sayi_yaz(math.ceil(kg * 110 - 1e-9) / 10, 1)} kg</strong> <span data-sonuc="aciklama">For 10 m², including 10% extra. 1 m² takes {sayi_yaz(kg)} kg.</span></p>
    </div>
    <figure><svg data-derz-cizim viewBox="0 0 320 200" role="img" aria-label="Scale section through tile, grout and adhesive"></svg><figcaption>Section: tile thickness and joint width are drawn to the same scale.</figcaption></figure>
  </form>
</div>
{makale(kok, d)}'''

    yol = "grout-calculator/"
    sayfa(yol, baslik=d["seo"], aciklama=d["aciklama"], govde=derz, konum=[ANA, ("Guides", "guides/"), ("Grout calculator", yol)], aktif="calculator", og="grout-calculator", ilk=d["ilk"],
          sema=S.birlikte(S.ek_arac(d["baslik"], d["aciklama"], ["Consumption by tile size", "Joint width and tile thickness", "10% extra included"]), S.ek_sss(d["sss"])),
          ara={"t": "Tool", "k": "grout calculator how many kilos kg consumption coverage m2"})


# ——— Mekânlar ———
def mekanlar():
    def govde(kok):
        p = []
        for i, m in enumerate(I.MEKANLAR):
            isaret = "".join(f'<li style="--x:{x}%;--y:{y}%"><a href="{kok}tiles/{s}/">{e(URUN[s]["ad"])}</a></li>' for s, (x, y) in m["isaret"].items())
            karolar = "".join(f'<li><a href="{kok}tiles/{s}/">{resim(kok, "kart", s, "", "84px")}<span><strong>{e(URUN[s]["ad"])}</strong>{e(URUN[s]["varsayilan"])} cm {e(tur_ad(URUN[s]))}</span></a></li>' for s in m["urunler"])
            odada = f'<li><a class="bag" href="{kok}room-visualiser/#wall={m["odada"][0]}&amp;floor={m["odada"][1]}">Try this pair in a room</a></li>' if "odada" in m else ""
            p.append(f'''<section class="mekan" id="{m["slug"]}" aria-labelledby="{m["slug"]}-baslik">
  <div class="mekan-gorsel">{resim(kok, "mekan", m["slug"], m["alt"], "100vw", oncelik=i == 0)}<ul class="isaretler">{isaret}</ul></div>
  <div class="kap mekan-metin">
    <h2 id="{m["slug"]}-baslik"><span>{e(m["mekan"])}</span> {e(m["baslik"])}</h2>
    <div class="metin"><p>{e(m["metin"])}</p><p><strong>Grout:</strong> {e(m["derz"])}</p><p><strong>Tip:</strong> {e(m["ipucu"])}</p></div>
    <ul class="mekan-karo">{karolar}{odada}</ul>
  </div>
</section>''')
        return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>Tile combinations, room by room</h1>
  <p class="giris">Which tile looks good next to which? We paired eight tiles in four rooms. The scenes are 3D visualisations, with the tiles laid at their real size. <a href="{kok}about/#how-we-work">How we make them</a></p>
</div></div>
{"".join(p)}'''

    sayfa("inspiration/", baslik="Tile combinations: kitchen, bathroom, hallway",
          aciklama="Blue splashback with a white marble-effect floor, green shower wall with terrazzo: tile combinations and grout tips for four rooms, all shown in 3D.",
          govde=govde, konum=[ANA, ("Rooms", "inspiration/")], aktif="inspiration", tur_="CollectionPage", og="inspiration", sema=S.ek_mekanlar, ana_gorsel=("mekan", "kitchen", mekan_alt("kitchen")),
          ara={"t": "Page", "k": "rooms inspiration ideas combinations kitchen bathroom hallway entrance living room decor"})


# ——— Kurumsal sayfalar ———
def kurumsal():
    hakkimizda()
    iletisim()
    sss_sayfasi()
    kosul_sayfalari()


def hakkimizda():
    firma = [(a, b) for a, b in (("Company", None if bos(AYAR["veri_sorumlusu"]) else AYAR["veri_sorumlusu"]), ("Address", adres_metni()), ("Phone", None if bos(AYAR["telefon"]) else telefon_bag(AYAR["telefon"])),
                                 ("Email", None if bos(AYAR["eposta"]) else eposta_bag(AYAR["eposta"])), ("MERSIS number", None if bos(AYAR["mersis"]) else AYAR["mersis"])) if b]

    def govde(kok):
        firma_html = f'<section class="bolum siva"><div class="kap iki"><h2>Company details</h2>{kunye_html(firma)}</div></section>' if firma else ""
        return f'''
<div class="sayfa-bas"><div class="kap">
  <h1>We think about tiles where they are laid</h1>
  <p class="giris">{e(AYAR["aciklama"])}</p>
</div></div>
<div class="genis">{resim(kok, "odada", "chalk-glaze", oda_alt("chalk-glaze"), "max(100vw, 416px)", oncelik=True)}</div>
<section class="bolum"><div class="kap iki">
  <h2>You never see just one tile</h2>
  <div class="metin buyuk">
    <p>Tiles are usually chosen from a catalogue page or a single piece held in the hand. On the wall, that piece sits next to hundreds of others: the grout lines form a grid, the glaze catches the light and the pattern repeats.</p>
    <p>That is why Tayland Tiles shows the whole surface. We show every tile laid at its real size, help you choose the grout and work out how many boxes you need from the start.</p>
    <p>Our range runs from gloss ceramic wall tiles to large-format porcelain, and from mosaic to patterned tiles and terracotta.</p>
  </div>
</div></section>
<section class="bolum siva"><div class="kap">
  <h2 id="how-we-work">How we work</h2>
  <ul class="tanimlar">
    <li><h3>The surface first</h3><p>We show tiles as a finished surface, laid at their real size in 3D.</p></li>
    <li><h3>Clear information</h3><p>Size, finish, box contents and where to use the tile appear in the same order on every product page.</p></li>
    <li><h3>The right quantity</h3><p>Too few tiles stop the job and too many waste money. Our figures include wastage.</p></li>
    <li><h3>Decide with a sample</h3><p>See in your hand what you saw on screen, and ask for a sample before you decide.</p></li>
  </ul>
  <p class="eylem"><a class="dugme" href="{kok}contact/#form">Contact us</a><a class="bag" href="{kok}tiles/">See the tiles</a></p>
</div></section>
{firma_html}'''

    sayfa("about/", baslik="About us", aciklama="Tayland Tiles shows every tile as a finished surface, at its real size, with its grout and the right number of boxes. Read how we work and what we offer.",
          govde=govde, konum=[ANA, ("About", "about/")], aktif="about", tur_="AboutPage", sema=S.ek_hakkinda, ara={"t": "Page", "k": "about us company brand who we are"})


def iletisim():
    wa = whatsapp_url()
    bilgi = [(a, b) for a, b in (("Phone", None if bos(AYAR["telefon"]) else telefon_bag(AYAR["telefon"])), ("WhatsApp", f'<a href="{wa}">{e(AYAR["whatsapp"])}</a>' if wa else None),
                                 ("Email", None if bos(AYAR["eposta"]) else eposta_bag(AYAR["eposta"])), ("Address", f"<address>{e(adres_metni())}</address>" if adres_metni() else None)) if b]
    bilgi += [(s["gunler"], s["saat"]) for s in AYAR["calisma_saatleri"] if not bos(s["saat"])]
    eposta = "" if bos(AYAR["eposta"]) else AYAR["eposta"]

    def govde(kok):
        secenek = "".join(f'<option value="{u["slug"]}">{e(u["ad"])}</option>' for u in sorted(URUNLER, key=lambda x: x["ad"]))
        return f'''
<div class="sayfa-bas"><div class="kap">
  <h1>Contact us for quotes, samples and advice</h1>
  <p class="giris">Tell us the tile and the number of boxes and we will reply with a quote. You can also ask for a sample before you decide.</p>
</div></div>
<div class="kap iletisim">
  <form class="form" id="form" data-eposta-form data-eposta="{e(eposta)}"{f' data-whatsapp="{wa}"' if wa else ""}>
    <h2>Contact form</h2>
    <label>Topic<select name="topic"><option value="quote">Price quote</option><option value="sample">Sample request</option><option value="installation">Installation question</option><option value="other">Other</option></select></label>
    <label>Tile<select name="product"><option value="">Not chosen yet</option>{secenek}</select></label>
    <label class="tam">Size and quantity<input name="quantity" autocomplete="off" placeholder="60×120 cm, 12 boxes"></label>
    <label>Your name<input name="name" autocomplete="name" required></label>
    <label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
    <label class="tam">Email<input name="email" type="email" autocomplete="email"></label>
    <label class="tam">Your message<textarea name="message" rows="6" required></textarea></label>
    <div class="tam eylem"><button class="dugme" type="submit">{"Prepare the email" if eposta else "Prepare the message"}</button>{f'<button class="dugme ikincil" type="submit" data-kanal="whatsapp">Send with WhatsApp</button>' if wa else ""}</div>
    <p class="tam not">{"The form opens your email app; what you write is not stored on this site." if eposta else "What you write is not stored on this site."} <a href="{kok}privacy/">Privacy notice</a></p>
    <div class="tam hazir-mesaj" data-form-durum role="status" hidden></div>
  </form>
  <div class="iletisim-yan">
    {f"<h2>Contact details</h2>{kunye_html(bilgi)}" if bilgi else ""}
    <h2>How a quote works</h2>
    <ol class="adimlar">
      <li><strong>Calculate.</strong> Enter your measurements on the product page to get the number of boxes.</li>
      <li><strong>Send.</strong> The "Contact us" button adds the tile, the size and the number of boxes to this form.</li>
      <li><strong>Get your quote.</strong> We write back with the price and the <a href="{kok}delivery/">delivery</a> details.</li>
      <li><strong>Accept.</strong> Once you accept, we arrange payment and delivery together.</li>
    </ol>
    <div class="iletisim-resim">{resim(kok, "yuzey", "emerald-glaze", "", "(min-width: 1000px) max(49vw, 640px), 100vw")}</div>
  </div>
</div>'''

    sayfa("contact/", baslik="Contact us: tile quotes and samples", aciklama="Get a price quote for tiles, ask for a sample or send us an installation question. Just add the tile, the size and the number of boxes to the form.",
          govde=govde, konum=[ANA, ("Contact", "contact/")], aktif="contact", tur_="ContactPage", sema=S.ek_magaza,
          ara={"t": "Page", "k": "contact address phone sample quote price whatsapp"})


SSS_BAGLAR = {  # soru grubunun yanında duran bağlantılar
    "Products and choosing": [(REHBER[r]["kisa_baslik"], f"guides/{r}/") for r in ("ceramic-or-porcelain", "choosing-bathroom-tiles")] + [("Tile glossary", f"guides/{I.SOZLUK['slug']}/")],
    "Calculating": [("Tile calculator", "tile-calculator/"), ("Grout calculator", "grout-calculator/"), (REHBER["tile-sizes"]["kisa_baslik"], "guides/tile-sizes/")],
    "Ordering and delivery": [("Delivery", "delivery/"), ("Returns and exchanges", "returns/")],
}


def sss_sayfasi():
    gruplar = [(ad, sorular_dolu(s)) for ad, s in I.GENEL_SSS]
    tum = [x for _, s in gruplar for x in s]

    def govde(kok):
        def baglar(ad):
            return '<ul class="baglar">' + "".join(f'<li><a class="bag" href="{kok}{y}">{e(b)}</a></li>' for b, y in SSS_BAGLAR.get(ad, ())) + "</ul>"
        ic = "".join(f'<section class="bolum ince"><div class="kap iki"><div><h2>{e(ad)}</h2>{baglar(ad)}</div>{sss_html(s, i == 0)}</div></section>' for i, (ad, s) in enumerate(gruplar) if s)
        return f'''
<div class="sayfa-bas"><div class="kap">
  <h1>Questions and answers about tiles</h1>
  <p class="giris">Short answers on choosing, calculating and ordering. If yours is missing, <a href="{kok}contact/#form">write to us</a>.</p>
</div></div>
<div class="genis serit-bant">{resim(kok, "yuzey", "light-speckle", "", "100vw", oncelik=True)}</div>{ic}'''

    sayfa("faq/", baslik="Tile FAQ: choosing, quantities and orders", aciklama="Ceramic or porcelain, which tile for a bathroom floor, how many boxes to buy and how to order? Short answers to common questions about tiles.",
          govde=govde, konum=[ANA, ("Questions and answers", "faq/")], tur_="FAQPage", sema=S.ek_soru_sayfasi(tum), ara={"t": "Page", "k": "faq " + " ".join(s for s, _ in tum)})


def duz_sayfa(yol, baslik, h1, aciklama, giris, bolumler, *, eksik, karo, ad=None):
    """Koşul sayfaları. bolumler: (kimlik, başlık, html ya da None). Bilgisi eksik sayfa dizine kapalı kalır."""
    dolu = [(i, b, h) for i, b, h in bolumler if h]
    metin = "".join(f'<h2 id="{i}">{b}</h2>{h}' for i, b, h in dolu)

    def govde(kok):
        return f'''
<div class="sayfa-bas"><div class="kap"><h1>{e(h1)}</h1><p class="giris">{e(giris)}</p></div></div>
<div class="genis serit-bant">{resim(kok, "yuzey", karo, "", "100vw", oncelik=True)}</div>
<div class="kap yazi-duzen">
  <nav class="icindekiler" aria-label="On this page"><h2>On this page</h2><ol>{icindekiler(metin)}</ol></nav>
  <article class="metin">{metin.replace("{kok}", kok)}<p class="kunye-satir">Last updated: <time datetime="{{SON}}">{{SON_YAZI}}</time></p></article>
</div>'''
    sayfa(yol, baslik=baslik, aciklama=aciklama, govde=govde, konum=[ANA, (ad or h1, yol)], noindex=eksik, ara={"t": "Page", "k": f"{h1} {giris}"})


def kosul_sayfalari():
    K = {a: kosul(a) for a in ("teslimat_bolgeleri", "teslimat_suresi", "teslimat_ucreti", "iade_suresi", "iade_kosullari", "bildirim_suresi", "hukuki_sebep", "aktarim")}
    eposta = None if bos(AYAR["eposta"]) else eposta_bag(AYAR["eposta"])
    yaz = eposta or '<a href="{kok}contact/#form">contact form</a>'

    bolge = "".join(x for x in (f"<p>We deliver to: {e(K['teslimat_bolgeleri'])}.</p>" if K["teslimat_bolgeleri"] else "",
                                f"<p>Products in stock are delivered within {e(K['teslimat_suresi'])} working days.</p>" if K["teslimat_suresi"] else ""))
    duz_sayfa("delivery/", "Tile delivery: areas, times and checks", "Delivery", "Where we deliver tiles, how long it takes and what it costs. What to check when the boxes arrive and how to store them until the tiles are laid.",
              "What to check when your tiles arrive and how to store the boxes until they are laid.", [
                  ("areas", "Areas and times", (bolge or "<p>Delivery areas and times depend on the tile and the quantity.</p>") + "<p>We confirm the exact date when you accept the quote.</p>"),
                  ("cost", "Delivery cost", f"<p>{e(K['teslimat_ucreti'])}.</p>" if K["teslimat_ucreti"] else "<p>The cost depends on the address and the number of boxes. It appears as a separate line in your quote.</p>"),
                  ("check", "Check on arrival", "<ul><li>Compare the number of boxes with the delivery note.</li><li>Look for dents and damp, and listen for broken pieces. Have any damaged box recorded in writing before you accept it.</li><li>Check that the batch and shade printed on the boxes are the same.</li></ul>"),
                  ("storage", "Storing the tiles", "<p>Keep the boxes on a dry, flat floor, on a pallet if possible. Before you start, open a few boxes and mix the tiles as you lay them, so natural differences in tone spread evenly.</p>"),
              ], karo="travertine-sand", eksik=not all(K[x] for x in ("teslimat_bolgeleri", "teslimat_suresi", "teslimat_ucreti")))

    kos = (f"<p>You can return unopened, undamaged boxes within {e(K['iade_suresi'])} days of delivery.</p>" if K["iade_suresi"] else "") + (f"<p>{e(K['iade_kosullari'])}.</p>" if K["iade_kosullari"] else "")
    duz_sayfa("returns/", "Tile returns and exchanges", "Returns and exchanges", "How to return unopened boxes of tiles, how to report a damaged or wrong delivery, and what you should know about tiles that are already laid.",
              "What to do with leftover, damaged or wrong tiles.", [
                  ("leftover-boxes", "Leftover boxes", (kos or "<p>Only unopened, undamaged boxes can be returned. Ask for the time limit and conditions in writing in your quote before you order.</p>") + "<p>Your legal right of withdrawal as a consumer in distance sales is not affected.</p>"),
                  ("damaged-or-wrong", "Damaged or wrong tiles", f"<p>If tiles arrive damaged or do not match your order, tell us {('within ' + e(K['bildirim_suresi']) + ' of delivery') if K['bildirim_suresi'] else 'before they are laid'} and include a photo: {yaz}.</p>"),
                  ("laid-tiles", "Tiles already laid", "<p>We cannot take back tiles that have been laid, cut or touched by adhesive. Check the product, the shade and the batch before you start.</p>"),
              ], karo="night-vein", eksik=not all(K[x] for x in ("iade_suresi", "iade_kosullari", "bildirim_suresi")))

    unvan = None if bos(AYAR["veri_sorumlusu"]) else AYAR["veri_sorumlusu"]
    duz_sayfa("privacy/", "Privacy notice", "Privacy notice", "Which personal data Tayland Tiles uses for quotes and enquiries and why, what stays in your browser, and your rights under Turkish data protection law.",
              "Why we use your personal data and what rights you have.", [
                  ("controller", "Data controller", f"<p>{e(', '.join(x for x in (unvan or AYAR['ad'], adres_metni()) if x))}</p>"),
                  ("data", "Data we use and why", "<p>When you ask for a quote or write to us, we use the name, phone number, email address and message you share only to answer your request." + (f" Legal basis: {e(K['hukuki_sebep'])}." if K["hukuki_sebep"] else "") + "</p>"),
                  ("browser", "What stays in your browser", "<p>This site uses no cookies and stores no data in your browser. The contact form opens your email app with what you have written; nothing is saved on this site. Fonts and all other files load from this site's own server, and the pages do not connect to third-party services.</p>"),
                  ("sharing", "Sharing", f"<p>{e(K['aktarim'])}.</p>" if K["aktarim"] else None),
                  ("rights", "Your rights", f"<p>Article 11 of the Turkish Personal Data Protection Law No. 6698 (KVKK) gives you the right to learn whether we process your data, to ask for details, to have it corrected or deleted, and the other rights listed in the law. Send us your request: {yaz}.</p>"),
              ], karo="chalk-glaze", eksik=not (unvan and adres_metni() and eposta and K["hukuki_sebep"] and K["aktarim"]))


# ——— Arama, 404 ———
def arama_ve_404():
    def ara(kok):
        oneri = "".join(f'<li><a href="{kok}search/?q={q}">{q}</a></li>' for q in ("blue", "marble", "60x120", "bathroom", "grout"))
        return f'''
<div class="sayfa-bas"><div class="kap">
  <h1>What are you looking for?</h1>
  <form class="arama-form" role="search" data-arama action="{kok}search/"><label class="gizli" for="arama-girdi">Search the site</label>
    <input id="arama-girdi" type="search" name="q" placeholder="Porcelain, mosaic, grout, 60x120" autocomplete="off"><button class="dugme" type="submit">Search</button></form>
  <ul class="terimler" data-arama-oneri>{oneri}</ul>
  <p class="sayac" data-arama-bilgi role="status"></p>
</div></div>
<div class="kap"><ul class="arama-sonuc" data-arama-sonuc></ul></div>'''

    sayfa("search/", baslik="Search", aciklama="Search the tiles, material pages and guides on the Tayland Tiles site.", govde=ara, konum=[ANA, ("Search", "search/")], noindex=True)

    def bulunamadi(kok):
        return f'''
<div class="eksik">
  <div class="eksik-duvar">{resim(kok, "mekan", "eksik", "", "100vw", oncelik=True)}</div>
  <div class="kap"><h1>This tile is missing</h1><p class="giris">The page you are looking for may have moved, or it may never have existed.</p>
  <p class="eylem"><a class="dugme" href="{kok}tiles/">See the tiles</a><a class="bag" href="{kok}search/">Search</a><a class="bag" href="{kok}">Home</a></p></div>
</div>'''
    sayfa("404.html", baslik="Page not found", aciklama="The page you are looking for may have moved or may never have existed. Go back to the tiles or search the site.", govde=bulunamadi, noindex=True)


def hepsi():
    anasayfa()
    odada_dene()
    koleksiyonlar()
    malzeme_sayfalari()
    urun_sayfalari()
    rehber_sayfalari()
    hesaplama()
    mekanlar()
    kurumsal()
    arama_ve_404()
