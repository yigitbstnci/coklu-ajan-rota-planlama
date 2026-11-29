<!-- scripts/g026/analiz.py tarafından ham JSON'dan üretildi; elle düzenlemeyin. -->

### Ajan sayısı × yöntem

Başarı = COZULDU / geçerli girdili koşu. Süre medyanı yalnızca başarılı koşulardan (s). SoC/makespan medyanı yalnızca çözülen koşulardan. `—`: uygulanamaz veya veri yok.

| Ajan | Yöntem | Koşu | Başarı | Oran | Zaman aşımı | Durumlar | Medyan planlama (s), n | Medyan SoC | Medyan makespan | Medyan A* genişletme | Medyan CBS üst düğüm |
| ---: | --- | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: |
| 2 | PP | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0007, n=3 | 63 | 34 | 151 | uygulanamaz |
| 2 | CBS | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0016, n=3 | 63 | 34 | 322 | 0 |
| 4 | PP | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0074, n=3 | 115 | 40 | 2059 | uygulanamaz |
| 4 | CBS | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0742, n=3 | 113 | 36 | 23031 | 19 |
| 8 | PP | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.027, n=3 | 274 | 48 | 7510 | uygulanamaz |
| 8 | CBS | 3 | 1/3 | 0.33 | 2 | COZULDU 1, ZAMAN_ASIMI 2 | 3.9681, n=1 | 221 | 44 | 8623247 | 2984 |

### Koşular

| Koşu | Durum | Planlama (s) | SoC | Makespan | A* çağrı | A* genişletme | CBS üst düğüm | CBS üretilen |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `main-bottleneck-a02-s11-pp` | COZULDU | 0.0007 | 45 | 25 | 2 | 149 | uygulanamaz | uygulanamaz |
| `main-bottleneck-a02-s11-cbs` | COZULDU | 0.0016 | 45 | 25 | 4 | 322 | 1 | 3 |
| `main-bottleneck-a02-s22-pp` | COZULDU | 0.002 | 65 | 38 | 2 | 459 | uygulanamaz | uygulanamaz |
| `main-bottleneck-a02-s22-cbs` | COZULDU | 0.0018 | 65 | 38 | 2 | 459 | 0 | 1 |
| `main-bottleneck-a02-s33-pp` | COZULDU | 0.0007 | 63 | 34 | 2 | 151 | uygulanamaz | uygulanamaz |
| `main-bottleneck-a02-s33-cbs` | COZULDU | 0.0007 | 63 | 34 | 2 | 151 | 0 | 1 |
| `main-bottleneck-a04-s11-pp` | COZULDU | 0.0036 | 115 | 40 | 4 | 884 | uygulanamaz | uygulanamaz |
| `main-bottleneck-a04-s11-cbs` | COZULDU | 0.2062 | 113 | 36 | 218 | 56916 | 107 | 215 |
| `main-bottleneck-a04-s22-pp` | COZULDU | 0.0217 | 125 | 41 | 4 | 5568 | uygulanamaz | uygulanamaz |
| `main-bottleneck-a04-s22-cbs` | COZULDU | 0.0742 | 125 | 41 | 18 | 23031 | 7 | 15 |
| `main-bottleneck-a04-s33-pp` | COZULDU | 0.0074 | 98 | 37 | 4 | 2059 | uygulanamaz | uygulanamaz |
| `main-bottleneck-a04-s33-cbs` | COZULDU | 0.0685 | 95 | 36 | 42 | 19733 | 19 | 39 |
| `main-bottleneck-a08-s11-pp` | COZULDU | 0.0407 | 274 | 47 | 8 | 11546 | uygulanamaz | uygulanamaz |
| `main-bottleneck-a08-s11-cbs` | ZAMAN_ASIMI | 30 | — | — | 8928 | 8623247 | 4460 | 8920 |
| `main-bottleneck-a08-s22-pp` | COZULDU | 0.027 | 288 | 54 | 8 | 7510 | uygulanamaz | uygulanamaz |
| `main-bottleneck-a08-s22-cbs` | ZAMAN_ASIMI | 30.0001 | — | — | 5976 | 8820688 | 2984 | 5968 |
| `main-bottleneck-a08-s33-pp` | COZULDU | 0.0231 | 232 | 48 | 8 | 6356 | uygulanamaz | uygulanamaz |
| `main-bottleneck-a08-s33-cbs` | COZULDU | 3.9681 | 221 | 44 | 1584 | 1133757 | 788 | 1577 |

### Ortak çözümlerde maliyet farkı (PP − CBS)

| Senaryo | SoC PP | SoC CBS | Fark | Makespan PP | Makespan CBS | Fark |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `bottleneck-a02-s11` | 45 | 45 | 0 | 25 | 25 | 0 |
| `bottleneck-a02-s22` | 65 | 65 | 0 | 38 | 38 | 0 |
| `bottleneck-a02-s33` | 63 | 63 | 0 | 34 | 34 | 0 |
| `bottleneck-a04-s11` | 115 | 113 | 2 | 40 | 36 | 4 |
| `bottleneck-a04-s22` | 125 | 125 | 0 | 41 | 41 | 0 |
| `bottleneck-a04-s33` | 98 | 95 | 3 | 37 | 36 | 1 |
| `bottleneck-a08-s33` | 232 | 221 | 11 | 48 | 44 | 4 |
