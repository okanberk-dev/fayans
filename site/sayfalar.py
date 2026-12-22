# -*- coding: utf-8 -*-
"""Sayfa şablonları. Her işlev bir ya da daha çok sayfa üretir; metinler icerik.py'de durur."""
import json
import math

import icerik as I
import sema as S
from cizim import derz_kg, yerlestir
from gorsel.olcu import olcu
from ortak import (AYAR, DERZ_RENK, GORSEL, KATEGORI, REHBER, URUN, URUNLER, adres_metni, bas_harf, bolum_bas, bos, e, ebat_metni, ebat_sayi, ebat_x,
                   ek_dan, eposta_bag, fire_orani, gorsel_url, icindekiler, karo_renk, kisa_bilgi, kisalt, kosul, kunye_html, kutu_m2, m2_tr, resim, sayfa, sayi_kisa, sayi_tr,
                   sirali_urunler, sorular_dolu, sss_html, srcset, tablo, telefon_bag, tur, tur_ad, urun_kart, whatsapp_url)

ANA = ("Ana sayfa", "")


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
            return resim(kok, "kart", "kirec-sir", "", "100vw", oncelik=True)
        for u in ("avif", "webp"):
            if slug == "dar" and u == "webp":
                continue
            m = f' media="{medya}"' if medya else ""
            p.append(f'<source{m} type="image/{u}" srcset="{srcset(kok, "duvar", slug, u)}" sizes="100vw" width="{b["en"]}" height="{b["boy"]}">')
    d = GORSEL["duvar/dar"]
    return ('<picture>' + "".join(p) + f'<img src="{kok}{gorsel_url("duvar", "dar", 1080)}" width="{d["en"]}" height="{d["boy"]}" '
            'alt="Pencere ışığı vuran, kırık beyaz sırlı 10×10 cm duvar seramiği" fetchpriority="high"></picture>')


MALZEME_GORSEL = {"duvar-seramigi": "zumrut-sir", "mermer-gorunumlu-porselen": "damar-beyaz", "terrazzo-gorunumlu-porselen": "micir-acik", "beton-ve-tas-gorunumlu-porselen": "traverten-kum",
                  "desenli-karo": "pergel", "mozaik": "derin-mavi", "pismis-toprak": "toprak"}


def malzemeler(kok):
    """Anasayfadaki malzeme galerisi; son kutu kararsız kalanı rehbere götürür."""
    p = []
    for k in I.KATEGORILER:
        adlar = ", ".join(u["ad"] for u in sirali_urunler() if u["kategori"] == k["slug"])
        p.append(f'<li><a href="{kok}malzeme/{k["slug"]}/">{resim(kok, "yuzey", MALZEME_GORSEL[k["slug"]], "", "(min-width: 900px) 22vw, 44vw", kutu=.8)}{levha(k["ad"], adlar)}</a></li>')
    r = REHBER["seramik-mi-porselen-mi"]
    p.append(f'<li class="soru"><a href="{kok}rehber/{r["slug"]}/"><span>Kararsız mısınız?</span><strong>{e(r["kisa_baslik"])}</strong></a></li>')
    return f'<ul class="galeri malzemeler">{"".join(p)}</ul>'


def kutu_secenekleri(secili=("kobalt-sir", "10×10")):
    return "".join(
        f'<option value="{u["slug"]}|{x["ebat"]}" data-ebat="{e(x["ebat"])}" data-renk="{karo_renk(u)}" data-kutu="{m2_tr(kutu_m2(x["ebat"], x["kutu_adet"]))}"{" selected" if (u["slug"], x["ebat"]) == secili else ""}>{e(u["ad"])}, {e(x["ebat"])} cm</option>'
        for u in sirali_urunler() for x in u["ebatlar"])


# İki ve üç ürünlük listelerde kart daha geniştir (sirli.css, .az-2 ve .az-3)
KART_BOY = {2: {"sizes": "(min-width: 1120px) 504px, 47vw"}, 3: {"sizes": "(min-width: 640px) 30vw, 48vw"}}


def rehber_kartlari(kok, rehberler):
    boy = "(min-width: 640px) 31vw, 100vw" if len(rehberler) == 3 else "(min-width: 900px) 31vw, (min-width: 640px) 46vw, 100vw"
    return "".join(
        f'<li><a href="{kok}rehber/{r["slug"]}/">{resim(kok, *r["gorsel"][:2], "", boy, kutu=1.6)}<h3>{e(r["kisa_baslik"])}</h3></a><p>{e(r["aciklama"])}</p></li>'
        for r in rehberler)


# ——— Canlı oda (static/js/oda.js) ———
def en_yakin_derz(renk):
    return min(DERZ_RENK, key=lambda d: abs(int(d[0][3:5], 16) - int(renk[3:5], 16)))[0]


def oda_verisi(duvar, zemin, gosteri=None):
    """Odanın kamerası, ışık katmanları ve bütün karoların döşeme ayarı. gosteri: ekrana gelince bir kez döşenecek eş."""
    b = GORSEL["_oda"]
    karolar = {}
    for u in sirali_urunler():
        on = onizleme_ayari(u)
        karolar[u["slug"]] = {"ad": u["ad"], "ebat": u["varsayilan"], "yer": [{"Duvar": "duvar", "Zemin": "zemin"}[a] for a in u["alan"]], "renk": karo_renk(u),
                              "desenler": on["desenler"][u["varsayilan"]], "derzYakin": en_yakin_derz(on["derzRenk"]),
                              **{k: on[k] for k in ("doku", "karo", "derz", "derzRenk", "desen", "parlak", "dalga", "oyna", "ton", "dokuCm", "dokuKare")}}
    return {**{k: b[k] for k in ("boyut", "kamera", "yari", "kaydir", "sinir", "duvar", "zemin", "notr", "olcek", "boylar")}, "surum": f"?v={b['ozet'][:8]}",
            "secili": {"duvar": duvar, "zemin": zemin}, "karolar": karolar, **({"gosteri": dict(zip(("duvar", "zemin"), gosteri))} if gosteri else {})}


def oda_alt(slug):
    d, z = (URUN[x] for x in I.ODADA[slug])
    return f"Duvarı {d['ad']}, zemini {z['ad']} karoyla döşenmiş, küvetli ve pencereli banyo" if d is not z else f"Duvarı ve zemini {d['ad']} karoyla döşenmiş, küvetli ve pencereli banyo"


# Araç sayfasındaki odanın görsel boyu: sahnenin yüksekliği ekrana bağlıdır (sirli.css, .oda-tam .oda-sahne), görsel 1,6 oranındadır
ODA_BOY = "(min-width: 1100px) max(72vw, 160vh - 218px), max(100vw, 74vh)"


def oda_bileseni(kok, tam=False):
    """Canlı oda ve seçicileri. tam=False → anasayfadaki sade hâli (derz ve döşeme yok)."""
    duvar, zemin = I.ODADA[I.ODA_ILK]

    def karolar(alan, yer, secili):
        return (f'<div class="oda-karolar" role="group" aria-label="{alan} karosu" data-karolar="{yer}"{"" if yer == "duvar" else " hidden"}>' + "".join(
            f'<button type="button" data-karo="{u["slug"]}" aria-pressed="{"true" if u["slug"] == secili else "false"}"><img src="{kok}assets/karo/ornek/{u["slug"]}.webp" width="176" height="176" alt="" loading="lazy" decoding="async"><span>{e(u["ad"])}</span></button>'
            for u in sirali_urunler() if alan in u["alan"]) + "</div>")
    ek = ""
    if tam:
        on = onizleme_ayari(URUN[duvar])
        derzler = "".join(f'<button type="button" class="renkli" style="--c:{r}" data-derz="{r}" aria-pressed="{"true" if r == en_yakin_derz(on["derzRenk"]) else "false"}">{ad}</button>' for r, ad in DERZ_RENK)
        desen_sec = "".join(f'<button type="button" data-desen="{d}" aria-pressed="{"true" if d == on["desen"] else "false"}">{ad}</button>' for d, ad in on["desenler"][URUN[duvar]["varsayilan"]])
        ek = f'''
    <p class="oda-secili"><strong data-oda-secili="ad">{e(URUN[duvar]["ad"])}</strong> <span data-oda-secili="ebat">{e(URUN[duvar]["varsayilan"])} cm</span> <a href="{kok}urun/{duvar}/" data-oda-secili="bag">Ürün sayfası</a></p>
    <div class="oda-ince ayarlar"><fieldset><legend>Derz rengi</legend><div>{derzler}</div></fieldset><fieldset><legend>Döşeme</legend><div data-desenler>{desen_sec}</div></fieldset></div>
    <p class="eylem oda-eylem"><a class="dugme" href="{kok}iletisim/#form" data-oda-ulas="teklif">Bu seçimle teklif isteyin</a><button type="button" class="bag" data-oda-kopyala>Bağlantıyı kopyala</button><button type="button" class="bag" data-oda-indir>Görseli indir</button></p>'''
    return f'''<div class="oda{" oda-tam" if tam else ""}" data-oda>
  <div class="oda-gorus">
    <div class="oda-sahne" data-oda-sahne>{resim(kok, "odada", I.ODA_ILK, oda_alt(I.ODA_ILK), ODA_BOY if tam else "(min-width: 768px) 100vw, max(100vw, 90vh)", oncelik=tam)}<canvas aria-hidden="true" hidden></canvas></div>
    <div class="oda-isik" role="group" aria-label="Odanın ışığı"><button type="button" data-isik-git="0">Gündüz</button><input type="range" min="0" max="100" step="1" value="0" aria-label="Gündüzden akşama" aria-valuetext="Gündüz" data-isik autocomplete="off"><button type="button" data-isik-git="1">Akşam</button><button type="button" data-oda-yakin>Yakınlaş</button></div>
  </div>
  <form class="oda-ayar" data-oda-ayar autocomplete="off">
    <div class="oda-yuzey" role="group" aria-label="Karosu değişecek yüzey">
      <button type="button" data-yuzey="duvar" aria-pressed="true">Duvar <span data-oda-ad="duvar">{e(URUN[duvar]["ad"])}</span></button>
      <button type="button" data-yuzey="zemin" aria-pressed="false">Zemin <span data-oda-ad="zemin">{e(URUN[zemin]["ad"])}</span></button>
    </div>
    <div class="oda-liste">{karolar("Duvar", "duvar", duvar)}{karolar("Zemin", "zemin", zemin)}</div>{ek}
  </form>
  {js_veri("oda-veri", oda_verisi(duvar, zemin, None if tam else I.ODADA[I.ODA_GOSTERI]))}
</div>'''


