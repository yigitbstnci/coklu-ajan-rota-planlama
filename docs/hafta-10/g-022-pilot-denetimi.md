# G-022 · Pilot sonuçlarının bağımsız denetimi

G-020'nin nihai pilotunda **6/6 koşu kayıt denetimini geçti**. Dört başarılı koşunun ham rotası yeniden doğrulandı. İki koridor koşusunda plan ve maliyet boş, kanıtlı çözümsüzlük etiketi koşu durumundan ayrı. Altı koşunun teknik kabulü için açık bulgu kalmadı. [G-022 görevi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/59), [G-020 veri devri](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/59#issuecomment-7022438816).

## Kanıt ve girdi eşleşmesi

Sekiz yerel kanıt dosyası, teslim commit'i `e6049c3f16278d20e66eb27435e69f9d874bf3c6` içindeki dosyalarla bayt bayt eşleşti. Üç pilot senaryosu metadata'da kayıtlı temiz üretim commit'i `9fe729f5ce6263cc136525b94fbc0d03faa3d3fe` içinden okundu. Her çiftte PP ve CBS'nin senaryo yolu ve özeti aynıydı. [Sabitlenmiş teslim](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/tree/e6049c3f16278d20e66eb27435e69f9d874bf3c6/docs/hafta-10/kanit/g-020-pilot), [üretim commit'i](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/commit/9fe729f5ce6263cc136525b94fbc0d03faa3d3fe).

| Üretim commit'indeki dosya | İki yöntemle eşleşen SHA-256 |
| --- | --- |
| `scenarios/S-001.json` | `913fe5b4bed001bfcba9fce6f41f0758dcad9f4ff5540a3184b6cfaf0e8723ca` |
| `scenarios/S-001-K.json` | `c4a6fe2d0a9c7c61184181489d66f255af1ff6f67acb881dee88654b86c4edaf` |
| `scenarios/S-002-koridor.json` | `d27dbcca92e4594ed630edd3dd4be31bd931b76b4e8d4e0b01de5b0c2fcf6b31` |

Metadata'da tamamlandı olarak işaretlenen altı benzersiz koşu, planlanan koşular ve CSV sırasıyla eşleşti. Altı ham JSON aynı deney kimliğine ve aynı üretim ortamı kaydına bağlandı. Ortam Apple M3, macOS 27.2.1 arm64, 16 GiB RAM ve CPython 3.13.0 olarak kayıtlı. Tek makinede sıralı yürütme, ortak Manhattan sezgiseli, PP kimlik önceliği ve koşu başına 30 s sınırı protokolle eşleşti. [Metadata](kanit/g-020-pilot/metadata.json), [G-005 protokolü](../hafta-06/g-005-deney-plani.md).

## Koşu bazında kabul

Üç süre sütunu sırasıyla planlama, runner ve dış duvar saati süreleridir. Sayaçlar A* çağrısı / A* genişletilen / A* üretilen ve CBS dallandırılan / üretilen düğüm sırasındadır. `—` boş değeri gösterir. S-002-koridor için iki durum da ham planlayıcı durumuyla eşleşti ve `known_unsolvable=true` senaryodan doğrulandı.

| Ham koşu | Durum · etiket | Kalıcı varışlar A/B · SoC/makespan | Süreler (s) | A* · CBS sayaçları | Denetim |
| --- | --- | --- | --- | --- | --- |
| [S-001 PP](kanit/g-020-pilot/runs/pilot-S-001-pp.json) | `COZULDU` · false | 4/5 · 9/5 | 0,000066541 / 0,000331250 / 0,000401292 | 2/9/34 · — | Kabul, rota ve maliyet |
| [S-001 CBS](kanit/g-020-pilot/runs/pilot-S-001-cbs.json) | `COZULDU` · false | 5/4 · 9/5 | 0,000103292 / 0,000177958 / 0,000229250 | 4/18/68 · 1/3 | Kabul, rota ve maliyet |
| [S-001-K PP](kanit/g-020-pilot/runs/pilot-S-001-K-pp.json) | `COZULDU` · false | 3/5 · 8/5 | 0,000046667 / 0,000113833 / 0,000166000 | 2/9/31 · — | Kabul, rota ve maliyet |
| [S-001-K CBS](kanit/g-020-pilot/runs/pilot-S-001-K-cbs.json) | `COZULDU` · false | 3/5 · 8/5 | 0,000256833 / 0,000324875 / 0,000371042 | 14/71/245 · 6/13 | Kabul, rota ve maliyet |
| [S-002-koridor PP](kanit/g-020-pilot/runs/pilot-S-002-koridor-pp.json) | `COZUM_BULUNAMADI` · true | — · — | 0,000021833 / 0,000036834 / 0,000080250 | 2/4/8 · — | Kabul, durum/etiket, boş plan ve maliyet |
| [S-002-koridor CBS](kanit/g-020-pilot/runs/pilot-S-002-koridor-cbs.json) | `ZAMAN_ASIMI` · true | — · — | 30,000008375 / 30,464357000 / 30,464393750 | 740600/12903957/15753771 · 370299/644022 | Kabul, durum/etiket, süre ve boş plan/maliyet |

### S-001 el hesabı

- **PP.** A, `(0,2)`'den sağa dört adımda `(4,2)`'deki hedefine `t=4`'te ulaşır. B, `(2,1)` hücresinde `t=1` ve `t=2` anlarında bulunur, merkez `(2,2)`'ye `t=3`'te girer ve `(2,4)`'teki hedefine `t=5`'te ulaşır. A'nın hedefine vardıktan sonraki işgali maliyet eklemez. **SoC = 4 + 5 = 9, makespan = max(4, 5) = 5.**
- **CBS.** B, `(2,0)`'dan dört adımda `(2,4)`'teki hedefine `t=4`'te ulaşır ve merkezden `t=2`'de geçer. A, `(1,2)` hücresinde `t=1` ve `t=2` anlarında bulunur, merkeze `t=3`'te girer ve `(4,2)`'deki hedefine `t=5`'te ulaşır. B'nin hedefine vardıktan sonraki işgali maliyet eklemez. **SoC = 5 + 4 = 9, makespan = max(5, 4) = 5.**

### Süre ve sayaç sözleşmeleri

Tüm planlama süreleri ham `stats.runtime_s` değerleriyle, runner süreleri `result.wall_time_s` ile bire bir eşleşti. Üç süre alanı her koşuda artan ölçüm kapsamına uygun sırada. S-002-koridor CBS'de planlama süresi 30,00000837497646 s. 30 s sınırından farkı yaklaşık 8,4 µs. Betik, süre denetiminin örneklenmesi için 10 ms denetim toleransı uygular. Runner 30,464357000018936 s ve dış süre 30,46439375000773 s. Planlama ile runner arasındaki yaklaşık 0,46435 saniye ek süre runner ölçümüne dahil. Ham kayıt bu farkın bileşenlerini ayrı ölçmüyor.

PP'nin üst seviye alanları boş. CBS'de `high_level_nodes` çatışma çözümü için dallandırılan düğümleri, `high_level_generated` kök dahil üretilen kısıt ağacı düğümlerini sayar. A* genişletmeleri çağrılar boyunca toplanır. G-021'in dört ajanlı kök çözümü ve kontrollü çatışma taraması zaman aşımı testleri, kök üretildiğinde sayaçların 0/1 olmasını sınar. S-001'in G-017 yapılandırılmış testi kökün dallandırılmasını ve 1/3 sayaçlarını doğrular. Pilot denetimi alanları, basit sayaç ilişkilerini ve dosya eşitliğini kontrol eder. İç işlemlerin sayımı için davranış kanıtı bu testlerde bulunur. [K-009](../kararlar.md#k-009--koşu-durumu-ve-genişletme-sayaçları), [G-021 sayaç kanıtı](g-021-cbs-dogrulama.md#davranış-kapsamı), [CBS testleri](../../tests/test_cbs.py).

## Tekrar komutları ve gerçek çıktı

Depo kökünde Python 3.13.0 ile çalıştırıldı. İlk komut metadata, CSV ve ham JSON arasındaki kayıt bağlantılarını denetler. İkinci komut üretim senaryolarını ve teslim dosyalarını belirtilen Git nesnelerine bağlar, ham rotaları bağımsız `validate` ile sınar ve kalıcı varışlardan maliyeti hesaplar. Her iki komut da planlayıcı çağırmadan çalışır.

```sh
python scripts/run_experiments.py --verify docs/hafta-10/kanit/g-020-pilot
python scripts/audit_pilot.py docs/hafta-10/kanit/g-020-pilot \
  --production-commit 9fe729f5ce6263cc136525b94fbc0d03faa3d3fe \
  --delivery-commit e6049c3f16278d20e66eb27435e69f9d874bf3c6
```

```text
docs/hafta-10/kanit/g-020-pilot: metadata, summary.csv ve ham JSON tutarlı
Üretim commit'i: 9fe729f5ce6263cc136525b94fbc0d03faa3d3fe
pilot-S-001-pp: COZULDU, known_unsolvable=false, SoC/makespan=9/5, kalıcı varışlar {0: 4, 1: 5}
pilot-S-001-cbs: COZULDU, known_unsolvable=false, SoC/makespan=9/5, kalıcı varışlar {0: 5, 1: 4}
pilot-S-001-K-pp: COZULDU, known_unsolvable=false, SoC/makespan=8/5, kalıcı varışlar {0: 3, 1: 5}
pilot-S-001-K-cbs: COZULDU, known_unsolvable=false, SoC/makespan=8/5, kalıcı varışlar {0: 3, 1: 5}
pilot-S-002-koridor-pp: COZUM_BULUNAMADI, known_unsolvable=true, plan ve maliyet boş
pilot-S-002-koridor-cbs: ZAMAN_ASIMI, known_unsolvable=true, plan ve maliyet boş
Teslim commit'i: e6049c3f16278d20e66eb27435e69f9d874bf3c6 (8/8 dosya eşleşti)
SHA-256 686bbe80cd699cd4eed3f5913fddea0738194bdf3dfdfd81e9dd3b271edd0f0d  metadata.json
SHA-256 692aeda33dc4e15fee911e3bf89669ec429be946a51ff46f9abc9398fc7ede5c  summary.csv
SHA-256 217f2b03fd62e75c00ff4f5bff38dcbc47a5cd6d1445c93d454241adbb1d353f  runs/pilot-S-001-K-cbs.json
SHA-256 5e09dfb197da72541d467e5b74a780b3383f1d79c93ae89a6121acb37ed9c149  runs/pilot-S-001-K-pp.json
SHA-256 44125fb61c707626220a27e45cf149b5b9cc192030b4c889e11a2d3497df68d3  runs/pilot-S-001-cbs.json
SHA-256 04e4c21b3c22bda5aa06f0167681d858d27cba0f92f595f100d32d6a446b21e1  runs/pilot-S-001-pp.json
SHA-256 b57e9b8f873a2ac8a394c08a95803f9c6d5d8f9c3c2b13bcbb73bf87e43f3653  runs/pilot-S-002-koridor-cbs.json
SHA-256 a391bc71898463df511a9cb902bc5acf88893ef0ca56cf919d986aa4210d463c  runs/pilot-S-002-koridor-pp.json
Denetim başarılı: 6/6 koşu ve 4/4 ham rota doğrulandı.
```

`python -m pytest -q tests/test_pilot_audit.py` ile 23 test geçti. Geçici kanıt kopyaları eksik dosya, bozuk CSV ve hatalı ham JSON bağlantısı, üretim revizyonu veya senaryosu eksikliği ve teslim baytı değişikliği ile sınandı. Birbirini doğrulayan dosyalara birlikte yazılmış yanlış senaryo özeti, yanlış maliyet, bozuk süre ve sayaç verisi de reddedildi. Gömülü doğrulama kaydı sağlam bırakılmış geçersiz bir rota bağımsız doğrulamadan geçemedi. [Denetim testleri](../../tests/test_pilot_audit.py).

Yeni bir altı koşuluk teslim gelirse betik yeni dizin ve yeni commit kimlikleriyle çalıştırılabilir. Teslim commit'i arşivlenmeden önce betik isteğe bağlı iki commit bayrağı olmadan da metadata'daki üretim nesnesine dayalı denetim yapar. Üretim nesnesi veya senaryo baytları yerel Git veritabanında bulunamazsa denetim başarısız olur. Yeni bir küme önceki teslimi geçersiz kılarsa bulgu ve yerine geçen kanıt bu kayda eklenir.
