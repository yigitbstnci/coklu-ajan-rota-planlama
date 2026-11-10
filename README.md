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
- İlk uygulama açık PR’larda inceleniyor. Ana dal için çalıştırma bilgileri kod zinciri birleştirildikten sonra güncellenecek.
- 7. hafta [iki aşamada](docs/is-takibi.md#model-kararları-ve-kod-entegrasyonu) yürütülür: önce PP’den bağımsız tek ajanlı ilk bütün (#32), ardından PP ve çok ajan entegrasyonu. Mevcut PR katkıları korunur.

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

Henüz çalıştırılabilir uygulama yok. İlk uygulama doğrulandığında bağımlılıklar, kurulum, örnek çalıştırma ve test komutları bu bölüme eklenecek.
