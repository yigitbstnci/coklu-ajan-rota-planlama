# G-003 — Harita, Veri ve Arayüz Sözleşmeleri

İlgili görev: G-003 ([Issue #2](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/2)). Dal: `g-003-veri-sozlesmeleri`. Ortak örnek: [S-001](ortak-senaryo.md). Dayandığı kurallar: [G-002 önerisi](g-002-problem-kurallari.md) (R1–R13, V1–V3, sonuç durumları).

**Durum:** Öneri. G-002 henüz kabul edilmediği için oradaki kurallar burada **varsayım** olarak kullanılmıştır. Bir kural değişirse etkilenen alanlar Bölüm 9'da listelenmiştir. Kod adları İngilizce, durum değerleri G-002'deki Türkçe adlarla yazılmıştır. Bu belge kod içermez; aşağıdaki imzalar 7. haftada uygulanacak sözleşmelerdir.

## 1. Temel kurallar

| Konu | Sözleşme |
| --- | --- |
| Hücre | `Cell = (x, y)`, iki tam sayı. Sol üst `(0, 0)`; x sağa, y aşağı artar. JSON'da `[x, y]`. |
| Sınırlar | `0 ≤ x < width`, `0 ≤ y < height`. Harita dışı her hücre engel gibi davranır. |
| Izgara erişimi | Satır listesinde `rows[y][x]`; NumPy'da `blocked[y, x]`. (Satır önce y'dir; `blocked[x, y]` yazmak en olası hatadır.) |
| Zaman | `t` tam sayı, `t = 0` başlangıç. Rota listesinde indeks = zaman: `path[t]`. |
| Ajan kimliği | `0 … k-1` tam sayı. Görselleştirme ve belgeler için isteğe bağlı `name` (örn. `"A"`). |

## 2. Veri tipleri

### Harita (`Grid`)

| Alan | Tür | Anlamı |
| --- | --- | --- |
| `width`, `height` | int | Boyut. |
| `rows` | list[str] | `height` adet, her biri `width` uzunlukta; `#` engel, `.` serbest. |
| `blocked` | bool dizi `(height, width)` | Kod içinde `rows`'tan türetilir; dosyaya yazılmaz. |

### Ajan ve senaryo (`Agent`, `Scenario`)

| Alan | Tür | Anlamı |
| --- | --- | --- |
| `id` | str | Senaryo kimliği, örn. `"S-001"` veya `"random-p20-k8-s3"`. |
| `grid` | Grid | Satır içi harita. |
| `agents` | list[Agent] | Her biri `{id, name?, start: Cell, goal: Cell}`. |
| `known_unsolvable` | bool | Çözümsüzlüğü kanıtlanmış senaryolar için ayrı meta veri. Alan yoksa varsayılan `false`. |
| `generator` | obj \| null | Üretilen senaryolarda `{type, params, seed, version}`; elle yazılanlarda `null`. |
| `description` | str (isteğe bağlı) | Senaryonun hangi durumu sınadığını açıklayan metin. |
| `expected` | obj (isteğe bağlı) | Referans sonucu olan çözülebilir örneklerde `{optimal_soc, reference_plan}`. `reference_plan` aşağıdaki plan JSON'u sözleşmesine uyar. |

Senaryo dosyası JSON'dır, `scenarios/` altında saklanır. Üretilen senaryolar da diske yazılır. Böylece deneyler üretici kodu değişse bile aynı veriyle tekrar edilebilir (deneyler.md: "gerçek senaryo verisi de saklanmalı").

G-010 örneklerinde çözümsüzlük kanıtı `known_unsolvable: true` ile gösterilir ve `expected` alanı eklenmez. `description` ve `expected` yükleme ve kaydetme sırasında senaryo meta verisi olarak korunur.

### Rota ve plan (`Path`, `Plan`)

| Alan | Tür | Anlamı |
| --- | --- | --- |
| `Path` | list[Cell] | `path[0] = start`, `path[-1] = goal`. Ardışık iki hücre aynıdır (bekleme) veya 4-komşudur. |
| `Plan` | dict[int, Path] | Ajan kimliğinden rotasına. |

Ek kurallar:

- Liste bittikten sonra ajan sonsuza kadar `path[-1]`'de kabul edilir (G-002 R6). Doğrulayıcı, rotası kısa olan ajanı daha uzun rotaların bitişine kadar hedefinde varsayar.
- Planlayıcılar rotanın sonundaki gereksiz hedef beklemelerini kırpar. Böylece ajan maliyeti `C_i = len(path) - 1` olur. Doğrulayıcı maliyeti bu kırpmaya güvenmeden kendisi de hesaplar (Bölüm 5).

### Kısıtlar (CBS) ve rezervasyonlar (PP)

| Tip | Alanlar | Anlamı |
| --- | --- | --- |
| `VertexConstraint` | `agent, cell, t` | `agent`, `t` anında `cell`'de olamaz. |
| `EdgeConstraint` | `agent, from_cell, to_cell, t` | `agent`, `t → t+1` adımında `from_cell`'den `to_cell`'e geçemez. |
| `Conflict` | `kind ∈ {VERTEX, EDGE}, a1, a2, cell \| (from_cell, to_cell), t` | Doğrulayıcının ve CBS'nin bulduğu çatışma. EDGE için hücreler `a1`'in hareket yönündedir. |

PP rezervasyon tablosu üç şey tutar:

- Düğüm rezervasyonları `(cell, t)`.
- Kenar rezervasyonları `(from_cell, to_cell, t)`.
- Kalıcı rezervasyonlar `cell → t_park`: daha önce planlanan bir ajan, `t_park`'tan itibaren sonsuza kadar hedefinde durur.

### Ortak arayüz: `ConstraintTable`

İki yöntemin **aynı A*'ı** kullanabilmesi için A* kısıtları tek bir arayüz üzerinden sorgular. PP'nin rezervasyon tablosu da, CBS'nin bir ajana ait kısıt kümesi de bu arayüzü uygular:

```text
ConstraintTable
  is_vertex_blocked(cell, t) -> bool
  is_edge_blocked(from_cell, to_cell, t) -> bool
  last_block_time(cell) -> int | ∞ # son düğüm yasağı; yoksa -1, kalıcıysa ∞ (R8)
  max_time() -> int                # sonlu ufuk hesabı (R13, bkz. ortak tasarım)
```

Kalıcı rezervasyon `t ≥ t_park` için `is_vertex_blocked = True` döner. Bu yüzden `last_block_time` sonsuzdur ve A* o hücrede duramaz.

## 3. Bileşen imzaları

### Uzay-zaman A*

```text
space_time_astar(grid, start, goal, constraints: ConstraintTable = EMPTY,
                 heuristic: Heuristic | None = None,
                 t_max: int | None = None, deadline: float | None = None)
    -> SearchResult
SearchResult = { status, path: Path | None, expanded: int, generated: int }
status ∈ { BULUNDU, YOL_YOK, ZAMAN_ASIMI }
```

- **Durum:** `(cell, t)`. Bekleme `(cell, t) → (cell, t+1)` geçişidir, maliyeti 1'dir.
- **Hedef testi (R8):** `cell == goal` ve `t > constraints.last_block_time(goal)`.
- **Arama ufku (R13, [ortak tasarım](../tasarim.md#kısıtların-zamanı-ve-arama-ufku)):** Ufkun ötesindeki ardıllar kuyruğa eklenmez. Varsayılan `t_max = constraints.max_time() + serbest_hücre_sayısı`.
- **`YOL_YOK`:** Açık liste ufuk içinde tükendi. Çözümsüzlük kanıtı değildir.
- **`ZAMAN_ASIMI`:** `time.perf_counter()` değeri `deadline` sınırına ulaştı. Sınır arama öncesinde ve her arama döngüsünde kontrol edilir.
- **Sayaçlar:** `expanded`, ardılları aranan düğüm sayısıdır. Çözüm olarak dönen hedef ve ardılları aranmayan ufuk düğümü genişletme sayılmaz. `generated`, kuyruğa eklenen düğüm sayısıdır ve kuyruğa alınan başlangıç düğümünü içerir. G-005 koşu metriği bütün A* çağrılarının `expanded` toplamını kullanır.

`Heuristic = cell → float`. `HeuristicTable.for_goal(goal)` hedef için bu fonksiyonu verir. İki seçenek vardır:

- `manhattan`: Varsayılan sezgisel. Mesafeyi doğrudan hesaplar.
- `bfs`: Her hedef için engelleri hesaba katan geriye doğru BFS, bir kez hesaplanıp önbelleğe alınır. Erişilemeyen hücrenin sezgisel değeri sonsuzdur.

İkisi de kabul edilebilir (admissible) olduğundan A*'ın optimal yolu bulma garantisi korunur.

### Koordinatörler

```text
plan(scenario, time_limit_s: float, options: dict) -> PlannerResult
PlannerResult = {
  status ∈ { COZULDU*, COZUM_BULUNAMADI, ZAMAN_ASIMI },
  plan: Plan | None,
  stats: { runtime_s, low_level_expanded, low_level_calls, high_level_nodes, ... },
  info:  { ... yönteme özel: PP için priority_order ve failed_agent; CBS için ct_size ... }
}
```

`*` Planlayıcının `COZULDU` demesi bir **iddiadır**. Nihai durumu çalıştırıcı (runner), doğrulayıcının sonucuna göre verir (Bölüm 4).

- **PP:** `options.priority` (öncelik sırası). Varsayılan: kimlik sırası. 6. haftada değerlendirilecek alternatif: "uzun yol önce". Bir ajan `YOL_YOK` alırsa durum `COZUM_BULUNAMADI` olur ve `failed_agent` kaydedilir.
- **CBS:** Kök düğümde her ajan kısıtsız planlanır. İlk çatışma bulunur. İki çocuk düğüm oluşur, her biri çatışan ajanlardan birine `VertexConstraint` veya `EdgeConstraint` ekler. Yalnızca o ajan yeniden planlanır. Düğümler SoC'ye göre seçilir. `high_level_nodes` = genişletilen kısıt ağacı (CT) düğümü sayısı. Sadece çatışmayı çözmek için dallandırılan düğümler sayılır. PP için ölçüm uygulanamaz (raporda boş).

### Bağımsız doğrulayıcı

```text
validate(scenario, plan) -> ValidationReport
ValidationReport = { valid: bool, violations: list[Violation], soc: int | None, makespan: int | None }
Violation.kind ∈ { EKSIK_AJAN, BILINMEYEN_AJAN, GECERSIZ_PLAN_BICIMI,
                   YANLIS_BASLANGIC, YANLIS_HEDEF, SINIR_DISI, ENGEL,
                   GECERSIZ_HAREKET, DUGUM_CATISMASI, KENAR_CATISMASI }
```

- Doğrulayıcı planlayıcı kodunu **içe aktarmaz**; yalnızca senaryo ve plan verisini okur. Böylece A*'daki bir hata doğrulayıcıya bulaşamaz.
- Tek ajanlı ihlallerde kimlik `agent` alanında verilir. Senaryoda olmayan tamsayı kimlik `BILINMEYEN_AJAN` olarak raporlanır. Plan eşlemesi, ajan kimliği, rota veya hücre biçimi geçersizse `GECERSIZ_PLAN_BICIMI` döner. Kimliği güvenle belirlenebilen biçim hatalarında `agent`, hatalı hücre için ayrıca zaman indeksi `t` bulunur.
- Plan JSON'unda üst düzey öğe nesnedir. Ajan anahtarı tamsayının ondalık metin gösterimidir (örn. `"0"`). Tekrarlanan anahtarlar ve `"00"` gibi alternatif gösterimler reddedilir. Rota bir dizidir ve her hücre tam iki tamsayı içerir. Boolean, ondalıklı sayı veya metin koordinatları dönüştürülmeden reddedilir. Okuyucu biçim hatasında `ValueError` verir.
- Maliyeti R9'a göre kendisi hesaplar: `C_i` = ajanın hedefe son vardığı ve bir daha ayrılmadığı `t`. `soc` ve `makespan` yalnızca `valid = True` ise doldurulur.

### Senaryo geçerlilik denetimi

```text
check_scenario(scenario) -> list[str]
```

V1–V3'ü (G-002) denetler. Boş liste geçerli demektir. Planlayıcıdan önce çalışır.

## 4. Bilgi akışı ve nihai durum

```text
scenario.json ─► check_scenario ──hata──► GECERSIZ_SENARYO
                      │ geçerli
                      ▼
                 planner.plan ──istisna──► HATA
                      │ PlannerResult
        ┌─────────────┼──────────────────────────┐
   plan var      COZUM_BULUNAMADI           ZAMAN_ASIMI
        ▼             (olduğu gibi)            (olduğu gibi)
    validate
   ┌────┴─────┐
 valid      değil
 COZULDU   GECERSIZ_CIKTI
 (+soc, makespan)
```

Kanıtlı çözümsüzlük (G-002 Bölüm 6’daki koridor gibi) senaryo meta verisinde `known_unsolvable: true` olarak ayrı taşınır. Çalıştırıcı bu bilgiye bakarak planlayıcının `COZUM_BULUNAMADI` veya `ZAMAN_ASIMI` sonucunu değiştirmez.

## 5. S-001 örneği

**Senaryo** (`scenarios/S-001.json`):

```json
{
  "id": "S-001",
  "grid": {
    "width": 5, "height": 5,
    "rows": [".....", ".#.#.", ".....", ".#.#.", "....."]
  },
  "agents": [
    {"id": 0, "name": "A", "start": [0, 2], "goal": [4, 2]},
    {"id": 1, "name": "B", "start": [2, 0], "goal": [2, 4]}
  ],
  "generator": null
}
```

**Geçerli plan (beklemeli).** A, t=0→1 arasında bekler; ilk iki eleman aynıdır:

```json
{
  "0": [[0, 2], [0, 2], [1, 2], [2, 2], [3, 2], [4, 2]],
  "1": [[2, 0], [2, 1], [2, 2], [2, 3], [2, 4]]
}
```

Doğrulama raporu: `{"valid": true, "violations": [], "soc": 9, "makespan": 5}`. B'nin rotası t=4'te biter; doğrulayıcı B'yi t=5'te de (2, 4)'te varsayar.

**Düğüm çatışmalı plan** (doğrudan rotalar), raporun ihlal kısmı:

```json
{"valid": false, "soc": null, "makespan": null, "violations": [
  {"kind": "DUGUM_CATISMASI", "a1": 0, "a2": 1, "cell": [2, 2], "t": 2}
]}
```

**Kenar çatışması** (S-001-K: aynı harita; A `(0,2) → (3,2)`, B `(3,2) → (0,2)`):

```json
{
  "0": [[0, 2], [1, 2], [2, 2], [3, 2]],
  "1": [[3, 2], [2, 2], [1, 2], [0, 2]]
}
```

```json
{"valid": false, "soc": null, "makespan": null, "violations": [
  {"kind": "KENAR_CATISMASI", "a1": 0, "a2": 1, "from": [1, 2], "to": [2, 2], "t": 1}
]}
```

**CBS kısıtı:** S-001'deki düğüm çatışması için iki çocuk düğüm `VertexConstraint(agent=0, cell=(2,2), t=2)` ve `VertexConstraint(agent=1, cell=(2,2), t=2)` olur. İkisinin de çözüm maliyeti 9'dur (G-002 Bölüm 5).

## 6. Harita üretim taslakları

Hepsi `(width, height, params, seed) → Grid` biçimindedir ve `numpy.random.default_rng(seed)` kullanır. Varsayılan boyut 32×32'dir.

1. **Rastgele engel (`random`).** `params: {density ∈ {0.1, 0.2, 0.3}}`. Tam olarak `round(density · W · H)` hücre, yerine koymadan seçilerek engel yapılır. Böylece oran her tohumda aynıdır; Bernoulli örneklemede oran tohumdan tohuma oynardı. Ajanlar yalnızca **en büyük bağlı bileşenden** seçilir; bu V3'ü kendiliğinden sağlar.
2. **Depo (`warehouse`).** `params: {shelf_w, shelf_h, aisle}`. Örnek: 32×32, kenarda 1 hücrelik çevre koridoru, `shelf_w × shelf_h` (örn. 2×6) raf blokları, aralarında `aisle` (örn. 1) genişliğinde koridorlar. Hedefler raf bloklarına bitişik koridor hücrelerinden seçilebilir; bu tercih G-005'e bırakılmıştır.
3. **Darboğaz (`chokepoint`).** `params: {door_width = 1, pockets}`. Ortada dikey bir duvar haritayı iki odaya böler; duvarda `door_width` genişliğinde tek bir kapı vardır. Kapının iki yanına `pockets` adet 1 hücrelik yan cep (bekleme alanı) açılır. Başlangıçlar bir odadan, hedefler karşı odadan seçilir. Böylece her ajan kapıdan geçmek zorunda kalır.

**Ajan yerleştirme (üç harita için ortak):** Serbest hücrelerden `k` başlangıç ve `k` hedef yerine koymadan seçilir. Başlangıçlar kendi aralarında, hedefler kendi aralarında farklıdır (V2). Senaryo `check_scenario`'dan geçmezse aynı tohumdan türetilen bir sonraki alt tohumla yeniden denenir ve deneme sayısı meta veriye yazılır.

## 7. Önerilen kod yerleşimi (7. hafta)

```text
mapf/
  core/        grid.py, scenario.py (Scenario, Agent, JSON okuma/yazma, check_scenario)
               constraints.py (VertexConstraint, EdgeConstraint, Conflict, ConstraintTable)
  search/      astar.py (space_time_astar), heuristics.py
  planners/    prioritized.py, cbs.py
  validate.py  (yalnızca core/'u içe aktarır)
  maps/        random_map.py, warehouse.py, chokepoint.py
scenarios/     S-001.json, S-001-K.json, ...
tests/         test_validate.py, test_astar.py, ...
```

7. hafta hedefi (S-001 tek ajan → A* → doğrulama → gösterim) yalnızca `core/`, `search/` ve `validate.py`'ye ihtiyaç duyar.

## 8. Sınırlar ve kapsam dışı

- Bu belge algoritma veya üretici kodu içermez.
- Sonuç kaydı (CSV sütunları, tohum listesi, metrik tanımları) G-005'e bırakılmıştır. Burada yalnızca `PlannerResult.stats` alanlarının adları önerilmiştir.
- Moving AI `.map` biçimini okuyan bir dönüştürücü ileride eklenebilir; biçim uyumlu tutulmuştur (her satırda bir harita satırı).

## 9. Açık noktalar ve diğer teslimlere etkiler

- **G-002'ye bağımlılık:** Takip yasaklanırsa (R5) doğrulayıcıya yeni bir ihlal türü ve A*'a yeni bir kısıt kontrolü eklenir. Hedefte kaybolma seçilirse (R6) rota sonu varsayımı ve kalıcı rezervasyonlar kalkar.
- **G-007:** `ConstraintTable` arayüzünün PP ve CBS'ye yeterli olup olmadığı kontrol edilmeli. Özellikle CBS'de bir ajanın hedefe konmuş ileri zamanlı kısıtı (R8) burada `last_block_time` ile karşılanıyor.
- **G-005:** Sayaç tanımları (`expanded` ve `generated`, alt ve üst seviye), `runtime_s`'in senaryo okumayı ve doğrulamayı kapsayıp kapsamadığı, tohum türetme kuralı.
- **Açık soru:** Senaryoda harita satır içi mi kalsın, yoksa ayrı `.map` dosyasına mı referans verilsin? Öneri: satır içi; dosyalar küçük ve tek dosya tekrar üretimi kolaylaştırır.
