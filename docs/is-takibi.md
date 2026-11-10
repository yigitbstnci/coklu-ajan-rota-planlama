# Görev Panosu

Durumlar: Bekliyor, Devam ediyor, Engelli, İncelemede, Tamamlandı. İnsan sorumlusu ve gözden geçireni belli olmayan işleri atanmış gibi gösterme. Codex katkısını çalışma günlüğünde kaydet. Tamamlanma ölçütü ve gerekli doğrulama karşılanmadan işi tamamlandı yapma.

## Ekip

Dört kişinin isimleri, müsaitlikleri ve kesin sorumlulukları henüz bilinmiyor. Önerilen iş alanları [README](../README.md) içinde. Ortak GitHub deposu ve komutla PR inceleme düzeni K-002 ile seçildi; bu dosya asıl görev panosudur.

## Genel yol haritası — 6–12. haftalar

**Güncel aşama: 6. hafta.** Dört teslim ve belge entegrasyonu ana dalda. [G-014](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) ekip kararları ve kapanış kanıtları için açık. 7. hafta kod zinciri ayrı PR’larda inceleniyor.

Proje: Çoklu Ajan Rota Planlama. Hedef: 6–12. haftaları kapsayan takvimin sonunda, 13. haftaya sunuma hazır girmek. Kullanıcının isteğiyle 8. hafta vizeye ayrılmıştır; altı aktif proje haftası vardır. Aşağıdaki takvim önerilen yol haritasıdır; tamamlanmış işleri göstermez. Kişi atamaları ayrıca yapılacaktır.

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
| G-004 | Dört kişilik iş dağılımı ve inceleme düzeni | Atanmadı | Atanmadı | Bekliyor | Üyelerin bilgileri |
| G-005 | Deney protokolü ve metrik tanımları — belge teslimi | Katkı: Yiğit ve Codex | Codex (komutla) | Tamamlandı ([PR #23](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/23)) | Protokolün uygulaması ve deney koşuları ayrı |
| G-006 | Özel GitHub deposu ve PR çalışma düzenini kurma | İnsan ataması yok; uygulayan Codex | Atanmadı | Tamamlandı | K-002 |
| G-007 | A*, Prioritized Planning ve CBS araştırması — belge teslimi | Kişi 3 rolü; kalıcı atama bekliyor | Codex (komutla) | Tamamlandı ([PR #22](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/22)) | Araştırma belgesi; ekip kararları G-014 |
| G-014 | Ortak model, sözleşme ve 6. hafta kapanışı | Atanmadı | Codex (komutla) | Devam ediyor. Belge entegrasyonu tamamlandı, ekip onayı bekliyor | G-002/G-003/G-005/G-007, G-004 ve ekip içi anlatım |

6. hafta için kapsam, teslim yolları, ayrıntılı ölçütler ve GitHub issue bağlantıları [haftalık görev belgesinde](hafta-06/README.md) tutulur. Bu panodaki özetlerle birlikte uygulanır. Bir issue'nun açılması işin başladığı veya tamamlandığı anlamına gelmez.

Planın yayın ve birleştirme kaydı [PR #5](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/5) üzerinden izlenir. Teknik görevlerin durumu kendi teslimleri doğrulandığında değişir.

## Tamamlanma ölçütleri ve kanıt

### G-001

- Kural dosyası, proje kayıtlarının sürekli güncellenmesini açıkça istemeli; ders ilerlemesi kuralıyla çelişmemeli.
- Altı proje belgesi mevcut olmalı; yerel bağlantıları açılmalı; başlangıç kaynağı korunmalı.
- Dört kişilik düzen, sorumlu/gözden geçiren alanları ve belirsiz atamalar görünür olmalı.
- Doğrulama (2026-10-30, Codex): Altı proje belgesinin varlığı ve tüm yerel belge bağlantıları kontrol edildi. AGENTS.md içinde ders ve proje kayıt kuralları ayrı tanımlandı. Başlangıç DOCX dosyası korunuyor. İnsan incelemesi yapılmadı; bu kurulum işi için zorunlu insan incelemesi tanımlanmadı.

### G-002

- Tasarımdaki hedef davranışı, maliyet, zaman, senaryo geçerliliği ve sonuç durumları için açık kurallar yazılmış olmalı.
- Öneri teslimi [PR #6](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/6) ile tamamlandı. Ekip model kararları [G-014](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) kapsamında kaydedilecek.

### G-003

- Harita/ajan/rota/kısıt ve planlayıcı sonuç biçimleri bir örnek üzerinden uyumlu olmalı.
- Ortak A* ile iki koordinatörün giriş-çıkış beklentileri ve doğrulayıcı sınırı yazılmış olmalı.
- Öneri teslimi [PR #7](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/7) ile tamamlandı. Nihai sözleşme incelemesi [G-014](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) kapsamında kaydedilecek.

### G-004

- Dört üyenin adı ve kabul ettiği iş alanı kaydedilmeli.
- İlk işlerin tek sorumluları ve dosya/bileşen kapsamları belirtilmeli; K-002 uyarınca komutla Codex incelemesi ve varsa ek insan incelemesi kaydedilmeli.
- Kod paylaşımı ve birleştirme yolu kararlaştırılmalı. Dış servis kurulumu ayrıca yetkilendirilmeden yapılmamalı.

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
- Araştırma belgesi PR #22 ile tamamlandı ve [ortak tasarımla](tasarim.md) eşleştirildi. Ekip model onayı G-014’te, algoritma uygulaması ayrı görevlerde izlenir.

### G-014

- Dört teslimin S-001 örneği, R8 sınırı, koşu durumları ve sayaçlar ortak tasarımda eşleştirildi. R8 düzeltmesi [PR #26](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/26) ile ana dala girdi.
- Kapanış için ekip model ve arayüz tercihlerini doğrulamalı, ekip içi anlatım ve G-004 atamaları kaydedilmeli. 7. hafta kod zinciri aşağıdaki görevlerde ayrı izlenir.

## Model kararları ve kod entegrasyonu

[#14](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) 6. haftanın tek takip kaydıdır. G-014 model ve veri sözleşmesi kararları, G-007 algoritma araştırması ve G-005 deney planı burada izlenir. Önceki #3 ve #4 kayıtları taşıma nedeniyle kapatıldı. Belge uyumu [ortak tasarımda](tasarim.md), açık ekip kararları [karar kaydında](kararlar.md). K-005, Yiğit’in kabul ettiği hedef davranışıdır ve ekip doğrulaması bekler. K-007 ve K-008 öneridir. Ortak karar oturumu, ekip içi anlatım ve G-004 atamalarının tamamlandığını gösteren kayıt bulunmadı.

| Sıra | İş | Issue | PR |
| --- | --- | --- | --- |
| 1 | G-008 · Veri tipleri ve senaryo okuma | [#15](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/15) | [#8](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/8) |
| 2 | G-009 · Bağımsız doğrulayıcı | [#16](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/16) | [#9](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/9) |
| 3 | G-010 · Senaryolar ve referans çözücü | [#17](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/17) | [#10](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/10) |
| 4 | G-011 · Kısıtlar ve uzay-zaman A* | [#18](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/18) | [#11](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/11) |
| 5 | G-012 · Öncelikli planlama | [#19](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/19) | [#12](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/12) |
| 6 | G-013 · Çalıştırma ve gösterim | [#20](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/20) | [#13](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/13) |

Berkay mevcut kod PR’larının yazarıdır. Ekipteki nihai iş atamaları G-004 kapsamında belirlenir. Kod zincirinin durumu incelemededir. G-013’te PR #13’ün plansız koşuyu `COZUMSUZ` ile değiştiren dalı [#20](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/20) altında K-009’a göre düzeltilecek.

## Yeni iş kaydı

Kalıcı G-... kimliği, kapsam, sorumlu, gözden geçiren, durum, bağımlılıklar ve tamamlanma ölçütü ekle. İş sırasında değiştirilmesi beklenen dosya/bileşenleri belirt. Bitişte doğrulama kanıtını ve varsa inceleme sonucunu kaydet. Yeni uygulama işleri, problem ve arayüzler netleştikçe bu panoya eklenir.
