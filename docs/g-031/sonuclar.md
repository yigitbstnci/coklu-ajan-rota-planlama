# Geometriye göre sonuçlar

Medyan yalnız çözülen örnekleri kapsar (ms). Δ, ortak çözümlerde PP toplam SoC eksi CBS toplam SoC. Hızlı sütunu, alt sınırda doğrudan çizelgeyle çözülenleri sayar.

| Düzen | PP | CBS | Hızlı | PP ms | CBS ms | Ortak | Δ |
|---|---:|---:|---:|---:|---:|---:|---:|
| center | 9/9 | 9/9 | 9 | 134.23 | 5.08 | 9 | 602 |
| offset | 9/9 | 9/9 | 9 | 178.89 | 3.89 | 9 | 489 |
| shift | 9/9 | 9/9 | 9 | 57.54 | 5.12 | 9 | 175 |
| long | 9/9 | 9/9 | 9 | 376.53 | 5.67 | 9 | 2654 |
| double | 9/9 | 8/9 | 8 | 20.62 | 7.58 | 8 | 108 |
| parallel | 9/9 | 8/9 | 8 | 65.49 | 18.54 | 8 | 447 |

## Eşleşmiş koşular

Durum sütunlarında başarılı koşuların SoC değeri, diğerlerinde sonuç kodu yer alır. Süreler planlayıcı duvar saatidir (ms).

| Düzen | Ajan | Ajan tohumu | PP | CBS | PP ms | CBS ms | CBS yolu |
|---|---:|---:|---:|---:|---:|---:|---|
| center | 12 | 101 | 535 | 487 | 87.88 | 1.77 | schedule |
| offset | 12 | 101 | 638 | 587 | 195.46 | 2.06 | schedule |
| shift | 12 | 101 | 494 | 470 | 49.46 | 2.39 | schedule |
| long | 12 | 101 | 763 | 539 | 376.53 | 2.22 | schedule |
| double | 12 | 101 | 462 | 462 | 16.55 | 1.86 | schedule |
| parallel | 12 | 101 | 516 | 487 | 46.93 | 3.77 | schedule |
| center | 16 | 101 | 700 | 657 | 120.24 | 11.02 | schedule |
| offset | 16 | 101 | 828 | 776 | 219.42 | 16.50 | schedule |
| shift | 16 | 101 | 656 | 638 | 52.34 | 5.34 | schedule |
| long | 16 | 101 | 997 | 733 | 534.83 | 14.88 | schedule |
| double | 16 | 101 | 643 | ZAMAN_ASIMI | 51.62 | 30000.03 | fallback |
| parallel | 16 | 101 | 703 | ZAMAN_ASIMI | 66.95 | 30000.00 | fallback |
| center | 20 | 101 | 954 | 897 | 180.68 | 13.09 | schedule |
| offset | 20 | 101 | 1118 | 1028 | 334.71 | 4.12 | schedule |
| shift | 20 | 101 | 880 | 827 | 95.34 | 12.80 | schedule |
| long | 20 | 101 | 1662 | 972 | 891.47 | 19.08 | schedule |
| double | 20 | 101 | 758 | 752 | 27.09 | 8.72 | schedule |
| parallel | 20 | 101 | 875 | 811 | 99.95 | 38.95 | schedule |
| center | 12 | 102 | 572 | 492 | 114.98 | 1.45 | schedule |
| offset | 12 | 102 | 564 | 544 | 113.11 | 1.57 | schedule |
| shift | 12 | 102 | 473 | 473 | 41.78 | 1.45 | schedule |
| long | 12 | 102 | 575 | 539 | 98.79 | 1.58 | schedule |
| double | 12 | 102 | 446 | 430 | 20.62 | 1.26 | schedule |
| parallel | 12 | 102 | 484 | 450 | 39.12 | 1.95 | schedule |
| center | 16 | 102 | 796 | 702 | 174.28 | 3.22 | schedule |
| offset | 16 | 102 | 794 | 752 | 177.63 | 3.84 | schedule |
| shift | 16 | 102 | 661 | 646 | 66.95 | 3.64 | schedule |
| long | 16 | 102 | 891 | 755 | 251.72 | 3.67 | schedule |
| double | 16 | 102 | 583 | 573 | 17.21 | 14.13 | schedule |
| parallel | 16 | 102 | 673 | 600 | 65.49 | 32.35 | schedule |
| center | 20 | 102 | 998 | 907 | 229.35 | 5.08 | schedule |
| offset | 20 | 102 | 1130 | 952 | 395.36 | 3.89 | schedule |
| shift | 20 | 102 | 809 | 796 | 65.51 | 5.12 | schedule |
| long | 20 | 102 | 1230 | 955 | 449.44 | 10.58 | schedule |
| double | 20 | 102 | 729 | 711 | 28.49 | 12.84 | schedule |
| parallel | 20 | 102 | 870 | 741 | 108.06 | 29.00 | schedule |
| center | 12 | 103 | 560 | 515 | 71.45 | 2.24 | schedule |
| offset | 12 | 103 | 527 | 519 | 61.30 | 8.63 | schedule |
| shift | 12 | 103 | 518 | 504 | 47.96 | 2.38 | schedule |
| long | 12 | 103 | 594 | 557 | 86.02 | 4.69 | schedule |
| double | 12 | 103 | 461 | 457 | 10.93 | 5.62 | schedule |
| parallel | 12 | 103 | 497 | 480 | 36.14 | 3.76 | schedule |
| center | 16 | 103 | 794 | 690 | 166.48 | 7.12 | schedule |
| offset | 16 | 103 | 735 | 719 | 111.10 | 3.45 | schedule |
| shift | 16 | 103 | 671 | 651 | 57.54 | 12.09 | schedule |
| long | 16 | 103 | 869 | 735 | 211.29 | 9.12 | schedule |
| double | 16 | 103 | 601 | 601 | 14.02 | 6.45 | schedule |
| parallel | 16 | 103 | 645 | 631 | 29.55 | 8.08 | schedule |
| center | 20 | 103 | 906 | 866 | 134.23 | 12.61 | schedule |
| offset | 20 | 103 | 946 | 914 | 178.89 | 3.96 | schedule |
| shift | 20 | 103 | 878 | 860 | 115.58 | 17.68 | schedule |
| long | 20 | 103 | 1795 | 937 | 1092.36 | 5.67 | schedule |
| double | 20 | 103 | 791 | 737 | 71.88 | 25.32 | schedule |
| parallel | 20 | 103 | 882 | 795 | 231.17 | 87.25 | schedule |
