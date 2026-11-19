# G-021 · CBS doğrulaması

[Görev ve kabul ölçütleri](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/58) · [G-017 teslimi](../hafta-09/g-017-cbs-ilk-surum.md) · [Yeni testler](../../tests/test_cbs_regressions.py)

Sabit tohumlu **32** örneğin tamamında referans araması bitti. CBS, çözülebilir **22** örneğin tümünde bağımsız doğrulamadan geçen optimum SoC buldu. Referansın çözümsüzlüğünü kanıtladığı **10** örnekte CBS süre sınırına ulaştı. Doğrulama sonucunda CBS, ortak A*, kısıt ve çalıştırıcı kodları mevcut sürümleriyle korundu.

## Davranış kapsamı

| Davranış | [Mevcut G-017 testi](../../tests/test_cbs.py) | G-021 kontrolü |
| --- | --- | --- |
| Düğüm çatışması | S-001'de aynı kavşak hücresine giriş ayrıştırılır. | Üç ajan aynı merkezi ister. Bir ajan için farklı zamanlardaki iki düğüm kısıtı aynı dalda korunur. |
| Ters kenar çatışması | 2×2 karşılıklı geçişte her ajanın hareket yönünde, kalkış zamanına kısıt eklenir. | Tohumlu taramada dönen planların kenar çatışmaları bağımsız doğrulayıcıyla taranır. |
| Serbest takip | S-001'de bir ajan merkezi boşaltırken diğeri o adımda merkeze girer. | Tam dolu 2×2 halkada dört ajan birer adımda komşusunun boşalttığı hücreye geçer, SoC 4. Kökten çözülür. |
| Bekleme | S-001'de kavşak geçişi için bekleme gerekir. | Üç ajanlı kavşakta sıra bekleyen iki ajanla optimum SoC 9 elde edilir. |
| Son varıştan sonra hedef işgali | Kısa rota bittikten sonra uzun rotanın hedef hücresinden geçişi çatışma üretir. | Başlangıçta merkezde park edilmiş ajanın rotası bir hücrede bitse bile işgali sürer, iki geçişe yer açacak şekilde yeniden planlanır. |
| Başlangıçta hedefte olma | Ajan bir geçiş için cebine çekilip hedefine döner. | Merkezde başlayan ajan iki ayrı geçişten sonra kalıcı olarak döner, SoC 8. |
| Kardeş dal yalıtımı | Kökün iki çocuğu ayrı, tek kısıtlı tablolar kullanır. | Üçlü kavşak aynı ajanın önceki kısıtının alt dala aktarılmasını da sınar. |
| Yalnızca kısıtlanan ajanı yeniden planlama | S-001'de iki kök çağrısı ve her çocuk için yalnız ilgili ajana birer çağrı gözlenir. | Dört ajanlı halkada yalnızca dört kök A* çağrısı yapılır. |
| Ortak süre sınırı | Kontrollü saat, kök ve ikinci çocuk A* çağrısında aynı sınırı doğrular. | Kontrollü saat, çatışma taraması sırasında sınıra gelir. Tam kök yolları bulunsa da sonuç plansız `ZAMAN_ASIMI` olur. |
| Sayaçlar | S-001'de üst seviye sayaçları ve tüm A* çağrılarının toplamları gözlemlerle karşılaştırılır. | Dört ajanlı kök çözümü ve tarama sırasında zaman aşımı için `high_level_nodes=0`, `high_level_generated=1`. İkinci durumda süre sayaçta tam 1 saniye. |

Üçlü kavşakta merkeze ilk girişler 1, 2 ve 3. adımlara ayrılır. Her ajanın merkezden hedefine en az bir adımı kaldığından toplam varış maliyetinin alt sınırı `2 + 3 + 4 = 9`'dur. Test, bu maliyetle geçerli planı ve birlikte uygulanan merkez kısıtlarını gözler. Park örneğinde bir ajan merkezi ilk adımda boşaltır ve iki geçişten sonra en erken üçüncü adımda döner. Diğer iki ajanın toplam maliyeti en az `2 + 3` olduğundan optimum SoC 8'dir.

