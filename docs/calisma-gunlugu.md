# Çalışma Günlüğü

Bu belge anlamlı proje değişikliklerinin geçmişini tutar. Güncel iş durumu için [görev panosuna](is-takibi.md), tercihlerin ayrıntılı gerekçesi için [karar kaydına](kararlar.md) bak. Her sohbet mesajını kaydetme; yapılan işi, doğrulamayı ve kalan noktaları yaz.

## 2026-10-30 — Dokümantasyon düzeninin kurulması

- İlgili iş/karar: G-001, K-001.
- Katkı: Kullanıcının talebi üzerine Codex. İnsan görev dağılımı yapılmadı.
- Yapılan: Başlangıç belgesindeki çerçeve teknik tasarıma aktarıldı; proje giriş rehberi, karar kaydı, görev panosu, bu günlük ve deney kayıt belgesi oluşturuldu. Ana AGENTS.md dosyasına sürekli proje kaydı ve dört kişilik çalışma kuralları eklendi.
- Nasıl ve neden: Güncel model, gerekçe, iş durumu, değişiklik geçmişi ve deney kanıtları ayrı belgelerde tutulup birbirine bağlandı. Amaç, önceki sohbeti okumayan ekip üyelerinin de projeyi sürdürebilmesi.
- Doğrulama: Altı proje belgesi ve tüm yerel belge bağlantıları kontrol edildi; eksik bağlantı yok. Ders ve proje kayıt kurallarının ayrılığı kontrol edildi. G-001 tamamlandı. İnsan incelemesi yapılmadı; uygulama kodu veya deney sonucu üretilmedi.
- Sonraki adım: Problem kurallarını netleştirmek (G-002) ve ekip atamalarını yapmak (G-004).

## 2026-10-30 — Yedi haftalık genel yol haritası

- Katkı: Kullanıcının isteği üzerine Codex.
- Yapılan: Görev panosuna 6–12. haftaları kapsayan genel yol haritası eklendi; 13. haftaya sunuma hazır girme hedefi kaydedildi.
- Gerekçe: Projenin tanımlamadan geliştirmeye, karşılaştırmalı deneylerden rapor ve sunuma kadar bütününü kısa bir takvimde göstermek. Kullanıcı süreyi yedi hafta olarak düzeltti.
- Durum: Önerilen plan hazırlandı; uygulama ilerlemesi veya kişi ataması olarak değerlendirilmemeli.
- Sonraki adım: Ekibin planı incelemesi ve 6. hafta kapsamının netleştirilmesi.

## 2026-10-30 — Vize haftasına göre takvim düzenlemesi

- Katkı: Kullanıcının isteği üzerine Codex.
- Yapılan ve gerekçe: 8. hafta sınavlara ayrıldı; proje işi ve toplantı beklentisi kaldırıldı. Öncelikli planlama 7. ve 9. haftalara dağıtıldı; CBS 9–10. haftalara yerleştirildi. Harita ve deney hazırlığının 9. haftada paralel ilerlemesi belirtildi.
- Kontrol: Takvim 6–12. haftaları kapsıyor; 11. hafta deney/analiz ve 12. hafta teslim hazırlığı korunarak 13. haftaya hazır olma hedefi sürdürülüyor. Plan değişikliği uygulama işlerinin tamamlandığı anlamına gelmiyor.

## 2026-10-30 — GitHub deposu ve komutla PR incelemesi

- İş/karar: G-006, K-002.
- Katkı: Kullanıcının yetkilendirmesiyle Codex.
- Yapılan: `yigitbstnci/coklu-ajan-rota-planlama` özel GitHub deposu oluşturuldu. Yerel Proje klasöründe `main` dalı başlatıldı ve mevcut belgeler ile özgün DOCX dosyası yüklendi. Repo içi AGENTS.md, PR şablonu ve .gitignore eklendi; ders kökündeki kurallar da güncellendi.
- Nasıl ve neden: Dört kişinin değişikliklerini görev bağlantılı PR'larla birleştirebilmesi için ortak Git deposu kuruldu. Kullanıcının tercihiyle inceleme yalnızca komutla yapılacak; zamanlanmış otomasyon kurulmadı. İlk kurulum doğrudan main dalına yüklendi; ekip geliştirmeleri PR üzerinden ilerleyecek.
- Doğrulama: GitHub görünürlüğü özel, varsayılan dal main; ilk yükleme commit'i `c1dae16` yerel ve uzakta eşleşti. 10 dosya sürüm kontrolünde; .DS_Store dahil edilmedi. Belge bağlantıları kontrol edildi. Algoritma/test altyapısı henüz yok. Dal koruması veya CI kurulmuş olarak değerlendirilmemeli.
- Sonraki adım: Ekip üyelerinin GitHub kullanıcı adlarıyla erişimleri düzenlemek ve görev atamalarını netleştirmek.

## 2026-10-30 — Başlangıç durumunun netleştirilmesi

- Katkı: Kullanıcının açıklaması üzerine Codex.
- Güncel durum: Proje initial aşamasında; 6. hafta çalışmaları henüz başlamadı. Tamamlanan işler yalnızca repo ve dokümantasyon kurulumudur.
- Çalışma modeli: Ana sorumluluk alanları ile haftalık dört kişilik iş dağılımı birlikte kullanılacak. Önceki 7. hafta örneği aktif görev ataması değildir.
- Yapılan: README ve görev panosunda başlangıç aşaması açıkça belirtildi. Yerel değişiklikler `docs/baslangic-durumu` dalında hazırlandı; PR incelemesi veya ana dala birleştirme yapılmadı.
- Sonraki adım: 6. haftanın kapsamını ekip için somut işlere bölmek.

## 2026-10-30 — 6. haftanın dört paralel görevi

