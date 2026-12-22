# -*- coding: utf-8 -*-
"""Sırlı Seramik site içeriği: malzeme sayfaları, rehberler, sözlük, araçlar, mekânlar, kurumsal sayfalar.

Metinler özgündür. Süslü parantezli {teslimat_suresi} gibi ifadeler veri/site.json'daki "kosullar" alanından gelir;
alan boşken o soru ziyaretçiye gösterilmez.
"""

YAYIN = "2026-12-10"  # ilk yayın tarihi; sayfaların güncelleme tarihi veri/tarihler.json'da tutulur

# ——— Malzeme (kategori) sayfaları ———
KATEGORILER = [
    {
        "slug": "duvar-seramigi",
        "baslik": "Duvar seramiği ve fayans modelleri",
        "h1": "Duvar seramiği ve fayans modelleri",
        "meta": "Parlak sırlı duvar seramiği ve fayans modelleri: 10x10, 15x15 ve 7,5x30 cm. Nerede kullanılır, hangi derzle döşenir, kaç kutu gerekir?",
        "kunye": [
            ("Su emme", "Genellikle %10'un üzerinde (BIII grubu)"),
            ("Kullanım", "İç mekân duvarları"),
            ("Derz", "2–3 mm"),
            ("Fire payı", "Düz döşemede %10, çapraz ve balıksırtında %15"),
            ("Bakım", "Sırlı yüzey nemli bezle silinir, emprenye istemez"),
        ],
        "ad": "Duvar seramiği",
        "doku": "kobalt-sir",
        "tanim": "Duvar seramiği, günlük dilde fayans diye bilinen; gözenekli gövdeli, sırlı yüzeyli ve iç mekân duvarları için üretilen hafif karodur.",
        "giris": "Parlak ve canlı sırların en iyi durduğu yer duvardır. Mutfak tezgah arasından duş nişine, renk ve ışıkla oynamak istediğiniz yüzeyler için.",
        "nerede": [
            "Mutfak tezgah arası",
            "Banyo ve duş duvarları",
            "Lavabo arkası ve nişler",
            "Vurgu duvarları",
        ],
        "dikkat": [
            "Duvar seramiği zemin için tasarlanmamıştır; zeminde porselen karo kullanın.",
            "El yapımı görünümlü sırlarda karodan karoya ton farkı doğaldır ve yüzeye derinlik katar.",
            "Küçük ebatlarda derz çizgisi desenin parçası olur; derz rengini önizleyicide deneyin.",
        ],
        "sss": [
            ("Fayans ile duvar seramiği aynı şey mi?", "Günlük dilde evet. Fayans, adını İtalya'nın Faenza kentinden alan sırlı seramiğin Türkçedeki karşılığıdır ve en çok duvar karosu için kullanılır. Teknik belgelerde aynı ürün duvar karosu ya da duvar seramiği diye geçer."),
            ("Duvar seramiği zemine döşenir mi?", "Önerilmez. Duvar seramikleri gözenekli gövdeleri ve sırlarıyla yürüme yükü ve aşınma için tasarlanmamıştır. Zemin için porselen karo seçin."),
            ("Parlak sırlı karo mutfakta leke tutar mı?", "Sırlı yüzey su ve leke geçirmez, silinerek temizlenir. Tezgah arasında en hassas bölge derzdir; leke tutmayan epoksi derz tercih edilebilir."),
        ],
    },
    {
        "slug": "mermer-gorunumlu-porselen",
        "baslik": "Mermer görünümlü porselen karo",
        "h1": "Mermer görünümlü porselen karo",
        "meta": "60x120 ve 60x60 cm mermer görünümlü porselen karo modelleri. Doğal mermerden farkı, mat ve cilalı yüzey seçimi, damar yönü ve derz önerileri.",
        "kunye": [
            ("Su emme", "%0,5 ve altı (BIa grubu)"),
            ("Kullanım", "İç mekân zemini ve duvarları"),
            ("Derz", "Rektifiyeli karoda yaklaşık 2 mm, karoyla aynı tonda"),
            ("Fire payı", "%10; damarlar eşlenerek döşeniyorsa %15"),
            ("Bakım", "Emprenye istemez; asitli sıvılardan mermer gibi etkilenmez"),
        ],
        "ad": "Mermer görünümlü porselen",
        "doku": "damar-beyaz",
        "tanim": "Mermer görünümlü porselen, doğal mermerin damar desenini porselen karo yüzeyine taşıyan ve mermere göre çok daha az bakım isteyen karodur.",
        "giris": "Mermerin akışkan damarları, porselenin dayanıklılığıyla. Büyük ebatlarda az derzle geniş, kesintisiz yüzeyler için.",
        "nerede": [
            "Salon ve giriş zemini",
            "Banyo zemini ve duvarları",
            "Mutfak tezgah arası",
            "Lavabo ve dolap arkası duvarları",
        ],
        "dikkat": [
            "Büyük ebat (60×120 cm ve üzeri) daha az derz demektir; zemin düzgünlüğü ve deneyimli uygulama ister.",
            "Cilalı yüzey ıslakken kaygan olabilir; banyo zemininde mat yüzey seçin.",
            "Damar yönünü döşemeden önce kuru dizerek planlayın.",
        ],
        "sss": [
            ("Mermer görünümlü porselen ile doğal mermer arasındaki fark nedir?", "Doğal mermer gözeneklidir; limon ve sirke gibi asitli sıvılardan etkilenir ve düzenli emprenye ister. Porselen karo ise çok düşük su emmesi sayesinde leke tutmaz ve emprenye gerektirmez."),
            ("Cilalı porselen banyoda kullanılır mı?", "Duvarda kullanılabilir. Islak zeminlerde kaymazlık değeri düşük olabileceği için mat ya da yarı mat yüzey tercih edin."),
        ],
    },
    {
        "slug": "terrazzo-gorunumlu-porselen",
        "baslik": "Terrazzo görünümlü porselen karo",
        "h1": "Terrazzo görünümlü porselen karo",
        "meta": "40x40 cm terrazzo (mozaik zemin) görünümlü porselen karo. Gerçek terrazzodan farkı, kırık boyutu ve renk seçimi, mutfak ve banyo zemininde kullanımı.",
        "kunye": [
            ("Su emme", "%0,5 ve altı (BIa grubu)"),
            ("Kullanım", "Mutfak, banyo, giriş ve mağaza zemini"),
            ("Derz", "2–3 mm, zemin tonuna yakın açık gri"),
            ("Fire payı", "Düz döşemede %10"),
            ("Bakım", "Cila ve emprenye istemez"),
        ],
        "ad": "Terrazzo görünümlü porselen",
        "doku": "micir",
        "tanim": "Terrazzo görünümlü porselen, taş ve mermer kırıklarının bağlayıcıyla birleştirildiği geleneksel terrazzo (mozaik) zemini andıran porselen karodur.",
        "giris": "Kırıkların neşesi, porselenin pratikliği. Renkli kırıklar mekânın tekstil ve aksesuar renklerini birbirine bağlar.",
        "nerede": [
            "Mutfak ve yemek alanı zemini",
            "Giriş holü",
            "Kafe ve mağaza zemini",
            "Banyo zemini",
        ],
        "dikkat": [
            "Kırık boyutunu mekânın ölçeğine göre seçin; büyük kırıklar küçük odada kalabalık durabilir.",
            "Kırıklardaki renklerden biriyle duvar rengini eşleştirmek bütünlük sağlar.",
        ],
        "sss": [
            ("Gerçek terrazzo ile terrazzo görünümlü porselen arasındaki fark nedir?", "Geleneksel terrazzo yerinde dökülüp silinir ya da hazır plaka olarak üretilir; derzsiz görünür ama uygulaması uzun sürer. Terrazzo görünümlü porselen hazır karodur; daha hızlı döşenir, leke tutmaz ve ince derzlerle görünür."),
        ],
    },
    {
        "slug": "beton-ve-tas-gorunumlu-porselen",
        "baslik": "Beton ve taş görünümlü porselen karo",
        "h1": "Beton ve taş görünümlü porselen karo",
        "meta": "Beton, traverten ve antrasit taş görünümlü porselen karo: 80x80 ve 60x120 cm. Salon, banyo ve terasta kullanımı, kaymazlık ve büyük ebat uygulaması.",
        "kunye": [
            ("Su emme", "%0,5 ve altı (BIa grubu)"),
            ("Kullanım", "Zemin ve duvar; uygun ürünlerde dış mekân"),
            ("Derz", "Rektifiyeli karoda yaklaşık 2 mm, ton-sür-ton"),
            ("Fire payı", "%10"),
            ("Uygulama", "60×120 cm ve üzerinde çift taraflı yapıştırma"),
        ],
        "ad": "Beton ve taş görünümlü porselen",
        "doku": "beton",
        "tanim": "Beton ve taş görünümlü porselen; brüt beton, traverten ve koyu taş gibi doğal yüzeylerin dokusunu taşıyan, sade ve geniş alanlar için kullanılan porselen karodur.",
        "giris": "Sakin, mat ve dokulu yüzeyler. Geniş zeminlerde büyük ebatla az derz, sade bir arka plan.",
        "nerede": [
            "Salon ve açık plan yaşam alanları",
            "Ofis ve mağaza zemini",
            "Banyo zemini ve duvarları",
            "Uygun ürünlerde balkon ve teras",
        ],
        "dikkat": [
            "Dış mekânda kullanacaksanız ürünün dona dayanıklılık beyanına ve kaymazlık sınıfına bakın.",
            "60×120 cm ve üzeri ebatlarda yapıştırıcı hem zemine hem karonun arkasına sürülmelidir.",
            "Traverten görünümlü porselen, doğal travertendeki dolgu ve emprenye bakımını gerektirmez.",
        ],
        "sss": [
            ("Taş görünümlü porselen dış mekânda kullanılır mı?", "Porselen karo, su emmesi çok düşük olduğu için dış mekâna en uygun karo türüdür. Yine de ürünün dona dayanıklı olduğunun beyan edilmesine ve dış mekân için yeterli kaymazlık sınıfına sahip olmasına dikkat edin."),
            ("Büyük ebatlı karoyu kim döşemeli?", "60×120 cm ve üzeri karolar düzgün bir zemin, uygun yapıştırıcı ve çift taraflı sürme ister. Büyük ebat deneyimi olan bir uygulayıcıyla çalışmanızı öneririz."),
        ],
    },
    {
        "slug": "desenli-karo",
        "baslik": "Desenli karo ve fayans modelleri",
        "h1": "Desenli karo modelleri",
        "meta": "20x20 cm desenli karo ve çimento karo görünümlü fayans. Halı düzeni, desen hizalama, fire payı ve derz rengi seçimi için pratik bilgiler.",
        "kunye": [
            ("Yaygın ölçü", "20×20 cm"),
            ("Kullanım", "Zemin, tezgah arası, vurgu duvarı"),
            ("Derz", "2 mm, desenin zemin renginde"),
            ("Fire payı", "%15; kesimler desene göre hizalanır"),
            ("Döşeme", "Odanın ortasından başlanır"),
        ],
        "ad": "Desenli karo",
        "doku": "pergel",
        "tanim": "Desenli karo, yüzeyindeki motif yan yana gelen karolarla tamamlanan, çoğunlukla 20×20 cm ölçüsünde üretilen dekoratif karodur.",
        "giris": "Çimento karo geleneğinden gelen bir dil. Tek karoda yarım kalan çizgiler, dört karo bir araya geldiğinde desene dönüşür.",
        "nerede": [
            "Mutfak ve banyo zemini",
            "Giriş holünde halı etkisi",
            "Tezgah arası ve vurgu duvarı",
            "Merdiven rıhtları",
        ],
        "dikkat": [
            "Deseni odanın ortasından başlatarak planlayın; kesimler kenarlarda eşit kalsın.",
            "Desen sürekliliği için kesimler hizalanmalıdır; düz karoya göre daha fazla fire payı (%15) ayırın.",
            "Desenli alanı düz bir karoyla çerçevelemek kalabalığı dengeler.",
        ],
        "sss": [
            ("Desenli karoda neden daha fazla fire gerekir?", "Desenin kenarlarda ve kesimlerde doğru devam etmesi için karolar hizalanarak kesilir; bu da düz karoya göre daha fazla artık çıkarır. Genellikle %15 fire önerilir."),
            ("Desenli karo hangi derz rengiyle kullanılır?", "Desenin zemin rengine yakın bir derz, motifin derz çizgisiyle bölünmesini önler ve deseni öne çıkarır."),
        ],
    },
    {
        "slug": "mozaik",
        "baslik": "Seramik mozaik modelleri",
        "h1": "Seramik mozaik modelleri",
        "meta": "30x30 cm file üzerinde seramik mozaik. Duş zemini, niş ve kavisli duvarda kullanımı, file hesabı, derz rengi ve uygulama önerileri.",
        "kunye": [
            ("Parça ölçüsü", "Genellikle 1–5 cm"),
            ("File", "30×30 cm, yaklaşık 0,09 m²"),
            ("Kullanım", "Duş, niş, tezgah arası, kavisli yüzey"),
            ("Derz", "1,5–2 mm"),
            ("Fire payı", "%10"),
        ],
        "ad": "Mozaik",
        "doku": "mozaik",
        "tanim": "Mozaik, genellikle 1–5 cm kenarlı küçük parçaların file (ağ) arkalı tabakalar hâlinde birleştirildiği kaplama malzemesidir.",
        "giris": "Küçük parçalar, esnek yüzeyler. Kavisli duvarlar, nişler ve duş zemini gibi zor geometrilerde kolayca şekil alır.",
        "nerede": [
            "Duş nişi ve duş zemini",
            "Tezgah arası",
            "Kavisli duvarlar ve kolonlar",
            "Vurgu bantları",
        ],
        "dikkat": [
            "Mozaikte derz yüzeyin büyük bir bölümünü kaplar; derz rengi sonucu güçlü biçimde etkiler.",
            "Mozaik m² yerine file (tabaka) ile satılır: 30×30 cm bir file yaklaşık 0,09 m²'dir.",
            "Duş zemininde fazla derz çizgisi ayak altında ek tutunma sağlar.",
        ],
        "sss": [
            ("Mozaik nasıl hesaplanır?", "Mozaik file (tabaka) hâlinde gelir. Kaplanacak alanı bir filenin alanına bölün: 30×30 cm file 0,09 m²'dir. Kutu içeriği ürün sayfasında yazar; fayans hesaplama aracına kutu m² değerini girerek kutu sayısını bulabilirsiniz."),
            ("Mozaik için derz rengi nasıl seçilir?", "Çok sayıda derz çizgisi olduğundan ton-sür-ton ya da karodan hafif açık bir derz yüzeyi sakin tutar. Kontrast derz ise ızgarayı belirginleştirir."),
        ],
    },
    {
        "slug": "pismis-toprak",
        "baslik": "Pişmiş toprak (terrakota) karo",
        "h1": "Pişmiş toprak (terrakota) karo",
        "meta": "20x20 cm pişmiş toprak (terrakota) zemin karosu. Emprenye ve bakım, geniş derz, dış mekân uyarısı ve desenli karoyla çerçeve düzeni.",
        "kunye": [
            ("Yüzey", "Sırsız, gözenekli"),
            ("Kullanım", "Mutfak, veranda, çerçeve zemini"),
            ("Derz", "5 mm ve üzeri, sıcak gri ya da bej"),
            ("Fire payı", "%10"),
            ("Bakım", "Uygulamadan sonra emprenye, sonra dönemsel yenileme"),
        ],
        "ad": "Pişmiş toprak",
        "doku": "terrakota",
        "tanim": "Pişmiş toprak (terrakota) karo, kilin pişirilmesiyle elde edilen, sıcak kiremit tonlu ve gözenekli bir zemin karosudur.",
        "giris": "Toprağın sıcak tonu ve el emeği karakteri. Mutfak, kış bahçesi ve desenli karoya çerçeve olarak.",
        "nerede": [
            "Mutfak zemini",
            "Kış bahçesi ve veranda",
            "Desenli karoya çerçeve",
            "Rustik ve Akdeniz tarzı mekânlar",
        ],
        "dikkat": [
            "Sırsız pişmiş toprak gözeneklidir; uygulamadan sonra emprenye edilmeli ve dönemsel olarak bakımı yapılmalıdır.",
            "Karolar arasındaki doğal renk farkı ürünün karakteridir; döşemeden önce kutuları karıştırarak dizin.",
            "Dış mekânda yalnızca dona dayanıklı olduğu beyan edilen ürünleri kullanın.",
        ],
        "sss": [
            ("Pişmiş toprak karo bakım ister mi?", "Evet. Sırsız pişmiş toprak gözenekli olduğu için uygulamadan sonra emprenye edilmesi ve kullanım yoğunluğuna göre bakımının yenilenmesi önerilir."),
        ],
    },
]