def odada_dene():
    o = I.ODADA_DENE

    def govde(kok):
        kareler = "".join(
            f'''<li><a href="#duvar={I.ODADA[u["slug"]][0]}&amp;zemin={I.ODADA[u["slug"]][1]}">{resim(kok, "odada", u["slug"], oda_alt(u["slug"]), "(min-width: 900px) 31vw, 47vw")}</a><h3><a href="{kok}urun/{u["slug"]}/">{e(u["ad"])}</a></h3><p>{"Duvarda ve zeminde" if len(set(I.ODADA[u["slug"]])) == 1 else f"Zeminde {e(URUN[I.ODADA[u['slug']][1]]['ad'])}" if I.ODADA[u["slug"]][0] == u["slug"] else f"Duvarda {e(URUN[I.ODADA[u['slug']][0]]['ad'])}"}</p></li>'''
            for u in sirali_urunler() if u["slug"] in I.ODADA)
        bakis = "".join(f"<li><h3>{e(b)}</h3><p>{e(m)}</p></li>" for b, m in o["bakis"])
        return f'''
<div class="sayfa-bas tek-satir"><div class="kap">
  <h1>{e(o["h1"])}</h1>
  <p class="giris">{e(o["giris"])}</p>
</div></div>
{oda_bileseni(kok, True)}
<section class="bolum" aria-labelledby="bakis-baslik"><div class="kap">
  <h2 id="bakis-baslik">Bakarken neye dikkat etmeli?</h2>
  <ul class="tanimlar">{bakis}</ul>
</div></section>
<section class="bolum" aria-labelledby="kareler-baslik"><div class="kap">
  {bolum_bas("Aynı oda, on iki karo" if len(I.ODADA) == 12 else "Aynı oda, bütün karolar", ("Tüm ürünler", f"{kok}koleksiyonlar/"), "Oda ve ışık aynı, yalnızca karo değişiyor. Bir görsele dokunun, yukarıdaki odaya yüklensin.", "kareler-baslik")}
  <ul class="rehberler oda-kareler">{kareler}</ul>
</div></section>
<section class="bolum" aria-labelledby="sss-baslik"><div class="kap iki">
  <div><h2 id="sss-baslik">Sık sorulanlar</h2><ul class="baglar"><li><a class="bag" href="{kok}rehber/banyo-icin-karo-secimi/">Banyo için karo seçimi</a></li><li><a class="bag" href="{kok}rehber/derz-rengi-nasil-secilir/">Derz rengi nasıl seçilir?</a></li><li><a class="bag" href="{kok}fayans-hesaplama/">Kaç kutu gerekir?</a></li></ul></div>
  {sss_html(o["sss"], True)}
</div></section>'''

    sayfa("odada-dene/", baslik=o["baslik"], aciklama=o["aciklama"], govde=govde, konum=[ANA, ("Odada deneyin", "odada-dene/")], aktif="odada", ilk="2026-12-22",
          sema=S.birlikte(S.ek_arac("Karoyu odada deneyin", o["aciklama"], ["Duvar ve zemin karosu seçimi", "Gerçek karo ölçüsü ve derz payı", "Derz rengi ve döşeme düzeni", "Gündüz ve akşam ışığı"]), S.ek_sss(o["sss"])),
          ara={"t": "Araç", "k": "odada dene banyo fayans tasarım programı simülasyon canlı oda duvar zemin karo derz akşam ışık görselleştirme"})


def anasayfa():
    sorular = [(s, c) for _, grup in I.GENEL_SSS for s, c in grup if s in I.ANA_SORULAR]
    sorular = sorular_dolu(sorted(sorular, key=lambda x: I.ANA_SORULAR.index(x[0])))
    sirlar = ["kirec-sir", "kobalt-sir", "zumrut-sir"]

    def govde(kok):
        dugmeler = "".join(
            f'<button type="button" data-sir="{s}" data-ad="{e(URUN[s]["ad"])}" aria-pressed="{"true" if i == 0 else "false"}" style="--c:{karo_renk(URUN[s])}">{e(URUN[s]["renk"])}</button>'
            for i, s in enumerate(sirlar))
        mekan = {m["slug"]: m for m in I.MEKANLAR}

        def oda(slug, boy):
            m = mekan[slug]
            return (f'<li><a href="{kok}ilham/#{slug}">{resim(kok, "mekan", slug, m["alt"], boy)}'
                    f'{levha(m["mekan"], " ve ".join(URUN[x]["ad"] for x in m["urunler"]))}</a></li>')
        return f'''
<section class="kahraman" data-kahraman>
  <div class="sir-duvar">{kahraman_resim(kok)}<canvas aria-hidden="true" hidden></canvas></div>
  <div class="kap kahraman-alt">
    <h1><span class="yazi">Sırrı <br>yüzeyinde.</span> <span class="h1-alt">Duvar seramiği, porselen karo ve mozaik</span></h1>
    <div class="kahraman-metin">
      <p>Karo tek başına değil, duvarda görünür. Her ürünü gerçek ölçüsüyle döşüyoruz; derzini siz seçiyorsunuz, kaç kutu gerektiğini sayfa hesaplıyor.</p>
      <p class="eylem"><a class="dugme" href="{kok}koleksiyonlar/">Ürünleri gör</a><a class="bag" href="{kok}odada-dene/">Karoyu odada deneyin</a></p>
    </div>
    <div class="sirlar"><p>Duvardaki karo: <a href="{kok}urun/kirec-sir/" data-sir-bag>Kireç Sır</a></p><div class="sir-sec" role="group" aria-label="Duvarın sırını değiştir" data-sirlar hidden>{dugmeler}</div></div>
  </div>
</section>

<section class="bolum" aria-labelledby="oda-baslik">
  <div class="kap">{bolum_bas("Karoyu odada deneyin", ("Derz ve döşemeyi de seçin", f"{kok}odada-dene/"), "Duvara ya da zemine dokunun, karosunu değiştirin. Sonra ışığı akşama çekin.", "oda-baslik")}</div>
  {oda_bileseni(kok)}
</section>

<section class="bolum" aria-labelledby="malzeme-baslik">
  <div class="kap">{bolum_bas("Malzemeye göre karolar", ("Tüm ürünler", f"{kok}koleksiyonlar/"), "Fayanstan porselene yedi malzeme. Her birinin sayfasında kullanım yeri, derzi ve fire payı yazar.", "malzeme-baslik")}
  {malzemeler(kok)}</div>
</section>

<section class="bolum uc-derz" aria-labelledby="derz-baslik">
  <div class="kap">{bolum_bas("Aynı karo, üç derz", ("Derz rengi nasıl seçilir?", f"{kok}rehber/derz-rengi-nasil-secilir/"), "Üçünde de Kobalt Sır var; yalnızca derz rengi değişiyor. Kendi karonuzla ürün sayfasında deneyin.", "derz-baslik")}</div>
  <figure>
    <div class="uclu">{resim(kok, "mekan", "derz", "Aynı kobalt mavisi karo üç derz rengiyle: kireç beyazı, koyu gri ve siyah", "(min-width: 640px) 100vw, 160vw")}</div>
    <figcaption><ul>
      <li style="--c:#EDEBE4"><strong>Kireç beyazı</strong> Izgara öne çıkar, karolar tek tek okunur.</li>
      <li style="--c:#6E7177"><strong>Koyu gri</strong> Izgara geri çekilir, renk ağırlaşır.</li>
      <li style="--c:#17181A"><strong>Siyah</strong> Yüzey tek parça görünür, sır parlar.</li>
    </ul></figcaption>
  </figure>
</section>

<section class="bolum" aria-labelledby="mekan-baslik">
  <div class="kap">{bolum_bas("Mutfakta, banyoda, girişte", ("Bütün mekânlar", f"{kok}ilham/"), "Karoların yan yana nasıl durduğunu dört mekânda gösteriyoruz.", "mekan-baslik")}
  <ul class="galeri odalar">{oda("mutfak", "(min-width: 900px) 64vw, 120vw")}{oda("banyo", "(min-width: 900px) 69vw, 120vw")}{oda("giris", "(min-width: 900px) 69vw, 120vw")}{oda("yasam", "(min-width: 900px) 64vw, 120vw")}</ul></div>
</section>

<section class="bolum" aria-labelledby="yeni-baslik"><div class="kap">
  {bolum_bas("Yeni gelenler", ("Tüm ürünler", f"{kok}koleksiyonlar/"), "", "yeni-baslik")}
  <ul class="urunler">{"".join(urun_kart(u, kok) for u in sirali_urunler()[:4])}</ul>
</div></section>

<section class="bolum siva" aria-labelledby="hesap-baslik"><div class="kap">
  <h2 id="hesap-baslik">Kaç kutu gerekir?</h2>
  <form class="cumle" data-cumle autocomplete="off">
    <p><label><span class="gizli">Duvarın eni, metre</span><input name="en" value="3" inputmode="decimal" autocomplete="off" size="3"></label> m eninde,
    <label><span class="gizli">Duvarın yüksekliği, metre</span><input name="boy" value="2,4" inputmode="decimal" autocomplete="off" size="3"></label> m yüksekliğinde bir yüzeye
    <label><span class="gizli">Karo</span><select name="urun">{kutu_secenekleri()}</select></label> döşemek için
    <output data-sonuc="kutu"><strong>16 kutu</strong></output> gerekir.</p>
    <p class="not" data-sonuc="aciklama">7,20 m² alan, %10 fireyle 7,92 m² eder. Kutusu 0,50 m².</p>
  </form>
  <p><a class="bag" href="{kok}fayans-hesaplama/">Kapıları düşerek ve birden çok duvarla hesapla</a></p>
</div></section>

<section class="bolum" aria-labelledby="rehber-baslik"><div class="kap">
  {bolum_bas("Seçmeden önce okuyun", ("Bütün rehberler", f"{kok}rehber/"), "", "rehber-baslik")}
  <ul class="rehberler">{rehber_kartlari(kok, I.REHBERLER[:3])}</ul>
</div></section>

<section class="bolum" aria-labelledby="sss-baslik"><div class="kap iki">
  <div>{bolum_bas("Sık sorulanlar", ("Bütün sorular", f"{kok}sss/"), "", "sss-baslik")}</div>
  {sss_html(sorular)}
</div></section>'''

    sayfa("", baslik="Sırlı Seramik: fayans, porselen karo ve mozaik modelleri", marka=False,
          aciklama="Duvar seramiği (fayans), porselen karo, mozaik ve desenli karoyu döşenmiş hâliyle görün. Derz rengini deneyin, kaç kutu gerektiğini hesaplayın.",
          govde=govde, sema=S.ek_sss(sorular), ana_gorsel=("mekan", "mutfak", mekan_alt("mutfak")), sinif="ana",
          ara={"t": "Sayfa", "k": "ana sayfa anasayfa seramik porselen mozaik fayans karo"})


