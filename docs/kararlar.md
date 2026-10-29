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
