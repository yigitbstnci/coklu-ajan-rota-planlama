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
- Veri katmanı (G-008), bağımsız plan doğrulayıcı (G-009), dört senaryo ve referans çözücü (G-010) ile tek ajanlı uzay-zaman A* (G-011) ana dalda. Çok ajanlı planlayıcılar sonraki PR’larda incelenecek.
- 7. hafta [iki aşamada](docs/is-takibi.md#model-kararları-ve-kod-entegrasyonu) yürütülür. Önce PP’den bağımsız tek ajanlı ilk bütün (#32), ardından PP ve çok ajan entegrasyonu.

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

Zamanlanmış kontrol ve GitHub auto-merge kullanılmaz. İnsan incelemesi gereken durumlarda bu şart korunur; Agents değerlendirmesi bağımsız bir insan hesabının onayı gibi gösterilmez. Ayrıntılı agent kuralları [AGENTS.md](AGENTS.md) dosyasındadır. Ekip üyelerinin repo erişimi, GitHub kullanıcı adları belirlendiğinde ayrıca düzenlenecek.

## Çalıştırma

G-008 ile harita/ajan/senaryo veri katmanı ana dala alındı ([PR #8](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/8)). Tek ajanlı ilk çalışan bütünle bir senaryonun seçilen ajanı tek komutla uzay-zaman A* ile planlanıp bağımsız olarak doğrulanabilir. Çok ajanlı koşu (öncelikli planlama) henüz ana dalda değildir.

Python 3.10 veya üstü gerekir. Depo kökünde ayrı bir ortam oluşturup testleri çalıştır:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
python -m pytest -q
```

Windows'ta ortam etkinleştirme komutu `.venv\Scripts\activate` olur. G-011 entegrasyonunda macOS/Python 3.13.2 ile 430 test geçti. Testler veri katmanını, bağımsız doğrulayıcıyı, referans çözücüyü, kısıtları ve uzay-zaman A*'ı kapsar.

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

| Yol | İçerik |
| --- | --- |
| `mapf/core/` | Harita, senaryo, kısıtlar (`ConstraintTable`), sonuç durumları |
| `mapf/search/` | Sezgiseller (Manhattan, BFS) ve uzay-zaman A* |
| `mapf/planners/` | Tek ajan A* koordinatörü (`single_agent.py`), öncelikli planlama (`prioritized.py`) ve ortak sonuç tipi (`result.py`) |
| `mapf/validate.py` | Bağımsız plan doğrulayıcı (planlayıcı kodunu içe aktarmaz) |
| `mapf/runner.py` | Senaryo → planlayıcı → doğrulama akışı ve nihai durum |
| `mapf/__main__.py` | Komut satırı ve sonuç gösterimi |
| `scenarios/` | Elle kurulmuş senaryolar ve beklenen optimal maliyetleri |
| `tests/` | Testler; `tests/oracle.py` küçük senaryolar için kesin referans çözücü |
