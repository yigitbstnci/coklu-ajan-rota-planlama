# G-018 — Tekrar üretilebilir deney haritaları ve senaryo kümesi

İş: [#46](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/46). Taban: `main` `d9c86d5`. Bu teslim algoritma veya deney sonucu üretmez.

## Ne değişti

| Yol | İçerik |
| --- | --- |
| `mapf/generation/` (yeni) | Üretici `1.0.0`: üç harita düzeni, ajan yerleşimi, küme ve manifest üretimi, diskteki kümenin yeniden üretimle denetimi. |
| `scripts/generate_scenarios.py` (yeni) | Kümeyi `scenarios/generated/` altına yazar; `--check` yazmadan bayt bayt karşılaştırır. |
| `scenarios/generated/` (yeni) | 27 senaryo JSON'u ve `manifest.json`. |
| `tests/test_generation.py` (yeni) | 92 test. |
| `.gitattributes` (yeni) | `scenarios/generated/** -text`: Git satır sonlarını değiştirmez, kayıtlı SHA-256 her işletim sisteminde tutar. |

Mevcut dört pilot/araştırma dosyası ve ortak kod (`Grid`, `Scenario`, `save_scenario`, `check_scenario`) değiştirilmedi. `tests/test_senaryolar.py` yalnızca `scenarios/*.json` dosyalarını taradığı için alt dizindeki küme o testlere girmez.

## Üretim kuralları

Matris: `random`, `warehouse`, `bottleneck` × 2/4/8 ajan × 11/22/33 tohum = 27 dosya. Hepsi 32×32. Kimlik ve dosya adı `<tür>-a<ajan:02>-s<tohum>`, örn. `warehouse-a08-s33`. Pilotlardaki `S-...` kimlikleriyle çakışmaz.

- **Rastgelelik.** Her senaryo yalnızca `random.Random(tohum)` yerel üretecini kullanır. Global `random` durumu okunmaz ve değiştirilmez. Önce harita, sonra ajanlar üretilir. Bu nedenle aynı tohumdaki rastgele harita 2, 4 ve 8 ajan için aynıdır.
- **Rastgele harita (`random`).** Hedef oran %20. Engel sayısı `floor(0,20 × 1024 + 0,5) = floor(205,3) = 205`, yani yarım değer yukarı yuvarlanır. Gerçek yoğunluk `205 / 1024 = 0,2001953125`. 205 hücre tüm hücreler arasından tekrarsız seçilir. Serbest hücreler 4-komşulukla tek bileşen değilse **aynı rastgele akışla** yeniden denenir. Tohum değiştirilmez. Senaryo performansa göre seçilmez. Sınır 100 denemedir; aşılırsa `GenerationError` fırlar. Kayıtlı deneme sayıları: tohum 11 için 6, 22 için 5, 33 için 13 (`generator.map_attempts`). Bağlılık şartı V3'ü bütün çiftler için sağlar. Bu, %20 engelli düzgün dağılımın bağlı haritalarla koşullanmış hâlidir.
- **Depo (`warehouse`).** Raflar 2 sütun × 6 satır, raflar arası ve çevre koridoru 1 hücre. Yatayda `1 + 3·10 = 31` hücre dolar, 1 sütun artar. Dikeyde `1 + 7·4 = 29` hücre dolar, 3 satır artar. Artan pay iki kenara bölünür; küçük yarı sol/üst, büyük yarı sağ/alt kenara gider. Böylece sol 1, sağ 2, üst 2, alt 3 hücre koridor olur. Raflar arası koridor her yerde tam 1 hücredir. 40 raf × 12 = 480 engel, gerçek yoğunluk `0,46875`. Bu yoğunluk düzenin doğal sonucudur; G-005'e göre sonuçlar düzenin bütünü için yorumlanır.
- **Darboğaz (`bottleneck`).** Dikey duvar `x = 16`, tek hücre kapı `(16, 16)`. Sol oda 16, sağ oda 15 sütundur; 32 çift sayı olduğundan simetrik olamaz. Duvar dışında engel yoktur. Bekleme cebi sayısı 0'dır ve testte doğrulanır. 31 engel, gerçek yoğunluk `0,0302734375`.
- **Ajan yerleşimi.**
  - `random` ve `warehouse`: 2n ayrık serbest hücre örneklenir. İlk n hücre başlangıç, son n hücre hedef olur.
  - `bottleneck`: Çift kimlikli ajanlar sol odadan sağa, tek kimlikliler sağdan sola gider. Her odada oradan çıkanların başlangıçları ve oraya gelenlerin hedefleri tekrarsız örneklenir.
  - Ortak sonuç: Başlangıçlar kendi aralarında, hedefler kendi aralarında farklıdır. Hiçbir başlangıç bir hedefle çakışmaz. Tüm hücreler serbesttir ve kapı hücresi kullanılmaz.
  - Her senaryo yazılmadan önce `check_scenario` ile denetlenir; hata varsa üretim `GenerationError` ile durur.
  - **Bu kurallar V1–V3'ü sağlar, çok ajanlı çözülebilirliği garanti etmez.**
- **Dosya biçimi.** `Scenario.to_dict()` çıktısı UTF-8, `indent=2` ve yalnızca `\n` satır sonuyla yazılır. Dosyada saat bilgisi yoktur. `generator` alanında `name`, `version`, `map_type`, `agent_count`, `seed`, `parameters`, `obstacle_cells`, `actual_obstacle_ratio` ve `map_attempts` bulunur. `parameters` alanı yuvarlama, kenar payı ve yerleşim kurallarını da metin olarak saklar.

## Manifest (G-019 sözleşmesi)

`scenarios/generated/manifest.json` içinde `schema_version: 1` ve `scenarios` listesi bulunur. Liste harita türü, ajan sayısı ve tohum sırasıyla 27 satırdır. Her satırda issue'daki alanlar yer alır:

- `scenario_id`
- `path`: Depo köküne göre POSIX yolu.
- `sha256`: Kaydedilen dosyanın baytları üzerinden.
- `map_type`
- `agent_count`
- `seed`
- `generator_version`
- `parameters`
- `actual_obstacle_ratio`

Ek alan yok, sözleşme değiştirilmedi.

## Örnek haritalar

Büyük harf başlangıç, küçük harf aynı ajanın hedefi (`A` → `a`).

`warehouse-a04-s11`, raflar ve 1 hücre koridorlar:

```text
................................
................................
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
................................
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##b##..
.##.##a##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
................................
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
................................
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
.##.##.##.##.##.##.##.##.##.##..
..............CA............B...
.......d........................
........D...c...................
```

`bottleneck-a04-s22`, tek kapı `(16, 16)` ve cepsiz duvar. Ajanlar: 0 `(15,8)→(18,4)`, 1 `(21,6)→(8,1)`, 2 `(8,15)→(20,25)`, 3 `(31,23)→(9,28)`.

```text
................#...............
........b.......#...............
................#...............
................#...............
................#.a.............
................#...............
................#....B..........
................#...............
...............A#...............
................#...............
................#...............
................#...............
................#...............
................#...............
................#...............
........C.......#...............
................................
................#...............
................#...............
................#...............
................#...............
................#...............
................#...............
................#..............D
................#...............
................#...c...........
................#...............
................#...............
.........d......#...............
................#...............
................#...............
................#...............
```

Çizimler ilgili JSON dosyalarından `Grid.render` ile üretildi.

## Doğrulama

Ortam: Windows 11 (10.0.26300), Intel Family 6 Model 154, Python 3.14.6, pytest 9.1.1.

```bash
python scripts/generate_scenarios.py          # 27 senaryo ve manifest yazıldı
python scripts/generate_scenarios.py --check  # yeniden üretimle bayt bayt aynı
python -m pytest -q tests/test_generation.py  # 92 passed
python -m pytest -q                           # 632 passed (main'de 540)
```

`tests/test_generation.py` şunları otomatik denetler:

- **Küme ve manifest:** 27 birleşim eksiksiz ve tekrarsız. Dizindeki dosyalar manifestle aynı; pilotlar ayrı. Manifest alanları sözleşmeye uyuyor. Her dosyanın SHA-256'sı, boyutu (32×32), ajan sayısı ve `check_scenario` sonucu doğru; CRLF yok.
- **Tekrar üretilebilirlik:** Diskteki küme yeniden üretimle bayt bayt aynı. İki ayrı üretim aynı içerik ve hash'i verdi. Global `random` tohumu değişince çıktı değişmedi. Dosyalarda saat alanı yok.
- **Geometri:** Rastgele haritada tam 205 engel var ve serbest alan bağlı. Depo raf kümesi, raf adımları ve çevre koridoru doğru. Darboğaz duvarında tek kapı var; kapı kapatılınca odalar ayrılıyor; duvar dışında engel yok.
- **Yerleşim:** Her birleşimde başlangıç/hedef ayrıklığı ve serbestliği sağlanıyor. Darboğaz hedefleri karşı odada.
- **Hata durumları:** Geçersiz parametreler `GenerationParameterError` veriyor. %45 engel ve 3 denemelik sınırda açık `GenerationError` alınıyor. `random` s11 tek deneme sınırında hata veriyor, başka tohuma kaçmıyor. Sığmayan ajan sayısı da hata veriyor.

Ek kontrol, deney sonucu değildir: `python -m mapf scenarios/generated/<id>.json --planner pp` ile `random-a04-s22`, `warehouse-a08-s33` ve `bottleneck-a02-s11` okundu. Bağımsız doğrulamadan `COZULDU` olarak geçti. Bu yalnızca dosyaların mevcut çalıştırıcıyla kullanılabildiğini gösterir.

## Sınırlar ve kalan iş

- Aynı baytlar, aynı üretici sürümü ve CPython'un `random.Random` (Mersenne Twister, `sample`) davranışıyla elde edilir. Bu çıktı Python 3.14.6'da üretildi. Başka Python sürümünde `--check` çalıştırılması önerilir; fark çıkarsa sessizce yeniden üretilmez, bildirilir.
- Çözülebilirlik garanti edilmez. Hiçbir senaryo performansa göre elenmedi. `known_unsolvable` alanı yazılmadı, çünkü kanıt yok.
- Ortak README/tasarım/görev/günlük kayıtları entegrasyonda güncellenecek. G-019 gerçek manifestle son kontrolü bu dosyalar üzerinden yapabilir.
