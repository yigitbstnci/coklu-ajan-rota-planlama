# G-005 Deney Planı

Bu taslak, Öncelikli Planlama (PP) ve CBS'yi aynı senaryolarda karşılaştırmak için hazırlanmıştır. Araştırma sorusu, **harita düzeni ve ajan sayısı değiştikçe başarı oranı, planlama süresi ve toplam rota maliyetinin nasıl değiştiğidir**. Protokol Yiğit ile hazırlandı. Sonuç durumları ve maliyet tanımları [ortak tasarımla](../tasarim.md) eşleştirildi. Maliyet modelinin ekip onayı [K-007](../kararlar.md#k-007--zaman-takip-amaç-ve-ufuk) altında açık.

## Deney matrisi

| Grup | Senaryolar | Koşu sayısı | Amaç |
| --- | --- | ---: | --- |
| Pilot | S-001, S-001-K, S-002-koridor | 3 × 2 = **6** | Rota doğrulaması, maliyet hesabı ve sonuç durumlarının doğru kaydedildiğini kontrol etmek. |
| Ana deney | 32×32 rastgele engelli, depo ve darboğaz haritaları. 2, 4 veya 8 ajan. Her ayar için 3 tohum. | 3 × 3 × 3 × 2 = **54** | Harita düzeni ve ajan sayısına göre yöntemleri karşılaştırmak. |

Toplam **60 koşu** planlandı. Ana deneyde her harita türü, ajan sayısı ve tohum birleşimi bir senaryo üretir. Her yöntem o dosyada bir kez çalışır. Tohumlar farklı senaryolar üretmek içindir. Aynı senaryoda ek zaman ölçümü tekrarları bu sayıya dahil değildir.

- Rastgele haritada engel oranı **%20**.
- Depo haritasında raflar **2×6 hücre** (2 sütun, 6 satır). Raflar arası koridor ve çevre koridoru **1 hücre** genişliğinde.
- Darboğaz haritasında iki oda, ortadaki dikey duvarda **1 hücrelik tek geçitle** bağlanır. **Bekleme cebi sayısı 0**. Başlangıç ve hedefler duvarın karşı taraflarından seçilir. Robotlar geçit öncesi odalarda bekleyebilir.
- Harita düzeni ve doğal engel yoğunluğu birlikte değişebileceğinden sonuçlar her düzenin bütünü için yorumlanır.
- Önerilen tohumlar **11, 22, 33**. Üretici sürümü ve ayarları kaydedilir. Her senaryo JSON olarak saklanır ve planlayıcılardan önce geçerliliği denetlenir.
- %10/%30 engel, daha yüksek ajan sayıları, BFS sezgiseli ve farklı öncelik sıraları ayrı genişletme deneyleri olabilir. Bu seçenekler 60 koşuluk matrise dahil değildir.

## Karşılaştırma koşulları

- Her iki yöntem aynı senaryo dosyasını, problem kurallarını ve bağımsız rota doğrulayıcıyı kullanır.
- İki yöntemin ortak uzay-zaman A* sezgiseli **Manhattan**. PP sırası **ajan kimliği**.
- Koşular aynı makinede, sırayla ve planlayıcı başına **30 saniye** sınırıyla yürütülür. Eşzamanlı koşularla işlemci paylaşımı oluşturulmaz.
- Her koşu için kod sürümü, işletim sistemi, işlemci, RAM, Python/paket sürümleri, senaryo dosyası, tohum, üretici ayarları, planlayıcı seçenekleri ve kullanılan komut kaydedilir. Ham sonuçlar senaryo ve yöntem kimliğiyle ilişkilendirilir.

## Ölçüm ve durum kuralları

| Ölçüm | Tanım ve raporlama |
| --- | --- |
| Başarı oranı | Her yöntem ve ana deney grubu için bağımsız doğrulayıcıdan geçen `COZULDU` koşuları ÷ ana deneyin geçerli senaryo koşuları. Geçerli bir senaryodaki zaman aşımı, çözüm bulunamaması, geçersiz çıktı ve hata paydada kalır. Geçersiz girdi ayrı kaydedilir. |
| Planlama süresi | Planlayıcı çağrısının başından dönüşüne kadar duvar saati, saniye. Dosya okuma, bağımsız doğrulama ve gösterim hariç. Başarılı sürelerin medyanı, başarı ve zaman aşımı sayısıyla birlikte verilir. |
| SoC ve makespan | Her ajanın hedefe kalıcı varış zamanı maliyetidir. Varış öncesi bekleme sayılır, sonrasındaki bekleme sayılmaz. SoC maliyetlerin toplamı, makespan en büyük varış zamanıdır. Maliyet karşılaştırması iki yöntemin de doğrulanmış çözüm verdiği aynı senaryolarda yapılır. |
| Genişletilen düğümler | Bir koşudaki tüm A* çağrılarının [`expanded` sayaçları](g-003-veri-sozlesmeleri.md#uzay-zaman-a) toplanır. CBS üst seviye sayacı, kuyruktan alınıp çatışmayı çözmek için dallandırılan kısıt ağacı düğümlerini sayar. Yalnızca üretilen veya kuyrukta bekleyen düğümler ve çözüm olarak döndürülen çatışmasız son düğüm sayılmaz. PP için bu sütun uygulanamaz. |

Sonuçlar `COZULDU`, `COZUM_BULUNAMADI`, `ZAMAN_ASIMI`, `GECERSIZ_CIKTI`, `GECERSIZ_SENARYO` ve `HATA` olarak ayrı tutulur. Kanıtlı çözümsüzlük senaryoya ait bir bilgidir. S-002 gibi kanıtlı örnekler pilotta ayrı raporlanır. Bir koşunun zaman aşımı, senaryonun bilinen özelliği yüzünden başka bir durumla değiştirilmez. Doğrulanmış plan yoksa maliyet alanları boş kalır.

## S-001 el hesabı

[Ortak 5×5 haritada](ortak-senaryo.md) A ilk adımda bekler, ardından dört adım gider ve `t=5`'te hedefe ulaşır. B dört adımda `t=4`'te varır. B merkeze `t=2`'de, A `t=3`'te girer. B'nin hedefteki ek beklemesi maliyet yaratmaz. Beklenen **SoC = 5 + 4 = 9**, **makespan = max(5, 4) = 5**. Bu değerler planın el hesabıdır. Süre ve düğüm sayısı gerçek koşuda doldurulur.

## Boş sonuç tablosu ve grafikler

Her satır bir koşudur. Senaryo dosyası ve sürüm/ortam kaydı satıra senaryo ve koşu kimliğiyle bağlanır.

| Koşu | Grup | Senaryo | Harita | Ajan | Tohum | Yöntem | Sonuç | Planlama (s) | SoC | Makespan | A* düğüm | CBS üst düğüm | Kanıtlı çözümsüz | Not |
| --- | --- | --- | --- | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| | | | | | | | | | | | | | | |

Rapor grafikleri harita türü ve ajan sayısına göre **başarı oranını**, başarılı koşuların **medyan planlama süresini** ve ortak çözülen senaryolardaki **SoC farkını** gösterir. Her grafikte senaryo sayısı, süre analizinde zaman aşımı sayısı ve maliyet grafiğinde eşleşen çözüm sayısı belirtilir.
