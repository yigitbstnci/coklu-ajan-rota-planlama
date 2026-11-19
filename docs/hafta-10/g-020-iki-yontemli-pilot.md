# G-020 — PP ve CBS ile altı pilot koşusu

[G-020 / #56](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/56) pilotu 20 Kasım 2026'da [G-021 doğrulama teslimindeki](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/62) temiz commit'te yürütüldü. G-021'de dört yeni regresyon ve 32 tamamlanan referans karşılaştırmasına ilişkin kanıt bulunuyor.

## Sürüm ve ortam

- Üretim commit'i `9fe729f5ce6263cc136525b94fbc0d03faa3d3fe`, dal `g-021-cbs-dogrulama`. Metadata `dirty: false` ve boş değişiklik listesi kaydetti. Koşu aralığı `2026-11-19T21:13:23Z`–`2026-11-19T21:13:53Z`.
- macOS 27.2.1 (26B131), arm64, Apple M3, 8 mantıksal çekirdek, 16 GiB RAM (17.179.869.184 bayt).
- CPython 3.13.0, pytest 9.2.0, iniconfig 2.3.1, packaging 26.3, pip 24.2, pluggy 1.7.0, Pygments 2.21.0. MAPF depo kaynaklarından çalıştı. Metadata'da `packages.mapf: null`, pyproject sürümü `0.1.0`.
- [G-005 protokolü](../hafta-06/g-005-deney-plani.md) uyarınca aynı makinede sırayla, Manhattan, PP için `id` ve koşu başına 30 saniye. Her senaryo ve yöntem çifti bir kez çalıştırıldı. Sürümlü üç senaryo elle hazırlanmıştı ve tohum alanları boş kaldı.

## Çalıştırma ve teslim kontrolü

Pytest kurulu sanal ortamla temiz üretim commit'inde aşağıdaki komutlar çalıştırıldı.

```sh
git rev-parse HEAD
python -m pytest -q
python scripts/run_experiments.py --dry-run --group pilot --methods pp cbs --time-limit 30
python scripts/run_experiments.py --group pilot --methods pp cbs --time-limit 30 --out deney-ciktilari/g020-pilot-01
python scripts/run_experiments.py --verify deney-ciktilari/g020-pilot-01
```

Her komutun çıkış kodu **0**. Test çıktısı **`696 passed in 5.06s`**. Dry-run altı benzersiz koşu listeledi. Her PP/CBS çiftinin tam SHA-256 değerleri eşleşti ve üretim commit'indeki senaryo dosyalarının baytlarıyla doğrulandı.

Orijinal dizindeki [metadata](kanit/g-020-pilot/metadata.json), [CSV](kanit/g-020-pilot/summary.csv) ve [altı ham JSON](kanit/g-020-pilot/runs/) bu teslim dizinine değiştirilmeden kopyalandı. `python scripts/run_experiments.py --verify docs/hafta-10/kanit/g-020-pilot` da çıkış kodu **0** verdi. İki dizinde de metadata 6 planlanmış ve 6 tamamlanmış koşu, CSV 6 veri satırı ve `runs/` 6 JSON içeriyor. Sekiz dosyanın baytları orijinalle aynı.

## Nihai koşular

| Senaryo | Yöntem | Sonuç | SoC | Makespan | `known_unsolvable` | Planlama süresi (sn) |
| --- | --- | --- | ---: | ---: | --- | ---: |
| [S-001](../../scenarios/S-001.json) | PP | `COZULDU` | 9 | 5 | false | 0,00006654 |
| S-001 | CBS | `COZULDU` | 9 | 5 | false | 0,00010329 |
| [S-001-K](../../scenarios/S-001-K.json) | PP | `COZULDU` | 8 | 5 | false | 0,00004667 |
| S-001-K | CBS | `COZULDU` | 8 | 5 | false | 0,00025683 |
| [S-002-koridor](../../scenarios/S-002-koridor.json) | PP | `COZUM_BULUNAMADI` | — | — | true | 0,00002183 |
| S-002-koridor | CBS | `ZAMAN_ASIMI` | — | — | true | 30,00000837 |

Ham JSON'daki dört başarılı plan `mapf.validate.validate` ile yeniden kontrol edildi ve tabloda verilen maliyetler doğrulandı. Koridor koşularında plan ve maliyet alanları boş, kanıtlı çözümsüzlük etiketi iki kayıtta da `true`. CBS'nin süre dolumunu gözlediği ölçüm ham dosyaya 30,00000837 saniye olarak yansıdı. Süre, `stats.runtime_s` ile eşleşiyor. Çalıştırıcı ve dış süreler ayrı alanlarda saklanıyor.

## Olay ve denetim devri

Nihai küme ilk denemede tamamlandı. Çalıştırıcı veya kayıt kusuru gözlenmedi. 19 Kasım'daki [prova kaydı](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/commit/5811cf65ad5f3da78e0cc540845eb7e422275b7a) ve yerel ham dosyaları korundu. [D-001](../deneyler.md#d-001--g-019-pp-kayıt-altyapısı-doğrulaması) önceki PP altyapı doğrulamasını belgeliyor. Pilotun bağımsız denetim teslimi [G-022 / #59](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/59) altında izleniyor.
