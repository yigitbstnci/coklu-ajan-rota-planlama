# G-031 geliştirme raporu

**Harita değiştiğinde aynı robotlar nasıl davranıyor?** Önceki darboğaz deneyinde 69 farklı yerleşim aynı kapıyı kullanıyordu. G-031 ile haritayı ve ajanları ayrı üretebiliyoruz. Altı farklı geçit düzenini karşılaştırırken başlangıç ve hedefleri sabit tuttuk. PP tüm 54 örneği, çizelgelemeli CBS 52 örneği çözdü.

Bu değişiklik [#83](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/83) içindeki tek kapı çizelgelemesine dayanıyor. #83 ana dala fcd06eb ile alındıktan sonra [#84](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/84) doğrudan main dalını hedefleyecek şekilde güncellendi.

## Uygulama kodunda neler değişti?

| Geliştirici ihtiyacı | Başlangıç noktası | Davranış |
|---|---|---|
| Senaryo üretmek | [generator.py](../../mapf/generation/generator.py) | Eski tek tohumlu çağrı korunur. Yeni kullanımda iki tohum birlikte verilir. |
| Harita düzenini değiştirmek | [layouts.py](../../mapf/generation/layouts.py) | Rastgele engel, depo, darboğaz, labirent ve çok odalı düzenler. Aileye özel ayarlar [kılavuzda](README.md). |
| Geçişleri planlamak | [gate.py](../../mapf/planners/gate.py) ve [cbs.py](../../mapf/planners/cbs.py) | Koridorun uzunluğunu ve girişlerini ızgaradan bulur. Dört paralel geçide kadar atama arar. Varsayılan CBS seçimi korunur. |
| Deneyi tekrarlamak | [geometry_experiment.py](../../scripts/geometry_experiment.py) ve [audit_geometry.py](../../scripts/audit_geometry.py) | Aynı girdilerle iki yöntemi sırayla çalıştırır. Denetim komutu kayıtlı rotaları planlayıcıyı çalıştırmadan kontrol eder. |

## Bir dakikada deneyin

Depo kökünde, proje Python ortamında aşağıdaki örnek depo raflarını sabit tutup robotları yeniden yerleştirir.

```python
from mapf.generation import generate_scenario

a = generate_scenario("warehouse", 20, map_seed=42, agent_seed=101)
b = generate_scenario("warehouse", 20, map_seed=42, agent_seed=102)
assert a.grid == b.grid and a.agents != b.agents
```

- Mevcut `generate_scenario("warehouse", 20, 11)` çağrısı çalışmaya devam eder. Aynı çağrıda `seed` ve yeni tohumları karıştırmayın.
- Yeni ailelerin listesi `PARAMETRIC_TYPES` içindedir. Eski `MAP_TYPES` sabit deney matrisini korur. Yeni kayıtlarda harita eşitliği için `geometry_sha256` kullanın.
- Harita değişince serbest hücreler de değişebilir. Aynı `agent_seed` tek başına aynı koordinatları garanti etmez. Deneyde `placement_width=8` ile altı haritada da açık kalan dış sütunları kullandık ve koordinat eşitliğini kontrol ettik.

[Harita ve yerleşim örneklerini yan yana açın](haritalar.svg)

## Çizelgeleme sonucunu nasıl yorumlamalıyız?

Tek sıra geçidin uzunluğu L ise ters yönlü girişler için gereken en küçük zaman farkı L + 2 adımdır. Örneğin beş hücrelik koridorda fark yedi adıma çıkar. Paralel geçitlerde dal ve sınır araması ajanları geçitlere dağıtır. Hesaplanan maliyet alt sınırına ulaşan rota doğrudan kabul edilir. Atama araması tamamlanamazsa veya uygun rota bulunamazsa kalan süreyle genel CBS çalışır. [Alt sınır gerekçesi ve arama sınırları](README.md#uzun-ve-paralel-koridorlarda-çizelgeleme)

JSON tüketen kod, çoklu geçitlerde tek bir `info.gate` alanı varsaymamalı. Önce koşu durumunu, sonra `info.source` alanını kontrol edin. `schedule` için ajan bazında `entrances` ve `slots` kullanın. `fallback` genel aramaya geçildiğini gösterir. Başarılı çözüm veya çözümsüzlük anlamına gelmez.

## Kanıt ve sınırlamalar

**Üretim kontrolü** kapsamında beş aileden 135 senaryo üretildi. 15 farklı geometri bulundu ve yeniden üretim bayt düzeyinde eşleşti. [Manifest](kanit/manifest.json)

**Performans deneyinde** 12, 16 ve 20 ajan, üç yerleşim ve altı geçit düzeniyle 54 çift, yani 108 koşu ölçüldü. 30 saniye sınırında CBS dört tek geçitli düzende 36/36, çift kapıda 8/9, iki paralel koridorda 8/9 sonuç verdi. İki zaman aşımı da 16 ajan ve ajan tohumu 101 ile gerçekleşti. PP bu iki girdiyi çözdü.

Ortak 52 çözümde CBS 49 kez daha düşük, üç kez eşit toplam yol maliyeti verdi. Toplam maliyet 39.784 adımdan 35.309'a indi. Zaman aşımına uğrayan iki örnek maliyet hesabının dışında kaldı. Her koşul bir kez ölçüldü. Bu sonuçlar labirent ve çok odalı haritalara genellenemez.

[Senaryo tablosu](sonuclar.md) · [Ham kayıtlar](kanit/runs.jsonl) · [D-009 koşulları](../deneyler.md#d-009--geometri-deneyi)

## İnceleme ve doğrulama

```sh
python scripts/generate_scenarios.py --check
python -m pytest -q tests/test_layouts.py
python -m scripts.audit_geometry docs/g-031/kanit
```

Özellikle eski 27 senaryonun korunmasını, küçük örneklerde bağımsız Dijkstra ile maliyet eşitliğini ve aynı yerleşimdeki iki zaman aşımını kontrol edin. Yerel tam pakette 991 test geçti. Windows üzerinde doğrulama yapılmadı.
