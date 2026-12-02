# G-027 — 54 koşunun çapraz denetimi, karşılaştırması ve 11. hafta rapor taslağı

İş: [#75](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/75). Sorumlu: berkay-yalcinn. Taban: `main` `4904139`.

Bu görev yeni ana koşu üretmez. G-024, G-025 ve G-026'nın kabul edilmiş teslimlerini sabit commit'lerden değiştirmeden okur ve bütün kümeyi yeniden denetler. Ardından birleşik tablo ve grafikleri üretir ve üç rapor bölümünü tek bir taslakta birleştirir.

- Bütün sayısal tablolar: [g-027/sonuclar.md](g-027/sonuclar.md)
- Satır düzeyinde türetilmiş veri: [g-027/satirlar.csv](g-027/satirlar.csv)
- Envanter: [g-027/envanter.json](g-027/envanter.json)

---

## Bölüm A — Çapraz denetim

### A.1 Girdi envanteri

| Görev | Deney kimliği | Sabit teslim commit'i | Ölçüm (UTC, 28 Kasım) | Koşu | Kanıt dosyası |
| --- | --- | --- | --- | ---: | ---: |
| G-024 / [PR #77](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/77) | `g-024-random` | `e464942` | 12:36:14 – 12:36:15 | 18 | 21 |
| G-025 / [PR #78](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/78) | `g-025-warehouse` | `df9c658` | 12:46:13 – 12:46:19 | 18 | 21 |
| G-026 / [PR #79](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/79) | `g-026-bottleneck` | `c4e8abb` | 12:51:28 – 12:52:33 | 18 | 21 |

- **Teslim commit'leri:** [D-004](../deneyler.md#d-004--11-hafta-ana-deney-teslimlerinin-kabulü) kabul kaydından alındı.
- **Ortak üretim:** commit `b5eb4c586efc2745a4117a9495950fcf61d570d3`; manifest SHA-256 `f32458c5774feab5ce073a6cdab4804c5c25f4f31242a3597ecec883c77549f5`.
- **Ayrı deneyler:** Üç küme ayrı deneylerdir. Her birinin kendi metadata'sı vardır ve tek bir deneymiş gibi birleştirilmedi. Birleşik `satirlar.csv`'deki her satır deney kimliğini, koşu kimliğini, teslim commit'ini, ham kayıt yolunu ve ham kaydın SHA-256'sını taşır.

### A.2 Denetim aracı ve sonucu

[scripts/g027/capraz.py](../../scripts/g027/capraz.py) kaynak dosyalara yazmaz. Aile denetleyicilerini veya pilot denetleyicisini kullanmaz; mevcut temel `validate` ve senaryo modelini doğrudan kullanır.

| Denetim | Kural | Sonuç |
| --- | --- | --- |
| Envanter | Hash listesindeki her dosyanın diskteki baytları ve sabit teslim commit'indeki Git nesnesi aynı. Kanıt dizininde listede olmayan dosya yok. Hash listesi de teslim commit'iyle aynı. | 63/63 dosya eşleşti |
| Ortak koşullar | Üretim commit'i ve temiz checkout; manifest hash'i. Ortam alanları aynı: OS, makine, CPU, çekirdek, RAM, Python, paketler, eksik alan listesi. Ayarlar aynı: sezgisel, PP sırası, 30 s, sıralı yürütme, süre tanımları. Ölçüm aralıkları çakışmıyor. | Üç ailede aynı; aralıklar ayrık |
| Kapsam | 27 senaryo × 2 yöntem = 54 benzersiz koşu, her ailede 18 ve doğru aile. Pilot yok. Senaryo yolu ve hash'i manifestle aynı; yöntem eşleri aynı hash'i kullanıyor. | 54/54, yinelenen veya eksik yok |
| Rota ve maliyet | Her COZULDU planı yeniden doğrulandı; SoC/makespan son kalıcı varıştan yeniden hesaplandı. | 52/52 geçerli ve eşleşiyor |
| Başarısızlık sözleşmesi | Plan ve maliyet boş; planlayıcı durumu korunmuş. Planlama süresi sınıra ulaşmış ve tolerans içinde. `known_unsolvable` senaryo etiketinden. | 2/2 zaman aşımı doğru kayıtlı |
| Süre ve sayaç | `planning_time_s` = `stats.runtime_s` (saniye); planlama ≤ runner ≤ dış süre. A* sayaçları negatif olmayan tamsayı. PP üst seviye `None`, CBS üst seviye tamsayı. | 54/54 |
| Ortak tutarlılık | Her ailede `verify_output` (metadata ↔ CSV ↔ ham JSON). | 3/3 |
| Aile analizleriyle karşılaştırma | Birleşik tablonun 18 hücresinin her biri ailelerin kendi `sonuclar.json` çıktılarıyla karşılaştırıldı (ayrı kod yolu): başarı, payda, zaman aşımı, süre/SoC/A*/üst düğüm medyanları. | Hepsi eşit |

```bash
python scripts/g027/capraz.py --out docs/hafta-11/g-027 --check
# G-027 çapraz denetimi geçti: 3 aile, 54/54 koşu, 52 başarılı rota yeniden doğrulandı,
#   63/63 kanıt dosyası teslim commit'leriyle eşleşti, aile analizleriyle hücre hücre tutarlı
# Türetilmiş çıktılar ham kayıtlardan yeniden üretimle bayt bayt aynı
python -m pytest -q tests/test_g027_capraz.py   # 17 passed
```

**Denetimin bozuk kanıtı yakaladığının kanıtı.** [tests/test_g027_capraz.py](../../tests/test_g027_capraz.py) gerçek kanıtın geçici kopyasını bozar ve şunların yakalandığını gösterir:

- farklı makine veya Python sürümü (`cpu_model`, `python_version`);
- farklı üretim commit'i;
- tek bayt değişmiş ham kayıt (hash listesi ve teslim commit'i uyuşmazlığı);
- kayıp koşu (53 koşu);
- yinelenen aile ve koşu, çakışan ölçüm aralığı;
- duvardan geçen rota;
- 1 adım eksik yazılmış SoC;
- zaman aşımına yazılmış maliyet;
- PP'ye 0 yazılmış üst seviye sayacı.

Geliştirme sırasında bu testlerden biri araçta gerçek bir eksiği ortaya çıkardı ve eksik giderildi: Envanter, Git nesnesini yalnızca hash listesiyle karşılaştırıyordu, diskteki baytlarla karşılaştırmıyordu.

**Bağımsız kontrol hücreleri.** Her aileden en az bir hücre, testte doğrudan ham JSON'dan ayrı kodla yeniden hesaplandı ve tabloyla karşılaştırıldı:

- Rastgele / 8 ajan / CBS: başarılı süre medyanı ve n.
- Depo / 8 ajan / PP: SoC medyanı ve eşleşmiş SoC farkları.
- Darboğaz / 8 ajan / CBS: başarı/payda, zaman aşımı sayısı ve zaman aşımı hariç süre medyanı.

Üç grafiğin `<desc>` içindeki çizim verisi de tablo değerleriyle birebir karşılaştırıldı.

**Kaynak teslimlerde bulunan hata.** Bu denetimde kaynak teslimlerde düzeltme gerektiren bir hata bulunmadı; geri bildirim gerekmedi. D-004'te kabul sırasında yapılan iki rapor düzeltmesi bu taslakta esas alınır:

- G-024'teki 4 ajan PP medyanı 0,00087 s.
- G-026'daki zaman aşımı sınıflamasının sınırlı dili.

---

## Bölüm B — 11. hafta rapor taslağı

### B.1 Amaç ve problem

Proje, 32×32 ızgarada birden çok ajan için çatışmasız rota planlamayı ele alıyor. Ajanlar her adımda dört komşudan birine geçer ya da bekler; aynı hücrede bulunma ve karşılıklı yer değiştirme yasaktır. Amaç, maliyetler toplamını (SoC = Σ kalıcı varış zamanı) en aza indirmektir; makespan ikincil ölçüdür ([ortak tasarım](../tasarim.md)).

**Ortak araştırma sorusu.** Harita düzeni (dağınık engel, raf koridoru, tek geçit) ve ajan sayısı (2, 4, 8) değiştikçe Öncelikli Planlama (PP) ve Çatışma Tabanlı Arama (CBS) yöntemlerinin başarısı, planlama süresi ve yol maliyeti nasıl değişiyor?

### B.2 Yöntemler

- **PP:** Ajanları sabit sırayla (ajan kimliği) tek tek uzay-zaman A* ile planlar. Önceki ajanların rotalarını rezervasyon olarak kabul eder. Hızlıdır, ancak sabit sıra yüzünden ne optimal ne de tamdır: Çözüm varken bulamayabilir ve maliyeti düşük öncelikli ajanlara yükler.
- **CBS:** Her ajanı önce bağımsız planlar. Bulduğu çatışmayı iki kısıtla dallandırarak bir kısıt ağacında arar. Bitirdiğinde SoC açısından optimal çözüm verir; çatışma sayısı arttıkça üst seviye arama hızla büyüyebilir.
- **Uygulama:** Projedeki CBS [G-017](../hafta-09/g-017-cbs-ilk-surum.md) **temel sürümüdür** ve ilk çatışmayı dallandırır. Çatışma önceliklendirme, koridor/simetri akıl yürütmesi veya üst seviye sezgiseller yoktur.
- **Ortak bileşenler:** İki yöntem aynı A*'ı, aynı Manhattan sezgiselini ve aynı bağımsız doğrulayıcıyı kullanır.

### B.3 Deney koşulları ve tekrar üretim

- **Senaryolar:** [G-018](../hafta-09/g-018-harita-uretimi.md) üreticisiyle 27 senaryo: 3 düzen × 2/4/8 ajan × 11/22/33 tohum.
  - **Rastgele:** %20 hedef, 205 engel; gerçek oran 0,2002.
  - **Depo:** 2×6 raflar, 1 hücre koridor; gerçek oran 0,4688.
  - **Darboğaz:** Tek hücre kapılı dikey duvar, bekleme cebi yok; gerçek oran 0,0303.
- **Protokol:** [G-005](../hafta-06/g-005-deney-plani.md). Manhattan, PP kimlik sırası, yöntem başına 30 s, her senaryo/yöntem için tek ölçüm, tek makinede sırayla.
- **Ortam:** Üretim commit'i `b5eb4c5` (temiz). Windows 11, Intel Family 6 Model 154, 20 mantıksal çekirdek, 16,8 GB RAM, CPython 3.14.6. Sabitleme [#72'de](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/issues/72#issuecomment-7239294465).
- **Tekrar üretim:** Her ailenin çalıştırıcısı, denetimi ve analizi kendi teslim notunda:
  - [G-024](g-024-rastgele-ana-deney.md)
  - [G-025](g-025-depo-ana-deney.md)
  - [G-026](g-026-darbogaz-ana-deney.md)

  Birleşik tablolar `scripts/g027/capraz.py --check` ile bayt bayt yeniden üretilir.
- **Pilot:** Pilot koşular (macOS / Apple M3) bu kümeye katılmadı; süreleri karşılaştırılmadı.

### B.4 Sonuçlar

**Başarı (COZULDU / geçerli girdili koşu; her hücrede payda 3).**

| Düzen | 2 ajan PP / CBS | 4 ajan PP / CBS | 8 ajan PP / CBS |
| --- | --- | --- | --- |
| Rastgele | 3/3 / 3/3 | 3/3 / 3/3 | 3/3 / 3/3 |
| Depo | 3/3 / 3/3 | 3/3 / 3/3 | 3/3 / 3/3 |
| Darboğaz | 3/3 / 3/3 | 3/3 / 3/3 | 3/3 / **1/3** (2 zaman aşımı) |

PP 27/27, CBS 25/27. Geçersiz girdi yok.

![Başarı oranı](g-027/basari.svg)

**Planlama süresi.** Yalnızca başarılı koşuların medyanı (s); köşeli parantezde n.

| Düzen | Yöntem | 2 ajan | 4 ajan | 8 ajan |
| --- | --- | ---: | ---: | ---: |
| Rastgele | PP | 0,00044 [3] | 0,00087 [3] | 0,0031 [3] |
| Rastgele | CBS | 0,00044 [3] | 0,00084 [3] | 0,0205 [3] |
| Depo | PP | 0,00021 [3] | 0,00063 [3] | 0,0016 [3] |
| Depo | CBS | 0,00023 [3] | 0,00067 [3] | 0,0033 [3] |
| Darboğaz | PP | 0,00074 [3] | 0,0074 [3] | 0,027 [3] |
| Darboğaz | CBS | 0,0016 [3] | 0,074 [3] | 3,97 [**1**] |

Darboğaz 8 ajan CBS medyanı tek başarılı örnektir. İki zaman aşımı (30 s) medyana girmez, başarı paydasında kalır. Depo 8 ajan CBS medyanı 0,0033 s olsa da aynı hücrede bir koşu 5,79 s sürdü (`warehouse-a08-s11`); medyan bu yayılımı göstermez.

![Başarılı süre medyanı](g-027/sure.svg)

**Arama büyüklüğü.** Planlayıcının çalıştığı bütün koşular, zaman aşımı dahil.

- **CBS üst seviye dallanma medyanı (en büyük değer):**
  - Rastgele 8 ajan: 8 (13).
  - Depo 8 ajan: 4 (2 458).
  - Darboğaz: 4 ajanda 19 (107), 8 ajanda 2 984 (4 460).
- **2 ajanda:** Bütün düzenlerde medyan 0.
- **A* genişletme medyanı, 8 ajan (PP / CBS):**

  | Düzen | PP | CBS |
  | --- | ---: | ---: |
  | Rastgele | 750 | 5 671 |
  | Depo | 368 | 810 |
  | Darboğaz | 7 510 | 8 623 247 |

**Eşleşmiş maliyet.** SoC_PP − SoC_CBS, yalnızca iki yöntemin de çözdüğü senaryolarda.

| Düzen | 2 ajan | 4 ajan | 8 ajan |
| --- | --- | --- | --- |
| Rastgele | 0, 0, 0 (n=3) | 0, 0, 0 (n=3) | 6, 0, 0 (n=3) |
| Depo | 0, 0, 0 (n=3) | 0, 0, 0 (n=3) | 1, 2, 0 (n=3) |
| Darboğaz | 0, 0, 0 (n=3) | 2, 0, 3 (n=3) | 11 (**n=1**; 2 senaryo karşılaştırılamadı) |

25 eşleşmenin 19'unda SoC eşit, 6'sında CBS daha ucuz; PP'nin daha ucuz olduğu eşleşme yok. Makespan farkları senaryoya göre −3 ile +4 arasında: Rastgele `a08-s11`'de CBS'nin makespan'i daha uzun.

![Eşleşmiş SoC farkı](g-027/soc-farki.svg)

### B.5 Başarısızlık analizi

| Koşu | Durum | Sınıf | Kanıt |
| --- | --- | --- | --- |
| `main-bottleneck-a08-s11-cbs` | ZAMAN_ASIMI | Süre sınırı; algoritma 30 s içinde sonuç döndürmedi. Kod/altyapı kusuru gösteren bulgu yok. | Planlama 30,00003 s; 4 460 üst seviye dallanma; 8 623 247 A* genişletme. Plan ve maliyet boş. PP aynı senaryoda doğrulanmış SoC 274. |
| `main-bottleneck-a08-s22-cbs` | ZAMAN_ASIMI | Aynı | Planlama 30,0001 s; 2 984 dallanma; 8 820 688 genişletme. PP doğrulanmış SoC 288. |

- **Diğer durumlar:** Rastgele ve depo ailelerinde başarısız koşu yok. `COZUM_BULUNAMADI`, `GECERSIZ_CIKTI`, `HATA` veya `GECERSIZ_SENARYO` hiç gözlenmedi.
- **Zaman aşımı çözümsüzlük değil.** İki zaman aşımı çözümsüzlük kanıtı değildir: PP aynı senaryolarda bağımsız doğrulanmış plan bulmuştur. `known_unsolvable` iki kayıtta da `false`.
- **Sınıflamanın sınırı.** Sınıflama kayıtlardaki planlayıcı durumu, sayaçlar ve aynı kodun 25 doğrulanmış CBS çözümü üzerine kuruludur. Ayrıntılı arama izi yapılmadığından bir uygulama kusurunu kesin olarak dışlamaz.

**Kanıta bağlı davranış örnekleri** (ayrıntılar aile raporlarında):

- **Hedef çatışması:** Bir ajanın hedefi, daha yüksek öncelikli bir ajanın rotası üzerindeyse PP düşük öncelikli ajanı geciktirir.
  - Rastgele `a08-s11`: ajan 7, +12 adım.
  - Darboğaz `a08-s33`: ajan 2, +6 adım.

  CBS aynı çatışmayı daha ucuz bir dağılımla çözer.
- **Koridor paylaşımı (depo):**
  - Başlangıç çıkışında köşe çatışması (`a08-s11`).
  - 1 hücrelik koridorda karşılıklı geçiş (`a08-s22`).

  Bunlar 1–2 adımlık farklar doğurdu. CBS `a08-s11`'deki 1 adımlık kazanç için 2 458 dallanma ve 5,79 s harcadı.
- **Kapı sırası (darboğaz):** `a08-s33`'te PP ve CBS kapıdan son üç geçişi farklı sırayla yaptı.

### B.6 Sınırlamalar

- **Örnek sayısı:** Her düzen × ajan × yöntem hücresinde 3 tohum ve tek zaman ölçümü var. Darboğaz 8 ajan CBS'de süre ve maliyet n=1'e dayanıyor. İstatistiksel anlamlılık veya genel üstünlük iddia edilmiyor.
- **Süre:** Süre medyanları yalnızca başarılı koşulardan seçilir; zaman aşımı bu seçimi iyimser yapar ve bu yüzden başarı paydasıyla birlikte okunmalıdır. Süreler tek bir Windows makinesine ve 30 s sınırına bağlıdır. Milisaniye düzeyindeki farklar işletim sistemi gürültüsüne duyarlıdır.
- **Yoğunluk ve düzen:** Doğal engel yoğunluğu düzenle birlikte değişiyor: %20 / %46,9 / %3. Yoğunluk etkisi düzen etkisinden ayrıştırılmadı; sonuçlar her düzenin bütünü için geçerli.
- **CBS sürümü:** CBS temel sürümdür. Geliştirilmiş CBS sürümlerinin davranışı ölçülmedi.
- **Çözümsüzlük ve PP:** Zaman aşımına uğrayan iki senaryonun optimal maliyeti bilinmiyor. PP'nin başarısızlık davranışı bu kümede hiç gözlenmedi; bu, PP'nin tam olduğu anlamına gelmez.

### B.7 Sonuç

Bu kümede:

- **Rastgele ve depo:** İki yöntem de her ajan sayısında bütün senaryoları çözdü ve çoğunlukla aynı maliyeti buldu. Süreler çoğunlukla milisaniye mertebesindeydi; depo `a08-s11` CBS koşusu 5,79 s sürdü. CBS'nin maliyet üstünlüğü yalnızca 8 ajanda ve küçük (1–6 adım) kaldı.
- **Darboğaz:** Tek geçit iki yöntem arasındaki ödünleşimi belirginleştirdi.
  - CBS çözdüğü senaryolarda en büyük maliyet kazancını sağladı: 4 ajanda 2–3, 8 ajanda 11 adım.
  - Aynı düzende arama büyüklüğü ajan sayısıyla çok hızlı arttı ve 8 ajanda 3 senaryonun 2'sinde 30 s sınırında sonuç vermedi.
  - PP her senaryoda hızlı ve geçerli plan üretti; iki yöntemin de çözdüğü yedi darboğaz senaryosunun üçünde daha pahalı, dördünde eşit SoC elde etti.

Gözlenen maliyet farklarının nedenleri ham rotalarda gösterildi: PP'nin sabit sırasının hedef, koridor ve kapı çatışmalarını düşük öncelikli ajanlara yüklemesi. Bu bulgular üç tohumluk bir kümeye dayanıyor; 12. haftadaki rapor ve sunum bu sınırlarla birlikte sunulmalı.

---

## Bölüm C — 11. hafta kapanış tablosu

| Ölçüt | Durum | Kanıt |
| --- | --- | --- |
| Rastgele aile teslimi (G-024) | Kabul edildi | PR #77, D-004 |
| Depo aile teslimi (G-025) | Kabul edildi | PR #78, D-004 |
| Darboğaz aile teslimi (G-026) | Kabul edildi | PR #79, D-004 |
| 54 kaydın çapraz denetimi | Kabul incelemesinde doğrulandı | Bölüm A; `capraz.py --check`, 17 test |
| Birleşik analiz (tablo + 3 grafik) | Kabul incelemesinde doğrulandı | `docs/hafta-11/g-027/` |
| Hata analizi | Kabul incelemesinde doğrulandı | B.5 |
| Rapor taslağı | Kabul incelemesinde doğrulandı | Bölüm B |
| Ekip anlatım belgesi | Hazır; güncel kabul koşulu karşılandı | [Anlatım rehberi](ekip-anlatimi.md); 2 Aralık kullanıcı talebiyle toplantı teyidi yerine belge teslimi. Toplantı yapılmış sayılmadı. |
| Ortak kayıtlar (görev panosu, `deneyler.md`, günlük) | Güncellendi | PR #80 kabul entegrasyonu; [D-005](../deneyler.md#d-005--g-027-çapraz-analiz-kabulü) |

Raporun son tasarımı, sunum, demo/yedek video ve sunum provası 12. haftanın kapsamındadır.

---

## Doğrulama ve sınırlar

```bash
python scripts/g027/capraz.py --out docs/hafta-11/g-027 --check   # geçti, bayt bayt aynı
python -m pytest -q tests/test_g027_capraz.py                     # 17 passed
```

Tam test paketi sonucu PR açıklamasındadır.

- **Ortam:** Bu denetim Windows'ta (CPython 3.14.6) çalıştırıldı.
- **Bilinen test başarısızlığı:** Bu makinede `tests/test_pilot_audit.py::test_pilot_passes_read_only_without_planners` testinin bilinen başarısızlığı sürüyor. D-004'e göre macOS'ta geçiyor; bu iş kapsamında düzeltilmedi.


### 2 Aralık 2026 — Kabul incelemesi

İlk teslim `6af82fa` üzerinde 770 test geçti. İncelemede tüm süre/eşleşme örnekleri boşken grafik üretiminin hata vermesi ve eksik kayıt bulgusundan sonra analiz aşamasına devam edilmesi düzeltildi; üç regresyon testi eklendi. Son tam paket **773 test** geçti (macOS 27.2.1 arm64, CPython 3.13.2, pytest 9.2.0); G-027 test sayısı 20 oldu. `--check` ile 54/54 kayıt, 52/52 rota, 63/63 kaynak dosya ve türetilmiş dosyaların bayt eşitliği yeniden doğrulandı. Kaynak kanıtlar değişmedi. Raporun tüm koşuları milisaniye düzeyinde ve bütün PP çözümlerini daha pahalı gösteren genellemeleri ile depo medyanının yuvarlaması düzeltildi. Windows test sonucu yukarıda tarihsel kayıt olarak korunur; Windows yeniden çalıştırılmadı.

Kullanıcı 2 Aralık'ta gerçek ekip anlatımı teyidi yerine bir anlatım Markdown belgesini yeterli kabul etti. [K-013](../kararlar.md#k-013--11-hafta-anlatım-belgesi) bu koşul değişikliğini kaydeder; toplantı/katılım gerçekleşmiş sayılmaz. Güncel kabul koşulları karşılandı; bu teslimin main'e birleşmesi 11. hafta kapanışını tamamlar.
