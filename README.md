# Çoklu Ajan Rota Planlama

Bu proje, birden fazla robotun ızgara haritada çarpışmadan hedeflerine ulaşmasını planlayan yöntemleri karşılaştırır. Başlangıç kaynağı [proje.docx](proje.docx) dosyasıdır. Ekip dört kişiden oluşacaktır; isimler ve kişilere göre iş dağılımı henüz belirlenmedi.

## Buradan başla

1. Problem ve mevcut taslağı [teknik tasarım](docs/tasarim.md) belgesinden öğren.
2. Güncel işleri ve bağımlılıkları [görev panosundan](docs/is-takibi.md) kontrol et.
3. Bir tercihin nedenini [karar kaydından](docs/kararlar.md), yapılan değişiklikleri [çalışma günlüğünden](docs/calisma-gunlugu.md) takip et.
4. Ölçüm düzeni ve sonuçlar için [deney kayıtlarını](docs/deneyler.md) kullan.
5. İlk çalışma haftasının paralel görevleri için [6. hafta görev dağılımını](docs/hafta-06/README.md) aç.

Her belgenin ayrı görevi vardır: tasarım güncel modeli, kararlar gerekçeyi, görev panosu güncel iş durumunu, günlük geçmişte yapılanları, deney kayıtları ise ölçüm kanıtını tutar.

## Mevcut durum

