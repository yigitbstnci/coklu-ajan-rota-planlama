# 6. Hafta — Dört Kişilik Paralel Hazırlık

Durum: Görevler planlandı; uygulama ve araştırma çalışmaları henüz başlamadı. Kişi 1–4 geçici rol etiketleridir, gerçek isim/GitHub ataması değildir. Bu hafta hedefimiz 7. haftanın kodlamasına yetecek ortak problem tanımı, veri sözleşmesi, algoritma anlayışı ve deney planıdır. Çalışan algoritma veya deney sonucu teslimi beklenmez.

## GitHub görevleri

| Geçici rol | İş | GitHub kaydı |
| --- | --- | --- |
| Kişi 1 | G-002 — Problem kuralları ve amaç | [Issue #1](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/1) |
| Kişi 2 | G-003 — Harita, veri ve arayüz | [Issue #2](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/2) |
| Kişi 3 | G-007 — Algoritma araştırması | [Issue #3](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/3) |
| Kişi 4 | G-005 — Deney ve ölçüm planı | [Issue #4](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/4) |

Görev kayıtları açık ve gerçek GitHub hesaplarına atanmamıştır. İsimler belirlendiğinde bu rol etiketleri kişilerle eşleştirilecek.

## Çalışma düzeni

- Ortak başlangıç kaynakları: `proje.docx`, `docs/tasarim.md`, `docs/deneyler.md` ve bu görevler. Kaynaktaki teknik iddiaları doğrulanmış kabul etmeyin.
- Dört iş aynı anda taslak olarak başlayabilir. Bilinmeyen noktalarda gerekçeli öneri yazın; başka görevin bitmesini beklemek yerine varsayımı ve etkilenen görevi belirtin.
- Haftanın ortasında hedef davranışı, maliyet, koordinatlar ve sonuç durumlarını karşılaştırın. Haftanın sonunda dört teslimi birlikte tutarlı hâle getirin; temel model kararlarını ekipçe netleştirin.
- Her kişi aşağıda kendisine ayrılan **tek teslim belgesini** kendi görev dalında oluşturup PR açsın. Planlanan dosyalar henüz oluşturulmuş teslimler değildir. Ortak tasarım, görev panosu ve karar kaydı bu PR'ların inceleme/entegrasyon aşamasında Codex tarafından güncellenecek; bu hafta dört kişi aynı ortak dosyalarda çalışmayacak.
- PR'da görev/issue bağlantısı, karşılanan ölçütler, kaynaklar, varsayımlar ve açık sorular bulunsun. Kullanıcı komutuyla Codex incelemesi yapılacak. Görevin nihai tamamlanması, ortak sözleşmelerle uyum ve kabul edilen sonuçların asıl belgelere işlenmesini de içerir.

## G-002 — Kişi 1: Problem Kuralları ve Amaç

**Teslim:** `docs/hafta-06/g-002-problem-kurallari.md` (önerilen uzunluk 1–2 sayfa). Dal: `g-002-problem-kurallari`. İnsan sorumlu: Atanmadı. Başlangıç bağımlılığı: Yok.

Yapılacaklar: Robotların hareket/bekleme kurallarını, düğüm ve kenar çatışmalarını, hedefe varınca davranışını, geçerli başlangıç/hedef koşullarını ve optimize edilecek amacı tanımla. Hedefte kalma/kaybolma/yol verme seçeneklerini ve toplam maliyet/son bitiş zamanı ayrımını karşılaştır; önerini gerekçelendir.

Teslim ölçütleri:

- [ ] Hareket, zaman, bekleme maliyeti ve hedef sonrası davranış açıkça yazılmış.
- [ ] İki çatışma türü küçük zaman adımlı örneklerle gösterilmiş.
- [ ] Amaç fonksiyonu ve maliyetin nerede başlayıp bittiği tanımlanmış.
- [ ] En az bir geçerli ve bir geçersiz senaryo örneği verilmiş.
- [ ] Öneriler, kesinleşmiş kurallar ve açık sorular ayrılmış; G-003 ve G-005'e etkileri belirtilmiş.

Kapsam dışı: Kod yazmak veya diğer ekip üyeleri adına model kararı kesinleştirmek.

## G-003 — Kişi 2: Harita, Veri ve Arayüz Tasarımı

**Teslim:** `docs/hafta-06/g-003-veri-sozlesmeleri.md` (önerilen uzunluk 1–2 sayfa ve örnekler). Dal: `g-003-veri-sozlesmeleri`. İnsan sorumlu: Atanmadı. Başlangıç bağımlılığı: Yok; son hâli G-002 ve G-007 ile uyumlu olmalı.

Yapılacaklar: Harita, engel, ajan, başlangıç/hedef, zamanlı rota, kısıt ve planlayıcı sonucunun ortak veri biçimini öner. Basit bir 5×5 harita ve iki ajanla örnek girdi/çıktı göster. A*, koordinatörler ve bağımsız doğrulayıcı arasındaki bilgi akışını açıkla.

Teslim ölçütleri:

- [ ] Koordinat sırası, başlangıç noktası, sınırlar ve zaman indekslemesi açık.
- [ ] Harita/ajan/rota/kısıt/sonuç alanları türleri ve anlamlarıyla tanımlanmış.
- [ ] Küçük örnek veri, alan tanımlarıyla tutarlı; bekleme ve kenar çatışmasını temsil edebiliyor.
- [ ] A* ve iki koordinatörün giriş/çıkışları, başarısızlık durumları ve doğrulayıcının rolü belirtilmiş.
- [ ] Rastgele, depo ve darboğaz haritaları için kısa üretim taslakları ile çözüm/zaman aşımı/çözüm bulunamadı ayrımı mevcut.

Kapsam dışı: Harita üreticisini veya algoritmaları uygulamak. Model kararı bekleyen alanları açık varsayım olarak işaretle.

## G-007 — Kişi 3: Algoritma Araştırması ve Karşılaştırma

**Teslim:** `docs/hafta-06/g-007-algoritmalar.md` (önerilen uzunluk 2–3 sayfa). Dal: `g-007-algoritmalar`. İnsan sorumlu: Atanmadı. Başlangıç bağımlılığı: Yok.

Yapılacaklar: Uzay-zaman A*, Prioritized Planning ve CBS'nin nasıl çalıştığını araştır. Ortak A* altyapısının iki yöntemde nasıl kullanılacağını, rezervasyon ve kısıt farkını anlat. Bir küçük çatışma örneğinde iki yöntemin karar akışını göster.

Teslim ölçütleri:

- [ ] Üç algoritmanın akışı kısa sözde kod veya adım listesiyle açıklanmış.
- [ ] Bekleme eylemi, Manhattan sezgiseli ve maliyet arasındaki ilişki açıklanmış.
- [ ] Prioritized Planning'in sıra bağımlılığı ve CBS'nin alt/üst seviye ayrımı gösterilmiş.
- [ ] Çözüm bulma ve optimallik iddiaları geçerli oldukları varsayımlarla verilmiş; zaman sınırlarıyla karıştırılmamış.
- [ ] En az iki birincil akademik kaynağın bağlantısı ve desteklediği iddialar belirtilmiş; başlangıç belgesinde düzeltilmesi gereken ifadeler varsa listelenmiş.
- [ ] G-003 için gerekli arayüz bilgileri ve G-005 için karşılaştırma soruları çıkarılmış.

Kapsam dışı: Algoritma kodu veya gelişmiş CBS iyileştirmeleri geliştirmek.

## G-005 — Kişi 4: Deney ve Başarı Ölçütleri

**Teslim:** `docs/hafta-06/g-005-deney-plani.md` (önerilen uzunluk 1–2 sayfa ve tablolar). Dal: `g-005-deney-plani`. İnsan sorumlu: Atanmadı. Başlangıç bağımlılığı: Yok; son hâli G-002, G-003 ve G-007 ile uyumlu olmalı.

Yapılacaklar: İki yöntemi adil karşılaştıracak deney tablosunu, başarı ölçütlerini ve sonuç saklama biçimini öner. Başlangıç belgesindeki 32×32, engel oranı, ajan sayısı ve 30 saniye önerilerini değerlendir; küçük pilot ile asıl deney kümesini ayır.

Teslim ölçütleri:

- [ ] Harita türü, engel oranı, ajan sayısı, tohum listesi, tekrar sayısı ve zaman sınırı önerisi yazılmış; toplam koşu sayısı hesaplanmış.
- [ ] Başarı oranının paydası, süre ölçüm kapsamı, alt/üst seviye düğüm sayaçları ve toplam yol maliyeti tanımlanmış.
- [ ] Aynı senaryoları kullanma, bağımsız rota doğrulaması ve yeniden üretim için kaydedilecek ortam/sürüm bilgileri belirtilmiş.
- [ ] Zaman aşımı, geçersiz çıktı, çözüm bulunamadı ve kanıtlı çözümsüzlüğün raporlama biçimi ayrılmış; başarısız koşulara sıfır maliyet verilmemiş.
- [ ] Örnek boş sonuç tablosu ve üretilecek grafiklerin listesi hazırlanmış; gerçek deney yapılmış gibi sonuç yazılmamış.

Kapsam dışı: Deneyleri çalıştırmak veya ölçülmemiş performans sonucu üretmek.

## Hafta sonu ortak çıkış ölçütü

Dört teslim incelenmiş, temel model kararları netleşmiş, veri/algoritma/ölçüm tanımları birbiriyle uyumlu ve kabul edilen sonuçlar `docs/tasarim.md`, `docs/kararlar.md`, `docs/deneyler.md` belgelerine aktarılmış olmalı. G-004 kapsamında gerçek isimler ve GitHub hesapları ayrıca netleştirilmeli. Bu koşullar sağlanmadan 6. hafta tamamlandı sayılmaz.