# ——— Rehberler ———
REHBERLER = [
    {
        "slug": "seramik-mi-porselen-mi",
        "seo": "Seramik mi porselen mi? Farkları ve kullanım yerleri",
        "meta": "Seramik ile porselen karo arasındaki fark su emme oranından gelir. Zemin, banyo, mutfak ve dış mekân için hangisi uygun? Tablolarla karşılaştırma.",
        "gorsel": ("yuzey", "damar-beyaz", "Yan ışıkta mermer görünümlü porselen karonun yüzeyi ve ince derzi"),
        "kaynak": [("ISO 13006: Seramik karolar, sınıflandırma", "https://www.iso.org/standard/63406.html"), ("ISO 10545-3: Su emme tayini", "https://www.iso.org/standard/68006.html"),
                   ("ISO 10545-7: Sırlı karolarda yüzey aşınması (PEI)", "https://www.iso.org/standard/18621.html"),
                   ("DGUV: EN 16165 kaymazlık standardı hakkında sorular", "https://www.dguv.de/ifa/pruefung-zertifizierung/pruefung-von-bodenbelaegen/faq-zur-din-en-16165/index-2.jsp")],
        "baslik": "Seramik mi porselen mi? Farkları ve hangisi nerede kullanılır",
        "kisa_baslik": "Seramik mi porselen mi?",
        "aciklama": "Seramik ile porselen karo arasındaki fark su emme oranından gelir. Zemin, banyo, mutfak ve dış mekân için hangisinin uygun olduğunu tablolarla anlatıyoruz.",
        "ozet": "Zeminde, ıslak alanlarda ve dış mekânda porselen karo; iç mekân duvarlarında, özellikle renkli ve parlak sır istenen yüzeylerde duvar seramiği seçin. İkisini ayıran temel ölçü su emme oranıdır: porselen karoda %0,5 ve altındadır, duvar seramiğinde genellikle %10'un üzerindedir.",
        "doku": "damar-beyaz",
        "ilgili": ["kobalt-sir", "damar-beyaz", "beton-gri", "traverten-kum"],
        "govde": """
<h2 id="su-emme">Temel fark: su emme oranı</h2>
<p>Seramik karolar kil, kuvars ve feldspatın şekillendirilip pişirilmesiyle üretilir. Ham madde karışımı ve pişirme sıcaklığı değiştikçe karonun gövdesi yoğunlaşır ve içine aldığı su azalır. Uluslararası sınıflandırma (EN 14411 ve ISO 13006) karoları bu yüzden önce su emme oranına göre gruplar.</p>
<div class="tablo-kutu"><table>
<caption class="gizli">Kuru preslenmiş karoların su emme gruplarına göre sınıflandırılması</caption>
<thead><tr><th scope="col">Grup</th><th scope="col">Su emme (E)</th><th scope="col">Yaygın adı ve tipik kullanım</th></tr></thead>
<tbody>
<tr><th scope="row">BIa</th><td>E ≤ %0,5</td><td>Porselen karo: zemin, duvar, dış mekân</td></tr>
<tr><th scope="row">BIb</th><td>%0,5 &lt; E ≤ %3</td><td>Yoğun gövdeli yer karosu</td></tr>
<tr><th scope="row">BIIa</th><td>%3 &lt; E ≤ %6</td><td>Yer ve duvar karosu</td></tr>
<tr><th scope="row">BIIb</th><td>%6 &lt; E ≤ %10</td><td>Yer ve duvar karosu</td></tr>
<tr><th scope="row">BIII</th><td>E &gt; %10</td><td>Duvar seramiği: iç mekân duvarları</td></tr>
</tbody></table></div>
<p class="soluk">Tablo, kuru preslenerek üretilen (B grubu) karolar içindir. Ekstrüzyonla üretilen karolar A grubunda benzer aralıklarla sınıflanır.</p>
<p>Porselen karo bu sınıflamada en düşük su emme grubundadır. Yoğun gövdesi onu darbeye, aşınmaya ve donma-çözülme döngüsüne karşı daha dayanıklı yapar. Duvar seramiği ise daha gözenekli ve hafiftir: kolay kesilir, duvara iyi tutunur ve parlak, canlı sırları taşımaya elverişlidir.</p>

<h2 id="karsilastirma">Yan yana karşılaştırma</h2>
<div class="tablo-kutu"><table>
<caption class="gizli">Porselen karo ile duvar seramiğinin karşılaştırması</caption>
<thead><tr><th scope="col">Özellik</th><th scope="col">Porselen karo</th><th scope="col">Duvar seramiği</th></tr></thead>
<tbody>
<tr><th scope="row">Gövde</th><td>Yoğun, düşük gözenekli</td><td>Gözenekli, hafif</td></tr>
<tr><th scope="row">Su emme</th><td>%0,5 ve altı</td><td>Genellikle %10'un üzeri</td></tr>
<tr><th scope="row">Kesim ve delme</th><td>Daha zor; elmas uçlu alet ister</td><td>Kolay</td></tr>
<tr><th scope="row">Tipik kullanım</th><td>Zemin, duvar, ıslak alan, dış mekân</td><td>İç mekân duvarları</td></tr>
<tr><th scope="row">Dış mekân ve don</th><td>Uygun olabilir; üreticinin dona dayanım beyanına bakın</td><td>Önerilmez</td></tr>
<tr><th scope="row">Yüzey seçenekleri</th><td>Mat, yarı mat, cilalı, dokulu</td><td>Ağırlıkla parlak ve mat sırlar</td></tr>
</tbody></table></div>

<h2 id="nerede">Hangi alanda hangisi?</h2>
<ul>
<li><strong>Salon, koridor ve giriş zemini:</strong> Porselen karo. Yürüme yükünü ve aşınmayı taşır.</li>
<li><strong>Banyo zemini ve duş alanı:</strong> Kaymazlık sınıfı yüksek, mat porselen. Duvarda porselen ya da duvar seramiği kullanılabilir.</li>
<li><strong>Mutfak tezgah arası:</strong> İkisi de uygundur. Renkli, parlak sır istiyorsanız duvar seramiği iyi bir seçimdir.</li>
<li><strong>Balkon, teras ve dış cephe:</strong> Dona dayanıklı olduğu beyan edilmiş porselen karo.</li>
</ul>

<h2 id="pei">Sırlı zeminlerde aşınma sınıfı (PEI)</h2>
<p>Sırlı karoların yüzey aşınmasına dayanımı PEI sınıfıyla (EN ISO 10545-7) gösterilir. Zemin için sırlı karo seçerken bu sınıfa bakın:</p>
<ul>
<li><strong>PEI 0:</strong> Yalnızca duvar.</li>
<li><strong>PEI 1:</strong> Çıplak ayakla ya da yumuşak tabanla basılan alanlar.</li>
<li><strong>PEI 2:</strong> Hafif trafikli konut alanları, örneğin yatak odası ve banyo.</li>
<li><strong>PEI 3:</strong> Konutun tüm alanları.</li>
<li><strong>PEI 4:</strong> Yoğun konut trafiği ve hafif ticari alanlar.</li>
<li><strong>PEI 5:</strong> Yoğun ticari trafik.</li>
</ul>
<p>Sırsız, renkli gövdeli porselen karolarda PEI yerine derin aşınma testi (EN ISO 10545-6) kullanılır.</p>

<h2 id="kaymazlik">Islak alanlarda kaymazlık</h2>
<p>Kaymazlık eğik düzlem testiyle ölçülür ve R9'dan R13'e kadar sınıflanır; sayı büyüdükçe tutunma artar. Konut banyolarının zemininde genellikle R10 ve üzeri tercih edilir. Havuz kenarı gibi çıplak ayakla basılan ıslak alanlar için ayrıca A, B ve C sınıfları kullanılır. Bu sınıflar uzun yıllar DIN 51130 ve DIN 51097 ile anıldı; test yöntemleri 2021'de EN 16165 standardında toplandı, R ve A–B–C sınıfları kullanılmaya devam ediyor. Ürün föyünde iki standarttan birini görebilirsiniz.</p>
<p>Cilalı yüzeyler ıslakken kaygan olabileceğinden ıslak zeminlerde mat yüzey seçin.</p>
""",
        "sss": [
            ("Porselen karo duvara döşenir mi?", "Evet. Porselen karo duvarda da kullanılır; özellikle zeminle aynı karonun duvara devam etmesi istenen banyolarda tercih edilir. Ağırlığı nedeniyle büyük ebatlarda uygun yapıştırıcı ve çift taraflı sürme gerekir."),
            ("Duvar seramiği zemine döşenir mi?", "Önerilmez. Duvar seramikleri gözenekli gövdeleri ve sırlarıyla yürüme yükü ve aşınma için tasarlanmamıştır; zeminde çatlayabilir ya da sırrı aşınabilir."),
            ("Porselen karo dış mekânda kullanılır mı?", "Su emmesi çok düşük olduğu için porselen karo dış mekâna en uygun karo türüdür. Yine de ürünün dona dayanıklı olduğunun beyan edilmesine ve kaymazlık sınıfına bakın."),
        ],
    },
    {
        "slug": "derz-rengi-nasil-secilir",
        "seo": "Derz rengi nasıl seçilir? Ton, genişlik ve malzeme",
        "meta": "Ton-sür-ton mu kontrast mı? Derz rengi, derz genişliği ve çimento esaslı ya da epoksi derz seçimi; karo türüne göre öneri tablosuyla.",
        "gorsel": ("mekan", "derz", "Aynı kobalt karo üç derz rengiyle: solda kireç beyazı, ortada koyu gri, sağda siyah"),
        "kaynak": [],
        "baslik": "Derz rengi nasıl seçilir? Ton, genişlik ve malzeme rehberi",
        "kisa_baslik": "Derz rengi nasıl seçilir?",
        "aciklama": "Ton-sür-ton mu kontrast mı? Derz rengini, derz genişliğini ve çimento esaslı ya da epoksi derz seçimini karo türüne göre anlatıyoruz.",
        "ozet": "Karonun kendisini öne çıkarmak istiyorsanız karoya yakın tonda (ton-sür-ton) derz, döşeme düzenini ve ızgarayı vurgulamak istiyorsanız kontrast derz seçin. Zeminde çok açık derz kiri daha çabuk gösterir. Mutfak tezgah arası ve duş gibi alanlarda leke tutmayan epoksi derz tercih edilebilir.",
        "doku": "kirec-sir",
        "ilgili": ["kobalt-sir", "zumrut-sir", "derin-mavi", "pergel"],
        "govde": """
<h2 id="ton">Ton-sür-ton mu, kontrast mı?</h2>
<p>Derz, karolar arasındaki ince çizgidir ama yüzeyin nasıl algılandığını büyük ölçüde belirler. Karoya yakın renkte derzle çizgiler kaybolur ve yüzey tek parça gibi okunur. Bu yaklaşım mermer ve taş görünümlü büyük karolarda, desenli karolarda ve küçük mekânlarda sakin bir sonuç verir.</p>
<p>Kontrast derz ise ızgarayı grafiğe dönüştürür. Beyaz karoda koyu gri derz, kobalt sırlı karoda açık derz gibi seçimler döşeme düzeninin kendisini tasarımın parçası yapar. Kontrast derz karoların ne kadar düzgün döşendiğini de görünür kılar; bu yüzden uygulama özeni ister.</p>
<div class="tablo-kutu"><table>
<caption class="gizli">Karo türüne göre önerilen derz yaklaşımı</caption>
<thead><tr><th scope="col">Karo</th><th scope="col">Önerilen yaklaşım</th><th scope="col">Neden</th></tr></thead>
<tbody>
<tr><th scope="row">Mermer ve taş görünümlü büyük karo</th><td>Ton-sür-ton</td><td>Kesintisiz doğal taş etkisi</td></tr>
<tr><th scope="row">Parlak renkli duvar seramiği</th><td>Açık ya da kontrast</td><td>Ritmi ve el yapımı etkisini öne çıkarır</td></tr>
<tr><th scope="row">Desenli karo</th><td>Desenin zemin rengine yakın</td><td>Motifin derzle bölünmesini önler</td></tr>
<tr><th scope="row">Mozaik</th><td>Ton-sür-ton ya da hafif açık</td><td>Çok sayıda derz çizgisi yüzeyi kalabalıklaştırmaz</td></tr>
<tr><th scope="row">Pişmiş toprak</th><td>Sıcak gri ya da bej</td><td>Karonun doğal tonunu destekler</td></tr>
</tbody></table></div>

<h2 id="genislik">Derz genişliği</h2>
<p>Derz genişliğini karonun kenar düzgünlüğü belirler. Kenarları taşlanarak ölçüye getirilmiş rektifiyeli karolarda yaklaşık 2 mm dar derz mümkündür. Rektifiyesiz karolarda karolar arasındaki küçük ölçü (kalibre) farklarını tolere etmek için 3 mm ve üzeri derz bırakılır. Her durumda üreticinin önerdiği en küçük derz aralığına uyun. Derzsiz döşeme önerilmez; karolar ısıl ve yapısal hareketlerde birbirini zorlayabilir.</p>

<h2 id="malzeme">Çimento esaslı mı, epoksi mi?</h2>
<div class="tablo-kutu"><table>
<caption class="gizli">Çimento esaslı ve epoksi derzin karşılaştırması</caption>
<thead><tr><th scope="col">Özellik</th><th scope="col">Çimento esaslı derz</th><th scope="col">Epoksi derz</th></tr></thead>
<tbody>
<tr><th scope="row">Uygulama</th><td>Kolay ve hızlı</td><td>Daha zor; hızlı ve deneyimli çalışma ister</td></tr>
<tr><th scope="row">Leke ve su</th><td>Gözeneklidir; ıslak alanda koruyucuyla desteklenebilir</td><td>Leke ve su tutmaz</td></tr>
<tr><th scope="row">Tipik kullanım</th><td>Genel duvar ve zemin</td><td>Tezgah arası, duş, yoğun kullanılan ıslak alanlar</td></tr>
<tr><th scope="row">Renk</th><td>Zamanla koyulaşabilir</td><td>Rengini uzun süre korur</td></tr>
</tbody></table></div>

<h2 id="zemin">Zeminde açık derz uyarısı</h2>
<p>Beyaz ya da çok açık derz zeminde yürüme izlerini ve kiri çabuk gösterir. Zeminde açık renk karo kullanıyorsanız bile derzi bir ton koyu, örneğin açık gri seçmek bakımı kolaylaştırır.</p>

<h2 id="dene">Kararı görerek verin</h2>
<p>Ürün sayfalarındaki döşeme önizleyicide derz rengini, derz genişliğini ve döşeme düzenini değiştirerek aynı karonun ne kadar farklı göründüğünü deneyebilirsiniz.</p>
""",
        "sss": [
            ("Derz rengi karodan açık mı koyu mu olmalı?", "Kesin bir kural yoktur. Yüzeyin tek parça görünmesini istiyorsanız karoya en yakın tonu, döşeme düzenini vurgulamak istiyorsanız kontrast tonu seçin. Zeminde, kirlenmeyi daha az göstermesi için karodan bir ton koyu derz pratik bir tercihtir."),
            ("Epoksi derz nerede kullanılmalı?", "Leke ve su riskinin yüksek olduğu yerlerde: mutfak tezgah arası, duş alanı ve yoğun kullanılan ıslak zeminler. Uygulaması çimento esaslı derzden zordur ve deneyim ister."),
            ("Derz kaç milimetre olmalı?", "Rektifiyeli karolarda yaklaşık 2 mm, rektifiyesiz karolarda 3 mm ve üzeri yaygındır. Kesin değer için karonun üretici önerisine uyun."),
        ],
    },
    {
        "slug": "banyo-icin-karo-secimi",
        "seo": "Banyo için karo seçimi: zemin, duvar ve duş alanı",
        "meta": "Banyo fayansı seçerken zeminde kaymazlık, duvarda sır, duşta eğim ve derz önemlidir. R10, su yalıtımı ve küçük banyo ipuçlarıyla adım adım rehber.",
        "gorsel": ("mekan", "banyo", "Dikey döşenmiş zümrüt yeşili duvar seramiği ve terrazzo zeminli banyo"),
        "kaynak": [("DGUV: EN 16165 kaymazlık standardı hakkında sorular", "https://www.dguv.de/ifa/pruefung-zertifizierung/pruefung-von-bodenbelaegen/faq-zur-din-en-16165/index-2.jsp")],
        "baslik": "Banyo için karo nasıl seçilir? Zemin, duvar ve duş alanı",
        "kisa_baslik": "Banyo için karo seçimi",
        "aciklama": "Banyo zemini için kaymazlık, duvar için sır, duş alanı için eğim, yalıtım ve derz. Banyo karosu seçerken bakılacakları adım adım anlatıyoruz.",
        "ozet": "Banyo zemininde kaymazlık sınıfı R10 ve üzeri, mat yüzeyli porselen karo; duvarda duvar seramiği ya da porselen karo seçin. Duş zemininde küçük ebatlı karo veya mozaik eğime daha kolay uyar ve fazla derz çizgisi tutunmayı artırır. Hangi karoyu seçerseniz seçin, ıslak alanlarda karonun altına su yalıtımı yapılmalıdır.",
        "doku": "zumrut-sir",
        "ilgili": ["zumrut-sir", "micir-acik", "derin-mavi", "damar-beyaz"],
        "govde": """
<h2 id="zemin">Zemin: önce kaymazlık</h2>
<p>Banyo zemini ıslandığında en çok önem taşıyan özellik kaymazlıktır. Mat ya da hafif dokulu porselen karolar, cilalı yüzeylere göre ıslakken daha iyi tutunur. Ürün bilgilerinde kaymazlık sınıfına (R9–R13) bakın; konut banyosunda genellikle R10 ve üzeri tercih edilir.</p>

<h2 id="dus">Duş alanı: eğim ve derz</h2>
<p>Duş zemini suyu gidere yönlendirmek için eğimli yapılır. Dört yöne (zarf) eğimli bir zeminde büyük karolar eğime uymak için kesilmelidir; 10×10 cm gibi küçük ebatlar ve mozaikler ise eğime kendiliğinden uyar. Küçük karolardaki fazla derz çizgisi ayak altında ek tutunma da sağlar.</p>
<p>Lineer (kanal) gider kullanıldığında eğim tek yöne verilebilir; bu durumda büyük ebatlı karolar da duş zemininde rahatça kullanılabilir.</p>

<h2 id="duvar">Duvar: renk ve sır için en uygun yer</h2>
<p>Banyo duvarı yürüme yükü taşımadığı için parlak ve renkli duvar seramiklerinin en iyi değerlendirildiği yerdir. Parlak sır suyu emmez, sabun kalıntısı da kolayca silinir. Duş arkasında koyu, lavabo tarafında açık bir karo kullanmak küçük banyolarda derinlik algısı yaratır.</p>

<h2 id="yalitim">Yalıtım ve derz</h2>
<p>Karo ve derz tek başına su yalıtımı değildir. Duş alanında ve ıslak zeminlerde karonun altına sürme su yalıtımı uygulanmalı, köşeler yalıtım bandıyla güçlendirilmelidir. Derzde, özellikle duş alanında, leke ve su tutmayan epoksi derz tercih edilebilir.</p>

<h2 id="kucuk">Küçük banyolar için ipuçları</h2>
<ul>
<li>Zemin ve duvarda aynı karoyu ya da aynı tonu sürdürmek mekânı bütün gösterir.</li>
<li>Büyük ebatlı zemin karosu daha az derz çizgisi demektir; küçük zeminlerde sakin bir görünüm verir.</li>
<li>Dikey döşenen ince uzun karolar tavanı yüksek gösterir.</li>
</ul>
""",
        "sss": [
            ("Banyo zemininde parlak karo kullanılır mı?", "Islak zeminlerde önerilmez; parlak ve cilalı yüzeyler ıslakken kaygan olabilir. Parlak karoyu duvarda, mat karoyu zeminde kullanmak hem güvenli hem dengeli bir çözümdür."),
            ("Duş zemini için hangi karo ebadı iyidir?", "Dört yöne eğimli duş zemininde 10×10 cm ve altı karolar ya da mozaik eğime kolay uyar. Lineer gider varsa büyük ebatlı karolar da kullanılabilir."),
            ("Banyoda karonun altına yalıtım gerekir mi?", "Evet. Duş alanı ve ıslak zeminlerde karonun altına su yalıtımı yapılmalıdır; karo ve derz suyu tek başına durdurmaz."),
        ],
    },
    {
        "slug": "karo-doseme-sekilleri",
        "ilk": "2026-12-22",
        "seo": "Karo döşeme şekilleri: 8 düzen, fire payı ve ebatlar",
        "baslik": "Karo ve fayans döşeme şekilleri",
        "kisa_baslik": "Karo döşeme şekilleri",
        "meta": "Düz, şaşırtmalı, üçte bir, dikey, çapraz, balıksırtı, sepet ve halı düzeni: çizimleriyle 8 karo döşeme şekli, uygun ebatlar ve fire payları.",
        "aciklama": "Düzden balıksırtına sekiz döşeme düzenini çizimleriyle karşılaştırıyoruz: hangi ebada uyar, ne kadar fire ister, mekânı nasıl gösterir?",
        "ozet": "En az fire veren ve en kolay uygulanan düzen, derzlerin üst üste geldiği düz döşemedir. Şaşırtmalı düzende uzun kenarı 38 cm ve üzeri karolarda kaydırma, karo boyunun üçte birini geçmemelidir. Çapraz ve balıksırtı döşeme mekâna hareket katar; ikisinde de fire payını %15'e çıkarın.",
        "doku": "zumrut-sir",
        "ilgili": ["zumrut-sir", "kobalt-sir", "pergel", "traverten-kum"],
        "gorsel": ("yuzey", "zumrut-sir", "Dikey döşenmiş 7,5×30 cm zümrüt yeşili duvar seramiği"),
        "kaynak": [("CTEF: Kaydırma oranı ve derz genişliği (ANSI A108.02)", "https://www.ceramictilefoundation.org/blog/offsets-grout-joints-customer-expectations")],
        "govde": """
<h2 id="duzenler">Sekiz döşeme düzeni</h2>
{desenler}

<h2 id="tablo">Hangi düzen, hangi ebat, ne kadar fire?</h2>
<div class="tablo-kutu"><table>
<caption class="gizli">Döşeme düzenlerine göre uygun ebat, fire payı ve etkisi</caption>
<thead><tr><th scope="col">Düzen</th><th scope="col">Uygun ebat</th><th scope="col">Fire</th><th scope="col">Mekâna etkisi</th></tr></thead>
<tbody>
<tr><th scope="row">Düz</th><td>Bütün ebatlar</td><td>%10, geniş ve sade alanda %5</td><td>Sakin, ızgara belirgin</td></tr>
<tr><th scope="row">Yarım şaşırtmalı</th><td>Uzun kenarı 38 cm'nin altındaki karolar</td><td>%10</td><td>Klasik tuğla ritmi</td></tr>
<tr><th scope="row">Üçte bir şaşırtmalı</th><td>30×60, 60×120 cm</td><td>%10</td><td>Uzun, akan çizgiler</td></tr>
<tr><th scope="row">Dikey</th><td>7,5×30, 10×30, 60×120 cm</td><td>%10</td><td>Tavanı yüksek gösterir</td></tr>
<tr><th scope="row">Çapraz (45°)</th><td>Kare karolar</td><td>%15</td><td>Dar alanı geniş gösterir</td></tr>
<tr><th scope="row">Balıksırtı</th><td>Boyu eninin katı olan karolar: 7,5×15, 7,5×30, 10×20 cm</td><td>%15</td><td>Yönü olan, hareketli yüzey</td></tr>
<tr><th scope="row">Sepet örgü</th><td>Boyu eninin iki katı olan karolar</td><td>%10</td><td>Dokuma hissi, küçük alanlarda</td></tr>
<tr><th scope="row">Halı</th><td>20×20 cm desenli karo ve düz çerçeve</td><td>%15</td><td>Alanı tanımlar, girişte ve masa altında</td></tr>
</tbody></table></div>

<h2 id="kaydirma">Büyük karoda neden üçte bir kaydırma?</h2>
<p>Uzun karolar fırından çok hafif bombeli çıkabilir ve en yüksek nokta karonun ortasındadır. Yarım kaydırmada bir karonun ortası komşusunun ucuna denk gelir; iki kenar arasında dudak, yani kot farkı belirir. Kaydırmayı üçte birde tutmak bu farkı azaltır.</p>
<p>Amerikan uygulama standardı ANSI A108.02 de aynı sınırı koyar: kaydırılan kenarı 38 cm (15 inç) ve üzeri olan karolarda kaydırma en fazla %33 olur. Karonuzun kutusunda ya da föyünde ayrı bir öneri varsa ona uyun.</p>

<h2 id="baslangic">Döşemeye nereden başlanır?</h2>
<ol>
<li>Odanın iki yöndeki orta çizgisini işaretleyin ve karoları yapıştırmadan, kuru dizin.</li>
<li>Kenara yarım karodan dar bir şerit kalıyorsa başlangıcı yarım karo kaydırın. İki yandaki kesimler eşitlenir ve genişler.</li>
<li>Kapıdan girince ilk görülen kenara tam karo getirin; kesimleri dolap altına ya da kapı arkasına bırakın.</li>
<li>Duvar diplerinde ve kolon çevresinde birkaç milimetre hareket payı bırakın. Bu boşluğu süpürgelik ya da silikon kapatır.</li>
</ol>

<h2 id="mekan">Mekâna göre seçim</h2>
<ul>
<li><strong>Dar koridor:</strong> Dikdörtgen karoyu koridorun enine yatırın ya da kare karoyu çapraz döşeyin.</li>
<li><strong>Alçak tavanlı banyo:</strong> İnce uzun karoyu dikey döşeyin; derz çizgileri gözü yukarı taşır.</li>
<li><strong>Küçük mutfak:</strong> 10×10 cm düz ya da 7,5×15 cm yarım şaşırtmalı düzen, tezgah arasında az kesim ister.</li>
<li><strong>Açık plan salon:</strong> 60×120 cm karoyu düz ya da üçte bir kaydırmayla döşeyin; az derz yüzeyi bütün gösterir.</li>
</ul>
<p>Seçtiğiniz karoyu ürün sayfasındaki önizleyicide farklı düzenlerle döşeyip karşılaştırabilirsiniz. Miktarı <a href="{kok}fayans-hesaplama/">fayans hesaplama aracına</a> düzenin fire payını girerek bulun.</p>
""",
        "sss": [
            ("Fayans düz mü şaşırtmalı mı döşenmeli?", "İkisi de doğrudur. Düz döşeme sakin durur ama karoların ölçüce birbirine çok yakın olmasını ister. Şaşırtmalı döşeme küçük ölçü farklarını gizler. Büyük ebatlarda kaydırmayı karo boyunun üçte biriyle sınırlayın."),
            ("Balıksırtı döşeme için hangi ebat uygundur?", "Boyu eninin tam katı olan karolar: 7,5×15, 7,5×30 ya da 10×20 cm gibi. Karo ne kadar uzun ve darsa balıksırtı o kadar belirgin görünür."),
            ("Çapraz döşemede neden daha çok fire çıkar?", "Duvar dibindeki her karo 45° kesilir ve artan üçgen çoğu zaman başka bir yere uymaz. Bu yüzden %10 yerine %15 fire ayrılır."),
        ],
    },
    {
        "slug": "karo-olculeri",
        "ilk": "2026-12-22",
        "seo": "Karo ve fayans ölçüleri: 1 m² kaç adet eder?",
        "baslik": "Karo ve fayans ölçüleri: 1 m² kaç adet eder?",
        "kisa_baslik": "Karo ölçüleri ve m² tablosu",
        "meta": "60x120, 60x60, 30x60, 20x20 ve 10x10 karodan 1 m²'ye kaç adet gider? Bütün yaygın ebatlar için adet tablosu, formül ve kutu etiketi okuma rehberi.",
        "aciklama": "Yaygın karo ebatlarının bir metrekarede kaç adet ettiğini tabloda verdik. Kendi ebadınız için formülü ve kutu etiketinin nasıl okunacağını da bulacaksınız.",
        "ozet": "1 m²'ye kaç karo gittiğini bulmak için 10.000'i karonun santimetre cinsinden en × boy çarpımına bölün. 60×120 cm karodan 1,39 adet, 60×60'tan 2,78, 30×60'tan 5,56, 20×20'den 25, 10×10'dan 100 adet gider. Derz bu sayıyı çok az düşürür ve hesapta yok sayılır.",
        "doku": "beton",
        "ilgili": ["damar-beyaz", "beton-gri", "micir-acik", "kobalt-sir"],
        "gorsel": ("yuzey", "beton-gri", "80×80 cm beton görünümlü porselen karoyla kaplı zemin"),
        "kaynak": [("ISO 13006: Seramik karolar, tanımlar ve sınıflandırma", "https://www.iso.org/standard/63406.html")],
        "govde": """
<h2 id="tablo">Ebatlara göre 1 m²'deki karo sayısı</h2>
{tablo:ebat}
<p class="soluk">Son sütun 10 m² için %10 fire dahil, yukarı yuvarlanmış adettir. Karolar kutuyla satıldığı için siparişte bir üst kutuya tamamlayın.</p>

<h2 id="formul">Listede olmayan ebat için formül</h2>
<p><strong>1 m²'deki adet = 10.000 ÷ (en × boy)</strong>, ölçüler santimetre.</p>
<p>Örnek: 25×40 cm karo 1.000 cm² kaplar. 10.000 ÷ 1.000 = 10 adet.</p>
<p>Derzi hesaba katmak isterseniz ene ve boya derz genişliğini ekleyin. 10×10 cm karoda 3 mm derz adedi 100'den 94'e indirir. Bu fark fire payının içinde kalır; bu yüzden siparişi derzsiz hesapla verin.</p>

<h2 id="nominal">Etiketteki ölçü neden tam tutmaz?</h2>
<p>Katalogdaki 60×60 cm, karonun nominal yani adlandırma ölçüsüdür. Üretim ölçüsü bundan birkaç milimetre küçük olabilir; aradaki farkı derz tamamlar. Fırından çıkan karolar ölçülerine göre kalibre numarasıyla gruplanır. Kenarları taşlanarak eşitlenen rektifiyeli karolarda bu fark çok azalır ve derz daraltılabilir.</p>

<h2 id="kutu">Kutu etiketi nasıl okunur?</h2>
<ul>
<li><strong>Ebat:</strong> Nominal ölçü, bazen üretim ölçüsüyle birlikte.</li>
<li><strong>Adet ve m²:</strong> Bir kutunun kapladığı alan. Kutu hesabında bu sayıyı kullanın.</li>
<li><strong>Ton:</strong> Renk partisi. Bütün kutularda aynı olmalıdır.</li>
<li><strong>Kalibre:</strong> Ölçü grubu. Farklı kalibreler aynı yüzeyde derzi bozar.</li>
<li><strong>Kalite:</strong> Birinci kalite ya da daha düşük sınıf.</li>
<li><strong>Kullanım simgeleri:</strong> Duvar, zemin, dona dayanım ve kaymazlık bilgisi.</li>
</ul>

<h2 id="secim">Hangi ebat nereye uyar?</h2>
<ul>
<li><strong>Küçük (15 cm ve altı):</strong> Tezgah arası, niş ve eğimli duş zemini. Çok derz, güçlü ritim.</li>
<li><strong>Orta (20–45 cm):</strong> Mutfak ve banyo zemini, desenli karo, terrazzo.</li>
<li><strong>Büyük (60×60 cm ve üzeri):</strong> Salon, koridor, geniş duvar. Az derz; düzgün zemin ve deneyimli uygulama ister.</li>
<li><strong>Plaka (120×240 cm ve üzeri):</strong> Duş duvarı, tezgah ve masa yüzeyi. Taşıması ve kesimi özel ekip ister.</li>
</ul>
""",
        "sss": [
            ("60x120 fayans 1 m² kaç adet?", "1,39 adet. Bir karo 0,72 m², iki karo 1,44 m² kaplar. 10 m² için %10 fire dahil 16 karo, ikili kutularda 8 kutu gerekir."),
            ("60x60 seramik 1 m² kaç adet?", "2,78 adet. Bir karo 0,36 m² kaplar. 10 m² için %10 fire dahil 31 karo gerekir."),
            ("30x60 seramik 1 m² kaç adet?", "5,56 adet. Bir karo 0,18 m² kaplar. 10 m² için %10 fire dahil 62 karo gerekir."),
            ("Küçük odada büyük karo kullanılır mı?", "Evet. Büyük karo daha az derz çizgisi demektir ve küçük odayı sakin gösterir. Kenarda dar şerit kalmaması için karoları döşemeden önce kuru dizin."),
        ],
    },
    {
        "slug": "mutfak-tezgah-arasi",
        "ilk": "2026-12-22",
        "seo": "Mutfak tezgah arası fayans seçimi: ölçü, renk, derz",
        "baslik": "Mutfak tezgah arası için fayans seçimi",
        "kisa_baslik": "Mutfak tezgah arası",
        "meta": "Tezgah arası fayans seçerken ölçü, malzeme ve derz: hangi ebat boşluğa tam oturur, ocak arkasında ne kullanılır, kaç kutu gerekir? Tablolu rehber.",
        "aciklama": "Tezgah ile üst dolap arasındaki boşluğu hangi ebat tam kapatır, ocak arkasında hangi derz kullanılır, renk nasıl seçilir? Ölçü tablosuyla anlatıyoruz.",
        "ozet": "Tezgah arası için parlak sırlı duvar seramiği ya da porselen karo seçin; ikisinin de yüzeyi yağı ve suyu emmez, silinerek temizlenir. Tezgah ile üst dolap arası çoğu mutfakta 50–60 cm'dir. 10×10 cm karodan beş ya da altı sıra bu boşluğu kapatır. Derzde leke tutmayan epoksi ya da karoya yakın bir ton bakımı kolaylaştırır.",
        "doku": "kobalt-sir",
        "ilgili": ["kobalt-sir", "kirec-sir", "zumrut-sir", "derin-mavi"],
        "gorsel": ("mekan", "mutfak", "Tezgah arası kobalt mavisi 10×10 cm fayansla kaplı, meşe raflı mutfak"),
        "kaynak": [],
        "govde": """
<h2 id="olcu">Önce boşluğu ölçün, sonra ebadı seçin</h2>
<p>Tezgah üstünden üst dolabın altına kadar olan yüksekliği üç ayrı noktadan ölçün; en küçük değeri esas alın. Yükseklik karo sırasına ne kadar yakın bölünürse o kadar az kesim çıkar.</p>
{tablo:tezgah}
<p>İşaretli değerler tam sayıya yakındır; bu düzenler üstte ya da altta dar şerit bırakmadan biter. Kesim kaçınılmazsa onu üst dolabın altına getirin; göz tezgah çizgisine daha çok bakar.</p>

<h2 id="malzeme">Seramik mi, porselen mi, mozaik mi?</h2>
<ul>
<li><strong>Parlak sırlı duvar seramiği:</strong> Renk ve ışık için en geniş seçenek. Kolay kesildiği için priz çevresinde işi hızlandırır.</li>
<li><strong>Büyük porselen karo:</strong> 60×120 cm karo yatay kullanıldığında boşluğu tek parça yükseklikle geçer; derz yok denecek kadar azdır.</li>
<li><strong>Mozaik:</strong> Kavisli köşe ve nişlere uyar. Derz yüzeyi çok olduğundan derz seçimi daha önemlidir.</li>
</ul>

<h2 id="ocak">Ocak arkası</h2>
<p>Seramik ve porselen yüksek sıcaklıkta pişirildiği için ocak ısısından etkilenmez. Zayıf halka derzdir: çimento esaslı derz ısıya dayanır ama yağı emer, epoksi derz leke tutmaz ama her ürünün bir sıcaklık sınırı vardır. Ocağın hemen arkasında epoksi kullanacaksanız ürün föyündeki sınıra bakın.</p>

<h2 id="derz">Derz rengi ve genişliği</h2>
<p>Küçük sırlı karoda 2–3 mm derz yeterlidir. Açık derz kobalt ve zümrüt gibi koyu sırlarda ızgarayı öne çıkarır, kırık beyaz karoda ise yüzeyi sakin tutar. Yağ sıçrayan bölgede saf beyaz çimento derz çabuk sararır; açık gri ya da epoksi tercih edin. Ayrıntı için <a href="{kok}rehber/derz-rengi-nasil-secilir/">derz rengi rehberine</a> bakın.</p>

<h2 id="ayrinti">Uygulamada üç ayrıntı</h2>
<ul>
<li>Prizleri karonun tam ortasına ya da derz kesişimine getirecek şekilde planlayın.</li>
<li>Tezgahla duvarın birleştiği çizgiyi derzle değil, derz renginde silikonla kapatın; tezgah ve duvar farklı çalışır, sert derz çatlar.</li>
<li>Açıkta biten kenar için sırlı kenar parçası ya da ince metal profil ayırın.</li>
</ul>

<h2 id="miktar">Kaç kutu gerekir?</h2>
<p>3 m uzunluğunda, 60 cm yüksekliğinde bir tezgah arası 1,80 m²'dir. %10 fireyle 1,98 m² olur. Kutusu 0,50 m² olan 10×10 cm karodan <strong>4 kutu</strong> gerekir. L ya da U tezgahta her duvarı ayrı satır olarak <a href="{kok}fayans-hesaplama/">hesaplama aracına</a> girin.</p>
""",
        "sss": [
            ("Tezgah arası fayans yüksekliği kaç cm olmalı?", "Çoğu mutfakta tezgah ile üst dolap arası 50–60 cm'dir ve fayans bu boşluğun tamamını kaplar. Üst dolap yoksa raf hizasına ya da tavana kadar çıkabilirsiniz."),
            ("Tezgah arasına porselen karo olur mu?", "Olur. Porselen karo leke tutmaz ve büyük ebatlarda çok az derzle döşenir. Kesimi seramikten zordur; priz delikleri için elmas uçlu alet gerekir."),
            ("Eski fayansın üstüne yeni fayans döşenir mi?", "Eski karolar yerinden oynamıyorsa ve yüzey düz, temiz ve yağsızsa mümkündür. Uygun astar ve gelişmiş (C2 sınıfı) yapıştırıcı gerekir. Toplam kalınlık prizleri ve tezgah birleşimini etkiler; önceden ölçün."),
        ],
    },
]