def mekan_alt(slug):
    return next(m["alt"] for m in I.MEKANLAR if m["slug"] == slug)


# ——— Koleksiyonlar ———
RENK = [("Beyaz", "#EFEDE6"), ("Bej", "#D9C7A6"), ("Gri", "#8E8E8A"), ("Siyah", "#17181C"), ("Mavi", "#2140B0"), ("Yeşil", "#14694E"), ("Kiremit", "#C4562B")]


def koleksiyonlar():
    def hap(alan, deger, renk=""):
        c = f' class="renkli" style="--c:{renk}"' if renk else ""
        return f'<button type="button"{c} data-filtre="{alan}" data-deger="{e(deger)}" aria-pressed="false">{e(deger)}</button>'

    def grup(etiket, alan, haplar):
        return f'<fieldset><legend>{etiket}</legend><div>{"".join(haplar)}</div></fieldset>'

    def govde(kok):
        kartlar = "".join(urun_kart(u, kok, "h2", filtre=True, oncelik=i < 2) for i, u in enumerate(sirali_urunler()))
        malzemeler = "".join(f'<li><a href="{kok}malzeme/{k["slug"]}/"><h3>{e(k["ad"])}</h3></a><p>{e(k["tanim"])}</p></li>' for k in I.KATEGORILER)
        return f'''
<div class="sayfa-bas"><div class="kap">
  <h1>Karo ve fayans modelleri</h1>
  <p class="giris">Duvar seramiği, porselen karo, mozaik, desenli karo ve pişmiş toprak. Renge, malzemeye ya da kullanım yerine göre süzün; her ürünü döşenmiş hâliyle görün.</p>
</div></div>
<div class="kap">
  <div class="suzgec" data-filtre-kok>
    {grup("Renk", "renk", [hap("renk", r, c) for r, c in RENK])}
    <button type="button" class="bag suzgec-ac" aria-expanded="false" data-suzgec-ac>Malzeme, yüzey ve kullanıma göre de süz</button>
    {grup("Malzeme", "malzeme", [hap("malzeme", x) for x in ("Seramik", "Porselen", "Pişmiş toprak")])}
    {grup("Yüzey", "yuzey", [hap("yuzey", x) for x in ("Parlak", "Mat", "Cilalı")])}
    {grup("Kullanım", "alan", [hap("alan", x) for x in ("Duvar", "Zemin")])}
  </div>
  <div class="sayac-satir">
    <p class="sayac" role="status"><span data-sayac>{len(URUNLER)} ürün</span> <button type="button" class="bag" data-temizle hidden>Süzgeci temizle</button></p>
    <label class="sirala">Sırala<select data-sirala>
      <option value="yeni">Yeni gelenler</option><option value="ad">Ada göre</option>
      <option value="buyuk">Büyük ebattan küçüğe</option><option value="kucuk">Küçük ebattan büyüğe</option>
    </select></label>
  </div>
  <ul class="urunler" data-urun-liste>{kartlar}</ul>
  <div class="sonuc-yok" data-bos hidden><h2>Bu seçime uyan ürün yok</h2><p>Bir süzgeci kaldırın ya da hepsini temizleyin.</p><button type="button" class="dugme" data-temizle>Süzgeci temizle</button></div>
</div>
<section class="bolum" aria-labelledby="malzemeler"><div class="kap">
  {bolum_bas("Hangi malzeme ne işe yarar?", ("Seramik mi porselen mi?", f"{kok}rehber/seramik-mi-porselen-mi/"), "", "malzemeler")}
  <ul class="tanimlar">{malzemeler}</ul>
</div></section>'''

    sayfa("koleksiyonlar/", baslik="Karo ve fayans modelleri",
          aciklama="Mavi, yeşil, beyaz, siyah ve bej fayans, porselen karo ve mozaik modelleri. Renk, malzeme, yüzey ve kullanım yerine göre süzün, döşenmiş hâliyle görün.",
          govde=govde, konum=[ANA, ("Koleksiyonlar", "koleksiyonlar/")], aktif="koleksiyonlar", tur_="CollectionPage", og="koleksiyonlar",
          sema=S.ek_urun_listesi(sirali_urunler(), "Karo ve fayans modelleri"), ara={"t": "Sayfa", "k": "tüm ürünler koleksiyon katalog süzgeç renk mavi yeşil beyaz siyah gri bej kiremit"})


# ——— Malzeme sayfaları ———
MALZEME_UST = {"duvar-seramigi": "kobalt-sir", "mermer-gorunumlu-porselen": "damar-gece", "terrazzo-gorunumlu-porselen": "micir-acik", "beton-ve-tas-gorunumlu-porselen": "traverten-kum",
                  "desenli-karo": "pergel", "mozaik": "derin-mavi", "pismis-toprak": "toprak"}
MALZEME_REHBER = {
    "duvar-seramigi": ["mutfak-tezgah-arasi", "derz-rengi-nasil-secilir", "karo-doseme-sekilleri"],
    "mermer-gorunumlu-porselen": ["seramik-mi-porselen-mi", "karo-olculeri", "karo-doseme-sekilleri"],
    "terrazzo-gorunumlu-porselen": ["banyo-icin-karo-secimi", "seramik-mi-porselen-mi", "karo-olculeri"],
    "beton-ve-tas-gorunumlu-porselen": ["seramik-mi-porselen-mi", "karo-doseme-sekilleri", "karo-olculeri"],
    "desenli-karo": ["karo-doseme-sekilleri", "derz-rengi-nasil-secilir", "mutfak-tezgah-arasi"],
    "mozaik": ["banyo-icin-karo-secimi", "derz-rengi-nasil-secilir", "mutfak-tezgah-arasi"],
    "pismis-toprak": ["karo-doseme-sekilleri", "derz-rengi-nasil-secilir", "seramik-mi-porselen-mi"],
}


def tek_urun_html(u, kok):
    """Malzemenin tek ürünü varsa kart yerine geniş tanıtım."""
    birim = "file" if u.get("parca") else "karo"
    x = u["ebatlar"][0]
    bilgi = [("Ebat", f"{ebat_metni(u)} cm" + (f", {u['parca']} cm parçalar" if u.get("parca") else "")), ("Yüzey", u["yuzey"]), ("Renk", u["renk"]),
             ("Kullanım", " ve ".join(a.lower() for a in u["alan"]).capitalize()), ("Kutu", f"{x['kutu_adet']} {birim}, {m2_tr(kutu_m2(x['ebat'], x['kutu_adet']))} m²")]
    return f'''<div class="tek-urun">
    <a href="{kok}urun/{u["slug"]}/" tabindex="-1" aria-hidden="true">{resim(kok, "kart", u["slug"], "", "(min-width: 900px) 56vw, 100vw")}</a>
    <div>
      <h3><a href="{kok}urun/{u["slug"]}/">{e(u["ad"])}</a></h3>
      <p>{e(u["aciklama"])}</p>
      {kunye_html(bilgi)}
      <p class="eylem"><a class="dugme" href="{kok}urun/{u["slug"]}/">Ürünü inceleyin</a><a class="bag" href="{kok}iletisim/?konu=numune&amp;urun={u["slug"]}#form" rel="nofollow">Numune isteyin</a></p>
    </div>
  </div>'''


def malzeme_sayfalari():
    for k in I.KATEGORILER:
        urunler = [u for u in sirali_urunler() if u["kategori"] == k["slug"]]
        g = MALZEME_UST.get(k["slug"], urunler[0]["slug"] if urunler else URUNLER[0]["slug"])
        g_alt = f"{URUN[g]['ad']}: yan ışıkta {tur_ad(URUN[g])} yüzeyi"
        oda = next((m for m in I.MEKANLAR if any(u["slug"] in m["urunler"] for u in urunler)), None)
        rehberler = [REHBER[x] for x in MALZEME_REHBER.get(k["slug"], []) if x in REHBER]

        def govde(kok, k=k, urunler=urunler, g=g, g_alt=g_alt, oda=oda, rehberler=rehberler):
            digerleri = "".join(
                f'<li><a href="{kok}malzeme/{d["slug"]}/">{resim(kok, "yuzey", MALZEME_GORSEL[d["slug"]], "", "(min-width: 1100px) 14vw, (min-width: 900px) 30vw, 44vw", kutu=.8)}{levha(d["ad"])}</a></li>'
                for d in I.KATEGORILER if d["slug"] != k["slug"])
            oda_html = "" if not oda else f'''
<section class="bolum tek-oda" aria-label="Mekânda"><a href="{kok}ilham/#{oda["slug"]}">{resim(kok, "mekan", oda["slug"], oda["alt"], "max(100vw, 480px)")}{levha(oda["baslik"], " ve ".join(URUN[x]["ad"] for x in oda["urunler"]))}</a></section>'''
            return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>{e(k["h1"])}</h1>
  <p class="giris"><strong>{e(k["tanim"])}</strong> {e(k["giris"])}</p>
</div></div>
<div class="genis">{resim(kok, "yuzey", g, g_alt, "max(100vw, 416px)", oncelik=True)}</div>
<section class="bolum" aria-labelledby="urunler"><div class="kap">
  {bolum_bas(f"{e(k['ad'])} modelleri", ("Tüm ürünler", f"{kok}koleksiyonlar/"), "", "urunler")}
  {tek_urun_html(urunler[0], kok) if len(urunler) == 1 else f'<ul class="urunler az-{len(urunler)}">{"".join(urun_kart(u, kok, **KART_BOY.get(len(urunler), {})) for u in urunler)}</ul>'}
