# -*- coding: utf-8 -*-
"""Tayland Tiles site içeriği (İngilizce): malzeme sayfaları, rehberler, sözlük, araçlar, mekânlar, kurumsal sayfalar.

Metinler özgündür, İngiliz yazımıyladır (colour, metre) ve ondalık ayırıcı noktadır. Süslü parantezli {teslimat_suresi}
gibi ifadeler veri/site.json'daki "kosullar" alanından gelir; alan boşken o soru ziyaretçiye gösterilmez.
"""

YAYIN = "2026-12-10"  # ilk yayın tarihi; sayfaların güncelleme tarihi veri/tarihler.json'da tutulur

# ——— Malzeme (kategori) sayfaları ———
KATEGORILER = [
    {
        "slug": "ceramic-wall-tiles",
        "baslik": "Ceramic wall tiles in gloss glazes",
        "h1": "Ceramic wall tiles",
        "meta": "Gloss ceramic wall tiles in 10x10, 15x15 and 7.5x30 cm: where to use them, which grout suits them and how many boxes you need.",
        "kunye": [
            ("Water absorption", "Usually above 10% (group BIII)"),
            ("Use", "Interior walls"),
            ("Grout", "2–3 mm"),
            ("Wastage", "10% for a straight layout, 15% for diagonal and herringbone"),
            ("Care", "Wipe the glaze with a damp cloth; it never needs sealing"),
        ],
        "ad": "Ceramic wall tiles",
        "doku": "cobalt-glaze",
        "tanim": "Ceramic wall tiles are light, glazed tiles with a porous body, made for interior walls.",
        "giris": "Bright, glossy glazes look their best on a wall. Use them wherever you want to play with colour and light, from the kitchen splashback to a shower niche.",
        "nerede": [
            "Kitchen splashbacks",
            "Bathroom and shower walls",
            "Behind basins and inside niches",
            "Feature walls",
        ],
        "dikkat": [
            "Ceramic wall tiles are not made for floors. Choose porcelain underfoot.",
            "Glazes with a handmade look vary in tone from tile to tile. That variation is natural and gives the wall depth.",
            "On small tiles the grout lines become part of the pattern, so try the grout colour in the preview first.",
        ],
        "sss": [
            ("Can ceramic wall tiles go behind a hob?", "Yes. The body and the glaze are fired at high temperatures, so heat from a hob does not affect them. Grout is the weaker point: if you use epoxy, check the temperature limit on its data sheet."),
            ("Can I use ceramic wall tiles on a floor?", "We advise against it. Their porous body and glaze are not designed for foot traffic and wear. Choose porcelain tiles for floors."),
            ("Do gloss glazed tiles stain in a kitchen?", "The glazed surface does not absorb water or stains and wipes clean. The grout is the most sensitive part of a splashback, so stain-resistant epoxy grout is worth considering."),
        ],
    },
    {
        "slug": "marble-effect-porcelain",
        "baslik": "Marble-effect porcelain tiles",
        "h1": "Marble-effect porcelain tiles",
        "meta": "Marble-effect porcelain tiles in 60x120 and 60x60 cm. How they differ from real marble, matt or polished finish, vein direction and grout advice.",
        "kunye": [
            ("Water absorption", "0.5% or less (group BIa)"),
            ("Use", "Interior floors and walls"),
            ("Grout", "About 2 mm on rectified tiles, in the same tone as the tile"),
            ("Wastage", "10%, or 15% if you match the veins"),
            ("Care", "No sealing; acidic liquids do not etch it the way they etch marble"),
        ],
        "ad": "Marble-effect porcelain",
        "doku": "white-vein",
        "tanim": "Marble-effect porcelain carries the veining of natural marble on a porcelain tile and needs far less care than the stone itself.",
        "giris": "The flowing veins of marble with the strength of porcelain. Large formats keep grout lines to a minimum and give wide, unbroken surfaces.",
        "nerede": [
            "Living room and hallway floors",
            "Bathroom floors and walls",
            "Kitchen splashbacks",
            "Walls behind basins and cabinets",
        ],
        "dikkat": [
            "Large formats (60×120 cm and up) mean fewer grout lines, but they need a flat base and an experienced tiler.",
            "A polished surface can be slippery when wet. Choose a matt finish for bathroom floors.",
            "Dry-lay the tiles first to plan the direction of the veins.",
        ],
        "sss": [
            ("What is the difference between marble-effect porcelain and real marble?", "Marble is porous: acidic liquids such as lemon juice and vinegar mark it, and it needs regular sealing. Porcelain absorbs very little water, so it resists stains and never needs sealing."),
            ("Can I use polished porcelain in a bathroom?", "On the walls, yes. On wet floors a polished tile may not offer enough slip resistance, so choose a matt or semi-matt finish."),
        ],
    },
    {
        "slug": "terrazzo-effect-porcelain",
        "baslik": "Terrazzo-effect porcelain tiles",
        "h1": "Terrazzo-effect porcelain tiles",
        "meta": "40x40 cm terrazzo-effect porcelain tiles. How they differ from poured terrazzo, how to choose chip size and colour, and where they work at home.",
        "kunye": [
            ("Water absorption", "0.5% or less (group BIa)"),
            ("Use", "Kitchen, bathroom, hallway and shop floors"),
            ("Grout", "2–3 mm, in a light grey close to the background"),
            ("Wastage", "10% for a straight layout"),
            ("Care", "No polishing, no sealing"),
        ],
        "ad": "Terrazzo-effect porcelain",
        "doku": "speckle",
        "tanim": "Terrazzo-effect porcelain recreates traditional terrazzo, a floor of stone and marble chips set in a binder, on a porcelain tile.",
        "giris": "The liveliness of the chips with the ease of porcelain. Coloured chips tie together the fabrics and accessories in a room.",
        "nerede": [
            "Kitchen and dining floors",
            "Hallways",
            "Café and shop floors",
            "Bathroom floors",
        ],
        "dikkat": [
            "Match the chip size to the room. Large chips can look busy in a small space.",
            "Pick up one of the chip colours on the wall to pull the room together.",
        ],
        "sss": [
            ("What is the difference between real terrazzo and terrazzo-effect porcelain?", "Traditional terrazzo is poured and ground on site or supplied as ready-made slabs. It looks seamless but takes a long time to install. Terrazzo-effect porcelain is a finished tile: it is quicker to lay, resists stains and shows fine grout lines."),
        ],
    },
    {
        "slug": "concrete-and-stone-effect-porcelain",
        "baslik": "Concrete and stone-effect porcelain tiles",
        "h1": "Concrete and stone-effect porcelain tiles",
        "meta": "Concrete, travertine and anthracite stone-effect porcelain in 80x80 and 60x120 cm. Using it indoors and out, slip resistance and laying large formats.",
        "kunye": [
            ("Water absorption", "0.5% or less (group BIa)"),
            ("Use", "Floors and walls; outdoors with suitable products"),
            ("Grout", "About 2 mm on rectified tiles, tone on tone"),
            ("Wastage", "10%"),
            ("Laying", "Adhesive on both faces from 60×120 cm upwards"),
        ],
        "ad": "Concrete and stone-effect porcelain",
        "doku": "concrete",
        "tanim": "Concrete and stone-effect porcelain carries the texture of raw concrete, travertine and dark stone, and suits plain, open spaces.",
        "giris": "Calm, matt, textured surfaces. Large formats mean few grout lines and a quiet backdrop across wide floors.",
        "nerede": [
            "Living rooms and open-plan spaces",
            "Office and shop floors",
            "Bathroom floors and walls",
            "Balconies and terraces, with suitable products",
        ],
        "dikkat": [
            "For outdoor use, check the declared frost resistance and slip rating.",
            "From 60×120 cm upwards, spread adhesive on both the base and the back of the tile.",
            "Travertine-effect porcelain needs none of the filling and sealing that natural travertine does.",
        ],
        "sss": [
            ("Can stone-effect porcelain be used outdoors?", "Porcelain is the best type of tile for outdoor use because it absorbs so little water. Still, check that the product is declared frost resistant and has a slip rating suitable for outdoors."),
            ("Who should lay large-format tiles?", "Tiles of 60×120 cm and above need a flat base, the right adhesive and adhesive on both faces. We recommend a tiler with large-format experience."),
        ],
    },
    {
        "slug": "patterned-tiles",
        "baslik": "Patterned tiles with a cement-tile look",
        "h1": "Patterned tiles",
        "meta": "20x20 cm patterned tiles with a cement-tile look. Practical advice on tile rugs, lining up the pattern, wastage and choosing a grout colour.",
        "kunye": [
            ("Common size", "20×20 cm"),
            ("Use", "Floors, splashbacks, feature walls"),
            ("Grout", "2 mm, in the background colour of the pattern"),
            ("Wastage", "15%, because cuts must follow the pattern"),
            ("Laying", "Start from the centre of the room"),
        ],
        "ad": "Patterned tiles",
        "doku": "compass",
        "tanim": "Patterned tiles are decorative tiles, most often 20×20 cm, whose motif is completed by the tiles around them.",
        "giris": "A language that comes from encaustic cement tiles. Lines that stop short on one tile become a pattern when four of them meet.",
        "nerede": [
            "Kitchen and bathroom floors",
            "Tile rugs in hallways",
            "Splashbacks and feature walls",
            "Stair risers",
        ],
        "dikkat": [
            "Plan the pattern from the centre of the room so that the cuts are equal at the edges.",
            "Cuts have to line up for the pattern to continue, so allow more wastage (15%) than for plain tiles.",
            "A border of plain tiles calms a busy pattern.",
        ],
        "sss": [
            ("Why do patterned tiles need more wastage?", "Tiles are cut to line up so that the pattern continues correctly at the edges, which leaves more offcuts than plain tiles do. We suggest allowing 15%."),
            ("Which grout colour works with patterned tiles?", "A grout close to the background colour keeps the lines from cutting through the motif and lets the pattern stand out."),
        ],
    },
    {
        "slug": "mosaic-tiles",
        "baslik": "Ceramic mosaic tiles on mesh sheets",
        "h1": "Ceramic mosaic tiles",
        "meta": "Ceramic mosaic tiles on 30x30 cm mesh sheets. Using them on shower walls, niches and curves, counting sheets, grout colour and laying tips.",
        "kunye": [
            ("Piece size", "Usually 1–5 cm"),
            ("Sheet", "30×30 cm, about 0.09 m²"),
            ("Use", "Showers, niches, splashbacks, curved surfaces"),
            ("Grout", "1.5–2 mm"),
            ("Wastage", "10%"),
        ],
        "ad": "Mosaic tiles",
        "doku": "mosaic",
        "tanim": "Mosaic tiles are small pieces, usually 1–5 cm across, joined on mesh-backed sheets.",
        "giris": "Small pieces for flexible surfaces. They follow curved walls, niches and other awkward shapes with ease.",
        "nerede": [
            "Shower niches and shower floors",
            "Splashbacks",
            "Curved walls and columns",
            "Accent bands",
        ],
        "dikkat": [
            "Grout covers a large share of a mosaic, so its colour has a strong effect on the result.",
            "Mosaic is sold by the sheet rather than by the square metre: one 30×30 cm sheet covers about 0.09 m².",
            "On a shower floor the extra grout lines add grip underfoot.",
        ],
        "sss": [
            ("How do I work out how much mosaic I need?", "Mosaic comes in sheets. Divide the area by the area of one sheet: a 30×30 cm sheet covers 0.09 m². The product page shows what a box holds, and you can enter the box area in our tile calculator to get the number of boxes."),
            ("How do I choose a grout colour for mosaic?", "With so many grout lines, a tone-on-tone grout or one slightly lighter than the tile keeps the surface calm. A contrasting grout makes the grid stand out."),
        ],
    },
    {
        "slug": "terracotta-tiles",
        "baslik": "Terracotta floor tiles",
        "h1": "Terracotta tiles",
        "meta": "20x20 cm terracotta floor tiles. Sealing and care, wide grout joints, what to check before using them outdoors, and framing patterned tiles.",
        "kunye": [
            ("Surface", "Unglazed, porous"),
            ("Use", "Kitchens, sunrooms, borders"),
            ("Grout", "5 mm or more, in warm grey or beige"),
            ("Wastage", "10%"),
            ("Care", "Seal after laying, then reseal from time to time"),
        ],
        "ad": "Terracotta tiles",
        "doku": "terracotta",
        "tanim": "Terracotta tiles are porous floor tiles made of fired clay, with a warm red-brown tone.",
        "giris": "The warmth of earth and a handmade character. For kitchens, sunrooms and as a frame around patterned tiles.",
        "nerede": [
            "Kitchen floors",
            "Sunrooms and verandas",
            "Borders for patterned tiles",
            "Rustic and Mediterranean interiors",
        ],
        "dikkat": [
            "Unglazed terracotta is porous. Seal it after laying and renew the sealer from time to time.",
            "Natural colour differences between tiles are part of its character. Mix tiles from several boxes before laying.",
            "Outdoors, use only products declared frost resistant.",
        ],
        "sss": [
            ("Do terracotta tiles need maintenance?", "Yes. Unglazed terracotta is porous, so seal it after laying and renew the sealer depending on how heavily the floor is used."),
        ],
    },
]

