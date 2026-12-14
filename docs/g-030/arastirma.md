# Tek kapıyı neden çizelgeliyoruz?

İki açık odanın tek kapısında aynı zaman dilimini isteyen robotlar var. CBS bir çakışmayı çözdükten sonra kapıda başka bir çift karşılaşabiliyor. [D-006](../deneyler.md#d-006--cbs-çatışma-önceliği) çalışmasında kardinal öncelik, önbellek, bypass ve BFS ile sekiz ajanlı iki zor örnek çözüldü. Ajan sayısını artırınca yerel G-029 denemesinde aynı yapılandırma dokuz darboğazın yalnız birini 30 saniyede tamamladı. Bu nedenle [kontrol koşularını](baseline/runs.jsonl) bu dalda yeniden ürettik.

## Kaynaklardan tasarıma

| Kaynak | Dayanak ve projedeki karşılığı |
|---|---|
| [Boyarski vd., ICBS, IJCAI 2015](https://ijcai.org/proceedings/2015/110) | Kardinal çatışma önceliği ve bypass, #81'deki karşılaştırma yöntemimizin temelidir. Aynı üst seviye aramayı koruyoruz. |
| [Li vd., New Techniques for Pairwise Symmetry Breaking in Multi-Agent Path Finding, ICAPS 2020](https://idm-lab.org/bib/abstracts/papers/icaps20d.pdf) | Zıt yönlerde aynı dar koridoru kullanan bir çiftin tekrar eden çatışmalarını zaman aralığı kısıtlarıyla ele alır. Bizim tek kapımızda derece-2 iç hücre yalnızca bir tanedir. |
| [Ni ve Ye, Multi-Agent Corridor Reasoning for Multi-Agent Path Finding, AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/40205/44166) | Aynı koridordaki çatışmaları yön grupları üzerinden ele alma fikri. MAC'in toplu kısıtlarını veya optimalite ispatını kendi yöntemimize aktarmıyoruz. |
| [Disser, Klimm ve Lübbecke, Scheduling Bidirectional Traffic on a Path, 2015](https://arxiv.org/abs/1504.07129) | Aynı yönde sık takip ve zıt yönde kaynağın boşalması arasındaki farkı bir çizelgeleme problemi olarak modeller. Burada ayrık zaman aralıklarını proje kurallarından çıkarıyoruz. |

**Yerel katkı.** Kapıyı yön değişim maliyeti olan tek bir kaynak olarak gevşetiyoruz. Dinamik programlama (DP) ile bir maliyet alt sınırı bulup CBS ile bu sınıra ulaşan rotaları arıyoruz. Bu projeye özgü bir uyarlama. Aşağıdaki süre ve başarı bulguları kendi ölçümlerimizdir.

## Kapıdaki zaman aralığı

```text
sol oda     L — K — R     sağ oda
                ↑
           tek geçit
```

K'nın iki komşusu L ve R. Dört yön ve bekleme serbest. Aynı hücrede buluşma ve yer değiştirme yasak, takip serbest. Her ajan için **hedef odasına ilk adımından hemen önceki** K zamanını seçelim. Başlangıç ve hedef karşı odalarda olduğu için böyle bir geçiş mutlaka vardır. Daha sonra kapıya dönülse bile bu ilk geçişi esas alırız.

- Aynı yön için iki zaman arasında en az bir adım vardır. İki ajan aynı anda K'da olamaz.
- İlk ajan soldan sağa gidip t anında K'daysa t+1'de R'dedir. Ters yöndeki ajanın t+1'de K'ya R'den gelmesi yer değiştirme, t+2'de gelmesi t+1'de R'yi paylaşmak olur. Ters yöndeki ajan t+1'de kapıda bekliyor olsaydı kapıya en geç o anda sağdan girmiş olması gerekirdi. t anında kapı dolu ve t+1'de giriş bir yer değiştirme olacağından bu da mümkün değildir. Bu yüzden yön değişince fark en az üçtür.
- Örneğin sağa gidenler 10 ve 11'de geçerse sola ilk geçiş en erken 14'tedir. Oda içi çatışmalar bunu geciktirebilir.

## Alt sınırın türetilmesi

Her ajan için r başlangıçtan K'ya, d ise K'dan hedefe Manhattan mesafesi. Kapı zamanı t, r'den küçük olamaz. Kalıcı varış maliyeti en az t + d'dir. Oda içindeki çakışmaları şimdilik kaldırıyoruz. Bu gevşetme her geçerli planın kapı zamanlarını içerir.

Her yönün kuyruğunu r'ye göre sırala. Aynı yönde daha geç hazır olan önce geçiyorsa iki ajanın zamanları değiştirilebilir. Erken hazır olan önceki zamana, geç hazır olan daha sonraki zamana yetişir. Yön dizisi ve toplam maliyet değişmez. Belirli bir yön dizisinde her geçişi mümkün olan en erken zamana almak sonraki geçişi geciktirmez.

DP durumu (i, j, son yön, t) iki kuyruktan kaç ajanın geçtiğini ve son geçişi saklar. Boş olmayan her kuyruğun başı için yeni zaman u = max(r, t + aralık). İlk geçişte u = r alınır. Her seçenekte u ile kalan durumun en düşük toplamını toplar, minimumu seçeriz. İki kuyruk da bitince kalan maliyet sıfırdır. Sonuca tüm d değerlerinin toplamını eklemek SoC alt sınırını verir.

## Optimaliteyi koruyan karar

1. İlk çizelgeyi, gerekirse aynı yöndeki yetişebilir ajanların ikili zaman takaslarını dene. Bunlar tüm çizelgeleri kapsamaz.
2. Her atamada CBS'nin alt araması, tam t'de kapıdan geçen ve t + d'de biten rotaları arar. Beklemeyi önce dener, hücre/zaman durumlarını ve dal kısıtlarını kullanır. Hedefte kalma, kenar ve hücre kuralları korunur. Üst seviyede CBS oda içindeki çatışmaları işler.
3. Sadece geçerli planın maliyeti alt sınıra eşitse bu aşamadan çözüm döndür. Her uygun plan için alt sınır geçerli olduğundan eşitlik global SoC optimalitesini belgeler. Koşu sonunda bağımsız doğrulayıcı rotayı ve kalıcı varış maliyetini tekrar hesaplar.
4. Başarısız bir atama çözümsüzlük kanıtı değildir. Çizelgeyi kaldırıp kalan süreyle #81 CBS'yi baştan çalıştır. Zaman aşımında aday planı başarı sayma.

Ön prototip bir çizelgeye göre geçerli fakat alt sınırın üzerinde rotalar da döndürebiliyordu. Bu nedenle önceki 38/39 keşif sonucu bu sürümün başarı oranı olarak kullanılmadı. Sınır bazen oda içi çatışmalar yüzünden erişilemez. Alternatifleri sınırlamak hızlı aşamanın başarı oranını düşürebilir. Genel CBS'ye ayrılan süre de bu denemelerden etkilenir.

[Deney tablosu](sonuclar.md) · [Ham veri ve yeniden üretim](../deneyler.md#d-008--tek-kapı-çizelgelemesi) · [Uygulama](../../mapf/planners/gate.py)

## Gerçek bir çizelge nasıl okunur?

[İlk ham kayıtta](scheduled/runs.jsonl) 12 ajan ve tohum 11 için geçit (16,16). Aşağıdaki zamanlar animasyon karesi olarak da okunabilir.

| Yön | Ajan kimlikleri | Kapıda bulundukları zamanlar |
|---|---|---|
| Sağdan sola | 1 | 8 |
| Soldan sağa | 8, 0, 4 | 11, 13, 14 |
| Sağdan sola | 9, 7, 5, 3, 11 | 17, 18, 20, 21, 22 |
| Soldan sağa | 2, 6, 10 | 25, 26, 27 |

Ajan 8 başlangıcından (13,11) kapıya sekiz adımda erişebilir. Ancak karşı yöndeki ajan 1 sekizinci adımda kapıdadır. Ajan 8 en erken 11'de geçer. Kapıdan (20,25) hedefine 13 adım daha gerekir. Bu ajanın maliyeti 24'tür. Bütün ajanların kapı zamanları toplamı 222, kalan mesafelerin toplamı 160. **382** alt sınırına ulaşan planı bağımsız doğrulayıcı kabul etti. Bu senaryoda CBS kökte çözüm buldu.

Her örnekte bu eşitlik beklenmez. 12 ajan ve tohum 203'te alt sınır 375 çıktı. Üç atama denemesinden sonra serbest CBS 377 maliyetli bir plan buldu. Kapı zamanları tek başına odalarda gerekli hareketlerin hepsini açıklamıyor.
