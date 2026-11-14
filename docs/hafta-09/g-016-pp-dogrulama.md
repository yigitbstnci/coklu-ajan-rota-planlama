# G-016 · Öncelikli Planlama sağlamlık doğrulaması

[Görev ve kabul ölçütleri](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/44) · [Teknik tasarım](../tasarim.md) · [Deney protokolü](../hafta-06/g-005-deney-plani.md)

Bu teslim, PP'nin küçük haritalarda rezervasyon, çatışma ve süre sınırı davranışlarını sınar. PP mevcut öncelik sırasını ve ortak A* aramasını kullanır. G-017'nin CBS geliştirmesiyle ortak A*/kısıt arayüzleri korunur.

## Davranış kapsamı

Mevcut PP örnekleri [`tests/test_prioritized.py`](../../tests/test_prioritized.py), rezervasyon birim testleri [`tests/test_constraints.py`](../../tests/test_constraints.py), CLI ve durum kontrolleri [`tests/test_runner.py`](../../tests/test_runner.py) içinde. Yeni örnekler [`tests/test_pp_regressions.py`](../../tests/test_pp_regressions.py) içinde.

| Davranış | Mevcut kanıt | G-016 ile eklenen kontrol |
| --- | --- | --- |
| Bekleme | S-001 terminal testinde B, kavşak açılana kadar bir adım bekler. | **Cep çıkışında bekleme.** B'nin tek çıkışı A tarafından işgal edildiği için B bir adım bekler, A hücreyi boşaltırken geçide girer. SoC 8, makespan 5. |
| Düğüm çatışması | S-001, S-001-K ve dört ajanlı kavşak planları bağımsız doğrulamadan geçer. | Cep çıkışı senaryosu B'nin A ile aynı zaman adımında çıkış hücresini işgal etmesini önleyen beklemeyi doğrudan sınar. |
| Karşılıklı kenar geçişi | Rezervasyon birim testi ters yönü yasaklar. S-002-koridor ve S-003-cep PP'nin plan bulamadığı örneklerdir. | **2×2 karşılıklı geçiş.** B, A ile ilk adımda yer değiştirmek yerine alt sıradan dolaşır. SoC 4, makespan 3. |
| Serbest takip | S-001'de B, A'nın boşalttığı merkeze girer. | **Tek sıralı dar geçit.** B iki adım boyunca A'nın aynı adımda boşalttığı hücreye girer. SoC 4, makespan 2. |
| Son varıştan sonra hedef işgali | Rezervasyon birim testi hedefin sonraki adımlarda da kapalı olduğunu doğrular. | **Park edilmiş hedefi dolaşma.** A hedefe vardığında B'nin en kısa yolu kapanır. B başka sıradan geçer. SoC 7, makespan 6. |
| Başlangıç = hedef | Bağımsız doğrulayıcı ve tek ajan testleri sıfır maliyetli kalmayı sınar. | **Hedefinden ayrılıp dönme.** B başlangıçta hedefindedir, A geçerken yan cebe çekilir ve sonra döner. SoC 4, makespan 2. |
| Süre sınırı | PP testinde süre A* başlamadan dolmuştur. S-002 CLI testi `ZAMAN_ASIMI` ile `COZUM_BULUNAMADI` durumlarını ayrı sınar. | **Rezervasyon sırasında süre sınırı.** Kontrollü saat ilk veya son rotayı kaydederken sınıra ulaşır. PP ilgili ajanı bildirir ve plansız `ZAMAN_ASIMI` verir. |

## Yeniden üretilen hata ve düzeltme

İki ajanlı, dört serbest hücreli tek sıra kullanıldı. A `(1,0)` → `(3,0)`, B `(0,0)` → `(2,0)` hareket eder. Kontrollü saat, ilk veya son rota `ReservationTable.add_path` ile kaydedilirken 1 saniyelik sınıra ulaşır. Düzeltme öncesi ilk rezervasyonda zaman aşımı bir sonraki ajana atfedildi. Son rezervasyonda ise süre dolduğu halde `COZULDU` ve plan döndü. İki regresyon da düzeltme öncesi başarısız oldu.