# ——— Rehberler ———
REHBERLER = [
    {
        "slug": "ceramic-or-porcelain",
        "seo": "Ceramic or porcelain tiles? Differences and uses",
        "meta": "The difference between ceramic and porcelain tiles comes down to water absorption. Which one suits floors, bathrooms, kitchens and outdoors, in tables.",
        "gorsel": ("yuzey", "white-vein", "Raking light across marble-effect porcelain tiles and their fine grout line"),
        "kaynak": [("ISO 13006: Ceramic tiles, classification", "https://www.iso.org/standard/63406.html"), ("ISO 10545-3: Water absorption", "https://www.iso.org/standard/68006.html"),
                   ("ISO 10545-7: Surface abrasion of glazed tiles (PEI)", "https://www.iso.org/standard/18621.html"),
                   ("DGUV: FAQ on the EN 16165 slip resistance standard", "https://www.dguv.de/ifa/pruefung-zertifizierung/pruefung-von-bodenbelaegen/faq-zur-din-en-16165/index-2.jsp")],
        "baslik": "Ceramic or porcelain tiles? The differences and where to use each",
        "kisa_baslik": "Ceramic or porcelain?",
        "aciklama": "What separates ceramic from porcelain is how much water the tile absorbs. These tables show which one suits floors, bathrooms, kitchens and outdoor areas.",
        "ozet": "Choose porcelain for floors, wet areas and outdoors, and ceramic wall tiles for interior walls, especially where you want colour and a gloss glaze. The key measure is water absorption: 0.5% or less for porcelain, usually more than 10% for ceramic wall tiles.",
        "doku": "white-vein",
        "ilgili": ["cobalt-glaze", "white-vein", "concrete-grey", "travertine-sand"],
        "govde": """
<h2 id="water-absorption">The main difference: water absorption</h2>
<p>Ceramic tiles are made by shaping and firing clay, quartz and feldspar. Depending on the mix and the firing temperature, the body becomes denser and takes in less water. That is why the international classification (EN 14411 and ISO 13006) groups tiles by water absorption first.</p>
<div class="tablo-kutu"><table>
<caption class="gizli">Dry-pressed tiles grouped by water absorption</caption>
<thead><tr><th scope="col">Group</th><th scope="col">Water absorption (E)</th><th scope="col">Common name and typical use</th></tr></thead>
<tbody>
<tr><th scope="row">BIa</th><td>E ≤ 0.5%</td><td>Porcelain: floors, walls, outdoors</td></tr>
<tr><th scope="row">BIb</th><td>0.5% &lt; E ≤ 3%</td><td>Dense-bodied floor tile</td></tr>
<tr><th scope="row">BIIa</th><td>3% &lt; E ≤ 6%</td><td>Floor and wall tile</td></tr>
<tr><th scope="row">BIIb</th><td>6% &lt; E ≤ 10%</td><td>Floor and wall tile</td></tr>
<tr><th scope="row">BIII</th><td>E &gt; 10%</td><td>Ceramic wall tile: interior walls</td></tr>
</tbody></table></div>
<p class="soluk">The table covers dry-pressed tiles (group B). Extruded tiles are classified in group A with similar ranges.</p>
<p>Porcelain sits in the group with the lowest absorption. Its dense body makes it more resistant to impact, wear and freeze-thaw cycles. A ceramic wall tile is more porous and lighter: it cuts easily, holds well to the wall and carries bright, glossy glazes.</p>

<h2 id="comparison">Side by side</h2>
<div class="tablo-kutu"><table>
<caption class="gizli">Porcelain compared with ceramic wall tiles</caption>
<thead><tr><th scope="col">Property</th><th scope="col">Porcelain</th><th scope="col">Ceramic wall tile</th></tr></thead>
<tbody>
<tr><th scope="row">Body</th><td>Dense, few pores</td><td>Porous, light</td></tr>
<tr><th scope="row">Water absorption</th><td>0.5% or less</td><td>Usually above 10%</td></tr>
<tr><th scope="row">Cutting and drilling</th><td>Harder; needs diamond tools</td><td>Easy</td></tr>
<tr><th scope="row">Typical use</th><td>Floors, walls, wet areas, outdoors</td><td>Interior walls</td></tr>
<tr><th scope="row">Outdoors and frost</th><td>Can be suitable; check the declared frost resistance</td><td>Not recommended</td></tr>
<tr><th scope="row">Finishes</th><td>Matt, semi-matt, polished, textured</td><td>Mostly gloss and matt glazes</td></tr>
</tbody></table></div>

<h2 id="where">Which one goes where?</h2>
<ul>
<li><strong>Living room, corridor and hallway floors:</strong> Porcelain. It takes foot traffic and wear.</li>
<li><strong>Bathroom floors and showers:</strong> Matt porcelain with a good slip rating. The walls can be porcelain or ceramic.</li>
<li><strong>Kitchen splashbacks:</strong> Both work. If you want colour and a gloss glaze, ceramic is a good choice.</li>
<li><strong>Balconies, terraces and facades:</strong> Porcelain declared frost resistant.</li>
</ul>

<h2 id="pei">Wear rating for glazed floors (PEI)</h2>
<p>The PEI rating (EN ISO 10545-7) shows how well a glazed tile resists surface wear. Check it when you choose a glazed tile for a floor:</p>
<ul>
<li><strong>PEI 0:</strong> Walls only.</li>
<li><strong>PEI 1:</strong> Areas walked on barefoot or in soft soles.</li>
<li><strong>PEI 2:</strong> Light residential traffic, such as bedrooms and bathrooms.</li>
<li><strong>PEI 3:</strong> All rooms in a home.</li>
<li><strong>PEI 4:</strong> Heavy residential traffic and light commercial areas.</li>
<li><strong>PEI 5:</strong> Heavy commercial traffic.</li>
</ul>
<p>Unglazed, through-coloured porcelain is tested for deep abrasion (EN ISO 10545-6) instead of PEI.</p>

<h2 id="slip-resistance">Slip resistance in wet areas</h2>
<p>Slip resistance is measured on a ramp and rated from R9 to R13; the higher the number, the better the grip. For bathroom floors at home, R10 or above is the usual choice. Wet areas walked on barefoot, such as pool surrounds, also have classes A, B and C. For years these ratings were known by DIN 51130 and DIN 51097. In 2021 the test methods were brought together in EN 16165, and the R and A–B–C classes are still in use. A product data sheet may quote either standard.</p>
<p>Polished surfaces can be slippery when wet, so choose a matt finish for wet floors.</p>
""",
        "sss": [
            ("Can porcelain tiles go on a wall?", "Yes. Porcelain works on walls too, and it is a popular choice in bathrooms where the same tile runs from floor to wall. Because of its weight, large formats need a suitable adhesive spread on both faces."),
            ("Can ceramic wall tiles go on a floor?", "We advise against it. Their porous body and glaze are not designed for foot traffic and wear; on a floor they can crack or the glaze can wear away."),
            ("Can porcelain tiles be used outdoors?", "Porcelain absorbs very little water, which makes it the best type of tile for outdoor use. Still, check that the product is declared frost resistant and look at its slip rating."),
        ],
    },
    {
        "slug": "how-to-choose-grout-colour",
        "seo": "How to choose a grout colour: tone, width, type",
        "meta": "Tone on tone or contrast? How to choose grout colour, joint width and cement or epoxy grout, with a table of suggestions for each type of tile.",
        "gorsel": ("mekan", "derz", "The same cobalt tile with three grout colours: off-white on the left, dark grey in the middle, black on the right"),
        "kaynak": [],
        "baslik": "How to choose a grout colour: tone, width and material",
        "kisa_baslik": "How to choose a grout colour",
        "aciklama": "Tone on tone or contrast? How to pick the grout colour, the joint width and cement or epoxy grout for each type of tile.",
        "ozet": "To let the tile itself stand out, choose a grout close to its colour. To bring out the layout and the grid, choose a contrasting grout. On floors, very light grout shows dirt sooner. In areas such as splashbacks and showers, stain-resistant epoxy grout is worth considering.",
        "doku": "chalk-glaze",
        "ilgili": ["cobalt-glaze", "emerald-glaze", "deep-blue", "compass"],
        "govde": """
<h2 id="tone">Tone on tone or contrast?</h2>
<p>Grout is only a thin line between tiles, yet it largely decides how a surface reads. With a grout close to the tile colour, the lines fade and the surface looks like one piece. This gives a calm result with large marble and stone-effect tiles, patterned tiles and small rooms.</p>
<p>A contrasting grout turns the grid into a graphic. Dark grey grout with white tiles, or light grout with a cobalt glaze, makes the layout itself part of the design. Contrast also shows how straight the tiles are, so it calls for careful work.</p>
<div class="tablo-kutu"><table>
<caption class="gizli">Suggested grout approach by type of tile</caption>
<thead><tr><th scope="col">Tile</th><th scope="col">Suggested approach</th><th scope="col">Why</th></tr></thead>
<tbody>
<tr><th scope="row">Large marble or stone-effect tile</th><td>Tone on tone</td><td>Looks like unbroken natural stone</td></tr>
<tr><th scope="row">Gloss coloured wall tile</th><td>Light or contrasting</td><td>Brings out the rhythm and the handmade look</td></tr>
<tr><th scope="row">Patterned tile</th><td>Close to the background colour</td><td>Keeps the grout from cutting the motif</td></tr>
<tr><th scope="row">Mosaic</th><td>Tone on tone or slightly lighter</td><td>Keeps many grout lines from looking busy</td></tr>
<tr><th scope="row">Terracotta</th><td>Warm grey or beige</td><td>Supports the natural tone of the tile</td></tr>
</tbody></table></div>

<h2 id="width">Joint width</h2>
<p>How straight the tile edges are decides the joint width. Rectified tiles, whose edges are ground to size, allow a narrow joint of about 2 mm. Tiles that are not rectified need 3 mm or more to absorb small differences in size (calibre). In every case, keep to the minimum joint the manufacturer recommends. Never lay tiles without joints: they can push against each other as the building and the temperature move.</p>

<h2 id="cement-or-epoxy">Cement or epoxy?</h2>
<div class="tablo-kutu"><table>
<caption class="gizli">Cement grout compared with epoxy grout</caption>
<thead><tr><th scope="col">Property</th><th scope="col">Cement grout</th><th scope="col">Epoxy grout</th></tr></thead>
<tbody>
<tr><th scope="row">Application</th><td>Quick and easy</td><td>Harder; needs fast, experienced hands</td></tr>
<tr><th scope="row">Stains and water</th><td>Porous; can be protected with a sealer in wet areas</td><td>Resists stains and water</td></tr>
<tr><th scope="row">Typical use</th><td>General walls and floors</td><td>Splashbacks, showers, busy wet areas</td></tr>
<tr><th scope="row">Colour</th><td>Can darken over time</td><td>Holds its colour for a long time</td></tr>
</tbody></table></div>

<h2 id="floors">Light grout on floors</h2>
<p>White or very light grout on a floor soon shows footprints and dirt. Even with pale tiles, going one tone darker, light grey for example, makes the floor easier to look after.</p>

<h2 id="try-it">See it before you decide</h2>
<p>The preview on each product page lets you change the grout colour, the joint width and the layout, so you can see how different the same tile can look.</p>
""",
        "sss": [
            ("Should grout be lighter or darker than the tile?", "There is no fixed rule. If you want the surface to look like one piece, choose the tone closest to the tile. If you want to bring out the layout, choose a contrast. On floors, grout one tone darker than the tile is a practical choice because it shows less dirt."),
            ("Where should I use epoxy grout?", "Where stains and water are most likely: kitchen splashbacks, showers and busy wet floors. It is harder to apply than cement grout and calls for experience."),
            ("How wide should grout joints be?", "About 2 mm for rectified tiles and 3 mm or more for tiles that are not rectified. For the exact figure, follow the tile manufacturer."),
        ],
    },
    {
        "slug": "choosing-bathroom-tiles",
        "seo": "Choosing bathroom tiles: floor, walls and shower",
        "meta": "Bathroom tiles step by step: slip rating for the floor, glaze for the walls, falls and grout in the shower, waterproofing and small-bathroom tips.",
        "gorsel": ("mekan", "bathroom", "Bathroom with emerald green wall tiles laid vertically and a terrazzo-effect floor"),
        "kaynak": [("DGUV: FAQ on the EN 16165 slip resistance standard", "https://www.dguv.de/ifa/pruefung-zertifizierung/pruefung-von-bodenbelaegen/faq-zur-din-en-16165/index-2.jsp")],
        "baslik": "How to choose bathroom tiles: floor, walls and shower",
        "kisa_baslik": "Choosing bathroom tiles",
        "aciklama": "Slip resistance for the floor, glaze for the walls, and falls, waterproofing and grout for the shower: what to look at when you choose bathroom tiles, step by step.",
        "ozet": "For the bathroom floor, choose matt porcelain with a slip rating of R10 or above. For the walls, choose ceramic or porcelain. On a shower floor, small tiles or mosaic follow the falls more easily and their extra grout lines add grip. Whichever tile you pick, wet areas need waterproofing underneath it.",
        "doku": "emerald-glaze",
        "ilgili": ["emerald-glaze", "light-speckle", "deep-blue", "white-vein"],
        "govde": """
<h2 id="floor">The floor: slip resistance first</h2>
<p>When a bathroom floor gets wet, slip resistance matters more than anything else. Matt or lightly textured porcelain grips better when wet than a polished surface. Look for the slip rating (R9–R13) in the product details; for bathrooms at home, R10 or above is the usual choice.</p>

<h2 id="shower">The shower: falls and grout</h2>
<p>A shower floor slopes so that water runs to the drain. On a floor that falls from four sides, large tiles have to be cut to follow the slope, while small sizes such as 10×10 cm and mosaics follow it on their own. The extra grout lines of small tiles also add grip underfoot.</p>
<p>With a linear drain the floor can slope in one direction only, so large tiles work comfortably on the shower floor too.</p>

<h2 id="walls">The walls: the best place for colour and glaze</h2>
<p>Bathroom walls carry no foot traffic, which makes them the best place for glossy, colourful ceramic tiles. A gloss glaze absorbs no water, and soap residue wipes off easily. In a small bathroom, a dark tile in the shower and a light one by the basin create a sense of depth.</p>

<h2 id="waterproofing">Waterproofing and grout</h2>
<p>Tiles and grout alone are not waterproofing. In showers and on wet floors, apply a liquid waterproofing membrane under the tiles and reinforce the corners with sealing tape. For the grout, especially in the shower, consider epoxy, which resists stains and water.</p>

<h2 id="small-bathrooms">Tips for small bathrooms</h2>
<ul>
<li>The same tile or the same tone on the floor and walls makes the room feel like one space.</li>
<li>Large floor tiles mean fewer grout lines and a calmer look in a small room.</li>
<li>Long, narrow tiles laid vertically make the ceiling look higher.</li>
</ul>
""",
        "sss": [
            ("Can I use gloss tiles on a bathroom floor?", "Not on wet floors: gloss and polished surfaces can be slippery when wet. Gloss tiles on the walls with matt tiles on the floor is both safer and well balanced."),
            ("What tile size is best for a shower floor?", "On a shower floor that falls from four sides, tiles of 10×10 cm or smaller and mosaics follow the slope easily. With a linear drain, large tiles work too."),
            ("Do bathroom tiles need waterproofing underneath?", "Yes. In the shower and on wet floors, waterproofing goes under the tiles. Tiles and grout do not stop water on their own."),
        ],
    },
    {
        "slug": "tile-laying-patterns",
        "ilk": "2026-12-22",
        "seo": "Tile laying patterns: 8 layouts, sizes and wastage",
        "baslik": "Tile laying patterns",
        "kisa_baslik": "Tile laying patterns",
        "meta": "Straight, half offset, third offset, vertical, diagonal, herringbone, basketweave and tile rug: 8 tile patterns drawn, with sizes and wastage.",
        "aciklama": "Eight layouts, from straight to herringbone, compared with drawings: which sizes they suit, how much wastage they need and what they do to a room.",
        "ozet": "The layout with the least wastage and the simplest installation is the straight one, where the grout lines run through in both directions. In offset layouts, tiles with a long side of 38 cm or more should not be offset by more than a third of their length. Diagonal and herringbone layouts add movement to a room; raise the wastage to 15% for both.",
        "doku": "emerald-glaze",
        "ilgili": ["emerald-glaze", "cobalt-glaze", "compass", "travertine-sand"],
        "gorsel": ("yuzey", "emerald-glaze", "7.5×30 cm emerald green wall tiles laid vertically"),
        "kaynak": [("CTEF: Offsets and grout joints (ANSI A108.02)", "https://www.ceramictilefoundation.org/blog/offsets-grout-joints-customer-expectations")],
        "govde": """
<h2 id="patterns">Eight tile patterns</h2>
{desenler}

<h2 id="comparison">Which pattern, which size, how much wastage?</h2>
<div class="tablo-kutu"><table>
<caption class="gizli">Suitable sizes, wastage and effect of each tile pattern</caption>
<thead><tr><th scope="col">Pattern</th><th scope="col">Suitable sizes</th><th scope="col">Wastage</th><th scope="col">Effect on the room</th></tr></thead>
<tbody>
<tr><th scope="row">Straight</th><td>All sizes</td><td>10%, or 5% in a large, simple area</td><td>Calm, with a clear grid</td></tr>
<tr><th scope="row">Half offset</th><td>Tiles with a long side under 38 cm</td><td>10%</td><td>Classic brick rhythm</td></tr>
<tr><th scope="row">Third offset</th><td>30×60, 60×120 cm</td><td>10%</td><td>Long, flowing lines</td></tr>
<tr><th scope="row">Vertical</th><td>7.5×30, 10×30, 60×120 cm</td><td>10%</td><td>Makes the ceiling look higher</td></tr>
<tr><th scope="row">Diagonal (45°)</th><td>Square tiles</td><td>15%</td><td>Makes a narrow space look wider</td></tr>
<tr><th scope="row">Herringbone</th><td>Tiles whose length is a multiple of their width: 7.5×15, 7.5×30, 10×20 cm</td><td>15%</td><td>A lively surface with a direction</td></tr>
<tr><th scope="row">Basketweave</th><td>Tiles twice as long as they are wide</td><td>10%</td><td>A woven look for small areas</td></tr>
<tr><th scope="row">Tile rug</th><td>20×20 cm patterned tiles with a plain border</td><td>15%</td><td>Marks out an area, in a hallway or under a table</td></tr>
</tbody></table></div>

<h2 id="offset">Why only a third for large tiles?</h2>
<p>Long tiles can leave the kiln very slightly bowed, with the highest point in the middle. In a half offset, the middle of one tile meets the end of the next, and a small step called lippage appears between the two edges. Keeping the offset to a third reduces it.</p>
<p>The American installation standard ANSI A108.02 sets the same limit: tiles with an offset side of 38 cm (15 inches) or more should be offset by 33% at most. If the box or data sheet of your tile gives a different recommendation, follow that.</p>

<h2 id="where-to-start">Where do you start laying?</h2>
<ol>
<li>Mark the centre lines of the room in both directions and lay the tiles out dry, without adhesive.</li>
<li>If a strip narrower than half a tile is left at the edge, shift the starting point by half a tile. The cuts on both sides become equal and wider.</li>
<li>Put full tiles along the edge you see first from the door. Leave the cuts under cabinets or behind the door.</li>
<li>Leave a few millimetres for movement along walls and around columns. Skirting or silicone covers the gap.</li>
</ol>

<h2 id="by-room">Choosing by room</h2>
<ul>
<li><strong>Narrow corridor:</strong> Lay rectangular tiles across the corridor, or square tiles diagonally.</li>
<li><strong>Bathroom with a low ceiling:</strong> Lay long, narrow tiles vertically; the grout lines lead the eye up.</li>
<li><strong>Small kitchen:</strong> 10×10 cm tiles laid straight or 7.5×15 cm tiles in a half offset need few cuts on a splashback.</li>
<li><strong>Open-plan living room:</strong> Lay 60×120 cm tiles straight or with a third offset; fewer grout lines make the floor look whole.</li>
</ul>
<p>You can lay your tile in different patterns in the preview on its product page. To work out the quantity, enter the wastage for your pattern in the <a href="{kok}tile-calculator/">tile calculator</a>.</p>
""",
        "sss": [
            ("Should tiles be laid straight or offset?", "Both are correct. A straight layout looks calm but needs tiles that are very close in size. An offset layout hides small size differences. With large formats, limit the offset to a third of the tile length."),
            ("Which tile size suits a herringbone pattern?", "Tiles whose length is an exact multiple of their width, such as 7.5×15, 7.5×30 or 10×20 cm. The longer and narrower the tile, the stronger the herringbone effect."),
            ("Why does a diagonal layout produce more waste?", "Every tile along the wall is cut at 45°, and the leftover triangle rarely fits anywhere else. That is why you allow 15% instead of 10%."),
        ],
    },
    {
        "slug": "tile-sizes",
        "ilk": "2026-12-22",
        "seo": "Tile sizes: how many tiles are in 1 m²?",
        "baslik": "Tile sizes: how many tiles are in 1 m²?",
        "kisa_baslik": "Tile sizes and tiles per m²",
        "meta": "How many 60x120, 60x60, 30x60, 20x20 or 10x10 cm tiles make 1 m²? A table for every common size, the formula, and how to read the label on a box.",
        "aciklama": "A table of how many tiles make one square metre for every common size. You will also find the formula for other sizes and a guide to reading the label on a box.",
        "ozet": "To find how many tiles make 1 m², divide 10,000 by the width × length of the tile in centimetres. That gives 1.39 tiles at 60×120 cm, 2.78 at 60×60, 5.56 at 30×60, 25 at 20×20 and 100 at 10×10. Grout lowers the number only slightly and is left out of the sum.",
        "doku": "concrete",
        "ilgili": ["white-vein", "concrete-grey", "light-speckle", "cobalt-glaze"],
        "gorsel": ("yuzey", "concrete-grey", "Floor covered with 80×80 cm concrete-effect porcelain tiles"),
        "kaynak": [("ISO 13006: Ceramic tiles, definitions and classification", "https://www.iso.org/standard/63406.html")],
        "govde": """
<h2 id="tiles-per-m2">Tiles per m² by size</h2>
{tablo:ebat}
<p class="soluk">The last column is for 10 m² including 10% wastage, rounded up. Tiles are sold by the box, so round your order up to full boxes.</p>

<h2 id="formula">The formula for any other size</h2>
<p><strong>Tiles per m² = 10,000 ÷ (width × length)</strong>, measured in centimetres.</p>
<p>Example: a 25×40 cm tile covers 1,000 cm². 10,000 ÷ 1,000 = 10 tiles.</p>
<p>If you want to include the grout, add the joint width to both sides. With 10×10 cm tiles, a 3 mm joint brings the number down from 100 to 94. The wastage covers that difference, so place your order using the figure without grout.</p>

<h2 id="nominal-size">Why the size on the label is not exact</h2>
<p>The 60×60 cm in a catalogue is the nominal size, the name of the format. The size as made can be a few millimetres smaller, and the grout joint makes up the difference. After firing, tiles are sorted by their actual size and given a calibre number. Rectified tiles, whose edges are ground to match, differ far less, so the joint can be narrower.</p>

<h2 id="box-label">How to read the label on a box</h2>
<ul>
<li><strong>Size:</strong> The nominal size, sometimes with the actual size.</li>
<li><strong>Pieces and m²:</strong> The area one box covers. Use this number to count boxes.</li>
<li><strong>Shade:</strong> The colour batch. It should be the same on every box.</li>
<li><strong>Calibre:</strong> The size group. Mixing calibres on one surface makes the joints uneven.</li>
<li><strong>Grade:</strong> First quality or lower.</li>
<li><strong>Symbols:</strong> Wall or floor use, frost resistance and slip rating.</li>
</ul>

<h2 id="which-size">Which size goes where?</h2>
<ul>
<li><strong>Small (15 cm and under):</strong> Splashbacks, niches and sloped shower floors. Many grout lines, strong rhythm.</li>
<li><strong>Medium (20–45 cm):</strong> Kitchen and bathroom floors, patterned tiles, terrazzo.</li>
<li><strong>Large (60×60 cm and over):</strong> Living rooms, corridors, wide walls. Few grout lines; needs a flat base and an experienced tiler.</li>
<li><strong>Slabs (120×240 cm and over):</strong> Shower walls, worktops and tabletops. Carrying and cutting them takes a specialist team.</li>
</ul>
""",
        "sss": [
            ("How many 60x120 cm tiles are in 1 m²?", "1.39 tiles. One tile covers 0.72 m² and two cover 1.44 m². For 10 m² with 10% wastage you need 16 tiles, which is 8 boxes of two."),
            ("How many 60x60 cm tiles are in 1 m²?", "2.78 tiles. One tile covers 0.36 m². For 10 m² with 10% wastage you need 31 tiles."),
            ("How many 30x60 cm tiles are in 1 m²?", "5.56 tiles. One tile covers 0.18 m². For 10 m² with 10% wastage you need 62 tiles."),
            ("Can I use large tiles in a small room?", "Yes. Large tiles mean fewer grout lines and make a small room look calm. Lay them out dry first so that you are not left with narrow strips at the edges."),
        ],
    },
    {
        "slug": "kitchen-splashback-tiles",
        "ilk": "2026-12-22",
        "seo": "Kitchen splashback tiles: size, colour and grout",
        "baslik": "How to choose kitchen splashback tiles",
        "kisa_baslik": "Kitchen splashback tiles",
        "meta": "Kitchen splashback (backsplash) tiles: which size fits the gap exactly, what works behind a hob, grout colour and how many boxes to buy, with tables.",
        "aciklama": "Which size fits the gap between worktop and wall units exactly, which grout works behind a hob and how do you choose a colour? A guide with a table of sizes.",
        "ozet": "For a splashback, choose gloss ceramic wall tiles or porcelain. The surface of both resists grease and water and wipes clean. In most kitchens the gap between worktop and wall units is 50–60 cm, which takes five or six rows of 10×10 cm tiles. A stain-resistant epoxy grout, or one close to the tile colour, makes it easier to look after.",
        "doku": "cobalt-glaze",
        "ilgili": ["cobalt-glaze", "chalk-glaze", "emerald-glaze", "deep-blue"],
        "gorsel": ("mekan", "kitchen", "Kitchen with an oak shelf and a splashback of cobalt blue 10×10 cm tiles"),
        "kaynak": [],
        "govde": """
<h2 id="measure">Measure the gap first, then choose the size</h2>
<p>Measure the height from the worktop to the underside of the wall units at three points and use the smallest figure. The closer that height is to a whole number of rows, the fewer cuts you need.</p>
{tablo:tezgah}
<p>The figures in bold are close to a whole number, so these layouts finish without a narrow strip at the top or bottom. If a cut is unavoidable, put it under the wall units: the eye rests on the worktop line.</p>

<h2 id="material">Ceramic, porcelain or mosaic?</h2>
<ul>
<li><strong>Gloss ceramic wall tiles:</strong> The widest choice of colour and light. They cut easily, which speeds up the work around sockets.</li>
<li><strong>Large porcelain tiles:</strong> Laid horizontally, a 60×120 cm tile covers the full height in one piece, with almost no grout.</li>
<li><strong>Mosaic:</strong> Follows curved corners and niches. There is a lot of grout, so its colour matters more.</li>
</ul>

<h2 id="behind-the-hob">Behind the hob</h2>
<p>Ceramic and porcelain are fired at high temperatures, so heat from a hob does not affect them. Grout is the weak link: cement grout withstands heat but absorbs grease, while epoxy resists stains but every product has a temperature limit. If you plan to use epoxy right behind the hob, check the limit on its data sheet.</p>

<h2 id="grout">Grout colour and width</h2>
<p>For small glazed tiles, a joint of 2–3 mm is enough. Light grout brings out the grid of dark glazes such as cobalt and emerald, and keeps an off-white wall calm. Where grease splashes, pure white cement grout soon turns yellow; choose light grey or epoxy instead. For more detail, see the <a href="{kok}guides/how-to-choose-grout-colour/">grout colour guide</a>.</p>

<h2 id="details">Three details to plan</h2>
<ul>
<li>Plan the layout so that sockets fall in the centre of a tile or where joints cross.</li>
<li>Seal the line between worktop and wall with silicone in the grout colour, not with grout. The two move differently and rigid grout will crack.</li>
<li>For edges that stay exposed, set aside glazed edge tiles or a slim metal trim.</li>
</ul>

<h2 id="how-many-boxes">How many boxes do you need?</h2>
<p>A splashback 3 m long and 60 cm high is 1.80 m². With 10% wastage that becomes 1.98 m². For 10×10 cm tiles in boxes of 0.50 m² you need <strong>4 boxes</strong>. For an L or U-shaped worktop, enter each wall as a separate line in the <a href="{kok}tile-calculator/">tile calculator</a>.</p>
""",
        "sss": [
            ("How high should a kitchen splashback be?", "In most kitchens the gap between worktop and wall units is 50–60 cm, and the tiles cover all of it. Without wall units you can tile up to a shelf or all the way to the ceiling."),
            ("Can I use porcelain tiles for a splashback?", "Yes. Porcelain resists stains, and large formats need very little grout. It is harder to cut than ceramic, so socket openings call for diamond tools."),
            ("Can I tile over old tiles?", "Yes, if the old tiles are firmly fixed and the surface is flat, clean and free of grease. You need a suitable primer and an improved (class C2) adhesive. The extra thickness affects sockets and the worktop joint, so measure first."),
        ],
    },
]