Üç odaklı test ayrıca ayrı depo kopyalarında kasıtlı olarak bozulan davranışlara karşı çalıştırıldı. Takibi yasaklamak halka testini, önceki kısıtı atmak üçlü kavşak testini, biten rotanın işgalini göz ardı etmek park testini düşürdü. Asıl sürüm bu üç kontrolü ve tarama sırasındaki süre kontrolünü geçti.

## Sabit tohumlu karşılaştırma

Her tohum için yerel `Random(seed)` kurulur. `(seed - 1) % 4` ile aşağıdaki dört şablondan biri seçilir. Serbest hücreler satır sırasıyla alınır. Başlangıçlar ve hedefler bu listeden ayrı ayrı `sample` ile tekrarsız çekilir, çekiliş sırasına göre aynı ajan kimliğine atanır. **01–16** tohumları iki ajan, **17–32** tohumları üç ajan üretir. Her şablon her grupta dört kez kullanıldı. Oluşan 32 farklı senaryonun tamamı V1–V3 denetiminden geçti.

| Şablon sırası | Boyut | Satırlar |
| ---: | --- | --- |
| 0 | 3×3 | `...`, `...`, `...` |
| 1 | 3×3 | `...`, `.#.`, `...` |
| 2 | 4×2 | `....`, `#.##` |
| 3 | 4×1 | `....` |

CBS her örnekte Manhattan sezgiseliyle **0,25 saniye** duvar saati süresi kullandı. [Kesin referans çözücü](../../tests/oracle.py), ortak durumlarda Dijkstra araması yapar ve mevcut **2.000.000 durum** iş sınırını kullanır. Üç ajanın dokuz serbest hücredeki farklı konumları ve varış bayrakları için en büyük durum uzayı `9 × 8 × 7 × 2³ = 4.032` durumdur. Test bu üst sınırı her örnekte kontrol eder. Referans araması bütçede durursa test `REFERANS_TAMAMLANMADI` ile başarısız olur. `KANITLI_COZUMSUZ` kaydı yalnızca referansın durum uzayı tükendiğinde verilir.

Her tamamlanan referans planı ve üretilen her CBS planı bağımsız `validate` kontrolünden geçer. SoC kalıcı varış adımlarının toplamıdır ve karşılaştırma ölçütüdür. Test çıktısında her vaka için harita, başlangıç ve hedef koordinatları, iki durum, SoC ve CBS doğrulama sonucu JSON olarak yazılır.

| Tohum | Ajan | Referans durumu / SoC | CBS durumu / SoC |
| ---: | ---: | --- | --- |
| 01 | 2 | `COZULDU` / 2 | `COZULDU` / 2 |
| 02 | 2 | `COZULDU` / 3 | `COZULDU` / 3 |
| 03 | 2 | `COZULDU` / 6 | `COZULDU` / 6 |
| 04 | 2 | `COZULDU` / 2 | `COZULDU` / 2 |
| 05 | 2 | `COZULDU` / 5 | `COZULDU` / 5 |
| 06 | 2 | `COZULDU` / 3 | `COZULDU` / 3 |
| 07 | 2 | `COZULDU` / 2 | `COZULDU` / 2 |
| 08 | 2 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |
| 09 | 2 | `COZULDU` / 2 | `COZULDU` / 2 |
| 10 | 2 | `COZULDU` / 8 | `COZULDU` / 8 |
| 11 | 2 | `COZULDU` / 1 | `COZULDU` / 1 |
| 12 | 2 | `COZULDU` / 2 | `COZULDU` / 2 |
| 13 | 2 | `COZULDU` / 5 | `COZULDU` / 5 |
| 14 | 2 | `COZULDU` / 3 | `COZULDU` / 3 |
| 15 | 2 | `COZULDU` / 1 | `COZULDU` / 1 |
| 16 | 2 | `COZULDU` / 1 | `COZULDU` / 1 |
| 17 | 3 | `COZULDU` / 8 | `COZULDU` / 8 |
| 18 | 3 | `COZULDU` / 7 | `COZULDU` / 7 |
| 19 | 3 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |
| 20 | 3 | `COZULDU` / 1 | `COZULDU` / 1 |
| 21 | 3 | `COZULDU` / 8 | `COZULDU` / 8 |
| 22 | 3 | `COZULDU` / 4 | `COZULDU` / 4 |
| 23 | 3 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |
| 24 | 3 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |
| 25 | 3 | `COZULDU` / 6 | `COZULDU` / 6 |
| 26 | 3 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |
| 27 | 3 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |
| 28 | 3 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |
| 29 | 3 | `COZULDU` / 4 | `COZULDU` / 4 |
| 30 | 3 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |
| 31 | 3 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |
| 32 | 3 | `KANITLI_COZUMSUZ` | `ZAMAN_ASIMI` |

