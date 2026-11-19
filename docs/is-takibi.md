# Görev Panosu

Durumlar: Bekliyor, Devam ediyor, Engelli, İncelemede, Tamamlandı. İnsan sorumlusu ve gözden geçireni belli olmayan işleri atanmış gibi gösterme. Codex katkısını çalışma günlüğünde kaydet. Tamamlanma ölçütü ve gerekli doğrulama karşılanmadan işi tamamlandı yapma.

## Ekip

Ekip işleri farklı alanlardan görev bazında üstlenir (K-010). İş alanları [README](../README.md) içinde. Ortak GitHub deposu ve komutla PR inceleme düzeni K-002 ile seçildi; bu dosya asıl görev panosudur.

## Genel yol haritası — 6–12. haftalar

**7. hafta tamamlandı.** Teknik teslimler, manuel demo ve ekip içi anlatım [kapanış kaydında](#7-hafta-kapanışı) doğrulandı. Planın 8. haftası vizeye ayrılmıştır; sonraki proje çalışması 9. haftadır.

Proje: Çoklu Ajan Rota Planlama. Hedef: 6–12. haftaları kapsayan takvimin sonunda, 13. haftaya sunuma hazır girmek. Kullanıcının isteğiyle 8. hafta vizeye ayrılmıştır; altı aktif proje haftası vardır. Aşağıdaki takvim önerilen yol haritasıdır; tamamlanmış işleri göstermez.

| Hafta | Ana çalışma | Hafta sonunda hedeflenen çıktı |
| --- | --- | --- |
| 6 | Ortak karar oturumu ve S-001 üzerinden problem, veri, algoritma ve deney taslaklarını paralel hazırlama; hafta sonunda uyum kontrolü ve ekip içi anlatım. | Ortak proje tanımı, iş bölümü ve teknik tasarım. |
| 7 | S-001’in tek ajanlı sürümünde senaryo okuma → A* → bağımsız doğrulama → sonuç gösterimi akışını birleştirme; ardından rezervasyon ve öncelikli planlamaya başlama. | Tek komutla çalıştırılabilen, rotası doğrulanan ilk bütün ve temel yöntemin ilk taslağı. |
| 8 | Vize haftası — proje görevi planlanmaz. | Sınavlara ayrılmış hafta. |
| 9 | Öncelikli planlamayı tamamlama; bekleme, kavşak ve dar geçit testlerini yapma. Ortak A* üzerinden CBS geliştirmesine paralel başlama. | Test edilmiş temel yöntem ve CBS'nin ilk sürümü. |
| 10 | CBS'yi tamamlayıp çatışma çözümünü test etme; iki yöntemi ortak deney düzenine bağlama. Harita çeşitlerini tamamlayıp pilot deneylerle hataları giderme. | Aynı senaryolarda çalışan iki yöntem ve doğrulanmış karşılaştırma altyapısı. |
| 11 | Farklı ajan sayıları ve engel oranlarıyla deneyleri yürütme; süre, başarı, düğüm sayısı ve yol maliyetini analiz etme. | Sonuç tabloları/grafikleri, başarısızlık analizi ve rapor taslağı. |
| 12 | Son hataları giderme; rapor ve sunumu tamamlama; demo, yedek demo kaydı ve ekip sunum provası hazırlama. | 13. hafta için hazır sunum, rapor ve gösterilebilir proje. |

PR’lar tek çıktıya odaklanan küçük parçalarla hazırlanır. Kullanıcı hafta ortasında ve sonunda komutla inceleme başlatabilir. Ekip üyeleri aktif haftaların sonunda katkılarını birbirine kısa örneklerle anlatır.

Dört iş alanı (ortam/doğrulama, A*/temel yöntem, CBS, deney/raporlama) ortak sözleşmeler netleştikten sonra paralel ilerleyebilir. Ortam ve deney sorumluları 9. haftada harita çeşitleri ile deney düzenini hazırlayarak 10. haftanın entegrasyon yükünü paylaşır. Aktif proje haftalarının sonunda kısa bir ekip kontrolüyle işler birleştirilir ve kayıtlar güncellenir; 8. haftada toplantı veya proje teslimi beklenmez. Ek algoritmik iyileştirmeler yalnızca temel karşılaştırma tamamlanırsa ele alınır; 12. hafta teslim hazırlığına ayrılır.

## İşler

| Kimlik | İş ve kapsam | Sorumlu | Gözden geçiren | Durum | Bağımlılık |
| --- | --- | --- | --- | --- | --- |
| G-001 | Dokümantasyon düzeni ve agent kuralları | İnsan ataması yok; uygulayan Codex | Atanmadı | Tamamlandı | Kullanıcının talebi |
| G-002 | Problem kuralları ve amaç önerisi | Belge katkısı: berkay-yalcinn | Agents (komutla) | Tamamlandı ([#1](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/1), [PR #6](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/6)) | Model kararı G-014 |
| G-003 | Veri ve bileşen sözleşmesi önerisi | Belge katkısı: berkay-yalcinn | Agents (komutla) | Tamamlandı ([#2](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/2), [PR #7](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/7)) | Nihai sözleşme G-014 |
| G-004 | Esnek görev paylaşımı ve inceleme düzeni | Düzen kararı: Yiğit | Codex (komutla) | Tamamlandı (K-010) | K-002 |
| G-005 | Deney protokolü ve metrik tanımları — belge teslimi | Katkı: Yiğit ve Codex | Codex (komutla) | Tamamlandı ([PR #23](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/23)) | Protokolün uygulaması ve deney koşuları ayrı |
| G-006 | Özel GitHub deposu ve PR çalışma düzenini kurma | İnsan ataması yok; uygulayan Codex | Atanmadı | Tamamlandı | K-002 |
| G-007 | A*, Prioritized Planning ve CBS araştırması — belge teslimi | Belge katkısı: berkay-yalcinn | Codex (komutla) | Tamamlandı ([PR #22](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/22)) | Araştırma belgesi; ekip kararları G-014 |
| G-014 | Ortak model ve sözleşme belgelerinin entegrasyonu | Katkı: Yiğit, Berkay, Can (`#30`) | Codex (komutla) | Tamamlandı (#14 ve [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30)) | G-002/G-003/G-005/G-007 |
| G-015 | S-001 ilk terminal demosu ve kullanıcı kabul testi | Manuel test: berkay-yalcinn | Codex (komutla) | Tamamlandı ([#36](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/36), [PR #37](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/37)) | PR #13 prototipi `cfc575d` |

6. hafta için kapsam, teslim yolları, ayrıntılı ölçütler ve GitHub issue bağlantıları [haftalık görev belgesinde](hafta-06/README.md) tutulur. Bu panodaki özetlerle birlikte uygulanır. Bir issue'nun açılması işin başladığı veya tamamlandığı anlamına gelmez.

Planın yayın ve birleştirme kaydı [PR #5](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/5) üzerinden izlenir. Teknik görevlerin durumu kendi teslimleri doğrulandığında değişir.

## G-008 — tamamlanma kaydı

- Durum: Tamamlandı. [PR #8](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/8), incelenen sürüm `61fb466`; birleştirme `1e59ccc`. Takip: [#15](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/15).
- Katkı: PR yazarı berkay-yalcinn; kullanıcı komutuyla Agents incelemesi. Ayrı insan onayı şartı bulunmuyor.
- Kanıt: `known_unsolvable` yalnızca boolean; harita satırları, ajan dizisi ve üretici meta verisi türleri denetleniyor. Sözleşme uyumu, S-001 okuma/geçerlilik ve JSON regresyonları incelendi. Güncel main ile çakışmasız birleşik ağaçta 56 test geçti; biçim kontrolü temiz.
- Kapsam: Veri okuma ve girdi denetimi tamamlandı; rota doğrulayıcı ve algoritmalar bu sonucun kapsamı dışındadır. Sonraki PR'ların tabanları ve farkları kendi incelemelerinde yeniden doğrulanmalı.

## G-009 — tamamlanma kaydı

- Durum: Tamamlandı. [PR #9](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/9), incelenen sürüm `4500edf`; birleştirme `ce829bb`. Takip: [#16](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/16).
- Katkı: PR yazarı berkay-yalcinn; kullanıcı komutuyla Codex girdi denetimini düzeltti, testleri ve ortak kayıtları güncelledi.
- Kanıt: Güncel `main` ile birleşik ağaçta 94 test geçti. Bağımsız doğrulama, S-001 ve S-001-K, iki çatışma türü, son varış maliyeti, başlangıçta hedefte kalan ajanın sıfır maliyeti ve bozuk plan girdileri doğrulandı. Rapor sözleşmesi [G-003](hafta-06/g-003-veri-sozlesmeleri.md#bağımsız-doğrulayıcı) içinde.

## G-010 — tamamlanma kaydı

- Durum: Tamamlandı. [PR #10](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/10), incelenen sürüm `77681f8`; birleştirme `3d74ffd`. Takip: [#17](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/17).
- Katkı: PR yazarı berkay-yalcinn; kullanıcı komutuyla Codex referans çözücünün başlangıç maliyetini düzeltti, regresyon testlerini ve kayıtları ekledi.
- Kanıt: Güncel `main` ile birleşik ağaçta 108 test geçti. Başlangıçta hedefte kalan tek ajanın maliyeti 0. Çözücü ve bağımsız doğrulayıcı S-001 için 9, S-001-K için 8, S-003-cep için 11 SoC verdi. S-002-koridor için arama uzayı çözüm bulunmadan tükendi.

## G-011 — tamamlanma kaydı

- Durum: Tamamlandı. [PR #11](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/11), incelenen sürüm `f6ac294`; birleştirme `4a626fa`. Takip: [#18](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/18).
- Katkı: PR yazarı berkay-yalcinn; kullanıcı komutuyla Codex süre sınırı ve sayaç düzeltmelerini, R8 sınır testlerini ve kayıtları ekledi.
- Kanıt: Güncel `main` ile birleşik ağaçta 430 test geçti. 300 tohumda Manhattan ve BFS sezgiselleri bağımsız zaman katmanlı BFS ile aynı sonucu verdi. R8 için son yasak zamanı ve sonraki adım, R13 ufku, duvar saati sınırı ve [G-005 sayaç uyumu](hafta-06/g-005-deney-plani.md#ölçüm-ve-durum-kuralları) doğrulandı.

## Tamamlanma ölçütleri ve kanıt

### G-001

- Kural dosyası, proje kayıtlarının sürekli güncellenmesini açıkça istemeli; ders ilerlemesi kuralıyla çelişmemeli.
- Altı proje belgesi mevcut olmalı; yerel bağlantıları açılmalı; başlangıç kaynağı korunmalı.
- Dört kişilik düzen, sorumlu/gözden geçiren alanları ve belirsiz atamalar görünür olmalı.
- Doğrulama (2026-10-30, Codex): Altı proje belgesinin varlığı ve tüm yerel belge bağlantıları kontrol edildi. AGENTS.md içinde ders ve proje kayıt kuralları ayrı tanımlandı. Başlangıç DOCX dosyası korunuyor. İnsan incelemesi yapılmadı; bu kurulum işi için zorunlu insan incelemesi tanımlanmadı.

### G-002

- Tasarımdaki hedef davranışı, maliyet, zaman, senaryo geçerliliği ve sonuç durumları için açık kurallar yazılmış olmalı.
- Öneri teslimi [PR #6](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/6) ile tamamlandı. Güncel model ve karar durumları [ortak tasarımda](tasarim.md) kayıtlı.

### G-003

- Harita/ajan/rota/kısıt ve planlayıcı sonuç biçimleri bir örnek üzerinden uyumlu olmalı.
- Ortak A* ile iki koordinatörün giriş-çıkış beklentileri ve doğrulayıcı sınırı yazılmış olmalı.
- Öneri teslimi [PR #7](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/7) ile tamamlandı. Sözleşme önerisi [ortak tasarıma](tasarim.md) işlendi.

### G-004

- [K-010](kararlar.md#k-010--görev-bazında-esnek-iş-paylaşımı) ile görev bazında paylaşım kabul edildi. Üstlenilen iş ve kapsamı görev kaydı veya PR ile izlenir. Ekip üyesi farklı bir iş alanından yeni görev alabilir.
- Kod paylaşımı ve inceleme mevcut K-002 düzeniyle yürütülür.

### G-005

- Sabit senaryo/tohum kümesi, tekrar sayısı, zaman sınırı ve donanım bilgisi kayda geçirilmeli.
- Başarı, süre, düğüm sayısı ve yol maliyeti tanımları kesinleşmeli; başarısız koşuların raporlaması açıklanmalı.
- İki yönteme aynı senaryoları veren deney düzeni ve ham sonuç saklama biçimi belirlenmeli.
- Belge teslimi PR #23 ile tamamlandı. [Protokol](hafta-06/g-005-deney-plani.md) uygulanınca gerçek ortam bilgileri ve sonuçlar deney kaydına eklenecek.

### G-006

- Özel repo kullanıcının GitHub hesabında açılmış olmalı; mevcut proje dosyaları `main` dalına aktarılmalı.
- Yerel Git deposu uzaktaki repo ile eşleşmeli; kişisel yerel dosyalar sürüm kontrolüne alınmamalı.
- Taşınabilir AGENTS.md ve PR şablonu mevcut olmalı; README ve K-002 komutla kontrol düzenini açıklamalı.
- Zamanlanmış kontrol kurulmamalı. Ekip davetleri bu işin dışında; kullanıcı adları henüz bilinmiyor.
- Doğrulama (2026-10-30): GitHub API üzerinden repo sahibinin `yigitbstnci`, görünürlüğün özel ve varsayılan dalın `main` olduğu doğrulandı. İlk yüklemede yerel ve uzak commit eşleşti; çalışma alanı temiz ve 10 proje dosyası sürüm kontrolünde. Yerel belge bağlantıları ve PR şablonu kontrol edildi. Zamanlanmış kontrol kurulmadı. Uygulama kodu henüz bulunmadığından algoritma testi yapılmadı.

### G-007

- Ayrıntılı teslim ölçütleri [6. hafta görev dağılımında](hafta-06/README.md).
- Üç algoritma, küçük bir örnek, en az iki birincil kaynak, garanti koşulları ve veri/deney tasarımına etkiler açıklanmış olmalı.
- Araştırma belgesi PR #22 ile tamamlandı ve [ortak tasarımla](tasarim.md) eşleştirildi. Ekip model onayı [karar kaydında](kararlar.md), algoritma uygulaması ayrı görevlerde izlenir.

### G-014

- Dört teslimin S-001 örneği, R8 sınırı, koşu durumları ve sayaçlar ortak tasarımda eşleştirildi. R8 düzeltmesi [PR #26](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/26) ile ana dala girdi.
- Yiğit’in talebiyle #14 kapatıldı; açık kalan ekip teyidi ve S-001 anlatım kaydı [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30) kapsamında tamamlanarak [kapanış notlarına](hafta-06/README.md#kapanış-notları) işlendi. 7. hafta kod zinciri aşağıdaki görevlerde ayrı izlenir.

## Model kararları ve kod entegrasyonu

[#14](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) 6. haftanın tek takip kaydıdır. G-014 model ve veri sözleşmesi kararları, G-007 algoritma araştırması ve G-005 deney planı burada izlenir. Önceki #3 ve #4 kayıtları taşıma nedeniyle kapatıldı. Belge uyumu [ortak tasarımda](tasarim.md), ekip kararları [karar kaydında](kararlar.md). K-005, K-007 ve K-008 kararlarının ekip teyidi ile S-001 üzerinden ortak anlatım kaydı [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30) altında tamamlandı.

### 7. hafta — iki aşamalı çalışma (K-011)

**A aşaması: Tek ajanlı ilk çalışan bütün.** Önce G-008 veri okuma; ardından doğrulayıcı, senaryolar ve A* üzerinde paralel çalışma. Referans çözücünün çapraz kontrolü doğrulayıcı hazır olunca yapılır. Son teslim PP'den bağımsız tek ajan çalıştırmasıdır: S-001 A ajanı için bağımsız doğrulanmış rota, SoC=4, makespan=4 ve tek çalıştırma komutu.

**B aşaması: Çok ajanlı ilk taslak.** A aşamasının kabulünden sonra PP ve çok ajanlı çalıştırma entegrasyonu. Hazır kod uygunsa ilerlenir; PP'nin kapsamlı tamamlanması 9. hafta hedefi olarak kalır, 8. hafta vizedir.

| Aşama | İş | Issue | Teslim / mevcut PR |
| --- | --- | --- | --- |
| A — temel | G-008 · Veri tipleri ve senaryo okuma | [#15](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/15) | PR #8 |
| A — paralel | G-009 · Bağımsız doğrulayıcı | [#16](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/16) | PR #9 |
| A — paralel | G-010 · Senaryolar ve referans çözücü | [#17](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/17) | PR #10; çapraz kontrol G-009 ile |
| A — paralel | G-011 · Kısıtlar ve uzay-zaman A* | [#18](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/18) | PR #11 |
| A — bütünleştirme | G-013 · Tek ajan çalıştırma alt görevi | [#32](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/32) | [PR #41](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/41); PP’den bağımsız |
| B | G-012 · Öncelikli planlama | [#19](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/19) | PR #12 |
| B — bütünleştirme | G-013 · Çok ajanlı çalıştırma ve gösterim | [#20](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/20) | PR #13; #32 ve G-012 sonrası |

**Çalışma sırası ile PR taban zinciri farklıydı.** İlk katkılar #8–#13 zincirine açıldı. Entegrasyonda önce #8–#11, sonra PP’den bağımsız #41 ve ardından #12 ile #13 ana dala alındı. #13’ün farkı, #41’in üzerine çok ajanlı kullanım ve ilgili testleri ekleyecek biçimde güncellendi.

**Dört kişilik paylaşım:** Veri/senaryo (G-008/G-010), doğrulayıcı (G-009), A* (G-011), çalıştırma entegrasyonu (G-013) ayrı iş paketleridir. İnsan sorumlular henüz atanmadı; işi üstlenen kişi ilgili issue'ya kaydedilir. Mevcut katkılar yeniden yaptırılmaz; üstlenen kişi kodu anlayıp test eder ve eksikleri tamamlar. A aşamasından sonra PP ve çok ajan entegrasyonu görev bazında paylaşılır.

### 7. hafta — bütünleştirme kanıtı

- **G-013 tek ajan alt görevi (#32) tamamlandı.** Berkay’ın [PR #41’i](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/41) `fefe882` ile birleşti. 477 test geçti. S-001 A ajanı PP modülü yüklenmeden doğrulandı (SoC 4, makespan 4). Başlangıçta hedefte kalma, geçersiz girdi ve zaman aşımı sınandı.
- **G-012 öncelikli planlama (#19) tamamlandı.** Berkay’ın [PR #12’si](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/12) `5f77d18` ile birleşti. 503 test geçti. S-001 doğrulandı; çözülebilir S-003-cep için PP sonucu `COZUM_BULUNAMADI`. G-005 seçenekleri ve K-009 sayaçları [tasarımda](tasarim.md#uygulama-durumu--g-012-ve-g-013) kayıtlı.
- **G-013 çok ajanlı çalıştırma (#20) tamamlandı.** Berkay’ın [PR #13’ü](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/13) `ccf7d73` ile birleşti. 515 test geçti. S-001 tek ve iki ajan komutları çalıştı. S-002’nin zaman aşımı ve çözüm bulunamadı durumları korunurken kanıt etiketi ayrı raporlandı.

### 7. hafta kapanışı

- Durum tamamlandı. Yiğit, 11 Kasım 2026’da 7. haftanın ekip içi kısa anlatımının da yapıldığını bildirdi ve haftanın kapatılmasını istedi.
- Teknik teslim ve doğrulama kanıtları [bütünleştirme kaydında](#7-hafta--bütünleştirme-kanıtı), manuel demo kabulü [G-015 / #36](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/36) altında tutulur.
- 9. haftada PP'nin kapsamlı testleri ve CBS geliştirmesiyle devam edilecek.

## 9. hafta — dört paralel görev

7. haftanın tamamlanan bileşenleri yeniden yapılmayacak. 8. hafta vizeye ayrılmıştır. Kullanıcının istediği dört ayrı görevin güncel durumu aşağıdadır; G-016/G-017 teslimleri 16 Kasım, G-018/G-019 teslimleri 18 Kasım 2026'da doğrulanıp birleştirildi. Dört işin teknik kabulü tamamlandı; bu haftanın ekip içi anlatımının yapıldığı teyit edilmedi.

| İş | Sorumlu | Durum | Teslim ve kabul koşulları |
| --- | --- | --- | --- |
| G-016 · PP sağlamlık testleri ve hata düzeltmeleri | Atanmadı; PR katkısı: Melhisk03 | Tamamlandı; Codex komutla inceledi | [#44](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/44), [PR #50](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/50) |
| G-017 · Ortak A* üzerinde temel CBS sürümü | Atanmadı; PR katkısı: Melhisk03 | Tamamlandı; Codex komutla inceledi | [#45](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/45), [PR #51](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/51) |
| G-018 · Tekrarlanabilir deney haritaları ve senaryo kümesi | berkay-yalcinn | Tamamlandı; Codex komutla inceledi | [#46](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/46), [PR #53](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/53) |
| G-019 · Deney çalıştırıcısı ve ham sonuç kayıt altyapısı | berkay-yalcinn | Tamamlandı; Codex komutla inceledi | [#47](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/47), [PR #54](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/54) |

Ayrıntılı kapsam ve kabul koşulları yukarıdaki issue'lardadır; burada tekrar edilmez. Dört kişi birer iş üstlenebilir; tek sorumlu issue üzerinde kaydedilir. İnceleme Agents tarafından kullanıcı komutuyla, birleştirme mevcut yetki kurallarıyla yapılır.

- G-016 mevcut PP'yi test eder; G-017 mevcut A* üzerinde CBS ekler. İkisi mevcut küçük senaryolarla bağımsız başlayabilir. Ortak A*/kısıt düzeltmeleri issue üzerinden koordine edilir.
- G-018 üretici ve 27 JSON + manifest teslim eder. G-019 aynı manifest sözleşmesiyle fixture üzerinden başlayabilir; gerçek manifestle son kontrol G-018'e bağlıdır.
- G-019, CBS olmadan PP ile doğrulanabilir. Gerçek iki yöntemli pilot entegrasyonu 10. haftada; ana deney ve analiz 11. haftada yürütülecek. CBS sonucu uydurulmaz.
- Dosya ve ortak arayüz sınırları issue'larda belirtilmiştir: CBS planlayıcı kayıt tablosunu, harita görevi üretici/manifesti, deney görevi sonuç dosyalarını yönetir. Diğer görevler ortak dosyaları eşzamanlı değiştirmez.

Hafta çıkışı: PP için genişletilmiş doğrulama kanıtı, küçük örneklerde çalışan temel CBS, tekrar üretilebilir 27 ana senaryo ve PP ile doğrulanmış deney kayıt altyapısı. Tam performans karşılaştırması bu hafta tamamlanmış sayılmaz.

### 9. hafta — ilk entegrasyon kanıtı

- **G-016 / #44 tamamlandı.** Melhisk03'ün [PR #50](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/50) tesliminde incelenen commit `158ce9b`, birleşme `63f1603`. PP rezervasyon sırasında süre dolunca plansız `ZAMAN_ASIMI` döndürüyor. Güncel main ile 523 test geçti. Davranış tablosu, 60 sabit tohumun üretimi ve 57 geçerli planın referans karşılaştırması [teslim notunda](hafta-09/g-016-pp-dogrulama.md). PP'nin 36/39/41 tohumlarında plan bulamaması çözümsüzlük kanıtı değildir.
- **G-017 / #45 tamamlandı.** Melhisk03'ün [PR #51](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/51) tesliminde incelenen commit `eaf4f68`, birleşme `f85fd66`. Güncel main ile tek başına 532 test geçti. CBS'nin S-001 / S-001-K / S-003-cep SoC değerleri 9 / 8 / 11; Manhattan ve BFS sonuçları referans optimumlarla eşleşti ve bağımsız doğrulandı. Çatışma türleri, hedef işgali, başlangıç=hedef, dal yalıtımı ve ortak süre sınırı [teslim notunda](hafta-09/g-017-cbs-ilk-surum.md).
- **Birleşik doğrulama:** macOS 27.2.1, Apple M3, Python 3.13.2, pytest 9.2.0. `python -m pytest -q -s` ile iki PR'ın birleşik ağacında 540 test geçti; birleşme sonrası gerçek main `f85fd66` üzerinde `python -m pytest -q` ile yine 540 test geçti. Main'in Git ağaç kimliği, önceden sınanan birleşik ağaçla aynı: `4e0f3919049619df8579565f8e61900a312d40fa`. Çakışma ve `git diff --check` hatası yok.
- **CLI doğrulaması:** [README komutları](../README.md#çalıştırma) ile tek ajan (SoC 4 / makespan 4), PP (9 / 5), CBS (9 / 5), CBS BFS/kare/JSON ve S-001-K / S-003-cep çalıştırmaları doğrulandı. S-001 CBS sayaçları 4 A* çağrısı, 18 alt seviye genişletme, 1 üst seviye genişletme ve 3 üst seviye üretme. Koridorda CBS 0,05 saniyede, PP sıfır sınırla plansız/maliyetsiz `ZAMAN_ASIMI` verdi; etiket ayrı kaldı. PP varsayılan sınırda koridor ve cep örneklerinde `COZUM_BULUNAMADI` verdi; üst seviye sayacı `None`.
- **İnceleme ve sınır:** Yiğit'in komutuyla Codex değerlendirdi; ayrı insan onayı olarak sunulmaz. Zorunlu ayrı onay ve CI kontrolü tanımlı değildi; sonuçlar yerel doğrulamadır. İnceleme kanıtları [#50 değerlendirmesinde](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/50#pullrequestreview-5926063747) ve [#51 değerlendirmesinde](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/51#pullrequestreview-5926072635). #44 ve #45 kapandı. G-018 / #46 ile G-019 / #47 açık; haftanın tamamlandığı veya pilot/ana deneylerin yapıldığı anlamına gelmez.

### 9. hafta — ikinci entegrasyon kanıtı

- **G-018 / #46 tamamlandı.** Berkay'ın [PR #53](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/53) tesliminde incelenen commit `5cd0712`, birleşme `de6a34f`. Güncel main `d9c86d5` ile 632 test geçti. `python scripts/generate_scenarios.py --check` macOS'ta da 27 senaryo ve manifestin kayıtlı içerikle bayt bayt aynı olduğunu doğruladı. Geometri, yerleşim, hash, üretim denemesi sınırı ve tekrar üretim kanıtları [teslim notunda](hafta-09/g-018-harita-uretimi.md).
- **G-019 / #47 tamamlandı.** Berkay'ın [PR #54](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/54) tesliminde incelenen commit `900f626`, birleşme `a99739c`. Tek başına 567 test geçti; gerçek G-018 manifestini bekleyen bir test atlandı. İki PR birleşince gerçek manifest testi de geçti: `python -m pytest -q` ile 660 test, atlanan yok. [Kayıt ve ölçüm sözleşmeleri](hafta-09/g-019-deney-altyapisi.md).
- **Birleşik doğrulama:** macOS 27.2.1, Apple M3, CPython 3.13.0 ve pytest 9.2.0. Birleşme sonrası gerçek main `a99739c` üzerinde de 660 test geçti. Son Git ağacı önceden sınanan ağaçla aynı: `0b44cd06c881b5e40d61f76f5e93e6576f61f208`. Çakışma ve biçim hatası yok. Gerçek manifestle CLI dry-run 60 benzersiz koşu (6 pilot + 54 ana) üretti; yöntem eşleri aynı yol/hash'i kullanıyor ve S-003-cep matriste yok.
- **Gerçek CLI ve kalan kapsam:** Temiz main'de üç PP doğrulama koşusu, ham kayıt tutarlılığı ve eski dosyayı ezmeme [D-001](deneyler.md#d-001--g-019-pp-kayıt-altyapısı-doğrulaması) kapsamında doğrulandı. Tam iki yöntemli pilot 10. hafta, ana deneyler 11. hafta kapsamındadır; bu kabul bunların yapıldığını göstermez.
- **İnceleme ve ortak kayıtlar:** [#53 değerlendirmesi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/53#pullrequestreview-5947354350), [#54 değerlendirmesi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/54#pullrequestreview-5947366905). Kullanıcı komutuyla Codex değerlendirdi; ayrı insan onayı değildir. Zorunlu ayrı onay veya CI kontrolü tanımlı değildi; sonuçlar yereldir. İki PR'daki açık ortak kayıt maddeleri repo düzeni ve kullanıcı teyidine uygun olarak entegrasyonda tamamlandı. Berkay'ın sorumluluğu GitHub ataması ve üstlenme yorumlarından doğrulandı.

## 10. hafta — dört kişilik görev dağılımı

Haftanın hedefi CBS'nin kapsamlı doğrulamasını tamamlamak, iki yöntemli gerçek pilotu yürütüp bağımsız denetlemek ve 11. haftanın ana deneylerine hazır olmaktır. Önce tek issue'da toplanan G-020 kapsamı kullanıcının talebiyle dört ayrı teslim olarak düzenlendi; kalıcı görev kimlikleri korunur, numaralar çalışma sırasını göstermez.

| İş | Sorumlu | Gözden geçiren | Durum | Bağımlılık / kabul koşulları |
| --- | --- | --- | --- | --- |
| G-021 · CBS kapsamlı doğrulama ve hata düzeltmeleri | Atanmadı | Agents (Yiğit'in komutuyla) | Bekliyor | Tamamlanan G-017 üzerinden başlayabilir; [#58](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/58). |
| G-020 · Altı pilot koşusu ve ham kayıt teslimi | Atanmadı | Agents (Yiğit'in komutuyla) | Bekliyor | Hazırlık paralel; nihai koşu G-021'in kabul edilmiş kod sürümünü içermeli; [#56](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/56). |
| G-022 · Pilot sonuçlarının bağımsız denetimi | Atanmadı | Agents (Yiğit'in komutuyla) | Bekliyor | Denetim aracı hazırlığı paralel; son kabul G-020'nin gerçek ham kayıtları üzerinden; [#59](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/59). |
| G-023 · Pilot değerlendirmesi ve ana deney hazırlığı | Atanmadı | Agents (Yiğit'in komutuyla) | Bekliyor | Harita/matris hazırlığı paralel; nihai geçiş G-021, G-020 ve G-022 kabulünden sonra; [#60](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/60). |

Her kişi bir işi üstlenebilir; insan sorumlusu issue üzerinden kaydedilir. Ayrıntılı kapsam ve kabul ölçütlerinin asıl kaydı issue'lardır. Dört iş aynı anda hazırlığa başlayabilir; nihai teslim bağımlılıkları birbirinden ayrıdır. G-020 yalnızca koşu/kanıt üretim ölçütleriyle kapanır, G-022'nin kapanmasını beklemez; pilotun bağımsız kabulü G-022'ye aittir. Bu ayrım döngüsel beklemeyi önler.

### Teslim ve dosya sınırları

- G-021: `docs/hafta-10/g-021-cbs-dogrulama.md`, CBS regresyon testleri/fixture'ları ve yalnızca kanıtlı algoritma düzeltmeleri.
- G-020: `docs/hafta-10/g-020-iki-yontemli-pilot.md` ve `docs/hafta-10/kanit/g-020-pilot/` altında metadata, CSV ve altı ham JSON; gerekirse koordineli çalıştırıcı düzeltmesi.
- G-022: `docs/hafta-10/g-022-pilot-denetimi.md` ve bu işe özel denetim aracı/testleri. G-020'nin kanıtını değiştirmeden okur.
- G-023: `docs/hafta-10/g-023-pilot-degerlendirme.md`; sonuç yorumu, 27 senaryo/54 koşu hazırlığı, geçiş kararı ve gerçek ekip anlatımı kaydı.

Bunlar planlanan teslim yollarıdır; dosyaların veya sonuçların hazır olduğu anlamına gelmez. Ortak A*/kısıt/runner değişiklikleri issue üzerinden koordine edilir. Ortak README/tasarım/karar/görev/günlük/deney kayıtlarını Agents komutla entegrasyonda günceller; katkı sahipleri kendi teslim dosyalarını hazırlar.

Hafta çıkışı: Kabul edilmiş CBS doğrulaması, aynı sürüm ve makinede altı gerçek PP/CBS pilot kaydı, bağımsız denetim, engel kalmamış ana deney hazırlığı ve gerçekleşmiş ekip anlatımı. D-001'in eski PP koşuları yeni pilotun yerine geçmez. Ana 54 koşu ve kapsamlı performans analizi 11. haftada yürütülür; 10. haftada ana matris için yalnızca dry-run yapılır.

## Yeni iş kaydı

Kalıcı G-... kimliği, kapsam, sorumlu, gözden geçiren, durum, bağımlılıklar ve tamamlanma ölçütü ekle. İş sırasında değiştirilmesi beklenen dosya/bileşenleri belirt. Bitişte doğrulama kanıtını ve varsa inceleme sonucunu kaydet. Yeni uygulama işleri, problem ve arayüzler netleştikçe bu panoya eklenir.