PP artık A* sonrasında ve rota rezervasyonunu kaydettikten sonra aynı duvar saati sınırını kontrol ediyor. Sınırın dolduğu kontrolün zamanı `runtime_s` hesabında da kullanılıyor. Sonuç `ZAMAN_ASIMI`, plan boş ve `failed_agent` süre dolarken rotası işlenen ajan. Her iki regresyon düzeltme sonrası geçti.

## Sabit tohumlu küçük senaryo taraması

Her tohum için yerel `Random` ile tek engelli bir harita üretilir. Serbest hücreler satır sırasında alınır. Başlangıçlar ve hedefler kendi kümelerinde tekrarsız örneklenir. 60 benzersiz girdinin tamamı V1–V3 denetiminden geçti. PP için ajan kimliği sırası, Manhattan sezgiseli ve koşu başına 30 saniye varsayılan sınır kullanıldı.

| Harita | Ajan | Tohumlar (dahil) | Senaryo |
| --- | ---: | --- | ---: |
| 3×3 | 2 | 0–19 | 20 |
| 3×3 | 3 | 20–39 | 20 |
| 4×3 | 3 | 40–59 | 20 |

Her senaryo [`tests/oracle.py`](../../tests/oracle.py) içindeki kesin referans çözücüyle karşılaştırıldı. En büyük harita ve ajan sayısında ortak konum ve varış bayrağı durumları için teorik üst sınır `11 × 10 × 9 × 2³ = 7.920`. Referans çözücüdeki 2 milyon durum sınırına ulaşılmadı. Referansın plan ve maliyetleri ile PP'nin tüm başarılı planları bağımsız `validate` denetiminden geçti.

- **57** geçerli PP planının **52** tanesi referans optimumla aynı SoC değerine sahipti. Diğer **5** planın SoC değeri daha yüksekti.
- **36, 39 ve 41** numaralı tohumlarda referans çözücü geçerli bir plan buldu ve PP `COZUM_BULUNAMADI` verdi. Bu sonuç, PP'nin mevcut sıra ve rezervasyonlarıyla plan bulamadığını gösterir.
- Tarama sırasında zaman aşımı, geçersiz plan veya referansla kanıtlanmış çözümsüz senaryo görülmedi. Süre sınırı kontrollü regresyonlarda ayrıca sınandı.

## Tekrar komutları ve sonuçlar

Doğrulama tabanı `98e0b84` ve G-016 yerel değişiklikleri. Ortam Windows 11, Intel Core i5-13500H, Python 3.13.7 ve pytest 9.2.0. Aşağıdaki komutları proje kökünde, pytest kurulu ortamda çalıştır. Windows'ta ortam etkin değilse `python` yerine `.\.venv\Scripts\python.exe` kullanılabilir.

```powershell
python -m pytest -q -s tests/test_pp_regressions.py
python -m pytest -q
python -m mapf scenarios/S-001.json --planner pp --frames
python -m mapf scenarios/S-003-cep.json --planner pp
python -m mapf scenarios/S-002-koridor.json --planner pp
python -m mapf scenarios/S-002-koridor.json --planner pp --time-limit 0
```

Yeni dosyada **8 test örneği**, tüm sette **523 test** geçti. İlk komut tarama sayılarını ve PP'nin plan bulamadığı tohumları yazdırır. S-001 terminal koşusu `COZULDU`, SoC 9 ve makespan 5 verdi. S-003-cep için iki ajan sırasının da `COZUM_BULUNAMADI` verdiği ve referans optimumun 11 olduğu mevcut testlerle doğrulandı. S-002-koridor, varsayılan sınırla `COZUM_BULUNAMADI`, sıfır sınırla `ZAMAN_ASIMI` verdi. `known_unsolvable` ayrı kaldı. Etiketi değiştirmenin sonucu etkilemediği mevcut PP testinde ve üst seviye sayacının `None` olduğu mevcut test ve taramada sınandı.

Bu tarama küçük örneklerin doğrulama kanıtıdır. S-003-cep araştırma ve regresyon örneği olarak kalır. 6 pilot ve 54 ana karşılaştırma koşusu [G-005 protokolünde](../hafta-06/g-005-deney-plani.md) planlıdır. Kalan teslim adımı issue bağlantılı PR ve ekip incelemesidir.