# ——— Karo sözlüğü ———
SOZLUK = {
    "slug": "karo-sozlugu",
    "ilk": "2026-12-22",
    "seo": "Karo sözlüğü: derz, rektifiye, PEI ve diğer terimler",
    "baslik": "Karo ve fayans sözlüğü",
    "kisa_baslik": "Karo sözlüğü",
    "meta": "Derz, rektifiye, kalibre, bisküvi, PEI, R10, C2TE S1 ne demek? Karo ve fayans seçerken, sipariş verirken ve döşetirken karşınıza çıkan terimler.",
    "aciklama": "Katalogda, kutu etiketinde ve ustayla konuşurken karşınıza çıkan terimlerin kısa ve açık karşılıkları.",
    # (kimlik, terim, tanım, [(bağlantı metni, yol)])
    "terimler": [
        ("astar", "Astar", "Karo yapıştırılmadan önce yüzeye sürülen, emiciliği düzenleyen ve tutunmayı artıran sıvı kat.", []),
        ("baliksirti", "Balıksırtı", "Dikdörtgen karoların birbirine dik açıyla, uçları kenarlara dayanarak dizildiği zikzak döşeme düzeni.", [("Döşeme şekilleri", "rehber/karo-doseme-sekilleri/")]),
        ("biskuvi", "Bisküvi", "Karonun sırın altında kalan pişmiş gövdesi. Kesildiğinde ya da kenarı kırıldığında görünen kısımdır.", []),
        ("c2te", "C2TE S1", "Çimento esaslı karo yapıştırıcısı sınıfı (EN 12004). C çimento esaslı, 2 gelişmiş yapışma, T azaltılmış kayma, E uzatılmış çalışma süresi, S1 esneyebilen harç demektir.", []),
        ("cift-yapistirma", "Çift taraflı yapıştırma", "Yapıştırıcının hem zemine hem karonun arkasına sürülmesi. Büyük ebatlarda karonun altında boşluk kalmasını önler.", []),
        ("cilali", "Cilalı yüzey", "Porselen karonun makineyle parlatılmış, ayna gibi yansıtan yüzeyi. Islakken kaygan olabilir; duvar ve kuru zemin içindir.", [("Damar Gece", "urun/damar-gece/")]),
        ("cimento-karo", "Çimento karo", "Pişirilmeden, renkli çimentonun preslenmesiyle yapılan geleneksel desenli zemin karosu. Bugün aynı görünümü seramik ve porselen desenli karolar verir.", [("Desenli karo", "malzeme/desenli-karo/")]),
        ("cini", "Çini", "Sıraltı ya da sırüstü tekniğiyle elde bezenen, Türk seramik geleneğinin duvar karosu ve kap türü. İznik ve Kütahya en bilinen merkezleridir.", []),
        ("derz", "Derz", "Yan yana gelen karolar arasında bırakılan boşluk ve onu dolduran malzeme. Ustalar fuga da der.", [("Derz rengi rehberi", "rehber/derz-rengi-nasil-secilir/")]),
        ("derz-dolgusu", "Derz dolgusu", "Derz boşluğunu dolduran harç. Çimento esaslı (CG) ve reaktif reçineli, yani epoksi (RG) türleri vardır (EN 13888).", [("Derz hesaplama", "derz-hesaplama/")]),
        ("dilatasyon", "Dilatasyon", "Geniş yüzeylerde ve duvar diplerinde bırakılan, yapının hareketini karşılayan esnek boşluk. Silikon ya da profille kapatılır.", []),
        ("dona-dayanim", "Dona dayanım", "Karonun donma ve çözülme döngüsünde çatlamadan kalabilmesi. Balkon, teras ve cephede beyan edilmiş olması gerekir.", []),
        ("dudak", "Dudak", "Yan yana iki karonun kenarları arasındaki yükseklik farkı. Büyük ebatta ve yarım kaydırmalı döşemede daha kolay oluşur.", []),
        ("emprenye", "Emprenye", "Gözenekli yüzeye emdirilen koruyucu. Pişmiş toprak ve doğal taşta gerekir, sırlı seramik ve porselende gerekmez.", [("Pişmiş toprak", "malzeme/pismis-toprak/")]),
        ("epoksi-derz", "Epoksi derz", "İki bileşenli reçine esaslı derz dolgusu. Su ve leke tutmaz; uygulaması hızlı ve deneyimli çalışma ister.", [("Çimento mu epoksi mi?", "rehber/derz-rengi-nasil-secilir/#malzeme")]),
        ("fayans", "Fayans", "Sırlı seramik karoya günlük dilde verilen ad; en çok duvar karosu için kullanılır. Adı İtalya'daki Faenza kentinden gelir.", [("Duvar seramiği", "malzeme/duvar-seramigi/")]),
        ("file", "File", "Mozaik parçalarını bir arada tutan ağ ve bu ağla birleşmiş tabaka. En yaygın ölçü 30×30 cm'dir.", [("Mozaik", "malzeme/mozaik/")]),
        ("fire", "Fire", "Kesim, kırık ve köşelerde artan karolar için hesaba eklenen pay. Düz döşemede %10, çapraz ve desenlide %15 alınır.", [("Fayans hesaplama", "fayans-hesaplama/")]),
        ("kalibre", "Kalibre", "Fırından çıkan karoların gerçek ölçüsüne göre ayrıldığı grup. Aynı yüzeyde tek kalibre kullanılmalıdır.", [("Kutu etiketi", "rehber/karo-olculeri/#kutu")]),
        ("kaymazlik", "Kaymazlık sınıfı", "Zeminin tutunmasını gösteren sınıf. Ayakkabıyla basılan alanda R9'dan R13'e, çıplak ayakta A, B ve C diye artar.", [("Islak alanlarda kaymazlık", "rehber/seramik-mi-porselen-mi/#kaymazlik")]),
        ("lapatto", "Lapatto", "Yarı parlak, kısmen cilalanmış porselen yüzey. Mat ile cilalı arasında durur.", []),
        ("mozaik", "Mozaik", "Kenarı genellikle 1–5 cm olan küçük parçaların file üzerinde birleştiği kaplama.", [("Mozaik modelleri", "malzeme/mozaik/")]),
        ("nominal", "Nominal ölçü", "Karonun adlandırıldığı yuvarlak ölçü. Üretim ölçüsü bundan birkaç milimetre küçük olabilir.", [("Karo ölçüleri", "rehber/karo-olculeri/")]),
        ("pei", "PEI sınıfı", "Sırlı karonun yüzey aşınmasına dayanımı; 0'dan 5'e kadar artar (EN ISO 10545-7). Konut zemini için genellikle PEI 3 ve üzeri seçilir.", [("PEI tablosu", "rehber/seramik-mi-porselen-mi/#pei")]),
        ("porselen", "Porselen karo", "Su emmesi %0,5 ve altında olan yoğun gövdeli karo. Zemin, ıslak alan ve dış mekân için uygundur.", [("Seramik mi porselen mi?", "rehber/seramik-mi-porselen-mi/")]),
        ("rektifiye", "Rektifiye", "Karonun kenarlarının pişirildikten sonra taşlanarak tam ölçüye getirilmesi. Yaklaşık 2 mm dar derze izin verir.", []),
        ("sir", "Sır", "Seramiğin üstünde eriyip camlaşan ince tabaka. Rengi ve parlaklığı verir, yüzeyi su geçirmez yapar.", []),
        ("siralti", "Sıraltı", "Desenin pişmiş ya da kurumuş gövdeye boyanıp üstünün saydam sırla kaplandığı teknik. İznik çinileri böyle yapılır.", []),
        ("su-emme", "Su emme", "Karonun ağırlığına oranla içine alabildiği su. Sınıflandırmanın temelidir: porselende %0,5 ve altı, duvar karosunda genellikle %10'un üzeri.", [("Su emme tablosu", "rehber/seramik-mi-porselen-mi/#su-emme")]),
        ("su-yalitimi", "Su yalıtımı", "Islak alanda karonun altına sürülen geçirimsiz tabaka. Karo ve derz tek başına yalıtım sayılmaz.", [("Banyo rehberi", "rehber/banyo-icin-karo-secimi/#yalitim")]),
        ("supurgelik", "Süpürgelik", "Zemin ile duvarın birleştiği çizgiyi ve hareket payını kapatan alçak şerit.", []),
        ("sasirtmali", "Şaşırtmalı döşeme", "Her sıranın bir öncekine göre yarım ya da üçte bir karo kaydırıldığı düzen.", [("Kaydırma oranı", "rehber/karo-doseme-sekilleri/#kaydirma")]),
        ("terrakota", "Terrakota", "Sırsız pişmiş toprak. Sıcak kiremit tonlu ve gözeneklidir.", [("Pişmiş toprak", "malzeme/pismis-toprak/")]),
        ("terrazzo", "Terrazzo", "Taş ve mermer kırıklarının çimento ya da reçineyle birleştirilip silindiği zemin. Türkiye'de mozaik zemin ya da karo mozaik diye de bilinir.", [("Terrazzo görünümlü porselen", "malzeme/terrazzo-gorunumlu-porselen/")]),
        ("ton", "Ton", "Aynı ürünün üretim partisine göre ayrılan renk grubu. Kutuların üstünde numarayla yazar; bir yüzeyde tek ton kullanılır.", []),
        ("zellige", "Zellige", "Fas geleneğinden gelen, elle kesilen sırlı küçük karo. Ton ve yüzey farkları karakterinin parçasıdır.", []),
    ],
    "sss": [
        ("Fuga ile derz aynı şey mi?", "Evet. Fuga, karo aralarındaki boşluğa ve onu dolduran malzemeye ustaların verdiği addır; Türkçe karşılığı derzdir."),
        ("Rektifiyeli karo ne demek?", "Kenarları pişirildikten sonra taşlanarak tam ölçüye getirilmiş karodur. Karolar birbirine çok yakın ölçüde olduğu için yaklaşık 2 mm dar derzle döşenebilir."),
    ],
}