</div></section>
<section class="bolum siva"><div class="kap iki">
  <h2>Özet bilgiler</h2>
  {kunye_html(k["kunye"])}
</div></section>
<section class="bolum"><div class="kap yarim">
  <div class="metin"><h2>Nerede kullanılır?</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in k["nerede"])}</ul></div>
  <div class="metin"><h2>Seçerken nelere dikkat edilir?</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in k["dikkat"])}</ul></div>
</div></section>{oda_html}
<section class="bolum"><div class="kap iki">
  <div><h2>Sık sorulanlar</h2><ul class="baglar">{"".join(f'<li><a class="bag" href="{kok}rehber/{r["slug"]}/">{e(r["kisa_baslik"])}</a></li>' for r in rehberler)}</ul></div>
  {sss_html(k["sss"], True)}
</div></section>
<section class="bolum" aria-labelledby="diger"><div class="kap"><h2 id="diger">Diğer malzemeler</h2>
  <ul class="galeri serit">{digerleri}</ul>
</div></section>'''

        yol = f"malzeme/{k['slug']}/"
        sayfa(yol, baslik=k["baslik"], aciklama=k["meta"], govde=govde, konum=[ANA, ("Koleksiyonlar", "koleksiyonlar/"), (k["ad"], yol)], aktif="koleksiyonlar",
              tur_="CollectionPage", og=f"malzeme-{k['slug']}", ana_gorsel=("yuzey", g, g_alt),
              sema=S.birlikte(S.ek_urun_listesi(urunler, k["baslik"]), S.ek_sss(k["sss"])),
              ara={"t": "Malzeme", "k": " ".join([k["ad"], k["tanim"], *k["nerede"], *[s for s, _ in k["sss"]]])})


# ——— Ürün sayfaları ———
def desenler(ebat, kare):
    """Bu ebatla yapılabilen döşemeler: (betikteki adı, düğmedeki adı). kare: dokunun kendi ızgarası (desenli 1 ve üstü, mozaik -1)."""
    if kare:
        return [("duz", "Düz")] + ([("capraz", "Çapraz")] if kare > 0 else [])
    kisa, uzun = sorted(ebat_sayi(ebat))
    if kisa == uzun:
        return [("duz", "Düz"), ("sasirtmali", "Yarım şaşırtmalı"), ("capraz", "Çapraz")]
    tam_kat = abs(uzun / kisa - round(uzun / kisa)) < .01
    return [("yatay", "Yatay"), ("dikey", "Dikey"), ("sasirtmali", "Yarım şaşırtmalı") if uzun < 38 else ("ucte", "Üçte bir")] + ([("baliksirti", "Balıksırtı")] if tam_kat else [])


def onizleme_ayari(u):
    """yuzey.js ayarı; Blender çekimiyle aynı ölçüler (gorsel/olcu.py)."""
    o = olcu(u["slug"], ebat_sayi(u["varsayilan"]), u["yuzey"])
    K = o["kadraj"] * 100
    karo = [x * 100 for x in o["karo"]]
    desen = "duz" if abs(karo[0] - karo[1]) < .01 else "dikey" if karo[0] < karo[1] else "yatay"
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
    birim = "file" if u.get("parca") else "karo"
    adet_yazi = sayi_tr(adet, 0 if abs(adet - round(adet)) < 1e-6 else 2)
    s.append((f"1 m² {u['ad']} için kaç {birim} gerekir?",
              f"{x['ebat']} cm ölçüde 1 m²'ye {adet_yazi} {birim} gider. Bir kutuda {x['kutu_adet']} {birim} vardır ve {m2_tr(kutu)} m² kaplar. 10 m² için %{fire} fire dahil {on} kutu alın."))
    derz = dict(k["kunye"]).get("Derz")
    if derz:
        s.append((f"{u['ad']} hangi derzle döşenir?", f"Önerimiz: {derz[:1].lower() + derz[1:]}. Rengi yukarıdaki önizleyicide deneyebilirsiniz; açık derz ızgarayı öne çıkarır, karoya yakın ton yüzeyi bütün gösterir."))
    return s


def urun_sayfalari():
    for u in URUNLER:
        k = KATEGORI[u["kategori"]]
        ek = I.URUN_EK.get(u["slug"], {})
        fire = fire_orani(u)
        kutular = {x["ebat"]: kutu_m2(x["ebat"], x["kutu_adet"]) for x in u["ebatlar"]}
        sorular = urun_sorulari(u, k)
        odalar = [m for m in I.MEKANLAR if u["slug"] in m["urunler"]]
        yol = f"urun/{u['slug']}/"

        def govde(kok, u=u, k=k, ek=ek, fire=fire, kutular=kutular, sorular=sorular, odalar=odalar):
            vars_kutu = kutular[u["varsayilan"]]
            kutu_n = math.ceil(3 * 2.4 * (1 + fire / 100) / vars_kutu - 1e-9)
            ebat_sec = "".join(f'<button type="button" data-ebat-sec="{e(x)}" aria-pressed="{"true" if x == u["varsayilan"] else "false"}">{e(x)} cm</button>' for x in kutular)
            on = onizleme_ayari(u)
            ilk_derz = min(DERZ_RENK, key=lambda d: abs(int(d[0][3:5], 16) - int(on["derzRenk"][3:5], 16)))[0]  # görseldekine en yakın ton
            derzler = "".join(f'<button type="button" class="renkli" style="--c:{r}" data-derz="{r}" aria-pressed="{"true" if r == ilk_derz else "false"}">{ad}</button>' for r, ad in DERZ_RENK)
            desen_sec = "".join(f'<button type="button" data-desen="{d}" aria-pressed="{"true" if d == on["desen"] else "false"}">{ad}</button>' for d, ad in on["desenler"][u["varsayilan"]])
            derz_mm = sayi_kisa(on["derz"] * 10)
            fiyat = f'<p class="fiyat">{sayi_tr(u["fiyat"], 0)} TL <span>/ m²</span></p>' if isinstance(u.get("fiyat"), (int, float)) else ""
            birim = "file" if u.get("parca") else "karo"
            teknik = [("Malzeme", u["malzeme"]), ("Yüzey", u["yuzey"]), ("Renk", u["renk"]), ("Kullanım", " ve ".join(a.lower() for a in u["alan"]).capitalize()),
                      ("Ebat", f"{ebat_metni(u)} cm" + (f", {u['parca']} cm parçalar" if u.get("parca") else ""))]
            teknik += [("Kutu" if len(kutular) == 1 else f"Kutu, {x['ebat']}", f"{x['kutu_adet']} {birim}, {m2_tr(kutular[x['ebat']])} m²") for x in u["ebatlar"]]
            if u.get("kalinlik"):
                teknik.append(("Kalınlık", f"{sayi_kisa(u['kalinlik'])} mm"))
            if u.get("kaymazlik"):
                teknik.append(("Kaymazlık", u["kaymazlik"]))
            teknik += [(a, b) for a, b in k["kunye"] if a in ("Derz", "Bakım")]
            def kac(a, m):
                return math.ceil(a * (1 + fire / 100) / m - 1e-9)
            alanlar = (3, 5, 10, 15, 20, 30, 50)
            if len(kutular) == 1:
                adet = u["ebatlar"][0]["kutu_adet"]
                basliklar, satirlar = ["Net alan", "Kutu", bas_harf(birim)], [(f"{a} m²", kac(a, vars_kutu), sayi_tr(kac(a, vars_kutu) * adet, 0)) for a in alanlar]
            else:
                basliklar, satirlar = ["Net alan"] + [f"{x} cm" for x in kutular], [(f"{a} m²", *[f"{kac(a, m)} kutu" for m in kutular.values()]) for a in alanlar]
            miktar = tablo(f"{u['ad']} için net alana göre kutu sayısı, yüzde {fire} fire dahil", basliklar, satirlar, "sayi")
            esler = "".join(urun_kart(URUN[s], kok, neden=n, **KART_BOY[3]) for s, n in ek.get("esler", []) if s in URUN)
            od, oz = I.ODADA[u["slug"]]
            oda_bag = f"{kok}odada-dene/#duvar={od}&amp;zemin={oz}"
            oda_giris = f"Duvarda ve zeminde {e(u['ad'])}." if od == oz else f"Duvarda {e(URUN[od]['ad'])}, zeminde {e(URUN[oz]['ad'])}."
            oda_html = "".join(
                f'<li><a href="{kok}ilham/#{m["slug"]}">{resim(kok, "mekan", m["slug"], m["alt"], "(min-width: 900px) 50vw, 100vw")}{levha(m["mekan"], " ve ".join(URUN[x]["ad"] for x in m["urunler"] if x != u["slug"]) + " ile birlikte")}</a></li>'
                for m in odalar[:1])
            yakin = "<li>" + resim(kok, "yuzey", u["slug"], f"{u['ad']}: yan ışıkta {tur_ad(u)} yüzeyi", "(min-width: 900px) 50vw, 100vw" if odalar else "100vw") + levha("Yan ışıkta", "Karonun kalınlığı, derzi ve parlaklığı") + "</li>"
            kart_alt = f"{u['ad']} {u['varsayilan']} cm {tur_ad(u)}, döşenmiş yüzey"
            return f'''{js_veri("urun-veri", {"slug": u["slug"], "ad": u["ad"], "varsayilan": u["varsayilan"], "kutu": kutular})}
