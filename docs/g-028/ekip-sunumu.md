# CBS iki zor darboğazı nasıl çözdü?

**Ekip sunumu · G-028 · 13 Aralık 2026**

## 1. Bir kapı, sekiz robot, 30 saniye

İki odanın arasındaki tek geçidi karşılıklı kullanan robotları düşünün. A ile B aynı anda kapıya gelirse CBS iki olasılığı inceler. Bir dalda A, diğerinde B o anda kapıya giremez.

Temel CBS ilk çatışmadan başlar. Üç adet 8 ajanlı darboğaz senaryosunun ikisinde 30 saniye içinde plan bulamadı. PP bu ikisini de çözmüştü. **Zaman aşımı, problemin çözümsüz olduğunu göstermez.**

---

## 2. Önce hangi çatışmayı çözmeliyiz?

Bir çatışmada A başka bir yoldan aynı sürede gidebiliyorsa toplam maliyet artmadan ilerleyebiliriz. Başka bir çatışmada ise kimi kısıtlarsak kısıtlayalım en az bir adım kaybederiz. Bu ikinci çatışmaya **kardinal** diyoruz. CBS'ye önce bunu ele almayı öğrettik.

- **Önbellek** aynı ajan ve kısıtlar için hesaplanan rotayı tekrar kullanır.
- **Kardinal öncelik** iki dalın da maliyeti artırdığı çatışmaları öne alır.
- **Bypass** aynı maliyetle daha az çatışma yaratan rotayı yeni dal açmadan kullanır.
- **BFS** duvarları hesaba katarak A* aramasına hedefe kalan mesafeyi bildirir.

[Boyarski ve arkadaşlarının ICBS çalışmasından](https://ijcai.org/proceedings/2015/110) çatışma önceliği ve bypass fikirlerini aldık. Bizim uygulamamız iki dalın maliyetini A* ile sınar. ICBS'nin ajan birleştirme özelliğini uygulamadık.

---

## 3. Hangi değişiklik ne kazandırdı?

Üç harita türü × üç ajan sayısı (2, 4, 8) × üç tohum × beş ayar = **135 koşu**. Her satır bir önceki satırın üzerine bir değişiklik ekliyor.

| CBS ayarı | Çözülen | Ortak 25 senaryoda toplam süre | Dallanma |
|---|---:|---:|---:|
| Temel | 25/27 | 6,995 sn | 3.409 |
| + Önbellek | 25/27 | 0,834 sn | 3.409 |
| + Kardinal öncelik | 27/27 | 0,520 sn | 354 |
| + Bypass | 27/27 | 0,504 sn | 186 |
| Manhattan yerine BFS | 27/27 | 0,379 sn | 182 |

Önbellek aynı aramayı hızlandırdı. **Kardinal öncelik eklenince iki zaman aşımı da ortadan kalktı.** Ortak 25 senaryoda ilk ve son ayar arasında toplam planlama süresi %94,6, dallanma %94,7 azaldı. Robotların bekleme dahil toplam yol maliyeti (SoC) her eşleşmede aynı kaldı.

---

## 4. Canlı demoda neye bakalım?

| 8 ajanlı darboğaz | Temel CBS | Önbellek + kardinal | Bypass ve BFS de eklenince | PP / CBS maliyeti |
|---|---:|---:|---:|---:|
| Tohum 11 | Zaman aşımı | 3,452 sn | 0,301 sn | 274 / 260 |
| Tohum 22 | Zaman aşımı | 21,994 sn | 3,471 sn | 288 / 288 |

İlk örnekte CBS, PP'ye göre toplam 14 adım kazandırdı. İkinci örnekte iki yöntem aynı maliyeti buldu.

```sh
python -m mapf scenarios/generated/bottleneck-a08-s11.json --planner cbs --cbs-strategy cardinal-bypass --heuristic bfs
```

**Neden varsayılanı değiştirmedik?** Kazancın büyük bölümü birkaç zor senaryodan geliyor. Kolay haritalarda BFS tablosunu hazırlamak ek süre alabiliyor. Her ayar bir kez ölçüldü. 12–20 ajan bu deneyin dışında.

### Kaynaklar

- **Yöntem** — Boyarski, E. vd. (2015). [ICBS: Improved Conflict-Based Search Algorithm for Multi-Agent Pathfinding](https://ijcai.org/proceedings/2015/110). IJCAI.
- **Ölçümler** — [D-006 deney kaydı](../deneyler.md#d-006--cbs-çatışma-önceliği), [135 ham koşu](runs.jsonl) ve [önceki PP sonuçları](../hafta-11/g-027/satirlar.csv).
- **Uygulama** — [Tasarım](../tasarim.md#g-028--cbs-seçenekleri) ve [PR #81](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/81).
