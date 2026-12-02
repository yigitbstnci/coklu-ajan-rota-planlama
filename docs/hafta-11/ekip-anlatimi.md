# 11. hafta — Ekip anlatım rehberi

Bu belge, dört ekip üyesinin deneyleri ve sonuçları aynı çerçevede anlatabilmesi için hazırlanmıştır. Yiğit'in 2 Aralık 2026 tarihli isteğiyle G-027 / #75'in ekip anlatımı kabul koşulu bu Markdown teslimiyle karşılanır. Yapılmış toplantı veya katılım kaydı değildir.

## 1. Problem ve iki yöntem

32×32 haritada ajanlar başlangıçlarından hedeflerine giderken aynı anda aynı hücreye giremez ve karşılıklı yer değiştiremez. Dört yöne hareket etmek veya beklemek mümkündür. Ajan hedefe erken uğrayıp ayrılabilir; son kalıcı varışından sonra hedef hücresinde kalır. Ana amaç tüm ajanların kalıcı varış zamanlarının toplamını, **SoC** değerini küçültmektir. **Makespan**, en son ajanın kalıcı varış zamanıdır. Örneğin varışlar 4 ve 6 ise SoC 10, makespan 6 olur; bunlar planlama süresi olan saniye ölçüsü değildir.

**PP**, ajanları kimlik sırasıyla tek tek planlar. Önceki rotaları rezerve eder; sonraki ajanlar bu rotalara uyar. Hızlı bir çözüm bulabilir ama sabit sıra yüzünden daha pahalı sonuç verebilir veya çözüm varken bulamayabilir.

**CBS**, önce ajanları bağımsız planlar. Çatışma bulduğunda iki ayrı kısıt dalı oluşturur ve ilgili ajanı yeniden planlar. Kullanılan temel sürüm SoC'ye göre arar; geçerli çözüm döndürdüğünde daha düşük toplam maliyeti hedefler, fakat çatışma dalları çok büyürse süre sınırına ulaşabilir. Her iki yöntem aynı uzay-zaman A*, Manhattan sezgiseli ve bağımsız doğrulayıcıyı kullanır. Model ayrıntısı: [tasarım](../tasarim.md).

## 2. Deneyi nasıl kurduk, sonucu nasıl doğruladık?

3 harita ailesi × 3 ajan sayısı (2/4/8) × 3 tohum (11/22/33) = **27 senaryo**. Her birinde PP ve CBS çalıştığı için **54 koşu** var. Rastgele harita %20 hedef engel oranında; depo raf koridorlu; darboğaz tek hücre geçitli ve bekleme cepsizdir. Odalarda beklemek serbesttir.

Ölçümler aynı temiz üretim commit'i ve Windows makinesinde, sırayla, yöntem başına 30 saniye sınırla yapıldı. Her koşulun tek zaman ölçümü var. Pilot sonuçlar ana deneylere karıştırılmadı. Üç ailenin metadata'sı ayrı tutuldu; G-027 yeni deney üretmedi.

