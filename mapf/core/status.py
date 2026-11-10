"""Bir koşunun nihai sonuç durumları (G-002 Bölüm 8, G-003 Bölüm 4).

Her koşu tam olarak bir durumla raporlanır. Maliyet yalnızca COZULDU'da kaydedilir.
"""

COZULDU = "COZULDU"  # plan döndü ve doğrulayıcı geçerli buldu
GECERSIZ_CIKTI = "GECERSIZ_CIKTI"  # plan döndü ama doğrulayıcı ihlal buldu (uygulama hatası)
COZUM_BULUNAMADI = "COZUM_BULUNAMADI"  # arama bitti, plan yok; çözümsüzlük kanıtı DEĞİL
ZAMAN_ASIMI = "ZAMAN_ASIMI"  # duvar saati sınırı doldu
COZUMSUZ = "COZUMSUZ"  # yalnızca known_unsolvable senaryolarda
GECERSIZ_SENARYO = "GECERSIZ_SENARYO"  # V1-V3 sağlanmadı, planlayıcı çalıştırılmadı
HATA = "HATA"  # beklenmeyen istisna

ALL = (COZULDU, GECERSIZ_CIKTI, COZUM_BULUNAMADI, ZAMAN_ASIMI, COZUMSUZ, GECERSIZ_SENARYO, HATA)
