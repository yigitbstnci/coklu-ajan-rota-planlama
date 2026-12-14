# Teknik Tasarım

Bu belge [G-002 problem kurallarını](hafta-06/g-002-problem-kurallari.md), [G-003 veri sözleşmesini](hafta-06/g-003-veri-sozlesmeleri.md), [G-005 deney planını](hafta-06/g-005-deney-plani.md) ve [G-007 algoritma araştırmasını](hafta-06/g-007-algoritmalar.md) birleştirir. [proje.docx](../proje.docx) başlangıç kaynağıdır. Kararların durumu ve gerekçesi [karar kaydında](kararlar.md), ekip onayı ve uygulama durumu [görev panosunda](is-takibi.md) tutulur.

## Amaç

İki boyutlu bir ızgarada robotlar için çatışmasız rotalar üretmek ve ortak uzay-zaman A* kullanan Öncelikli Planlama (PP) ile Çatışma Tabanlı Arama (CBS) yöntemlerini aynı senaryolarda karşılaştırmak.

## Hareket, hedef ve maliyet

- **Hedef davranışı (K-005, kabul edildi — #30).** Ajan hedefe erken uğrayabilir ve oradan ayrılabilir. Rotasını bitirdiği son varışından itibaren hedefte kalır ve hücreyi işgal eder. PP, önceden planladığı rotaları yeniden planlamaz ve onların bitişlerini kalıcı olarak rezerve eder. CBS, hedefte bekleyen ajanla olan çatışmayı da görür ve ilgili dalda yeniden planlama yapabilir.
- **Zaman ve takip (K-007, kabul edildi — #30).** `t=0` başlangıç konumudur. Tüm ajanlar aynı anda birer eylem yapar. Bir eylem `t → t+1` aralığında dört komşudan birine geçmek veya beklemektir. Engeller ve harita dışı hücreler geçilemez. Aynı anda aynı hücrede bulunma ve aynı adımda karşılıklı yer değiştirme yasaktır. Bir ajanın o adımda boşalttığı hücreyi diğerinin kullanması serbesttir. Plan adımları ile planlama süresi (saniye) ayrı ölçülür.
- **Amaç ve ölçüm (K-007, kabul edildi — #30).** Ajan maliyeti `C_i`, hedefe son kez vardığı ve oradan artık ayrılmadığı zaman adımıdır. O ana kadarki hareketler ve beklemeler birer maliyettir. Kalıcı varıştan sonraki bekleme maliyete eklenmez. Birincil amaç `SoC = Σ C_i`, ikincil raporlama metriği `makespan = max C_i` olur. [S-001](hafta-06/ortak-senaryo.md) için geçerli beklemeli rotada varışlar 5 ve 4, **SoC 9, makespan 5**.

## Kısıtların zamanı ve arama ufku

- **R8 (K-006, sınır düzeltmesi).** Düğüm kısıtı `(ajan, hücre, t)`, `path[t]` için geçerlidir. Kenar kısıtı `(ajan, kaynak, hedef, t)`, `path[t] → path[t+1]` geçişini yasaklar ve kalkış zamanıyla indekslenir. A* başlangıç düğümünü de `t=0` kısıtlarına karşı kontrol eder.
- `T_son = last_block_time(hedef)`, o ajan için hedefteki en geç düğüm yasağı veya rezervasyon zamanıdır. Yasak `T_son` anını kapsar. Hedef testi `konum == hedef` ve **`t > T_son`** ister. Kısıt yoksa `T_son = -1`, kalıcı rezervasyon varsa `T_son = ∞` olur. Kalıcı rezervasyon `t_park` dahil sonrasını kapatır.
- **R13 (K-007, kabul edildi — #30).** Her iki yöntem aynı varsayılan alt seviye ufkunu kullanır. `T_max = constraints.max_time() + serbest_hücre_sayısı`; yalnızca `t ≤ T_max` durumları aranır. `max_time()` hedefe özel değildir. Boş tabloda 0, aksi hâlde tüm düğüm zamanlarının, kenar yasaklarının varış adımlarının (`t+1`) ve kalıcı rezervasyon başlangıçlarının en büyüğüdür. Sonlu bir değerdir. Alt seviye arama ufkunda yol bulamazsa `YOL_YOK`, duvar saati sınırına ulaşırsa `ZAMAN_ASIMI` döner. `YOL_YOK` çok ajanlı senaryonun çözümsüzlüğünü kanıtlamaz.

## Veri ve bileşen sözleşmeleri

[G-003](hafta-06/g-003-veri-sozlesmeleri.md) ayrıntılı imzaları ve JSON örneğini tutar. Harita biçimi ve arayüzler K-008 ([#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30)) ile kabul edildi.

| Bileşen | Ortak biçim |
| --- | --- |
| Senaryo ve harita | `scenarios/` altında JSON. `grid` içinde `width`, `height` ve `rows` (`#` engel, `.` serbest). Hücre kodda `(x, y)`, JSON'da `[x, y]`. Sol üst `(0,0)`, x sağa ve y aşağı artar. Erişim `rows[y][x]`. Ajan kimliği tamsayı, başlangıç ve hedef ayrı alanlardır. Üretilen senaryolarda üretici, sürüm, parametreler ve tohum saklanır. |
| Girdi denetimi | `check_scenario(scenario)` G-002'nin V1–V3 koşullarını denetler. Girdi geçerliyse planlayıcı çalışır. |
| Rota ve plan | Rota `path[0]=start` ile başlar ve hedefte biter. İndeks zamandır. Bekleme aynı hücrenin tekrarıdır. Plan, ajan kimliğini rotasına eşler. Planlayıcı kalıcı varıştan sonraki gereksiz hedef beklemelerini kırpar. |
| Ortak A* | `ConstraintTable` düğüm ve yönlü kenar yasaklarını, `last_block_time(cell)` ve `max_time()` değerlerini sağlar. PP önceki rotaların düğümlerini, ters kenar geçişlerini ve kalıcı parkı rezerve eder. CBS dal başına yalnızca ilgili ajana kısıt ekler. A* sonucu durum, varsa rota, üretilen ve genişletilen düğüm sayılarını taşır. |
| Planlayıcı | `plan(scenario, time_limit_s, options) -> PlannerResult`. Sonuç durum, varsa plan, sayaçlar ve yönteme özgü bilgileri içerir. |
| Bağımsız doğrulayıcı | `validate(scenario, plan) -> ValidationReport`. Planlayıcı kodunu içe aktarmadan başlangıç/hedef, hücre, hareket ve çatışmaları denetler. Kısa rotaları en uzun rotanın sonuna kadar hedefte varsayar. `valid`, `violations`, `soc` ve `makespan` döndürür. Maliyetleri rota üzerinden yeniden hesaplar ve yalnızca geçerli plan için verir. |

## Koşu sonucu ve ölçümler

- **Sonuç sözleşmesi (K-009).** Çalıştırıcı, planı ancak bağımsız doğrulamadan geçerse `COZULDU`, ihlal varsa `GECERSIZ_CIKTI` olarak raporlar. Plansız koşuda planlayıcının `ZAMAN_ASIMI` veya `COZUM_BULUNAMADI` durumu korunur. Geçersiz girdi `GECERSIZ_SENARYO`, beklenmeyen hata `HATA` olur. `known_unsolvable` kanıta dayalı ayrı bir senaryo alanıdır. Maliyetler doğrulanmış plan yoksa boş kalır.
- **Sayaç sözleşmesi (K-009).** `low_level_expanded`, tüm A* çağrılarında komşuları üretilen düğümleri toplar. `high_level_nodes`, CBS kuyruğundan çıkarılıp çatışmayı çözmek için dallandırılan düğümleri sayar. Çatışmasız son çözüm düğümü sayılmaz. Üretilen CT düğümleri izlenirse ayrı sayaç kullanılır. PP için üst seviye ölçümü uygulanamaz.
- **Deneyler.** Protokolün ve raporlama koşullarının asıl kaydı [G-005 deney planıdır](hafta-06/g-005-deney-plani.md). [Deney kayıtları](deneyler.md) uygulama ve koşu kanıtlarını izler.

## Uygulama durumu — G-008

[PR #8](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/8) ile `mapf/core/grid.py` ve `mapf/core/scenario.py` ana dala alındı. JSON'daki diziler içeride değiştirilemez tuple olarak tutulur. G-003'te önerilen `blocked` dizisi yerine engel sorgusu doğrudan `rows[y][x]` üzerinden `is_free` ile yapılır; NumPy bağımlılığı yoktur. Bu iç temsil, kabul edilen harita/koordinat sözleşmesini korur. `load_scenario` yapı hatalarını `ScenarioFormatError` ile, `check_scenario` V1–V3 ve kimlik ihlallerini hata listesiyle bildirir. Geçerli girdi çok ajanlı çözüm garantisi değildir. Doğrulanmış test komutları README'dedir.

## Uygulama durumu — G-009

[PR #9](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/9) ile `mapf/validate.py` ana dala alındı. Doğrulayıcı çekirdek veri tiplerini kullanır, hareketleri ve çatışmaları denetler ve geçerli planın maliyetini rotadan hesaplar. Plan JSON'u ile doğrudan doğrulama çağrısının hata davranışı ve rapor alanları [G-003'te](hafta-06/g-003-veri-sozlesmeleri.md#bağımsız-doğrulayıcı) tanımlanır.

## Uygulama durumu — G-010

[PR #10](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/10) dört senaryo dosyasını ve `tests/oracle.py` referans çözücüsünü ana dala aldı. Referans çözücü küçük senaryolarda bütün ajanların ortak durumlarını Dijkstra ile tarar ve bağımsız doğrulayıcıyla karşılaştırılır. Hedefte başlayan ajan `t=0`'da kalıcı varış yapabilir veya daha sonra ayrılabilir. Arama uzayının tükenmesi çözümsüzlüğü kanıtlar. Durum sınırının aşılması arama hatası olarak bildirilir.

## Uygulama durumu — G-011

[PR #11](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/11) kısıt ve rezervasyon tablolarını, Manhattan ve BFS sezgisellerini ve tek ajanlı uzay-zaman A*'ı ana dala aldı. R8 sınırı ve R13 varsayılan ufku [yukarıdaki kurallarla](#kısıtların-zamanı-ve-arama-ufku) uyumludur. Arama girişleri, süre ve sayaç davranışı [G-003](hafta-06/g-003-veri-sozlesmeleri.md#uzay-zaman-a) içinde tanımlanır.

## Uygulama durumu — G-012 ve G-013

- `tek` ortak A*'ı doğrudan çağırır. `pp` aynı A*'ı önceki ajanların sabit rotaları ve kalıcı hedef rezervasyonlarıyla çağırır. Çözülebilir S-003-cep örneğinde PP'nin iki sırada da `COZUM_BULUNAMADI` vermesi yöntemin sıra bağımlılığını gösterir.
- PP varsayılan olarak Manhattan, ajan kimliği sırası ve 30 saniye kullanır. BFS, `longest_first` ve API'de açık kimlik listesi ek seçeneklerdir. A* sayaçları toplanır. `high_level_nodes` PP ve tek ajan için `None` olur. Ana deney matrisi [G-005](hafta-06/g-005-deney-plani.md) altında tanımlanır.
- İki koordinatör aynı `PlannerResult`, çalıştırıcı ve bağımsız doğrulayıcıyı kullanır. `known_unsolvable` terminal ve JSON çıktısında ayrı senaryo alanıdır. [Doğrulanmış komutlar](../README.md#çalıştırma).

## Uygulama durumu — G-016 ve G-017

- [PR #50](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/50) PP'nin A* ve rezervasyon sonrası aynı süre sınırını kontrol etmesini sağlar. Süre dolarsa kısmi plan verilmez. Öncelik stratejileri, rezervasyon modeli ve ortak A*/kısıt sözleşmesi korunur. [Sağlamlık kapsamı](hafta-09/g-016-pp-dogrulama.md).
- [PR #51](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/51) ile `mapf/planners/cbs.py`, `PLANNERS["cbs"]` ve CLI seçimi eklendi. CBS ortak A* ve `AgentConstraints` kullanır. SoC önceliği ve ekleme sırasıyla CT kuyruğunu yönetir; zaman sırasındaki ilk düğüm/ters kenar çatışmasını iki dala böler. Her dal yalnızca kısıtlanan ajanı yeniden planlar. Kısa rotaların hedefte kalması ve R8/R13 kuralları korunur.
- CBS'nin `high_level_nodes` sayacı yalnızca dallandırılan CT düğümlerini, ayrı `high_level_generated` kök dahil kuyruğa eklenen düğümleri sayar. Alt seviye sayaçlar tüm A* çağrılarının toplamıdır. Kök, çatışma taraması ve alt aramalar tek duvar saati sınırını paylaşır. Süre dolarsa `ZAMAN_ASIMI`, kuyruk tükenirse `COZUM_BULUNAMADI`; plan yoksa maliyet boş, senaryo etiketi ayrıdır. [Yöntem ve garanti varsayımları](hafta-09/g-017-cbs-ilk-surum.md).
- Üç koordinatör de aynı `PlannerResult` / `run_scenario` / bağımsız `validate` akışına bağlıdır. [Entegrasyon kanıtı](is-takibi.md#9-hafta--ilk-entegrasyon-kanıtı) küçük örnekler içindir; daha geniş CBS doğrulaması ve ortak pilot 10. hafta kapsamındadır.

## Uygulama durumu — G-018 ve G-019

- [PR #53](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/53) ile `mapf/generation/` ve sürüm `1.0.0` eklendi. Üç 32×32 harita türü × 2/4/8 ajan × 11/22/33 tohum, `scenarios/generated/` altında 27 sabit dosya üretir. Yerel rastgelelik, sınırlı yeniden deneme, geometri/yoğunluk/yerleşim kuralları ve yeniden üretim sınırları [G-018 teslim notunda](hafta-09/g-018-harita-uretimi.md). V1–V3 geçerliliği çok ajanlı çözülebilirlik garantisi değildir.
- Üretici ile çalıştırıcının ortak girdisi `scenarios/generated/manifest.json`: `schema_version: 1`, `scenarios` listesi; satırda `scenario_id`, depo köküne göre `path`, dosya baytlarının `sha256` değeri, `map_type`, `agent_count`, `seed`, `generator_version`, `parameters`, `actual_obstacle_ratio`. Üretilen dosyalarda Git satır sonu dönüşümü kapalıdır. Kabul edilen issue sözleşmesi değişmedi.
- [PR #54](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/54) ile `mapf/experiments/` ve deney CLI'ı eklendi. G-005'in 6 pilot/54 ana koşusu ayrı gruplarla listelenir. Koşular sırayla ortak `run_scenario` üzerinden çalışır; iki yöntem aynı dosya/hash'i kullanır. Senaryo yeniden üretilmez; dosya hash'i ön kontrolde ve her koşuda denetlenir.
- Her koşu `RunSpec` + `RunResult.to_dict()` içeren ham JSON'a, özet CSV'ye ve ortam/komut/commit/ayar/manifest bilgisi taşıyan metadata'ya bağlanır. Planlama süresi `stats.runtime_s`, runner süresi ve dosya okuma/hash dahil dış süre ayrı alanlardır. Sonuç durumları ve senaryo etiketi korunur; doğrulanmış plan yokken maliyetler, PP için üst seviye alanları boş kalır. Eksik ortam bilgisi tahmin edilmez. Dolu çıktı dizini reddedilir; `verify_output` kayıtların tutarlılığını denetler. Ayrıntılı alanlar [G-019 teslim notunda](hafta-09/g-019-deney-altyapisi.md).
- Mevcut algoritmalar, planlayıcı kayıt tablosu ve ortak runner değiştirilmedi. Süre sınırı planlayıcının kendi denetimine bağlıdır; ayrı süreçle kesme uygulanmaz. [Teknik kabul kanıtı](is-takibi.md#9-hafta--ikinci-entegrasyon-kanıtı) ile [küçük PP kayıt doğrulaması](deneyler.md#d-001--g-019-pp-kayıt-altyapısı-doğrulaması) tam pilot/ana karşılaştırmadan ayrıdır.

## Doğrulama ve pilot teslimi — G-021 ve G-020

[PR #62](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/62), CBS'nin mevcut davranışını 3–4 ajanlı yeni durumlar ve 32 tamamlanan referans karşılaştırmasıyla genişletti. Algoritma veya ortak arayüz düzeltmesi gerektiren bulgu çıkmadı; uygulama kodu korundu. [Kapsam, durumlar ve sınırlar](hafta-10/g-021-cbs-dogrulama.md).

[PR #61](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/61), bu kabul edilen üretim sürümündeki altı gerçek PP/CBS pilot koşusunu ve değişmemiş ham kayıtlarını teslim etti. [D-002](deneyler.md#d-002--g-020-altı-koşuluk-pilot-teslimi) bu veri kümesini eski PP altyapı doğrulamasından ayırır. Üretim/teslim kabulü G-020'ye, bağımsız sonuç denetimi G-022'ye, değerlendirme/ana deney hazırlığı G-023'e aittir. Bu incelemede model, sayaç, durum veya ölçüm sözleşmesi değiştirilmedi.

G-022 / [PR #64](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/64) ile `scripts/audit_pilot.py` eklendi. Salt okunur araç, metadata'daki üretim commit'inden senaryoları okur; isteğe bağlı tam üretim/teslim commit'leriyle girdileri ve sekiz kanıt dosyasını sabitler. Kayıt bağları, seçenekler, süre ve sayaç alanlarından sonra ham rotaları bağımsız doğrulayıcıdan geçirir ve kalıcı varışlardan maliyeti ayrıca hesaplar. Planlayıcı çağırmaz ve deney sonucunu yenilemez. [Komutlar, denetim toleransı ve sınırlar](hafta-10/g-022-pilot-denetimi.md#tekrar-komutları-ve-gerçek-çıktı); model/algoritma/ham kanıt sözleşmeleri korunur.

## G-028 — CBS seçenekleri

`run_scenario(s, "cbs", options={"strategy": "cardinal-bypass", "heuristic": "bfs"})` çağrısında iki seçenek bağımsızdır. Varsayılanlar `first` ve `manhattan`. Temel yöntemde ilk zaman sıralı çatışma seçilir. `first-cache` aynı sırayla çalışır. Bu ve iki kardinal seçenek, ajan kimliği ve sıralı kısıt demetiyle anahtarlanan en çok 2048 alt arama sonucunu tek planlama çağrısı içinde paylaşır.

`cardinal` her adayın iki kısıtını ayrı ayrı dener. Önceki en düşük bireysel maliyeti koruyamayan dal sayısı 2, 1, 0 ise sırasıyla kardinal, yarı kardinal, kardinal olmayan sınıfı seçilir. Yol bulunamayan dal artış sayılır. Süre aşılırsa bütün arama durur. İlk en yüksek sınıf kazanır. Aynı hücrede üç veya daha fazla ajan varsa kimlik sırasındaki ardışık çiftler adaydır. Çözüm kontrolü hiçbir ortak işgali atlamaz. Kenarlarda kalkış zamanı, kısa rotalarda kalıcı park esas alınır.

`cardinal-bypass` ayrıca eş maliyetli bir çocuk rotası aday çatışma sayısını kesin azaltırsa düğümün yollarını günceller. Geçici kısıt taşınmaz, iki dalın çözüm alanı korunur. Azalan tam sayı aynı düğümde sonsuz değişimi engeller. Diğer durumlarda iki standart CBS dalı korunur. Öncelik kuyruğu her zaman SoC ve ekleme sırasına göre çalışır.

A* sayaçları seçim denemeleri dahil gerçek aramaları sayar. Önbellek isabetleri yeni çağrı sayılmaz. `info` içindeki cardinal/semi/non seçim sayıları bypass işlemlerini de içerir. Bypass yeni düğüm veya dallanma sayılmaz. [K-014](kararlar.md#k-014--g-028-cbs-çatışma-seçimi).

## G-030 — Çizelgeleme arayüzü

`run_scenario(s, "cbs", 30, {"strategy": "scheduled", "heuristic": "bfs"})` veya CLI'da `--planner cbs --cbs-strategy scheduled --heuristic bfs`. [Algoritma ve alt sınır](g-030/arastirma.md) · [K-015](kararlar.md#k-015--kapı-geçişlerini-çizelgeleme)

- Özel arama harita adına bakmaz. 3–64 sütun, 2–64 satır, 1–32 ajan, iki açık odayı ayıran tek delikli dikey duvar ve her ajanın karşı odaya gitmesi gerekir. Boyut sınırları DP belleği ve özyineleme derinliği içindir. Diğer durumlarda doğrudan cardinal-bypass çalışır.
- DP ve atama denemeleri toplam duvar saati bütçesinin ilk yarısında çalışır. Atama başına en çok 128 üst seviye dallanma denenir. Bu iç sınır çözüm yok iddiası üretmez. Yeni CBS ağacı geçiş kısıtı almadan kalan zamanı kullanır. Seçilen sezgisel bu ikinci aşamadaki A* içindir. İlk aşamada sabit varış zamanlı derinlik öncelikli arama ve Manhattan alt sınırı kullanılır.
- `info.source` çizelgeyle çözümde `schedule`, genel aramaya geçişte `fallback` olur. Başarı için ayrıca koşu durumuna bakılır. `lower_bound` uygulanamadığında null, `attempts` denenen atama sayısıdır. Çizelge çözümünde `gate` kapı koordinatı, `slots` ajan kimliğinden geçiş anına eşlemedir.
- `fixed_calls` ve `fixed_expanded` varsa sabit zamanlı alt aramayı ölçer. `low_level_*` yalnız A* içindir. Üst düzey sayaçlar tüm denemeleri toplar. İç aramada kardinal sınıfı, atamanın sabit maliyetini koruyamayan dal sayısına göredir. `runtime_s` DP dahil toplam planlama süresidir.
- Tek sayıdaki ajanlar için sağ odadaki hedeflerin başlangıç indisi sağdan çıkan ajan sayısına göre düzeltildi. Eski çift sayılı girdilerin içeriği ve D-006'nın beş seçenekli deney matrisi korunur.

## G-031 — Parametrik üretim ve geçişler

[Kullanım ve parametreler](g-031/README.md) üretim sözleşmesini ve çoklu geçit alt sınırını tanımlar. Eski MAP_TYPES ve üretim sürümü sabit deney kümesi içindir. PARAMETRIC_TYPES iki tohumlu beş aileyi gösterir. Yeni senaryo metadata'sında map_seed, agent_seed, geometry_sha256 ve parameters bulunur. Çizelge çözümünde info.entrances her ajanın giriş hücresini, slots giriş zamanını, corridor_length geçidin hücre sayısını taşır. Tek giriş koordinatında info.gate korunur. G-030 süre ve geri dönüş kuralları geçerlidir.
