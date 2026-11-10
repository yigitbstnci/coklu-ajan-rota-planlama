# 6. Hafta — Dört Kişilik Paralel Hazırlık

Durum: G-002, G-003, G-005 (PR #23) ve G-007 (PR #22) belge teslimleri main dalında. [#14](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) Yiğit’in talebiyle kapatıldı. Kişi 1–4, ilk planın iş alanı etiketleridir. Ekip üyeleri işleri görev bazında üstlenir (K-010). Bu haftanın hedefi ortak problem tanımı, veri sözleşmesi, algoritma anlayışı ve deney planıdır.

## GitHub görevleri

| Geçici rol | İş | GitHub kaydı |
| --- | --- | --- |
| Kişi 1 | G-002 — Problem kuralları ve amaç | [Issue #1](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/1) |
| Kişi 2 | G-003 — Harita, veri ve arayüz | [Issue #2](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/2) |
| Kişi 3 | G-007 — Algoritma araştırması | [#14](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) · [önceki #3](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/3) |
| Kişi 4 | G-005 — Deney ve ölçüm planı | [#14](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) · [önceki #4](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/4) |

Issue #1 ve #2 belge teslimi olarak kapatıldı. G-007 ve G-005, [ortak 6. hafta kaydında](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) izlenir. Önceki #3 ve #4 kayıtları taşıma nedeniyle kapatıldı.

## Ortak başlangıç

Dört kişi önce [ortak başlangıç oturumunu ve S-001 örneğini](ortak-senaryo.md) ele alır. Toplantının ardından taslaklar paralel hazırlanır. Koordinat, maliyet veya hedef davranışı değişirse diğer teslimlere etkisi görüşülür.

## Çalışma düzeni

- Ortak başlangıç kaynakları: `proje.docx`, `docs/tasarim.md`, `docs/deneyler.md` ve bu görevler. Kaynaktaki teknik iddiaları doğrulanmış kabul etmeyin.
- Ortak başlangıç oturumundan sonra dört iş aynı anda taslak olarak başlayabilir. Bilinmeyen noktalarda gerekçeli öneri yazın; başka görevin bitmesini beklemek yerine varsayımı ve etkilenen görevi belirtin.
- Haftanın ortasında hedef davranışı, maliyet, koordinatlar ve sonuç durumlarını karşılaştırın. Haftanın sonunda dört teslimi birlikte tutarlı hâle getirin; temel model kararlarını ekipçe netleştirin.
- Her ekip üyesi üstlendiği işin **tek teslim belgesini** kendi görev dalında oluşturup PR açsın. Planlanan dosyalar henüz oluşturulmuş teslimler değildir. Ortak tasarım, görev panosu ve karar kaydı bu PR'ların inceleme/entegrasyon aşamasında Agents tarafından güncellenecek; bu hafta dört kişi aynı ortak dosyalarda çalışmayacak.
- PR'da görev/issue bağlantısı, karşılanan ölçütler, kaynaklar, varsayımlar ve açık sorular bulunsun. Kullanıcı komutuyla Agents incelemesi yapılacak. Görevin nihai tamamlanması, ortak sözleşmelerle uyum ve kabul edilen sonuçların asıl belgelere işlenmesini de içerir.

## G-002 — Kişi 1: Problem Kuralları ve Amaç

**Teslim:** `docs/hafta-06/g-002-problem-kurallari.md` (önerilen uzunluk 1–2 sayfa). Dal: `g-002-problem-kurallari`. İnsan sorumlu: Atanmadı. Başlangıç bağımlılığı: Ortak başlangıç oturumu.

Yapılacaklar: Robotların hareket/bekleme kurallarını, düğüm ve kenar çatışmalarını, hedefe varınca davranışını, geçerli başlangıç/hedef koşullarını ve optimize edilecek amacı tanımla. S-001 üzerinde kuralların etkisini göster. Hedefte kalma/kaybolma/yol verme seçeneklerini ve toplam maliyet/son bitiş zamanı ayrımını karşılaştır; önerini gerekçelendir.

Teslim ölçütleri:

- [ ] Hareket, zaman, bekleme maliyeti ve hedef sonrası davranış açıkça yazılmış.
- [ ] İki çatışma türü küçük zaman adımlı örneklerle gösterilmiş.
- [ ] Amaç fonksiyonu ve maliyetin nerede başlayıp bittiği tanımlanmış.
- [ ] En az bir geçerli ve bir geçersiz senaryo örneği verilmiş.
- [ ] Öneriler, kesinleşmiş kurallar ve açık sorular ayrılmış; G-003 ve G-005'e etkileri belirtilmiş.

Kapsam dışı: Kod yazmak veya diğer ekip üyeleri adına model kararı kesinleştirmek.

## G-003 — Kişi 2: Harita, Veri ve Arayüz Tasarımı

**Teslim:** `docs/hafta-06/g-003-veri-sozlesmeleri.md` (önerilen uzunluk 1–2 sayfa ve örnekler). Dal: `g-003-veri-sozlesmeleri`. İnsan sorumlu: Atanmadı. Başlangıç bağımlılığı: Ortak başlangıç oturumu; son hâli G-002 ve G-007 ile uyumlu olmalı.

Yapılacaklar: Harita, engel, ajan, başlangıç/hedef, zamanlı rota, kısıt ve planlayıcı sonucunun ortak veri biçimini öner. S-001 haritasını ve iki ajanını kullanarak örnek girdi/çıktı göster. A*, koordinatörler ve bağımsız doğrulayıcı arasındaki bilgi akışını açıkla.

Teslim ölçütleri:

- [ ] Koordinat sırası, başlangıç noktası, sınırlar ve zaman indekslemesi açık.
- [ ] Harita/ajan/rota/kısıt/sonuç alanları türleri ve anlamlarıyla tanımlanmış.
- [ ] Küçük örnek veri, alan tanımlarıyla tutarlı; bekleme ve kenar çatışmasını temsil edebiliyor.
- [ ] A* ve iki koordinatörün giriş/çıkışları, başarısızlık durumları ve doğrulayıcının rolü belirtilmiş.
- [ ] Rastgele, depo ve darboğaz haritaları için kısa üretim taslakları ile çözüm/zaman aşımı/çözüm bulunamadı ayrımı mevcut.

Kapsam dışı: Harita üreticisini veya algoritmaları uygulamak. Model kararı bekleyen alanları açık varsayım olarak işaretle.

## G-007 — Kişi 3: Algoritma Araştırması ve Karşılaştırma

**Teslim:** `docs/hafta-06/g-007-algoritmalar.md` (önerilen uzunluk 2–3 sayfa). Dal: `g-007-algoritmalar`. İnsan sorumlu: Atanmadı. Başlangıç bağımlılığı: Ortak başlangıç oturumu.

Yapılacaklar: Uzay-zaman A*, Prioritized Planning ve CBS'nin nasıl çalıştığını araştır. Ortak A* altyapısının iki yöntemde nasıl kullanılacağını, rezervasyon ve kısıt farkını anlat. S-001 çatışmasında iki yöntemin karar akışını göster.

Teslim ölçütleri:

- [ ] Üç algoritmanın akışı kısa sözde kod veya adım listesiyle açıklanmış.
- [ ] Bekleme eylemi, Manhattan sezgiseli ve maliyet arasındaki ilişki açıklanmış.
- [ ] Prioritized Planning'in sıra bağımlılığı ve CBS'nin alt/üst seviye ayrımı gösterilmiş.
- [ ] Çözüm bulma ve optimallik iddiaları geçerli oldukları varsayımlarla verilmiş; zaman sınırlarıyla karıştırılmamış.
- [ ] En az iki birincil akademik kaynağın bağlantısı ve desteklediği iddialar belirtilmiş; başlangıç belgesinde düzeltilmesi gereken ifadeler varsa listelenmiş.
- [ ] G-003 için gerekli arayüz bilgileri ve G-005 için karşılaştırma soruları çıkarılmış.

Kapsam dışı: Algoritma kodu veya gelişmiş CBS iyileştirmeleri geliştirmek.

## G-005 — Kişi 4: Deney ve Başarı Ölçütleri

**Teslim:** `docs/hafta-06/g-005-deney-plani.md` (önerilen uzunluk 1–2 sayfa ve tablolar). Dal: `g-005-deney-plani`. İnsan sorumlu: Atanmadı. Başlangıç bağımlılığı: Ortak başlangıç oturumu; son hâli G-002, G-003 ve G-007 ile uyumlu olmalı.

Yapılacaklar: İki yöntemi adil karşılaştıracak deney tablosunu, başarı ölçütlerini ve sonuç saklama biçimini öner. Başlangıç belgesindeki 32×32, engel oranı, ajan sayısı ve 30 saniye önerilerini değerlendir; küçük pilot ile asıl deney kümesini ayır. S-001 için ekipçe üretilen geçerli rotanın maliyetini elle hesaplayıp diğer teslimlerle karşılaştır.

Teslim ölçütleri:

- [ ] Harita türü, engel oranı, ajan sayısı, tohum listesi, tekrar sayısı ve zaman sınırı önerisi yazılmış; toplam koşu sayısı hesaplanmış.
- [ ] Başarı oranının paydası, süre ölçüm kapsamı, alt/üst seviye düğüm sayaçları ve toplam yol maliyeti tanımlanmış.
- [ ] Aynı senaryoları kullanma, bağımsız rota doğrulaması ve yeniden üretim için kaydedilecek ortam/sürüm bilgileri belirtilmiş.
- [ ] Zaman aşımı, geçersiz çıktı, çözüm bulunamadı ve kanıtlı çözümsüzlüğün raporlama biçimi ayrılmış; başarısız koşulara sıfır maliyet verilmemiş.
- [ ] Örnek boş sonuç tablosu ve üretilecek grafiklerin listesi hazırlanmış; gerçek deney yapılmış gibi sonuç yazılmamış.

Kapsam dışı: Deneyleri çalıştırmak veya ölçülmemiş performans sonucu üretmek.

## Küçük teslimler ve ekip içi anlatım

Her PR tek bir gözden geçirilebilir çıktıya odaklansın. İlk taslak hazır olduğunda taslak PR açılabilir. İnceleme talebinde PR incelemeye hazır hâle getirilir. Kullanıcı hafta ortasında ve sonunda “PR’ları kontrol et” komutunu verebilir. Başka işleri engelleyen model ve arayüz değişiklikleri önce ele alınır.

Aktif haftaların sonunda herkes kendi katkısını yaklaşık beş dakikada S-001 üzerinden anlatsın. Başka bir üye örneği takip edip bir soruyla veya tekrar hesaplamayla anladığını göstersin. Açık kalan uyumsuzluk PR’a yazılsın.

## Hafta sonu ortak çıkış ölçütü

Aşağıdaki ölçütler ilk hafta planına aittir. #14’ün fiilî kapanış durumu aşağıdaki notlarda kayıtlıdır.

- Ortak karar oturumunun sonuçları kaydedilmiş ve temel model tercihleri netleşmiş olmalı.
- Dört teslim S-001 için aynı kuralları ve tutarlı rota/maliyet hesabını kullanmalı.
- Ekip içi anlatım ve dört teslimin incelemesi tamamlanmış olmalı.
- Kabul edilen sonuçlar `docs/tasarim.md`, `docs/kararlar.md` ve `docs/deneyler.md` belgelerine aktarılmalı.

## G-005 ve G-007 teslimleri

[Deney planı](g-005-deney-plani.md) PR #23, [algoritma araştırması](g-007-algoritmalar.md) PR #22 ile birleştirildi. Belge teslimleri incelendi ve [ortak tasarımda](../tasarim.md) eşleştirildi. Kod uygulaması #15–#20’de izleniyor.

## Kapanış notları

- **Model ve arayüz.** İlk kapanışta K-005 Yiğit’in çalışma kararı, K-007 ve K-008 ise öneri olarak kaydedilmişti. [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30) kapsamında dört ekip üyesinin (`yigitbstnci`, `berkay-yalcinn`, `canfidan`, `Melhisk03`) yazılı değerlendirmesi `canfidan` tarafından toplandı: K-005 (erken uğrayıp ayrılabilme ve son varışta kalıcı hedef işgali), K-007 (ayrık eşzamanlı adımlar, serbest takip, birincil amaç SoC / ikincil makespan, kısıta bağlı zaman adımı ufku `T_max` ile 30 sn duvar saati sınırının ayrımı) ve K-008 (satır içi JSON senaryo, `(x, y)` koordinatı, ortak `ConstraintTable`/`PlannerResult` arayüzleri ve bağımsız doğrulayıcı) [karar kaydında](../kararlar.md) kabul edildi.
- **Ekip içi anlatım.** Kısa anlatım örneği [S-001](ortak-senaryo.md). Doğrudan rotalar merkezde t=2’de çakışır. Bir ajan bir adım bekleyince geçerli planın SoC’si 9, makespan’i 5 olur. PP, ilk planlanan rotayı sabit tutar. CBS, merkez çatışması için iki ayrı kısıt dalı açar (`VertexConstraint(A, (2,2), 2)` ve `VertexConstraint(B, (2,2), 2)`). [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30) altında dört teslimin (`G-002`, `G-003`, `G-007`, `G-005`) S-001 üzerindeki bağlantıları, `SoC = 8` alt sınırının imkânsızlığı / `SoC = 9` tekrar hesabı ve R8 (`t > T_son`) ile R13 (`T_max` vs. 30 sn süre sınırı) soru-cevap kontrolü kaydedildi.

Yiğit’in talebiyle #14 belge entegrasyonu tamamlandıktan sonra kapatıldı; açık kalan ekip teyidi ve anlatım kaydı [#30](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/30) üzerinden tamamlandı.
