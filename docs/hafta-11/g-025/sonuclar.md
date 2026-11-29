<!-- scripts/g025/analiz.py tarafından ham JSON'dan üretildi; elle düzenlemeyin. -->

### Ajan sayısı × yöntem

Başarı = COZULDU / geçerli girdili koşu. Süre medyanı yalnızca başarılı koşulardan (s). SoC/makespan medyanı yalnızca çözülen koşulardan. `—`: uygulanamaz veya veri yok.

| Ajan | Yöntem | Koşu | Başarı | Oran | Zaman aşımı | Durumlar | Medyan planlama (s), n | Medyan SoC | Medyan makespan | Medyan A* genişletme | Medyan CBS üst düğüm |
| ---: | --- | ---: | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: | ---: |
| 2 | PP | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0002, n=3 | 40 | 25 | 40 | uygulanamaz |
| 2 | CBS | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0002, n=3 | 40 | 25 | 40 | 0 |
| 4 | PP | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0006, n=3 | 112 | 37 | 135 | uygulanamaz |
| 4 | CBS | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0007, n=3 | 112 | 37 | 154 | 0 |
| 8 | PP | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0016, n=3 | 161 | 41 | 368 | uygulanamaz |
| 8 | CBS | 3 | 3/3 | 1 | 0 | COZULDU 3 | 0.0033, n=3 | 160 | 41 | 810 | 4 |

### Koşular

| Koşu | Durum | Planlama (s) | SoC | Makespan | A* çağrı | A* genişletme | CBS üst düğüm | CBS üretilen |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `main-warehouse-a02-s11-pp` | COZULDU | 0.0002 | 23 | 22 | 2 | 23 | uygulanamaz | uygulanamaz |
| `main-warehouse-a02-s11-cbs` | COZULDU | 0.0002 | 23 | 22 | 2 | 23 | 0 | 1 |
| `main-warehouse-a02-s22-pp` | COZULDU | 0.0002 | 40 | 25 | 2 | 40 | uygulanamaz | uygulanamaz |
| `main-warehouse-a02-s22-cbs` | COZULDU | 0.0002 | 40 | 25 | 2 | 40 | 0 | 1 |
| `main-warehouse-a02-s33-pp` | COZULDU | 0.0004 | 65 | 36 | 2 | 72 | uygulanamaz | uygulanamaz |
| `main-warehouse-a02-s33-cbs` | COZULDU | 0.0004 | 65 | 36 | 2 | 72 | 0 | 1 |
| `main-warehouse-a04-s11-pp` | COZULDU | 0.0003 | 53 | 27 | 4 | 65 | uygulanamaz | uygulanamaz |
| `main-warehouse-a04-s11-cbs` | COZULDU | 0.0003 | 53 | 27 | 4 | 65 | 0 | 1 |
| `main-warehouse-a04-s22-pp` | COZULDU | 0.0007 | 120 | 37 | 4 | 154 | uygulanamaz | uygulanamaz |
| `main-warehouse-a04-s22-cbs` | COZULDU | 0.0007 | 120 | 37 | 4 | 154 | 0 | 1 |
| `main-warehouse-a04-s33-pp` | COZULDU | 0.0006 | 112 | 43 | 4 | 135 | uygulanamaz | uygulanamaz |
| `main-warehouse-a04-s33-cbs` | COZULDU | 0.0011 | 112 | 43 | 6 | 227 | 1 | 3 |
| `main-warehouse-a08-s11-pp` | COZULDU | 0.0021 | 161 | 38 | 8 | 582 | uygulanamaz | uygulanamaz |
| `main-warehouse-a08-s11-cbs` | COZULDU | 5.789 | 160 | 38 | 4924 | 1891343 | 2458 | 4917 |
| `main-warehouse-a08-s22-pp` | COZULDU | 0.0013 | 158 | 41 | 8 | 326 | uygulanamaz | uygulanamaz |
| `main-warehouse-a08-s22-cbs` | COZULDU | 0.0027 | 156 | 41 | 16 | 677 | 4 | 9 |
| `main-warehouse-a08-s33-pp` | COZULDU | 0.0016 | 233 | 42 | 8 | 368 | uygulanamaz | uygulanamaz |
| `main-warehouse-a08-s33-cbs` | COZULDU | 0.0033 | 233 | 42 | 14 | 810 | 3 | 7 |

### Ortak çözümlerde maliyet farkı (PP − CBS)

| Senaryo | SoC PP | SoC CBS | Fark | Makespan PP | Makespan CBS | Fark |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `warehouse-a02-s11` | 23 | 23 | 0 | 22 | 22 | 0 |
| `warehouse-a02-s22` | 40 | 40 | 0 | 25 | 25 | 0 |
| `warehouse-a02-s33` | 65 | 65 | 0 | 36 | 36 | 0 |
| `warehouse-a04-s11` | 53 | 53 | 0 | 27 | 27 | 0 |
| `warehouse-a04-s22` | 120 | 120 | 0 | 37 | 37 | 0 |
| `warehouse-a04-s33` | 112 | 112 | 0 | 43 | 43 | 0 |
| `warehouse-a08-s11` | 161 | 160 | 1 | 38 | 38 | 0 |
| `warehouse-a08-s22` | 158 | 156 | 2 | 41 | 41 | 0 |
| `warehouse-a08-s33` | 233 | 233 | 0 | 42 | 42 | 0 |