# ——— Karo sözlüğü ———
SOZLUK = {
    "slug": "tile-glossary",
    "ilk": "2026-12-22",
    "seo": "Tile glossary: grout, rectified, PEI and more",
    "baslik": "Tile glossary",
    "kisa_baslik": "Tile glossary",
    "meta": "What do rectified, calibre, bisque, PEI, R10 and C2TE S1 mean? The terms you meet when you choose, order and lay tiles, explained in plain words.",
    "aciklama": "Short, plain explanations of the terms you meet in catalogues, on box labels and when talking to a tiler.",
    # (kimlik, terim, tanım, [(bağlantı metni, yol)])
    "terimler": [
        ("back-buttering", "Back-buttering", "Spreading adhesive on the back of the tile as well as on the base. It prevents hollow spots under large formats.", []),
        ("bisque", "Bisque", "The fired body of a tile beneath the glaze. It is the part you see when a tile is cut or an edge chips.", []),
        ("c2te", "C2TE S1", "A class of cement-based tile adhesive (EN 12004). C means cement-based, 2 improved adhesion, T reduced slip, E extended open time and S1 a deformable mortar.", []),
        ("calibre", "Calibre", "The group a tile is sorted into by its actual size after firing. Use a single calibre on one surface.", [("Reading a box label", "guides/tile-sizes/#box-label")]),
        ("cement-tile", "Cement tile", "A traditional patterned floor tile, also called encaustic cement tile, made by pressing coloured cement without firing. Patterned ceramic and porcelain tiles give the same look today.", [("Patterned tiles", "materials/patterned-tiles/")]),
        ("epoxy-grout", "Epoxy grout", "A two-part, resin-based grout. It resists water and stains, and applying it takes fast, experienced hands.", [("Cement or epoxy?", "guides/how-to-choose-grout-colour/#cement-or-epoxy")]),
        ("faience", "Faience", "Glazed decorative ceramics with an opaque white or coloured glaze. The name comes from the Italian town of Faenza.", [("Ceramic wall tiles", "materials/ceramic-wall-tiles/")]),
        ("frost-resistance", "Frost resistance", "The ability of a tile to go through freezing and thawing without cracking. It must be declared for balconies, terraces and facades.", []),
        ("glaze", "Glaze", "The thin layer that melts and turns to glass on the surface of a ceramic tile. It gives colour and gloss and makes the surface watertight.", []),
        ("grout", "Grout", "The mortar that fills the joints between tiles. It is cement-based (CG) or reactive resin, such as epoxy (RG), as classified in EN 13888.", [("Grout calculator", "grout-calculator/"), ("Grout colour guide", "guides/how-to-choose-grout-colour/")]),
        ("herringbone", "Herringbone", "A zigzag layout in which rectangular tiles meet at right angles, the end of one against the side of the next.", [("Tile laying patterns", "guides/tile-laying-patterns/")]),
        ("iznik-tile", "Iznik tile", "Hand-painted tiles made in the Turkish town of Iznik, best known from the 16th century. The design is painted under a clear glaze.", []),
        ("joint", "Joint", "The gap left between neighbouring tiles. Grout fills it.", [("Joint width", "guides/how-to-choose-grout-colour/#width")]),
        ("lappato", "Lappato", "A semi-gloss, partly polished porcelain finish that sits between matt and polished.", []),
        ("lippage", "Lippage", "A difference in height between the edges of two neighbouring tiles. It appears more easily with large formats and half-offset layouts.", [("Offset limits", "guides/tile-laying-patterns/#offset")]),
        ("mosaic", "Mosaic", "A covering made of small pieces, usually 1–5 cm across, joined on a mesh.", [("Mosaic tiles", "materials/mosaic-tiles/")]),
        ("movement-joint", "Movement joint", "A flexible gap left along walls and across wide surfaces to absorb the movement of the building. It is closed with silicone or a profile.", []),
        ("nominal-size", "Nominal size", "The rounded size a tile is named after. The size as made can be a few millimetres smaller.", [("Tile sizes", "guides/tile-sizes/")]),
        ("offset", "Offset layout", "A layout in which each row is shifted by a half or a third of a tile from the row before. A half offset is also called brick bond.", [("Tile laying patterns", "guides/tile-laying-patterns/")]),
        ("pei", "PEI rating", "How well a glazed tile resists surface wear, from 0 to 5 (EN ISO 10545-7). For floors at home, PEI 3 or above is the usual choice.", [("PEI ratings", "guides/ceramic-or-porcelain/#pei")]),
        ("polished", "Polished finish", "A porcelain surface polished by machine until it reflects like a mirror. It can be slippery when wet, so it belongs on walls and dry floors.", [("Night Vein", "tiles/night-vein/")]),
        ("porcelain", "Porcelain tile", "A dense tile that absorbs 0.5% water or less. It suits floors, wet areas and outdoor use.", [("Ceramic or porcelain?", "guides/ceramic-or-porcelain/")]),
        ("primer", "Primer", "A liquid coat applied before tiling that evens out how much the base absorbs and improves adhesion.", []),
        ("rectified", "Rectified", "Describes a tile whose edges are ground to an exact size after firing. It allows a narrow joint of about 2 mm.", []),
        ("sealer", "Sealer", "A protective liquid absorbed by a porous surface, also called an impregnator. Terracotta and natural stone need it; glazed ceramic and porcelain do not.", [("Terracotta tiles", "materials/terracotta-tiles/")]),
        ("shade", "Shade", "The colour group of a production batch, printed as a number on the box. Use a single shade on one surface.", []),
        ("sheet", "Sheet", "A piece of mesh holding mosaic tiles together. The most common size is 30×30 cm.", [("Mosaic tiles", "materials/mosaic-tiles/")]),
        ("skirting", "Skirting", "A low strip that covers the line where floor meets wall, along with the movement gap.", []),
        ("slip-rating", "Slip rating", "A class that shows how well a floor grips. It rises from R9 to R13 for shoes, and from A to C for bare feet.", [("Slip resistance in wet areas", "guides/ceramic-or-porcelain/#slip-resistance")]),
        ("splashback", "Splashback", "The tiled strip of wall between a worktop and the units above it. Known as a backsplash in American English.", [("Kitchen splashback tiles", "guides/kitchen-splashback-tiles/")]),
        ("terracotta", "Terracotta", "Unglazed fired clay, warm red-brown in tone and porous.", [("Terracotta tiles", "materials/terracotta-tiles/")]),
        ("terrazzo", "Terrazzo", "A floor of stone and marble chips set in cement or resin, then ground smooth.", [("Terrazzo-effect porcelain", "materials/terrazzo-effect-porcelain/")]),
        ("underglaze", "Underglaze", "A technique in which the design is painted on the fired or dried body and covered with a clear glaze.", []),
        ("wastage", "Wastage", "The extra tiles you add for cuts, breakages and corners: 10% for a straight layout, 15% for diagonal and patterned ones.", [("Tile calculator", "tile-calculator/")]),
        ("water-absorption", "Water absorption", "The water a tile can take in, as a share of its weight. It is the basis of tile classification: 0.5% or less for porcelain, usually above 10% for wall tiles.", [("Water absorption groups", "guides/ceramic-or-porcelain/#water-absorption")]),
        ("waterproofing", "Waterproofing", "A watertight layer applied under the tiles in wet areas. Tiles and grout alone do not count as waterproofing.", [("Bathroom guide", "guides/choosing-bathroom-tiles/#waterproofing")]),
        ("zellige", "Zellige", "Small, hand-cut glazed tiles from the Moroccan tradition. Differences in tone and surface are part of their character.", []),
    ],
    "sss": [
        ("What is the difference between a joint and grout?", "The joint is the gap left between two tiles. Grout is the material that fills it."),
        ("What does rectified mean on a tile?", "The edges have been ground to an exact size after firing. Because the tiles are very close in size, they can be laid with a narrow joint of about 2 mm."),
    ],
}