# ——— Fayans hesaplama sayfası ———
HESAP = {
    "seo": "Fayans hesaplama: kaç kutu karo gerekir?",
    "baslik": "Fayans hesaplama",
    "aciklama": "Duvar ve zemin ölçülerini girin, kapı ve pencereleri düşün, fire payını ekleyin. Fayans hesaplama aracı kaç kutu karo almanız gerektiğini hemen gösterir.",
    "ozet": "Kaç kutu karo gerektiğini bulmak için önce kaplanacak alanı en × boy ile hesaplayın ve kapı, pencere gibi boşlukları çıkarın. Sonra düz döşemede %10, çapraz, balıksırtı ya da desenli döşemede %15 fire ekleyin. Son olarak sonucu bir kutunun kapladığı m²'ye bölün ve yukarı yuvarlayın.",
    "govde": """
<h2 id="formul">Formül ve örnek</h2>
<p><strong>Kutu sayısı = (Toplam alan − Boşluklar) × (1 + Fire oranı) ÷ Kutu m²</strong>, sonuç yukarı yuvarlanır.</p>
<p>Örnek: 3 m × 2,4 m bir duvar 7,20 m²'dir. 0,9 m × 2,1 m'lik kapı (1,89 m²) çıkarıldığında 5,31 m² kalır. %10 fire eklenince 5,84 m² olur. Kutusu 0,50 m² olan bir karodan 5,84 ÷ 0,50 = 11,68, yani <strong>12 kutu</strong> gerekir.</p>

<h2 id="banyo">Örnek: 2 × 2,4 m banyo</h2>
<p>Tavanı 2,40 m olan bu banyonun dört duvarı 21,12 m² eder. 0,9 × 2,1 m kapı düşülünce 19,23 m² kalır; zemin 4,80 m²'dir.</p>
<div class="tablo-kutu"><table>
<caption class="gizli">Örnek banyo için kutu hesabı</caption>
<thead><tr><th scope="col">Yüzey</th><th scope="col">Net alan</th><th scope="col">%10 fireyle</th><th scope="col">Karo</th><th scope="col">Kutu</th></tr></thead>
<tbody>
<tr><th scope="row">Duvarlar</th><td>19,23 m²</td><td>21,15 m²</td><td>10×10 cm, kutusu 0,50 m²</td><td><strong>43</strong></td></tr>
<tr><th scope="row">Zemin</th><td>4,80 m²</td><td>5,28 m²</td><td>40×40 cm, kutusu 1,28 m²</td><td><strong>5</strong></td></tr>
</tbody></table></div>

<h2 id="hazir">Hazır tablo: kaç m² için kaç kutu?</h2>
{tablo:kutu}
<p class="soluk">Değerlere %10 fire eklenmiş ve sonuç yukarı yuvarlanmıştır.</p>

<h2 id="fire">Fire payı ne kadar olmalı?</h2>
<div class="tablo-kutu"><table>
<caption class="gizli">Döşeme türüne göre önerilen fire payı</caption>
<thead><tr><th scope="col">Döşeme</th><th scope="col">Önerilen fire</th></tr></thead>
<tbody>
<tr><th scope="row">Geniş ve sade alanda düz döşeme</th><td>%5–10</td></tr>
<tr><th scope="row">Düz ya da şaşırtmalı döşeme</th><td>%10</td></tr>
<tr><th scope="row">Çapraz (45°) ya da balıksırtı</th><td>%15</td></tr>
<tr><th scope="row">Desenli karo (desen hizalanır)</th><td>%15</td></tr>
<tr><th scope="row">Küçük ve çok köşeli alanlar</th><td>%15 ve üzeri</td></tr>
</tbody></table></div>

<h2 id="parti">Hepsini aynı partiden alın</h2>
<p>Karolar üretim partisine göre ton ve kalibre (ölçü) bakımından küçük farklar gösterebilir. İhtiyacınızın tamamını tek seferde ve aynı partiden alın; kutuların üzerindeki parti ve ton bilgisinin aynı olmasına dikkat edin. İleride kırılan bir karoyu değiştirebilmek için bir kutu fazladan saklamanızı öneririz.</p>
""",
    "sss": [
        ("Fayans metrekaresi nasıl hesaplanır?", "Yüzeyin enini boyuyla çarpın, kapı ve pencere alanlarını çıkarın. 3 m eninde ve 2,4 m yüksekliğinde bir duvar 7,20 m² eder; 0,9 × 2,1 m kapı düşülünce 5,31 m² kalır."),
        ("Fire payı neden eklenir?", "Kesimler, kırılan karolar ve köşelerde oluşan artıklar için. Fire eklenmezse iş bitmeden malzeme tükenebilir ve sonradan alınan karo farklı bir üretim partisinden gelebilir."),
        ("Kutu sayısı neden yukarı yuvarlanır?", "Karolar kutu hâlinde satıldığı için hesaplanan değer küsuratlı çıksa bile bir üst tam sayıya yuvarlanır."),
        ("Sonradan karo eklersem renk farkı olur mu?", "Olabilir. Karolar üretim partisine göre ton ve kalibre farkı gösterebilir. Bu yüzden ihtiyacın tamamını aynı partiden almak ve onarım için bir kutu fazladan saklamak önerilir."),
    ],
}

