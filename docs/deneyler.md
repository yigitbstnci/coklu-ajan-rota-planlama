# Deney Kayıtları

Henüz pilot veya ana karşılaştırma deneyi yapılmadı. Bu belge deney protokolünü ve gerçekleştirilen deney koşularının kayıtlarını tutacak. Planlanan ve gerçekleşen koşular ayrı izlenir.

## Güncel protokol

[PR #23](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/23) ile alınan [G-005 deney planı](hafta-06/g-005-deney-plani.md), matris, sabit ayarlar, tekrar üretim bilgileri ve raporlamanın asıl kaydıdır. Plan **6 pilot + 54 ana = 60 koşu** içerir. Manhattan sezgiseli ve PP için ajan kimliği sırası sabittir. BFS ve diğer sıralar ek deney kapsamındadır. S-003-cep [G-007 araştırma örneği](hafta-06/g-007-algoritmalar.md) olarak kalır.

[Ortak tasarım](tasarim.md#koşu-sonucu-ve-ölçümler) koşu durumu, ayrı senaryo bilgisi ve sayaç sözleşmesini tanımlar. S-001 için **SoC 9, makespan 5** el hesabıdır. Pilot ve ana deneyler uygulama doğrulandıktan sonra kaydedilecek.

G-016'nın 60 sabit tohumlu küçük senaryo taraması ve G-017'nin referans çözücü karşılaştırmaları algoritma doğrulamasıdır; G-005'in 60 koşuluk deney matrisi değildir. Tekrar komutları ve kapsam [PP teslim notunda](hafta-09/g-016-pp-dogrulama.md), [CBS teslim notunda](hafta-09/g-017-cbs-ilk-surum.md) ve [entegrasyon kanıtında](is-takibi.md#9-hafta--ilk-entegrasyon-kanıtı). Bu sonuçlardan performans karşılaştırması çıkarılmadı.

## Deney şablonu

- Kimlik, tarih ve yapan kişi: D-...
- Araştırma sorusu / hipotez:
- İlgili görev ve kararlar:
- Kod sürümü: Git varsa commit kimliği ve kaydedilmemiş değişiklikler; yoksa kullanılan kaynak sürümünü ayırt eden kayıt.
- Ortam: İşletim sistemi, işlemci, RAM, Python ve kullanılan paket sürümleri.
- Yöntemler ve ayarları: Öncelik sırası, sezgisel, kısıt/çatışma seçimi, zaman/arama sınırı.
- Senaryolar: Harita dosyası veya üretici sürümü, boyut, düzen, engel oranı, ajan sayısı, başlangıç/hedefler, tohumlar ve tekrar sayısı.
- Yeniden çalıştırma: Gerçekten kullanılan komut ve yapılandırma dosyası.
- Ham sonuç konumu: Proje içindeki gerçek dosya yolu veya erişilebilir kaynak.
- Doğrulama: Rota geçerliliği, çatışma kontrolleri ve varsa başarısız örnek.
- Sonuçlar: Başarı oranı, süre, düğüm sayısı, toplam yol maliyeti; birimler ve özetleme yöntemi.
- Başarısızlıklar ve yorum: Gözlem ile çıkarımı ayır; dayanağı olmayan neden belirtme.
- Sonraki adım:

## Gerçekleştirilen deneyler

Henüz kayıt yok. Gerçek koşu yapılmadan D-... kimliğiyle sonuç kaydı oluşturma.
