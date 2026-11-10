# G-007 — Algoritma Araştırması ve Karşılaştırma

İlgili görev: G-007 ([Issue #3](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/3)). Dal: `g-007-algoritmalar`. Model kararları kaydı: [#14](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/14). Ortak örnek: [S-001](ortak-senaryo.md). Kurallar: [G-002](g-002-problem-kurallari.md). Arayüzler: [G-003](g-003-veri-sozlesmeleri.md).

**Durum:** Araştırma teslimi. Algoritmaların akışı, garantileri ve kaynakları burada. Kod G-011 (A*) ve G-012 (PP) PR'larında; CBS 9. haftada yazılacak. Model varsayımları ve ekip onayı bekleyen konular [ortak tasarımda](../tasarim.md) ayrılmıştır.

## 1. Üç algoritma bir bakışta

| | Uzay-zaman A* | Öncelikli Planlama (PP) | Çatışma Tabanlı Arama (CBS) |
| --- | --- | --- | --- |
| Ne çözer? | Tek ajan, kısıtlar altında | Bütün ajanlar, sırayla | Bütün ajanlar, birlikte |
| Durum | `(hücre, t)` | Ajan başına bir A* | Kısıt ağacı (CT) düğümü |
| Diğer ajanları nasıl görür? | `ConstraintTable` üzerinden | Öncekilerin rotaları rezervasyon olarak | Yalnızca çatışma çıkınca, kısıt olarak |
| Tam mı (çözüm varsa bulur mu)? | Ufuk içinde evet | Hayır | Evet |
| Optimal mi? | Evet (tek ajan, kabul edilebilir sezgisel) | Hayır | Evet (SoC) |
| Çözümsüzlüğü kanıtlar mı? | Ufuk içinde yol yokluğunu | Hayır | Hayır |

## 2. Uzay-zaman A*

Silver (2005), tek ajan aramasını üç boyutlu uzay-zamanda yapar ve ajanın hareketlerine bekleme hamlesini de ekler. Diğer ajanların rotaları bir rezervasyon tablosunda tutulur ve aramada geçilemez sayılır.

```text
space_time_astar(start, goal, kısıtlar, h, T_max, deadline):
    eğer başlangıç @t=0 yasak veya hedef kalıcı olarak dolu: döndür YOL_YOK
    aç = {(start, 0)} ; g(start,0) = 0
    döngü aç boş değilken:
        eğer deadline dolduysa: döndür ZAMAN_ASIMI
        (v, t) = aç'tan f = g + h(v) en küçük olanı çıkar
        eğer v == goal ve t > kısıtlar.last_block_time(goal):  döndür rota   # R8
        her hamle (bekle, ↑, ↓, ←, →) için:
            v' = hamle(v) ; t' = t + 1
            atla: v' engel/harita dışı, t' > T_max,
                  kısıtlar.is_vertex_blocked(v', t'),
                  v' ≠ v ve kısıtlar.is_edge_blocked(v, v', t)
            g(v', t') = t' ; aç'a ekle
    döndür YOL_YOK
```

**Bekleme, Manhattan sezgiseli ve maliyet ilişkisi:**
- Her hamle, bekleme dahil, 1 zaman adımı ve 1 maliyettir; bu yüzden `g = t` olur.
- Bekleme ajanı hedefe yaklaştırmaz. Manhattan değeri `h(v)` aynı kalırken `g` 1 artar ve `f = g + h` de 1 artar. Yani bekleme, "1 adım kaybetmek" olarak doğru fiyatlanır. A* beklemeyi ancak hareket etmenin daha pahalı ya da yasak olduğu yerde seçer.
- Manhattan mesafesi engelleri ve diğer ajanları yok saydığı için gerçek mesafeden büyük olamaz. Bu yüzden kabul edilebilirdir (admissible) ve A* tek ajan için en erken varışı bulur.
- Silver da temel durumda Manhattan mesafesini kullanır. Hiyerarşik sürümünde (HCA*) ise zaman boyutunu ve diğer ajanları yok sayan gerçek harita mesafesini sezgisel olarak hesaplar. Projedeki `bfs` sezgiseli (G-011) bu fikrin aynısıdır.

**Hedef koşulu (R8), #14'e not:** Hedef hücresine `T` anı için bir düğüm kısıtı konmuşsa, ajan tam o anda orada olamaz. Bu yüzden ajanın kalıcı varışı en erken `T+1`'de olabilir; koşul `t > T`'dir. G-002 R8 ve G-003 hedef testi bu sınırı kullanır. Ayrıntılı indeksler [ortak tasarımda](../tasarim.md#kısıtların-zamanı-ve-arama-ufku).

**Arama ufku:** Bekleme yüzünden uzay-zaman grafı sonsuzdur. Önerilen ortak sınır `T_max = constraints.max_time() + serbest hücre sayısı` (G-002 R13). Ufka takılan arama `YOL_YOK` döndürür; bu bir çözümsüzlük kanıtı değildir.

## 3. Öncelikli Planlama (PP)

Ma ve ark. (2019), PP'yi Erdmann ve Lozano-Pérez'e (1987) dayandırır: ajanlar önceden belirlenmiş tam bir öncelik sırasına dizilir, her biri sırayla, öncekilerin rotalarıyla çakışmayan en ucuz yolu arar.

```text
PP(senaryo, sıra, deadline):
    tablo = boş rezervasyon tablosu
    her ajan a, sıra ile:
        sonuç = space_time_astar(a.start, a.goal, tablo, h, T_max, deadline)
        eğer sonuç ZAMAN_ASIMI ise: döndür ZAMAN_ASIMI
        eğer sonuç YOL_YOK ise: döndür COZUM_BULUNAMADI (failed_agent = a)
        rota = sonuç.rota
        tablo'ya ekle: her (rota[t], t); her u→v hareketi için ters yön v→u @t;
                       a hedefte, len(rota)-1'den itibaren kalıcı
    döndür rotalar
```

**Sıra bağımlılığı:**
- Önce planlanan ajan, sonrakileri hiç bilmeden kendi en kısa yolunu alır ve hedefinde kalıcı olarak yer tutar.
- Sonraki ajan bu rotaları değiştiremez; sadece etraflarından dolaşabilir.
- Silver bu tür algoritmaların ajan sırasına duyarlı olduğunu ve bazı problem sınıflarını çözemeyeceğini açıkça belirtir.
- Ma ve ark. (2019) bunu teoremlerle gösterir:
  - Teorem 1: rastgele bir sırayla PP genel olarak eksiktir.
  - Teorem 2: en az bir sırayla çözülebilen örneklerde bile, verilen herhangi bir sıra başarısız olabilir.
  - Teorem 4: PP toplam maliyet açısından optimal değildir.
  - Teorem 3: "iyi biçimlenmiş" (well-formed) örneklerde, yani her ajanın başlangıç ve hedefinde başkasını engellemeden süresiz bekleyebildiği örneklerde, her sıra tamdır.

**S-001'de karar akışı:**

| Sıra | 1. ajan | 2. ajan | SoC |
| --- | --- | --- | --- |
| A, B | A doğrudan: (0,2)→…→(4,2), 4 adım. (2,2)@t=2 rezerve. | B (2,2)'ye t=2'de giremez; (2,1)'de 1 adım bekler, 5 adım. | 9 |
| B, A | B doğrudan, 4 adım. (2,2)@t=2 rezerve. | A 1 adım bekler, 5 adım. | 9 |

İki sırada da SoC 9 ve makespan 5, ama bekleyen ajan değişir. SoC bu örnekte optimaldir. G-012 testleri ikisini de doğruluyor.

**PP sınırını gösteren araştırma örneği (S-003-cep, G-005 pilot kapsamı dışında):** Yan cepli koridorda iki sıranın ikisinde de PP `COZUM_BULUNAMADI` veriyor, oysa referans çözücü 11 maliyetli bir çözüm buluyor (G-010, G-012). Önce planlanan ajan doğrudan gidip diğerinin başlangıcına park ediyor; ikinci ajan cebe zamanında giremiyor. Bu örnek iyi biçimlenmiş değil: her ajanın başlangıcı diğerinin hedefi ve tek koridor bu uç noktalardan geçmeden kullanılamıyor. Bu yüzden Teorem 3'le çelişmiyor, Teorem 1'in küçük bir örneği oluyor.

## 4. Çatışma Tabanlı Arama (CBS)

Sharon ve ark. (2015), CBS'yi iki seviyeli bir algoritma olarak tanımlar. Üst seviye ajanlar arası çatışmalardan oluşan bir ağaçta (CT) arama yapar; alt seviye ise her seferinde tek bir ajan için, o düğümün kısıtlarına uyan bir yol arar.

```text
CBS(senaryo, deadline):
    kök.kısıtlar = {} ; kök.rotalar = her ajan için space_time_astar(kısıtsız, deadline)
    kök aramalarından ZAMAN_ASIMI gelirse: döndür ZAMAN_ASIMI
    kök aramalarından YOL_YOK gelirse: döndür COZUM_BULUNAMADI
    kök.maliyet = SoC(kök.rotalar) ; AÇIK = {kök}
    döngü AÇIK boş değilken:
        eğer deadline dolduysa: döndür ZAMAN_ASIMI
        N = AÇIK'tan maliyeti en küçük (eşitlikte daha az çatışmalı) düğüm
        c = ilk_çatışma(N.rotalar)                 # doğrulayıcının çatışma kontrolü
        eğer c yoksa: döndür N.rotalar             # geçerli ve optimal
        her ajan a ∈ {c.a1, c.a2} için:            # iki çocuk
            yeni = N'nin kopyası + kısıt(a, c)     # düğüm: (a, v, t); kenar: (a, u→v, t)
            sonuç = space_time_astar(a, yeni.kısıtlar'ın a'ya ait olanları, deadline)
            eğer sonuç ZAMAN_ASIMI ise: döndür ZAMAN_ASIMI
            eğer rota varsa: yeni.rotalar[a] = sonuç.rota ; yeni.maliyet = SoC ; AÇIK'a ekle
    döndür COZUM_BULUNAMADI   # pratikte süre sınırı devreye girer
```

**Alt ve üst seviye ayrımı:**
- Üst seviye hiçbir zaman hücrelerde arama yapmaz; yalnızca "hangi ajana hangi yasak eklenecek" sorusunu dallandırır.
- Alt seviye her zaman tek ajanlık uzay-zaman A*'dır ve yalnızca kendi ajanının kısıtlarını görür.
- Makaleye göre üst seviye, düğümleri maliyetlerine göre sıralayan bir "en iyi önce" (best-first) aramasıdır. Düğüm maliyeti, o düğümdeki tek ajan yol maliyetlerinin toplamıdır. Eşitlikte daha az çatışmalı düğüm, sonra ilk eklenen tercih edilir.

**S-001'de karar akışı:**
1. **Kök:** A ve B doğrudan, 4'er adım, SoC 8. İlk çatışma: düğüm çatışması, A ve B, (2,2), t=2.
2. **Çocuk 1:** `(A, (2,2), 2)` kısıtı. A yeniden planlanır, 1 adım bekler (5 adım); SoC 9; çatışma yok.
3. **Çocuk 2:** `(B, (2,2), 2)` kısıtı. Simetrik; SoC 9; çatışma yok.
4. İki çocuk da SoC 9, makespan 5 ve çatışmasız. En iyi önce arama ilkini seçer ve geçerli çözümü döndürür.

**Neden 9 optimal?** Kökün 8 olması tek başına yeterli bir gerekçe değil; asıl gerekçe şu:
- Her ajanın maliyeti en az 4'tür, çünkü en kısa yolları 4 adımdır. Bu yüzden SoC ≥ 8.
- SoC = 8 olabilmesi için iki ajanın da beklemeden kendi **tek** en kısa yolunu kullanması gerekir. Bu iki yol t=2'de (2,2)'de çatışır, yani SoC = 8 geçerli bir çözüm değildir.
- Maliyetler tam sayı olduğu için alt sınır 9'dur. Bulunan çözüm 9 olduğuna göre optimum 9'dur.

Bu, G-002 Bölüm 5'teki kanıtla aynı. CBS açısından: kök düğüm (8) çatışmalı olduğu için çözüm olamaz. Çocukların maliyeti ebeveyninden küçük olamaz ve en iyi önce arama maliyeti en küçük düğümü seçer. Bu yüzden çatışmasız ilk 9'luk düğüm optimal çözümdür.

## 5. Rezervasyon ile kısıt farkı

| | PP rezervasyonu | CBS kısıtı |
| --- | --- | --- |
| Kim için geçerli? | Sonra planlanan **bütün** ajanlar | Yalnızca **bir** ajan |
| Ne zaman eklenir? | Bir ajan planlandığında, rotasının tamamı | Bir çatışma bulunduğunda, tek bir (hücre, t) ya da (kenar, t) |
| Geri alınır mı? | Hayır; önceki ajan sabit kalır | Diğer dalda o kısıt yoktur; ağaç iki ihtimali de dener |
| Hedefte kalma | Son varıştan itibaren kalıcı rezervasyon | Son varıştan sonraki doluluk çatışma taramasına dahil edilir. Kısıt ilgili ajana ve zamana eklenir. |
| Projede | `ReservationTable` (G-011) | `AgentConstraints` (G-011) |

İkisi de aynı `ConstraintTable` arayüzünü uyguladığı için aynı A* kodunu kullanır (G-003). Karşılaştırmada fark yalnızca koordinasyon yönteminden gelir.

## 6. Garantiler ve geçerli oldukları varsayımlar

| İddia | Varsayımlar | Kaynak |
| --- | --- | --- |
| A* tek ajan için en erken varışı bulur | Sezgisel kabul edilebilir (Manhattan, BFS); ufuk varış zamanını kapsıyor | A* genel sonucu; ufuk: G-002 R13 |
| CBS optimal çözüm döndürür | Amaç toplam maliyet (SoC); alt seviye optimal | Sharon ve ark. 2015, Teorem 1 |
| CBS, çözüm varsa bulur | Örnek çözülebilir; arama süreyle kesilmiyor | Sharon ve ark. 2015, Teorem 3 |
| CBS çözümsüzlüğü kendi başına tespit edemez | Ayrı bir çözülebilirlik testi önerilir | Sharon ve ark. 2015, Bölüm 5.2.2 |
| PP eksiktir ve sıraya bağlıdır | Genel MAPF | Ma ve ark. 2019, Teorem 1–2; Silver 2005 |
| PP her sırayla tamdır | Yalnızca iyi biçimlenmiş örneklerde | Ma ve ark. 2019, Teorem 3 |
| PP toplam maliyette optimal değildir | Genel MAPF | Ma ve ark. 2019, Teorem 4 |

**Zaman sınırıyla karıştırılmaması gerekenler:** CBS'nin tamlığı sınırsız zaman varsayar. 30 saniyelik sınırla durdurulan bir CBS koşusu `ZAMAN_ASIMI` olarak raporlanır; tamlık iddiasıyla çelişmez, ama bir çözüm de sayılmaz. Çözümsüz bir örnekte CBS sonsuza kadar dallanabilir; bu durumda sonucu süre sınırı belirler.

**Koşu sonucu ile senaryo etiketi ayrı tutulur** (#14, G-005):
- Bir koşunun sonucu, planlayıcının gerçekte ne yaptığını söyler. Planlayıcının `ZAMAN_ASIMI` veya `COZUM_BULUNAMADI` sonucu korunur. Geçersiz çıktı, geçersiz senaryo ve hata ayrı sonuçlardır.
- Kanıtlanmış çözümsüzlük, koşunun değil **senaryonun** bir özelliğidir. Senaryo dosyasındaki `known_unsolvable` alanında tutulur ve raporlarda ayrı bir sütun olarak verilir.
- Böylece "CBS bu senaryoda süre sınırına takıldı" ile "bu senaryonun çözümü yok" bilgisi aynı tabloda, birbirine karışmadan okunur.

## 7. Kaynaklar ve destekledikleri iddialar

1. **Sharon, G., Stern, R., Felner, A., Sturtevant, N. R. (2015).** Conflict-based search for optimal multi-agent pathfinding. *Artificial Intelligence* 219, 40–66. [PDF](https://people.engr.tamu.edu/guni/pistar/Papers/CBS-AIJ15.pdf). Destekledikleri: CBS'nin iki seviyeli yapısı, en iyi önce üst seviye ve eşitlik bozma (§4); optimallik (Teorem 1) ve tamlık (Teorem 3); çözümsüzlüğü tespit edememe (§5.2.2); SoC'nin "hedefe son kez varış" ile sayılması ve hedefte kalan ajanın başkalarını engellemesi (§2.5); çatışma sayısıyla üstel büyüyen ağaç ve sıkı bağlı ajanlarda zayıflık (§5.3).
2. **Silver, D. (2005).** Cooperative Pathfinding. *AIIDE 2005*, 117–122. [Makale sayfası](https://ojs.aaai.org/index.php/AIIDE/article/view/18726), [PDF](https://cdn.aaai.org/ojs/18726/18726-52-22369-1-10-20210928.pdf). Destekledikleri: uzay-zaman araması ve bekleme hamlesi; rezervasyon tablosu; temel sezgisel olarak Manhattan ve gerçek mesafeli sezgisel (HCA*); sıraya duyarlılık; hedefinde oturan ajanın dar koridorda haritayı kapatabilmesi.
3. **Ma, H., Harabor, D., Stuckey, P. J., Li, J., Koenig, S. (2019).** Searching with Consistent Prioritization for Multi-Agent Path Finding. *AAAI 2019*, 7643–7650. [Makale sayfası](https://ojs.aaai.org/index.php/AAAI/article/view/4758), [arXiv](https://arxiv.org/abs/1812.06356). Destekledikleri: PP'nin tanımı (Erdmann ve Lozano-Pérez 1987'ye dayanarak); eksiklik (Teorem 1–2); iyi biçimlenmiş örneklerde tamlık (Teorem 3); optimal olmayış (Teorem 4).
4. **Stern, R. ve ark. (2019).** Multi-Agent Pathfinding: Definitions, Variants, and Benchmarks. *SoCS 2019*, 151–158. [Makale sayfası](https://ojs.aaai.org/index.php/SOCS/article/view/18510). Destekledikleri: çatışma türlerinin standart adları. Bizim "kenar çatışması" dediğimiz, bu makalede **yer değiştirme (swapping) çatışması** olarak geçiyor; makalenin "edge conflict" dediği ise iki ajanın aynı kenarı aynı yönde geçmesi. Takip çatışması ayrı bir türdür; G-002'de serbest bırakılmıştır. Hedefte kalma ve hedefte kaybolma da bu makalede iki ayrı varsayım olarak tanımlanır.

## 8. Başlangıç belgesinde (proje.docx) düzeltilmesi gereken ifadeler

| Belgedeki ifade | Düzeltme |
| --- | --- |
| "Ajan A kavşakta 2 saniye beklesin" | "2 zaman adımı"; model ayrık zamanlı (G-002 R4). |
| Baseline'da "iki ajan koridorda kafa kafaya gelerek kilitlenir" | PP planlama aşamasında çalışır, robotlar yürütme sırasında kilitlenmez. Doğru ifade: "düşük öncelikli ajan için yol bulunamaz" (`COZUM_BULUNAMADI`). |
| "Ajan sayısına bağlı logaritmik arama süresi" | Süre ajan sayısıyla hızla (çoğunlukla üstel) artar; logaritmik olan grafiğin y eksenidir. |
| CBS "zaman aşımı sınırına takılmadığı sürece" tüm varyasyonları tarar | Doğru, ama eksik. Çözümsüz örnekte CBS durmaz (Sharon ve ark. §5.2.2); süre sınırı zorunludur. |
| Çatışma tanımlarında "kenar çatışması" | Literatürde "yer değiştirme (swapping) çatışması" (Stern ve ark. 2019). Belgede iki adı birlikte vermek karışıklığı önler. |
| "Kritik çatışma budaması (Cardinal Conflicts)" sezgisel eklemesi olarak | Bu, CBS'nin geliştirilmiş bir sürümüdür ve her ajanın bütün optimal yollarını tutan ek bir yapı gerektirir. Bu görevin kapsamı dışında; temel karşılaştırmadan sonra ek hedef olarak kalmalı. |
| 512×512 için "dakikalarca süren kilitlenmeler ve RAM taşmaları" | Ölçülmüş bir sonuç değil; deneyle doğrulanmadan iddia olarak yazılmamalı. |
| G-002 R8’in ilk sürümü: "`t ≥` hedefe ait son kısıtın zamanı" | "`t >`" olarak düzeltildi (Bölüm 2, K-006). |

## 9. G-003 için arayüz bilgileri

Mevcut sözleşme PP ve CBS için yeterli. CBS yazılırken şunlar gerekecek:

- **İlk çatışma fonksiyonu:** `first_conflict(plan) -> Conflict | None`, CBS için ayrı yazılmalı. CBS yalnızca en erken çatışmayı ister, doğrulayıcı ise hepsini listeler. Ayrı olması bağımsız doğrulamayı da korur: CBS'deki bir çatışma tarama hatası, doğrulayıcıyı etkilemez ve doğrulayıcı tarafından yakalanabilir.
- **Kenar çatışmasından kısıt üretimi:** `a1` için `EdgeConstraint(a1, from, to, t)`, `a2` için ters yön `EdgeConstraint(a2, to, from, t)`.
- **Hedefte bekleyen ajanla çatışma:** Rotası bitmiş ajan, `path[-1]`'de sayılarak çatışma taramasına girer. Kısıt, hedefteki ajana `(ajan, hedef, t)` olarak konur; A* bu durumda R8 sayesinde hedefe daha geç varır.
- **CT düğümü:** `{kısıtlar: ajan → AgentConstraints, rotalar, maliyet (SoC), çatışma sayısı}`. Eşitlik bozma: maliyet, sonra çatışma sayısı, sonra ekleme sırası.
- **Sayaçlar.** "Üretilen" ve "genişletilen" düğüm her iki seviyede ayrı tutulur:
  - **Genişletilen CT düğümü:** AÇIK listesinden alınıp çatışmayı çözmek için dallandırılan düğüm. Kuyrukta bekleyenler ve çözüm olarak döndürülen çatışmasız düğüm sayılmaz.
  - **Üretilen CT düğümü:** oluşturulup AÇIK listesine eklenen düğüm. Kök dahil; alt seviyede yolu bulunamadığı için eklenmeyen çocuklar sayılmaz.
  - **G-005 ile ortak tanım:** `PlannerResult.stats.high_level_nodes` genişletilen CT düğümlerini sayar. Üretilen düğümler izlenecekse `high_level_generated` ayrı tutulur. Deney tablosunda CBS üst seviye sütunu PP için uygulanamaz.
  - **Alt seviye:** `low_level_expanded` ve `low_level_generated`, bütün A* çağrılarının toplamıdır. Tanımları G-011 ile aynı: genişletilen = açık listeden çıkarılıp komşuları üretilen düğüm; üretilen = açık listeye eklenen düğüm, başlangıç dahil.
  - S-001'de CBS 3 düğüm üretir (kök ve iki çocuk), 1 düğüm genişletir (çatışmalı kök). İlk çatışmasız çocuk çözüm olarak döner.

## 10. G-005 için karşılaştırma soruları

Ana protokol 6 pilot ve 54 ana koşu içerir. Ortak sezgisel Manhattan, PP sırası ajan kimliğidir. BFS ve alternatif sıralar aşağıdaki ek deney sorularıdır ve 60 koşuya dahil edilmez.

1. Ajan sayısı arttıkça iki yöntemin başarı oranı nasıl değişiyor? Hangi noktada CBS süre sınırına takılmaya başlıyor, hangi noktada PP yol bulamamaya başlıyor?
2. İkisinin de çözdüğü senaryolarda PP'nin toplam maliyeti CBS'nin optimal maliyetinden ne kadar fazla?
3. Cepsiz ve tek hücrelik geçidi olan ana darboğaz haritalarında sonuçlar rastgele engelli ve depo haritalarına göre nasıl değişiyor?
4. **Ek deney:** PP'nin başarısı sıraya ne kadar bağlı? (`id` ve `longest_first` sıralarını, mümkünse birkaç rastgele sırayı karşılaştırmak.)
5. **Ek deney:** BFS sezgiseli, Manhattan'a göre iki yöntemde de genişletilen alt seviye düğüm sayısını ve süreyi ne kadar azaltıyor?
6. CBS'de genişletilen CT düğümü sayısı ile çalışma süresi arasındaki ilişki nedir? Bu, "çatışma sayısıyla üstel büyüme" iddiasının bizim haritalarımızdaki karşılığı olur.
7. Başarısız koşular sonuç durumuna göre (`ZAMAN_ASIMI`, `COZUM_BULUNAMADI`) her yöntem için ayrı sayılmalı ve maliyet ortalamasına girmemeli. Senaryonun `known_unsolvable` etiketi koşu durumu değildir; raporda ayrı bir sütun olarak verilir (Bölüm 6, #14).
