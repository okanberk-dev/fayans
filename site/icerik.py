# -*- coding: utf-8 -*-
"""Sırlı Seramik site içeriği: malzeme sayfaları, rehberler, kurumsal sayfalar.

Metinler özgündür. Köşeli parantezli ifadeler ([İADE SÜRESİ] gibi) firmaya özel
bilgilerdir; doldurulana kadar sayfada görünür, JSON-LD'ye eklenmez.
"""

YAYIN = "2026-12-10"

# ——— Malzeme (kategori) sayfaları ———
KATEGORILER = [
    {
        "slug": "duvar-seramigi",
        "ad": "Duvar seramiği",
        "doku": "kobalt-sir",
        "tanim": "Duvar seramiği, gözenekli gövdeli ve sırlı yüzeyli, iç mekân duvarları için üretilen hafif karodur.",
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
            ("Duvar seramiği zemine döşenir mi?", "Önerilmez. Duvar seramikleri gözenekli gövdeleri ve sırlarıyla yürüme yükü ve aşınma için tasarlanmamıştır. Zemin için porselen karo seçin."),
            ("Parlak sırlı karo mutfakta leke tutar mı?", "Sırlı yüzey su ve leke geçirmez, silinerek temizlenir. Tezgah arasında en hassas bölge derzdir; leke tutmayan epoksi derz tercih edilebilir."),
        ],
    },
    {
        "slug": "mermer-gorunumlu-porselen",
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
        "baslik": "Seramik mi porselen mi? Farkları ve hangisi nerede kullanılır",
        "kisa_baslik": "Seramik mi porselen mi?",
        "aciklama": "Seramik ile porselen karo arasındaki fark su emme oranından gelir. Zemin, banyo, mutfak ve dış mekân için hangisinin uygun olduğunu tablolarla anlatıyoruz.",
        "ozet": "Zeminde, ıslak alanlarda ve dış mekânda porselen karo; iç mekân duvarlarında, özellikle renkli ve parlak sır istenen yüzeylerde duvar seramiği seçin. İkisini ayıran temel ölçü su emme oranıdır: porselen karoda %0,5 ve altındadır, duvar seramiğinde genellikle %10'un üzerindedir.",
        "doku": "damar-beyaz",
        "ilgili": ["kobalt-sir", "damar-beyaz", "beton-gri", "traverten-kum"],
        "govde": """
<h2 id="su-emme">Temel fark: su emme oranı</h2>
<p>Seramik karolar kil, kuvars ve feldspatın şekillendirilip pişirilmesiyle üretilir. Hammadde karışımı ve pişirme sıcaklığı değiştikçe karonun gövdesi yoğunlaşır ve içine aldığı su azalır. Uluslararası sınıflandırma (EN 14411 ve ISO 13006) karoları bu yüzden önce su emme oranına göre gruplar.</p>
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
<p>Kaymazlık, eğik düzlem testiyle R9'dan R13'e kadar sınıflanır (DIN 51130); sayı büyüdükçe tutunma artar. Konut banyolarının zemininde genellikle R10 ve üzeri tercih edilir. Havuz kenarı gibi çıplak ayakla basılan ıslak alanlar için ayrıca A, B ve C sınıfları (DIN 51097) kullanılır. Cilalı yüzeyler ıslakken kaygan olabileceğinden ıslak zeminlerde mat yüzey seçin.</p>
""",
        "sss": [
            ("Porselen karo duvara döşenir mi?", "Evet. Porselen karo duvarda da kullanılır; özellikle zeminle aynı karonun duvara devam etmesi istenen banyolarda tercih edilir. Ağırlığı nedeniyle büyük ebatlarda uygun yapıştırıcı ve çift taraflı sürme gerekir."),
            ("Duvar seramiği zemine döşenir mi?", "Önerilmez. Duvar seramikleri gözenekli gövdeleri ve sırlarıyla yürüme yükü ve aşınma için tasarlanmamıştır; zeminde çatlayabilir ya da sırrı aşınabilir."),
            ("Porselen karo dış mekânda kullanılır mı?", "Su emmesi çok düşük olduğu için porselen karo dış mekâna en uygun karo türüdür. Yine de ürünün dona dayanıklı olduğunun beyan edilmesine ve kaymazlık sınıfına bakın."),
        ],
    },
    {
        "slug": "derz-rengi-nasil-secilir",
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
<p>Banyo duvarı yürüme yükü taşımadığı için parlak ve renkli duvar seramiklerinin en iyi değerlendirildiği yerdir. Parlak sır suyu ve sabun kalıntısını tutmaz, kolay silinir. Duş arkasında koyu, lavabo tarafında açık bir karo kullanmak küçük banyolarda derinlik algısı yaratır.</p>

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
]

