# Karar Kaydı

Kalıcı kimlik kullan. Durumlar: Öneri, Kabul edildi, Reddedildi, Yerine başka karar geçti. Kabul edilmiş olması uygulamanın tamamlandığı anlamına gelmez; uygulama görevine ayrıca bağlantı ver. Eski gerekçeyi silme.

## K-001 — Dört kişilik ekip için sürekli proje kaydı

- Tarih: 2026-10-30
- Durum: Kabul edildi
- Kararı veren: Kullanıcı; belge ayrımı Codex tarafından bu talep kapsamında düzenlendi.
- Bağlam: Projeyi dört kişi takip edip geliştirecek. Sonraki aşamalarda neyin, nasıl ve neden yapıldığının anlaşılması gerekiyor.
- Değerlendirilen seçenekler: Yalnızca sohbet üzerinden takip; tek büyüyen not dosyası; konuya göre ayrılmış ve birbirine bağlı kayıtlar.
- Karar: README, teknik tasarım, karar kaydı, görev panosu, çalışma günlüğü ve deney kayıtları kullanılacak. Proje değişikliklerinde ilgili kayıtlar ayrıca talep beklenmeden güncellenecek.
- Gerekçe: Ekip üyeleri güncel duruma hızlı erişirken karar geçmişi ve deney kanıtları korunabilsin; aynı bilgi farklı yerlerde çelişkili biçimde çoğalmasın.
- Etki: Her işin belge güncellemesi kendi kapsamına dahil. Genel ders ilerlemesi hâlâ yalnızca kullanıcı istediğinde dosyaya kaydedilecek. Ekip isimleri ve görev atamaları bu kararla belirlenmiş değildir.
- Uygulama: G-001; [çalışma günlüğü](calisma-gunlugu.md).

## K-002 — Özel GitHub deposu ve komutla PR incelemesi

- Tarih: 2026-10-30
- Durum: Kabul edildi
- Kararı veren: Kullanıcı.
- Bağlam: Dört kişinin değişikliklerini ortak depoda takip etmek ve görev gereksinimlerine göre birleştirmek.
- Seçenekler: Yerel dosya paylaşımı; zamanlanmış PR takibi; kullanıcı komutuyla PR incelemesi.
- Karar: Kullanıcının GitHub hesabında özel `coklu-ajan-rota-planlama` deposu; görev dalları ve PR akışı. Codex incelemeyi kullanıcı komutuyla başlatır ve uygun PR'ları mevcut repo kurallarına uyarak birleştirir. Zamanlanmış kontrol kurulmaz.
- Gerekçe: Ekip katkıları ve inceleme geçmişi ortak yerde izlenirken kontrolün zamanı kullanıcıda kalır.
- Etki: Genel zorunlu insan gözden geçiren önerisi yerine Codex'in komutla incelemesi uygulanır; repo tarafından gereken ayrı insan onayları korunur. Mevcut ders kökü dışarıda kalır; Proje klasörü repo köküdür. Ekip erişimleri isimler bilinmeden atanmaz.
- Uygulama: G-006; repo içi AGENTS.md, PR şablonu ve README.

## K-003 — Ana sorumluluk alanları ve haftalık paralel görevler

- Tarih: 2026-10-30
- Durum: İş paylaşımı kısmının yerine K-010 geçti. Haftalık paralel görev ve ayrı teslim düzeni geçerli.
- Kararı veren: Kullanıcı; haftalık görev ayrıntıları Codex tarafından hazırlandı.
- Seçenekler: Baştan sona sabit iş bölümü; her hafta tamamen değişen roller; ana alanları koruyup haftalık işleri yeniden dağıtmak.
- Karar ve gerekçe: Ana sorumluluk alanları korunur; haftalık işler önceki çıktı, bağımlılıklar ve müsaitliğe göre paylaştırılır. Böylece sahiplik korunurken iş yükü dengelenir.
- Uygulama: Başlangıç durumundaki proje için G-002, G-003, G-007 ve G-005 dört paralel hazırlık işi olarak açıldı. Kişi 1–4 geçici rol etiketidir. Ayrı teslim belgeleri kullanılır; ortak kayıtlar inceleme/entegrasyonda güncellenir. Ayrıntılar `docs/hafta-06/README.md` içindedir.
- Sınır: Görev planı teknik model kararlarını kesinleştirmez ve 6. haftayı tamamlanmış saymaz. Gerçek insan atamaları G-004 kapsamında bekliyor.

