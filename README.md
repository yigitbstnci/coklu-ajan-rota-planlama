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

- Proje başlangıç (initial) aşamasında; 6. haftanın çalışmaları henüz başlamadı. Repo ve belge düzeninin kurulmuş olması haftalık teknik hedeflerin tamamlandığı anlamına gelmez.
- Başlangıç belgesi okundu ve dokümantasyon düzeni oluşturuldu.
- Uygulama kodu, doğrulanmış çalıştırma komutu veya gerçekleştirilmiş deney henüz yok.
- Kaynak belgedeki teknik öneriler ve performans iddiaları, uygulama ve araştırmayla doğrulanmayı bekliyor.
- Sonraki iş: problem kurallarını netleştirmek ve dört kişilik görev dağılımını belirlemek. Ayrıntılar görev panosunda.

## Dört kişilik çalışma düzeni

Aşağıdaki alanlar iş bölümü önerisidir; kişi ataması veya kabul edilmiş sabit rol dağılımı değildir. Ekip üyeleri inceleme ve entegrasyon sırasında birbirinin alanına katkı verebilir.

Çalışma modeli: Ana sorumluluk alanları korunur; her haftanın somut işleri, önceki haftanın gerçek çıktısına ve ekip üyelerinin müsaitliğine göre dört kişiye dağıtılır. Sohbette verilen 7. hafta dağılımı yalnızca örnektir; aktif veya atanmış görev değildir. [6. hafta dağılımı](docs/hafta-06/README.md) hazırdır; Kişi 1–4 geçici etiketlerdir ve gerçek isim atamaları beklenmektedir.

| Önerilen iş alanı | Ana çıktı | İnsan sorumlu |
| --- | --- | --- |
| Ortam ve doğrulama | Harita üretimi, senaryo biçimi, bağımsız rota/çatışma doğrulayıcısı | Atanmadı |
| Ortak yol bulucu ve temel yöntem | Uzay-zaman A* ve Prioritized Planning | Atanmadı |
| CBS | Ortak yol bulucuyu kullanan CBS ve kısıt yönetimi | Atanmadı |
| Deneyler ve raporlama | Tekrarlanabilir deney çalıştırma, sonuç analizi ve rapor bütünlüğü | Atanmadı |

Her aktif hafta küçük PR’larla ilerlenir. Kullanıcı hafta ortasında ve sonunda inceleme komutu verebilir. Ekip haftalık kısa anlatımda birbirinin katkısını örnek üzerinden takip eder. 6. haftanın ortak başlangıcı ve 7. haftanın ilk çalışan bütün hedefi [S-001 belgesindedir](docs/hafta-06/ortak-senaryo.md).

Her iş için görev panosuna tek sorumlu yazılır. PR incelemesini Agents, repo sahibinin komutuyla yürütür; ayrıca insan incelemesi gerekiyorsa gözden geçiren kaydedilir. Herkes yaptığı işin belgelerini günceller; dokümantasyon yalnızca raporlama alanına bırakılmaz. Ortak yol bulucu ve veri sözleşmeleri diğer alanların bağımlılıklarıdır.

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

Gereksinim: Python 3.10 veya üstü. Çekirdek kodun dış bağımlılığı yok; testler için yalnızca `pytest` gerekir. Bütün komutlar depo kökünden çalıştırılır.

```
python -m pip install pytest
python -m pytest
```

Bir senaryoyu planlamak, bağımsız doğrulayıcıdan geçirmek ve sonucu görmek için:

```
python -m mapf scenarios/S-001.json --agents 0     # tek ajan (S-001'in A ajanı)
python -m mapf scenarios/S-001.json                # iki ajan, öncelikli planlama (PP)
python -m mapf scenarios/S-001.json --frames       # her zaman adımında haritayı çiz
python -m mapf scenarios/S-001.json --json sonuc.json
python -m mapf --help                              # bütün seçenekler
```

Seçenekler: `--planner pp`, `--heuristic manhattan|bfs`, `--priority id|longest_first`, `--time-limit SN` (varsayılan 30). Çıkış kodu 0, koşunun tamamlandığını gösterir (sonuç `COZULDU`, `COZUM_BULUNAMADI`, `ZAMAN_ASIMI` veya `COZUMSUZ` olabilir). 1, geçersiz senaryo, geçersiz çıktı ya da hata anlamına gelir.

Örnek çıktı (`python -m mapf scenarios/S-001.json --agents 0`):

```
Senaryo: S-001[A] (5x5, 1 ajan)
Planlayıcı: pp (sezgisel: manhattan, öncelik: id)

Harita (büyük harf = başlangıç, küçük harf = hedef):
  .....
  .#.#.
  A...a
  .#.#.
  .....

Sonuç: COZULDU
  SoC = 4, makespan = 4
  Planlama süresi: 0.07 ms, A* çağrısı: 1, genişletilen düğüm: 4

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

Kod yerleşimi:

| Yol | İçerik |
| --- | --- |
| `mapf/core/` | Harita, senaryo, kısıtlar (`ConstraintTable`), sonuç durumları |
| `mapf/search/` | Sezgiseller (Manhattan, BFS) ve uzay-zaman A* |
| `mapf/planners/` | Koordinatörler: `prioritized.py` (PP); CBS buraya eklenecek |
| `mapf/validate.py` | Bağımsız plan doğrulayıcı (planlayıcı kodunu içe aktarmaz) |
| `mapf/runner.py` | Senaryo → planlayıcı → doğrulama akışı ve nihai durum |
| `scenarios/` | Elle kurulmuş senaryolar ve beklenen optimal maliyetleri |
| `tests/` | Testler; `tests/oracle.py` küçük senaryolar için kesin referans çözücü |
