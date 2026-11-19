# G-020 — PP ve CBS pilot hazırlığı

[G-020 / #56](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/56) için ortam ve çıktı akışı 19 Kasım 2026'da Codex tarafından sınandı. Nihai pilot, [G-021 / #58](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/58) kabulünü bekliyor. Bu kayıttaki altı koşu provaya ait.

## Sürüm ve ortam

- `git rev-parse HEAD` sonucu `4dcf5b9fd7b2d2ed869f31f17716432ad5d95afe`. Metadata'da `dirty: false` ve boş değişiklik listesi kaydedildi.
- macOS 27.2.1 (26B131), arm64, Apple M3, 8 mantıksal çekirdek, 16 GiB RAM (17179869184 bayt).
- CPython 3.13.0 ve pytest 9.2.0. Sanal ortamdaki diğer paketler `iniconfig 2.3.1`, `packaging 26.3`, `pip 24.2`, `pluggy 1.7.0` ve `Pygments 2.21.0`. MAPF depo kaynaklarından çalıştı. Metadata, paket sürümünü `null` ve pyproject sürümünü `0.1.0` olarak kaydetti.
- [G-005 protokolü](../hafta-06/g-005-deney-plani.md) uyarınca aynı makinede sırayla, Manhattan, PP için `id` ve koşu başına 30 saniye. Sürümdeki üç elle hazırlanmış senaryo dosyası kullanıldı. Tohum alanları boş, her yöntem/senaryo çifti bir kez çalıştırıldı.

## Prova komutları

Depo kökünde, yukarıdaki sanal ortam etkinleştirildikten sonra.

```sh
git rev-parse HEAD
python -m pytest -q
python scripts/run_experiments.py --dry-run --group pilot --methods pp cbs --time-limit 30
python scripts/run_experiments.py --group pilot --methods pp cbs --time-limit 30 --out deney-ciktilari/g020-prova-01
python scripts/run_experiments.py --verify deney-ciktilari/g020-prova-01
cp -R deney-ciktilari/g020-prova-01 deney-ciktilari/g020-prova-01-kopya
python scripts/run_experiments.py --verify deney-ciktilari/g020-prova-01-kopya
diff -r deney-ciktilari/g020-prova-01 deney-ciktilari/g020-prova-01-kopya
```

Tüm komutlar çıkış kodu 0 verdi. Test çıktısı `660 passed in 2.50s`. Dry-run altı benzersiz koşu gösterdi. Yöntem çiftlerindeki hash'ler hem kendi aralarında hem sürümdeki dosya baytlarıyla eşleşti. Senaryoların harita ve ajan koordinatları aşağıdaki sürümlü dosyalarda, tam hash'leri metadata, ham JSON ve CSV'de kayıtlı.

## Prova çıktıları

| Senaryo | Yöntem | Durum | SoC | Makespan | `known_unsolvable` |
| --- | --- | --- | ---: | ---: | --- |
| [S-001](../../scenarios/S-001.json) | PP | `COZULDU` | 9 | 5 | false |
| S-001 | CBS | `COZULDU` | 9 | 5 | false |
| [S-001-K](../../scenarios/S-001-K.json) | PP | `COZULDU` | 8 | 5 | false |
| S-001-K | CBS | `COZULDU` | 8 | 5 | false |
| [S-002-koridor](../../scenarios/S-002-koridor.json) | PP | `COZUM_BULUNAMADI` | — | — | true |
| S-002-koridor | CBS | `ZAMAN_ASIMI` | — | — | true |

- `metadata.json` içinde 6 planlanan ve 6 tamamlanan koşu, `summary.csv` içinde 6 veri satırı ve `runs/` altında 6 JSON var. Orijinal ile kopyada sekiz dosyanın her biri bayt düzeyinde aynı ve iki dizin de `--verify` kontrolünden geçti.
- Ham JSON'daki dört rota `mapf.validate.validate` ile tekrar sınandı. Dördü de geçerli ve maliyetler tabloda yer alan değerlerle eşleşiyor. Koridor koşularında plan ve maliyet alanları boş, senaryo etiketi her ikisinde de korunuyor.
- Koridorda CBS planlama süresi 30,000015 saniye ölçüldü. Zaman aşımı ayrı koşu sonucu olarak kaydedildi. Prova ilk denemede tamamlandı ve aynı verinin kopyası doğrulandı.
- Orijinal kayıt `deney-ciktilari/g020-prova-01/`, kopya `deney-ciktilari/g020-prova-01-kopya/`, komut çıktıları `deney-ciktilari/g020-hazirlik-kaydi/` altında yerel çalışma alanında saklanıyor.

## Nihai teslim

G-021'in kabulünü içeren temiz commit'te test paketi ve altı pilot koşusu yeni bir çıktı dizininde tekrar yürütülecek. İki `--verify` kontrolünden ve bayt karşılaştırmasından sonra nihai metadata, CSV ve ham JSON'lar `docs/hafta-10/kanit/g-020-pilot/` altında teslim edilecek. PR'da `Closes #56` kullanılacak ve kabul edilmiş üretim commit'i ile kanıt yolu [G-022 / #59](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/59) için paylaşılacak.
