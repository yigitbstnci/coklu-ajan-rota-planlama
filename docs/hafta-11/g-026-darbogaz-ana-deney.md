# G-026 — Darboğaz haritalarında 18 ana koşu, doğrulama ve analiz

İş: [#74](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/74). Sorumlu: Atanmadı. Bu teslim yalnızca darboğaz (`bottleneck`) ailesini kapsar.

- Rastgele aile (G-024): [PR #77](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/77).
- Depo ailesi (G-025): [PR #78](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/78).

Bu teslim onların birleşmesini beklemez.

**Araştırma sorusu.** Tek geçidin oluşturduğu yoğun çatışma ve ajan sayısı PP/CBS başarısına, süresine ve yol maliyetine nasıl yansıyor?

## Sürüm, ortam ve girdiler

Ortak üretim ortamı G-024 ve G-025 ile aynıdır ve [#72'de sabitlendi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/72#issuecomment-7239294465); #74'teki yorumla bağlantılı.

| Öğe | Değer |
| --- | --- |
| Ortak üretim commit'i | `b5eb4c586efc2745a4117a9495950fcf61d570d3` (main, PR #76). Ayrı, temiz worktree; metadata'da `dirty: false`. |
| Manifest | `scenarios/generated/manifest.json`, SHA-256 `f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5` |
| Makine | Windows 11 (10.0.26300) AMD64, Intel64 Family 6 Model 154 Stepping 3, 20 mantıksal çekirdek, 16 831 594 496 bayt RAM |
| Yazılım | CPython 3.14.6, pytest 9.1.1. `mapf` kurulu paket sürümü eksik (`missing: ["packages.mapf"]`), pyproject sürümü `0.1.0`. |
| Ayarlar | G-005: Manhattan sezgiseli, PP kimlik sırası, yöntem başına 30 s, her senaryo/yöntem için tek ölçüm, sıralı yürütme. |
| Ölçüm zamanı | 2026-11-28 12:51:28Z – 12:52:33Z (UTC). G-024 12:36Z ve G-025 12:46Z ölçümleriyle çakışmadı. |

Pilot koşular (G-020) macOS / Apple M3'te yapılmıştı. Buradaki süreler bu Windows makinesine aittir.

**Harita kuralı.** G-018 manifestindeki yerleşim korundu ve senaryolar yeniden tasarlanmadı:

- 32×32 harita; dikey duvar `x=16`'da, tek hücrelik kapı `(16,16)`'da.
- Bekleme cebi yok (0). Sol oda 16, sağ oda 15 sütun.
- 31 engel hücresi, gerçek oran `0,0302734375`.
- Çift kimlikli ajanlar soldan sağa, tek kimlikliler sağdan sola gider. Başlangıç ve hedefler karşı odalardadır.
- Odada beklemek modelde serbesttir. Tohum yalnızca başlangıç ve hedefleri değiştirir.

**Hazırlık kontrolleri** üretim commit'inde G-024 ile ortaktır:

- `generate_scenarios.py --check`: geçti.
- 54 koşuluk ana dry-run: geçti.
- `pytest`: 718 geçti, 1 başarısız. Başarısız olan `tests/test_pilot_audit.py::test_pilot_passes_read_only_without_planners`; bu makinedeki `core.autocrlf=true` ayarından kaynaklanıyor ve planlayıcıları etkilemiyor. Düzeltilmedi; başarılı gösterilmiyor.

## Çalıştırma

[scripts/g026/calistir.py](../../scripts/g026/calistir.py), G-024/G-025 çalıştırıcısının bu aileye uyarlanmış kopyasıdır.

- Planlayıcılar, runner, doğrulayıcı ve senaryolar `--prod` üretim checkout'undan yüklenir.
- Programatik matristen yalnızca `map_type == "bottleneck"` koşuları seçilir.
- Ortak CLI, şema ve manifest değişmedi.

```bash
python scripts/g026/calistir.py --prod ../coklu-ajan-uretim-b5eb4c5 --dry-run
python scripts/g026/calistir.py --prod ../coklu-ajan-uretim-b5eb4c5 --out docs/hafta-11/kanit/g-026-bottleneck
```

- **Dry-run:** [g-026/dry-run.txt](g-026/dry-run.txt). 9 senaryo, 18 koşu, ana matris 54; yöntem eşleri aynı hash'i kullanıyor.
- **Tek deneme:** Çalıştırıcı commit'i `e0660f2`, çıkış 0, 18/18 koşu bir sonuç durumuyla tamamlandı. Konsol çıktısı: [g-026/calistirma.log](g-026/calistirma.log). Yarım veya tekrar edilmiş deneme yok.
- **Çalıştırıcı bilgisi:** `calistirici.json` içinde araç SHA-256'sı `7ddbd323…1ad0` ve tam komut var. Hash, `git show e0660f2:scripts/g026/calistir.py` baytlarıyla aynı.
- **`tool_repo_dirty: true`:** Koşu sırasında araç deposunda henüz commit edilmemiş kanıt dizini, denetim/analiz betikleri ve test dosyası bulunmasından kaynaklanıyor. Çalıştırıcı ve üretim checkout'u değişmedi.

## Kanıt ve denetim

[docs/hafta-11/kanit/g-026-bottleneck/](kanit/g-026-bottleneck/) klasöründe `metadata.json`, 18 satırlı `summary.csv`, 18 ham JSON ve `calistirici.json` bulunur. Klasör `.gitattributes` ile satır sonu dönüşümünden muaftır. Hash listesi: [g-026/kanit-hashleri.txt](g-026/kanit-hashleri.txt) (21 dosya).

```bash
python scripts/run_experiments.py --verify docs/hafta-11/kanit/g-026-bottleneck
#   metadata, summary.csv ve ham JSON tutarlı
python scripts/g026/denetle.py docs/hafta-11/kanit/g-026-bottleneck \
  --production-commit b5eb4c586efc2745a4117a9495950fcf61d570d3 \
  --manifest-sha256 f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5
#   G-026 denetimi geçti: 18/18 kayıt, 16 COZULDU planı yeniden doğrulandı
```

[scripts/g026/denetle.py](../../scripts/g026/denetle.py) darboğaz ailesine özeldir; pilot denetleyicisi kullanılmadı. Mevcut `validate` ile şunları yapar:

- 16 COZULDU planının hepsini yeniden doğrular; SoC, makespan ve ajan maliyetlerini kalıcı varıştan yeniden hesaplar.
- 2 `ZAMAN_ASIMI` kaydında plan ve maliyet olmadığını, planlayıcı durumunun korunduğunu ve sayaçların bulunduğunu doğrular. Planlama süreleri 30,00003 s ve 30,0001 s; 0,5 s toleransla sınırın içinde.
- Durum/etiket ayrımını, PP üst seviye sayacının `None` olduğunu, süreleri, commit/temizlik/manifest bilgisini ve senaryo hash'lerini denetler.

[tests/test_g026_tools.py](../../tests/test_g026_tools.py) (12 test) gerçek kanıtın kopyasında şunları yakaladığını gösterir:

- bozulmuş rota;
- CSV ve JSON'da birlikte değiştirilmiş yanlış maliyet;
- PP üst sayacının 0 yazılması;
- eksik kayıt;
- değişmiş senaryo;
- yanlış commit veya manifest;
- gerçek bir `ZAMAN_ASIMI` kaydına maliyet yazılması.

Araçlar testte `g026_` önekli benzersiz modül adlarıyla yüklenir.

## Sonuçlar

Tablolar ve grafikler ham JSON'dan [scripts/g026/analiz.py](../../scripts/g026/analiz.py) ile üretildi; `--check` aynı baytları yeniden üretir. Tüm tablolar: [g-026/sonuclar.md](g-026/sonuclar.md), makinece okunur hâli [sonuclar.json](g-026/sonuclar.json).

| Ajan | Yöntem | Başarı | Zaman aşımı | Medyan planlama (s), n | Medyan SoC | Medyan A* genişletme | Medyan CBS üst düğüm |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: |
| 2 | PP | 3/3 | 0 | 0,00074, n=3 | 63 | 151 | uygulanamaz |
| 2 | CBS | 3/3 | 0 | 0,0016, n=3 | 63 | 322 | 0 |
| 4 | PP | 3/3 | 0 | 0,0074, n=3 | 115 | 2 059 | uygulanamaz |
| 4 | CBS | 3/3 | 0 | 0,074, n=3 | 113 | 23 031 | 19 |
| 8 | PP | 3/3 | 0 | 0,027, n=3 | 274 | 7 510 | uygulanamaz |
| 8 | CBS | **1/3** | **2** | 3,97, **n=1** | 221 | 8 623 247 | 2 984 |

- **Okuma notu:** Süre, SoC ve makespan medyanları yalnızca başarılı koşulardan hesaplanır. A* genişletme ve CBS üst düğüm medyanları ise planlayıcının çalıştığı bütün koşulardan hesaplanır, zaman aşımına uğrayanlar dahil. 8 ajan CBS satırında bu değerler zaman aşımı koşularının sayaçlarını içerir.
- **Başarı:** PP 9/9. CBS 2 ve 4 ajanda 3/3, 8 ajanda 1/3; `bottleneck-a08-s11` ve `bottleneck-a08-s22` `ZAMAN_ASIMI`. Payda her grupta 3; geçersiz girdi 0.
- **Maliyet:** İki yöntemin de çözdüğü 7 senaryonun 4'ünde SoC aynı. Farklar her zaman CBS lehine:
  - `a04-s11`: +2 (115 / 113)
  - `a04-s33`: +3 (98 / 95)
  - `a08-s33`: **+11** (232 / 221)

  Makespan farkları sırasıyla +4, +1 ve +4. Zaman aşımına uğrayan iki senaryo maliyet karşılaştırmasına girmedi; sıfır fark yazılmadı.
- **Süre:** Ajan sayısı arttıkça iki yöntemin süresi de arttı, CBS'de çok daha hızlı.
  - PP medyanı: 0,00074 s → 0,0074 s → 0,027 s.
  - CBS medyanı: 0,0016 s → 0,074 s → 8 ajanda tek başarılı koşu 3,97 s; diğer ikisi 30 s sınırında durdu.

![Başarı oranı](g-026/basari.svg)

![Başarılı koşuların planlama süresi medyanı](g-026/sure.svg)

![Ortak çözümlerde SoC farkı](g-026/soc-farki.svg)

## Başarısızlık sınıflaması ve vakalar

| Koşu | Durum | Sınıf | Kanıt |
| --- | --- | --- | --- |
| `main-bottleneck-a08-s11-cbs` | ZAMAN_ASIMI | Algoritma süre sınırında sonuç bulamadı; kod kusuru gösteren bulgu yok | Planlama 30,00003 s; 4 460 üst seviye dallanma, 8 920 üretilen düğüm, 8 928 A* çağrısı, 8 623 247 genişletme. Plan yok, maliyet boş. |
| `main-bottleneck-a08-s22-cbs` | ZAMAN_ASIMI | Algoritma süre sınırında sonuç bulamadı; kod kusuru gösteren bulgu yok | Planlama 30,0001 s; 2 984 üst seviye dallanma, 5 968 üretilen düğüm, 5 976 A* çağrısı, 8 820 688 genişletme. Plan yok, maliyet boş. |

**Sınıflamanın dayanağı ve sınırı.**

- Kayıtlarda istisna veya geçersiz çıktı yok.
- Planlayıcı durumu `ZAMAN_ASIMI` ve sayaçlar aramanın sınır dolana kadar sürdüğünü gösteriyor.
- Aynı CBS kodu bu ailede 7 senaryoda ve diğer ailelerde doğrulanmış planlar üretti.

Bu bulgular bir uygulama kusurunu kesin olarak dışlamaz; zaman aşımı kaydını destekler. Ayrıntılı arama izi veya ek tanılama yapılmadığından kök neden kanıtlanmış değildir.

**Bu senaryolar çözümsüz değil.** PP aynı iki senaryoda bağımsız doğrulanmış plan buldu: SoC 274 ve 288. Dolayısıyla senaryolar çözülebilirdir; CBS'nin zaman aşımı çözümsüzlük kanıtı değildir. `known_unsolvable` iki kayıtta da `false` ve koşu durumunu değiştirmedi. Optimal SoC bilinmiyor. Ek tanılama koşusu yapılmadı; başarı hesabı yalnızca ana ölçümdendir.

**Vaka 1 — `bottleneck-a08-s33`: kapı sırası ve hedef çatışması.**

- Tek ajanlı en kısa yolların toplamı 216. PP SoC 232 (+16), CBS SoC 221 (+5). Makespan 48 / 44.
- **Kapı sırası:** Kapıdan ilk beş geçiş iki planda aynı: `t=4` ajan 2, `t=6` ajan 4, `t=11` ajan 0, `t=16` ajan 5, `t=17` ajan 1.
  - PP'de son üç geçiş ajan 3 (`t=21`), ajan 6 (`t=24`), ajan 7 (`t=27`). Ajan 6 ve ajan 7 sırasıyla +4 ve +6 gecikiyor.
  - CBS'de sıra ajan 6 (`t=20`), ajan 7 (`t=23`), ajan 3 (`t=24`). Gecikme ajan 3'e (+3) ve ajan 7'ye (+2) dağılıyor.
- **PP'deki ek gecikme kapıdan değil:** Ajan 2'nin hedefi `(18,14)`, daha yüksek öncelikli ajan 1'in PP rotası üzerinde ve ajan 1 oradan `t=13`'te geçiyor. Ajan 2 hedefe `t=8`'de ulaşabilecekken orada kalıcı duramıyor ve +6 gecikiyor. CBS bu hedef çatışmasını ajan 2 gecikmeden çözüyor.
- **Maliyet:** CBS'nin bedeli 788 üst seviye dallanma ve 1 133 757 A* genişletmesi; süre 3,97 s. PP 0,023 s sürdü.

**Vaka 2 — `bottleneck-a08-s11`: CBS zaman aşımı, PP çözümü.**

- PP SoC 274, makespan 47 buldu; tek ajanlı alt sınır 250.
- PP'deki gecikmeler ajan 3 (+8), ajan 6 (+10) ve ajan 7 (+6). Kapı sırası: `t=5` ajan 1, `t=13` ajan 0, `t=14` ajan 4, `t=17` ajan 2, `t=20` ajan 3, `t=21` ajan 7, `t=25` ajan 5, `t=28` ajan 6.
- 8 ajan tek kapıdan iki yönde geçmek zorunda. Kapı her zaman adımında tek ajana izin veriyor, cep olmadığı için de yol verme yalnızca odalarda beklemekle mümkün.
- CBS bu senaryoda 30 s içinde 4 460 kısıt düğümünü dallandırdı ve çözüm döndürmedi.
- **Yorum sınırı:** Gözlenen, CBS'nin bu ailede ajan sayısıyla birlikte çok hızlı büyüyen bir üst seviye arama yaptığıdır (4 ajanda medyan 19, 8 ajanda 788 – 4 460 dallanma). Kapı etrafındaki eşit maliyetli seçeneklerin dallanmaya katkısı nicel olarak ayrıştırılmadı.

## Kısa rapor bölümü (darboğaz haritaları)

**Bu düzende sorunun anlamı.** İki oda arasındaki tek hücrelik kapı, her ajanın geçmek zorunda olduğu ortak bir kaynaktır. Kapı aynı anda tek ajana izin verir ve ajanlar iki yönde gelir. Kapıdan geçiş zamanları çakıştığında ajanlar koordine edilmelidir; çatışma yoğunluğu başlangıç/hedef yerleşimine bağlıdır. Bu kümenin 2 ajanlı koşularında CBS üst seviye dallanma sayısı sıfırdır.

**Yöntem ve koşullar.**

- 9 senaryo: 2/4/8 ajan × 11/22/33 tohum. Harita sabit, tohum yalnızca başlangıç ve hedefleri değiştirir.
- Her senaryoda PP (kimlik sırası) ve CBS çalıştırıldı.
- Ortak ayarlar: Manhattan sezgiseli, 30 s sınır, tek makinede sırayla tek ölçüm.
- Bütün planlar bağımsız doğrulandı ve maliyetler yeniden hesaplandı.

**Sonuçlar.**

- **Başarı:** PP her ajan sayısında 3/3 başarılı. CBS 2 ve 4 ajanda 3/3, 8 ajanda 1/3 (2 zaman aşımı).
- **Maliyet:** CBS'nin çözdüğü senaryolarda SoC hiçbir zaman PP'den yüksek değil. 4 ajanda 2 ve 3 adım, 8 ajanda 11 adım daha düşük.
- **Süre:** CBS'nin süresi ve araması ajan sayısıyla PP'ye göre çok daha hızlı büyüyor. 4 ajanda medyan 0,074 s / 0,0074 s; 8 ajanda 3,97 s ya da 30 s'de zaman aşımı, PP'de 0,027 s.

**Açıklama.** Bu ailede iki yöntem arasında net bir ödünleşim gözlendi:

- PP her senaryoda hızlıca geçerli bir plan buluyor. Sabit sırası yüzünden kapı geçiş sırasını ve hedef çatışmalarını düşük öncelikli ajanların aleyhine çözüyor ve daha pahalı planlar üretiyor.
- CBS daha ucuz planlar buluyor. Ancak tek geçitteki yoğun çatışma 8 ajanda üst seviye aramayı 30 s sınırını aşacak kadar büyütüyor.

Bu üç tohumda başarı oranını ayıran tek aile budur.

**Sınırlamalar.**

- Her ajan sayısında yalnızca 3 tohum ve tek zaman ölçümü var. 8 ajanda CBS'nin başarısı tek örneğe (n=1) dayanıyor. Bu nedenle genel üstünlük veya istatistiksel anlamlılık iddia edilmiyor.
- Zaman aşımı sonuçları 30 s sınırına ve bu makineye bağlıdır. Daha uzun sürede CBS'nin çözüp çözmeyeceği ölçülmedi.
- Zaman aşımına uğrayan senaryolarda optimal maliyet bilinmediği için PP'nin bu senaryolardaki maliyet farkı değerlendirilemedi.
- Darboğaz düzeninin çok düşük engel yoğunluğu (%3) ile tek geçidin etkisi ayrıştırılmadı. Sonuçlar düzenin bütünü için geçerlidir.
- Ailelerin karşılaştırılması G-027'nin kapsamındadır.

## G-027'ye devir

- **Üretim commit'i:** `b5eb4c586efc2745a4117a9495950fcf61d570d3`. **Manifest:** `f32458c5…49f5`.
- **Teslim commit'i:** Bu dosyayı içeren PR'ın son commit'i; birleşmeden sonra görev kaydına yazılmalı.
- **Kanıt kümesi:** `docs/hafta-11/kanit/g-026-bottleneck/`, 21 dosya. Hash listesi [g-026/kanit-hashleri.txt](g-026/kanit-hashleri.txt).
- **Tablo ve grafikler:** `docs/hafta-11/g-026/`. Yeniden üretim için `python scripts/g026/analiz.py docs/hafta-11/kanit/g-026-bottleneck --out docs/hafta-11/g-026 --check`.
- **Rapor bölümü:** Bu dosyanın "Kısa rapor bölümü" kısmı. İki zaman aşımı koşusu, sınıflaması yukarıdaki tabloda olmak üzere başarı paydasında kalır.

G-027'nin kapanması bu işin kapanma koşulu değildir.

## Doğrulama ve kalan sınırlar

```bash
python -m pytest -q tests/test_g026_tools.py   # 12 passed
python scripts/g026/analiz.py docs/hafta-11/kanit/g-026-bottleneck --out docs/hafta-11/g-026 --check
```

Tam test paketi sonucu PR açıklamasındadır.

- **`.gitattributes`:** Bu PR, #77 ve #78 dosyaya aynı yerden satır ekliyor; birleşirken basit çakışmalar çıkabilir. Çözümü, bütün satır gruplarının korunmasıdır.
- **Ortak kayıtlar:** README, görev panosu, `deneyler.md` ve günlük entegrasyonda güncellenecek.