- 6. haftanın dört belge teslimi ve [ortak tasarım](docs/tasarim.md) ana dalda. [#14](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14) Yiğit’in talebiyle kapatıldı. [6. hafta kapanış notları](docs/hafta-06/README.md#kapanış-notları) ekip teyidi ve anlatım durumunu kaydeder.
- 7. hafta teknik teslimler, manuel demo ve ekip içi anlatımla [tamamlandı](docs/is-takibi.md#7-hafta-kapanışı). Tek ajan için doğrudan uzay-zaman A*, çok ajan için öncelikli planlama (PP) kullanılabilir. Her iki yolda da rota bağımsız doğrulamadan geçer.
- 9. haftanın dört teknik teslimi ana dalda: [PP ve CBS](docs/is-takibi.md#9-hafta--ilk-entegrasyon-kanıtı), [27 senaryo ve deney kayıt altyapısı](docs/is-takibi.md#9-hafta--ikinci-entegrasyon-kanıtı). Teknik kabul tamamlandı; haftalık ekip anlatımının yapıldığı teyit edilmedi. İki yöntemli pilot ve ana karşılaştırma sonraki haftaların kapsamındadır.
- 10. haftanın dört teslimi ve ekip anlatımı [tamamlandı](docs/is-takibi.md#10-hafta-kapanışı). [Pilot değerlendirmesi ve ana deney kontrol listesi](docs/hafta-10/g-023-pilot-degerlendirme.md) ana dalda. 11. haftanın 54 ana koşusu G-024/G-025/G-026 teslimlerinde yürütüldü ve kabul edildi; [kabul ve devir kaydı](docs/is-takibi.md#11-hafta--ana-deney-teslimleri). G-027 çapraz analiz, [rapor taslağı](docs/hafta-11/g-027-rapor-taslagi.md) ve [ekip anlatım rehberi](docs/hafta-11/ekip-anlatimi.md) kabul edildi; [11. hafta kapanışı](docs/is-takibi.md#11-hafta-kapanışı) PR #80 entegrasyonuyla tamamlanır. Sıradaki kapsam 12. haftanın rapor/sunum/demo hazırlığıdır.
- [24 Kasım kontrolünde](docs/deneyler.md#24-kasım-2026--hazırlığın-yeniden-kontrolü) 719 test, pilot denetimi ve 27 senaryo/54 koşu hazırlığı yeniden geçti. Sonraki kabul kayıtları eski planın yerini aldığı için PR #57 birleştirmeden kapatıldı.

## Dört kişilik çalışma düzeni

Ekip üyeleri işleri haftanın ihtiyacına ve müsaitliğe göre farklı alanlardan üstlenir. Aşağıdaki alanlar işlerin kapsamını gösterir. [K-010](docs/kararlar.md#k-010--görev-bazında-esnek-iş-paylaşımı) uyarınca ekip için önceden isim listesi veya sabit rol dağılımı gerekmez.

| İş alanı | Ana çıktı |
| --- | --- |
| Ortam ve doğrulama | Harita üretimi, senaryo biçimi, bağımsız rota/çatışma doğrulayıcısı |
| Ortak yol bulucu ve temel yöntem | Uzay-zaman A* ve Prioritized Planning |
| CBS | Ortak yol bulucuyu kullanan CBS ve kısıt yönetimi |
| Deneyler ve raporlama | Tekrarlanabilir deney çalıştırma, sonuç analizi ve rapor bütünlüğü |

Her aktif hafta küçük PR’larla ilerlenir. Kullanıcı hafta ortasında ve sonunda inceleme komutu verebilir. Ekip haftalık kısa anlatımda birbirinin katkısını örnek üzerinden takip eder. 6. haftanın ortak başlangıcı ve 7. haftanın ilk çalışan bütün hedefi [S-001 belgesindedir](docs/hafta-06/ortak-senaryo.md).

Bir iş üstlenildiğinde sorumlusu görev kaydında belirtilir. PR incelemesini Agents, repo sahibinin komutuyla yürütür; ayrıca insan incelemesi gerekiyorsa gözden geçiren kaydedilir. Herkes yaptığı işin belgelerini günceller; dokümantasyon yalnızca raporlama alanına bırakılmaz. Ortak yol bulucu ve veri sözleşmeleri diğer alanların bağımlılıklarıdır.

### İş akışı

1. Görev kimliğini, kapsamını, bağımlılıklarını ve tamamlanma ölçütünü belirle; çakışan aktif işleri kontrol et.
2. Modeli veya ortak arayüzü değiştiren tercihi karar kaydına yaz; kabul edilmemiş tercihi öneri olarak işaretle.
3. Uygula, doğrula ve kanıtı görev kaydına bağla. İlgili tasarım/deney kaydını ve çalışma günlüğünü güncelle.
4. İnceleme bekleyen işi açıkça belirt; gerekli inceleme ve tamamlanma ölçütleri karşılandığında tamamlandı durumuna geçir.

## Ortak repo ve PR akışı

Ortak özel depo: [yigitbstnci/coklu-ajan-rota-planlama](https://github.com/yigitbstnci/coklu-ajan-rota-planlama). Bu deponun kökü yerel Proje klasörüdür.

1. Güncel `main` dalından `g-002-kisa-aciklama` gibi görev kimlikli bir dal aç.
2. Küçük değişikliklerle ilerle; kodla birlikte ilgili test ve belgeleri güncelle.
3. `main` dalına PR aç; görev bağlantısını, karşılanan ölçütleri ve doğrulama sonuçlarını şablona yaz.
4. Repo sahibi Agents üzerinden “PR'ları kontrol et” komutu verir. Agents gereksinimleri, değişiklikleri ve kontrolleri inceler; eksik varsa PR'a geri bildirim yazar, uygunsa repo kurallarına uyarak incelenen sürümü birleştirir.
5. Birleştirme sonrasında görev kaydı ve çalışma günlüğü güncellenir; ekip güncel `main` üzerinden devam eder.

[K-018](docs/kararlar.md#k-018--main-birleştirme-yetkisinin-ekibe-açılması) uyarınca yazma yetkili tüm ekip üyeleri PR birleştirebilir. Main’e doğrudan push, force-push ve dal silme engelleri korunur. Agents incelemesi kullanıcı komutuyla başlatılır.

Zamanlanmış kontrol ve GitHub auto-merge kullanılmaz. İnsan incelemesi gereken durumlarda bu şart korunur; Agents değerlendirmesi bağımsız bir insan hesabının onayı gibi gösterilmez. Ayrıntılı agent kuralları [AGENTS.md](AGENTS.md) dosyasındadır. Ekip üyelerinin repo erişimi, GitHub kullanıcı adları belirlendiğinde ayrıca düzenlenecek.

## Çalıştırma

Komut satırı varsayılan olarak bir ajanı uzay-zaman A* ile planlar. Birden çok ajanı birlikte planlamak için `--planner pp` veya `--planner cbs` kullanılır.

Python 3.10 veya üstü gerekir. Depo kökünde ayrı bir ortam oluşturup testleri çalıştır:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
python -m pytest -q
```

Windows'ta ortam etkinleştirme komutu `.venv\Scripts\activate` olur. Son G-022 incelemesinde macOS/Python 3.13.0 ile 719 test geçti, atlanan test yok; [doğrulama kaydı](docs/is-takibi.md#10-hafta--g-022-denetim-teslimi).

### Tek ajanlı bir senaryoyu çalıştırmak

```sh
python -m mapf scenarios/S-001.json --agents 0            # S-001'in A ajanı
python -m mapf scenarios/S-001.json --agents 1 --frames   # B ajanı, her zaman adımında harita
python -m mapf scenarios/S-001.json --agents 0 --json sonuc.json
python -m mapf --help                                     # bütün seçenekler
```

Seçenekler: `--agents ID` (senaryodan planlanacak ajan), `--heuristic manhattan|bfs`, `--time-limit SN` (varsayılan 30, duvar saati), `--frames`, `--json DOSYA`. Bu yol yalnızca tek ajan planlar; senaryoda birden çok ajan varsa ve `--agents` ile biri seçilmemişse komut açık bir hata verir ve çıkış kodu 2 olur. Bulunan rota her zaman bağımsız doğrulayıcıdan geçirilir.

Durumlar [K-009](docs/kararlar.md#k-009--koşu-durumu-ve-genişletme-sayaçları) ile aynıdır: `COZULDU`, `COZUM_BULUNAMADI`, `ZAMAN_ASIMI`, `GECERSIZ_CIKTI`, `GECERSIZ_SENARYO`, `HATA`. Senaryonun kanıtlı çözümsüz olması (`known_unsolvable`) koşunun durumunu değiştirmez; çıktıda ayrı bir "Senaryo etiketi" satırı, JSON'da ayrı bir `known_unsolvable` alanı olarak verilir. Çıkış kodu 0 koşunun tamamlandığını (`COZULDU`, `COZUM_BULUNAMADI`, `ZAMAN_ASIMI`), 1 geçersiz senaryo, geçersiz çıktı ya da hata olduğunu, 2 dosya veya argüman hatasını gösterir.

Örnek (`python -m mapf scenarios/S-001.json --agents 0`):

```
Senaryo: S-001[A] (5x5, 1 ajan)
Planlayıcı: tek (sezgisel: manhattan)

Harita (büyük harf = başlangıç, küçük harf = hedef):
  .....
  .#.#.
  A...a
  .#.#.
  .....

Sonuç: COZULDU
  SoC = 4, makespan = 4
  Planlama süresi: 0.05 ms, A* çağrısı: 1, genişletilen düğüm: 4

Rotalar:
   t |    A
   0 |  (0,2)
   1 |  (1,2)
   2 |  (2,2)
   3 |  (3,2)
   4 |  (4,2)

Rota haritada (* = geçilen hücre):
  .....
  .#.#.
  A***a
  .#.#.
  .....
```

Planlama süresi makineye göre değişir.

### Birden çok ajanı öncelikli planlama ile çalıştırmak

```sh
python -m mapf scenarios/S-001.json --planner pp --frames
python -m mapf scenarios/S-001.json --planner pp --priority longest_first --json sonuc.json
python -m mapf scenarios/S-002-koridor.json --planner pp --time-limit 0
```

`--planner pp` verildiğinde öncelik varsayılan olarak ajan kimliğine (`id`) göre belirlenir. İlk komut `COZULDU`, SoC 9 ve makespan 5 verir. B ajanı `t=2` anında `(2,1)` hücresinde bekler ve `t=3` anında merkeze girer. Son komut `ZAMAN_ASIMI` verir ve kanıtlı çözümsüzlüğü ayrı senaryo etiketi olarak gösterir.

### Birden çok ajanı CBS ile çalıştırmak

```sh
python -m mapf scenarios/S-001.json --planner cbs
python -m mapf scenarios/S-001.json --planner cbs --heuristic bfs --frames --json sonuc.json
python -m mapf scenarios/S-002-koridor.json --planner cbs --time-limit 0.05
```

İlk iki komut bağımsız doğrulanmış SoC 9 ve makespan 5 verir. S-001'de CBS 4 A* çağrısı yapar; üst seviyede yalnızca kök dallandırılır (`high_level_nodes=1`), kök dahil 3 düğüm üretilir. Son komut `ZAMAN_ASIMI`, boş plan/maliyet ve ayrı kanıtlı çözümsüzlük etiketi verir. Genel sezgisel, süre, kare ve JSON seçenekleri CBS için de geçerlidir; öncelik seçimi PP'ye aittir. [Yöntem ve sınırlar](docs/hafta-09/g-017-cbs-ilk-surum.md).

### Deney girdilerini ve kayıt altyapısını kontrol etmek

```sh
python scripts/generate_scenarios.py --check
python scripts/run_experiments.py --dry-run
python scripts/run_experiments.py --group pilot --methods pp --out deney-ciktilari/pp-dogrulama
python scripts/run_experiments.py --verify deney-ciktilari/pp-dogrulama
```

İlk komut kayıtlı 27 senaryoyu ve manifesti yeniden üretimle bayt bayt karşılaştırır. İkinci komut koşuları yürütmeden 6 pilot + 54 ana = 60 koşuyu listeler. Son iki komut yalnızca üç PP doğrulama koşusu yapar ve ham JSON/CSV/metadata bağlantılarını denetler. Çıktı dizini boş veya yeni olmalıdır; önceki sonuçlar ezilmez. Varsayılan Manhattan, PP kimlik sırası ve 30 saniye sınırı G-005'e uygundur. [Üretim kuralları](docs/hafta-09/g-018-harita-uretimi.md), [çalıştırıcı seçenekleri](docs/hafta-09/g-019-deney-altyapisi.md), [gerçek küçük doğrulama kaydı](docs/deneyler.md#d-001--g-019-pp-kayıt-altyapısı-doğrulaması). Bu kontrol tam iki yöntemli pilot veya ana deney değildir.

G-020'nin tamamlanan altı koşuluk teslimini yeniden koşturmadan kontrol etmek için:

```sh
python scripts/run_experiments.py --verify docs/hafta-10/kanit/g-020-pilot
```

Üretim sürümü, ayarlar ve gerçek komutlar [pilot teslim notunda](docs/hafta-10/g-020-iki-yontemli-pilot.md), deney kaydı [D-002'de](docs/deneyler.md#d-002--g-020-altı-koşuluk-pilot-teslimi). Üretim ve teslim commit'lerine sabitlenen bağımsız denetim komutu [G-022 raporunda](docs/hafta-10/g-022-pilot-denetimi.md#tekrar-komutları-ve-gerçek-çıktı).

| Yol | İçerik |
| --- | --- |
| `mapf/core/` | Harita, senaryo, kısıtlar (`ConstraintTable`), sonuç durumları |
| `mapf/search/` | Sezgiseller (Manhattan, BFS) ve uzay-zaman A* |
| `mapf/planners/` | Tek ajan A* (`single_agent.py`), öncelikli planlama (`prioritized.py`), CBS (`cbs.py`) ve ortak sonuç tipi (`result.py`) |
| `mapf/validate.py` | Bağımsız plan doğrulayıcı (planlayıcı kodunu içe aktarmaz) |
| `mapf/runner.py` | Senaryo → planlayıcı → doğrulama akışı ve nihai durum |
| `mapf/__main__.py` | Komut satırı ve sonuç gösterimi |
| `mapf/generation/` | Yerel tohumla harita/senaryo üretimi ve yeniden üretim denetimi |
| `mapf/experiments/` | Deney matrisi, sıralı çalıştırma, ham kayıt, tutarlılık denetimi ve özetler |
| `scripts/` | Senaryo üretimi ve deney komutları |
| `scenarios/` | Elle kurulmuş pilot/araştırma senaryoları; `generated/` altında 27 ana senaryo ve manifest |
| `tests/` | Testler; `tests/oracle.py` küçük senaryolar için kesin referans çözücü |

### CBS çatışma önceliğini denemek (G-028)

```sh
python -m mapf scenarios/generated/bottleneck-a08-s11.json --planner cbs --cbs-strategy cardinal-bypass --heuristic bfs
python -m scripts.audit_cbs docs/g-028
python -m scripts.compare_cbs deney-ciktilari/yeni-karsilastirma
```

İlk komut tek senaryo çalıştırır. İkincisi mevcut [D-006](docs/deneyler.md#d-006--cbs-çatışma-önceliği) kanıtını denetler. Sonuncusu temiz Git çalışma ağacında henüz olmayan bir dizine 135 yeni ölçüm yazar. `--cbs-strategy` seçenekleri `first` (varsayılan), `first-cache`, `cardinal` ve `cardinal-bypass`. [Yöntem ve sayaçlar](docs/tasarim.md#g-028--cbs-seçenekleri).

### Tek kapıda çizelgeleme destekli CBS (G-030)

İki oda arasındaki kapıyı aynı yönde izleyen robotlar arka arkaya geçebilir. Yön değişirken kapının boşalması gerekir. `scheduled` önce geçiş zamanlarını hesaplar, sonra CBS ile oda içindeki rotaları arar. [Araştırma ve matematiksel gerekçe](docs/g-030/arastirma.md) · [Ölçümler](docs/g-030/sonuclar.md) · [Tekrar komutları](docs/deneyler.md#d-008--tek-kapı-çizelgelemesi)

```sh
python -m mapf scenarios/generated/bottleneck-a08-s11.json --planner cbs --cbs-strategy scheduled --heuristic bfs
python -m scripts.audit_gate docs/g-030
```

İlk komut sekiz ajanlı örneği çalıştırır. İkinci komut 12/16/20 ajanlı kayıtları denetler. Varsayılan CBS değişmedi.

### Parametrik haritalar (G-031)

[İki tohumlu üretim, harita örnekleri ve CLI](docs/g-031/README.md) · [Geçit sonuçları](docs/g-031/sonuclar.md)

```python
from mapf.generation import generate_scenario
s = generate_scenario("warehouse", agent_count=20, map_seed=42, agent_seed=105)
```

Harita ve yerleşim ayrı üretilir. Önceki tek tohumlu çağrılar geçerlidir. Çizelgeleme desteği düz tek sıra koridorları ve paralel geçitleri kapsar.
