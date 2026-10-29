# Teknik Tasarım

## Kaynak ve durum

Kaynak: [proje.docx](../proje.docx). Aşağıdaki teknik çerçeve bu başlangıç belgesinin özetidir; henüz uygulanmış sistem veya doğrulanmış deney sonucu değildir. Kabul edilen değişikliklerin gerekçesi [kararlar.md](kararlar.md) dosyasında tutulur.

## Amaç ve başlangıç kapsamı

Merkezi bir planlayıcıyla birden fazla robotu iki boyutlu ızgarada çarpışmadan hedeflerine ulaştırmak; Prioritized Planning ile Conflict-Based Search (CBS) yöntemlerini hesaplama süresi, başarı oranı ve toplam yol maliyeti bakımından karşılaştırmak.

Başlangıç taslağında:

- Ajanlar haritada hareket eden robotlardır. Eylemler yukarı, aşağı, sağa, sola ve beklemedir.
- Aynı zaman adımında aynı hücrede bulunmak düğüm çatışmasıdır; aynı adımda karşılıklı yer değiştirmek kenar çatışmasıdır.
- İki yöntem için ortak alt seviye yol bulucu uzay-zaman A*; sezgisel işlev önerisi Manhattan mesafesidir.
- Python/NumPy ile rastgele engelli, depo düzeninde ve darboğazlı sentetik haritalar önerilmiştir.
- Deney önerisi 32×32 haritalar, %10/%20/%30 engel oranları, 2/4/8/12/16/20 ajan ve 30 saniye zaman sınırıdır.
- Uzun yola öncelik ve kritik çatışmaları önce ele alma, temel yöntemler kurulduktan sonra değerlendirilebilecek geliştirme fikirleridir; uygulanmış özellik değildir.

## Kesinleştirilecek problem kuralları

| Konu | Netleştirilecek soru | İlgili iş |
| --- | --- | --- |
| Hedef davranışı | Robot hedefe varınca kalır mı, kaybolur mu; geçici olarak ayrılabilir mi? | G-002 |
| Maliyet ve amaç | Bekleme maliyeti nedir; toplam maliyet ne zaman biter; toplam yol maliyeti mi son ajanın bitiş zamanı mı optimize edilir? | G-002 |
| Zaman modeli | Eylemler eş süreli mi; zaman adımı ile gerçek hesaplama süresi nasıl ayrılır; arama ufku sınırı var mı? | G-002 |
| Senaryo geçerliliği | Başlangıç/hedef çakışmaları, erişilemez hedefler ve ajan sayısı nasıl denetlenir? | G-002 |
| Sonuç durumları | Çözüm, zaman aşımı, arama sınırı ve çözümsüzlük kanıtı hangi durumlarla temsil edilir? | G-002 |

## Bileşenler ve ortak sözleşmeler

Önerilen akış: senaryo üretimi → seçilen planlayıcı → bağımsız çözüm doğrulama → ölçüm ve ham sonuç kaydı. İki planlayıcı aynı senaryoları ve aynı problem kurallarını kullanmalıdır.

G-003 kapsamında aşağıdaki sözleşmeler yazılacak; henüz dosya adı, sınıf adı veya fonksiyon imzası belirlenmedi:

- Harita koordinatları, engeller, ajan kimlikleri, başlangıç/hedefler ve rastgelelik tohumu.
- Zaman adımlı rota, bekleme ve hedef sonrası doluluk temsili.
- Düğüm/kenar kısıtları ve rezervasyon tablosunun kapsamı.
- Ortak A* girdileri, çıktıları, başarısızlık durumları ve sayaçları.
- Planlayıcı sonuç biçimi, süre ölçümü ve bağımsız doğrulayıcının bulguları.

## Doğrulama bekleyen iddialar

Başlangıç belgesindeki CBS çözüm/optimallik garantileri, belirli harita boyutlarının uygunluğu ve ajan sayısına bağlı performans ifadeleri araştırma ve deneyle desteklenmelidir. Bunları ölçülmüş sonuç olarak kullanma. Algoritmanın çözüm bulamaması tek başına senaryonun çözümsüzlüğünü kanıtlamaz.