Denetim sırası: sabit teslim commit'i → dosya hash'i → 54 kaydın tamlığı ve ortak ayarları → 52 başarılı rotanın bağımsız geçerlilik ve maliyet hesabı → tablo/grafik üretimi. Böylece bir tablodaki satır [satirlar.csv](g-027/satirlar.csv) üzerinden özgün ham JSON'a ve hash'ine geri bağlanır. Ayrıntı: [raporun Bölüm A kısmı](g-027-rapor-taslagi.md#bölüm-a--çapraz-denetim).

## 3. Grafiklerden çıkaracağımız sonuç

| Ölçü | Bu kümedeki bulgu | Anlatırken dikkat |
| --- | --- | --- |
| Başarı | PP 27/27, CBS 25/27; iki zaman aşımı darboğaz/8 ajan CBS'de | Zaman aşımı başarının paydasında kalır; çözümsüzlük kanıtı değildir. PP aynı iki senaryoyu çözmüştür. |
| Başarılı planlama süresi | Darboğaz/8 ajan CBS için yaklaşık 3,97 s ve n=1 | Diğer iki 30 s zaman aşımı medyana girmez. Süre grafiği başarı grafiğiyle birlikte okunmalıdır. |
| Eşleşmiş SoC | 25 eşleşmenin 19'unda eşitlik, 6'sında CBS daha ucuz | Fark SoC_PP − SoC_CBS'dir. Pozitif değer PP'nin daha pahalı olduğunu gösterir; iki başarısız CBS koşusu maliyet kıyasına girmez. |
| Arama maliyeti | Depo a08-s11'de CBS 1 adımlık kazanç için 5,79 s harcar | Küçük maliyet kazancı büyük hesaplama bedeli taşıyabilir; hücre medyanı tek başına bu yayılımı göstermez. |

Sırasıyla [başarı](g-027/basari.svg), [süre](g-027/sure.svg), [SoC farkı](g-027/soc-farki.svg) grafiklerini açın. Süre ekseni logaritmiktir. SoC grafiği eşleşmiş senaryoların **ortalama farkını** gösterir; tek koşu farkı veya medyan değildir. Darboğaz/8 ajan çubuğundaki +11 yalnızca bir eşleşmeye dayanır.

Somut örnek: darboğaz a08-s33'te PP SoC 232, CBS 221 bulur; fark 11'dir. Kapıdan son üç geçişin sırası farklıdır ve PP'de bir ajanın hedefi başka ajanın geçiş rotasıyla çatışır. CBS gecikmeyi farklı dağıtır. [Rota ve kapı zamanları](g-026-darbogaz-ana-deney.md#başarısızlık-sınıflaması-ve-vakalar) bu açıklamanın kanıtıdır.

## 4. Dört kişinin anlatım paylaşımı

Kişiler sabit atanmaz; herkes bir bölümü üstlenebilir.

| Bölüm | Anlatılacak konu | Diğerlerine sorulacak kontrol sorusu |
| --- | --- | --- |
| 1 | Problem, PP/CBS ve SoC/makespan | SoC iyileşirken makespan kötüleşebilir mi? Evet; rastgele a08-s11 bunun örneğidir. |
| 2 | 27 senaryo/54 koşu ve kanıt zinciri | G-027 yeni ölçüm yaptı mı? Hayır, kabul edilmiş kayıtları yeniden denetledi. |
| 3 | Üç grafik, örnek sayısı ve başarısızlıklar | CBS'nin iki zaman aşımı neden çözümsüzlük değildir? PP aynı senaryolarda geçerli plan buldu. |
| 4 | Sınırlamalar ve 12. haftaya devir | “CBS her zaman daha iyi” diyebilir miyiz? Hayır; çözüm maliyeti, başarı ve hesaplama süresi farklı ölçülerdir. |

Üç tohum ve tek zaman ölçümünden evrensel üstünlük veya istatistiksel anlamlılık çıkaramayız. Harita düzeniyle doğal engel oranı birlikte değiştiğinden yoğunluk etkisini ayrı ölçmedik. PP'nin 27/27 başarısı yöntemin her problemde çözüm bulacağını kanıtlamaz.

## 5. Tekrar kontrol ve sonraki adım

Git geçmişi bulunan repo kökünde, Python ve pytest kurulu ortamda:

```sh
python scripts/g027/capraz.py --out docs/hafta-11/g-027 --check
python -m pytest -q tests/test_g027_capraz.py
```

İlk komut ham kaynakları değiştirmeden denetler ve türetilmiş dosyaları bayt bayt karşılaştırır; ikinci komut bozuk kanıt ve hesaplama kurallarını da sınar. Tam geçmişteki sabit teslim Git nesneleri gereklidir; yalnızca ZIP indirmek aynı Git doğrulamasını sağlamaz.

11. haftanın çıktısı doğrulanmış deneyler, birleşik analiz ve rapor taslağıdır. 12. haftada raporun son biçimi, sunum, canlı demo/yedek video ve prova hazırlanacak. Bu belge 12. hafta teslimlerini tamamlanmış göstermez.