# ——— Karo hesaplama sayfası ———
HESAP = {
    "seo": "Tile calculator: how many boxes do I need?",
    "baslik": "Tile calculator",
    "aciklama": "Enter your wall and floor sizes, take off doors and windows, and add wastage. The tile calculator shows how many boxes of tiles to buy.",
    "ozet": "Work out the area as width × height and take off openings such as doors and windows. Add 10% wastage for a straight layout, or 15% for diagonal, herringbone and patterned layouts. Then divide by the m² in one box and round up.",
    "govde": """
<h2 id="formula">Formula and example</h2>
<p><strong>Boxes = (total area − openings) × (1 + wastage) ÷ m² per box</strong>, rounded up.</p>
<p>Example: a wall of 3 m × 2.4 m is 7.20 m². Take off a door of 0.9 m × 2.1 m (1.89 m²) and 5.31 m² is left. With 10% wastage that becomes 5.84 m². For a tile in boxes of 0.50 m², 5.84\u00a0÷\u00a00.50\u00a0= 11.68, so you need <strong>12 boxes</strong>.</p>

<h2 id="bathroom-example">Example: a 2 × 2.4 m bathroom</h2>
<p>With a ceiling height of 2.40 m, the four walls of this bathroom come to 21.12 m². Take off a door of 0.9 × 2.1 m and 19.23 m² is left. The floor is 4.80 m².</p>
<div class="tablo-kutu"><table>
<caption class="gizli">Boxes needed for the example bathroom</caption>
<thead><tr><th scope="col">Surface</th><th scope="col">Net area</th><th scope="col">With 10% wastage</th><th scope="col">Tile</th><th scope="col">Boxes</th></tr></thead>
<tbody>
<tr><th scope="row">Walls</th><td>19.23 m²</td><td>21.15 m²</td><td>10×10 cm, 0.50 m² per box</td><td><strong>43</strong></td></tr>
<tr><th scope="row">Floor</th><td>4.80 m²</td><td>5.28 m²</td><td>40×40 cm, 1.28 m² per box</td><td><strong>5</strong></td></tr>
</tbody></table></div>

<h2 id="boxes-by-area">Ready-made table: boxes by area</h2>
{tablo:kutu}
<p class="soluk">The figures include 10% wastage and are rounded up.</p>

<h2 id="wastage">How much wastage should you allow?</h2>
<div class="tablo-kutu"><table>
<caption class="gizli">Suggested wastage by layout</caption>
<thead><tr><th scope="col">Layout</th><th scope="col">Suggested wastage</th></tr></thead>
<tbody>
<tr><th scope="row">Straight layout in a large, simple area</th><td>5–10%</td></tr>
<tr><th scope="row">Straight or offset layout</th><td>10%</td></tr>
<tr><th scope="row">Diagonal (45°) or herringbone</th><td>15%</td></tr>
<tr><th scope="row">Patterned tiles (pattern lined up)</th><td>15%</td></tr>
<tr><th scope="row">Small areas with many corners</th><td>15% or more</td></tr>
</tbody></table></div>

<h2 id="same-batch">Buy everything from one batch</h2>
<p>Shade and calibre (size) can vary slightly between production batches. Buy everything you need at once and from the same batch, and check that the batch and shade on the boxes match. We also suggest keeping one spare box in case a tile breaks later.</p>
""",
    "sss": [
        ("How do I calculate the area to tile?", "Multiply the width of the surface by its height and take off doors and windows. A wall 3 m wide and 2.4 m high is 7.20 m²; take off a door of 0.9 × 2.1 m and 5.31 m² is left."),
        ("Why add wastage?", "For cuts, breakages and leftovers at corners. Without it you may run out before the job is done, and tiles bought later may come from a different batch."),
        ("Why is the number of boxes rounded up?", "Tiles are sold by the box, so any fraction is rounded up to the next full box."),
        ("Will tiles I buy later match in colour?", "They may not. Shade and calibre can vary between production batches. That is why we suggest buying everything from one batch and keeping a spare box for repairs."),
    ],
}

