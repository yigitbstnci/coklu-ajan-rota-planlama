# G-025 — Depo haritalarında 18 ana koşu, doğrulama ve analiz

İş: [#73](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/73). Sorumlu: Atanmadı. Bu teslim yalnızca depo (`warehouse`) ailesini kapsar. Rastgele (G-024, [PR #77](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/77)) ve darboğaz (G-026) sonuçları burada değildir; bu teslim onların birleşmesini beklemez.

**Araştırma sorusu.** Raf koridorlarının oluşturduğu rota paylaşımı ve ajan sayısı PP/CBS başarısına, süresine ve yol maliyetine nasıl yansıyor?

## Sürüm, ortam ve girdiler

Ortak üretim ortamı G-024 ile aynıdır ve [#72'de sabitlendi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/72#issuecomment-7239294465); #73'teki yorumla bağlantılı.

| Öğe | Değer |
| --- | --- |
| Ortak üretim commit'i | `b5eb4c586efc2745a4117a9495950fcf61d570d3` (main, PR #76). Ayrı, temiz worktree; metadata'da `dirty: false`. |
| Manifest | `scenarios/generated/manifest.json`, SHA-256 `f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5` |
| Makine | Windows 11 (10.0.26300) AMD64, Intel64 Family 6 Model 154 Stepping 3, 20 mantıksal çekirdek, 16 831 594 496 bayt RAM |
| Yazılım | CPython 3.14.6, pytest 9.1.1. `mapf` kurulu paket sürümü eksik (`missing: ["packages.mapf"]`), pyproject sürümü `0.1.0`. |
| Ayarlar | G-005: Manhattan sezgiseli, PP kimlik sırası, yöntem başına 30 s, her senaryo/yöntem için tek ölçüm, sıralı yürütme. |
| Ölçüm zamanı | 2026-11-28 12:46:13Z – 12:46:19Z (UTC). G-024 ölçümü 12:36:14Z – 12:36:15Z arasındaydı; iki ölçüm çakışmadı. |

Pilot koşular (G-020) macOS / Apple M3'te yapılmıştı. Buradaki süreler bu Windows makinesine aittir.

**Harita kuralı.** G-018 manifestindeki yerleşim korundu ve senaryolar yeniden tasarlanmadı:

- 32×32 harita; 10 × 4 = 40 raf, her raf 2 sütun × 6 satır.
- Raflar arası ve çevre koridoru 1 hücre. Kenar payları sol 1, sağ 2, üst 2, alt 3 hücre.
- 480 engel hücresi, gerçek oran `0,46875`. Bu yoğunluk düzenin doğal sonucudur.
- Harita deterministiktir; tohum yalnızca ajan yerleşimini değiştirir.

**Hazırlık kontrolleri** üretim commit'inde G-024 ile ortaktır:

- `generate_scenarios.py --check`: geçti.
- 54 koşuluk ana dry-run: geçti.
- `pytest`: 718 geçti, 1 başarısız. Başarısız olan `tests/test_pilot_audit.py::test_pilot_passes_read_only_without_planners`; bu makinedeki `core.autocrlf=true` ayarından kaynaklanıyor ve planlayıcıları etkilemiyor. Düzeltilmedi; başarılı gösterilmiyor.

## Çalıştırma

[scripts/g025/calistir.py](../../scripts/g025/calistir.py), G-024 çalıştırıcısının bu aileye uyarlanmış kopyasıdır.

- Planlayıcılar, runner, doğrulayıcı ve senaryolar `--prod` üretim checkout'undan yüklenir.
- Programatik matristen yalnızca `map_type == "warehouse"` koşuları seçilir.
- Ortak CLI, şema ve manifest değişmedi.

```bash
python scripts/g025/calistir.py --prod ../coklu-ajan-uretim-b5eb4c5 --dry-run
python scripts/g025/calistir.py --prod ../coklu-ajan-uretim-b5eb4c5 --out docs/hafta-11/kanit/g-025-warehouse
```

- **Dry-run:** [g-025/dry-run.txt](g-025/dry-run.txt). 9 senaryo, 18 koşu, ana matris 54; yöntem eşleri aynı hash'i kullanıyor.
- **Tek deneme:** Çalıştırıcı commit'i `ab34331`, çıkış 0, 18/18 koşu. Konsol çıktısı: [g-025/calistirma.log](g-025/calistirma.log). Başarısız veya yarım deneme yok.
- **Çalıştırıcı bilgisi:** `calistirici.json` içinde araç SHA-256'sı `e8bc0bd7…d9ef` ve tam komut var. Hash, `git show ab34331:scripts/g025/calistir.py` baytlarıyla aynı.
- **`tool_repo_dirty: true`:** Koşu sırasında araç deposunda henüz commit edilmemiş kanıt dizini ile `denetle.py`, `analiz.py` ve test dosyası bulunmasından kaynaklanıyor. Çalıştırıcı ve üretim checkout'u değişmedi.

## Kanıt ve denetim

[docs/hafta-11/kanit/g-025-warehouse/](kanit/g-025-warehouse/) klasöründe `metadata.json`, 18 satırlı `summary.csv`, 18 ham JSON ve `calistirici.json` bulunur. Klasör `.gitattributes` ile satır sonu dönüşümünden muaftır. Hash listesi: [g-025/kanit-hashleri.txt](g-025/kanit-hashleri.txt) (21 dosya).

```bash
python scripts/run_experiments.py --verify docs/hafta-11/kanit/g-025-warehouse
#   metadata, summary.csv ve ham JSON tutarlı
python scripts/g025/denetle.py docs/hafta-11/kanit/g-025-warehouse \
  --production-commit b5eb4c586efc2745a4117a9495950fcf61d570d3 \
  --manifest-sha256 f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5
#   G-025 denetimi geçti: 18/18 kayıt, 18 COZULDU planı yeniden doğrulandı
```

[scripts/g025/denetle.py](../../scripts/g025/denetle.py) depo ailesine özeldir; pilot denetleyicisi kullanılmadı. Mevcut `validate` ile şunları yapar:

- Her COZULDU planını yeniden doğrular. SoC, makespan ve ajan maliyetlerini kalıcı varıştan yeniden hesaplar.
- Başarısız koşuda plan/maliyet olmadığını, durum/etiket ayrımını, sayaçları (PP üst seviye `None`), süreleri, commit/temizlik/manifest bilgisini ve senaryo hash'lerini denetler.

[tests/test_g025_tools.py](../../tests/test_g025_tools.py) (11 test) gerçek kanıtın kopyasında şunları yakaladığını gösterir:

- bozulmuş rota;
- CSV ve JSON'da birlikte değiştirilmiş yanlış maliyet;
- PP üst sayacının 0 yazılması;
- eksik kayıt;
- değişmiş senaryo;
- yanlış commit veya manifest.

Araçlar testte `g025_` önekli benzersiz modül adlarıyla yüklenir; böylece G-024'ün aynı adlı betikleriyle çakışmaz.

## Sonuçlar

Tablolar ve grafikler ham JSON'dan [scripts/g025/analiz.py](../../scripts/g025/analiz.py) ile üretildi; `--check` aynı baytları yeniden üretir. Tüm tablolar: [g-025/sonuclar.md](g-025/sonuclar.md), makinece okunur hâli [sonuclar.json](g-025/sonuclar.json).

| Ajan | Yöntem | Başarı | Zaman aşımı | Medyan planlama (s), n | Medyan SoC | Medyan A* genişletme | Medyan CBS üst düğüm |
| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: |
| 2 | PP | 3/3 | 0 | 0,00021, n=3 | 40 | 40 | uygulanamaz |
| 2 | CBS | 3/3 | 0 | 0,00023, n=3 | 40 | 40 | 0 |
| 4 | PP | 3/3 | 0 | 0,00063, n=3 | 112 | 135 | uygulanamaz |
| 4 | CBS | 3/3 | 0 | 0,00067, n=3 | 112 | 154 | 0 |
| 8 | PP | 3/3 | 0 | 0,0016, n=3 | 161 | 368 | uygulanamaz |
| 8 | CBS | 3/3 | 0 | 0,0033, n=3 | 160 | 810 | 4 |

- **Başarı:** 18/18 koşu bağımsız doğrulanmış `COZULDU`. Payda her grupta 3; geçersiz girdi 0.
- **Maliyet:** 9 eşleşmiş senaryonun 7'sinde SoC aynı. SoC_PP − SoC_CBS farkı `warehouse-a08-s11`'de **+1** (161 / 160), `warehouse-a08-s22`'de **+2** (158 / 156). Makespan farkı her senaryoda 0.
- **Süre:** Medyan 8 ajanda bile milisaniye düzeyinde. Ancak `warehouse-a08-s11`'de CBS'nin planlama süresi **5,79 s**, PP'ninki 0,0021 s. Bu tek koşu medyanı etkilemiyor: 8 ajan CBS süreleri 5,79 / 0,0027 / 0,0033 s. Bu yüzden medyanla birlikte koşu tablosuna da bakılmalı. Bütün süreler 30 s sınırının altında.

![Başarı oranı](g-025/basari.svg)

![Başarılı koşuların planlama süresi medyanı](g-025/sure.svg)

![Ortak çözümlerde SoC farkı](g-025/soc-farki.svg)

## Başarısızlık sınıflaması ve vakalar

**Başarısız koşu yok.** Hiç `ZAMAN_ASIMI`, `COZUM_BULUNAMADI`, `GECERSIZ_CIKTI`, `HATA` veya `GECERSIZ_SENARYO` gözlenmedi. Aşağıda yöntemlerin farklı davrandığı iki başarılı örnek inceleniyor. Değerler teslim edilen ham kayıtlardan hesaplandı; ek koşu yapılmadı.

**Vaka 1 — `warehouse-a08-s11`: 1 adımlık kazanç için uzun CBS araması.**

- Tek ajanlı en kısa yolların toplamı 154. İki yöntemde de ajan 6 kendi en kısa yoluna göre 6 adım gecikiyor ve iki plandaki rotası aynı.
- **Fark ajan 3 ile ajan 7 arasında.** PP'de ajan 3, `(8,31)`'den çıkıp `t=1`'de `(8,30)`'a giriyor. Bu hücre, `(7,30)`'dan başlayan ajan 7'nin en kısa yolundaki ilk adım. Kanıt: PP'deki ajan 3 rotası ile CBS'deki ajan 7 rotası `t=1`'de bu hücrede çakışır.
- **PP:** Ajan 7 daha düşük öncelikli olduğu için `t=1`'de bekliyor (+1).
- **CBS:** Ajan 3'ü aynı uzunluktaki `(7,31)→(7,30)` yolundan, ajan 7 hücreyi boşalttıktan sonra geçiriyor; ajan 3'ün maliyeti değişmiyor. Sonuç SoC 160 / 161.
- **Maliyet:** CBS bu kazanç için 2 458 üst seviye dallanma, 4 917 üretilen düğüm ve 4 924 A* çağrısında 1 891 343 genişletme yaptı; süre 5,79 s. PP 8 çağrıda 582 genişletme yaptı; süre 0,0021 s.
- **Yorum sınırı:** Bu kadar dallanmanın nedenini kayıtlardan kesin olarak ayıramıyoruz. Gözlenen şu: Ajan 6'nın kaçınılmaz 6 adımlık gecikmesi iki yöntemde aynı, CBS ise çözüm bulmak için çok sayıda kısıt düğümü açtı. Ek tanılama koşusu yapılmadı.

**Vaka 2 — `warehouse-a08-s22`: 1 hücrelik koridorda karşılıklı geçiş.**

- Ajan 0 `(7,8)`'den `(27,14)`'e, ajan 4 `(24,10)`'dan `(9,10)`'a gidiyor. İkisinin rotası `y=8` yatay koridorunda ters yönde kesişiyor.
- PP'deki ajan 0 rotası ile CBS'deki ajan 4 rotası `t=10`'da `(16,8)↔(17,8)` kenarında karşılıklı geçiş (edge) çatışması verir. 1 hücrelik koridorda iki ajan yan yana geçemez.
- **PP:** Kimlik sırasıyla ajan 0'ı önce planlar; ajan 4 gecikir (+4).
- **CBS:** Ajan 0'ı 2 adım geciktirir; ajan 4 en kısa yolunu kullanır. Sonuç SoC 156 / 158; makespan ikisinde de 41.
- **Maliyet:** CBS 4 üst seviye dallanma ve 16 A* çağrısında 677 genişletme yaptı; süre 0,0027 s. PP 0,0013 s sürdü.
- Bu, raf koridorlarının rota paylaşımını zorunlu kılmasının doğrudan bir örneğidir.

Her iki fark da PP'nin sabit önceliğinin beklenen davranışıdır; uygulama kusuru değildir. Bütün planlar bağımsız doğrulamadan geçti.

## Kısa rapor bölümü (depo haritaları)

**Bu düzende sorunun anlamı.** Depo haritasında serbest alanın büyük kısmı 1 hücre genişliğindeki koridorlardan oluşur. Ajanlar aynı koridorları paylaşmak zorunda kalır. Ters yönlü iki ajan bir koridorda karşılaşınca biri beklemeli ya da dolaşmalıdır.

**Yöntem ve koşullar.**

- 9 senaryo: 2/4/8 ajan × 11/22/33 tohum. Harita sabit, tohum yalnızca başlangıç ve hedefleri değiştirir.
- Her senaryoda PP (kimlik sırası) ve CBS çalıştırıldı.
- Ortak ayarlar: Manhattan sezgiseli, 30 s sınır, tek makinede sırayla tek ölçüm.
- Bütün planlar bağımsız doğrulandı ve maliyetler yeniden hesaplandı.

**Sonuçlar.**

- **Başarı:** İki yöntem de her ajan sayısında 3/3 başarılı.
- **Maliyet:** 2 ve 4 ajanda SoC her senaryoda aynı. 8 ajanda 3 senaryonun 2'sinde CBS 1 ve 2 adım daha düşük SoC buldu; makespan değişmedi.
- **Süre:** Medyan planlama süresi PP'de 0,00021 s'den 0,0016 s'ye, CBS'de 0,00023 s'den 0,0033 s'ye çıktı. CBS üst seviye dallanması yalnızca 8 ajanda görüldü.
- **Yayılım:** Tek bir 8 ajanlı senaryoda CBS 5,79 s ve 2 458 dallanma harcadı. CBS'nin süresi bu ailede senaryoya göre üç mertebeden fazla değişti.

**Açıklama.** Gözlenen maliyet farklarının ikisi de ham rotalarda, koridor paylaşımından doğan çatışmalarla gösterildi:

- bir başlangıç hücresi çıkışında köşe çatışması (vaka 1);
- 1 hücrelik koridorda karşılıklı geçiş (vaka 2).

PP bu çatışmaların bedelini sabit sıra yüzünden düşük öncelikli ajana yüklüyor. CBS daha ucuz dağılımı bulabiliyor, ancak arama maliyeti bazı senaryolarda çok büyüyebiliyor.

**Sınırlamalar.**

- Her ajan sayısında yalnızca 3 tohum ve tek zaman ölçümü var. Bu nedenle genel üstünlük veya istatistiksel anlamlılık iddia edilmiyor.
- CBS'nin 5,79 s'lik koşusu tek bir örnektir. Bunun düzenden mi yoksa bu yerleşime özgü bir durumdan mı kaynaklandığı ayrıştırılmadı.
- Süreler tek makineye özgüdür; milisaniye düzeyindeki değerler işletim sistemi gürültüsüne duyarlıdır.
- Hiç başarısızlık olmadığından bu ailede başarı oranı yöntemleri ayırt etmiyor.
- Depo düzeninin yüksek doğal engel yoğunluğu (%46,9) ile koridor yapısının etkisi ayrıştırılmadı. Sonuçlar düzenin bütünü için geçerlidir.
- Ailelerin karşılaştırılması G-027'nin kapsamındadır.

## G-027'ye devir

- **Üretim commit'i:** `b5eb4c586efc2745a4117a9495950fcf61d570d3`. **Manifest:** `f32458c5…49f5`.
- **Teslim commit'i:** Bu dosyayı içeren PR'ın son commit'i; birleşmeden sonra görev kaydına yazılmalı.
- **Kanıt kümesi:** `docs/hafta-11/kanit/g-025-warehouse/`, 21 dosya. Hash listesi [g-025/kanit-hashleri.txt](g-025/kanit-hashleri.txt).
- **Tablo ve grafikler:** `docs/hafta-11/g-025/`. Yeniden üretim için `python scripts/g025/analiz.py docs/hafta-11/kanit/g-025-warehouse --out docs/hafta-11/g-025 --check`.
- **Rapor bölümü:** Bu dosyanın "Kısa rapor bölümü" kısmı.

G-027'nin kapanması bu işin kapanma koşulu değildir.

## Doğrulama ve kalan sınırlar

```bash
python -m pytest -q tests/test_g025_tools.py   # 11 passed
python scripts/g025/analiz.py docs/hafta-11/kanit/g-025-warehouse --out docs/hafta-11/g-025 --check
```

Tam test paketi sonucu PR açıklamasındadır.

- **`.gitattributes`:** Bu PR ve G-024 PR'ı dosyaya aynı yerden satır ekliyor; ikisi birleşirken basit bir birleştirme çakışması çıkabilir. Çözümü, iki satır grubunun da korunmasıdır.
- **Ortak kayıtlar:** README, görev panosu, `deneyler.md` ve günlük entegrasyonda güncellenecek.