# ——— Derz dolgusu hesaplama ———
DERZ_HESAP = {
    "slug": "derz-hesaplama",
    "ilk": "2026-12-22",
    "seo": "Derz dolgusu hesaplama: kaç kilo derz gerekir?",
    "baslik": "Derz dolgusu hesaplama",
    "aciklama": "Karo ebadını, kalınlığını ve derz genişliğini girin; kaç kilo derz dolgusu almanız gerektiğini fire payıyla birlikte görün.",
    "ozet": "Derz miktarını karolar arasındaki boşluğun hacmi belirler. 10×10 cm, 8 mm kalınlığında karo 3 mm derzle döşendiğinde 1 m² için yaklaşık 0,77 kg; 60×120 cm, 9 mm karo 2 mm derzle döşendiğinde yaklaşık 0,07 kg çimento esaslı derz gerekir. Sonuca %10 pay ekleyin.",
    "govde": """
<h2 id="formul">Formül</h2>
<p><strong>kg/m² = (A + B) ÷ (A × B) × kalınlık × derz genişliği × 1,6</strong></p>
<p>A ve B karonun eni ile boyu, bütün ölçüler milimetredir. 1,6 çimento esaslı derzin yaklaşık yoğunluğudur (kg/L); epoksi derzde benzer bir değer kullanılır. Kesin sarfiyat ürün föyünde yazar.</p>
<p>Örnek: 100 × 100 mm karo, 8 mm kalınlık, 3 mm derz. (100 + 100) ÷ (100 × 100) × 8 × 3 × 1,6 = 0,77 kg/m². 10 m² için 7,7 kg, %10 payla yaklaşık 8,5 kg eder.</p>

<h2 id="tablo">Yaygın ebatlar için derz sarfiyatı</h2>
{tablo:derz}
<p class="soluk">Pay eklenmemiş yaklaşık değerlerdir.</p>

<h2 id="etki">Sonucu ne değiştirir?</h2>
<ul>
<li><strong>Karo küçüldükçe</strong> derz çizgisi uzar. Mozaik, aynı alanda büyük karonun onlarca katı derz ister.</li>
<li><strong>Derz iki katına çıkarsa</strong> miktar da iki katına çıkar.</li>
<li><strong>Yapıştırıcı derze taşarsa</strong> boşluk azalır, renk bozulur. Fazla yapıştırıcıyı kurumadan temizleyin.</li>
</ul>

<h2 id="paket">Paket alırken</h2>
<p>Bütün paketleri aynı renk ve üretim partisinden alın. Suyla karılan çimento esaslı derz saklanmaz; bir seferde sürebileceğiniz kadar hazırlayın. Onarım için ağzı kapalı küçük bir paket ayırın.</p>
""",
    "sss": [
        ("10 m² fayans için kaç kilo derz gerekir?", "Ebada bağlıdır. 3 mm derzle 10×10 cm karoda %10 pay dahil yaklaşık 8,5 kg, 20×20 cm karoda 4,3 kg gerekir. 60×60 cm karoda 2 mm derzle yaklaşık 1,1 kg yeter."),
        ("Derz dolgusu miktarı neden karo kalınlığına bağlı?", "Derz, karonun yan yüzleri arasındaki boşluğu dolduğu için karo ne kadar kalınsa boşluk o kadar derindir ve o kadar çok malzeme alır."),
    ],
}

