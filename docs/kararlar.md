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
- Durum: Kabul edildi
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
