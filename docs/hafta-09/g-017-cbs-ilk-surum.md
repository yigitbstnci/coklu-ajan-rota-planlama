# G-017 · Temel Çatışma Tabanlı Arama (CBS)

[Görev ve kabul ölçütleri](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/45) · [Teknik tasarım](../tasarim.md) · [G-005 deney protokolü](../hafta-06/g-005-deney-plani.md)

## Yöntem

[`mapf/planners/cbs.py`](../../mapf/planners/cbs.py) her ajan için ortak `space_time_astar` ile kısıtsız bir rota bulur. Kök plan ve sonraki planlar toplam son varış maliyeti (SoC) ile sıralanır. Eşit maliyette kuyruğa ilk eklenen düğüm önce incelenir. Ajan kimliği sırası kök planlamasını, çatışma taramasını ve dalların eklenme sırasını belirler.

Çatışma taraması `t=0` ile en uzun rotanın son adımı arasında ilerler. Her `t` için önce aynı hücrede bulunma, sonra `t → t+1` adımındaki karşılıklı yer değiştirme aranır. Bir ajanın rotası bittiğinde son hücresi tarama boyunca dolu sayılır. Bekleme ve aynı adımda boşalan hücreyi takip etme kuralları korunur.

İlk çatışmanın iki ajanı için ayrı çocuk denenir. Her çocuk, ebeveynin kısıtlarını devralır ve yalnızca ilgili ajana yeni bir `VertexConstraint` veya `EdgeConstraint` ekler. Kenar kısıtı ajanın kendi hareket yönüyle ve kalkış adımıyla kaydedilir. `AgentConstraints` ile yalnızca o ajan yeniden planlanır. Kısıt kümeleri ve rota eşlemeleri çocuklar arasında birbirini değiştirmez. Çatışmasız düğümün planı `run_scenario` aracılığıyla bağımsız `validate` denetiminden geçer.

## Sayaçlar ve arama sınırları

- `high_level_nodes`, kuyruktan alınıp çatışma çözmek için dallandırılan düğümleri sayar. Çatışmasız çözüm bu sayıya eklenmez. `high_level_generated`, kök ile kuyruğa eklenen çocukları sayar.
- `low_level_calls`, `low_level_expanded` ve `low_level_generated` kök ve çocuklardaki bütün A* çağrılarını kapsar. Yol bulamayan veya süresi dolan çağrıların sayaçları da eklenir.
- `runtime_s` planlayıcının duvar saati süresidir. Kök, çatışma taraması ve çocuk aramaları tek bir süre sınırına bağlıdır. Sınır dolduğunda `ZAMAN_ASIMI` döner ve plan ile maliyetler boş kalır. Yol bulamayan çocuk kuyruğa eklenmez. Kuyruk çözüm bulunmadan tükenirse sonuç `COZUM_BULUNAMADI` olur. `known_unsolvable` senaryo bilgisi olarak çalıştırıcı tarafından ayrı taşınır.

İlk çatışmasız düğümün SoC optimumu olması, ortak A*'ın her kısıt kümesinde en erken kalıcı varışı bulmasına ve her çatışma için iki dalın da değerlendirilmesine dayanır. Taban A* Manhattan veya BFS sezgiselini ve R13'teki kısıta bağlı ufku kullanır. Kısıtlar sonlu zamanlara konur. Son kısıttan sonra statik haritada hedefe ulaşmak için serbest hücre sayısı kadar adım yeterlidir. CBS, çözülebilir bir örneğe ayrılan süre dolmadan çözümü bulabilirse SoC optimumunu döndürür. Süre sınırı çözümün bulunmasını engelleyebilir ve çözümsüz örnekler dallanmaya devam edebilir. [Garanti varsayımları](../hafta-06/g-007-algoritmalar.md#6-garantiler-ve-geçerli-oldukları-varsayımlar)

## Doğrulama

Doğrulama tabanı `98e0b84e55200874f4bdd3eb7332a78584749444` ve G-017 yerel değişiklikleridir. Koşular Windows 11 Home, Python 3.13.7 ve pytest 9.2.0 ile yapıldı. Komutları proje kökünde pytest kurulu ortamda çalıştır. Windows'ta ortam etkin değilse `python` yerine `.\.venv\Scripts\python.exe` kullanılabilir.

```powershell
python -m pytest -q tests/test_cbs.py
python -m pytest -q
python -m mapf scenarios/S-001.json --planner cbs
python -m mapf scenarios/S-001-K.json --planner cbs
python -m mapf scenarios/S-003-cep.json --planner cbs
python -m mapf scenarios/S-002-koridor.json --planner cbs --time-limit 0.05
python -m mapf scenarios/S-001.json --agents 0
python -m mapf scenarios/S-001.json --planner pp
```

[`tests/test_cbs.py`](../../tests/test_cbs.py) içindeki **17 test**, tüm sette **532 test** geçti. Düğüm ve ters kenar çatışmaları, kısa rotanın sonundaki hedef işgali, hedefinde başlayan ajanın çıkıp dönmesi ve kardeş dalların yalıtımı ayrı sınandı. Sayaçlar gözlenen A* çağrılarıyla karşılaştırıldı. Kontrollü saatle kökte ve çocukta zaman aşımı, gerçek CLI koşusunda 0,05 saniye sınırında S-002-koridor'un `ZAMAN_ASIMI` sonucu doğrulandı. JSON'da maliyet ve plan boş, senaryo etiketi `true` idi. Ayrı bir test, alt arama sınırı sonucu kuyruk tükendiğinde `COZUM_BULUNAMADI` durumunu doğruladı. S-001 için `tek` ve `pp` terminal koşuları sırasıyla SoC 4 ve 9 verdi.

| Senaryo | CBS SoC | Referans SoC | Makespan |
| --- | ---: | ---: | ---: |
| S-001 | 9 | 9 | 5 |
| S-001-K | 8 | 8 | 5 |
| S-003-cep | 11 | 11 | 6 |

Her üç CBS planı bağımsız doğrulayıcıdan geçti. Referans karşılaştırması hem Manhattan hem BFS için yapıldı. Makespan değerleri yukarıdaki Manhattan CLI koşularından alınmıştır.

S-001 komutunun gerçek çıktısından bölüm:

```text
Senaryo: S-001 (5x5, 2 ajan)
Planlayıcı: cbs (sezgisel: manhattan)
```

```text
Sonuç: COZULDU
  SoC = 9, makespan = 5
  Planlama süresi: 0.16 ms, A* çağrısı: 4, genişletilen düğüm: 18
  Kısıt ağacı: genişletilen 1, üretilen 3
```

S-001'de iki kök A* çağrısı ve iki çocuk A* çağrısı yapıldı. Kökün iki çocuğu da kuyruğa eklendi. İlk çatışmasız çocuk seçildiğinde üst seviye genişletme sayacı 1 kaldı. Planlama süresi makineye ve koşuya göre değişir.

## Kalan adımlar

10. haftada daha geniş çatışma kapsamı, farklı ajan sayıları ve PP ile CBS'nin ortak pilot altyapısına bağlanması doğrulanacak. S-003-cep araştırma ve regresyon örneğidir. 6 pilot ve 54 ana koşunun kapsamı [G-005 protokolünde](../hafta-06/g-005-deney-plani.md) kayıtlıdır. GitHub tesliminde issue bağlantılı PR'a son commit ve yerel doğrulama kanıtları eklenecek.