## K-004 — Ortak örnek ve erken bütünleştirme

- Tarih: 2026-11-10
- Durum: Kabul edildi
- Kararı veren: Kullanıcı, çalışma düzeni önerilerini kabul etti.
- Karar: 6. hafta ortak başlangıç oturumuyla açılır ve dört teslim S-001 üzerinden ilerler. 7. hafta tek ajan için senaryo okuma, rota bulma, bağımsız doğrulama ve sonuç gösterimi birleştirilir. Küçük PR’lar, kullanıcı komutuyla hafta ortası/sonu inceleme ve ekip içi kısa anlatım kullanılır.
- Gerekçe: Varsayım farklılıklarını erken görmek, birleştirme yükünü haftalara yaymak ve ekip üyelerinin ortak anlayışını geliştirmek.
- Etki: K-003 iş bölümü ayrıntılarını günceller. G-002, G-003, G-007 ve G-005 ortak oturumdan sonra paralel ilerler. 8. hafta vize, 12. hafta sunuma hazırlık olarak kalır.
- Durum ayrımı: Oturum henüz yapılmadı. S-001’in koordinat, bekleme ve hedef modeli ekipçe değerlendirilecek başlangıç önerisidir. Teknik modelin kabulü ayrıca kaydedilecek.

## K-005 — Hedefte kalma ve erken varış

