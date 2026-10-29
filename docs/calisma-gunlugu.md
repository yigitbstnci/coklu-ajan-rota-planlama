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

## Kayıt şablonu

- Tarih ve kısa başlık:
- İş/karar/deney kimlikleri:
- Katkı yapan kişi veya araç:
- Ne değişti ve hangi dosya/bileşen etkilendi:
- Nasıl yapıldı ve neden:
- Doğrulama, kanıt ve varsa sınırlamalar:
- Kalan iş / sonraki adım:
