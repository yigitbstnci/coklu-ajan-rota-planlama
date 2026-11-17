# G-019 — Deney çalıştırıcısı ve ham sonuç kayıt altyapısı

İş: [#47](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/47). Taban: `main` `d9c86d5`. Kod commit'i: `5d3968f`.

Bu teslim altyapıdır. 60 koşunun tamamı yürütülmedi. Aşağıdaki PP koşusu tam karşılaştırma deneyi değil, küçük bir doğrulamadır.

## Ne değişti

| Yol | İçerik |
| --- | --- |
| `mapf/experiments/matrix.py` | G-005 matrisi ve G-018 manifest denetimi. `RunSpec` koşu girdisi. |
| `mapf/experiments/execute.py` | Koşuları sırayla `run_scenario` üzerinden yürütür. Ham JSON, `summary.csv` ve `metadata.json` yazar. Ön denetimler ve `verify_output` tutarlılık denetimi burada. |
| `mapf/experiments/environment.py` | Git commit/kirli alan ile OS, CPU, RAM, Python ve paket sürümlerini toplar. Bulunamayan bilgi `None` olur ve `missing` listesine yazılır; tahmin edilmez. |
| `mapf/experiments/summary.py` | G-005 paydalı başarı oranı ve eşleşmiş maliyet karşılaştırması. |
| `scripts/run_experiments.py` | `--dry-run`, koşu, `--verify`, `--summarize`. |
| `tests/test_experiments.py` | 28 test. Gerçek G-018 manifesti yokken biri atlanır. |
| `.gitignore` | `deney-ciktilari/` eklendi; ham çıktılar repoya gelişigüzel girmez. |

`mapf/planners/__init__.py`, `mapf/runner.py` ve senaryo dosyaları değiştirilmedi. Yöntemler ortak `PLANNERS` kaydından alınır.

## Matris ve girdiler

- **Pilot:** `S-001`, `S-001-K` ve `S-002-koridor` × `pp`/`cbs` = 6 koşu. **Ana:** manifestteki 27 senaryo × 2 yöntem = 54 koşu. Toplam 60. S-003-cep matriste yoktur.
- **Koşu kimliği:** `<grup>-<senaryo>-<yöntem>`, örn. `main-warehouse-a08-s33-cbs`. Sıra önce pilot, sonra ana; her senaryoda yöntemler art arda çalışır.
- **Manifest denetimi:** `schema_version: 1` ve zorunlu alanlar aranır. 3×3×3 birleşim eksiksiz ve tekrarsız olmalı. Yol depo içinde ve göreli olmalı, dosya mevcut olmalı. SHA-256 dosya baytlarıyla eşleşmeli. Dosyadaki `id` ve ajan sayısı manifestle uyuşmalı. Herhangi biri bozuksa açık `ExperimentError` verilir.
- **Sabit ayarlar:** Sezgisel Manhattan, PP sırası `id`, süre sınırı 30 sn. Bunlar `--time-limit` ile değiştirilebilir. Her koşunun gerçek seçenekleri ham kayıtta ve metadata'da durur.
- **Senaryo bütünlüğü:** Senaryo yeniden üretilmez veya değiştirilmez. Koşudan önce bütün hash'ler denetlenir. Her koşuda dosya bir kez okunur, hash yeniden denetlenir ve senaryo bu baytlardan kurulur. İki yöntem aynı dosyayı alır. Koşu sırasında dosya değişirse deney `durduruldu` olarak kaydedilir ve hata verilir.

## Kayıtlar

```text
<çıktı>/metadata.json         deney kimliği, durum, UTC başlangıç/bitiş, komut, ortam, manifest yolu+hash,
                              ayarlar ve süre tanımları, planned_runs, completed_runs
<çıktı>/summary.csv           koşu başına bir satır
<çıktı>/runs/<run_id>.json    spec + RunResult.to_dict() (plan, doğrulama, known_unsolvable, stats, info) + süreler
```

- **Süreler:**
  - `planning_time_s` = `planner_result.stats.runtime_s`.
  - `runner_wall_time_s` = `RunResult.wall_time_s`; geçerlilik denetimi, planlama ve doğrulamayı kapsar.
  - `outer_wall_time_s`: Dosya okuma, hash ve ayrıştırma dahil koşunun tamamı.
- **Boş alanlar:** CSV'de `None` boş hücre olarak yazılır, asla 0 olarak yazılmaz. Doğrulanmış plan yoksa SoC ve makespan boştur. PP'nin `high_level_nodes` alanı boştur. Planlayıcı çalışmadıysa planlama süresi boştur.
- **Durumlar:** Altı durum ayrı tutulur. Biçim hatalı JSON da `GECERSIZ_SENARYO` olur; `scenario_errors` alanında `Biçim hatası:` ile ayrılır ve planlayıcı çalıştırılmaz. `known_unsolvable` ayrı sütundur, koşu durumunu değiştirmez.
- **Bağlantı:** CSV'deki `run_id` ve `raw_json` ham dosyayı gösterir. Ham kayıttaki `experiment_id` ve `metadata_file` de metadata'yı gösterir. `--verify` şunları denetler:
  - Üç kaydın koşu listeleri aynı mı?
  - CSV hücreleri ham JSON ile eşleşiyor mu?
  - Ham kayıttaki girdi metadata ile aynı mı?
  - Başarısız koşulara maliyet yazılmış mı?
  - Yöntem eşleri aynı hash'i kullanmış mı?
- **Üzerine yazma:** Çıktı dizini varsa ve boş değilse hata verilir. Ham dosyalar `xb` kipinde açılır; var olan dosya ezilmez. Varsayılan dizin `deney-ciktilari/<UTC zaman>-<grup>` biçimindedir.
- **Eksik planlayıcı:** Seçilen yöntem ortak kayıtta yoksa `Planlayıcı mevcut değil: ...` hatası verilir. Hiçbir koşu başlamaz ve sonuç yazılmaz. CBS bu dalda kayıtlıdır ve ortak kayıt üzerinden kullanılır.
- **Özet:** Başarı oranı COZULDU ÷ geçerli girdili koşulardır. Paydaya zaman aşımı, çözüm bulunamaması, geçersiz çıktı ve hata dahildir; `GECERSIZ_SENARYO` ayrı sayılır. Maliyet karşılaştırması yalnızca seçilen yöntemlerin hepsinin çözdüğü aynı senaryolarda yapılır ve en az iki yöntem ister.

## Doğrulama

Ortam: Windows 11 (10.0.26300), Intel Family 6 Model 154 (20 mantıksal çekirdek, 16,8 GB RAM), CPython 3.14.6, pytest 9.1.1.

```bash
python -m pytest -q tests/test_experiments.py   # 27 passed, 1 skipped (gerçek manifest bu dalda yok)
python -m pytest -q                             # 567 passed, 1 skipped (main'de 540)
python scripts/run_experiments.py --dry-run --group pilot   # 6 koşu
python scripts/run_experiments.py --dry-run                 # main'de manifest yok → açık hata, çıkış 1
```

**Gerçek G-018 manifestiyle kontrol.** [PR #53](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/53) dalındaki `scenarios/generated/` dosyaları `git archive origin/g-018-harita-uretimi scenarios/generated | tar -x` ile geçici olarak çalışma alanına çıkarıldı. Bu dosyalarla:

- `--dry-run` 60 koşu listeledi: pilot 6, main 54, S-003-cep yok. Yöntem eşleri aynı hash'i kullanıyor.
- `test_gercek_g018_manifesti` geçti.

Dosyalar ardından silindi; bu dala eklenmedi. G-018 birleşince bu test otomatik çalışır.

**PP pilot doğrulama koşusu.** Temiz çalışma alanında, commit `5d3968f` (`dirty: false`) üzerinde yapıldı:

```bash
python scripts/run_experiments.py --group pilot --methods pp --out deney-ciktilari/g019-pilot-pp
python scripts/run_experiments.py --verify deney-ciktilari/g019-pilot-pp   # tutarlı
```

| Koşu | Durum | PP durumu | Kanıtlı çözümsüz | SoC | Makespan |
| --- | --- | --- | --- | ---: | ---: |
| `pilot-S-001-pp` | COZULDU | COZULDU | false | 9 | 5 |
| `pilot-S-001-K-pp` | COZULDU | COZULDU | false | 8 | 5 |
| `pilot-S-002-koridor-pp` | COZUM_BULUNAMADI | COZUM_BULUNAMADI | true | — | — |

S-002'de PP'nin gerçek sonucu korundu; etiket ayrı sütunda. Ham çıktılar yerelde `deney-ciktilari/g019-pilot-pp/` altında ve `.gitignore` kapsamında; repoya eklenmedi. Metadata'da tek eksik bilgi `packages.mapf`, çünkü paket kurulu değil, `pythonpath` ile çalışıyor; yerine `mapf_pyproject_version: 0.1.0` kaydedildi. Aynı dizine ikinci çalıştırma `Çıktı dizini zaten var ve boş değil` hatasıyla reddedildi (çıkış 1). Süre değerleri bu makineye özgüdür ve karşılaştırma için kullanılmadı.

`tests/test_experiments.py` şunları denetler:

- **Matris:** 6/54/60 koşu; yöntem eşlerinin aynı hash'i kullanması; G-005 sabit ayarları; pilot grubunun manifest gerektirmemesi.
- **Manifest hataları:** Dokuz bozulma türü ve id uyuşmazlığı.
- **Gerçek PP pilotu:** Yukarıdaki değerler.
- **Sahte planlayıcılar:** Altı durumun ayrı kaydı, başarısız koşuya maliyet yazılmaması, etiketin durumu değiştirmemesi.
- **Planlayıcı kaydı:** CBS kayıttan çıkarılınca açık hata alınıyor ve dizin oluşmuyor. Sahte CBS ortak kayıt üzerinden çağrılıyor.
- **Çıktı ve hash:** Dolu dizin ezilmiyor. Ön hash uyuşmazlığında hata veriliyor. Koşu sırasında değişen dosya deneyi `durduruldu` olarak bitiriyor. Bozulmuş CSV ve eksik ham dosya bulunuyor.
- **Bağlantı ve ortam:** CSV, JSON ve metadata bağlantısı; ortam bilgisinin tahmin edilmemesi.
- **Özet:** Sentetik veriyle payda ve eşleşmiş maliyet.

Sahte planlayıcı ve sentetik özet verileri deney kanıtı değildir.

## Kalan iş ve sınırlar

- **10. hafta:** G-018 birleştikten sonra iki yöntemli gerçek pilot koşusu yapılacak (`--group pilot`, `pp` ve `cbs`). Koşu kaydı `docs/deneyler.md` altında D-... kimliğiyle tutulmalı; o zaman eşleşmiş maliyet karşılaştırması anlam kazanır.
- **11. hafta:** Ana deney koşuları (`--group main`) ve analiz. 30 sn × 54 koşu en kötü durumda yaklaşık 27 dakika sürer. Bu süre ölçülmedi, yalnızca sınırların çarpımıdır.
- **Zaman aşımı:** Süre sınırı planlayıcıların kendi denetimine bağlıdır. Çalıştırıcı ayrı bir süreçle kesme yapmaz; sınırı dinlemeyen bir planlayıcı koşuyu uzatabilir.
- **Ortak kayıtlar:** README, tasarım, görev ve günlük kayıtları entegrasyonda güncellenecek. Ortak arayüz değişmedi.
