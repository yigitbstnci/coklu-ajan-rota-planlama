# Görev Panosu

Durumlar: Bekliyor, Devam ediyor, Engelli, İncelemede, Tamamlandı. İnsan sorumlusu ve gözden geçireni belli olmayan işleri atanmış gibi gösterme. Codex katkısını çalışma günlüğünde kaydet. Tamamlanma ölçütü ve gerekli doğrulama karşılanmadan işi tamamlandı yapma.

## Ekip

Ekip işleri farklı alanlardan görev bazında üstlenir (K-010). İş alanları [README](../README.md) içinde. Ortak GitHub deposu ve komutla PR inceleme düzeni K-002 ile seçildi; bu dosya asıl görev panosudur.

## Genel yol haritası — 6–12. haftalar

**10. hafta tamamlandı.** Dört teslim ve ekip anlatımı [kapanış kaydında](#10-hafta-kapanışı) doğrulandı. Önceki haftaların kabul kayıtları aşağıda korunur; 8. hafta vizeye ayrılmıştı. 11. haftanın dört teslimi kabul edildi; [kapanış kaydı](#11-hafta-kapanışı) PR #80 entegrasyonuyla tamamlanır. Sıradaki kapsam 12. haftadır.

Proje: Çoklu Ajan Rota Planlama. Hedef: 6–12. haftaları kapsayan takvimin sonunda, 13. haftaya sunuma hazır girmek. Kullanıcının isteğiyle 8. hafta vizeye ayrılmıştır; altı aktif proje haftası vardır. Aşağıdaki takvim önerilen yol haritasıdır; tamamlanmış işleri göstermez.

| Hafta | Ana çalışma | Hafta sonunda hedeflenen çıktı |
| --- | --- | --- |
| 6 | Ortak karar oturumu ve S-001 üzerinden problem, veri, algoritma ve deney taslaklarını paralel hazırlama; hafta sonunda uyum kontrolü ve ekip içi anlatım. | Ortak proje tanımı, iş bölümü ve teknik tasarım. |
| 7 | S-001’in tek ajanlı sürümünde senaryo okuma → A* → bağımsız doğrulama → sonuç gösterimi akışını birleştirme; ardından rezervasyon ve öncelikli planlamaya başlama. | Tek komutla çalıştırılabilen, rotası doğrulanan ilk bütün ve temel yöntemin ilk taslağı. |
| 8 | Vize haftası — proje görevi planlanmaz. | Sınavlara ayrılmış hafta. |
| 9 | Öncelikli planlamayı tamamlama; bekleme, kavşak ve dar geçit testlerini yapma. Ortak A* üzerinden CBS geliştirmesine paralel başlama. | Test edilmiş temel yöntem ve CBS'nin ilk sürümü. |
| 10 | CBS'yi tamamlayıp çatışma çözümünü test etme; iki yöntemi ortak deney düzenine bağlama. Harita çeşitlerini tamamlayıp pilot deneylerle hataları giderme. | Aynı senaryolarda çalışan iki yöntem ve doğrulanmış karşılaştırma altyapısı. |
| 11 | Sabit aile kurallarında farklı ajan sayıları ve harita türleriyle deneyleri yürütme; süre, başarı, düğüm sayısı ve yol maliyetini analiz etme. | Sonuç tabloları/grafikleri, başarısızlık analizi ve rapor taslağı. |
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

## 10. hafta — G-021 ve G-020 kabulü

20 Kasım 2026'da kullanıcı sırasıyla PR #62 ve #61'in incelenip uygun olanların birleştirilmesini istedi. Kabul sırası ve kapsam aşağıdadır. Sorumlu ataması yapılmadı; iki PR da `yigitbstnci` hesabından teslim edildi, inceleme Codex tarafından kullanıcı komutuyla yürütüldü. Bu değerlendirme bağımsız insan onayı değildir.

| İş | Sorumlu | Durum | Kabul ve teslim |
| --- | --- | --- | --- |
| G-021 · CBS kapsamlı doğrulama | Atanmadı | Tamamlandı; Codex komutla inceledi | [#58](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/58), [PR #62](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/62) |
| G-020 · Altı pilot koşusunun üretimi ve ham kayıt teslimi | Atanmadı | Tamamlandı; Codex komutla inceledi | [#56](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/56), [PR #61](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/61) |
| G-022 · Pilot sonuçlarının bağımsız denetimi | Atanmadı | Tamamlandı; Codex komutla inceledi | [#59](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/59), [PR #64](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/64), [denetim raporu](hafta-10/g-022-pilot-denetimi.md) |
| G-023 · Pilot değerlendirmesi ve ana deney hazırlığı | Atanmadı | Tamamlandı; Codex komutla inceledi | [#60](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/60), [PR #66](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/66) |

- **Önce G-021:** İncelenen commit `9fe729f`, birleşme `309b623`. Güncel main `4dcf5b9` ile `python -m pytest -q -s` komutunda 696 test geçti. 32/32 referans karşılaştırması tamamlandı: çözülebilir 22 örnekte CBS planı bağımsız doğrulandı ve SoC optimumla eşleşti; referansın kanıtlı çözümsüz bulduğu 10 örnekte CBS zaman aşımı verdi. Mevcut testleri genişleten 3–4 ajan etkileşimleri, ortak süre sınırı ve sayaçlar [teslim notunda](hafta-10/g-021-cbs-dogrulama.md). Gerçek CLI'da CBS 9/8/11, S-001 tek ajan/PP 4/9 SoC değerleri korundu. İnceleme ağacı `80816af445639da892e731492d6391290aa625f4` ile birleşen ağacın eşitliği doğrulandı.
- **Ardından G-020:** İncelenen teslim commit'i `e6049c3`, birleşme `c85d565`. Metadata'daki temiz üretim commit'i `9fe729f`, önce kabul edilen G-021 sürümüdür. Altı koşu tek sürüm/makinede, Manhattan ve PP `id` ile sırayla, 30 saniye sınırında yapılmış. Üretim ve teslim kopyalarında `--verify` geçti; sekiz dosya orijinalle bayt bayt eşleşti. Girdi hash'leri üretim commit'inden kontrol edildi ve dört başarılı ham rota doğrulandı. [D-002](deneyler.md#d-002--g-020-altı-koşuluk-pilot-teslimi), koşu/prova ayrımını ve ekipçe erişilebilir ham kanıtları bağlar. G-022'ye [nihai commit/path devri](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/59#issuecomment-7022438816) mevcut.
- **Ortam ve son uyum:** macOS 27.2.1, Apple M3, CPython 3.13.0, pytest 9.2.0. Çakışma/biçim hatası yok. PR #61 yalnızca belge/ham kanıt ekledi; son main'in uygulama, test, script ve senaryo içerikleri 696 testin geçtiği sürümle aynı olduğundan paket tekrar çalıştırılmadı. Son birleşik ağaç `d9df3a77746cf4758bede2104983d7d9349df232`. Zorunlu ayrı onay/CI kontrolü tanımlı değildi; test sonuçları yereldir. [#62 incelemesi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/62#pullrequestreview-5983580779), [#61 incelemesi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/61#pullrequestreview-5983609176).
- **Kalan kapsam:** G-020'nin kapanışı üretim/teslim ölçütlerine dayanır; G-022 bağımsız denetimi veya G-023 değerlendirmesi tamamlanmış sayılmaz. Hafta kapanışı ve gerçek 54 ana deney bu incelemenin kapsamı dışında kaldı.

## 10. hafta — G-022 denetim teslimi

- G-022, G-020'nin sabitlenmiş altı koşusunu ve üretim commit'indeki senaryoları esas aldı. Sekiz teslim dosyası, dört ham rota ve altı koşunun durum/süre/sayaç kayıtları [rapordaki kontrollerden](hafta-10/g-022-pilot-denetimi.md) geçti. Yeni 23 denetim testi ve tam pakette 719 test geçti.
- **Kabul (20 Kasım 2026):** Kullanıcı komutuyla Codex, #59'un altı kabul koşulunu doğruladı. İncelenen commit `16d37b2`, birleşme `76e1b60`; #59 kapandı. Güncel main `a6a7e52` ile `python -m pytest -q` komutunda 719 test geçti. Gerçek kanıtta `--verify` ve üretim/teslim commit'lerine sabitlenen denetim başarılı: 6/6 kayıt, 4/4 rota, 8/8 teslim dosyası. Kanıtın önceki/sonraki hash'leri aynı; planlayıcı ve senaryo kodu korunuyor. İncelenen Git ağacı `f74d5bb2d08f33fce77bb873cad7e5d41c341f21`, birleşen main ile eşleşti. [İnceleme kaydı](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/64#pullrequestreview-5994011296).
- Ortam macOS 27.2.1 / Apple M3 / CPython 3.13.0 / pytest 9.2.0. Zorunlu ayrı onay veya CI kontrolü tanımlı değildi; sonuçlar yereldir. Codex değerlendirmesi bağımsız insan onayı değildir. İnsan sorumlusu atanmadı. G-023 değerlendirmesi/ana deney hazırlığı açık kalır; bu kabul ana 54 koşunun veya haftanın tamamlandığı anlamına gelmez.
- **Eski plan PR'ı:** [#57](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/57) `52b9d78` sürümünde G-021/G-020 durumlarını Bekliyor gösteriyor ve güncel main ile görev/günlük belgelerinde çakışıyor. Birleştirilmedi; [somut düzeltme geri bildirimi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/57#pullrequestreview-5994010430) bırakıldı. Plan ayrıntıları güncel kabul geçmişiyle uzlaştırılmadan ikinci çelişkili durum tablosu eklenmemeli.

## 10. hafta — G-023 değerlendirme ve hazırlık teslimi

- [Değerlendirme](hafta-10/g-023-pilot-degerlendirme.md) kabul edilen pilot kümesinin altı koşusunu, yöntem başına durum/payda/süre özetini ve ortak çözümlerin maliyet farkını içerir. G-021/G-020/G-022 kabul kanıtları teknik geçiş tablosunda bağlıdır.
- 27 senaryo/manifest tekrar üretimi, 54 benzersiz koşuluk ana dry-run, tam girdi hash'leri ve protokol ayarları doğrulandı. Mevcut üretim/deney testlerinde 120 test geçti. Hazırlık kaydı [D-003'te](deneyler.md#d-003--g-023-pilot-değerlendirmesi-ve-ana-deney-hazırlığı).
- **Kabul (20 Kasım 2026):** İncelenen `e4071e3`, `aa2d42a` ile main'e alındı; #60 kapandı. Güncel main ile 120 ilgili test, 27 senaryoda bayt eşitliği, 54 koşuluk CLI dry-run ve 27 tam hash/yol/ayar çifti yeniden doğrulandı. Altı tablo satırının süre, durum, maliyet, sayaç ve etiketleri ham JSON ile eşleşti; başarı paydaları, iki başarılı örnekten medyanlar ve ortak çözümlerin sıfır maliyet farkı yeniden hesaplandı. Yerel 102 belge bağlantısı ve biçim kontrolü geçti. Uygulama ve ham kanıtlar değişmedi; tam paket gereksiz yere tekrar çalıştırılmadı. [İnceleme](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/66#pullrequestreview-5994193977).
- Ortam CPython 3.13.0 / pytest 9.2.0, macOS 27.2.1 / Apple M3. İncelenen birleşik ağaç `db760a313444eb66d22a755b24899fe6969cb8f8` ile gerçek main eşleşti. Zorunlu ayrı onay/CI kontrolü yoktu; değerlendirme Codex tarafından PR sahibinin hesabından yapıldı, bağımsız insan onayı değildir. Ana 54 deney yürütülmedi.

### 10. hafta kapanışı

G-021, G-020, G-022 ve G-023 kabul edildi. Yiğit'in 20 Kasım'da ekip anlatımının gerçekleştiğine dair verdiği doğrudan teyit kaynak sohbetten doğrulandı; kullanıcı ek not istemediği için katılımcı/açık soru ayrıntıları eklenmedi veya uydurulmadı. Bu kapsamla 10. hafta tamamlandı; 11. haftanın ana deney yürütmesine hazırlık kontrolleri hazırdır. Gerçek 54 ana koşu ve analizi sonraki iştir. Eski plan PR #57 kapanış sırasında aynı sürümle açık kalmıştı; bu durum tamamlanan teslimleri geri almadı.

**24 Kasım yeniden kontrolü:** #56/#58/#59/#60 kapalı ve ilgili #61/#62/#64/#66 birleşmeleri güncel main'in geçmişinde. Temiz `48df685eb8f84799922d0f7cf226fdf3775c3435` üzerinde 719 test, pilotun 6/6 kayıt / 4/4 rota / 8/8 dosya denetimi ve 27 senaryo / 54 koşu hazırlığı yeniden başarılı. [Komut, ortam ve sınırlar](deneyler.md#24-kasım-2026--hazırlığın-yeniden-kontrolü). #57'nin `52b9d78` sürümündeki eski durum tablosu birleştirilmedi; sonraki kabul kayıtları planın yerini aldığı için PR [kapanış gerekçesiyle](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/57#issuecomment-7143843276) kapatıldı. Önceki inceleme ve plan geçmişi korunur.

11. haftaya geçişi engelleyen teknik bulgu gözlenmedi. Gerçek 54 ana koşu ve analizi bu kontrolde yapılmadı. Bu sohbetin kontrol talebi yeni görev açmayı kapsamıyordu; Codex'in yanlışlıkla açtığı #68–#71, uygulanmadan ve tamamlandı sayılmadan geri çekilip kapatıldı.

## Yeni iş kaydı

Kalıcı G-... kimliği, kapsam, sorumlu, gözden geçiren, durum, bağımlılıklar ve tamamlanma ölçütü ekle. İş sırasında değiştirilmesi beklenen dosya/bileşenleri belirt. Bitişte doğrulama kanıtını ve varsa inceleme sonucunu kaydet. Yeni uygulama işleri, problem ve arayüzler netleştikçe bu panoya eklenir.


## 11. hafta — Ana deney teslimleri

29 Kasım 2026: Yiğit'in komutuyla Agents kabul incelemesi yaptı. Geçerli dağılım #72–#75'tir; eski #68–#71 kullanılmaz.

| İş | Sorumlu | İnceleyen | Durum ve teslim | Bağımlılık |
| --- | --- | --- | --- | --- |
| G-024 — Rastgele 18 koşu, denetim ve analiz | berkay-yalcinn | Agents, komutla | Tamamlandı; [#72](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/72), [PR #77](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/77), teslim `e464942`, birleşme `58e87a0` | G-023 |
| G-025 — Depo 18 koşu, denetim ve analiz | berkay-yalcinn | Agents, komutla | Tamamlandı; [#73](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/73), [PR #78](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/78), teslim `df9c658`, birleşme `d337ad6` | G-023 |
| G-026 — Darboğaz 18 koşu, denetim ve analiz | berkay-yalcinn | Agents, komutla | Tamamlandı; [#74](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/74), [PR #79](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/79). Kanıt ve düzeltilmiş rapor teslimi `c4e8abb`; `4904139` birleşmesiyle main'dedir. | G-023 |
| G-027 — 54 koşunun çapraz denetimi, karşılaştırma ve rapor taslağı | berkay-yalcinn | Agents, komutla | Kabul edildi; [PR #80](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/80) entegrasyonu; [#75](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/75) | G-024/G-025/G-026 |

Kabul kanıtı ve değişmez teslim bağlantıları [D-004](deneyler.md#d-004--11-hafta-ana-deney-teslimlerinin-kabulü) kaydındadır. Her aile 9 senaryo/18 koşu, bağımsız rota ve maliyet doğrulaması, üç tekrar üretilebilir grafik, en az iki kanıtlı vaka ve kısa rapor teslim etti. İnsan incelemesi uydurulmadı; depo sahibinin hesabından Agents incelemesi yapıldı. Zorunlu ayrı onay veya CI kontrolü bulunmuyordu; main yetki kuralları değiştirilmedi.

Bu kabul incelemesi G-027'nin dört kişilik plan içindeki bağımsız çapraz analiz ve rapor tesliminin yerine geçmez. Ekip anlatımı teyit edilmedi; 11. hafta kapanmadı.


### 11. hafta kapanışı

2 Aralık 2026: G-024/G-025/G-026 main'dedir. G-027 / [PR #80](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/80) için 54 kaydın denetimi, birleşik tablo/üç grafik, hata analizi ve rapor taslağı doğrulandı; 773 test geçti. [D-005](deneyler.md#d-005--g-027-çapraz-analiz-kabulü) ayrıntılı kabul kanıtıdır.

Yiğit'in talebiyle gerçek anlatım teyidi koşulunun yerini [ekip anlatım belgesi](hafta-11/ekip-anlatimi.md) aldı ([K-013](kararlar.md#k-013--11-hafta-anlatım-belgesi)). Belge hazır; toplantı yapılmış sayılmadı. Güncel koşullar karşılandı ve PR #80'in main'e birleşmesiyle G-027 ve 11. hafta tamamlanır. Sıradaki iş 12. hafta rapor, sunum, demo/yedek video ve provadır; bu incelemede yeni issue açılmadı.

### G-028 — CBS kardinal çatışma önceliği

- Sorumlu ve gözden geçiren Atanmadı. Durum tamamlandı. [PR #81](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/81) ana dalda. Bağımlılık G-017, G-021, G-027. [D-006 kanıtı](deneyler.md#d-006--cbs-çatışma-önceliği) ve [doğrulama](calisma-gunlugu.md#2026-12-13--g-028-cbs-optimizasyon-deneyi).
- CBS ve CLI'da isteğe bağlı seçim, referans testleri ve ayrı deney kaydı. Kabul için temel davranış korunmalı, bağımsız doğrulama ve küçük örneklerde optimum kontrolleri geçmeli, 27 senaryoda aynı süre sınırıyla başarı, eşleşmiş SoC, süre ve düğüm sayıları karşılaştırılmalı.

### G-030 — Tek kapıda çizelgeleme destekli CBS

Sorumlu ve gözden geçiren Atanmadı. Durum tamamlandı. [PR #83](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/83) fcd06eb ile ana dalda. G-028 (#81) tabanında CBS, CLI ve deney araçları. G-029 yerel ölçümleri araştırma motivasyonudur. Kabul için alt sınır gerekçesi, kısıtsız geri dönüş, bağımsız referans testleri, eş girdili karşılaştırma ve 30 saniyede %85 üstü başarı hedefi incelenecek. Eski deneyler korunacak.

[Kaynak ve gerekçe](g-030/arastirma.md), [D-008](deneyler.md#d-008--tek-kapı-çizelgelemesi) ve [sonuçlar](g-030/sonuclar.md) hazır. Yeni 30 girdinin 29'unda hedef karşılandı. 939 test ve D-008 denetimi geçti.

### G-031 — Bağımsız tohumlar ve geometri deneyi

Sorumlu ve gözden geçiren Atanmadı. Durum teknik kabul verildi. [PR #84](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/84) main ile birleştiğinde görev tamamlanır. G-030 (#83) tabanında üretici, çizelgeleme ve ayrı deney komutları. Kabul için beş parametrik aile, bağımsız harita ve ajan tohumları, eski kümenin bayt eşitliği, farklı geçitlerde eş girdili karşılaştırma ve bağımsız doğrulama gerekir.

[Üretici ve görsel](g-031/README.md) ile [D-009 sonuçları](deneyler.md#d-009--geometri-deneyi) hazır. [Geliştirme raporu](g-031/gelistirme-raporu.md) eklendi. 991 test ve D-009 denetimi geçti.


### G-006 — Main yetkisinin ekibe açılması

14 Aralık 2026: Yiğit’in talebiyle Codex, yazma yetkili tüm ekip üyelerine main’e PR birleştirme yetkisini açtı. Durum: uygulandı ve GitHub ayarları yeniden okunarak doğrulandı. İnsan ataması yapılmadı. Önceki owner-only yetki kararı [K-018](kararlar.md#k-018--main-birleştirme-yetkisinin-ekibe-açılması) ile değişti; PR, doğrudan push, force-push ve dal silme korumaları korunuyor. Bu idari güncelleme için yeni haftalık görev veya issue açılmadı.