<div class="kap urun-ust">
  <h1>{e(u["ad"])} <span>{e(bas_harf(tur_ad(u)))}</span></h1>
  <div class="onizleme" data-onizleme>
    <div class="onizleme-alan" style="view-transition-name:urun-{u["slug"]}">{resim(kok, "kart", u["slug"], kart_alt, "(min-width: 1000px) 56vw, 100vw", oncelik=True)}<canvas aria-hidden="true" hidden></canvas></div>
    <div class="ayarlar" data-ayarlar>
      <fieldset><legend>Derz rengi</legend><div>{derzler}</div></fieldset>
      <fieldset{" hidden" if len(on["desenler"][u["varsayilan"]]) < 2 else ""}><legend>Döşeme</legend><div data-desenler>{desen_sec}</div></fieldset>
      <label class="kaydir">Derz genişliği <span data-mm aria-hidden="true">{derz_mm} mm</span><input type="range" aria-valuetext="{derz_mm} mm" min="1.5" max="8" step="0.5" value="{on["derz"] * 10:g}" data-derz-mm autocomplete="off"></label>
      <fieldset><legend>Uzaklık</legend><div><button type="button" data-uzak="1" aria-pressed="true">Yakın</button><button type="button" data-uzak="2.2" aria-pressed="false">Geniş</button></div></fieldset>
    </div>
    {js_veri("onizleme-veri", on)}
  </div>
  <div class="urun-bilgi">
    <p>{e(u["aciklama"])}</p>{fiyat}
    <form class="hesap" data-hesap autocomplete="off">
      <fieldset class="secim"><legend>Ebat</legend><div>{ebat_sec}</div></fieldset>
      <fieldset class="olcu-gir"><legend>Kaplanacak alan</legend>
        <label>En, m<input name="en" value="3" inputmode="decimal" autocomplete="off"></label>
        <label>Boy, m<input name="boy" value="2,4" inputmode="decimal" autocomplete="off"></label>
        <label>Fire<select name="fire"><option value="5"{" selected" if fire == 5 else ""}>%5</option><option value="10"{" selected" if fire == 10 else ""}>%10</option><option value="15"{" selected" if fire == 15 else ""}>%15</option></select></label>
      </fieldset>
      <p class="hesap-sonuc" role="status"><strong data-sonuc="kutu">{kutu_n} kutu</strong> <span data-sonuc="aciklama">{sayi_tr(7.2)} m² alan, %{fire} fireyle {sayi_tr(7.2 * (1 + fire / 100))} m². Kutusu {m2_tr(vars_kutu)} m².</span></p>
      <p class="eylem"><a class="dugme" href="{kok}iletisim/#form" data-ulas="teklif">Bize ulaşın</a><a class="dugme ikincil" href="{kok}iletisim/#form" data-ulas="numune">Numune isteyin</a></p>
      <p class="not">Seçtiğiniz ebat ve kutu sayısı iletişim formuna eklenir. {"Kesin tutar teklifte yazar." if fiyat else "Fiyat teklifle verilir."}</p>
    </form>
  </div>
</div>
<section class="bolum oda-bolum" aria-labelledby="odada"><div class="kap">
  {bolum_bas(f"{e(u['ad'])} odada nasıl durur?", ("Derzini ve ışığını değiştirin", oda_bag), f"{oda_giris} Karolar gerçek ölçüsünde.", "odada")}</div>
  <a class="oda-kare" href="{oda_bag}" aria-label="{e(u["ad"])} karosunu odada deneyin">{resim(kok, "odada", u["slug"], oda_alt(u["slug"]), "max(100vw, 480px)")}</a>
  <div class="kap"><ul class="galeri ikili{"" if oda_html else " tek"}">{yakin}{oda_html}</ul></div>
</section>
<section class="bolum"><div class="kap yarim">
  <div><h2 id="teknik">Teknik bilgiler</h2><p>{e(kisa_bilgi(u))}</p>{kunye_html(teknik)}</div>
  <div><h2 id="miktar">Kaç m² için kaç kutu?</h2><p>Sayılara %{fire} fire eklendi. <a href="{kok}fayans-hesaplama/">Birden çok yüzey için hesaplayın.</a></p>{miktar}</div>
</div></section>
<section class="bolum" aria-labelledby="esler"><div class="kap">
  {bolum_bas("Yanına ne yakışır?", ("Mekânlarda görün", f"{kok}ilham/"), "", "esler")}
  <ul class="urunler az-3">{esler}</ul>
</div></section>
<section class="bolum"><div class="kap iki">
  <div><h2>Sık sorulanlar</h2><ul class="baglar"><li><a class="bag" href="{kok}malzeme/{k["slug"]}/">{e(k["ad"])} hakkında</a></li><li><a class="bag" href="{kok}rehber/derz-rengi-nasil-secilir/">Derz rengi nasıl seçilir?</a></li></ul></div>
  {sss_html(sorular, True)}
</div></section>'''

        sayfa(yol, baslik=f"{u['ad']} {ebat_x(u['varsayilan'])} {tur_ad(u)}", aciklama=kisalt(f"{bas_harf(tur_ad(u))} {u['ad']}: {ebat_x(ebat_metni(u))} cm, {u['yuzey'].lower()}. {u['aciklama']}", 158),
              govde=govde, konum=[ANA, ("Koleksiyonlar", "koleksiyonlar/"), (k["ad"], f"malzeme/{k['slug']}/"), (u["ad"], yol)], aktif="koleksiyonlar",
              og=u["slug"], og_tur="product", tur_="ItemPage", sema=S.birlikte(S.ek_urun(u), S.ek_sss(sorular)),
              ara={"t": "Ürün", "k": f"{u['malzeme']} {u['yuzey']} {u['renk']} {' '.join(u['renkler'])} {tur(u)} {tur_ad(u)} {' '.join(u['alan'])} {ebat_metni(u)} {ebat_x(ebat_metni(u))} fayans"})


# ——— Rehberler ———
def makale(kok, r, *, ust="", kisa=True, ekler=()):
    govde = yerlestir(r["govde"], kok)
    kaynak = ""
    if r.get("kaynak"):
        kaynak = '<h2 id="kaynaklar">Kaynaklar</h2><ul class="kaynaklar">' + "".join(f'<li><a href="{e(u)}" rel="noopener">{e(a)}</a></li>' for a, u in r["kaynak"]) + "</ul>"
    ek_bas = [("sorular", "Sık sorulanlar")] + ([("kaynaklar", "Kaynaklar")] if kaynak else [])
    return f'''
<div class="kap yazi-duzen">
  <nav class="icindekiler" aria-label="Bu sayfada"><h2>Bu sayfada</h2><ol>{icindekiler(r["govde"], ek_bas)}</ol></nav>
  <article class="metin">{ust}
    {f'<div class="ozet" id="kisa-cevap"><h2>Kısa cevap</h2><p>{e(r["ozet"])}</p></div>' if kisa else ""}
    {govde}
    <h2 id="sorular">Sık sorulanlar</h2>
    {sss_html(r["sss"])}
    {kaynak}
    <p class="kunye-satir">{e(AYAR["ad"])} hazırladı. Son güncelleme: <time datetime="{{SON}}">{{SON_TR}}</time></p>
  </article>
</div>'''


def ilgili_urunler(kok, baslik, sluglar):
    return f'''<section class="bolum siva" aria-labelledby="ilgili"><div class="kap">
  {bolum_bas(baslik, ("Tüm ürünler", f"{kok}koleksiyonlar/"), "", "ilgili")}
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
{ilgili_urunler(kok, "Bu rehberdeki karolar", r["ilgili"])}
<section class="bolum sonraki"><div class="kap"><a href="{kok}rehber/{sonraki["slug"]}/"><span>Sıradaki rehber</span><strong>{e(sonraki["baslik"])}</strong></a></div></section>'''

        yol = f"rehber/{r['slug']}/"
        sayfa(yol, baslik=r["seo"], aciklama=r["meta"], govde=govde, konum=[ANA, ("Rehber", "rehber/"), (r["kisa_baslik"], yol)], aktif="rehber", og=f"rehber-{r['slug']}",
              og_tur="article", ilk=r.get("ilk"), ana_gorsel=r["gorsel"], sema=S.birlikte(S.ek_makale(r), S.ek_sss(r["sss"])),
              ara={"t": "Rehber", "k": " ".join([r["ozet"], *[s for s, _ in r["sss"]]]) + " " + " ".join(x for x in r["govde"].split() if "<" not in x)[:900]})

    # Sözlük
    z = I.SOZLUK

    def sozluk(kok):
        harfler = {}
        sirali = sorted(z["terimler"], key=lambda t: tr_sira(t[1]))
        for t in sirali:
            harfler.setdefault(t[1][0].upper() if t[1][0] != "i" else "İ", []).append(t)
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
  <nav class="harfler" aria-label="Harfe git"><ol>{nav}</ol></nav>
  <div><dl class="sozluk">{govde}</dl>
  <h2 id="sorular">Sık sorulanlar</h2>{sss_html(z["sss"])}
  <p class="kunye-satir">{e(AYAR["ad"])} hazırladı. Son güncelleme: <time datetime="{{SON}}">{{SON_TR}}</time></p></div>
</div>'''

    yol = f"rehber/{z['slug']}/"
    sayfa(yol, baslik=z["seo"], aciklama=z["meta"], govde=sozluk, konum=[ANA, ("Rehber", "rehber/"), (z["kisa_baslik"], yol)], aktif="rehber", og="rehber-karo-sozlugu", ilk=z["ilk"],
          sema=S.birlikte(S.ek_sozluk(z), S.ek_sss(z["sss"])), ara={"t": "Rehber", "k": " ".join(f"{a} {t[:60]}" for _, a, t, _ in z["terimler"])})

    # Rehber listesi
    def liste(kok):
        terimler = "".join(f'<li><a href="{kok}rehber/{z["slug"]}/#{i}">{e(ad)}</a></li>' for i, ad, _, _ in z["terimler"] if i in ("derz", "fayans", "fire", "kalibre", "kaymazlik", "pei", "porselen", "rektifiye", "terrazzo", "ton", "c2te", "sir"))
        return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>Karo ve fayans seçim rehberi</h1>
  <p class="giris">Malzeme, ebat, derz ve döşeme üzerine altı rehber. Her biri tek paragraflık bir kısa cevapla başlar, sonra tablolar ve örneklerle açar.</p>
</div></div>
<section class="bolum ilk"><div class="kap"><h2 class="gizli">Rehberler</h2><ul class="rehberler">{rehber_kartlari(kok, I.REHBERLER)}</ul></div></section>
<section class="bolum siva" aria-labelledby="araclar"><div class="kap">
  {bolum_bas("Hesaplama araçları", None, "", "araclar")}
  <ul class="tanimlar iki-sutun"><li><a href="{kok}fayans-hesaplama/"><h3>Fayans hesaplama</h3></a><p>{e(I.HESAP["aciklama"])}</p></li><li><a href="{kok}derz-hesaplama/"><h3>{e(I.DERZ_HESAP["baslik"])}</h3></a><p>{e(I.DERZ_HESAP["aciklama"])}</p></li></ul>