# ——— Derz dolgusu hesaplama ———
DERZ_HESAP = {
    "slug": "grout-calculator",
    "ilk": "2026-12-22",
    "seo": "Grout calculator: how many kilos do I need?",
    "baslik": "Grout calculator",
    "aciklama": "Enter the tile size, its thickness and the joint width to see how many kilos of grout to buy, with an allowance for waste included.",
    "ozet": "The volume of the joints decides how much grout you need. 10×10 cm tiles, 8 mm thick, with a 3 mm joint take about 0.77 kg of cement grout per m². 60×120 cm tiles, 9 mm thick, with a 2 mm joint take about 0.07 kg. Add 10% to the result.",
    "govde": """
<h2 id="formula">The formula</h2>
<p><strong>kg/m² = (A + B) ÷ (A × B) × thickness × joint width × 1.6</strong></p>
<p>A and B are the width and length of the tile, and every measurement is in millimetres. 1.6 is the approximate density of cement grout (kg/L); epoxy grout is similar. The exact consumption is on the product data sheet.</p>
<p>Example: 100 × 100 mm tiles, 8 mm thick, 3 mm joints. (100 + 100) ÷ (100 × 100) × 8 × 3 × 1.6 = 0.77 kg/m². For 10 m² that is 7.7 kg, or about 8.5 kg with 10% extra.</p>

<h2 id="consumption">Grout consumption for common sizes</h2>
{tablo:derz}
<p class="soluk">Approximate figures, without any extra.</p>

<h2 id="what-changes-it">What changes the result?</h2>
<ul>
<li><strong>The smaller the tile,</strong> the longer the joints. Mosaic takes many times more grout than large tiles over the same area.</li>
<li><strong>Double the joint width</strong> and the amount doubles too.</li>
<li><strong>Adhesive squeezed into the joints</strong> leaves less room and spoils the colour. Clean it out before it sets.</li>
</ul>

<h2 id="buying">When you buy</h2>
<p>Take all the bags in the same colour and from the same batch. Cement grout cannot be kept once mixed with water, so prepare only what you can spread in one go. Keep a small sealed bag for repairs.</p>
""",
    "sss": [
        ("How much grout do I need for 10 m² of tiles?", "It depends on the size. With 3 mm joints and 10% extra, 10×10 cm tiles take about 8.5 kg and 20×20 cm tiles 4.3 kg. For 60×60 cm tiles with 2 mm joints, about 1.1 kg is enough."),
        ("Why does tile thickness change the amount of grout?", "Grout fills the space between the sides of the tiles. The thicker the tile, the deeper that space and the more grout it takes."),
    ],
}