# ——— Mekânlar: ürünlerin birlikte kullanıldığı üç boyutlu sahneler (tamamlanmış proje değildir) ———
MEKANLAR = [
    {
        "slug": "mutfak",
        "isaret": {"kobalt-sir": (52, 36), "damar-beyaz": (63, 96)},  # görseldeki yeri: soldan %, üstten %
        "baslik": "Kobalt tezgah arası, beyaz mermer zemin",
        "mekan": "Mutfak",
        "alt": "Tezgah arası Kobalt Sır fayansla kaplı, zemini Damar Beyaz porselen, meşe çekmeceli mutfak",
        "metin": "Tezgah arasında Kobalt Sır'ın parlak ritmi, zeminde Damar Beyaz'ın sakin damarları. Açık derz küçük karoların ızgarasını çizer, meşe raf ve pirinç kulplar maviyi ısıtır.",
        "derz": "Duvarda 2–3 mm açık derz, zeminde karoyla aynı tonda 2 mm.",
        "ipucu": "Kobaltı yalnızca iki dolap arasında tutun; gözü tezgahta toplar, mutfağı küçültmez.",
        "urunler": ["kobalt-sir", "damar-beyaz"],
        "odada": ("kobalt-sir", "damar-beyaz"),  # canlı odaya yüklenen eş: duvar, zemin
    },
    {
        "slug": "banyo",
        "isaret": {"zumrut-sir": (76, 33), "micir-acik": (80, 86)},  # görseldeki yeri: soldan %, üstten %
        "baslik": "Dikey zümrüt, terrazzo zemin",
        "mekan": "Banyo",
        "alt": "Duş duvarı dikey döşenmiş Zümrüt Sır, zemini Mıcır Açık terrazzo görünümlü porselen banyo",
        "metin": "Duş duvarında dikey döşenmiş Zümrüt Sır tavanı yüksek gösterir. Zeminde Mıcır Açık'ın kırıkları yeşilin koyuluğunu dengeler; aynı terrazzo oturma çıkıntısına ve lavabo tezgahına devam eder.",
        "derz": "Duvarda açık gri 2–3 mm, zeminde 2–3 mm; duş içinde epoksi.",
        "ipucu": "Lavabo tarafını badana bırakmak koyu sırı hafifletir ve aynayı öne çıkarır.",
        "urunler": ["zumrut-sir", "micir-acik"],
        "odada": ("zumrut-sir", "micir-acik"),
    },
    {
        "slug": "giris",
        "isaret": {"pergel": (50, 88), "toprak": (25, 90)},  # görseldeki yeri: soldan %, üstten %
        "baslik": "Pergel halı, pişmiş toprak çerçeve",
        "mekan": "Giriş holü",
        "alt": "Ortasında Pergel desenli karo, çevresinde Toprak pişmiş toprak karo bulunan giriş holü",
        "metin": "Kapıdan girer girmez bir halı gibi: ortada Pergel, çevresinde Toprak karolardan sıcak bir çerçeve. İki karo da 20×20 cm olduğu için derzler hizada buluşur.",
        "derz": "Pergel'de zemin renginde 2 mm; çerçevede sıcak bej.",
        "ipucu": "Halıyı kapının ortasına göre hizalayın, kenarda en az bir tam sıra düz karo bırakın.",
        "urunler": ["pergel", "toprak"],
    },
    {
        "slug": "yasam",
        "isaret": {"traverten-kum": (44, 24), "antrasit": (82, 93)},  # görseldeki yeri: soldan %, üstten %
        "baslik": "Traverten duvar, antrasit zemin",
        "mekan": "Yaşam alanı",
        "alt": "Duvarı Traverten Kum, zemini Antrasit porselen karo kaplı yaşam alanı",
        "metin": "Duvarda Traverten Kum'un yatay katmanları, zeminde Antrasit'in koyu ve sakin yüzeyi. Büyük ebat sayesinde az derz; alçak mobilya duvarı bütün gösterir.",
        "derz": "Her iki yüzeyde karoyla aynı tonda 2 mm.",
        "ipucu": "Traverten görünümlü karoda çizgileri yatay tutun ve komşu karoları kuru dizerek akışı kontrol edin.",
        "urunler": ["traverten-kum", "antrasit"],
        "odada": ("traverten-kum", "antrasit"),
    },
]

