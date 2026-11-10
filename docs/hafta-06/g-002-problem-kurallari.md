# G-002 — Problem Kuralları ve Amaç

İlgili görev: G-002 ([Issue #1](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/1)). Dal: `g-002-problem-kurallari`. Ortak örnek: [S-001](ortak-senaryo.md).

**Durum:** Bu belge ekip kararına sunulan **öneridir**. Aşağıda "Kabul edildi" yazan hiçbir kural yoktur; ortak oturumda kabul edilenler `docs/kararlar.md` içine K-… kimliğiyle aktarılacak. Her kural için durum sütunu ayrıca belirtilmiştir.

## 1. Ortam, zaman ve hareket

| # | Kural | Durum |
| --- | --- | --- |
| R1 | Harita `W×H` ızgaradır. Koordinat `(x, y)`; sol üst `(0, 0)`, x sağa, y aşağı artar. Hücre `grid[y][x]` ile okunur. `#` engel, `.` serbest hücredir. | Öneri (S-001 ile uyumlu) |
| R2 | Zaman ayrıktır: `t = 0, 1, 2, …`. Tüm ajanlar aynı anda bir eylem yapar; her eylem tam bir zaman adımı sürer. | Öneri |
| R3 | Eylemler: yukarı, aşağı, sol, sağ, bekle. Çapraz hareket yoktur. Harita dışına ve engele hareket geçersizdir. | Öneri |
| R4 | Zaman adımı (planın içindeki `t`) ile hesaplama süresi (saniye) ayrı kavramlardır. Rapor ve belgelerde "2 saniye bekle" yerine "2 zaman adımı bekle" yazılır. | Öneri (proje.docx'teki ifadenin düzeltmesi) |

## 2. Çatışmalar

Bir planın geçerli olması için hiçbir ajan çifti arasında aşağıdaki iki çatışma bulunmamalıdır.

- **Düğüm çatışması:** İki ajan aynı `t` anında aynı hücrededir.
- **Kenar çatışması:** `t → t+1` adımında iki ajan birbirinin hücresine geçer (yer değiştirme).
- **Takip serbesttir (R5, öneri):** Bir ajan, aynı adımda boşaltılan hücreye girebilir (A, B'nin az önce çıktığı hücreye geçer). Bu, MAPF literatüründeki standart varsayımdır ve S-001'deki beklemeli çözüm bunu kullanır. Yasaklanırsa A*, doğrulayıcı ve deney sonuçları değişir; ekipçe açıkça kabul edilmeli.

**Düğüm çatışması örneği (S-001, doğrudan rotalar):**

| t | A | B | Bulgu |
| --- | --- | --- | --- |
| 1 | (1, 2) | (2, 1) | — |
| 2 | (2, 2) | (2, 2) | Düğüm çatışması: (2, 2), t=2 |

**Kenar çatışması örneği (S-001-K varyantı):** Aynı harita; A `(0,2) → (3,2)`, B `(3,2) → (0,2)`, ikisi de doğrudan gider.

| t | A | B | Bulgu |
| --- | --- | --- | --- |
| 0 | (0, 2) | (3, 2) | — |
| 1 | (1, 2) | (2, 2) | — |
| 2 | (2, 2) | (1, 2) | Kenar çatışması: t=1→2, (1,2)↔(2,2) |

Bu varyantta düğüm çatışması yoktur; yalnızca düğüm kontrolü yapan bir doğrulayıcı bu planı yanlışlıkla geçerli sayar. Doğrulayıcı testlerinde kullanılmalıdır.

## 3. Hedef davranışı

| # | Kural | Durum |
| --- | --- | --- |
| R6 | Ajan **rotasını bitirdiği son varışından** itibaren hedefte kalır ve hücreyi işgal eder. Çatışma kontrolü bu süreyi de kapsar. | Yiğit kabul etti (K-005), ekip doğrulaması bekliyor |
| R7 | Ajan hedefine erken varıp sonra başka ajana yol vermek için hedeften **ayrılabilir**. Ayrılış ve geri dönüş maliyete eklenir (bkz. R9). | Yiğit kabul etti (K-005), ekip doğrulaması bekliyor |
| R8 | Alt seviye A* hedefe vardığında, hedef hücrede **o anda veya daha sonra geçerli bir düğüm kısıtı ya da rezervasyon** varsa ajan orada kalamaz. Bitiş koşulu: `konum = hedef` **ve** `t > T_son`. `T_son`, hedef hücreye konmuş son düğüm kısıtının (PP'de rezervasyonunun) zaman adımıdır; `T_son` anındaki kısıt, ajanın tam o adımda hedefte olmasını yasaklar, bu yüzden en erken kalıcı varış `T_son + 1`'dir. Hedefte kısıt yoksa `T_son = -1`; hedefe başka bir ajan kalıcı park etmişse `T_son = ∞` ve yol yoktur. (Önceki metindeki "`t ≥`" yazım hatasıydı; G-003 ve kod `t > T_son` kullanır.) | Sınır düzeltmesi (K-006) |

Değerlendirilen seçenekler:

- **Hedefte kalma (önerilen):** Depo robotu senaryosuna uygun ve literatürdeki standart (benchmark'larla karşılaştırılabilir). "Hedef blokajı" başarısızlık türü yalnızca bu modelde anlamlıdır.
- **Hedefte kaybolma:** Problem kolaylaşır, darboğaz senaryoları anlamsızlaşır, literatürle karşılaştırma zorlaşır.
- **Hedefte kalır ama asla ayrılamaz:** PP'nin doğal davranışıdır ama CBS'nin tamlığını (completeness) bozar. Bu nedenle kural olarak değil, PP'nin bir sınırlaması olarak raporlanmalı.

## 4. Maliyet ve amaç fonksiyonu

| # | Kural | Durum |
| --- | --- | --- |
| R9 | Ajan `i`'nin maliyeti `C_i` = hedefe **son kez** vardığı ve bir daha ayrılmadığı zaman adımı. Bu ana kadar her hareket ve her bekleme 1 maliyettir; sonraki beklemeler 0'dır. | Öneri (S-001 ile uyumlu) |
| R10 | Birincil amaç **toplam maliyet** (Sum of Costs): `SoC = Σ C_i`. CBS bu amaca göre optimaldir. | Öneri |
| R11 | **Makespan** = `max C_i` ikincil metrik olarak raporlanır, optimize edilmez. | Öneri |
| R12 | Maliyet yalnızca bağımsız doğrulayıcıdan geçen planlar için hesaplanır. Başarısız koşuya maliyet yazılmaz (0 da yazılmaz). | Öneri (deneyler.md ile uyumlu) |

Maliyet `t = 0`'da başlar. Başlangıçta zaten hedefinde olan ajanın maliyeti 0'dır.

## 5. S-001 üzerinde kuralların uygulanması

Doğrudan rotalar t=2'de düğüm çatışması verir (Bölüm 2). Kurallar altında geçerli ve optimal bir çözüm:

| t | A | B |
| --- | --- | --- |
| 0 | (0, 2) | (2, 0) |
| 1 | (0, 2) — bekle | (2, 1) |
| 2 | (1, 2) | (2, 2) |
| 3 | (2, 2) | (2, 3) |
| 4 | (3, 2) | (2, 4) — hedef |
| 5 | (4, 2) — hedef | (2, 4) — hedefte kalır |

- `C_A = 5`, `C_B = 4` → **SoC = 9**, **makespan = 5**.
- t=2→3'te A, B'nin boşalttığı (2,2)'ye girer. Bu takiptir; R5 ile serbesttir.
- **Optimallik gerekçesi:** A'nın tek bir 4 adımlık en kısa yolu vardır (2. satır boyunca). B'nin de öyle (2. sütun boyunca). İkisi de t=2'de (2,2)'den geçmek zorundadır. Bu yüzden SoC = 8 imkânsızdır, 9 ulaşılabilir ve optimaldir. B'nin beklediği simetrik çözüm de 9 maliyetlidir.
- Doğrulama: Bu iddialar küçük bir Python betiğiyle kontrol edildi (tüm en kısa yolların sayılması ve planın düğüm, kenar, sınır, engel ve hedef kontrolü). Betik repo dışındadır. 7. hafta doğrulayıcısı yazıldığında aynı plan test vakası olarak eklenmeli.

## 6. Senaryo geçerliliği

Bir senaryo, planlayıcıya verilmeden önce şu koşulları sağlamalıdır:

| # | Koşul | Durum |
| --- | --- | --- |
| V1 | Tüm başlangıç ve hedefler harita içinde ve serbest hücrede. | Öneri |
| V2 | Başlangıçlar birbirinden farklı; hedefler birbirinden farklı. Bir ajanın başlangıcı başka ajanın hedefi olabilir. | Öneri |
| V3 | Her ajanın hedefi, diğer ajanlar yokken kendi başlangıcından erişilebilir (statik haritada BFS). | Öneri |

V1–V3 senaryonun **çözülebilir olduğunu garanti etmez**. Ajanlar birbirini kalıcı olarak engelleyebilir (örn. tek şeritli kapalı tünel).

- **Geçerli örnek:** S-001 (V1–V3 sağlanıyor).
- **Geçersiz örnek 1 (V2):** S-001'de B'nin hedefi `(4, 2)` yapılırsa iki ajanın hedefi aynı olur.
- **Geçersiz örnek 2 (V1):** S-001'de A'nın hedefi `(1, 1)` yapılırsa hedef engel hücresine düşer.
- **Geçerli ama çözümsüz örnek:** 1×3 koridor `...`; A `(0,0) → (2,0)`, B `(2,0) → (0,0)`. V1–V3 sağlanır, fakat ajanlar birbirinin yanından geçemez. Bu, "kanıtlı çözümsüzlük" örneğidir.

## 7. Arama ufku

Bekleme eylemi yüzünden uzay-zaman `(x, y, t)` grafı sonsuzdur. Bir ajana yol yoksa (örn. PP'de düşük öncelikli ajan) arama sonsuza kadar bekleyebilir.

- **Öneri (R13):** Alt seviye arama `t > T_max` olduğunda durur. `T_max = constraints.max_time() + serbest hücre sayısı`. [Ortak tasarımdaki](../tasarim.md#kısıtların-zamanı-ve-arama-ufku) `max_time()`, R8’deki hedefe özgü `T_son` değerinden ayrı, tablonun tamamına ait sonlu zamandır.
- **Gerekçe:** `max_time()` sonrasında ortam artık değişmez (statik). Statik bir ızgarada erişilebilir her hedefe serbest hücre sayısından fazla adım gerekmez. Bu yüzden sınır, var olan bir tek-ajan çözümünü kaçırmaz.
- Ufka takılan arama "çözüm bulunamadı" sayılır, çözümsüzlük kanıtı sayılmaz.

## 8. Sonuç durumları

Her koşu tam olarak bir durumla raporlanır:

| Durum | Anlamı |
| --- | --- |
| `COZULDU` | Planlayıcı plan döndürdü ve doğrulayıcı geçerli buldu. Maliyet yalnızca bu durumda kaydedilir. |
| `GECERSIZ_CIKTI` | Planlayıcı plan döndürdü ama doğrulayıcı çatışma veya kural ihlali buldu. Bu bir uygulama hatasıdır. |
| `COZUM_BULUNAMADI` | Planlayıcı zaman sınırı içinde arama bitirdi ama plan bulamadı (örn. PP'nin sıra yüzünden başarısız olması, arama ufkuna takılma). Çözümsüzlük kanıtı **değildir**. |
| `ZAMAN_ASIMI` | Duvar saati sınırı (öneri: 30 sn) doldu. |
| `GECERSIZ_SENARYO` | V1–V3'ten biri sağlanmadı; planlayıcı çalıştırılmadı. |
| `HATA` | Beklenmeyen istisna (exception). |

Kanıtlı çözümsüzlük (örneğin Bölüm 6’daki koridor), senaryoda `known_unsolvable` ile ayrı kaydedilir. Koşunun durumu korunur. Bkz. [K-009](../kararlar.md#k-009--koşu-durumu-ve-genişletme-sayaçları).

Not: CBS çözüm varsa bulur, ancak çözümsüz bir örnekte bunu kendi başına tespit edemez, zaman aşımına kadar dallanır. Bu yüzden CBS için 30 sn sınırı bir tercih değil, zorunluluktur.

## 9. Diğer teslimlere etkiler

- **G-003 (veri sözleşmeleri):** Rota `t = 0`'dan `C_i`'ye kadar konum listesi olarak temsil edilmeli; listenin bitiminden sonra ajan hedefinde kabul edilir (R6). Kısıt türleri: düğüm `(ajan, hücre, t)` ve kenar `(ajan, kaynak, hedef, t)`. A* girdisinde hedef kısıtı kuralı (R8) ve `T_max` (R13) yer almalı. Sonuç biçimi Bölüm 8'deki durumları taşımalı.
- **G-005 (deney planı):** Amaç ve maliyet R9–R12'ye göre. Başarı oranı = `COZULDU` sayısı / geçerli senaryo sayısı. Maliyet karşılaştırması yalnızca iki yöntemin de çözdüğü ortak senaryolar üzerinden yapılmalı. Ölçüt olarak S-001 için SoC = 9, makespan = 5 kullanılabilir.
- **G-007 (algoritmalar):** S-001'de CBS'nin üreteceği kısıt `(A, (2,2), t=2)` veya `(B, (2,2), t=2)` olmalı; iki dal da SoC = 9 verir. PP'de hangi ajanın önce planlandığı yalnızca bekleyen ajanı belirler, bu örnekte maliyeti değiştirmez.

## 10. Açık sorular (ortak oturumda kararlaştırılacak)

1. Takip (R5) serbest mi kalsın? Öneri: evet.
2. K-005 için ekip doğrulaması bekliyor. PP’nin daha önce planladığı ajanları yeniden planlamaması yöntemin sınırlamasıdır.
3. Birincil amaç SoC mi olsun, makespan mı? Öneri: SoC.
4. `T_max` formülü (R13) iki yöntemde de aynı mı kullanılsın? Öneri: evet, adil karşılaştırma için.