# ——— Fayans hesaplama sayfası ———
HESAP = {
    "baslik": "Fayans hesaplama: Kaç kutu karo lazım?",
    "aciklama": "Duvar ve zemin ölçülerini girin, kapı ve pencereleri düşün, fire payını ekleyin. Fayans hesaplama aracı kaç kutu karo almanız gerektiğini hemen gösterir.",
    "ozet": "Kaç kutu karo gerektiğini bulmak için önce kaplanacak alanı en × boy ile hesaplayın ve kapı, pencere gibi boşlukları çıkarın. Sonra düz döşemede %10, çapraz, balıksırtı ya da desenli döşemede %15 fire ekleyin. Son olarak sonucu bir kutunun kapladığı m²'ye bölün ve yukarı yuvarlayın.",
    "govde": """
<h2 id="formul">Formül ve örnek</h2>
<p><strong>Kutu sayısı = (Toplam alan − Boşluklar) × (1 + Fire oranı) ÷ Kutu m²</strong>, sonuç yukarı yuvarlanır.</p>
<p>Örnek: 3 m × 2,4 m bir duvar 7,20 m²'dir. 0,9 m × 2,1 m'lik kapı (1,89 m²) çıkarıldığında 5,31 m² kalır. %10 fire eklenince 5,84 m² olur. Kutusu 0,50 m² olan bir karodan 5,84 ÷ 0,50 = 11,68, yani <strong>12 kutu</strong> gerekir.</p>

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
        ("Fire payı neden eklenir?", "Kesimler, kırılan karolar ve köşelerde oluşan artıklar için. Fire eklenmezse iş bitmeden malzeme tükenebilir ve sonradan alınan karo farklı bir üretim partisinden gelebilir."),
        ("Kutu sayısı neden yukarı yuvarlanır?", "Karolar kutu hâlinde satıldığı için hesaplanan değer küsuratlı çıksa bile bir üst tam sayıya yuvarlanır."),
        ("Sonradan karo eklersem renk farkı olur mu?", "Olabilir. Karolar üretim partisine göre ton ve kalibre farkı gösterebilir. Bu yüzden ihtiyacın tamamını aynı partiden almak ve onarım için bir kutu fazladan saklamak önerilir."),
    ],
}

# ——— İlham: uygulama fikirleri (tamamlanmış proje değildir) ———
ILHAM = [
    {
        "baslik": "Kobalt ve beyaz mermer",
        "mekan": "Mutfak",
        "metin": "Tezgah arasında Kobalt Sır'ın parlak ritmi, zeminde Damar Beyaz'ın sakin damarları. Beyaz derz, küçük karoların ızgarasını grafik bir desene çevirir.",
        "urunler": ["kobalt-sir", "damar-beyaz"],
    },
    {
        "baslik": "Zümrüt ve terrazzo",
        "mekan": "Banyo",
        "metin": "Duş duvarında dikey döşenmiş Zümrüt Sır tavanı yüksek gösterir. Zeminde Mıcır Açık'ın kırıkları yeşilin tonlarını yumuşatır.",
        "urunler": ["zumrut-sir", "micir-acik"],
    },
    {
        "baslik": "Pergel ve pişmiş toprak",
        "mekan": "Giriş holü",
        "metin": "Kapıdan girer girmez bir halı gibi: ortada Pergel deseni, çevresinde Toprak karolardan sıcak bir çerçeve.",
        "urunler": ["pergel", "toprak"],
    },
    {
        "baslik": "Traverten ve antrasit",
        "mekan": "Yaşam alanı",
        "metin": "Duvarda Traverten Kum'un yatay katmanları, zeminde Antrasit'in koyu ve sakin yüzeyi. Büyük ebatlar sayesinde az derz, geniş bir bütün.",
        "urunler": ["traverten-kum", "antrasit"],
    },
]

# ——— Genel SSS ———
GENEL_SSS = [
    ("Ürün ve seçim", [
        ("Seramik ile porselen karo arasındaki fark nedir?", "Temel fark su emme oranıdır. Porselen karo %0,5 ve altında su emer; yoğun gövdesi sayesinde zemin, ıslak alan ve dış mekân için uygundur. Duvar seramiği daha gözenekli ve hafiftir; iç mekân duvarlarında ve canlı sırlar istenen yüzeylerde kullanılır."),
        ("Banyo zemininde hangi karoyu kullanmalıyım?", "Kaymazlık sınıfı R10 ve üzeri, mat yüzeyli porselen karo. Parlak ve cilalı yüzeyler ıslakken kaygan olabilir."),
        ("Ürünleri görmeden nasıl karar verebilirim?", "Ürün sayfalarındaki döşeme önizleyicide derz rengini, derz genişliğini ve döşeme düzenini deneyebilirsiniz. Kesin karar için numune isteyebilir ya da showroom'a uğrayabilirsiniz."),
    ]),
    ("Hesaplama", [
        ("Kaç kutu karo almalıyım?", "Alanı en × boy ile hesaplayın, boşlukları çıkarın, düz döşemede %10, çapraz ya da desenli döşemede %15 fire ekleyin ve kutu m²'sine bölüp yukarı yuvarlayın. Fayans hesaplama aracı bunu sizin için yapar."),
        ("Aynı üründen sonradan ek alırsam renk farkı olur mu?", "Karolar üretim partisine göre ton ve kalibre farkı gösterebilir. İhtiyacın tamamını aynı partiden almak ve onarım için bir kutu fazladan saklamak önerilir."),
    ]),
    ("Sipariş ve teslimat", [
        ("Nasıl sipariş verebilirim?", "Sitede online satış yok; siparişler teklifle ilerler. Ürün sayfasında kutu sayısını hesaplayın ve \"Bize ulaşın\" düğmesine basın: ürün, ebat ve kutu sayısı iletişim formuna kendiliğinden eklenir. Formu gönderdiğinizde size fiyat teklifiyle dönüyoruz; teklifi onayladığınızda ödeme ve teslimat ayrıntılarını paylaşıyoruz."),
        ("Teslimat ne kadar sürer?", "Stoktaki ürünlerde teslimat süresi [TESLİMAT SÜRESİ] iş günüdür. Ayrıntılar için teslimat sayfasına bakın."),
        ("Artan kutuları iade edebilir miyim?", "Açılmamış ve hasarsız kutular için iade koşulları: [İADE KOŞULLARI]. Ayrıntılar için iade ve değişim sayfasına bakın."),
    ]),
]
