# Ortak Başlangıç ve S-001 Örneği

Bu belge 6. haftanın dört teslimi için ortak başlangıçtır. Karar oturumu ekip tarafından yapılacak. Aşağıdaki model tercihleri oturumda değerlendirilecek başlangıç önerileridir.

## Başlangıç oturumu

Yaklaşık 30 dakikalık görüşmede koordinat düzeni, hareketler, bekleme maliyeti, hedef davranışı ve amaç fonksiyonu ele alınır. Kişi 1 görüşme notunu kendi G-002 teslimine yazar. Her tercih için kabul edildi veya açık soru durumu belirtilir. Sonradan değişen tercihin gerekçesi ve diğer teslimlere etkisi kaydedilir.

| Konu | Başlangıç önerisi |
| --- | --- |
| Koordinat | `(x, y)`, sol üst `(0, 0)`, x sağa ve y aşağı artar |
| Hareket | Dört komşu hücreye hareket veya bekleme, her eylem bir zaman adımı |
| Çatışma | Aynı zamanda aynı hücre ve karşılıklı kenar geçişi yasak |
| Hedef davranışı | Ajan erken uğradığı hedeften ayrılabilir. Son varışından itibaren hedef hücresini işgal eder ([K-005](../kararlar.md#k-005--hedefte-kalma-ve-erken-varış), Yiğit’in çalışma kararı). |
| Maliyet | Hedefe kalıcı varışa kadar hareket ve bekleme birer maliyet, hedefte sonraki beklemeler sıfır ek maliyet |
| Amaç | Toplam varış maliyetini azaltmak, son ajanın bitiş zamanını ayrıca raporlamak |

## S-001

Harita 5×5 boyutundadır. `#` engeli, `.` geçilebilir hücreyi gösterir. Başlangıçlar ve hedefler tablodadır.

```text
.....
.#.#.
.....
.#.#.
.....
```

| Ajan | Başlangıç | Hedef |
| --- | --- | --- |
| A | (0, 2) | (4, 2) |
| B | (2, 0) | (2, 4) |

Her iki ajan doğrudan ilerlerse aşağıdaki aday rotalar oluşur. Bu aday, çatışma kontrolü için ortak örnektir.

| t | A | B |
| --- | --- | --- |
| 0 | (0, 2) | (2, 0) |
| 1 | (1, 2) | (2, 1) |
| 2 | (2, 2) | (2, 2) |
| 3 | (3, 2) | (2, 3) |
| 4 | (4, 2) | (2, 4) |

Beklenen bulgu, t=2 anında (2, 2) hücresinde düğüm çatışmasıdır. Her aday rotada dört hareket vardır. Çatışmalı adayın maliyeti geçerli çözüm performansı olarak raporlanmaz. [Beklemeli geçerli plan](g-003-veri-sozlesmeleri.md#5-s-001-örneği) ve [el hesabı](g-005-deney-plani.md#s-001-el-hesabı) ortak referanstır. Kenar çatışması gibi ek durumlar aynı haritanın açıkça etiketlenmiş varyantlarıyla gösterilebilir.

## Dört teslimin bağlantısı

- G-002 örneğin kurallara göre yorumunu ve geçerli çözüm koşullarını açıklar.
- G-003 bu haritayı, ajanları ve rotaları önerilen veri biçimine dönüştürür.
- G-007 iki planlama yönteminin aynı çatışmayı nasıl ele aldığını adım adım gösterir.
- G-005 ortak geçerli rotanın maliyetini ve başarı durumunu hesaplar. Gerçek çalıştırma gerektiren süre ve düğüm ölçümleri için boş alanlar bırakır.

## 7. haftaya geçiş

İlk çalışan bütün için S-001'in yalnızca A ajanını içeren sürümü kullanılır. Senaryo okunur, A* rota üretir, bağımsız kontrolcü sınır/engel/hareket/hedef kontrollerini yapar ve rota ile maliyet terminalde veya basit bir gösterimde sunulur. Doğrulanmış bir çalıştırma komutu ve örnek çıktı README'ye eklenir. Ardından çoklu ajan yöntemleri aynı akışa bağlanır.
