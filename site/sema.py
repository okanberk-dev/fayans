# -*- coding: utf-8 -*-
"""Yapılandırılmış veri (JSON-LD). Her sayfada tek bir @graph bulunur; düğümler @id ile birbirine bağlanır.

Kural: sayfada görünmeyen bilgi buraya yazılmaz, yer tutucu kalan alan eklenmez.
"""
import icerik as I
from ortak import (AYAR, KATEGORI, URUN, adres_metni, alan_cumle, bas_harf, bos, ebat_sayi, gorsel_url, kisa_bilgi, kutu_m2, mutlak, tur_ad, whatsapp_url)


def org_kisa():
    return {"@type": "Organization", "@id": mutlak("#org"), "name": AYAR["ad"], "url": AYAR["site_url"],
            "logo": {"@type": "ImageObject", "@id": mutlak("#logo"), "url": mutlak("assets/logo-512.png"), "contentUrl": mutlak("assets/logo-512.png"), "width": 512, "height": 512, "caption": AYAR["ad"]}}


def org_tam():
    org = org_kisa()
    org.update({"alternateName": AYAR["kisa_ad"], "image": {"@id": mutlak("#logo")}, "description": AYAR["aciklama"], "slogan": AYAR["slogan"],
                "knowsAbout": ["Fayans", "Duvar seramiği", "Porselen karo", "Seramik mozaik", "Desenli karo", "Terrazzo", "Derz", "Karo döşeme"]})
    if not bos(AYAR["veri_sorumlusu"]):
        org["legalName"] = AYAR["veri_sorumlusu"]
    iletisim = {"@type": "ContactPoint", "contactType": "sales", "availableLanguage": "tr", "areaServed": "TR"}
    if not bos(AYAR["eposta"]):
        org["email"] = iletisim["email"] = AYAR["eposta"]
    if not bos(AYAR["telefon"]):
        org["telephone"] = iletisim["telephone"] = AYAR["telefon"]
    if "email" in iletisim or "telephone" in iletisim:
        org["contactPoint"] = iletisim
    if adres():
        org["address"] = adres()
    sosyal = [v for v in AYAR["sosyal"].values() if v]
    if sosyal:
        org["sameAs"] = sosyal
    return org


def adres():
    a = AYAR["adres"]
    if not adres_metni():
        return None
    d = {"@type": "PostalAddress", "streetAddress": a["sokak"], "addressRegion": a["il"], "addressCountry": a["ulke"]}
    if not bos(a["ilce"]):
        d["addressLocality"] = a["ilce"]
    if not bos(a["posta_kodu"]):
        d["postalCode"] = a["posta_kodu"]
    return d


def magaza():
    """Adres girildiğinde yerel işletme kaydı."""
    if not adres():
        return []
    m = {"@type": "HomeGoodsStore", "@id": mutlak("#magaza"), "name": AYAR["ad"], "url": mutlak("iletisim/"), "address": adres(),
         "image": mutlak(gorsel_url("mekan", "mutfak", 1600)), "parentOrganization": {"@id": mutlak("#org")}}
    if not bos(AYAR["telefon"]):
        m["telephone"] = AYAR["telefon"]
    if AYAR["konum"].get("enlem") is not None:
        m["geo"] = {"@type": "GeoCoordinates", "latitude": AYAR["konum"]["enlem"], "longitude": AYAR["konum"]["boylam"]}
    saat = [{"@type": "OpeningHoursSpecification", "dayOfWeek": s["schema_gunler"], "opens": s["acilis"], "closes": s["kapanis"]}
            for s in AYAR["calisma_saatleri"] if s.get("acilis") and s.get("kapanis")]
    if saat:
        m["openingHoursSpecification"] = saat
    return [m]


def sss(url, sorular):
    return {"@type": "FAQPage", "@id": url + "#sss", "url": url, "inLanguage": "tr-TR", "isPartOf": {"@id": url + "#sayfa"}, "mainEntity": soru_listesi(sorular)}


def soru_listesi(sorular):
    return [{"@type": "Question", "name": s, "acceptedAnswer": {"@type": "Answer", "text": c}} for s, c in sorular]