- Tarih ve durum: 2026-11-10. Kabul edildi. Yiğit’in başlangıçtaki çalışma kararı [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30) kapsamında ekipçe (`yigitbstnci`, `berkay-yalcinn`, `canfidan`, `Melhisk03`) teyit edildi. Durum [6. hafta kapanış notlarında](hafta-06/README.md#kapanış-notları) kayıtlı.
- Seçenekler: Hedefte kaybolma, ilk varışta kalıcı park ve son varışta kalıcı park.
- Karar ve gerekçe: Hedefte kalıcı işgal son varışta başlar. Ajan ilk uğrayıştan sonra başka bir ajana yol verebilir. Böylece hedefte duran robotun fiziksel işgali korunurken geçici geçişler mümkün kalır.
- Etki: R6–R8, doğrulayıcının rota sonu davranışı, CBS'nin yeniden planlaması ve PP'nin kalıcı rezervasyonu. PP'nin daha önce planlanmış rotaları sabit tutması yöntemin sınırıdır.

## K-006 — Hedefteki son düğüm yasağı dahil

- Tarih ve durum: 2026-11-10. Teknik düzeltme, #14 talebiyle uygulandı.
- Seçenekler: `t ≥ T_son` ve `t > T_son`.
- Karar ve gerekçe: Düğüm kısıtı `T_son` anını kapsar. O anda kalıcı varış yasak olduğundan ilk olası zaman `T_son + 1` olur. G-003 ve G-007 ile aynı sınır kullanılır.
- Etki: G-002 R8 ve ortak A* hedef testi. İndeksler ve sonsuz rezervasyon [tasarımda](tasarim.md#kısıtların-zamanı-ve-arama-ufku). 7. hafta uygulama doğrulaması G-011'de.

## K-007 — Zaman, takip, amaç ve ufuk

- Tarih ve durum: 2026-11-10. Kabul edildi (ilk entegrasyonda öneriydi; [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30) kapsamında ekipçe teyit edildi).
- Seçenekler: Takibi yasaklamak veya serbest bırakmak, SoC ya da makespan'i birincil amaç yapmak, sabit veya kısıta bağlı alt seviye ufku kullanmak.
- Karar ve gerekçe: Ayrık ve eşzamanlı birim adımlar, yer değiştirme ve düğüm çatışması yasağı, serbest takip. Böylece S-001'de bir ajan diğerinin boşalttığı merkeze sonraki adımda girebilir. Birincil amaç son varış maliyetlerinin toplamı SoC, ikincil ölçüm makespan. G-007'nin karşılaştırma modeliyle uyumlu ortak ufuk (`T_max = constraints.max_time() + serbest_hücre_sayısı`), son zamanlı kısıt etkisinden sonra statik ızgarada hedefe ilerlemek için pay bırakır ve algoritmanın aradığı ayrık zaman adımını sınırlar. Deneydeki 30 saniyelik duvar saati sınırı (`ZAMAN_ASIMI`) bundan ayrı olarak uygulanır.
- Etki: G-002 R1–R5 ve R9–R13, doğrulayıcı, A*, PP ve CBS. S-001 hesabı bu öneriye göre yapıldı.

## K-008 — Ortak senaryo biçimi ve arayüzler

- Tarih ve durum: 2026-11-10. Kabul edildi (ilk entegrasyonda öneriydi; [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30) kapsamında ekipçe teyit edildi).
- Seçenekler: Haritayı senaryo JSON'unda satır içi tutmak veya ayrı harita dosyasına referans vermek. Her yönteme özel veri/denetim kullanmak veya ortak arayüzleri paylaşmak.
- Karar ve gerekçe: G-003'ün satır içi haritası, `(x, y)` koordinatı, zaman indeksli rota ve ortak kısıt/sonuç arayüzleri kullanılsın. Tek dosya aynı senaryoyu tekrar çalıştırmayı kolaylaştırır. Bağımsız doğrulayıcı iki yöntemi aynı kurallarla denetler.
- Etki: [Ortak tasarım](tasarim.md#veri-ve-bileşen-sözleşmeleri), G-008–G-013 ve CBS. 7. hafta imzaları ve testleri ilgili PR'larda doğrulanacak.

## K-009 — Koşu durumu ve genişletme sayaçları

- Tarih ve durum: 2026-11-10. #14 talebiyle belge sözleşmesine işlendi. Tek ajan ve PP çalıştırıcısında uygulama 2026-11-11’de #41, #12 ve #13 ile doğrulandı. CBS üst seviye sayacı CBS uygulamasında doğrulanacak.
- Seçenekler: Kanıtlı senaryoda koşu durumunu `COZUMSUZ` yapmak veya senaryo bilgisini ayrı taşımak. CBS için üretilen, kuyruktan alınan veya dallandırılan düğümleri saymak.
- Karar ve gerekçe: `known_unsolvable` ayrı tutulur, koşunun gerçek durumu korunur. Böylece süre sınırında duran koşular doğru sayılır. `high_level_nodes` yalnızca dallandırılan CBS düğümlerini sayar, PP için uygulanamaz. Bu sayaç çatışma çözmek için yapılan üst seviye işi ölçer.
- Etki: G-002, G-003, G-005 ve G-007; G-013 çalıştırıcısı ve deney çıktısı. [#20](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/20) PR #13'teki durum değişimini ve regresyon testini izler.

## K-010 — Görev bazında esnek iş paylaşımı

- Tarih ve durum: 2026-11-10. Yiğit kabul etti.
- Karar ve gerekçe: Ekip üyeleri işleri ihtiyaca göre farklı alanlardan üstlenir. İş alanları görevleri gruplar. Üstlenilen iş görev kaydı veya PR üzerinden izlenir.
- Etki: K-003’ün ana sorumluluk alanlarını kişilere bağlayan kısmının yerine geçer. G-004 ve #14 için dört kişinin adını, GitHub hesabını ve sabit rolünü listeleme şartı kaldırıldı. K-002 inceleme düzeni uygulanır.

## K-011 — 7. haftada önce tek ajanlı bütün

- Tarih ve durum: 2026-11-10. Kullanıcı kabul etti. Tek ajan ayrıştırması #41, PP ve çok ajan entegrasyonu #12 ve #13 ile 2026-11-11’de tamamlandı.
- Bağlam: Mevcut PR taban zinciri, haftalık geliştirme sırası gibi sunulmuştu. G-013 tek ajan seçilse bile PP'ye bağlı olduğundan ilk çalışan bütün G-012'nin bitmesini bekliyordu.
- Karar: A aşamasında veri okuma, bağımsız doğrulama, senaryolar ve ortak A* ile PP'den bağımsız tek ajan teslimi (#32); B aşamasında PP (#19) ve çok ajan entegrasyonu (#20). Mevcut PR'lar ve katkılar korunur. #13'ün tek ajan kısmı ayrı PR'a çıkarılır; çok ajan kısmı mevcut PR'da devam eder.
- Gerekçe: İlk bütünün risklerini erken görmek ve dört iş paketinde paralel ilerlemek. PP tamamlanması 9. hafta, 8. hafta vize olarak kalır.
- Etki: G-008–G-013; görev panosundaki eski tek sıra yerine iki aşama geçer. Geliştirme bağımlılığı ile mevcut Git dalı bağımlılığı ayrı izlenir. K-010 esnek görev paylaşımı korunur; kişi ataması yapılmadı.
- Doğrulama: PR #13 `cfc575d` sürümünde runner'ın PLANNERS, komut arayüzünün PP PRIORITIES bağımlılığı kaynak koddan görüldü. Uygulama değişikliği veya test koşusu yapılmadı.

## K-012 — Main birleştirme yetkisi

- Tarih ve durum: 2026-11-10, kullanıcı kararıyla kabul edildi. 2026-12-14 tarihinde yetki kapsamı K-018 ile değiştirildi; aşağıdaki kayıt tarihçedir.
- Karar: Main dalına yalnızca depo yöneticisi Yiğit PR birleştirir. Ekip üyeleri kendi dallarına katkıda bulunabilir ve PR açabilir. PR incelemesi K-002 ve depo kuralları uyarınca kullanıcı komutuyla yürütülür.
- Gerekçe: Ortak ana dalın birleştirme kontrolünü depo sahibinde tutmak.
- Uygulama: GitHub main ruleset güncellemeyi sınırlar; yöneticinin istisnası yalnızca PR içindir. Main üzerinde mevcut PR zorunluluğu korunur. Bu düzen, yönetici rolü başka bir hesaba verilmedikçe yalnızca Yiğit’i kapsar.

## Yeni karar şablonu

- Kimlik ve başlık: K-...
- Tarih ve durum:
- Kararı veren / onay beklenen kişi:
- Bağlam ve çözülen problem:
- Seçenekler ve bedelleri:
- Karar veya öneri:
- Gerekçe ve dayanak:
- Etkilenen bileşenler, görevler ve belgeler:
- Uygulama/doğrulama durumu:
- Varsa yerine geçtiği / yerine geçen karar:


## K-013 — 11. hafta anlatım belgesi

- Tarih/durum: 2026-12-02, Yiğit tarafından kabul edildi.
- Bağlam: G-027/#75, teknik teslimlere ek olarak gerçek ekip anlatımı teyidi istiyordu. Kullanıcı kabul incelemesi ve uygun PR'ın birleşmesini istedi; “ekip içi anlatım için bir anlatım md si oluştur yeter” dedi.
- Karar: Yalnızca 11. hafta kapanışında toplantı teyidi yerine [ekip anlatım rehberi](hafta-11/ekip-anlatimi.md) teslim edilir. Diğer teknik kabul koşulları korunur.
- Seçenek/gerekçe: Gerçek toplantı teyidini beklemek yerine dört kişinin kullanabileceği, kaynaklı açıklama ve kontrol sorularını içeren belge seçildi; dayanak doğrudan kullanıcı talebidir.
- Etki: #75, G-027 raporunun kapanış tablosu ve görev kaydı güncellenir. Önceki toplantı koşulu bu hafta için yerini belge teslimine bırakır; gerçekleşmiş toplantı, katılım veya sunum provası uydurulmaz. Diğer haftaların şartları değişmez.

## K-014 — G-028 CBS çatışma seçimi

13 Aralık 2026. PR'da uygulanan öneri, ekip kabulü bekliyor. D-005'te iki darboğaz koşusu süre sınırında kaldı. [Boyarski vd., ICBS, IJCAI 2015](https://ijcai.org/proceedings/2015/110) çalışmasındaki çatışma önceliği ve bypass fikirlerini ayrı seçeneklerle sınadık. Tam ICBS veya ajan birleştirme uygulanmadı.

MDD ile tüm optimal yolları katmanlamak yerine iki dalın maliyetlerini mevcut uzay-zaman A* ile doğrudan hesaplıyoruz. Bu yöntem ek arama yapabilir ama mevcut hedefte kalma ve kenar sözleşmelerini yeniden kullanır. Aynı alt problemi tekrar çözmemek için koşu içi sınırlı önbellek var. Yalnız önbellek seçeneği karşılaştırmayı mümkün kılıyor. D-006 tek ölçümlü olduğundan varsayılanı değiştirmiyoruz. Önceki deneyler orijinal ayarlarıyla korunur.

## K-015 — Kapı geçişlerini çizelgeleme

14 Aralık 2026, G-030. Uygulandı, PR kabulü bekleniyor. Tek kapıdaki ikili çatışmaların maliyetini [D-008](deneyler.md#d-008--tek-kapı-çizelgelemesi) kontrol grubunda yeniden ölçtük.

Seçenekler arasında genel CBS'yi tek başına kullanmak, bir geçiş sırasını kesinleştirmek ve sıra önerisini maliyet sınırıyla sınamak vardı. İlkinde arama büyüyebiliyor. İkincisinde daha iyi bir sıra elenebiliyor. Üçüncüsünü seçtik. Çizelgeye bağlı adayın maliyeti kanıtlanan alt sınıra eşit olmalı. Başarı sağlanamazsa kalan süreyle çizelge kısıtı taşımayan CBS'ye dönülür. Varsayılan ayar değişmez. [Kaynaklar, türetim ve sınırlar](g-030/arastirma.md).

## K-016 — Harita ve yerleşim rastgeleliğini ayırma

14 Aralık 2026. G-031 yerel dalında uygulandı, ekip kabulü bekleniyor. Önceki üreticide tek tohum iki aşamayı da belirliyor, depo ve darboğaz geometrileri sabit kalıyordu. Önceki sonuçları değiştirmemek için tek tohumlu yolu koruduk. İki bağımsız üreteç, aile ayarları ve geometri özeti ekledik. Geçit etkisini ayırabilmek için eş konumlu robotlarla çalıştık. [Yöntem](g-031/README.md) ve [D-009](deneyler.md#d-009--geometri-deneyi).

## K-017 — Geçiş kaynaklarını ayrı çizelgeleme

14 Aralık 2026. G-031 yerel dalında uygulandı. K-015'in kapsamı tek sıra uzun ve paralel geçitlere genişletildi. En yakın geçide zorunlu atama daha iyi bir çözümü eleyebilir. Bu nedenle geçit seçimini de alt sınır hesabına dahil ettik. Kanıt tamamlanamazsa serbest CBS geri dönüşü korunur. [Gerekçe ve sınırlar](g-031/README.md#uzun-ve-paralel-koridorlarda-çizelgeleme).

### 14 Aralık 2026 — Entegrasyon kaydı

K-014 [#81](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/81), K-015 [#83](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/83) ile ana dala alındı. K-016 ve K-017 teknik kabulü [#84](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/84) kapsamındadır. Önceki öneri durumları tarihçe olarak korundu.


## K-018 — Main birleştirme yetkisinin ekibe açılması

- Tarih/durum: 2026-12-14, Yiğit’in “Reponun main değiştirme yetkisini tüm contributor’lara aç” talebiyle kabul edildi ve uygulandı.
- Bağlam/seçenekler: K-012 yalnızca yöneticinin PR birleştirmesine izin veriyordu. Koruma kuralını kaldırmak yerine aktif kuralın PR üzerinden geçerli rol istisnası genişletildi.
- Karar: Write, Maintain ve Admin rollerinin tamamı main’e PR birleştirebilir. Depoya erişimi olmayan eski katkı sahiplerine erişim verilmez; mevcut collaborator izinleri değiştirilmez. Gelecekte yazma yetkisi verilen ekip üyeleri de rol kapsamına girer.
- Uygulama: [26965115 numaralı ruleset](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/rules/26965115) aktif tutuldu. `refs/heads/main` güncelleme kuralı korunarak RepositoryRole 2/4/5 için yalnızca `pull_request` istisnası tanımlandı. Kuralın adı “Main birleştirme yetkisi — yazma yetkili ekip” oldu.
- Doğrulama: GitHub API’den yeniden okundu; PR zorunluluğu ve klasik dal koruması önceki değerlerle aynı. Doğrudan push engeli, force-push ve dal silme korumaları sürüyor. canfidan, Melhisk03 ve berkay-yalcinn Write; yigitbstnci Admin rolünde. Başka kullanıcı kimliğiyle gerçek birleştirme denenmedi.
- Etki: K-012’nin yalnızca yöneticiye ayrılan birleştirme yetkisinin yerine geçer. K-002 komutla Agents inceleme düzeni korunur; algoritmalar, deneyler ve görev kabul ölçütleri değişmez.
