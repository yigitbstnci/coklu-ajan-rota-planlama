# Deney Kayıtları

Altı koşuluk iki yöntemli pilotun üretim ve ham kayıt teslimi [D-002](#d-002--g-020-altı-koşuluk-pilot-teslimi) ile mevcut. [Bağımsız G-022 denetimi](hafta-10/g-022-pilot-denetimi.md) ve [G-023 değerlendirmesi](#d-003--g-023-pilot-değerlendirmesi-ve-ana-deney-hazırlığı) kabul edildi; 10. hafta tamamlandı. 54 ana karşılaştırma koşusu henüz yürütülmedi. Bu belge planlanan ve gerçekleşen koşuları ayrı izler.

## Güncel protokol

[PR #23](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/23) ile alınan [G-005 deney planı](hafta-06/g-005-deney-plani.md), matris, sabit ayarlar, tekrar üretim bilgileri ve raporlamanın asıl kaydıdır. Plan **6 pilot + 54 ana = 60 koşu** içerir. Manhattan sezgiseli ve PP için ajan kimliği sırası sabittir. BFS ve diğer sıralar ek deney kapsamındadır. S-003-cep [G-007 araştırma örneği](hafta-06/g-007-algoritmalar.md) olarak kalır.

[Ortak tasarım](tasarim.md#koşu-sonucu-ve-ölçümler) koşu durumu, ayrı senaryo bilgisi ve sayaç sözleşmesini tanımlar. S-001 için **SoC 9, makespan 5** el hesabıdır. Gerçek pilot D-002'de kayıtlıdır; ana deneyler yürütüldükten sonra ayrı deney kaydıyla eklenecek.

G-016'nın 60 sabit tohumlu küçük senaryo taraması ve G-017'nin referans çözücü karşılaştırmaları algoritma doğrulamasıdır; G-005'in 60 koşuluk deney matrisi değildir. Tekrar komutları ve kapsam [PP teslim notunda](hafta-09/g-016-pp-dogrulama.md), [CBS teslim notunda](hafta-09/g-017-cbs-ilk-surum.md) ve [entegrasyon kanıtında](is-takibi.md#9-hafta--ilk-entegrasyon-kanıtı). Bu sonuçlardan performans karşılaştırması çıkarılmadı.

## Deney şablonu

- Kimlik, tarih ve yapan kişi: D-...
- Araştırma sorusu / hipotez:
- İlgili görev ve kararlar:
- Kod sürümü: Git varsa commit kimliği ve kaydedilmemiş değişiklikler; yoksa kullanılan kaynak sürümünü ayırt eden kayıt.
- Ortam: İşletim sistemi, işlemci, RAM, Python ve kullanılan paket sürümleri.
- Yöntemler ve ayarları: Öncelik sırası, sezgisel, kısıt/çatışma seçimi, zaman/arama sınırı.
- Senaryolar: Harita dosyası veya üretici sürümü, boyut, düzen, engel oranı, ajan sayısı, başlangıç/hedefler, tohumlar ve tekrar sayısı.
- Yeniden çalıştırma: Gerçekten kullanılan komut ve yapılandırma dosyası.
- Ham sonuç konumu: Proje içindeki gerçek dosya yolu veya erişilebilir kaynak.
- Doğrulama: Rota geçerliliği, çatışma kontrolleri ve varsa başarısız örnek.
- Sonuçlar: Başarı oranı, süre, düğüm sayısı, toplam yol maliyeti; birimler ve özetleme yöntemi.
- Başarısızlıklar ve yorum: Gözlem ile çıkarımı ayır; dayanağı olmayan neden belirtme.
- Sonraki adım:

## Gerçekleştirilen deneyler

D-001, G-019 kayıt altyapısının küçük PP doğrulamasıdır. D-002, sonraki altı koşuluk gerçek pilot teslimidir; eski ve yeni sonuçlar aynı kabul kümesinde karıştırılmaz.

### D-001 — G-019 PP kayıt altyapısı doğrulaması

- **Tarih ve yapan:** 18 Kasım 2026, Yiğit'in inceleme komutuyla Codex. Amaç PP koşularının ortak runner üzerinden çalışmasını ve JSON/CSV/metadata kayıtlarının aynı sonucu taşımasını doğrulamak; yöntemlerin performansını karşılaştırmak değil.
- **Görev/karar:** G-019 / #47; G-005 durum, süre ve metrik protokolü; K-009. Kod: temiz `main` commit `a99739c8ec750a5bf9a48558b9ad4e921370858f`, kirli alan `false`. PP ve ortak A* bu commit'in sürümüdür.
- **Ortam:** macOS 27.2.1 arm64, Apple M3, 8 mantıksal çekirdek, 17.179.869.184 bayt RAM (16 GiB), CPython 3.13.0, pytest 9.2.0. `mapf` kurulu paket olarak bulunamadı; metadata `packages.mapf: null`, `missing: ["packages.mapf"]` ve pyproject sürümü `0.1.0` kaydetti. Eksik bilgi tahmin edilmedi.
- **Ayarlar:** Yalnızca PP, Manhattan sezgiseli, ajan kimliği sırası, koşu başına 30 saniye; tek makinede sırayla. Her senaryo bir kez çalıştı. Üç elle hazırlanmış pilot dosyası kullanıldı; yeni rastgele üretim veya tohum yok. Harita/başlangıç/hedefler aşağıdaki sürümlü dosyalardadır; tam SHA-256 değerleri her ham kaydın `spec` alanında ve CSV'de tutulur.

| Senaryo | Kaynak (depo kökünden) | Durum | SoC | Makespan | `known_unsolvable` |
| --- | --- | --- | ---: | ---: | --- |
| S-001 | `scenarios/S-001.json` | COZULDU | 9 | 5 | false |
| S-001-K | `scenarios/S-001-K.json` | COZULDU | 8 | 5 | false |
| S-002-koridor | `scenarios/S-002-koridor.json` | COZUM_BULUNAMADI | boş | boş | true |

Depo kökünde pytest kurulu aynı yorumlayıcıyla kullanılan komutlar (`python`, bu koşuda `/tmp/mapf-review-venv-20261116/bin/python`):

```sh
python scripts/run_experiments.py --group pilot --methods pp --out deney-ciktilari/g019-kabul-20261118-pp
python scripts/run_experiments.py --verify deney-ciktilari/g019-kabul-20261118-pp
```

- **Ham sonuç:** Yerelde depo kökünde `deney-ciktilari/g019-kabul-20261118-pp/`: `metadata.json`, `summary.csv`, `runs/pilot-S-001-pp.json`, `runs/pilot-S-001-K-pp.json`, `runs/pilot-S-002-koridor-pp.json`. Dizin Git tarafından yok sayılır; ham dosyalar bu kabul kaydıyla birlikte yerelde saklandı, ekip klonuna otomatik gelmez. Yeniden üretimde yeni/boş çıktı dizini kullanılmalı.
- **Doğrulama:** `--verify` tutarlı sonucu verdi. İki başarılı ham plan ayrıca bağımsız `validate` ile tekrar denetlendi; maliyetler eşleşti. S-002'nin koşu durumu PP'nin gerçek sonucu olarak kaldı, etiketten türetilmedi. Plan/maliyet alanları boş, bütün PP üst seviye sayaçları CSV'de boştu. Planlama süresi `stats.runtime_s` ile aynı; runner ve dış süreler ayrı kaydedildi.
- **Üzerine yazmama:** İlk komut aynı dizinle tekrar denendi; çıkış 1 ve dolu dizin hatası alındı. Önceki beş dosyanın baytları değişmedi. Bu reddedilen deneme ek deney koşusu değildir.
- **Sonuç/sınır:** Üç geçerli girdinin ikisi doğrulanmış çözüldü, biri çözüm bulunamadı; oran 2/3, geçersiz girdi ve timeout yok. Bu üçlü bir genel başarı/performans tahmini değildir. CBS bu kayıtta koşturulmadı; eşleşmiş maliyet karşılaştırması yok. Süreler ham dosyalarda saniye cinsindedir ve makineye özgüdür. Tam iki yöntemli pilot 10., ana deney 11. hafta kapsamında kalır.

### D-002 — G-020 altı koşuluk pilot teslimi

- **Üretim ve sürüm:** `yigitbstnci` hesabından [PR #61](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/61) ile teslim edildi; Codex 20 Kasım 2026'da kullanıcı komutuyla kabul incelemesini yaptı. Nihai koşular Türkiye saatiyle 20 Kasım'da, metadata'da `2026-11-19T21:13:23Z`–`21:13:53Z` aralığında üretildi. Temiz üretim commit'i `9fe729f5ce6263cc136525b94fbc0d03faa3d3fe` (`dirty: false`), önce kabul edilen G-021 / #62 sürümüdür. Teslim commit'i `e6049c3`, main birleşmesi `c85d565`.
- **Amaç ve koşullar:** G-020 / #56, G-005 ve K-009 kapsamında aynı üç pilotu PP ve CBS ile birer kez, aynı makinede sırayla çalıştırıp tam ham kayıt teslim etmek. Manhattan, PP `id`, her koşuda 30 saniye. Üç elle hazırlanmış senaryo, üretim commit'indeki harita/başlangıç/hedeflerle kullanıldı; tohum yok. Ortam macOS 27.2.1 arm64, Apple M3, 16 GiB RAM, CPython 3.13.0 ve pytest 9.2.0; `packages.mapf` eksik, pyproject sürümü 0.1.0 olarak açıkça kayıtlı. [Ortam, gerçek komutlar ve altı koşunun dökümü](hafta-10/g-020-iki-yontemli-pilot.md).
- **Ham sonuç:** Ekipçe erişilebilir [kanıt dizini](hafta-10/kanit/g-020-pilot/), [metadata](hafta-10/kanit/g-020-pilot/metadata.json), [CSV](hafta-10/kanit/g-020-pilot/summary.csv) ve [altı JSON](hafta-10/kanit/g-020-pilot/runs/). Üç senaryo yolu/hash'i her koşu girdisine bağlı. Orijinal `/tmp/mapf-g021-cbs/deney-ciktilari/g020-pilot-01/` ile teslimdeki sekiz dosya bayt bayt eşleşti; iki dizinde de `python scripts/run_experiments.py --verify DIZIN` geçti. Teslimde 6 planlanan, 6 tamamlanan koşu, 6 CSV satırı ve 6 ham JSON var.
- **Temel sonuç/kabul:** S-001 iki yöntemde SoC 9 / makespan 5; S-001-K iki yöntemde 8 / 5. Koridorda PP `COZUM_BULUNAMADI`, CBS `ZAMAN_ASIMI` verdi; plan/maliyet boş ve `known_unsolvable: true` ayrı korundu. Dört başarılı ham plan `validate` ile kontrol edildi; girdi hash'leri üretim commit'inden yeniden hesaplandı. Planlama, runner ve dış süreler ayrı; CBS koridor planlama süresi 30,00000837 saniye. Ayrıntılı süre ve sayaçlar ham kayıtlardadır.
- **Olaylar ve sınır:** Nihai kümenin ilk denemede tamamlandığı teslimde kayıtlı; prova ve eski D-001 korunuyor. Kabul incelemesinde yeni pilot koşturulmadı ve ham sonuçlar değiştirilmedi. Bu kayıt G-020 üretim/teslim kabulüdür; bağımsız G-022 denetimi ve G-023 yorumlama/ana deney hazırlığı açık kalır. [G-022 veri devri](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/59#issuecomment-7022438816) üretim ve teslim commit'lerini sabitler. Bu küçük pilotla genel performans sonucu çıkarılmadı; ana 54 koşu yapılmadı.
- **G-022 denetim teslimi (20 Kasım 2026).** Altı kayıt ve dört ham rota, G-020'nin sabitlenmiş teslim ve üretim sürümleri kullanılarak yeniden denetlendi. Ham kanıtların SHA-256 değerleri, kalıcı varış hesabı, süre/sayaç kontrolleri ve gerçek komut çıktıları [denetim raporunda](hafta-10/g-022-pilot-denetimi.md). Denetim mevcut ham kayıtları okudu. [PR #64](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/64) inceleme bekliyor.
- **G-022 kabulü (20 Kasım 2026).** `16d37b2` sürümü kullanıcı komutuyla Codex tarafından incelenip `76e1b60` ile main'e alındı; #59 kapandı. 719 test ve iki Git commit'ine sabitlenen gerçek denetim geçti. Asıl sekiz kanıt dosyası değiştirilmedi, yeni deney üretilmedi. [Kabul kanıtı](is-takibi.md#10-hafta--g-022-denetim-teslimi) teslimdeki inceleme bekliyor durumunun yerini alır. G-023'ün performans yorumu/ana deney hazırlığı açık kalır; bu teknik denetim bağımsız insan PR onayı değildir.

### D-003 — G-023 pilot değerlendirmesi ve ana deney hazırlığı

- **Tarih, katkı ve amaç.** 20 Kasım 2026, kullanıcının #60 talebiyle Codex. Kabul edilmiş D-002 pilotunu yorumlamak ve ana deney girdileri/matrisini yürütmeye hazırlamak. [Teslim raporu](hafta-10/g-023-pilot-degerlendirme.md), [PR #66](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/66).
- **Sürümler ve ortam.** Hazırlık kontrolleri temiz `76e1b6085206566320d566f05ce3424f260e68a1` üzerinde yapıldı. Pilotun üretimi `9fe729f`, teslimi `e6049c3`, G-022 kabulü PR #64. macOS 27.2.1 arm64, Apple M3, 8 mantıksal çekirdek, 16 GiB RAM, CPython 3.13.0 ve pytest 9.2.0. Tam kimlikler ve gerçek komut çıktıları raporda.
- **Koşullar ve sonuç.** G-005 Manhattan, PP `id`, sırayla yürütme ve 30 s protokolü korundu. 27 dosyanın tekrar üretimi bayt bayt eşleşti. 54 benzersiz ana koşunun 27 tam hash/yol çifti ve bütün ayarları doğrulandı. 120 mevcut üretim/deney testi geçti.
- **Pilot yorumu.** İki yöntemde de başarı 2/3 geçerli girdili koşu. Ortak çözülen iki senaryoda SoC farkı 0. S-002'nin kanıtlı çözümsüzlük etiketi, PP'nin çözüm bulamaması ve CBS'nin zaman aşımından ayrı tutuldu. Altı satırlık tablo, başarılı süre medyanlarının örnek/timeout sayıları ve yorum sınırları asıl raporda.
- **Geçiş.** Açık teknik engel gözlenmedi. G-023 PR kabulü bekleniyor. Ana deney yürütmesinde temiz commit sabitleme, yeni çıktı dizini, hata/tekrar kaydı ve ham sonuç teslimi rapordaki kontrol listesiyle izlenecek.
- **Kabul (20 Kasım 2026).** `e4071e3` teslimi kullanıcı komutuyla incelenip `aa2d42a` ile main'e alındı; #60 kapandı. 120 ilgili test, 27 senaryo/54 koşu hazırlığı ve raporun altı ham satırla sayısal eşleşmesi yeniden doğrulandı. Ekip anlatımının doğrudan kullanıcı teyidi ve ek not istemediği de kontrol edildi. [Kabul/hafta kapanışı](is-takibi.md#10-hafta-kapanışı), önceki inceleme bekliyor durumunun yerini alır. Bu işlem yeni deney sonucu üretmez; 54 ana koşu henüz çalıştırılmadı.

#### 24 Kasım 2026 — hazırlığın yeniden kontrolü

- **Amaç/katkı:** Yiğit'in 10. haftayı kontrol edip 11. haftaya hazırlanma talebiyle Codex. Yeni performans deneyi yapılmadı; D-002 ham kayıtları korunarak D-003 hazırlığı tekrar kontrol edildi.
- **Sürüm/ortam:** Temiz main `48df685eb8f84799922d0f7cf226fdf3775c3435`, `dirty: false`, macOS 27.2.1 arm64, Apple M3, 8 mantıksal çekirdek, 17.179.869.184 bayt RAM. Bu kontrolün yeni `.venv` ortamı CPython **3.13.2**, pytest 9.2.0; önceki pilotun CPython 3.13.0 kaydı değiştirilmedi. `packages.mapf: null`, pyproject 0.1.0; eksik alan tahmin edilmedi. Eski geçici ortamda pytest bulunmadığı için `.venv` oluşturulup pytest kuruldu.
- **Komutlar (depo kökü):** Aşağıda `python`, `.venv/bin/python` yorumlayıcısıdır. Üretici, verify ve denetim önce mevcut geçici yorumlayıcıyla da geçti; test ortamı hazırlandıktan sonra aynı salt okunur kontroller yeni ortamla tekrarlandı.

```sh
python -m pytest -q -s
python scripts/generate_scenarios.py --check
python scripts/run_experiments.py --dry-run --group main --methods pp cbs --time-limit 30
python scripts/run_experiments.py --verify docs/hafta-10/kanit/g-020-pilot
python scripts/audit_pilot.py docs/hafta-10/kanit/g-020-pilot \
  --production-commit 9fe729f5ce6263cc136525b94fbc0d03faa3d3fe \
  --delivery-commit e6049c3f16278d20e66eb27435e69f9d874bf3c6
```

- **Gerçek sonuç:** Tam test paketi `719 passed in 5.76s`, atlanan yok. Üretici 1.0.0 ile 27 senaryo/manifest yeniden üretimde bayt bayt eşleşti. Dry-run 54 benzersiz ana koşu verdi; G-023'teki salt okunur tam SHA-256/yol/seçenek doğrulaması 27/27 PP/CBS çifti, Manhattan, PP `id` ve 30 s ayarını yeniden doğruladı. Manifest SHA-256 `f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5` değişmedi.
- **Pilot denetimi:** Metadata/CSV/JSON tutarlı; üretim/teslim commit'lerine sabitlenen denetimde 6/6 koşu, 4/4 rota ve 8/8 dosya eşleşti. S-001 9/5, S-001-K 8/5; koridor PP `COZUM_BULUNAMADI`, CBS `ZAMAN_ASIMI`, plan/maliyet boş ve ayrı çözümsüzlük etiketi korundu. Yeniden üretim veya denetim asıl kanıtı değiştirmedi.
- **Geçiş/sınır:** 10. hafta kapanışını geri alacak veya 11. haftaya geçişi engelleyecek teknik bulgu yok. 54 gerçek ana koşu, yeni sonuç tablosu/grafiği ve 11. hafta ekip anlatımı henüz yapılmadı. Yeni görev planı bu kontrolün kapsamı değildir; burada yeni deney kimliği veya sonuç uydurulmadı.


## D-004 — 11. hafta ana deney teslimlerinin kabulü

- **Üretim:** `b5eb4c586efc2745a4117a9495950fcf61d570d3`, metadata'da temiz checkout. Manifest SHA-256 `f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5`. Ortam ilk ölçüm öncesinde [#72 yorumunda](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/72#issuecomment-7239294465) sabitlendi.
- **Koşullar:** 32×32; 2/4/8 ajan; tohum 11/22/33; PP kimlik sırası, Manhattan; yöntem başına 30 s, tek ölçüm. Rastgele %20, depo 2×6 raf/1 hücre koridor, darboğaz tek geçit/0 bekleme cebi. 54 kaydın senaryo hashleri üretim Git nesneleriyle eşleşti. Pilot ana kümeye katılmadı.
- **Makine:** Windows 11 / Intel Family 6 Model 154 / 20 mantıksal çekirdek / 16 831 594 496 bayt RAM; CPython 3.14.6, pytest 9.1.1; kurulu mapf paket sürümü eksik, pyproject 0.1.0. Metadata üç ailede aynı. 28 Kasım UTC ölçüm aralıkları sırasıyla 12:36:14–15, 12:46:13–19, 12:51:28–12:52:33; çakışma yok.

| Teslim | Sabit kanıt sürümü | Sonuç ve rapor |
| --- | --- | --- |
| G-024 / PR #77 | `e464942` | 18/18 geçerli çözüm; [rapor](hafta-11/g-024-rastgele-ana-deney.md), [ham kayıt](hafta-11/kanit/g-024-random/), [21 dosya hash listesi](hafta-11/g-024/kanit-hashleri.txt) |
| G-025 / PR #78 | `df9c658` | 18/18 geçerli çözüm; [rapor](hafta-11/g-025-depo-ana-deney.md), [ham kayıt](hafta-11/kanit/g-025-warehouse/), [21 dosya hash listesi](hafta-11/g-025/kanit-hashleri.txt) |
| G-026 / PR #79 | `c4e8abb` | 16/18 geçerli çözüm, CBS 8 ajan/tohum 11 ve 22 zaman aşımı; [rapor](hafta-11/g-026-darbogaz-ana-deney.md), [ham kayıt](hafta-11/kanit/g-026-bottleneck/), [21 dosya hash listesi](hafta-11/g-026/kanit-hashleri.txt) |

**29 Kasım kabul doğrulaması (Agents):** Üç ailenin `run_experiments.py --verify`, aileye özel `denetle.py --production-commit … --manifest-sha256 …` ve `analiz.py … --check` kontrolleri geçti. 54/54 kayıt, 52/52 başarılı rota ve maliyet; başarısız iki kayıtta boş plan/maliyet; 63/63 kanıt dosyası hash'i doğrulandı. Çalıştırıcı hashleri kayıtlı araç commit'lerindeki Git baytlarıyla aynı. Durum/başarı paydaları, eşleşmiş maliyet farkları ve medyanlar yeniden hesaplandı. Altı vakanın tek ajanlı alt sınırları ayrı BFS hesabıyla, rota farkları ham planlarla kontrol edildi. Dokuz grafik görüntülenerek okundu.

Tekil PR ağaçlarında 730 / 730 / 731 test; üç teslimin birleşik `1da4758` ağacında 753 test geçti (macOS, CPython 3.13 / pytest 9.2). Bundan sonraki farklar yalnızca iki rapor düzeltmesi ve ortak kabul kayıtlarıdır. Üretimde bildirilen Windows pilot denetim testi başarısızlığı korunur; bu incelemede Windows ortamı tekrar kurulmadı. macOS'ta `core.autocrlf=true` ile ilgili tek test de geçti; Windows kök neden açıklaması katkı sahibinin bildirimi olarak değerlendirilir, bağımsız doğrulanmış değildir.

G-024'te 4 ajan PP medyanının rapor yazımı 0,00087 s olarak düzeltildi. G-026'da zaman aşımından kesin 'kod kusuru yok' sonucu çıkarılması ve çatışmanın her senaryoda kaçınılmaz olduğu genellemesi kaldırıldı. Ham ölçümler, planlayıcılar ve protokol değiştirilmedi; yeni zaman ölçümü yapılmadı. İlk başarısız G-024 başlatma denemesi ve gerekçesi teslim raporunda korunur.

G-027 bu değişmez kanıtları kullanarak çapraz karşılaştırma ve rapor taslağını teslim edecek; ekip anlatımı ayrıca teyit edilecek. İki zaman aşımı çözümsüzlük kanıtı değildir: PP aynı senaryolarda geçerli plan bulmuştur.


## D-005 — G-027 çapraz analiz kabulü

- Tarih/katkı: 2026-12-02; berkay-yalcinn'in G-027/#75 teslimi, Yiğit'in komutuyla Agents tarafından incelendi. İlk teslim `6af82faafab224ff71ce29e1cb83519f69b5cee7`, taban `4904139`. Sonraki inceleme düzeltmeleri aynı [PR #80](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/80) üzerinden teslim edilir.
- Kaynaklar: D-004'teki üç sabit aile teslimi/üretim sürümü ve ortamı korunur. Yeni ana koşu yapılmadı. [Rapor](hafta-11/g-027-rapor-taslagi.md), [envanter](hafta-11/g-027/envanter.json), [54 izlenebilir satır](hafta-11/g-027/satirlar.csv) ve [sayısal tablolar](hafta-11/g-027/sonuclar.md) asıl kayıtlardır.
- Gerçek doğrulama: `python -m pytest -q` ilk teslimde 770, inceleme düzeltmelerinden sonra **773 passed**; `python scripts/g027/capraz.py --out docs/hafta-11/g-027 --check` başarılı. 63/63 kaynak dosya sabit Git nesneleriyle, 54/54 koşu kapsam/ortam/sözleşmeyle, 52/52 rota/maliyet bağımsız doğrulayıcıyla eşleşti. Üç aile kontrol hücresi ve çizim verileri test edildi; üç SVG görüntülenerek kontrol edildi. Türetilmiş dosyalar bayt bayt aynı kaldı.
- İnceleme ortamı: macOS 27.2.1 arm64, CPython 3.13.2, pytest 9.2.0. Katkı sahibinin Windows'ta bildirdiği pilot testi başarısızlığı başarılı sayılmadı; Windows yeniden çalıştırılmadı.
- Düzeltmeler: Boş başarılı/eşleşmiş örneklerde süre ve SoC grafikleri açık eksik-veri etiketi üretir; eksik/bozuk kanıt bulgusunda `build` türetilmiş veri üretmeden döner. Üç regresyon testi eklendi. Gerçek ham ölçümler, algoritmalar ve senaryolar değişmedi.
- Sonuç: PP 27/27, CBS 25/27; iki CBS darboğaz/8 ajan zaman aşımı başarı paydasında. 25 maliyet eşleşmesinin 19'u eşit, 6'sında CBS daha ucuz. Zaman aşımı çözümsüzlük değildir. Üç tohum, tek ölçüm ve düzen/yoğunluk karışıklığı nedeniyle evrensel üstünlük iddiası yok.
- Kapanış: [K-013](kararlar.md#k-013--11-hafta-anlatım-belgesi) uyarınca anlatım belgesi teslim edildi; gerçek toplantı teyidi artık bu haftanın kapanış koşulu değildir. PR #80 entegrasyonu ile teknik kabul ve hafta kapanışı tamamlanır.

## D-006 — CBS çatışma önceliği

13 Aralık 2026, G-028. Amaç, maliyeti koruyarak 30 saniyede çözülen senaryo sayısını artırmak. [K-014](kararlar.md#k-014--g-028-cbs-çatışma-seçimi) ve [yöntem](tasarim.md#g-028--cbs-seçenekleri). Bu ek deney D-005'in tarihsel sonuçlarını değiştirmez.

- Temiz üretim commit'i `bf6f4e455c7b2257b22d98de77983a2c80817017`, macOS 27.2.1 arm64, Apple M3, 16 GiB RAM, CPython 3.13.2, yalnız standart kütüphane. [Ortam](g-028/metadata.json) ve [135 ham kayıt, sayaç ve rotalar](g-028/runs.jsonl).
- G-005 ana kümesi, üretici 1.0.0. 32×32 rastgele (%20), depo ve darboğaz × 2/4/8 ajan × 11/22/33 tohumları. Başlangıç ve hedefler [senaryo dosyalarında](../scenarios/generated), dosya adı satırdaki scenario + .json. Her girdi özeti D-005 ile eşleşti.
- Depo kökünde `python scripts/generate_scenarios.py --check` ve `python -m scripts.compare_cbs deney-ciktilari/g028` çalıştırıldı. Yeni ölçüm için boşta bir dizin adı seç. Beş varyant tek makinede sıralı, senaryodan senaryoya başlangıç sırası döndürülerek birer kez ölçüldü. Çıktılar docs/g-028 altına kopyalandı. PR sürümünde `python -m scripts.audit_cbs docs/g-028` girdi özetlerini, kapsama ve durumları, 131 çözümün rotalarını, maliyetlerini ve ortak SoC eşitliğini tekrar kontrol eder. Son sütunları senaryo başına SoC/saniye/dallanma olarak okuruz.

| CBS seçeneği | Çözülen | Başarılı süre medyanı (ms) | Ortak 25 toplam süre (s) | Ortak 25 dallanma |
|---|---:|---:|---:|---:|
| first | 25/27 | 0,940 | 6,9949 | 3409 |
| first-cache | 25/27 | 0,840 | 0,8338 | 3409 |
| cardinal | 27/27 | 1,080 | 0,5203 | 354 |
| cardinal-bypass | 27/27 | 1,070 | 0,5044 | 186 |
| cardinal-bypass + BFS | 27/27 | 3,383 | 0,3789 | 182 |

Son satır dışında Manhattan kullanıldı. Süre planlayıcı duvar saatidir. Girdi ve doğrulama dahil değildir. Başarı paydasına zaman aşımı dahildir. Dört zaman aşımının tamamı ilk iki yöntemdedir. Ortak 25 senaryoda doğrulanmış SoC beş yöntemde aynı. Temel CBS'nin durumları ve çözdüğü örneklerde SoC ve dallanma D-005 ile uyuştu.

| 8 ajanlı örnek | first (s) | first-cache (s) | cardinal (s) | cardinal-bypass (s) | cardinal-bypass + BFS (s) | Çözüm SoC |
|---|---:|---:|---:|---:|---:|---:|
| bottleneck s11 | zaman aşımı | zaman aşımı | 3,452 | 3,439 | 0,301 | 260 |
| bottleneck s22 | zaman aşımı | zaman aşımı | 21,994 | 21,686 | 3,471 | 288 |
| bottleneck s33 | 2,684 | 0,315 | 0,190 | 0,182 | 0,140 | 221 |
| warehouse s11 | 3,917 | 0,230 | 0,050 | 0,044 | 0,047 | 160 |

Önbellek tek başına ortak toplam süreyi ciddi ölçüde azalttı ancak iki süre aşımını gideremedi. Aynı önbellekle kardinal seçim bu iki örneği de çözdü. Bypass depo s11'de 105 dallanmayı 28'e indirdi. BFS darboğaz s22'de 8189 yerine 8187 dallanma ile çok daha kısa sürede bitirdi. A* iş yükü ile üst seviye dallanma sayısı ayrı ölçülmeli.

Toplam süreyi az sayıda ağır örnek belirliyor. Örneğin depo 8 ajan s22'de kardinal seçim 4 yerine 7 dallanma gerektirdi. BFS tablosu kolay örneklerde maliyetli olabilir. Medyanlar farklı başarı kümelerine ait. Bu ölçümler tek tekrarlı, her hücrede üç tohum var. Daha büyük ekipler, farklı donanım veya bütün haritalar için hız garantisi çıkarılamaz. Bu nedenle hızlı demo için darboğazda son kombinasyonu öneriyoruz, genel varsayılan korunuyor.

## D-008 — Tek kapı çizelgelemesi

14 Aralık 2026 · G-030 · [Araştırma ve gerekçe](g-030/arastirma.md) · [Sonuç tablosu](g-030/sonuclar.md)

### Soru ve düzen

30 saniye içinde doğrulanmış çözüm oranını %85 üzerine taşımak için tek kapıyı önceden çizelgelemek yeterli mi? Kontrol, #81 cardinal-bypass + BFS. Deney, scheduled ve gerektiğinde aynı kontrol yöntemine geri dönüş. Üretici 1.0.0, iki açık odalı 32×32 darboğaz, 12/16/20 ajan. Her iki yöntem için aynı dokuz JSON girdisi yeniden üretilip SHA-256 ile eşleştirildi. Yeni yöntemde ayrıca iki ayrı grup var.

| Tohumlar | Amaç | Kontrol | Çizelgeleme |
|---|---|---:|---:|
| 11, 22, 33 | G-029 ile aynı girdiler | 1/9 | 9/9 |
| 101–110 | Prototipte görülmüş ek girdiler | ölçülmedi | 27/30 |
| 201–210 | Uygulama öncesinde ayrılan yeni girdiler | ölçülmedi | 29/30 |

### Yorum ve sınırlar

69 koşunun 65'i (%94,20) başarılı. Bunlardan 64'ü çizelge alt sınırında, biri serbest aramada çözüldü. Dokuz eşleştirilmiş girdide iki yöntemin de çözdüğü tek örnek 12 ajan s33, SoC her ikisinde 380. Diğer sekiz kontrol koşusuna maliyet atanmadı. Yalnızca yeni yöntemin ölçüldüğü gruplar üzerinden iki yöntem arasında hız oranı çıkarılamaz.

16 ajan s106, s110, s204 ve 20 ajan s104 süre aşımı verdi. Bunlarda sırasıyla 7, 13, 19 ve 28 çizelge denemesinden sonra genel arama da kalan sürede sonuç döndüremedi. Bu sonuç çözümsüzlük kanıtı değildir. Prototip s106 ve s110 (16), s104 (20) için alt sınırı aşan adayları kabul etmişti. Bu sürümde bunlara aynı kısa yol uygulanmadı. Buna karşılık 20 ajan s110, 13. çizelgede 698 maliyetle çözüldü.

Yeni gruptaki %96,67 gözlenen orandır. Her koşul tek ölçüm, aynı kapı geometrisi, değişen başlangıç ve hedefler. Farklı planlayıcı süreleri ortamdan etkilenir. Zaman aşımı paydada kalır. Planlama süresi doğrulama ve senaryo üretimini içermez. Başarılı sürelerin medyanları, tekil süreler ve durumlar için tablo ve ham kayıtlar esas alınır.

### Yeniden üretim ve kayıtlar

- Apple M3, 16 GiB, macOS 27.2.1 arm64, CPython 3.13.2. Standart kütüphane, temiz çalışma ağacı ve aynı makinede sıra ile önce kontrol sonra deney. Senaryo kimliği, tohum, ajan sayısı ve girdi özeti her satırda bulunur. Başlangıç ve hedefler `generate_scenario("bottleneck", n, seed)` ile yeniden oluşturulur.
- [Kontrol ortamı](g-030/baseline/metadata.json) ve [9 kayıt](g-030/baseline/runs.jsonl). Üretim commit'i `be8fcb4558582e903185641f5dc6273f00f12ea8`. [Deney ortamı](g-030/scheduled/metadata.json) ve [69 kayıt](g-030/scheduled/runs.jsonl). Üretim commit'i `02b04a51193eaddf20ce393b7ecde9075b51188f`.
- Aşağıdaki komutların her biri depo kökünden çalışır. İlk ikisi ilgili üretim sürümünde, yeni ve henüz bulunmayan dizinlerle çalıştırıldı. Bu dizinlerin kopyaları sırasıyla docs/g-030/baseline ve docs/g-030/scheduled içindedir. Son komut PR sürümünde saklanan sonuçların girdilerini, durumlarını, alt sınırlarını ve çözüm rotalarını kontrol edip tabloyu yeniden üretir.

```sh
python -m scripts.gate_benchmark baseline deney-ciktilari/g030/base
python -m scripts.gate_benchmark scheduled deney-ciktilari/g030/scheduled
python -m scripts.audit_gate docs/g-030
```

## D-009 — Geometri deneyi

14 Aralık 2026, G-031. [Kullanım ve görsel](g-031/README.md) · [Sonuç tablosu](g-031/sonuclar.md) · [Koşu kayıtları](g-031/kanit/runs.jsonl) · [Ortam ve ayarlar](g-031/kanit/metadata.json)

### Harita üretimi

Üretici 2.0.0 ile beş aile × üç harita tohumu (42, 43, 44) × üç ajan tohumu (101, 102, 103) × üç ajan sayısı (12, 16, 20) = 135 girdi üretildi. [Manifest](g-031/kanit/manifest.json) 15 farklı geometri içeriyor. Tekrar üretim ve SHA-256 eşleşti. Bu küme üretim denetimi içindir. Aşağıdaki performans koşuları ayrı bir matristir.

### Geçit karşılaştırması

- Üretim commit'i 0427dd129e6491fbcd7683979997a84454f87d0f, Apple M3, 16 GiB, macOS 27.2.1 arm64, CPython 3.13.2, standart kütüphane. Her planlayıcıya 30 saniye. Sıralı ve tek ölçüm, ilk çalışan yöntem dönüşümlü. PP kimlik sırası ve Manhattan, CBS scheduled ve gerektiğinde BFS ile cardinal-bypass.
- 32×32 haritada center (16,16), offset (16,7), shift (10,16), long (14–18 sütunları, satır 16), double (sütun 16, satırlar 8 ve 24), parallel (14–18 sütunları, satırlar 8 ve 24). Her geçit tek sıra. Harita tohumu 42. Her düzende 12/16/20 ajan ve 101/102/103 ajan tohumları. Ajanlar iki dış sekiz sütundan karşı odaya gider. Aynı ajan sayısı ve tohumundaki altı girdide koordinatlar eşit. Başlangıç ve hedefler [cases()](../scripts/geometry_experiment.py) ile yeniden üretilip senaryo başına SHA-256 ile doğrulanır.
- 54 eş girdide PP 54/54, çizelgelemeli CBS 52/54 (%96,30). Bütün 52 CBS başarısı alt sınırda. İki zaman aşımı aynı yerleşimde (16 ajan, 101) çift kapı ve paralel koridorda oluştu. Sırasıyla 3 ve 4 atama denendi. Kalan sürede genel CBS de bitmedi. PP aynı girdilerde 643 ve 703 maliyetli geçerli rota buldu.
- Ortak 52 çözümde CBS 49 kez daha düşük ve 3 kez eşit SoC verdi. Toplam 39784 → 35309 (4475 adım, yaklaşık %11,25 azalma). Bu örneklerin tamamında ölçülen CBS planlama süresi daha kısa. İki zaman aşımı başarı paydasında kalır, maliyet ve başarılı süre karşılaştırmasına girmez. Tek beş hücrelik koridorda 20 ajan ve tohum 103 için PP 1795, CBS 937 adım. Bu değerler yalnız belirtilen geçitler, yerleşim bantları ve yöntem ayarlarına aittir. Labirent ve çok odalı haritalarda aynı başarı varsayılamaz.

### Tekrar

Depo kökünde ilk komut boşta bir dizine yazar. İkincisi saklanan kanıtı denetler ve tabloyu üretir. Yerel üretim dizini deney-ciktilari/g031 idi. Üretici seçenekleri ve 135 dosyalı matris için [toplu üretim](g-031/README.md#toplu-üretim) bölümüne bakın.

```sh
python -m scripts.geometry_experiment deney-ciktilari/geometri-yeni
python -m scripts.audit_geometry docs/g-031/kanit
```
