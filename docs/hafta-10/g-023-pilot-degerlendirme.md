# G-023 — Pilot değerlendirmesi ve ana deney hazırlığı

[G-023 / #60](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/60) kapsamında denetlenmiş altı pilot kaydı değerlendirildi. 27 ana senaryo ve 54 koşuluk matris hazırlık kontrollerini geçti. **11. haftanın ana deneyine geçiş için açık teknik engel bulunmadı.** Gerçek 54 ana koşu yürütülmedi. [PR #66](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/66), 20 Kasım 2026'da kabul edilip `aa2d42a` ile main'e alındı; [inceleme kanıtı](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/66#pullrequestreview-5994193977). İnsan sorumlusu Atanmadı. Kontrolleri Codex yaptı; değerlendirme bağımsız insan onayı değildir.

## Kabul edilen veri ve sürümler

Pilotun asıl kaydı [G-020 kanıt dizini](kanit/g-020-pilot/), [metadata](kanit/g-020-pilot/metadata.json), [CSV](kanit/g-020-pilot/summary.csv) ve aşağıda bağlı altı ham JSON'dur. İkinci ham sonuç kopyası oluşturulmadı. Üretim commit'i `9fe729f5ce6263cc136525b94fbc0d03faa3d3fe` (`dirty: false`), teslim commit'i `e6049c3f16278d20e66eb27435e69f9d874bf3c6`; [sabit teslim](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/tree/e6049c3f16278d20e66eb27435e69f9d874bf3c6/docs/hafta-10/kanit/g-020-pilot).

Bu küme, G-022'nin [sabitlenmiş denetim raporunda](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/blob/16d37b23dd325735dcecfd94a7df9bad7146104b/docs/hafta-10/g-022-pilot-denetimi.md) 6/6 kayıt ve 4/4 rota ile denetlendi. [PR #64 kabul incelemesi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/64#pullrequestreview-5994011296), `16d37b23dd325735dcecfd94a7df9bad7146104b` sürümünü kabul etti; PR `76e1b6085206566320d566f05ce3424f260e68a1` ile birleşti. Codex'in kullanıcı komutuyla, PR sahibinin hesabından yaptığı değerlendirme bağımsız insan onayı değildir. G-020 üretim/teslim kabulü ve G-022 denetim kabulü ayrı kanıtlardır.

Pilot, [G-005](../hafta-06/g-005-deney-plani.md) uyarınca tek makinede sırayla; Manhattan, PP `id` ve koşu başına 30 s ile üretildi. Her yöntem/senaryo bir kez çalıştı; üç elle hazırlanmış senaryonun tohumu yok. Üretim ortamı macOS 27.2.1 arm64, Apple M3, 8 mantıksal çekirdek, 16 GiB RAM, CPython 3.13.0, pytest 9.2.0. `mapf` kurulu paket sürümü eksik (`null`), kaynak sürümü pyproject'te 0.1.0; eksik alan tahmin edilmedi. Tam girdi hash'leri metadata'da ve G-022 raporundadır.

## Altı koşunun karşılaştırması

Planlama süresi `stats.runtime_s`, saniye cinsindedir; runner/dış süreyi içermez. Gösterim 12 ondalığa yuvarlandı; asıl hassasiyet ham kayıttadır. Alt seviye sütunu tüm A* çağrılarında genişletilen düğümleri, üst seviye sütunu CBS'nin çatışma çözmek için dallandırdığı CT düğümlerini gösterir ([K-009](../kararlar.md#k-009--koşu-durumu-ve-genişletme-sayaçları)). PP için üst seviye **uygulanamaz**; sıfır değildir. `—` doğrulanmış plan bulunmadığı için boş maliyeti gösterir.

| Ham kayıt · yöntem | Durum | Planlama (s) | SoC | Makespan | Alt seviye genişletilen | Üst seviye dallandırılan | `known_unsolvable` |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| [S-001 · PP](kanit/g-020-pilot/runs/pilot-S-001-pp.json) | `COZULDU` | 0,000066540961 | 9 | 5 | 9 | uygulanamaz | false |
| [S-001 · CBS](kanit/g-020-pilot/runs/pilot-S-001-cbs.json) | `COZULDU` | 0,000103291997 | 9 | 5 | 18 | 1 | false |
| [S-001-K · PP](kanit/g-020-pilot/runs/pilot-S-001-K-pp.json) | `COZULDU` | 0,000046667003 | 8 | 5 | 9 | uygulanamaz | false |
| [S-001-K · CBS](kanit/g-020-pilot/runs/pilot-S-001-K-cbs.json) | `COZULDU` | 0,000256832980 | 8 | 5 | 71 | 6 | false |
| [S-002-koridor · PP](kanit/g-020-pilot/runs/pilot-S-002-koridor-pp.json) | `COZUM_BULUNAMADI` | 0,000021832995 | — | — | 4 | uygulanamaz | true |
| [S-002-koridor · CBS](kanit/g-020-pilot/runs/pilot-S-002-koridor-cbs.json) | `ZAMAN_ASIMI` | 30,000008374976 | — | — | 12903957 | 370299 | true |

| Yöntem | Durum dağılımı | Başarı / geçerli girdili koşu | Başarılı süre medyanı (s) · örnek sayısı | Timeout sayısı |
| --- | --- | --- | --- | ---: |
| PP | 2 `COZULDU`, 1 `COZUM_BULUNAMADI` | 2/3 = %66,67 | 0,000056603982 · n=2 | 0 |
| CBS | 2 `COZULDU`, 1 `ZAMAN_ASIMI` | 2/3 = %66,67 | 0,000180062489 · n=2 | 1 |

Diğer durumların (`GECERSIZ_CIKTI`, `GECERSIZ_SENARYO`, `HATA`) sayısı iki yöntemde de 0. Payda her yöntem için üç geçerli girdili koşudur; çözüm bulunamaması ve timeout paydada kalır. Bu oranlar küçük pilotun kayıt özetidir. Kanıtlı çözümsüz S-002 ayrı ele alındığında diğer iki örnekte iki yöntem de 2/2 çözer; bu alt küme genel başarı paydasının yerine geçmez. S-002'nin `true` etiketi senaryonun bilinen özelliğidir. PP'nin çözüm bulamaması veya CBS'nin timeout'u tek başına çözümsüzlük kanıtı olarak kullanılmaz; gerçek koşu durumları korunur.

Maliyet farkı yalnızca **iki ortak çözülen senaryoda** hesaplandı: `SoC_PP − SoC_CBS`, S-001 için `9−9=0`, S-001-K için `8−8=0`; eşleşmiş ortalama fark 0. Makespan farkları da `5−5=0`. Koridora sıfır maliyet atanmadı ve maliyet paydasına eklenmedi. PP'nin başarılı iki ölçümü daha kısa ve alt seviye düğüm sayıları daha azdır; tek tekrar ve iki başarılı örnekten genel algoritma üstünlüğü çıkarılmaz. CBS'nin koridor timeout'u başarılı süre medyanına katılmadı; tablodaki timeout sayısı bu seçimin kapsamını görünür kılar.

CBS koridorunda planlama 30,00000837497646 s, runner 30,464357000018936 s ve dış süre 30,46439375000773 s'dir. Planlama sınırını yaklaşık 8,4 µs aşan gözlem ile runner ek süresi ayrı tutulur. G-022'nin 10 ms denetim toleransı deneyin 30 s ayarını değiştirmez. Sayaçların iç davranış kanıtı G-021/G-017 testlerindedir; G-022 kayıtlardaki sayaç ilişkilerini ve dosya tutarlılığını denetler.

## Ana senaryo ve matris hazırlığının kanıtı

Kontroller 20 Kasım 2026'da temiz `76e1b6085206566320d566f05ce3424f260e68a1` üzerinde, `work/g-023-pilot-degerlendirme` dalında ve belge yazılmadan önce yapıldı. Worktree entegrasyonun güncel `76e1b60` ucunu içerir. Yorumlayıcı `/private/tmp/mapf-review-venv-20261116/bin/python`; aşağıdaki `python` bu yorumlayıcıdır. `collect_environment('.')` çıktısı: macOS 27.2.1 arm64, Apple M3, 8 mantıksal çekirdek, 17.179.869.184 bayt RAM, CPython 3.13.0, pytest 9.2.0, `dirty: false`, `changed_files: []`, `packages.mapf: null`, pyproject 0.1.0. Bunlar hazırlık kontrolünün ortamıdır; yeni ana deney üretim sürümü değildir.

```sh
python scripts/generate_scenarios.py --check
python scripts/run_experiments.py --dry-run --group main --methods pp cbs --time-limit 30
python -m pytest -q tests/test_generation.py tests/test_experiments.py
python scripts/run_experiments.py --summarize docs/hafta-10/kanit/g-020-pilot
python scripts/run_experiments.py --verify docs/hafta-10/kanit/g-020-pilot
python scripts/audit_pilot.py docs/hafta-10/kanit/g-020-pilot \
  --production-commit 9fe729f5ce6263cc136525b94fbc0d03faa3d3fe \
  --delivery-commit e6049c3f16278d20e66eb27435e69f9d874bf3c6
```

Bütün komutların çıkış kodu 0. Gerçek çıktıların özeti:

```text
Üretici 1.0.0: scenarios/generated yeniden üretimle bayt bayt aynı
Toplam 54 koşu (main 54); yöntem eşleri aynı senaryo hash'ini kullanıyor.
120 passed in 1.67s
pilot cbs  2/3 = 0.67  geçersiz girdi 0  {'COZULDU': 2, 'ZAMAN_ASIMI': 1}
pilot pp   2/3 = 0.67  geçersiz girdi 0  {'COZULDU': 2, 'COZUM_BULUNAMADI': 1}
İki yöntemin de çözdüğü eşleşmiş senaryo: 2
docs/hafta-10/kanit/g-020-pilot: metadata, summary.csv ve ham JSON tutarlı
Teslim commit'i: e6049c3f16278d20e66eb27435e69f9d874bf3c6 (8/8 dosya eşleşti)
Denetim başarılı: 6/6 koşu ve 4/4 ham rota doğrulandı.
```

27 senaryo, `random` / `warehouse` / `bottleneck` × 2/4/8 ajan × 11/22/33 tohumun eksiksiz ve tekrarsız birleşimidir; harita türü başına 9 senaryo, yöntem başına 27 koşu vardır. Boyut 32×32, üretici 1.0.0'dır. [Manifest](../../scenarios/generated/manifest.json) SHA-256: `f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5`. CLI yalnızca hash'in ilk 12 karakterini gösterdiği için ek salt okunur Python doğrulaması tam hash/yol çiftlerini ve ayarları sınadı:

```python
import hashlib
from pathlib import Path
from mapf.experiments import build_matrix
from mapf.experiments.matrix import load_manifest
root = Path('.')
rows = load_manifest(root)
specs = build_matrix(root, groups=('main',), methods=('pp', 'cbs'), time_limit_s=30)
assert len(rows) == 27 and len(specs) == 54 and len({s.run_id for s in specs}) == 54
for row in rows:
    pair = [s for s in specs if s.scenario_id == row['scenario_id']]
    assert len(pair) == 2 and {s.method for s in pair} == {'pp', 'cbs'}
    assert all(s.scenario_path == row['path'] and s.scenario_sha256 == row['sha256']
               == hashlib.sha256((root / row['path']).read_bytes()).hexdigest() for s in pair)
    assert all(s.group == 'main' and s.time_limit_s == 30 and s.options ==
               ({'heuristic': 'manhattan', 'priority': 'id'} if s.method == 'pp'
                else {'heuristic': 'manhattan'}) for s in pair)
assert not any(s.scenario_id.startswith('S-') for s in specs)
```

Bu doğrulama hatasız tamamlandı: 54 benzersiz koşu, 27/27 tam SHA-256/yol çifti, Manhattan / PP `id` / 30 s. S-003-cep dahil pilot/araştırma dosyaları ana matriste yoktur. [Mevcut üretici testleri](../../tests/test_generation.py) ve [deney testleri](../../tests/test_experiments.py) kullanıldı; üretici yeniden yazılmadı.

| Kontrol | Gerçek kanıt ve yorum |
| --- | --- |
| Birleşimler, bütünlük, tekrar üretim | `test_27_ayri_birlesim_eksik_tekrar_yok`, `test_dosya_hash_ve_icerik_manifestle_uyumlu`, bayt bayt `--check` ve 54 koşuluk dry-run geçti. |
| Rastgele %20 | `test_random_tam_engel_sayisi_ve_bagli`: 205/1024 engel = %20,01953125; %20 hedefinin hücreye yuvarlanması ve bağlılık korunuyor. |
| Depo 2×6 raf / 1 hücre iç koridor | `test_warehouse_raf_ve_koridor_geometrisi` geçti. 40 raf, 480 engel; artan boyut nedeniyle dış kenar payları 1/2/2/3 hücre. Bu mevcut G-018 yerleşimidir; sınır payları yeniden tasarlanmadı. |
| Darboğaz / sıfır bekleme cebi | `test_bottleneck_tek_kapi_ve_cepsiz`, karşı oda hedefleri ve yerleşim testleri geçti. Duvarda tek kapı `(16,16)`, duvar dışında ek engel/cep yok. |
| Protokol | `test_matris_6_pilot_54_ana_60`, `test_yontem_esleri_ayni_dosya_ve_hash`, `test_g005_sabit_ayarlar`, gerçek G-018 manifest testi geçti. |

Ayrıntılı geometri/üretim gerekçesinin asıl kaydı [G-018 teslimidir](../hafta-09/g-018-harita-uretimi.md). Bu kontroller girdi geçerliliğini ve hazırlığı gösterir; 27 senaryonun çok ajanlı çözülebilirliğini kanıtlamaz.

## Teknik geçiş değerlendirmesi

| Kapı | Durum | Kanıt / kalan adım |
| --- | --- | --- |
| G-021 CBS kabulü | Karşılandı | [PR #62 kabulü](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/62#pullrequestreview-5983580779); `9fe729f`, 696 test / 32 referans karşılaştırması; [teslim](g-021-cbs-dogrulama.md). |
| G-020 nihai veri kümesi | Karşılandı | [PR #61 kabulü](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/61#pullrequestreview-5983609176); `e6049c3` teslimi, `9fe729f` üretimi, 8/8 değişmemiş dosya. |
| G-022 bağımsız denetim kabulü | Karşılandı | [PR #64 kabul incelemesi](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/64#pullrequestreview-5994011296), birleşme `76e1b60`; 6/6 koşu ve 4/4 rota. |
| 27 senaryo ve 54 koşu hazırlığı | Karşılandı | Yukarıdaki gerçek `--check`, dry-run, tam hash/ayar doğrulaması ve 120 mevcut test. |
| Ekip anlatımı | Kullanıcı teyidi mevcut | Yiğit, 20 Kasım 2026'da ekip anlatımının gerçekleştiğini teyit etti. |
| Açık teknik engel | Yok | Kontrollerde düzeltme gerektiren bulgu çıkmadı. G-023 PR #66 ile kabul edildi; ortak kayıtlar D-003 ve görev panosunda güncel. |

G-021, G-020 ve G-022 kabulü ile hazırlık kontrolleri birlikte 11. hafta ana deneyinin yürütülmesine teknik dayanak sağlar. Ana deneyin başarı/süre/maliyet sonucu henüz yoktur; bu değerlendirme sonuç üretildiği veya ana deney görevinin tamamlandığı anlamına gelmez.

## Ana deneyi yürütecek kişi için kontrol listesi

1. **Sürümü sabitle.** G-023 kabulünden sonra yürütülecek tam commit'i kaydet; temiz checkout'ta `git rev-parse HEAD` ve `git status --porcelain` çıktısını kontrol et. Uygulama/senaryo/ayar değiştiyse hazırlık kontrollerini o sürümde yeniden çalıştır. Makine, RAM, Python/paketler ve tam komutu metadata ile kaydet; eksikleri tahmin etme.
2. **Girdileri ve ayarları doğrula.** Aynı `--check`, ana dry-run ve tam hash/ayar doğrulamasını uygula. 27 dosya/54 benzersiz koşu, Manhattan, PP `id`, 30 s, tek makinede sıralı yürütme korunmalı; ek BFS/sıra veya S-003-cep ekleme. Manifest hash'ini sürümle birlikte sakla.
3. **Yeni çıktı dizini kullan.** Örneğin daha önce kullanılmamış `deney-ciktilari/g11-main-<UTC>-<commit>` seç. Çalıştırılacak komut: `python scripts/run_experiments.py --group main --methods pp cbs --time-limit 30 --out DIZIN`. Bu komut G-023'te **çalıştırılmadı**. Beklenen kayıtlar metadata, summary.csv ve 54 koşuya bağlı ham JSON'dur; tamamlanan sayı ile planlanan sayıyı karşılaştır.
4. **Hata ve tekrar kaydını koru.** Hata/yarıda kesilmede eski dizini silme veya üzerine yazma; komut, çıkış kodu, mevcut metadata/JSON/CSV ve nedenini kaydet. Önce `python scripts/run_experiments.py --verify ESKI_DIZIN` ile durumu denetle; eksik/tutarsız küme tamamlanmış sayılmaz. Düzeltmeyi ayrı commit ile sabitle; yeniden dry-run yap, yeni dizin/deney kimliğiyle yeniden çalıştır. Eski ve yeni teslim ilişkisini kaydet; koşuları sessizce birleştirme.
5. **Teslimi denetle.** `python scripts/run_experiments.py --verify YENI_DIZIN` ve `--summarize YENI_DIZIN` çalıştır; 54 kayıt, yöntem eşlerinin aynı hash'i, plan/boş maliyet/durum/etiket ayrımı ve bağımsız doğrulamayı kontrol et. Başarı paydasını, başarılı sürelerde örnek/timeout sayısını ve yalnızca ortak çözülenlerde maliyet farkını raporla. Ham çıktıyı ekipçe erişilebilir konuma değişmeden teslim et; sürüm, ortam, komut ve hata geçmişini yeni deney kaydına bağla.