# ——— Mekânlar: ürünlerin birlikte kullanıldığı üç boyutlu sahneler (tamamlanmış proje değildir) ———
MEKANLAR = [
    {
        "slug": "kitchen",
        "isaret": {"cobalt-glaze": (52, 36), "white-vein": (63, 96)},  # görseldeki yeri: soldan %, üstten %
        "baslik": "Cobalt splashback, white marble-effect floor",
        "mekan": "Kitchen",
        "alt": "Kitchen with oak drawers, a splashback of Cobalt Glaze tiles and a White Vein porcelain floor",
        "metin": "The glossy rhythm of Cobalt Glaze on the splashback, the calm veins of White Vein on the floor. Light grout draws the grid of the small tiles, while the oak shelf and brass handles warm up the blue.",
        "derz": "Light grout with 2–3 mm joints on the wall, 2 mm in the tile colour on the floor.",
        "ipucu": "Keep the cobalt between the worktop and the wall units. It draws the eye to the worktop without making the kitchen feel smaller.",
        "urunler": ["cobalt-glaze", "white-vein"],
        "odada": ("cobalt-glaze", "white-vein"),  # canlı odaya yüklenen eş: duvar, zemin
    },
    {
        "slug": "bathroom",
        "isaret": {"emerald-glaze": (76, 33), "light-speckle": (80, 86)},  # görseldeki yeri: soldan %, üstten %
        "baslik": "Vertical emerald, terrazzo-effect floor",
        "mekan": "Bathroom",
        "alt": "Bathroom with Emerald Glaze laid vertically on the shower wall and a Light Speckle terrazzo-effect floor",
        "metin": "Laid vertically on the shower wall, Emerald Glaze makes the ceiling look higher. On the floor, the chips of Light Speckle balance the dark green, and the same terrazzo continues onto the bench and the basin top.",
        "derz": "Light grey, 2–3 mm on both wall and floor; epoxy inside the shower.",
        "ipucu": "Leave the basin wall painted. It lightens the dark glaze and lets the mirror stand out.",
        "urunler": ["emerald-glaze", "light-speckle"],
        "odada": ("emerald-glaze", "light-speckle"),
    },
    {
        "slug": "hallway",
        "isaret": {"compass": (50, 88), "terra": (25, 90)},  # görseldeki yeri: soldan %, üstten %
        "baslik": "Compass rug, terracotta border",
        "mekan": "Hallway",
        "alt": "Hallway with Compass patterned tiles in the centre and a border of Terra terracotta tiles",
        "metin": "Like a rug as soon as you step in: Compass in the centre, framed by the warmth of Terra. Both tiles are 20×20 cm, so the grout lines meet.",
        "derz": "2 mm in the background colour for Compass; warm beige for the border.",
        "ipucu": "Line the rug up with the centre of the door and leave at least one full row of plain tiles at the edge.",
        "urunler": ["compass", "terra"],
    },
    {
        "slug": "living-room",
        "isaret": {"travertine-sand": (44, 24), "anthracite": (82, 93)},  # görseldeki yeri: soldan %, üstten %
        "baslik": "Travertine-effect wall, anthracite floor",
        "mekan": "Living room",
        "alt": "Living room with a Travertine Sand wall and an Anthracite porcelain floor",
        "metin": "The horizontal layers of Travertine Sand on the wall, the dark, calm surface of Anthracite on the floor. Large formats keep grout lines few, and low furniture leaves the wall in one piece.",
        "derz": "2 mm in the tile colour on both surfaces.",
        "ipucu": "Keep the lines of the travertine horizontal, and dry-lay neighbouring tiles to check how they flow.",
        "urunler": ["travertine-sand", "anthracite"],
        "odada": ("travertine-sand", "anthracite"),
    },
]

