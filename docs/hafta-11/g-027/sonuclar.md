<!-- scripts/g027/capraz.py tarafından kabul edilmiş ham kayıtlardan üretildi; elle düzenlemeyin. -->

## Kaynak kümeler

| Görev | Deney kimliği | Teslim commit'i | Ölçüm (UTC) | Koşu | Kanıt dosyası |
| --- | --- | --- | --- | ---: | ---: |
| G-024 (PR #77) | `g-024-random` | `e464942` | 2026-11-28T12:36:14Z – 2026-11-28T12:36:15Z | 18 | 21 |
| G-025 (PR #78) | `g-025-warehouse` | `df9c658` | 2026-11-28T12:46:13Z – 2026-11-28T12:46:19Z | 18 | 21 |
| G-026 (PR #79) | `g-026-bottleneck` | `c4e8abb` | 2026-11-28T12:51:28Z – 2026-11-28T12:52:33Z | 18 | 21 |

## Harita × ajan × yöntem

Başarı = COZULDU / geçerli girdili koşu (ZAMAN_ASIMI ve diğer başarısızlıklar paydada). Süre: yalnızca başarılı koşuların planlama süresi medyanı (s), n = başarılı örnek; zaman aşımı dahil değil. SoC/makespan: yalnızca başarılı koşuların medyanı. A* genişletme ve CBS üst düğüm: planlayıcının çalıştığı bütün koşular (zaman aşımı dahil), n_sayaç ile. PP üst seviye sayacı uygulanamaz.

| Harita | Ajan | Yöntem | Durumlar | Başarı | Oran | ZA | Medyan planlama (s) [n] | Medyan SoC | Medyan makespan | A* genişletme medyan / ortalama [n_sayaç] | CBS üst düğüm medyan / en büyük |
| --- | ---: | --- | --- | ---: | ---: | ---: | --- | ---: | ---: | --- | --- |
| Rastgele | 2 | PP | COZULDU 3 | 3/3 | 1 | 0 | 0.0004 [3] | 49 | 39 | 90 / 139.3 [3] | uygulanamaz |
| Rastgele | 2 | CBS | COZULDU 3 | 3/3 | 1 | 0 | 0.0004 [3] | 49 | 39 | 90 / 139.3 [3] | 0 / 0 |
| Rastgele | 4 | PP | COZULDU 3 | 3/3 | 1 | 0 | 0.0009 [3] | 99 | 34 | 202 / 273.3 [3] | uygulanamaz |
| Rastgele | 4 | CBS | COZULDU 3 | 3/3 | 1 | 0 | 0.0008 [3] | 99 | 34 | 202 / 273.3 [3] | 0 / 0 |
| Rastgele | 8 | PP | COZULDU 3 | 3/3 | 1 | 0 | 0.0031 [3] | 236 | 45 | 750 / 1338 [3] | uygulanamaz |
| Rastgele | 8 | CBS | COZULDU 3 | 3/3 | 1 | 0 | 0.0205 [3] | 230 | 45 | 5671 / 13337.7 [3] | 8 / 13 |
| Depo | 2 | PP | COZULDU 3 | 3/3 | 1 | 0 | 0.0002 [3] | 40 | 25 | 40 / 45 [3] | uygulanamaz |
| Depo | 2 | CBS | COZULDU 3 | 3/3 | 1 | 0 | 0.0002 [3] | 40 | 25 | 40 / 45 [3] | 0 / 0 |
| Depo | 4 | PP | COZULDU 3 | 3/3 | 1 | 0 | 0.0006 [3] | 112 | 37 | 135 / 118 [3] | uygulanamaz |
| Depo | 4 | CBS | COZULDU 3 | 3/3 | 1 | 0 | 0.0007 [3] | 112 | 37 | 154 / 148.7 [3] | 0 / 1 |
| Depo | 8 | PP | COZULDU 3 | 3/3 | 1 | 0 | 0.0016 [3] | 161 | 41 | 368 / 425.3 [3] | uygulanamaz |
| Depo | 8 | CBS | COZULDU 3 | 3/3 | 1 | 0 | 0.0033 [3] | 160 | 41 | 810 / 630943.3 [3] | 4 / 2458 |
| Darboğaz | 2 | PP | COZULDU 3 | 3/3 | 1 | 0 | 0.0007 [3] | 63 | 34 | 151 / 253 [3] | uygulanamaz |
| Darboğaz | 2 | CBS | COZULDU 3 | 3/3 | 1 | 0 | 0.0016 [3] | 63 | 34 | 322 / 310.7 [3] | 0 / 1 |
| Darboğaz | 4 | PP | COZULDU 3 | 3/3 | 1 | 0 | 0.0074 [3] | 115 | 40 | 2059 / 2837 [3] | uygulanamaz |
| Darboğaz | 4 | CBS | COZULDU 3 | 3/3 | 1 | 0 | 0.0742 [3] | 113 | 36 | 23031 / 33226.7 [3] | 19 / 107 |
| Darboğaz | 8 | PP | COZULDU 3 | 3/3 | 1 | 0 | 0.027 [3] | 274 | 48 | 7510 / 8470.7 [3] | uygulanamaz |
| Darboğaz | 8 | CBS | COZULDU 1, ZAMAN_ASIMI 2 | 1/3 | 0.33 | 2 | 3.9681 [1] | 221 | 44 | 8623247 / 6192564 [3] | 2984 / 4460 |

## Eşleşmiş maliyet (PP − CBS)

Yalnızca iki yöntemin de doğrulanmış çözdüğü senaryolar. Pozitif = PP daha pahalı. Eşleşme yoksa karşılaştırılamadı.

| Harita | Ajan | Eşleşen / senaryo | SoC farkları | Ortalama SoC farkı | Ortalama makespan farkı | CBS ucuz / eşit / PP ucuz |
| --- | ---: | ---: | --- | ---: | ---: | --- |
| Rastgele | 2 | 3/3 | 0, 0, 0 | 0 | 0 | 0 / 3 / 0 |
| Rastgele | 4 | 3/3 | 0, 0, 0 | 0 | 0 | 0 / 3 / 0 |
| Rastgele | 8 | 3/3 | 6, 0, 0 | 2 | -1 | 1 / 2 / 0 |
| Depo | 2 | 3/3 | 0, 0, 0 | 0 | 0 | 0 / 3 / 0 |
| Depo | 4 | 3/3 | 0, 0, 0 | 0 | 0 | 0 / 3 / 0 |
| Depo | 8 | 3/3 | 1, 2, 0 | 1 | 0 | 2 / 1 / 0 |
| Darboğaz | 2 | 3/3 | 0, 0, 0 | 0 | 0 | 0 / 3 / 0 |
| Darboğaz | 4 | 3/3 | 2, 0, 3 | 1.67 | 1.67 | 2 / 1 / 0 |
| Darboğaz | 8 | 1/3 | 11 | 11 | 4 | 1 / 0 / 0 |

Eşleşmeyen senaryolar: `bottleneck-a08-s11`, `bottleneck-a08-s22`.

## Başarısızlık sınıflaması

| Koşu | Görev | Durum | Sınıf | Planlama (s) | CBS üst düğüm | A* genişletme | Diğer yöntem | Çözülebilirlik kanıtı |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
| `main-bottleneck-a08-s11-cbs` | G-026 | ZAMAN_ASIMI | Süre sınırı: planlayıcı 30 s içinde sonuç döndürmedi; kod/altyapı kusuru gösteren bulgu yok | 30.00003 | 4460 | 8623247 | COZULDU | evet: diğer yöntem doğrulanmış SoC 274 |
| `main-bottleneck-a08-s22-cbs` | G-026 | ZAMAN_ASIMI | Süre sınırı: planlayıcı 30 s içinde sonuç döndürmedi; kod/altyapı kusuru gösteren bulgu yok | 30.0001 | 2984 | 8820688 | COZULDU | evet: diğer yöntem doğrulanmış SoC 288 |