| Ajan | Deneme | Referans çözüldü | Referans kanıtlı çözümsüz | Referans tamamlanmadı | CBS doğrulanmış optimum | CBS zaman aşımı |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 16 | 15 | 1 | 0 | 15 | 1 |
| 3 | 16 | 7 | 9 | 0 | 7 | 9 |
| **Toplam** | **32** | **22** | **10** | **0** | **22** | **10** |

Tarama sırasında CBS'de `COZUM_BULUNAMADI`, geçersiz senaryo, geçersiz plan ve hata sayıları sıfırdı. Tüm zaman aşımları referansla kanıtlanmış çözümsüz senaryolarda görüldü. CBS'nin süre sınırında durması, ortak durum uzayını tüketen referans aramasından ayrı kaydedilir. Bulgular bu küçük haritalar, tohumlar ve süre sınırıyla sınırlıdır.

## Tekrar komutları ve pilot sürümü

Test revizyonu `1dff4e7dfb107b740bc7c8f091f4de85f872348e`, o sırada GitHub'daki `main` olan `4dcf5b9fd7b2d2ed869f31f17716432ad5d95afe` üzerine kuruldu. Ortam macOS 27.2.1, Apple M3 (arm64), Python 3.13.0 ve pytest 9.2.0. Komutlar depo kökünde pytest kurulu Python ortamıyla çalıştırıldı.

```sh
python -m pytest -q -s tests/test_cbs_regressions.py
python -m pytest -q tests/test_cbs.py -k sure_sinirini
python -m pytest -q tests/test_cbs_regressions.py -k sure_dolarsa
python -m pytest -q
python -m mapf scenarios/S-001.json --planner cbs
python -m mapf scenarios/S-001-K.json --planner cbs
python -m mapf scenarios/S-003-cep.json --planner cbs
python -m mapf scenarios/S-001.json --agents 0
python -m mapf scenarios/S-001.json --planner pp
```

Yeni dosyadaki **36** test ve tam paketteki **696** test geçti. Kontrollü süre sınırı komutları sırasıyla iki ve bir test geçirdi. S-001, S-001-K ve S-003-cep için doğrulanmış CBS SoC değerleri sırasıyla **9, 8 ve 11** oldu. Mevcut optimum testleri bu maliyetleri hem Manhattan hem BFS ile doğruladı. S-001 CLI koşusunda tek ajan SoC **4**, PP SoC **9** verdi.

G-020 pilotu için doğrulanan aday `1dff4e7dfb107b740bc7c8f091f4de85f872348e` revizyonunun içerdiği CBS sürümüdür. Nihai pilot bu doğrulamayı içeren kabul edilmiş revizyonla, [G-005 protokolündeki](../hafta-06/g-005-deney-plani.md) 30 saniye süre sınırında yürütülür. S-003-cep araştırma ve regresyon girdisi olarak kullanıldı.