- Katkı: Kullanıcının isteği üzerine Codex; ilgili karar K-003.
- Yapılan: Problem kuralları (G-002), veri/arayüz tasarımı (G-003), algoritma araştırması (G-007) ve deney planı (G-005) için dört bağımsız başlangıç işi tanımlandı. GitHub issue #1–#4 açıldı; her biri ayrı teslim dosyası, ölçüt ve kapsam sınırlarına sahip.
- Nasıl ve neden: Ortak başlangıç belgesiyle bağımsız taslaklar hazırlanacak; hafta ortası ve sonunda model/veri/algoritma/ölçüm uyumu sağlanacak. Ayrı teslim dosyaları dört kişinin ortak belgelerde çakışmasını önleyecek.
- Durum: Dört issue açık, insan atamaları yok; görevler bekliyor. Başlangıç durumu düzeltmesi de bu plan dalına dahil edildi. Planı yayımlamak araştırma veya uygulama görevlerini tamamlamaz.
- Doğrulama: Issue oluşturma yanıtlarında dört ayrı numara ve açık durum doğrulandı. Yerel belge bağlantıları ve değişiklik biçimi kontrol edildi; plan PR olarak yayımlanmak üzere hazırlandı. Kullanıcı PR kontrolü istemediği için inceleme veya birleştirme yapılmadı.
- Sonraki adım: Kişi 1–4 rollerini gerçek üyelerle eşleştirmek ve plan PR'ını komutla incelemek.

## 2026-11-10 — Ortak örnekle haftalık çalışma düzeni

Kullanıcının kabul ettiği öneriler K-004 olarak kaydedildi. 6. haftaya ortak karar oturumu ve dört teslimin kullanacağı S-001 eklendi. 7. haftanın çıktısı tek ajan için senaryo okuma, A*, bağımsız doğrulama ve sonuç gösterimini birleştiren ilk çalışan bütün olarak somutlaştırıldı. Küçük PR’lar, komutla inceleme ve ekip içi kısa anlatım plana işlendi. S-001 başlangıç modeli öneridir ve oturum yapılmış olarak kaydedilmedi. Değişiklikler GitHub görevleri #1–#4 ve plan PR’ı #5 kapsamında yönetilir. Yerel belge bağlantıları ve S-001 aday rotalarının engel/çatışma örneği doğrulandı.

## 2026-11-10 — Plan PR’ının birleştirme incelemesi

