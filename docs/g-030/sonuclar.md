# Tek kapı deney sonuçları

Medyan yalnız başarılı planlama sürelerinden hesaplandı. ZA, 30 saniye içinde plan bulunamadığını gösterir.

| Yöntem | Tohum | Ajan | Başarı | Medyan (ms) | ZA tohumları |
|---|---|---:|---:|---:|---|
| CBS | 11, 22, 33 | 12 | 1/3 | 953.88 | 11, 22 |
| CBS | 11, 22, 33 | 16 | 0/3 | — | 11, 22, 33 |
| CBS | 11, 22, 33 | 20 | 0/3 | — | 11, 22, 33 |
| Çizelge | 11, 22, 33 | 12 | 3/3 | 1.24 | — |
| Çizelge | 11, 22, 33 | 16 | 3/3 | 5.37 | — |
| Çizelge | 11, 22, 33 | 20 | 3/3 | 29.06 | — |
| Çizelge | 101–110 | 12 | 10/10 | 1.76 | — |
| Çizelge | 101–110 | 16 | 8/10 | 6.49 | 106, 110 |
| Çizelge | 101–110 | 20 | 9/10 | 7.04 | 104 |
| Çizelge | 201–210 | 12 | 10/10 | 2.52 | — |
| Çizelge | 201–210 | 16 | 9/10 | 5.65 | 204 |
| Çizelge | 201–210 | 20 | 10/10 | 13.29 | — |

## Ortak girdiler

| Senaryo | CBS (sn) | Çizelge (sn) | CBS SoC | Çizelge SoC | Alt sınır |
|---|---:|---:|---:|---:|---:|
| bottleneck-a12-s11 | 30.0000 | 0.0012 | ZA | 382 | 382 |
| bottleneck-a16-s11 | 30.0000 | 0.0124 | ZA | 537 | 537 |
| bottleneck-a20-s11 | 30.0000 | 0.0482 | ZA | 716 | 716 |
| bottleneck-a12-s22 | 30.0000 | 0.0015 | ZA | 414 | 414 |
| bottleneck-a16-s22 | 30.0000 | 0.0054 | ZA | 542 | 542 |
| bottleneck-a20-s22 | 30.0000 | 0.0185 | ZA | 709 | 709 |
| bottleneck-a12-s33 | 0.9539 | 0.0011 | 380 | 380 | 380 |
| bottleneck-a16-s33 | 30.0000 | 0.0036 | ZA | 579 | 579 |
| bottleneck-a20-s33 | 30.0000 | 0.0291 | ZA | 680 | 680 |