# ——— Ürün sayfalarına özgü metinler ———
# ad: arama başlığında ve H1'in ikinci satırında geçen tür adı · esler: (ürün, neden) · sss: ürüne özel soru
URUN_EK = {
    "cobalt-glaze": {
        "ad": "blue ceramic wall tile",
        "esler": [("white-vein", "White marble veining on the floor calms the rhythm of the cobalt."), ("chalk-glaze", "Off-white from the same series, for bands or a chequerboard."), ("terra", "Its red-brown tone warms up the blue for a Mediterranean kitchen.")],
        "sss": [("Is the tone variation in Cobalt Glaze a defect?", "No. The glaze settles at a slightly different thickness on each tile, so the tone shifts a little. Open a few boxes and mix the tiles as you lay them, and the variation spreads evenly across the wall.")],
    },
    "emerald-glaze": {
        "ad": "green ceramic wall tile",
        "esler": [("light-speckle", "A pale terrazzo-effect floor balances the dark green."), ("travertine-sand", "Sand tones look natural and warm next to green."), ("chalk-glaze", "Off-white from the same series, for a half-tiled wall.")],
        "sss": [("Should Emerald Glaze be laid vertically or horizontally?", "Laid vertically, it makes the ceiling look higher and works well in a shower. Laid horizontally with an offset, it gives the classic metro-tile look. You can try both in the preview.")],
    },
    "chalk-glaze": {
        "ad": "off-white ceramic wall tile",
        "esler": [("compass", "The wall stays calm and the patterned floor stands out."), ("cobalt-glaze", "Cobalt from the same series, for bands or a chequerboard."), ("light-speckle", "Terrazzo chips bring colour to a white wall.")],
        "sss": [("Is Chalk Glaze pure white?", "No, it is a warm off-white close to limewash. Next to pure white taps and basins it looks slightly creamy, so check a sample in the light of your room.")],
    },
    "white-vein": {
        "ad": "marble-effect porcelain tile",
        "esler": [("cobalt-glaze", "A blue splashback balanced by the veins of the floor."), ("anthracite", "Light and dark in the same size, to separate hallway and living room."), ("emerald-glaze", "Green walls and a marble-effect floor in the bathroom.")],
        "sss": [("Do the veins of White Vein continue from tile to tile?", "The printed design changes from tile to tile and does not continue exactly. Dry-lay the tiles and match the direction of the veins before you start, and the transitions look natural.")],
    },
    "night-vein": {
        "ad": "black marble-effect tile",
        "esler": [("chalk-glaze", "An off-white wall softens the black floor."), ("white-vein", "Light marble on the wall, dark on the floor."), ("travertine-sand", "A sand-toned wall makes a warm contrast with a black floor.")],
        "sss": [("Can Night Vein go on a bathroom floor?", "We advise against it. A polished surface can be slippery when wet. Use Night Vein on dry floors such as living rooms and hallways, and choose a matt porcelain for the bathroom floor.")],
    },
    "light-speckle": {
        "ad": "terrazzo-effect porcelain tile",
        "esler": [("emerald-glaze", "A pale floor beneath a dark green bathroom wall."), ("deep-blue", "The blue of the mosaic wall returns in the chips."), ("concrete-grey", "Speckled and plain grey mark out areas in one space.")],
        "sss": [("Which grout colour goes with Light Speckle?", "A light grey close to the background hides the edges of the tiles and makes the chips read as one surface. White grout soon gets dirty on a floor.")],
    },
    "concrete-grey": {
        "ad": "concrete-effect porcelain tile",
        "esler": [("cobalt-glaze", "A grey floor lets a glossy blue wall stand out."), ("travertine-sand", "Cool grey and warm sand balance each other."), ("deep-blue", "A blue mosaic niche above a grey floor.")],
        "sss": [("Do 80×80 cm tiles work in a small room?", "Yes. Large tiles mean fewer grout lines and a calmer room. If strips narrower than half a tile are left at the edges, shift your starting line.")],
    },
    "anthracite": {
        "ad": "dark grey porcelain tile",
        "esler": [("travertine-sand", "A dark floor with a light travertine-effect wall."), ("white-vein", "Two areas, light and dark, in the same size."), ("chalk-glaze", "An off-white glazed wall brightens the dark floor.")],
        "sss": [("Does an anthracite floor show dust?", "Pale dust and water marks are easier to see on a dark floor than on a light one. The matt, fine-grained surface shows them less than plain gloss black does.")],
    },
    "travertine-sand": {
        "ad": "travertine-effect porcelain tile",
        "esler": [("anthracite", "A light wall and a dark floor."), ("emerald-glaze", "A sand-toned floor looks natural next to a green wall."), ("night-vein", "A strong contrast with a black marble-effect floor.")],
        "sss": [("Does Travertine Sand need sealing?", "No. The porcelain body is so dense that it absorbs almost no water, so it needs none of the filling and sealing that natural travertine does.")],
    },
    "compass": {
        "ad": "patterned ceramic tile",
        "esler": [("terra", "A border in the same 20×20 cm size, so the grout lines meet."), ("chalk-glaze", "An off-white wall lets the pattern stand out."), ("anthracite", "Surrounds the patterned area with a dark, plain floor.")],
        "sss": [("How does the Compass pattern come together?", "Each tile has a quarter circle in every corner. When the corners of four tiles meet, they form a full circle. Lay the tiles straight and watch their direction; an offset layout breaks the pattern.")],
    },
    "deep-blue": {
        "ad": "blue ceramic mosaic",
        "esler": [("light-speckle", "The blue chips in the terrazzo-effect floor pick up the mosaic."), ("chalk-glaze", "A calm, off-white wall around a mosaic niche."), ("concrete-grey", "A grey floor brings out the blues.")],
        "sss": [("Can Deep Blue go on a shower floor?", "We recommend this product for walls. Its glossy surface can be slippery when wet; for a shower floor, choose a matt mosaic with a declared slip rating.")],
    },
    "terra": {
        "ad": "terracotta floor tile",
        "esler": [("compass", "A warm border around patterned tiles."), ("chalk-glaze", "A chalk-toned wall for a Mediterranean kitchen."), ("cobalt-glaze", "A terracotta floor with a cobalt splashback.")],
        "sss": [("What happens after Terra is laid?", "Seal it once the surface is completely dry; most products call for a second coat after grouting. How often to reseal depends on use, so follow the data sheet of the sealer.")],
    },
}