Kullanıcının komutuyla [PR #5](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/5) incelendi. Yedi dosyalık plan/belge kapsamı, dört paralel görev, S-001, 7. hafta bütünleştirme hedefi ve README adlandırması taleplerle uyumlu bulundu. Yerel belge bağlantıları, değişiklik biçimi ve ortak senaryonun çatışma örneği doğrulandı. GitHub’da zorunlu CI kontrolü veya bekleyen inceleme talebi bulunmuyor. Birleştirme son sürüm kimliğiyle gerçekleştirilecek ve sonucu PR kaydında izlenecek. G-002, G-003, G-007 ve G-005 araştırma/teslim işleri bekliyor.

## 2026-11-10 — 6. hafta belge teslimleri ve kod PR sırası

Kullanıcının komutuyla G-002 ve G-003 öneri belgeleri [PR #6](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/6) ve [PR #7](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/7) ile main dalına birleştirildi. Issue #1 ve #2 belge teslimi olarak kapatıldı. Algoritma araştırması ve deney planı (#3 ve #4) açık. Model ve veri sözleşmesinin ekipçe kesinleştirilmesi #14’e taşındı.

Kod zinciri için #15–#20 açıldı ve PR #8–#13’e sıra ile inceleme notları yazıldı. Son dalda 416 test geçti. Ayrı örneklerde boolean alanının yanlış yorumlanması, başlangıçta hedefte olan ajanın referans maliyet farkı ve zaman aşımının üst sonuçta maskelenmesi doğrulandı. Bulgular ilgili görevlerde takip ediliyor.

## 2026-11-10 — 6. hafta görev takibinin birleştirilmesi

Kullanıcının isteğiyle 6. hafta takibi [#14](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) altında toplandı. #1 ve #2 tamamlanan belge teslimleri olarak bağlantılandı. #3 ve #4’teki açık teslimler ve ölçütler ortak kayda taşındı. Eski kayıtlar taşıma notuyla kapatıldı. Kalan işler #14’ün kontrol listesinde izleniyor.

## Kayıt şablonu

- Tarih ve kısa başlık:
- İş/karar/deney kimlikleri:
- Katkı yapan kişi veya araç:
- Ne değişti ve hangi dosya/bileşen etkilendi:
- Nasıl yapıldı ve neden:
- Doğrulama, kanıt ve varsa sınırlamalar:
- Kalan iş / sonraki adım:

## 10 Kasım 2026 — G-005 tesliminin birleştirilmesi

Codex, kullanıcının komutuyla PR #23’ün 1f148a7 sürümünü kontrol edip ana dala birleştirdi (1addb36). Belge hesabı 6 pilot + 54 ana = 60 koşu ve S-001 SoC 9 / makespan 5 ile tutarlı; git diff --check başarılı. GitHub’da kontrol koşusu ve inceleme talebi yoktu, birleştirme durumu clean idi. Deney çalıştırılmadı. Görev panosu ve deney kaydı teslim belgesine bağlandı. G-007’nin 782a414 sürümüne kalan sayaç ve deney kapsamı uyumu PR #22 üzerinde yazıldı. Sonraki adım #14 ortak sözleşme entegrasyonudur.

## 10 Kasım 2026 — G-007 araştırma teslimi

Codex, kullanıcı talebiyle PR #22’nin 7c30b55 sürümündeki düzeltmeleri kontrol etti. CBS sayaç tanımı, PP için uygulanamaz gösterimi, sonuç/senaryo ayrımı, S-001 optimallik gerekçesi ve 60 koşuluk G-005 kapsamıyla uyum sağlandı. git diff --check başarılı; GitHub birleştirme durumu clean, inceleme talebi ve kontrol koşusu yoktu. PR #22 ana dala alındı. Kod ve deney çalıştırılmadı; makalelerin bütün teorem atıfları bu takip incelemesinde yeniden doğrulanmadı. Görev panosu ve haftalık belge teslim durumu güncellendi. Sonraki adım #14 model kararları ve kod entegrasyonudur.

## 2026-11-10 — G-014 belge ve model entegrasyonu

- Katkı: Berkay’ın R8 düzeltmesi PR #26 ile ana dala alındı. Codex, Yiğit’in talebiyle G-002/G-003/G-005/G-007 teslimlerini ortak tasarımda eşleştirdi ve K-005–K-009 kayıtlarını ekledi.
- Değişiklik: Kalıcı hedef işgali son varışta başlar. R8’de son düğüm yasağı dahil sınır ile R13’teki sonlu arama ufku ayrıldı. Koşu sonucu senaryo bilgisinden ayrıldı, CBS sayaçları ortaklaştırıldı. Deney kaydı 60 koşuluk G-005 planına bağlandı.
- Doğrulama: Belge bağlantıları ve diff biçimi denetlendi. G-003’teki S-001 rotasının çarpışmasız olduğu, SoC 9 ve makespan 5 verdiği ve deney matrisinin 60 koşuya ulaştığı kontrol edildi. Kod zinciri ve deneyler çalıştırılmadı. Akademik teorem atıflarının tamamı yeniden doğrulanmadı.
- Kalan: [#14](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) ekip kararı, anlatım ve G-004 atamaları için açık. PR #13’teki sonuç dönüşümü ve regresyon kontrolü G-013 / [#20](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/20) altında izleniyor.

## 2026-11-10 — Esnek görev paylaşımı

Yiğit, ekip üyelerinin işleri farklı alanlardan görev bazında üstlendiğini belirtti. K-010 ile isim ve sabit rol listesi şartı kaldırıldı. G-004, README, ekip kuralları ve 6. hafta kapanış ölçütleri bu karara göre güncellendi. #14’te ekip model kararları ve anlatım kaydı bekliyor.

## 2026-11-10 — 6. hafta kapanış notları

Yiğit’in talebiyle #14 belge entegrasyonu tamamlandıktan sonra kapatıldı. Model kararlarının durumu ve S-001 üzerinden kısa anlatım [6. hafta belgesine](hafta-06/README.md#kapanış-notları) eklendi. Ekip onayı ve anlatımın yapıldığına dair kayıt bulunmadığı ayrıca belirtildi. 7. hafta kod işleri #15–#20’de izleniyor.

## 2026-11-10 — Issue #30 ekip model teyidi ve S-001 ortak anlatım kaydı

- İlgili iş/karar: G-014, [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30), K-005, K-007, K-008.
- Katkı: İşi üstlenen `canfidan` (dört ekip üyesi `yigitbstnci`, `berkay-yalcinn`, `canfidan`, `Melhisk03` katkıları ve yazılı değerlendirmesi üzerinden).
- Yapılan: [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30) altında K-005, K-007 ve K-008 kararlarının ekip teyidi ile G-002, G-003, G-007 ve G-005 teslimlerinin S-001 örneği üzerindeki ortak anlatım, soru-cevap ve tekrar hesap kaydı şablona uygun olarak eklendi. `docs/kararlar.md`, `docs/hafta-06/README.md`, `docs/tasarim.md` ve `docs/is-takibi.md` içindeki karar durumları geçmiş korunarak güncellendi.
- Doğrulama: S-001 için doğrudan rotaların `t=2` `(2,2)` düğüm çatışması nedeniyle `SoC=8` olamayacağı, beklemeli çözümün `SoC=9, makespan=5` verdiği, R8 (`t > T_son`) ve R13 (`T_max` ayrık zaman adımı ufku ile 30 sn duvar saati sınırının ayrımı) kurallarının dört teslimle uyumu kontrol edildi. Yerel belge bağlantıları ve `git diff --check` doğrulandı.
- Sonraki adım: 7. hafta kod zincirindeki (#15–#20 / PR #8–#13) kalan düzeltmelerin ve sıralı birleştirmelerin tamamlanması.

## 2026-11-10 — G-008 son inceleme ve entegrasyon

- Katkı: berkay-yalcinn PR #8; kullanıcı komutuyla Agents incelemesi ve ortak kayıt güncellemesi.
- İncelenen sürüm: `61fb466`; PR #8 `1e59ccc` ile main dalına birleştirildi. PR açıklaması ve sözleşme özeti güncellendi; known_unsolvable ve diğer JSON alan türleri regresyonları kontrol edildi.
- Doğrulama: Güncel ana dalla yerel birleştirme çakışmasız. macOS/Python 3.13 üzerinde 56 test geçti; git diff --check temiz. Yalnızca G-008'in sekiz dosyası değişti. Gerekli ayrı insan onayı veya CI koşusu tanımlı değildi; koruma kuralları aşılmadı.
- Ortak kayıtlar: README test kullanımı, tasarımın iç veri temsili ve görev panosunun G-008 tamamlanma kanıtı güncellendi. Algoritma veya deney koşusu tamamlanmış sayılmadı.
- Sonraki adım: G-009 / PR #9 bağımsız doğrulayıcı; yeni main tabanı ve kalan PR farkı yeniden incelenecek.

## 2026-11-10 — G-009 son inceleme ve entegrasyon

- Katkı: berkay-yalcinn PR #9; kullanıcı komutuyla Codex plan biçimi denetimlerini ve regresyon testlerini ekledi.
- Yapılan: JSON okuyucuda sayı ve kimlik dönüştürmesinden kaynaklanan sessiz kabul önlendi. Doğrudan doğrulamada biçim hataları raporlanıyor. PR tabanı `main` olarak değiştirildi ve farkın doğrulayıcı ile test dosyasından oluştuğu doğrulandı.
- Doğrulama: `4500edf` güncel `main` ile çakışmasız birleşti. macOS, Python 3.13.2 ve pytest 9.2.0 ile 94 test geçti. S-001-K yan geçit planı SoC 8 ve makespan 5 verdi. Dört ajanlı döngü ile bozuk JSON ve doğrudan plan girdileri ayrıca sınandı.
- Kayıt: [PR #9](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/9) `ce829bb` ile birleştirildi. Rapor sözleşmesi [G-003](hafta-06/g-003-veri-sozlesmeleri.md#bağımsız-doğrulayıcı) içinde güncellendi. Sonraki inceleme G-010 / PR #10.

## 2026-11-10 — G-010 son inceleme ve entegrasyon

- Katkı: berkay-yalcinn PR #10; kullanıcı komutuyla Codex başlangıç maliyeti düzeltmesini ve üç regresyon örneğini ekledi.
- Yapılan: Referans çözücü hedefte başlayan ajan için sıfır maliyetli kalıcı varış durumunu `t=0`'da aramaya dahil ediyor. Aynı ajan daha sonra yol vermek için ayrılabiliyor. Bu değişiklik, ilk adımın hedefte kalan ajana yanlışlıkla maliyet yazmasını önlüyor.
- Doğrulama: `77681f8` güncel `main` ile çakışmasız birleşti. macOS, Python 3.13.2 ve pytest 9.2.0 ile 108 test geçti. Dört senaryonun referans sonuçları korundu ve başlangıç regresyonları bağımsız doğrulayıcıyla çapraz denetlendi.
- Kayıt: [PR #10](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/10) `3d74ffd` ile birleştirildi. Senaryo meta verisi [G-003](hafta-06/g-003-veri-sozlesmeleri.md#ajan-ve-senaryo-agent-scenario) içinde belgelendi. Sonraki inceleme G-011 / PR #11.

## 2026-11-10 — G-011 son inceleme ve entegrasyon

- Katkı: berkay-yalcinn PR #11; kullanıcı komutuyla Codex sayaç ve süre düzeltmelerini ve ilgili testleri ekledi.
- Yapılan: Süre sınırı arama başında ve döngü içinde kontrol ediliyor. Ardılları aranmayan ufuk düğümleri `expanded` sayacına dahil edilmiyor. R8 sınırı `t > T_son` olarak korundu.
- Doğrulama: `f6ac294` güncel `main` ile çakışmasız birleşti. macOS, Python 3.13.2 ve pytest 9.2.0 ile 430 test geçti. 300 bağımsız BFS karşılaştırması iki sezgisel için, R8 sınır testleri `T_son` ve `T_son+1` için geçti.
- Kayıt: [PR #11](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/11) `4a626fa` ile birleştirildi. [G-003](hafta-06/g-003-veri-sozlesmeleri.md#uzay-zaman-a) ve G-005 sayaç sözleşmesi eşlendi. Çalıştırıcının senaryo bilgisini koşu sonucundan ayırması G-013 / #20 kapsamında.

## 2026-11-10 — Main birleştirme yetkisi

Yiğit’in talebiyle GitHub’da main dalını güncelleme yetkisi PR üzerinden yönetici rolüne sınırlandı. K-012 karar kaydına ve AGENTS.md’ye işlendi. GitHub kurallarında main için etkin güncelleme kısıtı ve yöneticinin yalnızca PR istisnası doğrulandı. Ekip üyelerinin write yetkileri ve diğer dallardaki çalışma düzeni korundu.

## 2026-11-10 — 7. hafta sırası ve G-013 kapsam ayrımı

- Katkı: Kullanıcının kabul ettiği planı Agents görev kayıtlarına işledi (K-011).
- Değişiklik: Görev panosu A/tek ajan ve B/çok ajan aşamalarına ayrıldı. #32, G-013'ün PP bağımsız tek ajan alt görevi olarak açıldı; #15–#20 kayıtları yeni aşamalarla hizalandı. Dört paralel iş paketi tanımlandı, kişi atanmadı.
- Kanıt: PR #13 cfc575d sürümünde runner/komut arayüzünün PP bağımlılığı okundu; yalnızca --agents 0 seçmenin bu bağımlılığı kaldırmadığı görüldü. Mevcut kod PR'ları değiştirilmedi; kod testi çalıştırılmadı. Belge farkı ve yerel bağlantılar kontrol edildi.
- Sonraki adım: #8–#11 kodlarını görev ölçütleriyle incelemek; #32 kapsamında ayrı tek ajan teslimini hazırlamak. PR tabanları her entegrasyonda tekrar doğrulanacak.

## 2026-11-10 — G-015 ilk terminal demosu

Yiğit’in isteğiyle [#36](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/36) manuel test görevi açıldı. Talimat, PR #13’ün `cfc575d` sürümünü ayrı bir çalışma klasöründe açarak S-001’i tek ve iki ajanla kare kare gösterir. Codex macOS/Python 3.13.2 ile komutları doğruladı. Tek ajanda SoC 4 ve makespan 4, iki ajanda SoC 9 ve makespan 5 görüldü. Kullanıcı koşusunun kaydı bekliyor. Ana dal için PP’den bağımsız tek ajan kabulü #32’de ayrı izleniyor.

## 2026-11-11 — G-015 manuel kabul sonucu

Berkay, Windows PowerShell ve Python 3.14.6 ile PR #13'ün `cfc575d` prototipinde S-001'i terminalde sınadı. Tek ajan beş karede SoC 4 ve makespan 4 verdi. İki ajan altı karede SoC 9 ve makespan 5 verdi; B'nin beklemesi t=2 ve t=3 karelerinde görüldü. [Manuel kabul çıktısı](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/36#issuecomment-6777317956) kaydedildi.

## 2026-11-11 — 7. hafta A ve B aşamalarının entegrasyonu

- Katkı: Berkay #41, #12 ve #13’ü hazırladı. Kullanıcı komutuyla Codex görev ölçütlerini karşılaştırdı, güncel ana dalla çakışmaları çözdü ve doğrulamaları çalıştırdı.
- Yapılan: Tek ajan çıktısında boş ajan adı kimlikle gösterildi. PP kaydı tek ajan çağrısında yüklenmeyecek biçimde eklendi. Çok ajanlı CLI, ortak çalıştırıcıyı kullanıyor ve `--planner pp` ile seçiliyor. Geçici `COZUMSUZ` koşu adı kaldırıldı.
- Doğrulama: macOS, Python 3.13.2 ve pytest 9.2.0. #41 için 477, #12 için 503, #13 için 515 test geçti. S-001 tek ajan SoC 4 / makespan 4, iki ajan SoC 9 / makespan 5. S-002 zaman aşımı ve çözüm bulunamadı durumları ayrı kanıt etiketiyle raporlandı. S-003 PP sonucunda senaryo kanıtı üretilmedi.
- Kayıt: [7. hafta bütünleştirme kanıtı](is-takibi.md#7-hafta--bütünleştirme-kanıtı). Birleştirme PR üzerinden K-012 kuralıyla yapıldı.

## 2026-11-11 — 7. haftanın kapanışı

Yiğit, 7. haftanın ekip içi kısa anlatımının da yapıldığını bildirdi ve haftanın tamamen kapatılmasını istedi. Codex, bu kullanıcı teyidini görev panosuna işledi ve README durumunu güncelledi. Teknik teslimler, 515 testin geçtiği entegrasyon kaydı ve manuel demo kanıtı [kapanış kaydından](is-takibi.md#7-hafta-kapanışı) erişilebilir. Planın 8. haftası vizeye ayrılmıştır; 9. haftada PP'nin kapsamlı testleri ve CBS geliştirmesiyle devam edilecek.

## 2026-11-11 — 9. hafta dört görev ve kabul koşulları

- Katkı: Kullanıcının talebiyle Agents, güncel main ve G-005 protokolünden 9. hafta görevlerini hazırladı; insan sorumlusu atamadı.
- G-016 / #44: PP'nin mevcut testlerini tekrar etmeden sağlamlık taraması ve hata düzeltmeleri. G-017 / #45: mevcut A* ve kısıtlarla temel CBS. G-018 / #46: cepsiz darboğaz dahil 27 tekrar üretilebilir senaryo. G-019 / #47: aynı girdilerle 60 koşuluk planı listeleyen ve PP ile doğrulanan deney kayıt altyapısı.
- Her issue'da amaç, mevcut başlangıç, yapılacaklar, dosya kapsamı, bağımlılıklar, somut kabul koşulları ve kapsam dışı işler yazıldı; birbirlerine bağlandı. Üretici/çalıştırıcı için manifest alanları, pilot/ana ayrımı ve durum/sayaç kuralları tanımlandı.
- Doğrulama: GitHub issue içerikleri ve açık durumları geri okunarak kontrol edildi; görevler yalnızca planlandı. Kod, deney veya yeni algoritma testi yapılmadı. G-005'teki 6+54 koşu ve 0 bekleme cebi korundu; 8. hafta vize olarak bırakıldı.
- Sonraki adım: Ekip üyeleri birer işi issue üzerinde üstlensin; güncel main'den görev dalları açılsın. G-019 gerçek manifestle kapanışta G-018'i bekler, CBS gerçek pilot entegrasyonu 10. haftaya kalır.

## 2026-11-16 — G-016 ve G-017 inceleme ve entegrasyonu

- Katkı: Melhisk03, #50'de PP süre sınırı düzeltmesi/testlerini ve #51'de temel CBS'yi teslim etti. Yiğit'in komutuyla Codex issue kabul koşullarını, kodu, testleri ve teslim notlarını inceledi; insan sorumlusu atamadı.
- Doğrulama: Güncel main ile #50'de 523, #51'de 532, iki PR birlikteyken 540 test geçti. Gerçek main'de birleşme sonrasında da 540 test geçti. Ortam, commit/ağaç kimlikleri, tohum/CLI sonuçları ve PR değerlendirme bağlantıları [entegrasyon kanıtında](is-takibi.md#9-hafta--ilk-entegrasyon-kanıtı). Kabulü engelleyen bulgu yoktu.
- Yapılan: İncelenen commit kimlikleriyle #50 (`63f1603`), sonra #51 (`f85fd66`) normal PR akışıyla birleştirildi. Son ağacın sınanan birleşik ağaçla eşitliği doğrulandı. #44 ve #45 kapandı. Ayrı insan onayı veya CI sonucu uydurulmadı; repo korumaları değiştirilmedi.
- Kayıtlar: Görev panosu, CBS çalıştırma bilgileri, teknik tasarım ve algoritma doğrulamasını ana deneylerden ayıran deney kaydı güncellendi. Uygulama koduna inceleme sırasında ek değişiklik yapılmadı.
- Sonraki adım: Açık G-018 / #46 ve G-019 / #47 teslimleri. 9. hafta tümüyle kapanmadı; geniş CBS doğrulaması/ortak pilot 10. hafta, ana deneyler 11. hafta kapsamında.

## 2026-11-18 — G-018 ve G-019 inceleme ve entegrasyonu

- Katkı: Berkay, #53'te harita üreticisini/27 senaryoyu, #54'te deney kayıt altyapısını teslim etti. Kullanıcı komutuyla Codex issue kabul koşullarını kod, test ve belgelerle karşılaştırdı. Kullanıcı, iki PR'daki açık ortak kayıt maddesinin entegrasyonda bize ait olduğunu teyit etti.
- Yapılan: İncelenen commit'lerle önce #53 (`de6a34f`), ardından #54 (`a99739c`) birleştirildi. Ortak algoritmalar ve PR uygulama içeriği incelemede değiştirilmedi. GitHub korumaları korundu; değerlendirme bağımsız insan onayı olarak sunulmadı.
- Doğrulama: #53'te 632, #54'te 567 test geçti ve manifesti bekleyen bir test atlandı. Birlikte ve gerçek main'de 660 test geçti, atlanan kalmadı. Yeniden üretim ve 60 koşuluk dry-run doğrulandı. Ortam/commit/ağaç ve inceleme bağlantıları [teknik kabul kaydında](is-takibi.md#9-hafta--ikinci-entegrasyon-kanıtı); gerçek PP çıktıları ve kayıt tutarlılığı [D-001'de](deneyler.md#d-001--g-019-pp-kayıt-altyapısı-doğrulaması). Test ortamı metadata ile CPython 3.13.0 olarak teyit edilerek inceleme notlarındaki önceki sürüm ifadesi düzeltildi.
- Ortak kayıtlar: README komutları, görev durumları/sorumluları, teknik tasarım, bu günlük ve D-001 güncellendi. Eski deney çıktıları ezilmedi; yerel ham doğrulama çıktıları `.gitignore` kapsamındaki dizinde tutuldu.
- Sonraki adım: Haftalık ekip anlatımı teyidi ve 10. haftanın geniş CBS doğrulaması/iki yöntemli pilot entegrasyonu. Ana deney/analiz 11. hafta kapsamındadır; bu incelemede yürütülmedi.

## 2026-11-20 — Sırasıyla G-021 ve G-020 kabul incelemesi

- Katkı: `yigitbstnci` hesabından teslim edilen #62 ve #61, Yiğit'in komutuyla Codex tarafından istenen sırada incelendi. Önce G-021 test/kapsam teslimi `309b623`, sonra G-020 pilot/ham kayıt teslimi `c85d565` ile birleşti. #58 ve #56 kapandı. İnsan sorumlusu atanmadı; değerlendirme ayrı insan onayı olarak sunulmadı.
- Doğrulama: G-021'de 696 test ve 32 referans karşılaştırması geçti; mevcut CBS/tek ajan/PP CLI maliyetleri korundu. G-020'de orijinal ve teslim kayıtları tutarlı, sekiz dosyanın baytları aynı, dört başarılı rota ve üretim sürümündeki girdi hash'leri doğrulandı. Ortam, ağaç kimlikleri ve PR inceleme bağlantıları [kabul kaydında](is-takibi.md#10-hafta--g-021-ve-g-020-kabulü).
- Ortak kayıtlar: README, görev panosu ve teknik tasarım güncellendi; [D-002](deneyler.md#d-002--g-020-altı-koşuluk-pilot-teslimi) gerçek pilot teslimini D-001 ve provadan ayırdı. PR uygulama/ham kanıt içerikleri değiştirilmedi; yeni deney koşusu yapılmadı. Son main'in test edilen uygulama/test içeriğiyle eşitliği kontrol edildi.
- Sonraki adım: Açık G-022 bağımsız denetimi ve G-023 değerlendirmesi/ana deney hazırlığı. Bu iki işin veya 10. haftanın tamamlandığı varsayılmadı; 54 ana koşu yürütülmedi.

## 2026-11-20 — G-022 pilot denetimi ve PR teslimi

- Codex, kullanıcının #59 talebiyle salt okunur pilot denetim betiğini ve geçici kanıt kopyalarında hata yakalama testlerini ekledi. Betik G-020 teslim kayıtlarını, üretim commit'indeki senaryoları ve bağımsız rota doğrulayıcısını kullanır.
- Altı koşu ve dört başarılı rota denetimi geçti. Esas sekiz kanıtın teslim commit'iyle bayt eşleşmesi, süre ve sayaç alanları, maliyet ve kalıcı varış hesapları doğrulandı. Yeni 23 test ve tam pakette 719 test geçti. [Gerçek komut çıktısı ve koşu tablosu](hafta-10/g-022-pilot-denetimi.md).
- Görev panosu, D-002 ve README denetim raporuna bağlandı. Pilot girişleri ve ham kanıtları korundu. [PR #64](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/64) proje incelemesini bekliyor. G-023 değerlendirmesi kendi görevinde izleniyor.

## 2026-11-20 — Açık PR'ların incelemesi ve G-022 kabulü

- Kullanıcının komutuyla Codex açık #57 ve #64'ü inceledi. #64'ün altı kabul koşulu doğrulandı ve incelenen `16d37b2`, `76e1b60` ile main'e alındı; #59 kapandı. Atanmamış insan sorumlusu veya ayrı insan onayı uydurulmadı.
- Güncel main ile 719 test geçti. Gerçek kayıtların iki Git commit'ine bağlı denetimi, sekiz dosyanın değişmezliği ve 6/6 kayıt / 4/4 rota doğrulandı. Uygulama ve asıl ham kanıt değişmedi; yeni pilot koşulmadı. Ortam, ağaç ve inceleme bağlantıları [kabul kaydında](is-takibi.md#10-hafta--g-022-denetim-teslimi).
- #57'nin eski görev durumları ile güncel kabul kayıtları çelişti; görev ve günlük dosyalarındaki main çakışmaları doğrulandı. PR'a beklenen değişiklikler satır içi ve genel yorumla yazıldı; bu sürüm birleştirilmedi. PR dalında içerik değişikliği yapılmadı.
- README, görev panosu, tasarım ve D-002 kabul durumuyla güncellendi. Sonraki iş G-023 değerlendirmesi/ana deney hazırlığı ve #57'nin güncel main ile uzlaştırılmasıdır; haftalık kapanış veya 54 ana deney yapılmış sayılmadı.

## 2026-11-20 — G-023 değerlendirme ve ana deney hazırlığı

- Codex, kullanıcının #60 talebiyle kabul edilmiş G-020/G-022 kanıtlarından altı koşuluk karşılaştırma ve geçiş tablosu hazırladı. G-022 kabulü çalışma sırasında PR #64 ile ana dala geldi. Sonraki ortak kabul kaydı PR #65 de entegrasyon dalına alındı.
- Gerçek üretici kontrolü 27 senaryo/manifestte bayt eşitliği verdi. Ana dry-run 54 benzersiz koşu, 27 aynı tam hash/yol çifti ve G-005 ayarlarını doğruladı. Mevcut üretim/deney testlerinde 120 test geçti. [Gerçek komutlar, sonuçlar ve kontrol listesi](hafta-10/g-023-pilot-degerlendirme.md).
- README, görev panosu ve [D-003](deneyler.md#d-003--g-023-pilot-değerlendirmesi-ve-ana-deney-hazırlığı) güncellendi. [PR #66](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/66) inceleme bekliyor. İnsan sorumlusu atanmadı. Ana deney yürütmesi 11. hafta kapsamındadır.

## 2026-11-20 — G-023 kabulü ve 10. hafta kapanışı

- Kullanıcının komutuyla Codex, #66 `e4071e3` sürümünü inceledi ve `aa2d42a` ile birleştirdi; #60 kapandı. 120 ilgili test, gerçek üretici/dry-run, 27 tam girdi çifti ve altı pilot tablo satırının ham verilerle eşleşmesi doğrulandı. Test/ortam/ağaç ve review bağlantısı [kabul kaydında](is-takibi.md#10-hafta--g-023-değerlendirme-ve-hazırlık-teslimi).
- Ekip anlatımı teyidi kaynak sohbetteki gerçek kullanıcı cevabından doğrulandı; ek not istenmediği için yeniden teyit, katılımcı veya açık soru ayrıntısı üretilmedi. Dört teslimin kabulüyle [10. hafta kapandı](is-takibi.md#10-hafta-kapanışı). Ana 54 koşu çalıştırılmadı; yeni ham veri veya uygulama değişikliği yok.
- README, görev panosu, teslim raporu ve D-003 kabul durumuyla güncellendi. Eski #57 aynı commit'te kaldığı için önceki geri bildirimi geçerli; PR dalı değiştirilmedi. Sonraki iş, G-023 kontrol listesiyle 11. hafta ana deney yürütmesidir.

## 2026-11-24 — 10. hafta yeniden kontrolü ve 11. hafta hazırlığı

- Yiğit'in 10. haftanın tamamlandığını kontrol edip 11. haftaya hazırlanma talebiyle Codex, dört issue'nun kapanışını, teslim PR'larının gerçek birleşmelerini ve main'de bulunmalarını doğruladı. Ekip anlatımının önceki doğrudan kullanıcı teyidi korunur; yeniden yapılmış toplantı veya insan ataması uydurulmadı.
- Temiz main `48df685` üzerinde tam test paketi 719 geçti. Yeni `.venv` CPython 3.13.2/pytest 9.2.0 ortamında kuruldu; önceki pilotun ortam kaydı değiştirilmedi. Pilotun sabit Git nesneleriyle 6/6 kayıt, 4/4 rota ve 8/8 dosya denetimi; 27 senaryonun bayt eşitliği ve 54 benzersiz ana koşunun tam hash/ayar eşleri geçti. [Ortam, gerçek komut ve sonuçlar](deneyler.md#24-kasım-2026--hazırlığın-yeniden-kontrolü). Yeni ana deney çalıştırılmadı.
- Eski plan [PR #57](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/57), tamamlanan işleri Bekliyor gösterdiği ve sonraki kabul kayıtları planın yerini aldığı için [gerekçesiyle](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/57#issuecomment-7143843276) birleştirmeden kapatıldı. Plan dalı ve inceleme/bulgu geçmişi korunur.
- Codex, hazırlık talebini görev açma yetkisi olarak yanlış yorumlayıp #68–#71'i açtı. Kullanıcı görev açmayı istemediğini belirttiğinde dördü de `not_planned` gerekçesiyle geri çekilip kapatıldı; yerel görev planı kaldırıldı. Görevler üstlenilmiş, uygulanmış veya tamamlanmış sayılmadı.
- README, görev panosu, deney belgesindeki eski G-023 açık ifadesi ve D-003 yeniden kontrol kaydı güncellendi. 10. hafta tamamlandı; mevcut kontroller 11. haftaya teknik hazırlığı doğruladı. Bu sohbetin işi kontrol ve kayıtla sınırlandı. Kod, senaryo, protokol veya asıl ham kanıt değişmedi; zamanlanmış izleme kurulmadı.


## 2026-11-29 — G-024/G-025/G-026 kabul incelemesi ve entegrasyonu

- Yiğit'in komutuyla Agents üç PR'ı #72/#73/#74 kabul koşullarına göre ayrı çalışma alanlarında inceledi. Gerçek katkı sahibi berkay-yalcinn; ayrı insan onayı yapılmış sayılmadı.
- Tekil 730/730/731 ve birlikte 753 test geçti. 54 kayıt, 52 geçerli rota/maliyet, iki zaman aşımı, 63 dosya hash'i, üretim/araç Git nesneleri, analiz üretimi ve grafikler denetlendi. Ayrıntı [D-004](deneyler.md#d-004--11-hafta-ana-deney-teslimlerinin-kabulü) kaydında.
- Rapor medyan yazımı ve kanıtı aşan iki ifade düzeltildi. `.gitattributes` çakışmaları tüm ailelerin satırlarını koruyarak çözüldü; ham kanıta dokunulmadı. #77 ve #78 main'e alındı; bu ortak kayıtlar #79 entegrasyonuna eklendi. PR incelemeleri GitHub'da kayıtlıdır.
- README, görev panosu ve deney kabul/devir kayıtları güncellendi. Mevcut yerel kirli çalışma korunmuştur. Sıradaki iş #75 / G-027; 11. hafta kapanışı ve ekip anlatımı henüz tamamlandı sayılmadı.


## 2026-12-02 — G-027 kabulü ve 11. hafta kapanış teslimi

- Yiğit'in komutuyla Agents, berkay-yalcinn'in PR #80 teslimini #75 kabul koşullarıyla karşılaştırdı. Yerel klasördeki mevcut değişiklikler korunarak ayrı geçici worktree kullanıldı.
- 54/54 kayıt, 52/52 rota ve 63/63 değişmez kaynak dosya doğrulandı; üç grafik görüntülendi. İlk 770 testten sonra iki boş-grafik sınır durumu ve eksik kayıtta analize devam sorunu düzeltildi; son **773 test** geçti. Kanıt ve komutlar [D-005](deneyler.md#d-005--g-027-çapraz-analiz-kabulü) kaydındadır.
- Kullanıcının yeni talebiyle [ekip-anlatimi.md](hafta-11/ekip-anlatimi.md) hazırlandı; toplantı teyidi koşulunun yerine belge teslimi [K-013](kararlar.md#k-013--11-hafta-anlatım-belgesi) ile kaydedildi. Gerçek toplantı veya bağımsız insan incelemesi uydurulmadı.
- Rapor genellemeleri/yuvarlama, README, görev, karar ve deney kayıtları güncellendi; aynı PR'a eklendi. Ana deney ve türetilmiş kanıt dosyaları değişmedi. Sonraki kapsam 12. haftanın rapor/sunum/demo/provasıdır.

## 2026-12-13 — G-028 CBS optimizasyon deneyi

Yiğit'in talebiyle Codex, ayrı dalda [K-014](kararlar.md#k-014--g-028-cbs-çatışma-seçimi) seçeneklerini, CLI'ı, karşılaştırma ve denetim araçlarını uyguladı. [D-006](deneyler.md#d-006--cbs-çatışma-önceliği) ölçümleri ve doğrulanmış rotalar eklendi. Mevcut 54 kayıt değişmedi.

CPython 3.13.2 ve pytest 9.2.0 ile `python -m pytest -q` 908 test geçti. Beş ayarın her biri 32 küçük referans senaryosuyla karşılaştırıldı. Çözümsüz örneklerde süre aşımı çözümsüzlük kanıtı sayılmadı. README'deki tek senaryo komutu 260 SoC verdi. G-027 --check 54/54 koşu, 52 rota ve 63/63 dosyayı doğruladı. Windows'ta tekrar çalıştırılmadı. Sıradaki adım komutla PR incelemesi.

## 2026-12-14 — G-030 tek kapı deneyi

Yiğit'in talebiyle Codex, [K-015](kararlar.md#k-015--kapı-geçişlerini-çizelgeleme) önerisini ayrı dalda uyguladı. [D-008](deneyler.md#d-008--tek-kapı-çizelgelemesi) için 9 kontrol ve 69 çizelgeleme koşusu yapıldı. Üç ve beş ajanlı testler sağ odanın hedef indisi hatasını ortaya çıkardı. Çıkış sayısı o odadan alınarak hata giderildi. Önceki 27 senaryo bayt düzeyinde aynı kaldı.

Yerel tam pakette 939 test geçti. Yirmi küçük örnek bağımsız Dijkstra ile, 3–6 ajan çizelgeleri tüm sıralar ile karşılaştırıldı. Üç ajanlı geri dönüş örneğinde alt sınır 15, serbest CBS ve referans maliyeti 18. Sekiz ajanlı CLI örneğinde SoC 260. D-006 denetimi ve G-027 çapraz kontrolü geçti. Windows'ta çalıştırılmadı. Sonraki adım komutla PR incelemesi.

## 2026-12-14 — G-031 harita çeşitliliği

Yiğit'in talebiyle Codex, açık #83'ün dc74b88 sürümünden ayrı dal açtı. [K-016](kararlar.md#k-016--harita-ve-yerleşim-rastgeleliğini-ayırma) ve K-017 kapsamında bağımsız tohumları, parametrik aileleri, uzun ve paralel geçitleri, komut satırı araçlarını ve [D-009](deneyler.md#d-009--geometri-deneyi) deneyini hazırladı. G-030 dalı ve main değişmedi.

991 yerel test geçti. Küçük tek ve paralel geçitlerde bağımsız ortak durum Dijkstra çözümüyle maliyet eşitliği sınandı. 135 senaryo tekrar üretildi, 108 koşu ve 106 başarılı rota kümesi denetlendi. Eski 27 girdi, D-006 ve D-008 denetimleri geçti. SVG yeniden üretildi ve görüntülendi. Windows denenmedi. G-031 ayrı yerel dalda tutuluyor.

14 Aralık 2026 — Yiğit’in isteğiyle Codex, G-031 PR teslimine [geliştirme raporunu](g-031/gelistirme-raporu.md) ekledi. #83 bağımlılığı, API geçişi, sonuç alanları ve iki zaman aşımı açıklandı. Kod ve ölçümler değişmedi.

## 2026-12-14 — G-030 ve G-031 entegrasyon incelemesi

Yiğit'in komutuyla Codex, [#83](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/83) ve [#84](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/84) değişikliklerini bağımlılık sırasıyla kontrol etti. #83'te dc74b88 ile 939 test geçti. fcd06eb birleşmesinin ağacı sınanan sürümle aynı. #84'ün hedefi bundan sonra main olarak değiştirildi. e8156a3 üzerinde 991 test geçti. Kabul güncellemesi yalnız belge içeriyor.

Tek kapı alt sınırı ve serbest aramaya dönüş, tohum ayrımı, geçit seçimi, eş girdiler ve kapsam sınırları kontrol edildi. Eski 27 girdi, G-027, D-006, D-008 ve #84'te D-009 denetimleri geçti. Testler yerel macOS sonuçlarıdır. GitHub üzerinde zorunlu ayrı insan onayı veya CI denetimi görülmedi. Bu kayıt bağımsız insan onayı değildir. Windows yeniden çalıştırılmadı.


## 2026-12-14 — Main PR birleştirme yetkisi

Yiğit’in doğrudan talebiyle Codex, [K-018](kararlar.md#k-018--main-birleştirme-yetkisinin-ekibe-açılması) kapsamında aktif main ruleset’inin PR istisnasını Write/Maintain/Admin rollerine genişletti. Kullanıcıların mevcut depo rolleri ve diğer dal korumaları değiştirilmedi. GitHub API’den ayarlar tekrar okundu; main PR zorunluluğu, doğrudan push engeli, force-push ve dal silme korumaları doğrulandı. Başka ekip üyesinin hesabıyla işlem yapılmış sayılmadı.

Kuralı tamamen devre dışı bırakma önerisi otomatik onay denetimince reddedildi ve uygulanmadı. Bunun yerine kural aktif tutularak yalnız PR kapsamındaki izin genişletildi. AGENTS, README, görev ve karar kayıtları ayrı dokümantasyon dalında güncellendi. Kod/deney değişikliği olmadığı için test paketi çalıştırılmadı; belge farkları ve biçim kontrol edildi.