</div></section>
<section class="bolum" aria-labelledby="sozluk"><div class="kap">
  {bolum_bas("Karo sözlüğü", (f"{len(z['terimler'])} terimin tamamı", f"{kok}rehber/{z['slug']}/"), "", "sozluk")}
  <ul class="terimler">{terimler}</ul>
</div></section>'''

    sayfa("rehber/", baslik="Karo ve fayans seçim rehberi",
          aciklama="Seramik mi porselen mi, hangi derz, banyoya hangi karo, 1 m² kaç adet? Karo ve fayans seçimi üzerine rehberler, tablolar, sözlük ve hesaplama araçları.",
          govde=liste, konum=[ANA, ("Rehber", "rehber/")], aktif="rehber", tur_="CollectionPage", og="rehber",
          sema=S.ek_sayfa_listesi([(r["baslik"], f"rehber/{r['slug']}/") for r in I.REHBERLER + [z]] + [(I.HESAP["baslik"], "fayans-hesaplama/"), (I.DERZ_HESAP["baslik"], "derz-hesaplama/")], "Karo ve fayans rehberleri"),
          ara={"t": "Sayfa", "k": "rehber bilgi nasıl seçilir sözlük"})


TR_ALFABE = "abcçdefgğhıijklmnoöprsştuüvyzwxq"


def tr_sira(s):
    s = s.replace("İ", "i").replace("I", "ı").lower()
    return [TR_ALFABE.index(c) if c in TR_ALFABE else -1 for c in s]


# ——— Hesaplama araçları ———
def yuzey_satiri(ad="", en="", boy=""):
    """Tek yüzey ya da boşluk satırı. İlk satırlar HTML'de hazır durur, yenilerini betik <template>'ten kopyalar."""
    return (f'<div class="yuzey-satir"><label>Ad<input name="ad" value="{ad}" autocomplete="off"></label><label>En, m<input name="en" value="{en}" inputmode="decimal" autocomplete="off"></label>'
            f'<label>Boy, m<input name="boy" value="{boy}" inputmode="decimal" autocomplete="off"></label><button type="button" class="sil" aria-label="Satırı sil">'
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
      <fieldset><legend>Kaplanacak yüzeyler</legend><div data-yuzeyler>{yuzey_satiri("Duvar 1", "3", "2,4")}</div><button type="button" class="bag" data-yuzey-ekle>Yüzey ekle</button></fieldset>
      <fieldset><legend>Düşülecek boşluklar</legend><div data-bosluklar>{yuzey_satiri("Kapı", "0,9", "2,1")}</div><button type="button" class="bag" data-bosluk-ekle>Boşluk ekle</button></fieldset>
      <fieldset class="arac-urun"><legend>Karo</legend>
        <label>Ürün<select name="urun"><option value="" data-kutu="">Başka bir karo</option>{kutu_secenekleri()}</select></label>
        <label>Bir kutu, m²<input name="kutu" value="0,50" inputmode="decimal" autocomplete="off"></label>
        <label>Fire payı<select name="fire"><option value="5">%5 geniş, sade alan</option><option value="10" selected>%10 düz döşeme</option><option value="15">%15 çapraz, desenli</option><option value="20">%20 çok köşeli alan</option></select></label>
      </fieldset>
    </div>
    <div class="arac-sonuc">
      <figure><svg data-cizim viewBox="0 0 640 400" role="img" aria-label="Girdiğiniz yüzeylerin ölçekli çizimi"></svg><figcaption>Yüzeyler aynı ölçekte çizilir.</figcaption></figure>
      <p class="hesap-sonuc" role="status"><strong data-sonuc="kutu">12 kutu</strong> <span data-sonuc="aciklama">5,31 m² net alan, %10 fireyle 5,84 m². Yaklaşık 585 adet; aldığınız kutular 6,00 m² kaplar.</span></p>
      <p class="eylem"><a class="dugme" href="{kok}iletisim/#form" data-ulas-tam>Bize ulaşın</a></p>
    </div>
  </form>
  <noscript><p class="ozet">Hesaplama aracı JavaScript ister. Formül: (toplam alan − boşluklar) × (1 + fire oranı) ÷ kutu m²; sonucu yukarı yuvarlayın.</p></noscript>
</div>
<template id="yuzey-sablon">{yuzey_satiri()}</template>
{makale(kok, h)}
{ilgili_urunler(kok, "Hesaba bu karolarla başlayın", ["kobalt-sir", "damar-beyaz", "pergel", "derin-mavi"])}'''

    sayfa("fayans-hesaplama/", baslik=h["seo"], aciklama=h["aciklama"], govde=govde, konum=[ANA, ("Fayans hesaplama", "fayans-hesaplama/")], aktif="hesaplama", og="fayans-hesaplama",
          sema=S.birlikte(S.ek_arac(h["baslik"], h["aciklama"], ["Birden çok yüzey", "Kapı ve pencere düşümü", "Fire payı", "Kutu ve karo adedi"]), S.ek_sss(h["sss"])),
          ara={"t": "Araç", "k": "fayans hesaplama seramik hesaplama kaç kutu karo metrekare m2 fire payı"})

    d = I.DERZ_HESAP

    def derz(kok):
        hazir = "".join(f'<option value="{a}|{b}|{k}|{m}"{" selected" if ad == "10×10" else ""}>{ad} cm</option>' for ad, a, b, k, m in (
            ("2,5×2,5", "2,5", "2,5", 5, 2), ("7,5×15", "7,5", 15, 8, 2), ("7,5×30", "7,5", 30, 8, 2), ("10×10", 10, 10, 8, 3), ("15×15", 15, 15, 8, 3), ("20×20", 20, 20, 8, 3), ("30×60", 30, 60, 9, 2), ("40×40", 40, 40, 9, 3), ("60×60", 60, 60, 9, 2), ("60×120", 60, 120, 9, 2), ("80×80", 80, 80, 10, 2)))
        kg = derz_kg(10, 10, 8, 3)
        return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>{e(d["baslik"])}</h1>
  <p class="giris">{e(d["aciklama"])}</p>
</div></div>
<div class="kap">
  <form class="arac derz-arac" data-derz-hesap autocomplete="off">
    <div class="arac-giris">
      <fieldset class="arac-urun"><legend>Alan ve karo</legend>
        <label>Alan, m²<input name="alan" value="10" inputmode="decimal" autocomplete="off"></label>
        <label>Hazır ebat<select name="hazir">{hazir}<option value="">Başka ebat</option></select></label>
        <label>Karo eni, cm<input name="en" value="10" inputmode="decimal" autocomplete="off"></label>
        <label>Karo boyu, cm<input name="boy" value="10" inputmode="decimal" autocomplete="off"></label>
        <label>Karo kalınlığı, mm<input name="kalinlik" value="8" inputmode="decimal" autocomplete="off"></label>
        <label>Derz genişliği, mm<input name="derz" value="3" inputmode="decimal" autocomplete="off"></label>
      </fieldset>
      <p class="hesap-sonuc" role="status"><strong data-sonuc="kg">{sayi_tr(math.ceil(kg * 110 - 1e-9) / 10, 1)} kg</strong> <span data-sonuc="aciklama">10 m² için, %10 payla. 1 m²'ye {sayi_tr(kg)} kg gider.</span></p>
    </div>
    <figure><svg data-derz-cizim viewBox="0 0 320 200" role="img" aria-label="Karo, derz ve yapıştırıcının ölçekli kesiti"></svg><figcaption>Kesit: karo kalınlığı ve derz genişliği aynı ölçektedir.</figcaption></figure>
  </form>
</div>
{makale(kok, d)}'''

    yol = "derz-hesaplama/"
    sayfa(yol, baslik=d["seo"], aciklama=d["aciklama"], govde=derz, konum=[ANA, ("Rehber", "rehber/"), ("Derz hesaplama", yol)], aktif="hesaplama", og="derz-hesaplama", ilk=d["ilk"],
          sema=S.birlikte(S.ek_arac(d["baslik"], d["aciklama"], ["Karo ebadına göre sarfiyat", "Derz genişliği ve karo kalınlığı", "%10 pay"]), S.ek_sss(d["sss"])),
          ara={"t": "Araç", "k": "derz dolgusu hesaplama kaç kilo fuga sarfiyat kg m2"})


# ——— Mekânlar ———
def mekanlar():
    def govde(kok):
        p = []
        for i, m in enumerate(I.MEKANLAR):
            isaret = "".join(f'<li style="left:{x}%;top:{y}%"><a href="{kok}urun/{s}/">{e(URUN[s]["ad"])}</a></li>' for s, (x, y) in m["isaret"].items())
            karolar = "".join(f'<li><a href="{kok}urun/{s}/">{resim(kok, "kart", s, "", "84px")}<span><strong>{e(URUN[s]["ad"])}</strong>{e(URUN[s]["varsayilan"])} cm {e(tur_ad(URUN[s]))}</span></a></li>' for s in m["urunler"])
            odada = f'<li><a class="bag" href="{kok}odada-dene/#duvar={m["odada"][0]}&amp;zemin={m["odada"][1]}">Bu eşi odada deneyin</a></li>' if "odada" in m else ""
            p.append(f'''<section class="mekan" id="{m["slug"]}" aria-labelledby="{m["slug"]}-baslik">
  <div class="mekan-gorsel">{resim(kok, "mekan", m["slug"], m["alt"], "100vw", oncelik=i == 0)}<ul class="isaretler">{isaret}</ul></div>
  <div class="kap mekan-metin">
    <h2 id="{m["slug"]}-baslik"><span>{e(m["mekan"])}</span> {e(m["baslik"])}</h2>
    <div class="metin"><p>{e(m["metin"])}</p><p><strong>Derz:</strong> {e(m["derz"])}</p><p><strong>İpucu:</strong> {e(m["ipucu"])}</p></div>
    <ul class="mekan-karo">{karolar}{odada}</ul>
  </div>
</section>''')
        return f'''
<div class="sayfa-bas yan"><div class="kap">
  <h1>Mutfak, banyo ve salon için karo kombinasyonları</h1>
  <p class="giris">Hangi karo hangisinin yanında iyi durur? Dört mekânda sekiz karoyu bir araya getirdik. Sahneler üç boyutlu görselleştirmedir; karolar gerçek ölçüleriyle döşenmiştir. <a href="{kok}hakkimizda/#nasil">Nasıl hazırlıyoruz?</a></p>
