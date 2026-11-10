# Deney Kayıtları

Henüz gerçekleştirilmiş deney yok. Bu belge deney protokolünü ve gerçekleştirilen koşuların kayıtlarını tutacak. Başlangıç belgesindeki sayılar plan önerisidir; sonuç değildir.

## Protokol taslağı

- Kaynak önerisi: 32×32 haritalar; rastgele engel, depo ve darboğaz düzenleri; %10/%20/%30 engel oranları; 2/4/8/12/16/20 ajan; 30 saniye zaman sınırı.
- Aynı karşılaştırmada iki yöntem aynı haritayı, ajan başlangıç/hedeflerini, maliyet modelini ve zaman sınırını kullanmalı.
- Tohumlar, senaryo üretimi, tekrar sayısı, çalışma ortamı ve yöntemlerin seçenekleri önceden kaydedilmeli. Rastgele üretimin yeniden oluşturulamadığı durumlar için gerçek senaryo verisi de saklanmalı.
- Başarı yalnızca bağımsız rota/çatışma doğrulamasından geçen çözüm için sayılmalı. Doğrulayıcı henüz uygulanmadı.
- Başarı oranının paydası, süre ölçümünün kapsamı, düğüm sayacının hangi seviyeye ait olduğu, toplam yol maliyetinde bekleme/hedef sonrası davranışı ve tekrarların özetlenme yöntemi G-005 kapsamında kesinleştirilecek.
- Zaman aşımı, uygulama hatası, arama ufku sınırı ve algoritmanın çözüm bulamaması ayrı kaydedilmeli. Çözümsüzlük ancak dayanak/kanıt varsa bu adla raporlanmalı.
- Başarısız koşulara sıfır yol maliyeti yazılmamalı; ortak çözülen senaryolarla yapılan maliyet karşılaştırmasının kapsamı açık olmalı.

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

## G-005 belge teslimi — 10 Kasım 2026

[PR #23](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/23) ile alınan [deney planı](hafta-06/g-005-deney-plani.md), güncel matris ve ölçüm tanımlarının asıl kaydıdır. Yukarıdaki başlangıç önerilerinin yerine teslimdeki kapsam esas alınır. Ortak model/sayaç uyumu #14 altında açık. Gerçek deney henüz yapılmadı.