# ——— Ürün sayfalarına özgü metinler ———
# ad: arama başlığında ve H1'in ikinci satırında geçen tür adı · esler: (ürün, neden) · sss: ürüne özel soru
URUN_EK = {
    "kobalt-sir": {
        "ad": "mavi duvar seramiği",
        "esler": [("damar-beyaz", "Zeminde beyaz mermer damarı kobaltın ritmini sakinleştirir."), ("kirec-sir", "Aynı seriden kırık beyaz; bant ya da dama düzeninde birlikte döşenir."), ("toprak", "Kiremit tonu maviyi ısıtır, Akdeniz mutfağı hissi verir.")],
        "sss": [("Kobalt Sır'da karodan karoya ton farkı kusur mu?", "Hayır. Sır her karoda biraz farklı kalınlıkta toplanır ve ton hafifçe değişir. Birkaç kutuyu açıp karoları karıştırarak dizerseniz geçişler duvara dengeli dağılır.")],
    },
    "zumrut-sir": {
        "ad": "yeşil duvar seramiği",
        "esler": [("micir-acik", "Açık terrazzo zemin koyu yeşili dengeler."), ("traverten-kum", "Kum tonu yeşilin yanında doğal ve sıcak durur."), ("kirec-sir", "Aynı seriden kırık beyazla yarım duvar düzeni kurulur.")],
        "sss": [("Zümrüt Sır dikey mi yatay mı döşenmeli?", "Dikey döşeme tavanı yüksek gösterir ve duşta iyi sonuç verir. Yatay şaşırtmalı döşeme klasik metro karo etkisi yaratır. İkisini de önizleyicide deneyebilirsiniz.")],
    },
    "kirec-sir": {
        "ad": "kırık beyaz duvar seramiği",
        "esler": [("pergel", "Duvar sakin kalır, desenli zemin öne çıkar."), ("kobalt-sir", "Aynı seriden kobaltla bant ya da dama düzeni kurulur."), ("micir-acik", "Terrazzo kırıkları beyaz duvara renk taşır.")],
        "sss": [("Kireç Sır saf beyaz mı?", "Hayır, kireç badanaya yakın sıcak bir kırık beyazdır. Saf beyaz armatür ve lavabonun yanında hafif krem görünür; numuneyi mekânın ışığında kontrol edin.")],
    },
    "damar-beyaz": {
        "ad": "mermer görünümlü porselen karo",
        "esler": [("kobalt-sir", "Tezgah arasındaki mavi sıra, zeminin damarıyla dengelenir."), ("antrasit", "Aynı ebatta açık ve koyu; giriş ile salonu ayırır."), ("zumrut-sir", "Banyoda yeşil duvar, mermer görünümlü zemin.")],
        "sss": [("Damar Beyaz'da damarlar karodan karoya devam eder mi?", "Baskı deseni karodan karoya değişir, birebir devam etmez. Döşemeden önce karoları kuru dizip damar yönlerini eşleştirirseniz geçişler doğal görünür.")],
    },
    "damar-gece": {
        "ad": "siyah mermer görünümlü karo",
        "esler": [("kirec-sir", "Kırık beyaz duvar siyah zemini yumuşatır."), ("damar-beyaz", "Duvarda açık, zeminde koyu mermer."), ("traverten-kum", "Kum tonu duvar, siyah zeminle sıcak bir kontrast kurar.")],
        "sss": [("Damar Gece banyo zemininde kullanılır mı?", "Önermeyiz. Cilalı yüzey ıslakken kaygan olabilir. Damar Gece'yi salon ve giriş gibi kuru zeminlerde kullanın, banyo zemini için mat bir porselen seçin.")],
    },
    "micir-acik": {
        "ad": "terrazzo görünümlü porselen karo",
        "esler": [("zumrut-sir", "Banyoda koyu yeşil duvarın altında açık bir zemin."), ("derin-mavi", "Mozaik duvarın mavisi kırıklarda tekrar eder."), ("beton-gri", "Aynı mekânda kırıklı ve düz gri alanları ayırır.")],
        "sss": [("Mıcır Açık hangi derz rengiyle döşenir?", "Zemin tonuna yakın açık gri derz karo sınırlarını gizler ve kırıkları tek yüzey gibi gösterir. Beyaz derz zeminde çabuk kirlenir.")],
    },
    "beton-gri": {
        "ad": "beton görünümlü porselen karo",
        "esler": [("kobalt-sir", "Gri zemin, parlak mavi duvarı öne çıkarır."), ("traverten-kum", "Soğuk gri ile sıcak kum tonu birbirini dengeler."), ("derin-mavi", "Gri zemin üstünde mavi mozaik niş.")],
        "sss": [("80×80 cm karo küçük odada olur mu?", "Olur. Büyük karo az derz demektir ve odayı sakin gösterir. Kenarlarda yarım karodan dar şerit kalıyorsa başlangıç çizgisini kaydırın.")],
    },
    "antrasit": {
        "ad": "antrasit porselen karo",
        "esler": [("traverten-kum", "Koyu zemin, açık traverten duvar."), ("damar-beyaz", "Aynı ebatta açık ve koyu iki alan."), ("kirec-sir", "Kırık beyaz sırlı duvar koyu zemini aydınlatır.")],
        "sss": [("Antrasit zemin toz gösterir mi?", "Koyu zeminde açık renkli toz ve su lekesi açık zemine göre daha çok fark edilir. Mat ve taneli yüzey, düz ve parlak siyaha göre bunu azaltır.")],
    },
    "traverten-kum": {
        "ad": "traverten görünümlü porselen karo",
        "esler": [("antrasit", "Açık duvar, koyu zemin."), ("zumrut-sir", "Kum tonu zemin, yeşil duvarın yanında doğal durur."), ("damar-gece", "Siyah mermer görünümlü zeminle güçlü bir kontrast.")],
        "sss": [("Traverten Kum emprenye ister mi?", "Hayır. Porselen gövde su emmez denecek kadar yoğundur; doğal travertendeki dolgu ve emprenye bakımı gerekmez.")],
    },
    "pergel": {
        "ad": "desenli seramik karo",
        "esler": [("toprak", "Aynı 20×20 cm ölçüyle çerçeve; derzler hizada buluşur."), ("kirec-sir", "Kırık beyaz duvar, deseni öne çıkarır."), ("antrasit", "Desenli alanı koyu ve düz bir zeminle çevreler.")],
        "sss": [("Pergel'de desen nasıl tamamlanır?", "Her karonun dört köşesinde birer çeyrek daire vardır. Dört karonun köşesi buluştuğunda tam daire oluşur. Bunun için karoları yönüne dikkat ederek düz döşeyin; şaşırtmalı döşeme deseni böler.")],
    },
    "derin-mavi": {
        "ad": "mavi seramik mozaik",
        "esler": [("micir-acik", "Terrazzo zemindeki mavi kırıklar mozaikle buluşur."), ("kirec-sir", "Mozaik nişin çevresinde sakin, kırık beyaz duvar."), ("beton-gri", "Gri zemin mavi tonları öne çıkarır.")],
        "sss": [("Derin Mavi duş zemininde kullanılır mı?", "Bu ürün duvar için önerilir. Parlak yüzeyi ıslakken kayabilir; duş zemininde kaymazlık sınıfı beyan edilmiş mat bir mozaik seçin.")],
    },
    "toprak": {
        "ad": "pişmiş toprak karo",
        "esler": [("pergel", "Desenli karonun çevresinde sıcak bir çerçeve."), ("kirec-sir", "Kireç tonlu duvarla Akdeniz mutfağı."), ("kobalt-sir", "Kiremit zemin, kobalt tezgah arası.")],
        "sss": [("Toprak döşendikten sonra ne yapılır?", "Yüzey tamamen kuruduktan sonra emprenye edilir; çoğu üründe derzden sonra ikinci bir kat uygulanır. Kullanıma göre emprenyeyi yenilemek gerekir, süre için ürün föyüne uyun.")],
    },
}

