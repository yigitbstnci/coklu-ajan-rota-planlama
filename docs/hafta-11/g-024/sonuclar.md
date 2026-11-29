<!-- scripts/g024/analiz.py tarafından ham JSON'dan üretildi; elle düzenlemeyin. -->

### Ajan sayısı × yöntem

Başarı = COZULDU / geçerli girdili koşu. Süre medyanı yalnızca başarılı koşulardan (s). SoC/makespan medyanı yalnızca çözülen koşulardan. `—`: uygulanamaz veya veri yok.

| Ajan | Yöntem | Koşu | Başarı | Oran | Zaman aşımı | Durumlar | Medyan planlama (s), n | Medyan SoC | Medyan makespan | Medyan A* genişletme | Medyan CBS üst düğüm |
| ---: | --- | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: |
| 2 | PP | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0004, n=3 | 49 | 39 | 90 | uygulanamaz |
| 2 | CBS | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0004, n=3 | 49 | 39 | 90 | 0 |
| 4 | PP | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0009, n=3 | 99 | 34 | 202 | uygulanamaz |
| 4 | CBS | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0008, n=3 | 99 | 34 | 202 | 0 |
| 8 | PP | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0031, n=3 | 236 | 45 | 750 | uygulanamaz |
| 8 | CBS | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0205, n=3 | 230 | 45 | 5671 | 8 |

### Koşular

| Koşu | Durum | Planlama (s) | SoC | Makespan | A* çağrı | A* genişletme | CBS üst düğüm | CBS üretilen |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `main-random-a02-s11-pp` | COZULDU | 0.0012 | 49 | 28 | 2 | 271 | uygulanamaz | uygulanamaz |
| `main-random-a02-s11-cbs` | COZULDU | 0.001 | 49 | 28 | 2 | 271 | 0 | 1 |
| `main-random-a02-s22-pp` | COZULDU | 0.0003 | 49 | 42 | 2 | 57 | uygulanamaz | uygulanamaz |
| `main-random-a02-s22-cbs` | COZULDU | 0.0003 | 49 | 42 | 2 | 57 | 0 | 1 |
| `main-random-a02-s33-pp` | COZULDU | 0.0004 | 69 | 39 | 2 | 90 | uygulanamaz | uygulanamaz |
| `main-random-a02-s33-cbs` | COZULDU | 0.0004 | 69 | 39 | 2 | 90 | 0 | 1 |
| `main-random-a04-s11-pp` | COZULDU | 0.0005 | 82 | 31 | 4 | 111 | uygulanamaz | uygulanamaz |
| `main-random-a04-s11-cbs` | COZULDU | 0.0005 | 82 | 31 | 4 | 111 | 0 | 1 |
| `main-random-a04-s22-pp` | COZULDU | 0.0019 | 99 | 34 | 4 | 507 | uygulanamaz | uygulanamaz |
| `main-random-a04-s22-cbs` | COZULDU | 0.0018 | 99 | 34 | 4 | 507 | 0 | 1 |
| `main-random-a04-s33-pp` | COZULDU | 0.0009 | 99 | 38 | 4 | 202 | uygulanamaz | uygulanamaz |
| `main-random-a04-s33-cbs` | COZULDU | 0.0008 | 99 | 38 | 4 | 202 | 0 | 1 |
| `main-random-a08-s11-pp` | COZULDU | 0.0104 | 236 | 39 | 8 | 2894 | uygulanamaz | uygulanamaz |
| `main-random-a08-s11-cbs` | COZULDU | 0.1085 | 230 | 42 | 24 | 33972 | 8 | 17 |
| `main-random-a08-s22-pp` | COZULDU | 0.0031 | 248 | 45 | 8 | 750 | uygulanamaz | uygulanamaz |
| `main-random-a08-s22-cbs` | COZULDU | 0.0205 | 248 | 45 | 34 | 5671 | 13 | 27 |
| `main-random-a08-s33-pp` | COZULDU | 0.0016 | 213 | 48 | 8 | 370 | uygulanamaz | uygulanamaz |
| `main-random-a08-s33-cbs` | COZULDU | 0.0016 | 213 | 48 | 8 | 370 | 0 | 1 |

### Ortak çözümlerde maliyet farkı (PP − CBS)

| Senaryo | SoC PP | SoC CBS | Fark | Makespan PP | Makespan CBS | Fark |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `random-a02-s11` | 49 | 49 | 0 | 28 | 28 | 0 |
| `random-a02-s22` | 49 | 49 | 0 | 42 | 42 | 0 |
| `random-a02-s33` | 69 | 69 | 0 | 39 | 39 | 0 |
| `random-a04-s11` | 82 | 82 | 0 | 31 | 31 | 0 |
| `random-a04-s22` | 99 | 99 | 0 | 34 | 34 | 0 |
| `random-a04-s33` | 99 | 99 | 0 | 38 | 38 | 0 |
| `random-a08-s11` | 236 | 230 | 6 | 39 | 42 | -3 |
| `random-a08-s22` | 248 | 248 | 0 | 45 | 45 | 0 |
| `random-a08-s33` | 213 | 213 | 0 | 48 | 48 | 0 |
