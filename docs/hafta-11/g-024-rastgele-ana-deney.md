# G-024 — Rastgele haritalarda 18 ana koşu, doğrulama ve analiz

İş: [#72](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/72). Sorumlu: Atanmadı. Bu teslim yalnızca rastgele harita ailesini kapsar; depo (G-025) ve darboğaz (G-026) sonuçları burada yoktur.

**Araştırma sorusu.** Engellerin dağınık olduğu haritalarda ajan sayısı 2'den 8'e çıkınca PP ve CBS'nin başarısı, süresi ve yol maliyeti nasıl değişiyor?

## Sürüm, ortam ve girdiler

| Öğe | Değer |
| --- | --- |
| Ortak üretim commit'i | `b5eb4c586efc2745a4117a9495950fcf61d570d3` (main, PR #76). Ayrı, temiz worktree; metadata'da `dirty: false`. |
| Sabitleme kaydı | [#72 yorumu](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/72#issuecomment-7239294465); #73 ve #74'te bağlantılı. |
| Manifest | `scenarios/generated/manifest.json`, SHA-256 `f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5` |
| Makine | Windows 11 (10.0.26300) AMD64, Intel64 Family 6 Model 154 Stepping 3, 20 mantıksal çekirdek, 16 831 594 496 bayt RAM |
| Yazılım | CPython 3.14.6, pytest 9.1.1. `mapf` kurulu paket sürümü eksik (`missing: ["packages.mapf"]`), pyproject sürümü `0.1.0`. |
| Ayarlar | G-005: Manhattan sezgiseli, PP kimlik sırası, yöntem başına 30 s, her senaryo/yöntem için tek ölçüm, sıralı yürütme. |
| Ölçüm zamanı | 2026-11-28 12:36:14Z – 12:36:15Z (UTC, metadata) |

Pilot koşular (G-020) macOS / Apple M3'te yapılmıştı. Buradaki süreler bu Windows makinesine aittir ve pilot süreleriyle aynı ölçüm sayılmaz.

**Harita kuralı.** Rastgele harita 32×32'dir ve hedef engel oranı %20'dir. Engel sayısı `floor(0,2·1024+0,5) = 205` ile hesaplanır; gerçek oran `0,2001953125` (G-018 manifestindeki `actual_obstacle_ratio`). Serbest alan bağlı olana kadar aynı tohum akışıyla yeniden denenir. Kayıtlı deneme sayıları: s11 için 6, s22 için 5, s33 için 13. Harita ajan sayısından bağımsızdır; aynı tohumda 2, 4 ve 8 ajan aynı haritayı paylaşır. Senaryolar yeniden tasarlanmadı.

**Hazırlık kontrolleri (üretim commit'inde).**

- `python scripts/generate_scenarios.py --check`: 27 senaryo bayt bayt aynı.
- `python scripts/run_experiments.py --dry-run --group main`: 54 koşu.
- `python -m pytest -q`: 718 geçti, **1 başarısız** (`tests/test_pilot_audit.py::test_pilot_passes_read_only_without_planners`).
  - Neden: Bu makinede `core.autocrlf=true`. Testin kurduğu geçici Git deposunda CSV satır sonları değişiyor ve teslim baytları uyuşmuyor.
  - Etki: G-022 pilot denetim testinin Windows ortamındaki bir sorunu. Planlayıcıları, doğrulayıcıyı ve ana senaryoları etkilemiyor.
  - Bu işte düzeltilmedi ve başarılı gösterilmiyor.

## Çalıştırma ve deneme geçmişi

Ortak CLI'da harita türü filtresi yok. Bu yüzden küçük bir görev çalıştırıcısı yazıldı: [scripts/g024/calistir.py](../../scripts/g024/calistir.py). Planlayıcılar, runner, doğrulayıcı, matris oluşturucu ve senaryolar `--prod` ile verilen üretim checkout'undan yüklenir; `mapf`'in gerçekten oradan geldiği denetlenir. Çalıştırıcı programatik matristen yalnızca `map_type == "random"` koşularını seçip ortak `execute`'a verir ve 3 ajan × 3 tohum × 2 yöntem olduğunu doğrular. Manifest değiştirilmez.

```bash
python scripts/g024/calistir.py --prod ../coklu-ajan-uretim-b5eb4c5 --dry-run
python scripts/g024/calistir.py --prod ../coklu-ajan-uretim-b5eb4c5 --out docs/hafta-11/kanit/g-024-random
```

- **Dry-run:** [g-024/dry-run.txt](g-024/dry-run.txt). 9 senaryo, 18 koşu, ana matris 54; yöntem eşleri aynı hash'i kullanıyor.
- **Deneme 1 (başarısız, ölçüm yok):** Çalıştırıcı commit'i `501715d`. Hiçbir koşu başlamadan `AttributeError` ile durdu: `mapf.experiments` paketi `execute` adıyla fonksiyonu dışa aktardığı için modül yerine fonksiyon alındı. Çıktı dizini oluşmadı. Kayıt: [g-024/deneme-1-basarisiz.log](g-024/deneme-1-basarisiz.log).
- **Düzeltme:** Commit `d6d42ab`; modüller `importlib` ile yüklendi. Ortak kod değişmedi.
- **Deneme 2 (teslim edilen küme):** Çalıştırıcı `d6d42ab`, çıkış kodu 0, 18/18 koşu tamamlandı. Konsol çıktısı: [g-024/deneme-2-calistirma.log](g-024/deneme-2-calistirma.log).
  - Çalıştırma bilgisi `calistirici.json` içinde: araç yolu, SHA-256 `4a39062c…bbe9`, tam komut.
  - Araç SHA-256'sı `git show d6d42ab:scripts/g024/calistir.py` baytlarıyla aynı.
  - Aynı dosyadaki `tool_repo_dirty: true`, koşu sırasında araç deposunda commit edilmemiş kanıt dizini ve yazılmakta olan `analiz.py` bulunmasındandır; çalıştırıcı ve üretim checkout'u değişmedi.

Eski ve yeni kümeler karışmadı. Tek gerçek ölçüm kümesi deneme 2'dir.

## Kanıt ve denetim

[docs/hafta-11/kanit/g-024-random/](kanit/g-024-random/) klasöründe `metadata.json`, `summary.csv` (18 veri satırı), 18 ham JSON ve `calistirici.json` bulunur. Klasör sürümlüdür ve `.gitattributes` ile satır sonu dönüşümünden muaftır. Dosya hash'leri: [g-024/kanit-hashleri.txt](g-024/kanit-hashleri.txt).

```bash
python scripts/run_experiments.py --verify docs/hafta-11/kanit/g-024-random
#   metadata, summary.csv ve ham JSON tutarlı
python scripts/g024/denetle.py docs/hafta-11/kanit/g-024-random \
  --production-commit b5eb4c586efc2745a4117a9495950fcf61d570d3 \
  --manifest-sha256 f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5
#   G-024 denetimi geçti: 18/18 kayıt, 18 COZULDU planı yeniden doğrulandı
```

Pilot denetleyicisi altı pilota özeldir ve burada kullanılmadı. [scripts/g024/denetle.py](../../scripts/g024/denetle.py) mevcut `validate` ile şunları yapar:

- Her COZULDU planını yeniden doğrular. SoC, makespan ve ajan maliyetlerini kalıcı varıştan yeniden hesaplar.
- Başarısız koşuda plan ve maliyet olmadığını, durum/etiket ayrımını, sayaçları (PP üst seviye `None`), süre sırasını ve sınırını, metadata'daki commit/temizlik/manifest bilgisini denetler.
- Senaryo baytlarını kayıttaki hash'le, yöntem eşlerinin girdi ve ayarlarını birbiriyle karşılaştırır.

[tests/test_g024_tools.py](../../tests/test_g024_tools.py) (11 test) bu denetimin gerçek kanıtın kopyasında şunları yakaladığını gösterir:

- bozulmuş rota;
- CSV ve JSON'da birlikte değiştirilmiş yanlış maliyet (ortak tutarlılık denetimi bunu kaçırır);
- PP üst sayacının 0 yazılması;
- eksik ham kayıt;
- değişmiş senaryo;
- yanlış commit veya manifest.

## Sonuçlar

Tablolar ve grafikler ham JSON'dan [scripts/g024/analiz.py](../../scripts/g024/analiz.py) ile üretildi. `--check` aynı baytları yeniden üretir. Tüm tablolar: [g-024/sonuclar.md](g-024/sonuclar.md) (makinece okunur hâli [sonuclar.json](g-024/sonuclar.json)).

| Ajan | Yöntem | Başarı | Zaman aşımı | Medyan planlama (s), n | Medyan SoC | Medyan A* genişletme | Medyan CBS üst düğüm |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: |
| 2 | PP | 3/3 | 0 | 0,00044, n=3 | 49 | 90 | uygulanamaz |
| 2 | CBS | 3/3 | 0 | 0,00044, n=3 | 49 | 90 | 0 |
| 4 | PP | 3/3 | 0 | 0,00087, n=3 | 99 | 202 | uygulanamaz |
| 4 | CBS | 3/3 | 0 | 0,00084, n=3 | 99 | 202 | 0 |
| 8 | PP | 3/3 | 0 | 0,0031, n=3 | 236 | 750 | uygulanamaz |
| 8 | CBS | 3/3 | 0 | 0,0205, n=3 | 230 | 5671 | 8 |

- **Başarı:** 18/18 koşu bağımsız doğrulanmış `COZULDU`. Payda her grupta 3; geçersiz girdi 0.
- **Maliyet:** 9 senaryonun 9'unda iki yöntem de çözdü. SoC_PP − SoC_CBS farkı 8 senaryoda 0, `random-a08-s11`'de **+6** (236 / 230). Aynı senaryoda makespan farkı −3 (39 / 42).
- **Süre ve arama:** 2 ve 4 ajanda iki yöntemin süreleri ve A* genişletmeleri aynı mertebede; CBS üst seviye dallanması 0. 8 ajanda CBS'nin medyan planlama süresi PP'nin yaklaşık 6,6 katı (0,0205 s / 0,0031 s), medyan A* genişletmesi yaklaşık 7,6 katı. Bütün süreler 30 s sınırının çok altında.

![Başarı oranı](g-024/basari.svg)

![Başarılı koşuların planlama süresi medyanı](g-024/sure.svg)

![Ortak çözümlerde SoC farkı](g-024/soc-farki.svg)

## Başarısızlık sınıflaması ve vakalar

**Başarısız koşu yok.** Hiç `ZAMAN_ASIMI`, `COZUM_BULUNAMADI`, `GECERSIZ_CIKTI`, `HATA` veya `GECERSIZ_SENARYO` gözlenmedi. Bu yüzden kod kusuru ile süre sınırı ayrımı yapılacak bir örnek de yok. Aşağıda yöntemlerin farklı davrandığı iki başarılı örnek inceleniyor. Tanılama için yeni koşu yapılmadı; bütün değerler teslim edilen ham kayıtlardan hesaplandı.

**Vaka 1 — `random-a08-s11`: PP'nin sabit önceliği hedef çatışmasını pahalı çözüyor.**

- Ajanların diğer ajanlar yokken en kısa yollarının toplamı 224'tür. PP ve CBS planlarının ajan bazında bu alt sınırdan sapması:

  | Ajan | PP | CBS |
  | ---: | ---: | ---: |
  | 5 | 0 | +6 |
  | 7 | +12 | 0 |
  | Diğerleri | 0 | 0 |

- **Çatışma:** Ajan 7'nin hedefi `(26,22)`, ajan 5'in en kısa rotasının üzerindedir. Ajan 5, `(12,3)`'ten `(28,21)`'e giderken bu hücreden `t=33`'te geçer. Kanıt: PP'deki ajan 5 rotası ile CBS'deki ajan 7 rotası `t=33`'te `(26,22)` hücresinde çakışır.
- **PP:** Kimlik sırasıyla önce ajan 5'i planlar ve `t=33`'teki geçişi rezerve eder. Ajan 7 hedefine `t=22`'de ulaşır ve `t=23–30` arasında hedefte bekler. Ancak `t=33` rezervasyonu yüzünden orada kalıcı duramaz, ayrılıp döner ve kalıcı varışı `t=34`'e kayar.
- **CBS:** Aynı çatışmayı ajan 5'i 6 adım dolaştırarak çözer. Ajan 7 `t=22`'de hedefte kalır. Sonuç SoC'de 6 adım daha iyidir; buna karşılık makespan ajan 5 yüzünden 42'ye uzar (PP'de 39).
- **Maliyet:** CBS'nin bedeli 8 üst seviye dallanma ve 24 A* çağrısında 33 972 genişletmedir (PP: 8 çağrıda 2 894). Planlama süresi 0,108 s / 0,0104 s.
- Bu fark bir uygulama kusuru değildir. PP'nin G-007'de beklenen sabit öncelik davranışıdır; her iki plan bağımsız doğrulamadan geçti.

**Vaka 2 — `random-a08-s22`: aynı maliyet, CBS'de daha fazla arama.**

- İki yöntem de SoC 248 / makespan 45 buldu.
- İki planda da ajan 5 en kısa yoluna göre 2 adım gecikiyor; diğer ajanlar en kısa yoldan gidiyor. Tek ajanlı alt sınır 246.
- CBS 13 üst seviye dallanma ve 34 A* çağrısında 5 671 genişletme yaptı ve 0,0205 s sürdü. PP 8 çağrıda 750 genişletme yaptı ve 0,0031 s sürdü.
- CBS'nin çatışmaları tek tek dallandırması bu örnekte maliyet kazancı getirmeden yaklaşık 7,6 kat arama ekledi.

## Kısa rapor bölümü (rastgele haritalar)

**Bu düzende sorunun anlamı.** %20 dağınık engelli rastgele haritada geniş ve bağlı bir serbest alan vardır. Ajanlar çoğu zaman en kısa yollarına yakın rotalar bulabilir; çatışmalar az sayıda ve yereldir.

**Yöntem ve koşullar.**

- 9 senaryo: 2/4/8 ajan × 11/22/33 tohum. Her senaryoda PP (kimlik sırası) ve CBS çalıştırıldı.
- Ortak ayarlar: Manhattan sezgiseli, 30 s sınır, tek makinede sırayla tek ölçüm.
- Bütün planlar bağımsız doğrulandı ve maliyetler yeniden hesaplandı.

**Sonuçlar.**

- **Başarı:** İki yöntem de her ajan sayısında 3/3 başarılı.
- **Maliyet:** 9 eşleşmiş senaryonun 8'inde SoC aynı. Tek farkta (8 ajan, s11) CBS 6 adım daha düşük SoC buldu.
- **Süre:** Ajan sayısı 2'den 8'e çıkınca iki yöntemin medyan planlama süresi de arttı. PP'de 0,00044 s'den 0,0031 s'ye, CBS'de 0,00044 s'den 0,0205 s'ye çıktı. Artış CBS'de daha belirgin ve üst seviye dallanmanın 8 ajanda ortaya çıkmasıyla birlikte görülüyor.

**Açıklama.** Gözlem şu: bu küçük kümede ajan sayısı arttıkça CBS'nin çatışmaları dallandırma maliyeti görünür hâle geliyor. PP ise sabit sırası yüzünden nadiren daha pahalı bir plan bulabiliyor (vaka 1). Gözlenen tek maliyet farkının nedeni ham rotalarda gösterildi: kimlik sırasının hedef çatışmasını düşük öncelikli ajana yüklemesi.

**Sınırlamalar.**

- Her ajan sayısında yalnızca 3 tohum ve tek zaman ölçümü var. Bu nedenle genel üstünlük veya istatistiksel anlamlılık iddia edilmiyor.
- Süreler milisaniye mertebesinde ve tek makineye özgü; işletim sistemi gürültüsüne duyarlı.
- Hiç başarısızlık olmadığından bu ailede başarı oranı iki yöntemi ayırt etmiyor.
- Harita yoğunluğu (%20) ile dağınık düzenin etkisi ayrıştırılmadı. Sonuçlar bu düzenin bütünü için geçerlidir; nedensel bir yoğunluk etkisi olarak okunmamalı.
- Diğer harita aileleriyle karşılaştırma G-027'nin kapsamındadır.

## G-027'ye devir

- **Üretim commit'i:** `b5eb4c586efc2745a4117a9495950fcf61d570d3`. **Manifest:** `f32458c5…49f5`.
- **Teslim commit'i:** Bu dosyayı içeren PR'ın son commit'i; birleşmeden sonra görev kaydına yazılmalı.
- **Kanıt kümesi:** `docs/hafta-11/kanit/g-024-random/`, 21 dosya. Hash listesi [g-024/kanit-hashleri.txt](g-024/kanit-hashleri.txt).
- **Tablo ve grafikler:** `docs/hafta-11/g-024/` (`sonuclar.md`/`.json`, üç SVG). Yeniden üretim için `python scripts/g024/analiz.py docs/hafta-11/kanit/g-024-random --out docs/hafta-11/g-024 --check`.
- **Rapor bölümü:** Bu dosyanın "Kısa rapor bölümü" kısmı.

G-027'nin kapanması bu işin kapanma koşulu değildir.

## Doğrulama komutları ve kalan sınırlar

```bash
python -m pytest -q tests/test_g024_tools.py   # 11 passed
python scripts/g024/analiz.py docs/hafta-11/kanit/g-024-random --out docs/hafta-11/g-024 --check
```

Tam test paketi sonucu PR açıklamasındadır. Bu makinedeki tek başarısızlık yukarıdaki pilot denetim testidir. Ortak kayıtlar (README, görev panosu, `deneyler.md`, günlük) entegrasyonda güncellenecek.
