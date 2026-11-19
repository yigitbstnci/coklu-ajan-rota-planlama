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

## 2026-11-19 — G-020 iki yöntemli pilot görevinin açılması

- Kullanıcının talebiyle Codex, 10. haftanın altı gerçek pilot koşusunu [G-020 / #56](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/56) olarak açtı. Sorumlu atanmadı; görev bekliyor.
- G-005 protokolü ve mevcut çalıştırıcı üzerinden aynı sürüm/ortam, sabit seçenekler, rota/maliyet doğrulaması, S-002 durum ayrımı, kayıt tutarlılığı, ekipçe erişilebilir ham kanıt ve 54 ana koşu için hazırlık kontrolü tanımlandı. Ayrıntılı kabul koşulları issue'da; burada tekrarlanmaz.
- Doğrulama: `python3 scripts/run_experiments.py --dry-run --group pilot --methods pp cbs --time-limit 30` mevcut main `4dcf5b9` üzerinde tam altı benzersiz koşu listeledi; yöntem eşlerinin hash'leri aynı. GitHub issue'su ve belge bağlantıları kontrol edildi. Bu iş planlamadır; gerçek pilot koşusu veya yeni test paketi çalıştırılmadı.
- Sonraki adım: Görevin üstlenilmesi ve issue'daki komut/teslim düzeniyle pilotun yürütülmesi. D-001 ve eski ham sonuçlar korunur; yeni sonuç olmadan deney kaydı tamamlandı sayılmaz.

## 2026-11-19 — 10. haftanın dört kişiye ayrılması

- Kullanıcı haftalık dört kişilik iş paylaşımının korunmasını istedi. Codex, önceki G-020 / #56 kapsamını koşular ve ham kayıt teslimiyle sınırlandırdı; CBS kapsamlı doğrulaması için G-021 / #58, bağımsız pilot denetimi için G-022 / #59, değerlendirme/ana deney hazırlığı ve ekip anlatımı için G-023 / #60 açtı.
- Dört işin tek sorumlusu, ayrı teslim yolları, kabul koşulları, paralel hazırlık ve nihai teslim bağımlılıkları belirtildi; henüz insan ataması yapılmadı. G-020 ile G-022 arasında döngüsel kapanış koşulu kurulmadı. Algoritma kusurları G-021'e, çalıştırıcı/kayıt kusurları G-020'ye yönlendirilir; değişen sürümde pilot ve denetim yenilenir.
- Önceki tek görev planlama kaydı tarihçe olarak korunur; güncel kapsam görev panosu ve dört issue'dadır. Açık planlama PR #57 bu dağılıma göre güncellendi.
- Doğrulama: Dört issue'nun içerikleri, çapraz bağlantıları, açık/atanmamış durumları geri okunarak kontrol edildi; belge bağlantıları ve biçim denetimi yapıldı. Bu işlem görev planlamasıdır; gerçek pilot, CBS testleri veya bağımsız deney denetimi yürütülmedi.
- Sonraki adım: Dört ekip üyesinin işleri üstlenip güncel main üzerinden paralel hazırlığa başlaması; final pilot öncesinde G-021 kod kabulünün tamamlanması.