# ——— Odada deneyin ———
# Her ürünün örnek odadaki eşi: (duvar, zemin). Canlı oda bu eşle açılır, gorsel/odada.js görselleri bu eşlerle çeker.
ODADA = {
    "cobalt-glaze": ("cobalt-glaze", "white-vein"),
    "emerald-glaze": ("emerald-glaze", "light-speckle"),
    "chalk-glaze": ("chalk-glaze", "light-speckle"),
    "white-vein": ("white-vein", "anthracite"),
    "night-vein": ("travertine-sand", "night-vein"),
    "light-speckle": ("deep-blue", "light-speckle"),
    "concrete-grey": ("cobalt-glaze", "concrete-grey"),
    "anthracite": ("chalk-glaze", "anthracite"),
    "travertine-sand": ("travertine-sand", "travertine-sand"),
    "compass": ("chalk-glaze", "compass"),
    "deep-blue": ("deep-blue", "concrete-grey"),
    "terra": ("chalk-glaze", "terra"),
}
ODA_ILK = "emerald-glaze"  # oda bu ürünün eşiyle açılır
ODA_GOSTERI = "cobalt-glaze"  # anasayfada oda ekrana gelince bir kez bu eş döşenir

ODADA_DENE = {
    "baslik": "Tile visualiser: try tiles in a bathroom",
    "h1": "Try tiles in a room",
    "aciklama": "Try wall and floor tiles in a live bathroom. Change the grout colour and the layout, and see the room in daylight and in the evening. Free, no sign-up.",
    "giris": "Tap the wall or the floor and pick a tile. Tiles are laid at their real size, and the light moves from day to evening.",
    "bakis": [
        ("Turn the light to evening", "By day a gloss glaze reflects the window, in the evening the lamps. Dark colours grow a few tones deeper under lamplight; matt surfaces change less."),
        ("Change the grout", "Light grout draws the grid, and a tone close to the tile pulls the surface together. The same tile with two grouts looks like two different walls."),
        ("Zoom in", "A surface that looks plain from a distance shows its tone, veins and joints up close. Look from both distances before you decide."),
        ("Finish with a sample", "A screen cannot show the final colour. Once you have narrowed your choice, hold a sample against your own wall and look at it by day and in the evening."),
    ],
    "sss": [
        ("Are the tiles shown at their real size?", "Yes. The back wall of the room is 4.20 m wide and 2.75 m high. The tile you choose is laid on it and on the floor at its own size, joints included; about 41 tiles of 10×10 cm fit in one row."),
        ("Can I use a photo of my own bathroom?", "No, the tool works with a sample bathroom. For your own wall, take measurements; the tile calculator takes off the door and window and works out how many boxes you need."),
        ("Is the colour on screen the real colour of the tile?", "It is close but not identical. Colour changes with your screen settings, the gloss of the tile and the light in the room. Ask for a sample before you order."),
        ("How do I save or share my choice?", "Your choice is written into the address of the page. Press \"Copy link\" to take the address with you; anyone who opens it sees the same room. \"Save image\" stores the room as a picture just as it looks now."),
        ("Is the tool free, and do I need an account?", "It is free and you do not need an account. The room is drawn in your browser, and your choices are never sent to a server."),
    ],
}

# ——— Genel SSS ———
GENEL_SSS = [
    ("Products and choosing", [
        ("What is the difference between ceramic and porcelain tiles?", "Water absorption. Porcelain absorbs 0.5% or less, and its dense body suits floors, wet areas and outdoor use. Ceramic wall tiles are more porous and lighter, and are used on interior walls, where they carry bright glazes well."),
        ("Can I use the same tile on the wall and the floor?", "A porcelain floor tile can go on a wall, as long as the wall and the adhesive can carry its weight. It does not work the other way round: ceramic wall tiles are not made for foot traffic. Each product page says where the tile can be used."),
        ("Which tiles should I use on a bathroom floor?", "Matt porcelain with a slip rating of R10 or above. Gloss and polished surfaces can be slippery when wet."),
        ("How can I decide without seeing the tiles in person?", "The preview on each product page lets you try the grout colour, the joint width and the layout. The Try in a room page lays the tile in a bathroom at its real size, in daylight and in the evening. Before you make a final decision, ask for a sample and see the colour in your own light."),
        ("Are the pictures on this site photographs?", "No. Product and room pictures are 3D visualisations, with the tiles laid at their real size. Screens can change the colour, so rely on a sample for your final decision."),
    ]),
    ("Calculating", [
        ("How many boxes of tiles should I buy?", "Work out the area as width × height and take off the openings. Add 10% wastage for a straight layout or 15% for diagonal and patterned ones, divide by the m² in one box and round up. The tile calculator does this for you."),
        ("How many tiles do I need for 1 m²?", "Divide 10,000 by the width × length of the tile in centimetres. That is 100 tiles at 10×10 cm, 25 at 20×20 cm and 1.39 at 60×120 cm."),
        ("Will the colour match if I buy more later?", "Shade and calibre can vary between production batches. We suggest buying everything you need from one batch and keeping a spare box for repairs."),
    ]),
    ("Ordering and delivery", [
        ("How do I place an order?", "There is no online checkout; orders start with a quote. Work out the number of boxes on the product page and press \"Contact us\": the tile, size and number of boxes are added to the contact form for you. Once you send it, we reply with a quote. When you accept it, we share the payment and delivery details."),
        ("Why are there no prices on the site?", "Prices are given in a quote and depend on the tile, the size and the number of boxes. If you do the sum on the product page and send the form, we have everything we need to quote."),
        ("How long does delivery take?", "Products in stock are delivered within {teslimat_suresi} working days. See the delivery page for details."),
        ("Can I return leftover boxes?", "Conditions for unopened, undamaged boxes: {iade_kosullari}. See the returns page for details."),
    ]),
]

FIYATSIZ_SORU = "Why are there no prices on the site?"  # urunler.json'a fiyat girilince gösterilmez

# Anasayfada gösterilen sorular (GENEL_SSS'teki başlıklar)
ANA_SORULAR = ["What is the difference between ceramic and porcelain tiles?", "Which tiles should I use on a bathroom floor?", "How many boxes of tiles should I buy?", "How can I decide without seeing the tiles in person?", "How do I place an order?"]
