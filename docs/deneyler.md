# Deney Kayıtları

Henüz iki yöntemli tam pilot veya ana karşılaştırma deneyi yapılmadı. Bu belge deney protokolünü ve gerçekleştirilen deney koşularının kayıtlarını tutar. Planlanan ve gerçekleşen koşular ayrı izlenir.

## Güncel protokol

[PR #23](https://github.com/yigitbstnci/coklu-ajan-rota-planlama/pull/23) ile alınan [G-005 deney planı](hafta-06/g-005-deney-plani.md), matris, sabit ayarlar, tekrar üretim bilgileri ve raporlamanın asıl kaydıdır. Plan **6 pilot + 54 ana = 60 koşu** içerir. Manhattan sezgiseli ve PP için ajan kimliği sırası sabittir. BFS ve diğer sıralar ek deney kapsamındadır. S-003-cep [G-007 araştırma örneği](hafta-06/g-007-algoritmalar.md) olarak kalır.

[Ortak tasarım](tasarim.md#koşu-sonucu-ve-ölçümler) koşu durumu, ayrı senaryo bilgisi ve sayaç sözleşmesini tanımlar. S-001 için **SoC 9, makespan 5** el hesabıdır. Pilot ve ana deneyler uygulama doğrulandıktan sonra kaydedilecek.

G-016'nın 60 sabit tohumlu küçük senaryo taraması ve G-017'nin referans çözücü karşılaştırmaları algoritma doğrulamasıdır; G-005'in 60 koşuluk deney matrisi değildir. Tekrar komutları ve kapsam [PP teslim notunda](hafta-09/g-016-pp-dogrulama.md), [CBS teslim notunda](hafta-09/g-017-cbs-ilk-surum.md) ve [entegrasyon kanıtında](is-takibi.md#9-hafta--ilk-entegrasyon-kanıtı). Bu sonuçlardan performans karşılaştırması çıkarılmadı.

## Deney şablonu

- Kimlik, tarih ve yapan kişi: D-...
- Araştırma sorusu / hipotez:
- İlgili görev ve kararlar:
- Kod sürümü: Git varsa commit kimliği ve kaydedilmemiş değişiklikler; yoksa kullanılan kaynak sürümünü ayırt eden kayıt.
- Ortam: İşletim sistemi, işlemci, RAM, Python ve kullanılan paket sürümleri.
- Yöntemler ve ayarları: Öncelik sırası, sezgisel, kısıt/çatışma seçimi, zaman/arama sınırı.
- Senaryolar: Harita dosyası veya üretici sürümü, boyut, düzen, engel oranı, ajan sayısı, başlangıç/hedefler, tohumlar ve tekrar sayısı.
- Yeniden çalıştırma: Gerçekten kullanılan komut ve yapılandırma dosyası.
- Ham sonuç konumu: Proje içindeki gerçek dosya yolu veya erişilebilir kaynak.
- Doğrulama: Rota geçerliliği, çatışma kontrolleri ve varsa başarısız örnek.
- Sonuçlar: Başarı oranı, süre, düğüm sayısı, toplam yol maliyeti; birimler ve özetleme yöntemi.
- Başarısızlıklar ve yorum: Gözlem ile çıkarımı ayır; dayanağı olmayan neden belirtme.
- Sonraki adım:

## Gerçekleştirilen deneyler

Henüz tam pilot veya ana karşılaştırma kaydı yok. Aşağıdaki gerçek küçük koşu, G-019 kayıt altyapısının kabul doğrulamasıdır.

### D-001 — G-019 PP kayıt altyapısı doğrulaması

- **Tarih ve yapan:** 18 Kasım 2026, Yiğit'in inceleme komutuyla Codex. Amaç PP koşularının ortak runner üzerinden çalışmasını ve JSON/CSV/metadata kayıtlarının aynı sonucu taşımasını doğrulamak; yöntemlerin performansını karşılaştırmak değil.
- **Görev/karar:** G-019 / #47; G-005 durum, süre ve metrik protokolü; K-009. Kod: temiz `main` commit `a99739c8ec750a5bf9a48558b9ad4e921370858f`, kirli alan `false`. PP ve ortak A* bu commit'in sürümüdür.
- **Ortam:** macOS 27.2.1 arm64, Apple M3, 8 mantıksal çekirdek, 17.179.869.184 bayt RAM (16 GiB), CPython 3.13.0, pytest 9.2.0. `mapf` kurulu paket olarak bulunamadı; metadata `packages.mapf: null`, `missing: ["packages.mapf"]` ve pyproject sürümü `0.1.0` kaydetti. Eksik bilgi tahmin edilmedi.
- **Ayarlar:** Yalnızca PP, Manhattan sezgiseli, ajan kimliği sırası, koşu başına 30 saniye; tek makinede sırayla. Her senaryo bir kez çalıştı. Üç elle hazırlanmış pilot dosyası kullanıldı; yeni rastgele üretim veya tohum yok. Harita/başlangıç/hedefler aşağıdaki sürümlü dosyalardadır; tam SHA-256 değerleri her ham kaydın `spec` alanında ve CSV'de tutulur.

| Senaryo | Kaynak (depo kökünden) | Durum | SoC | Makespan | `known_unsolvable` |
| --- | --- | --- | ---: | ---: | --- |
| S-001 | `scenarios/S-001.json` | COZULDU | 9 | 5 | false |
| S-001-K | `scenarios/S-001-K.json` | COZULDU | 8 | 5 | false |
| S-002-koridor | `scenarios/S-002-koridor.json` | COZUM_BULUNAMADI | boş | boş | true |

Depo kökünde pytest kurulu aynı yorumlayıcıyla kullanılan komutlar (`python`, bu koşuda `/tmp/mapf-review-venv-20261116/bin/python`):

```sh
python scripts/run_experiments.py --group pilot --methods pp --out deney-ciktilari/g019-kabul-20261118-pp
python scripts/run_experiments.py --verify deney-ciktilari/g019-kabul-20261118-pp
```

- **Ham sonuç:** Yerelde depo kökünde `deney-ciktilari/g019-kabul-20261118-pp/`: `metadata.json`, `summary.csv`, `runs/pilot-S-001-pp.json`, `runs/pilot-S-001-K-pp.json`, `runs/pilot-S-002-koridor-pp.json`. Dizin Git tarafından yok sayılır; ham dosyalar bu kabul kaydıyla birlikte yerelde saklandı, ekip klonuna otomatik gelmez. Yeniden üretimde yeni/boş çıktı dizini kullanılmalı.
- **Doğrulama:** `--verify` tutarlı sonucu verdi. İki başarılı ham plan ayrıca bağımsız `validate` ile tekrar denetlendi; maliyetler eşleşti. S-002'nin koşu durumu PP'nin gerçek sonucu olarak kaldı, etiketten türetilmedi. Plan/maliyet alanları boş, bütün PP üst seviye sayaçları CSV'de boştu. Planlama süresi `stats.runtime_s` ile aynı; runner ve dış süreler ayrı kaydedildi.
- **Üzerine yazmama:** İlk komut aynı dizinle tekrar denendi; çıkış 1 ve dolu dizin hatası alındı. Önceki beş dosyanın baytları değişmedi. Bu reddedilen deneme ek deney koşusu değildir.
- **Sonuç/sınır:** Üç geçerli girdinin ikisi doğrulanmış çözüldü, biri çözüm bulunamadı; oran 2/3, geçersiz girdi ve timeout yok. Bu üçlü bir genel başarı/performans tahmini değildir. CBS bu kayıtta koşturulmadı; eşleşmiş maliyet karşılaştırması yok. Süreler ham dosyalarda saniye cinsindedir ve makineye özgüdür. Tam iki yöntemli pilot 10., ana deney 11. hafta kapsamında kalır.