def graf(*, yol, url, title, aciklama, konum, tur, tarih, gorseller, ek, kelime):
    """Sayfanın bütün düğümleri: kuruluş, site, sayfa, konum ve sayfaya özel düğümler."""
    site = {"@type": "WebSite", "@id": mutlak("#site"), "url": AYAR["site_url"], "name": AYAR["ad"], "inLanguage": "tr-TR", "publisher": {"@id": mutlak("#org")}}
    if yol == "":
        site["alternateName"] = AYAR["kisa_ad"]
        site["description"] = AYAR["aciklama"]
        site["potentialAction"] = {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": mutlak("ara/") + "?q={search_term_string}"},
                                   "query-input": "required name=search_term_string"}
    s = {"@type": tur, "@id": url + "#sayfa", "url": url, "name": title, "description": aciklama, "inLanguage": "tr-TR",
         "isPartOf": {"@id": mutlak("#site")}, "publisher": {"@id": mutlak("#org")}, "datePublished": tarih["ilk"], "dateModified": tarih["son"]}
    dugumler = [org_tam() if yol in ("", "hakkimizda/", "iletisim/") else org_kisa(), site, s]
    if gorseller:
        s["primaryImageOfPage"] = {"@id": url + "#gorsel"}
        dugumler.append({"@type": "ImageObject", "@id": url + "#gorsel", "url": mutlak(gorseller[0][0]), "contentUrl": mutlak(gorseller[0][0]), "caption": gorseller[0][1]})
    if konum:
        s["breadcrumb"] = {"@id": url + "#konum"}
        dugumler.append({"@type": "BreadcrumbList", "@id": url + "#konum", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": ad, "item": mutlak(y)} for i, (ad, y) in enumerate(konum)]})
    if ek:
        ek(url, s, dugumler, tarih, kelime)
    return dugumler


# ——— Sayfaya özel düğümler. Her biri (url, sayfa düğümü, düğüm listesi, tarih, kelime) alır. ———
def birlikte(*isler):
    def f(*a):
        for i in isler:
            if i:
                i(*a)
    return f


def ek_sss(sorular):
    return (lambda url, s, d, t, k: d.append(sss(url, sorular))) if sorular else None


def ek_magaza(url, s, d, t, k):
    d.extend(magaza())
    s["about"] = {"@id": mutlak("#org")}


def ek_hakkinda(url, s, d, t, k):
    s["mainEntity"] = {"@id": mutlak("#org")}


def ek_soru_sayfasi(sorular):
    def f(url, s, d, t, k):
        s["mainEntity"] = soru_listesi(sorular)
    return f


def urun_bag(slug):
    """Başka sayfadaki bir ürüne bağ. Tür yazılmaz: fiyatsız ikinci bir Product, Search Console'da eksik ürün sayılır."""
    u = URUN[slug]
    return {"@id": mutlak(f"urun/{slug}/#urun"), "name": f"{u['ad']} {tur_ad(u)}", "url": mutlak(f"urun/{slug}/")}


def ek_urun(u):
    def f(url, s, d, t, k):
        ebatlar = [(x["ebat"], kutu_m2(x["ebat"], x["kutu_adet"]), x["kutu_adet"]) for x in u["ebatlar"]]
        gorseller = [mutlak(gorsel_url("kart", u["slug"])), mutlak(gorsel_url("yuzey", u["slug"], 1600))]
        gorseller += [mutlak(gorsel_url("mekan", m["slug"], 1600)) for m in I.MEKANLAR if u["slug"] in m["urunler"]]
        p = {"@type": "Product", "@id": url + "#urun", "name": f"{u['ad']} {tur_ad(u)}", "alternateName": u["ad"], "description": u["aciklama"], "url": url,
             "image": list(dict.fromkeys(gorseller)), "sku": u["slug"], "brand": {"@type": "Brand", "name": AYAR["ad"]}, "category": KATEGORI[u["kategori"]]["ad"],
             "material": u["malzeme"], "color": u["renk"], "size": ", ".join(f"{x[0]} cm" for x in ebatlar), "mainEntityOfPage": {"@id": url + "#sayfa"},
             "additionalProperty": [{"@type": "PropertyValue", "name": "Yüzey", "value": u["yuzey"]}, {"@type": "PropertyValue", "name": "Kullanım alanı", "value": ", ".join(u["alan"])}]
             + [{"@type": "PropertyValue", "name": f"Bir kutu, {eb} cm", "value": m2, "unitCode": "MTK", "unitText": "m²"} for eb, m2, _ in ebatlar]}
        if len(ebatlar) == 1:
            w, h = ebat_sayi(ebatlar[0][0])
            p["width"] = {"@type": "QuantitativeValue", "value": w, "unitCode": "CMT"}
            p["height"] = {"@type": "QuantitativeValue", "value": h, "unitCode": "CMT"}
        if u.get("kalinlik"):
            p["depth"] = {"@type": "QuantitativeValue", "value": u["kalinlik"], "unitCode": "MMT"}
        if u.get("kaymazlik"):
            p["additionalProperty"].append({"@type": "PropertyValue", "name": "Kaymazlık", "value": u["kaymazlik"]})
        if isinstance(u.get("fiyat"), (int, float)):
            p["offers"] = {"@type": "Offer", "url": url, "priceCurrency": "TRY", "price": u["fiyat"], "itemCondition": "https://schema.org/NewCondition",
                           "priceSpecification": {"@type": "UnitPriceSpecification", "price": u["fiyat"], "priceCurrency": "TRY", "unitCode": "MTK",
                                                  "referenceQuantity": {"@type": "QuantitativeValue", "value": 1, "unitCode": "MTK"}},
                           "seller": {"@id": mutlak("#org")}}
        esler = I.URUN_EK.get(u["slug"], {}).get("esler", [])
        if esler:
            p["isRelatedTo"] = [urun_bag(x) for x, _ in esler if x in URUN]
        s["mainEntity"] = {"@id": url + "#urun"}
        d.append(p)
    return f


def ek_urun_listesi(urunler, ad):
    def f(url, s, d, t, k):
        s["mainEntity"] = {"@id": url + "#liste"}
        d.append({"@type": "ItemList", "@id": url + "#liste", "name": ad, "numberOfItems": len(urunler), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": mutlak(f"urun/{u['slug']}/"), "name": f"{u['ad']} {tur_ad(u)}", "image": mutlak(gorsel_url("kart", u["slug"]))} for i, u in enumerate(urunler)]})
    return f


def ek_sayfa_listesi(ogeler, ad):
    def f(url, s, d, t, k):
        s["mainEntity"] = {"@id": url + "#liste"}
        d.append({"@type": "ItemList", "@id": url + "#liste", "name": ad, "numberOfItems": len(ogeler), "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": mutlak(y), "name": a} for i, (a, y) in enumerate(ogeler)]})
    return f


def ek_makale(r):
    def f(url, s, d, t, k):
        m = {"@type": "Article", "@id": url + "#makale", "headline": r["baslik"], "description": r["aciklama"], "inLanguage": "tr-TR", "wordCount": k,
             "articleSection": "Rehber", "datePublished": t["ilk"], "dateModified": t["son"], "author": {"@id": mutlak("#org")}, "publisher": {"@id": mutlak("#org")},
             "mainEntityOfPage": {"@id": url + "#sayfa"}, "image": [mutlak(gorsel_url(r["gorsel"][0], r["gorsel"][1], 1600)), mutlak(f"assets/og/rehber-{r['slug']}.jpg")]}
        if r.get("ozet"):
            m["abstract"] = r["ozet"]
        if r.get("kaynak"):
            m["citation"] = [{"@type": "CreativeWork", "name": a, "url": u} for a, u in r["kaynak"]]
        s["mainEntity"] = {"@id": url + "#makale"}
        d.append(m)
    return f


def ek_sozluk(sz):
    def f(url, s, d, t, k):
        s["mainEntity"] = {"@id": url + "#sozluk"}
        d.append({"@type": "DefinedTermSet", "@id": url + "#sozluk", "name": sz["baslik"], "description": sz["aciklama"], "inLanguage": "tr-TR", "url": url,
                  "hasDefinedTerm": [{"@type": "DefinedTerm", "@id": f"{url}#{i}", "name": ad, "description": tanim, "url": f"{url}#{i}", "inDefinedTermSet": {"@id": url + "#sozluk"}}
                                     for i, ad, tanim, _ in sz["terimler"]]})
    return f


def ek_arac(ad, aciklama, ozellikler):
    def f(url, s, d, t, k):
        s["mainEntity"] = {"@id": url + "#arac"}
        d.append({"@type": "WebApplication", "@id": url + "#arac", "name": ad, "url": url, "description": aciklama, "applicationCategory": "UtilitiesApplication",
                  "operatingSystem": "Web", "browserRequirements": "JavaScript", "inLanguage": "tr-TR", "isAccessibleForFree": True, "featureList": ozellikler,
                  "offers": {"@type": "Offer", "price": 0, "priceCurrency": "TRY"}, "publisher": {"@id": mutlak("#org")}})
    return f


def ek_mekanlar(url, s, d, t, k):
    s["mainEntity"] = {"@id": url + "#liste"}
    d.append({"@type": "ItemList", "@id": url + "#liste", "name": "Karo kombinasyonları", "numberOfItems": len(I.MEKANLAR), "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "ImageObject", "@id": f"{url}#{m['slug']}", "name": m["baslik"], "caption": m["alt"], "description": m["metin"],
                                                          "contentUrl": mutlak(gorsel_url("mekan", m["slug"], 1600)), "url": f"{url}#{m['slug']}",
                                                          "about": [urun_bag(x) for x in m["urunler"]]}}
        for i, m in enumerate(I.MEKANLAR)]})