# ——— Odada deneyin ———
# Her ürünün örnek odadaki eşi: (duvar, zemin). Canlı oda bu eşle açılır, gorsel/odada.js görselleri bu eşlerle çeker.
ODADA = {
    "kobalt-sir": ("kobalt-sir", "damar-beyaz"),
    "zumrut-sir": ("zumrut-sir", "micir-acik"),
    "kirec-sir": ("kirec-sir", "micir-acik"),
    "damar-beyaz": ("damar-beyaz", "antrasit"),
    "damar-gece": ("traverten-kum", "damar-gece"),
    "micir-acik": ("derin-mavi", "micir-acik"),
    "beton-gri": ("kobalt-sir", "beton-gri"),
    "antrasit": ("kirec-sir", "antrasit"),
    "traverten-kum": ("traverten-kum", "traverten-kum"),
    "pergel": ("kirec-sir", "pergel"),
    "derin-mavi": ("derin-mavi", "beton-gri"),
    "toprak": ("kirec-sir", "toprak"),
}
ODA_ILK = "zumrut-sir"  # oda bu ürünün eşiyle açılır
ODA_GOSTERI = "kobalt-sir"  # anasayfada oda ekrana gelince bir kez bu eş döşenir

ODADA_DENE = {
    "baslik": "Banyo fayans tasarım aracı: karoyu odada deneyin",
    "h1": "Karoyu odada deneyin",
    "aciklama": "Duvar ve zemin karosunu canlı bir banyoda deneyin. Derz rengini ve döşemeyi değiştirin, odayı gün ışığında ve akşam görün. Ücretsiz, üyelik gerekmez.",
    "giris": "Duvara ya da zemine dokunun, karosunu seçin. Karolar gerçek ölçüsüyle döşenir, ışık gündüzden akşama döner.",
    "bakis": [
        ("Işığı akşama çekin", "Gündüz parlak sır pencereyi yansıtır, akşam lambaları. Koyu renkler lamba altında birkaç ton ağırlaşır; mat yüzeyler iki ışıkta da daha az değişir."),
        ("Derzi değiştirin", "Açık derz ızgarayı çizer, karoya yakın ton yüzeyi birleştirir. Aynı karoda iki derz, iki ayrı duvar gibi durur."),
        ("Yakınlaşın", "Uzaktan düz görünen yüzeyde yakından karonun tonu, damarı ve derz payı okunur. Kararı iki mesafeden bakarak verin."),
        ("Numuneyle bitirin", "Ekran, rengin son hâlini gösteremez. Seçiminizi daralttıktan sonra numuneyi kendi duvarınıza koyun, gündüz ve akşam bakın."),
    ],
    "sss": [
        ("Karolar gerçek ölçüsünde mi görünüyor?", "Evet. Odanın arka duvarı 4,20 m eninde ve 2,75 m yüksekliğindedir. Seçtiğiniz karo bu duvara ve zemine kendi ölçüsü ve derz payıyla döşenir; 10×10 cm karoda bir sıraya yaklaşık 41 karo sığar."),
        ("Kendi banyomun fotoğrafını kullanabilir miyim?", "Hayır, araç örnek bir banyoyla çalışır. Kendi duvarınız için ölçüyü alın; fayans hesaplama aracı kapıyı ve pencereyi düşüp kaç kutu gerektiğini hesaplar."),
        ("Ekrandaki renk karonun gerçek rengi mi?", "Yakındır ama aynısı değildir. Renk ekranın ayarına, karonun parlaklığına ve odanın ışığına göre değişir. Sipariş vermeden önce numune isteyin."),
        ("Seçimimi nasıl saklarım ya da paylaşırım?", "Seçiminiz sayfanın adresine yazılır. \"Bağlantıyı kopyala\" düğmesiyle adresi alın; açan kişi aynı odayı görür. \"Görseli indir\" düğmesi odanın o anki hâlini resim olarak kaydeder."),
        ("Araç ücretli mi, üyelik gerekiyor mu?", "Ücretsizdir ve üyelik gerekmez. Oda tarayıcınızda çizilir, seçimleriniz bir sunucuya gönderilmez."),
    ],
}

# ——— Genel SSS ———
GENEL_SSS = [
    ("Ürün ve seçim", [
        ("Fayans ile seramik aynı şey mi?", "Günlük dilde çoğu zaman evet. Fayans sırlı duvar karosunun yaygın adıdır; seramik ise duvar ve yer karolarının tamamını kapsayan daha geniş bir terimdir. Teknik belgelerde ayrım su emme oranına göre yapılır."),
        ("Seramik ile porselen karo arasındaki fark nedir?", "Temel fark su emme oranıdır. Porselen karo %0,5 ve altında su emer; yoğun gövdesi sayesinde zemin, ıslak alan ve dış mekân için uygundur. Duvar seramiği daha gözenekli ve hafiftir; iç mekân duvarlarında ve canlı sırlar istenen yüzeylerde kullanılır."),
        ("Banyo zemininde hangi karoyu kullanmalıyım?", "Kaymazlık sınıfı R10 ve üzeri, mat yüzeyli porselen karo. Parlak ve cilalı yüzeyler ıslakken kaygan olabilir."),
        ("Ürünleri görmeden nasıl karar verebilirim?", "Ürün sayfalarındaki döşeme önizleyicide derz rengini, derz genişliğini ve döşeme düzenini deneyebilirsiniz. Karoyu odada deneyin sayfası ise seçtiğiniz karoyu gerçek ölçüsüyle bir banyoya döşer; odayı gün ışığında ve akşam görürsünüz. Kesin karar için numune isteyin; rengi mekânın kendi ışığında görün."),
        ("Sitedeki görseller fotoğraf mı?", "Hayır. Ürün ve mekân görselleri üç boyutlu görselleştirmedir; karolar gerçek ölçüleriyle döşenmiştir. Ekran ayarları rengi değiştirebilir, son karar için numuneye bakın."),
    ]),
    ("Hesaplama", [
        ("Kaç kutu karo almalıyım?", "Alanı en × boy ile hesaplayın, boşlukları çıkarın, düz döşemede %10, çapraz ya da desenli döşemede %15 fire ekleyin ve kutu m²'sine bölüp yukarı yuvarlayın. Fayans hesaplama aracı bunu sizin için yapar."),
        ("1 m² için kaç adet fayans gerekir?", "10.000'i karonun santimetre cinsinden en × boy çarpımına bölün. 10×10 cm karodan 100, 20×20 cm karodan 25, 60×120 cm karodan 1,39 adet gider."),
        ("Aynı üründen sonradan ek alırsam renk farkı olur mu?", "Karolar üretim partisine göre ton ve kalibre farkı gösterebilir. İhtiyacın tamamını aynı partiden almak ve onarım için bir kutu fazladan saklamak önerilir."),
    ]),
    ("Sipariş ve teslimat", [
        ("Nasıl sipariş verebilirim?", "Sitede online satış yok; siparişler teklifle ilerler. Ürün sayfasında kutu sayısını hesaplayın ve \"Bize ulaşın\" düğmesine basın: ürün, ebat ve kutu sayısı iletişim formuna kendiliğinden eklenir. Formu gönderdiğinizde size fiyat teklifiyle dönüyoruz; teklifi onayladığınızda ödeme ve teslimat ayrıntılarını paylaşıyoruz."),
        ("Fiyatlar neden sitede yazmıyor?", "Fiyat; ürüne, ebada ve kutu sayısına göre teklifle verilir. Ürün sayfasındaki hesabı yapıp formu gönderdiğinizde miktar teklife hazır olur."),
        ("Teslimat ne kadar sürer?", "Stoktaki ürünlerde teslimat süresi {teslimat_suresi} iş günüdür. Ayrıntılar için teslimat sayfasına bakın."),
        ("Artan kutuları iade edebilir miyim?", "Açılmamış ve hasarsız kutular için iade koşulları: {iade_kosullari}. Ayrıntılar için iade ve değişim sayfasına bakın."),
    ]),
]

FIYATSIZ_SORU = "Fiyatlar neden sitede yazmıyor?"  # urunler.json'a fiyat girilince gösterilmez

# Anasayfada gösterilen sorular (GENEL_SSS'teki başlıklar)
ANA_SORULAR = ["Fayans ile seramik aynı şey mi?", "Banyo zemininde hangi karoyu kullanmalıyım?", "Kaç kutu karo almalıyım?", "Ürünleri görmeden nasıl karar verebilirim?", "Nasıl sipariş verebilirim?"]