</div></div>
{"".join(p)}'''

    sayfa("ilham/", baslik="Karo kombinasyonları: mutfak, banyo, giriş, salon",
          aciklama="Mavi tezgah arası ile beyaz mermer zemin, yeşil duş duvarı ile terrazzo: mutfak, banyo, giriş ve salon için karo kombinasyonları ve derz önerileri.",
          govde=govde, konum=[ANA, ("Mekânlar", "ilham/")], aktif="ilham", tur_="CollectionPage", og="ilham", sema=S.ek_mekanlar, ana_gorsel=("mekan", "mutfak", mekan_alt("mutfak")),
          ara={"t": "Sayfa", "k": "mekan ilham kombinasyon mutfak banyo giriş antre salon fikir dekorasyon"})


# ——— Kurumsal sayfalar ———
def kurumsal():
    hakkimizda()
    iletisim()
    sss_sayfasi()
    kosul_sayfalari()


def hakkimizda():
    firma = [(a, b) for a, b in (("Unvan", None if bos(AYAR["veri_sorumlusu"]) else AYAR["veri_sorumlusu"]), ("Adres", adres_metni()), ("Telefon", None if bos(AYAR["telefon"]) else telefon_bag(AYAR["telefon"])),
                                 ("E-posta", None if bos(AYAR["eposta"]) else eposta_bag(AYAR["eposta"])), ("MERSİS", None if bos(AYAR["mersis"]) else AYAR["mersis"])) if b]

    def govde(kok):
        firma_html = f'<section class="bolum siva"><div class="kap iki"><h2>Firma bilgileri</h2>{kunye_html(firma)}</div></section>' if firma else ""
        return f'''
<div class="sayfa-bas"><div class="kap">
  <h1>Karoyu döşendiği yerde düşünürüz</h1>
  <p class="giris">{e(AYAR["aciklama"])}</p>
</div></div>
<div class="genis">{resim(kok, "odada", "kirec-sir", oda_alt("kirec-sir"), "max(100vw, 416px)", oncelik=True)}</div>
<section class="bolum"><div class="kap iki">
  <h2>Bir karo tek başına görünmez</h2>
  <div class="metin buyuk">
    <p>Karo çoğu zaman bir katalog sayfasından ya da elde tutulan tek bir parçadan seçilir. Oysa duvara döşendiğinde yüzlercesiyle yan yana gelir; derz çizgileri bir ızgara kurar, sır ışığı yakalar, desen tekrar eder.</p>
    <p>Sırlı'yı bu yüzden yüzeyi bütün olarak göstermek üzerine kurduk. Her ürünü gerçek ölçüsüyle döşenmiş hâlde gösteriyor, derzini sizinle birlikte seçiyor ve kaç kutu gerektiğini baştan hesaplıyoruz.</p>
    <p>Ürünlerimiz parlak sırlı duvar seramiğinden büyük ebatlı porselen karoya, mozaikten desenli karoya ve pişmiş toprağa uzanır.</p>
  </div>
</div></section>
<section class="bolum siva"><div class="kap">
  <h2 id="nasil">Nasıl çalışıyoruz?</h2>
  <ul class="tanimlar">
    <li><h3>Önce yüzey</h3><p>Karoyu tek başına değil, döşenmiş yüzey olarak gösteririz.</p></li>
    <li><h3>Açık bilgi</h3><p>Ebat, yüzey, kutu içeriği ve kullanım yeri her ürün sayfasında aynı düzende yazar.</p></li>
    <li><h3>Doğru miktar</h3><p>Eksik karo işi durdurur, fazlası bütçeyi yorar. Hesabı fire payıyla birlikte yaparız.</p></li>
    <li><h3>Numuneyle karar</h3><p>Ekranda gördüğünüzü elinizde de görün; karar vermeden önce numune isteyin.</p></li>
  </ul>
  <p class="eylem"><a class="dugme" href="{kok}iletisim/#form">Bize ulaşın</a><a class="bag" href="{kok}koleksiyonlar/">Ürünleri gör</a></p>
</div></section>
{firma_html}'''

    sayfa("hakkimizda/", baslik="Hakkımızda", aciklama="Sırlı Seramik karoyu döşendiği yüzeyle birlikte gösterir: gerçek ölçüsü, derzi ve doğru kutu sayısıyla. Nasıl çalıştığımızı ve ne sunduğumuzu okuyun.",
          govde=govde, konum=[ANA, ("Hakkımızda", "hakkimizda/")], aktif="hakkimizda", tur_="AboutPage", sema=S.ek_hakkinda, ara={"t": "Sayfa", "k": "hakkımızda firma marka biz kimiz"})


def iletisim():
    wa = whatsapp_url()
    bilgi = [(a, b) for a, b in (("Telefon", None if bos(AYAR["telefon"]) else telefon_bag(AYAR["telefon"])), ("WhatsApp", f'<a href="{wa}">{e(AYAR["whatsapp"])}</a>' if wa else None),
                                 ("E-posta", None if bos(AYAR["eposta"]) else eposta_bag(AYAR["eposta"])), ("Adres", f"<address>{e(adres_metni())}</address>" if adres_metni() else None)) if b]
    bilgi += [(s["gunler"], s["saat"]) for s in AYAR["calisma_saatleri"] if not bos(s["saat"])]
    eposta = "" if bos(AYAR["eposta"]) else AYAR["eposta"]

    def govde(kok):
        secenek = "".join(f'<option value="{u["slug"]}">{e(u["ad"])}</option>' for u in sorted(URUNLER, key=lambda x: tr_sira(x["ad"])))
        return f'''
<div class="sayfa-bas"><div class="kap">
  <h1>İletişim: teklif, numune ve uygulama soruları</h1>
  <p class="giris">Ürünü ve kutu sayısını yazın, size fiyat teklifiyle dönelim. Karar vermeden önce numune de isteyebilirsiniz.</p>
</div></div>
<div class="kap iletisim">
  <form class="form" id="form" data-eposta-form data-eposta="{e(eposta)}"{f' data-whatsapp="{wa}"' if wa else ""}>
    <h2>Bize ulaşın</h2>
    <label>Konu<select name="konu"><option value="teklif">Fiyat teklifi</option><option value="numune">Numune talebi</option><option value="uygulama">Uygulama sorusu</option><option value="diger">Diğer</option></select></label>
    <label>Ürün<select name="urun"><option value="">Henüz seçmedim</option>{secenek}</select></label>
    <label class="tam">Ebat ve miktar<input name="miktar" autocomplete="off" placeholder="60×120 cm, 12 kutu"></label>
    <label>Ad soyad<input name="ad" autocomplete="name" required></label>
    <label>Telefon<input name="telefon" type="tel" autocomplete="tel"></label>
    <label class="tam">E-posta<input name="eposta" type="email" autocomplete="email"></label>
    <label class="tam">Mesajınız<textarea name="mesaj" rows="6" required></textarea></label>
    <div class="tam eylem"><button class="dugme" type="submit">{"E-postayı hazırla" if eposta else "Mesajı hazırla"}</button>{f'<button class="dugme ikincil" type="submit" data-kanal="whatsapp">WhatsApp ile gönder</button>' if wa else ""}</div>
    <p class="tam not">{"Form e-posta uygulamanızı açar; yazdıklarınız bu siteye kaydedilmez." if eposta else "Yazdıklarınız bu siteye kaydedilmez."} <a href="{kok}kvkk/">KVKK aydınlatma metni</a></p>
    <div class="tam hazir-mesaj" data-form-durum role="status" hidden></div>
  </form>
  <div class="iletisim-yan">
    {f"<h2>İletişim bilgileri</h2>{kunye_html(bilgi)}" if bilgi else ""}
    <h2>Teklif nasıl ilerler?</h2>
    <ol class="adimlar">
      <li><strong>Hesaplayın.</strong> Ürün sayfasında ölçünüzü girin, kutu sayısı çıksın.</li>
      <li><strong>Gönderin.</strong> "Bize ulaşın" düğmesi ürünü, ebadı ve kutu sayısını bu forma ekler.</li>
      <li><strong>Teklifi alın.</strong> Fiyatı ve <a href="{kok}teslimat/">teslimat</a> ayrıntılarını size yazarız.</li>
      <li><strong>Onaylayın.</strong> Onayınızdan sonra ödeme ve teslimatı birlikte planlarız.</li>
    </ol>
    <div class="iletisim-resim">{resim(kok, "yuzey", "zumrut-sir", "", "(min-width: 1000px) max(49vw, 640px), 100vw")}</div>
  </div>
</div>'''

    sayfa("iletisim/", baslik="İletişim: fiyat teklifi ve numune", aciklama="Karo ve fayans için fiyat teklifi alın, numune isteyin ya da uygulama sorunuzu yazın. Ürün, ebat ve kutu sayısını forma eklemeniz yeterli.",
          govde=govde, konum=[ANA, ("İletişim", "iletisim/")], aktif="iletisim", tur_="ContactPage", sema=S.ek_magaza,
          ara={"t": "Sayfa", "k": "iletişim adres telefon numune teklif fiyat whatsapp"})


SSS_BAGLAR = {  # soru grubunun yanında duran bağlantılar
    "Ürün ve seçim": [(REHBER[r]["kisa_baslik"], f"rehber/{r}/") for r in ("seramik-mi-porselen-mi", "banyo-icin-karo-secimi")] + [("Karo ve fayans sözlüğü", f"rehber/{I.SOZLUK['slug']}/")],
    "Hesaplama": [("Fayans hesaplama", "fayans-hesaplama/"), ("Derz hesaplama", "derz-hesaplama/"), (REHBER["karo-olculeri"]["kisa_baslik"], "rehber/karo-olculeri/")],
    "Sipariş ve teslimat": [("Teslimat", "teslimat/"), ("İade ve değişim", "iade-ve-degisim/")],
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
  <h1>Karo ve fayans hakkında sık sorulan sorular</h1>
  <p class="giris">Seçim, hesaplama ve sipariş üzerine kısa cevaplar. Aradığınız yoksa <a href="{kok}iletisim/#form">bize yazın</a>.</p>
</div></div>
<div class="genis serit-bant">{resim(kok, "yuzey", "micir-acik", "", "100vw", oncelik=True)}</div>{ic}'''

    sayfa("sss/", baslik="Sık sorulan sorular: karo ve fayans", aciklama="Fayans ile seramik aynı şey mi, banyo zeminine hangi karo, kaç kutu alınmalı, nasıl sipariş verilir? Karo ve fayans hakkında kısa cevaplar.",
          govde=govde, konum=[ANA, ("Sık sorulan sorular", "sss/")], tur_="FAQPage", sema=S.ek_soru_sayfasi(tum), ara={"t": "Sayfa", "k": " ".join(s for s, _ in tum)})


