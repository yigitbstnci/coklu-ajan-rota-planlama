# Harita ve ajan tohumlarını ayrı kullanmak

[Geliştirme raporu](gelistirme-raporu.md) · [Harita örnekleri](haritalar.svg) · [Geçit karşılaştırması](sonuclar.md) · [Deney koşulları](../deneyler.md#d-009--geometri-deneyi)

## Tek senaryo

```python
from mapf.generation import generate_scenario

s = generate_scenario("warehouse", agent_count=20, map_seed=42, agent_seed=105)
print(s.id, s.generator["geometry_sha256"])
```

Harita ve yerleşim için iki ayrı yerel rastgele sayı üreteci kullanılır. Harita ailesi, boyutlar, ayarlar ve map_seed sabitken ajan sayısı veya agent_seed değişse bile ızgara sabit kalır. Ajanlar serbest hücre listesinden örneklendiği için farklı haritalarda aynı agent_seed her zaman aynı koordinatları vermez. G-031'de bu farkı önlemek için geçit deneyinde sol ve sağ kenardan sekizer ortak sütun seçtik. Aynı ajan sayısı ve ajan tohumunda altı haritanın tüm başlangıç ve hedefleri birebir eşleşir.

Eski `generate_scenario("random", 8, 11)` çağrısı sürüm 1.0.0 ile önceki dosyaları korur. İki tohumlu sürüm 2.0.0 için ikisi de negatif olmayan tam sayı olmalıdır. Eski seed ile karıştırılamaz. Harita kimliği iki tohumu ve üretim ayarlarının özetini içerir. Gerçek geometrileri karşılaştırmak için geometry_sha256 kullanın. Farklı tohumlar aynı geometriyi üretebilir.

## Parametreler

Ortak boyutlar width ve height en az 5, varsayılan 32. Her ailede başlangıçlar ve hedefler ayrık seçilir. Serbest alanın bağlı olması çok ajanlı çözüm garantisi vermez.

| Aile | Ayarlar | Üretim |
|---|---|---|
| random | obstacle_ratio, clustering | Oran verilmezse %10, %20 veya %30 seçilir. Bağlı serbest alan, rastgele öncelikli komşulardan büyür. 0–1 arası kümelenme arttıkça merkezlere yakın hücreler daha geç açılır. Sıfırda bile bağlantı koşulu nedeniyle bağımsız engel örneklemesi beklenmemeli. |
| warehouse | shelf_width, shelf_height, aisle_width | Raf genişliği, yüksekliği, koridor genişliği ve sığan boşluk içindeki konum rastgele seçilir. Raf başlangıçları kayıtta saklanır. |
| bottleneck | wall_x, door_y, corridor_length, door_count, placement_width | wall_x duvarın ilk sütunudur. Uzunluk duvar kalınlığıdır. Tek geçitte door_y seçilebilir. Çoklu geçitte bağımsız satırlar aralarında en az bir duvar hücresi olacak şekilde örneklenir. placement_width ajanların seçileceği iki dış bandın genişliğidir. |
| maze | braid | Derinlik öncelikli kazıyla labirent oluşturulur. 0–1 arasındaki braid, çıkmazlarda ek bağlantı açma olasılığıdır. dead_ends gerçekleşen çıkmaz sayısıdır. |
| multi_room | room_count, connections | Dikdörtgen odalar yatay veya dikey bölünür. Yeni duvarlar önceki geçitleri kapatmaz. Her bölmede connections kadar açıklık bırakılır. Oda sınırları ve geçitler kaydedilir. |

Uygun alan, oda veya yerleşim kapasitesi yoksa üretim hata verir. Aynı tohum yerine sessizce başka bir tohum denenmez.

## Toplu üretim

Depo kökünden henüz bulunmayan bir çıktı dizini verin. Komutlar JSON senaryolarını ve SHA-256 özetlerini taşıyan manifest.json dosyasını oluşturur. G-018'in sabit ana matrisine dosya eklemez.

```sh
python -m scripts.generate_layouts all deney-ciktilari/ornek --map-seeds 42 43 44 --agent-seeds 101 102 103 --counts 12 16 20
python -m scripts.generate_layouts bottleneck deney-ciktilari/iki-gecit --map-seeds 42 --agent-seeds 101 --counts 20 --options '{"wall_x":14,"corridor_length":5,"door_count":2,"placement_width":8}'
python -m scripts.layout_atlas > deney-ciktilari/atlas.svg
```

[135 senaryonun manifesti](kanit/manifest.json) ilk komutun çıktısıdır. Görselde üstte her satır ayrı bir aile, her sütun ayrı bir harita tohumudur. Son satırda depo sabit tutulur.

![Beş harita ailesi ve sabit depoda değişen robotlar](haritalar.svg)

## Uzun ve paralel koridorlarda çizelgeleme

G-030'un tek kapı hesabı artık iki açık oda arasındaki bir ila dört paralel, birbirine bitişik olmayan tek sıra geçit için de çalışır. Geometri harita hücrelerinden okunur. Her robotun hedefi karşı odada olmalıdır. Karmaşık duvarlarda veya desteklenmeyen boyutlarda genel CBS'ye geçilir.

Uzunluğu L olan koridorda zaman, robotun karşı odaya ilk başarılı geçişinde koridorun giriş hücresine geldiği andır. Aynı yöndeki girişler en az bir adım aralıklıdır. Ters yöndeki robotlar içeride birbirini geçemez. İlk robot en erken t + L anında çıkışın dışındaki hücrededir. Karşıdan bu hücreyi kullanıp giriş yapacak robot aynı anda yer değiştiremez ve bir sonraki adım için aynı çıkış hücresinde bekleyemez. Ters yönde ilk giriş bu yüzden en erken t + L + 2 anıdır. L = 1 ile eski üç adım kuralı elde edilir.

Her koridorda yön kuyrukları [G-030'daki dinamik programlama](../g-030/arastirma.md) ile çözülür. Birden fazla koridorda her ajanın geçit seçimini dal-sınır araması yapar. Kısmi atamanın alt sınırı, atanmış kuyrukların en düşük maliyetleri ile kalan robotların bağımsız en ucuz geçişlerinin toplamıdır. Atanmış kuyruklardan sonradan eklenen robotları çıkarmak önceki geçişleri geçersiz kılmaz. Bu nedenle kalan robotların beklemesini yok saymak iyimser bir sınır verir. En iyi tam atamayı iyileştiremeyecek dallar elenir.

Atama araması 10.000 durum veya süre sınırında kesilirse geçici sonuç alt sınır sayılmaz. Atama bitince CBS, eş maliyetli yerel takasları da deneyerek oda içi rotaları doğrular. Yalnız alt sınıra eşit çözümler hızlı aşamada kabul edilir. Diğerlerinde kalan süreyle genel CBS çalışır. Bu arama üst sınırları ve geçit tipleri tüm haritalarda hızlanma garantisi vermez.