def duz_sayfa(yol, baslik, h1, aciklama, giris, bolumler, *, eksik, karo, ad=None):
    """Koşul sayfaları. bolumler: (kimlik, başlık, html ya da None). Bilgisi eksik sayfa dizine kapalı kalır."""
    dolu = [(i, b, h) for i, b, h in bolumler if h]
    metin = "".join(f'<h2 id="{i}">{b}</h2>{h}' for i, b, h in dolu)

    def govde(kok):
        return f'''
<div class="sayfa-bas"><div class="kap"><h1>{e(h1)}</h1><p class="giris">{e(giris)}</p></div></div>
<div class="genis serit-bant">{resim(kok, "yuzey", karo, "", "100vw", oncelik=True)}</div>
<div class="kap yazi-duzen">
  <nav class="icindekiler" aria-label="Bu sayfada"><h2>Bu sayfada</h2><ol>{icindekiler(metin)}</ol></nav>
  <article class="metin">{metin.replace("{kok}", kok)}<p class="kunye-satir">Son güncelleme: <time datetime="{{SON}}">{{SON_TR}}</time></p></article>
</div>'''
    sayfa(yol, baslik=baslik, aciklama=aciklama, govde=govde, konum=[ANA, (ad or h1, yol)], noindex=eksik, ara={"t": "Sayfa", "k": f"{h1} {giris}"})


def kosul_sayfalari():
    K = {a: kosul(a) for a in ("teslimat_bolgeleri", "teslimat_suresi", "teslimat_ucreti", "iade_suresi", "iade_kosullari", "bildirim_suresi", "hukuki_sebep", "aktarim")}
    eposta = None if bos(AYAR["eposta"]) else eposta_bag(AYAR["eposta"])
    yaz = eposta or '<a href="{kok}iletisim/#form">iletişim formu</a>'

    bolge = "".join(x for x in (f"<p>Teslimat yaptığımız bölgeler: {e(K['teslimat_bolgeleri'])}.</p>" if K["teslimat_bolgeleri"] else "",
                                f"<p>Stoktaki ürünler {e(K['teslimat_suresi'])} iş günü içinde teslim edilir.</p>" if K["teslimat_suresi"] else ""))
    duz_sayfa("teslimat/", "Karo ve fayans teslimatı", "Teslimat", "Karo teslimatında bölge, süre ve ücret; kutuları teslim alırken ne kontrol edilir, döşemeye kadar nasıl saklanır?",
              "Teslim alırken neye bakacağınız ve kutuları döşemeye kadar nasıl saklayacağınız.", [
                  ("bolgeler", "Bölge ve süre", (bolge or "<p>Teslimat bölgesi ve süresi ürüne ve miktara göre değişir.</p>") + "<p>Kesin tarihi, teklifi onayladığınızda sizinle paylaşırız.</p>"),
                  ("ucret", "Teslimat ücreti", f"<p>{e(K['teslimat_ucreti'])}.</p>" if K["teslimat_ucreti"] else "<p>Ücret adrese ve kutu sayısına göre teklifte ayrı satır olarak yazar.</p>"),
                  ("kontrol", "Teslim alırken kontrol edin", "<ul><li>Kutu sayısını irsaliyeyle karşılaştırın.</li><li>Kutularda ezik, ıslaklık ya da kırık sesi olup olmadığına bakın. Hasarlı kutuyu tutanakla teslim alın.</li><li>Kutuların üzerindeki parti ve ton bilgisinin aynı olduğunu kontrol edin.</li></ul>"),
                  ("saklama", "Döşemeye kadar saklama", "<p>Kutuları kuru, düz bir zeminde ve mümkünse palet üzerinde saklayın. Döşemeye başlamadan önce birkaç kutuyu açıp karoları karıştırarak dizin; doğal ton farkları yüzeye dengeli dağılır.</p>"),
              ], karo="traverten-kum", eksik=not all(K[x] for x in ("teslimat_bolgeleri", "teslimat_suresi", "teslimat_ucreti")))

    kos = (f"<p>Açılmamış ve hasarsız kutuları teslimden sonra {e(K['iade_suresi'])} gün içinde iade edebilirsiniz.</p>" if K["iade_suresi"] else "") + (f"<p>{e(K['iade_kosullari'])}.</p>" if K["iade_kosullari"] else "")
    duz_sayfa("iade-ve-degisim/", "Karo iade ve değişim koşulları", "İade ve değişim", "Açılmamış karo kutularının iadesi, hasarlı ya da yanlış gelen ürünün bildirimi ve döşenmiş karolar hakkında bilmeniz gerekenler.",
              "Artan, hasarlı ya da yanlış gelen karolar için ne yapacağınız.", [
                  ("kosullar", "Artan kutular", (kos or "<p>İade yalnızca açılmamış ve hasarsız kutular için mümkündür. Süre ve koşulları sipariş vermeden önce teklifinizde yazılı olarak isteyin.</p>") + "<p>Mesafeli satışlarda tüketicinin yasal cayma hakkı saklıdır.</p>"),
                  ("hatali", "Hasarlı ya da yanlış ürün", f"<p>Hasarlı gelen ya da siparişinize uymayan ürünü {('teslimden sonra ' + e(K['bildirim_suresi']) + ' içinde ') if K['bildirim_suresi'] else 'döşemeden önce '}fotoğrafıyla birlikte bildirin: {yaz}.</p>"),
                  ("dosenmis", "Döşenmiş karolar", "<p>Döşenmiş, kesilmiş ya da yapıştırıcıya değmiş karolar iade alınamaz. Döşemeye başlamadan önce ürünü, tonu ve parti bilgisini kontrol edin.</p>"),
              ], karo="damar-gece", eksik=not all(K[x] for x in ("iade_suresi", "iade_kosullari", "bildirim_suresi")))

    unvan = None if bos(AYAR["veri_sorumlusu"]) else AYAR["veri_sorumlusu"]
    duz_sayfa("kvkk/", "KVKK aydınlatma metni", "KVKK aydınlatma metni", "Sırlı Seramik'in teklif ve iletişim taleplerinde hangi kişisel verileri neden işlediği, tarayıcınızda ne kaldığı ve KVKK kapsamındaki haklarınız.",
              "Kişisel verilerinizin hangi amaçla işlendiği ve haklarınız.", [
                  ("sorumlu", "Veri sorumlusu", f"<p>{e(', '.join(x for x in (unvan or AYAR['ad'], adres_metni()) if x))}</p>"),
                  ("veriler", "İşlenen veriler ve amaç", "<p>Teklif istediğinizde ya da bize yazdığınızda paylaştığınız ad soyad, telefon, e-posta ve mesaj içeriğini yalnızca talebinizi yanıtlamak için işleriz." + (f" Hukuki sebep: {e(K['hukuki_sebep'])}." if K["hukuki_sebep"] else "") + "</p>"),
                  ("tarayici", "Tarayıcınızda kalan bilgiler", "<p>Bu site çerez kullanmaz ve tarayıcınızda veri saklamaz. İletişim formu, yazdıklarınızla e-posta uygulamanızı açar; bilgiler bu siteye kaydedilmez. Yazı tipleri ve bütün dosyalar bu sitenin kendi sunucusundan yüklenir; sayfalar üçüncü taraf hizmetlere bağlanmaz.</p>"),
                  ("aktarim", "Aktarım", f"<p>{e(K['aktarim'])}.</p>" if K["aktarim"] else None),
                  ("haklar", "Haklarınız", f"<p>6698 sayılı Kişisel Verilerin Korunması Kanunu'nun 11. maddesi uyarınca verilerinizin işlenip işlenmediğini öğrenme, işlenmişse bilgi isteme, düzeltilmesini ya da silinmesini isteme ve kanunda sayılan diğer haklara sahipsiniz. Başvurunuzu bize iletin: {yaz}.</p>"),
              ], karo="kirec-sir", eksik=not (unvan and adres_metni() and eposta and K["hukuki_sebep"] and K["aktarim"]))


# ——— Arama, 404 ———
def arama_ve_404():
    def ara(kok):
        oneri = "".join(f'<li><a href="{kok}ara/?q={q}">{q}</a></li>' for q in ("mavi", "mermer", "60x120", "banyo", "derz"))
        return f'''
<div class="sayfa-bas"><div class="kap">
  <h1>Ne arıyorsunuz?</h1>
  <form class="arama-form" role="search" data-arama action="{kok}ara/"><label class="gizli" for="arama-girdi">Sitede ara</label>
    <input id="arama-girdi" type="search" name="q" placeholder="Porselen, mozaik, derz, 60x120" autocomplete="off"><button class="dugme" type="submit">Ara</button></form>
  <ul class="terimler" data-arama-oneri>{oneri}</ul>
  <p class="sayac" data-arama-bilgi role="status"></p>
</div></div>
<div class="kap"><ul class="arama-sonuc" data-arama-sonuc></ul></div>'''

    sayfa("ara/", baslik="Sitede ara", aciklama="Sırlı Seramik ürünlerinde, malzeme sayfalarında ve rehberlerde arayın.", govde=ara, konum=[ANA, ("Ara", "ara/")], noindex=True)

    def bulunamadi(kok):
        return f'''
<div class="eksik">
  <div class="eksik-duvar">{resim(kok, "mekan", "eksik", "", "100vw", oncelik=True)}</div>
  <div class="kap"><h1>Bu karo eksik</h1><p class="giris">Aradığınız sayfa taşınmış ya da hiç var olmamış olabilir.</p>
  <p class="eylem"><a class="dugme" href="{kok}koleksiyonlar/">Ürünleri gör</a><a class="bag" href="{kok}ara/">Sitede ara</a><a class="bag" href="{kok}">Ana sayfa</a></p></div>
</div>'''
    sayfa("404.html", baslik="Sayfa bulunamadı", aciklama="Aradığınız sayfa taşınmış ya da hiç var olmamış olabilir. Ürünlere dönün ya da sitede arayın.", govde=bulunamadi, noindex=True)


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
