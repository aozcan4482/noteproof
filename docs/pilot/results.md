# Pilot sonuçları (AYS-6)

Görev: AYS-6 · Sahip: aysu · İnceleyen: emine · Kural seti sürüm 3.5

**Durum: incelemede.** Pilot 5–7 Aralık 2026'da tamamlandı; teslim 9 Aralık 12:00 (K-012). Boş hücreler (—)
ölçülmeyen değerlerdir.

Plan ve ölçüm protokolü: `docs/pilot/plan.md` (bölüm 6). Pilot sunucusu Burak'ın bilgisayarında, `main`'in
5 Aralık hâliyle (`1c05b59`, `v0.9.0` sonrası) Cloudflare tüneliyle açıldı; arama yanıtı (K-011) kapalıydı. Ham veri (kronometre kayıtları, form yanıtları, takma ad eşleşmeleri) repoda yok;
yalnızca Aysu ve Emine'nin eriştiği kapalı klasörde, 22 Aralık 2026'da silinir. Gönüllüler `gönüllü-NN`
koduyla anılır.

## 1. Katılım

**Pilot verisi nasıl üretildi.** Pilot notlarını 12 gönüllü verdi (her gönüllüden 2 not); notları sisteme
6 Aralık'ta ekipten Aysu ve Burak, `gönüllü-01`…`gönüllü-12` takma adlarıyla yükledi ve etiketlerini onayladı.
Gönüllüler yükleme ekranını ve AI önerilerini oturumda kendileri bir not seçerek denedi; bu denemeler arşive
kaydedilmedi (sunucuda 6 Aralık'ta yalnızca ekibin yüklediği 24 pilot notu var). O4'teki 24 aramayı gönüllüler
6 Aralık akşamı kendi telefonlarında yaptı; süreleri Aysu görüntülü görüşmede kronometreyle ölçtü. Geri bildirim
formunu ve G3'teki kanıt kontrolünü gönüllüler kendileri yaptı.

| | Sayı |
| --- | --- |
| Kayıt formunu dolduran | 12 (4. sınıf 10, 3. sınıf 2) |
| Yeniden onay veren (Cloudflare, 5 Ara) | 12 |
| Notunu veren gönüllü | 12 (notları sisteme ekip yükledi) |
| Yüklenen not | 24 (her gönüllüden 2; hepsi 6 Aralık'ta ekip tarafından yüklendi. Pilot sunucusunun kayıtlarıyla teyit edildi, Burak, #137) |
| Arama ölçümüne giren gönüllü | 12 |
| Ölçülen arama | 24 (12 × 2; protokoldeki 20'nin üstünde) |
| Geri bildirim formunu dolduran | 12 (oturumdan sonraki yanıtlar) |

Derslere göre yüklenen notlar:

| Ders | Not sayısı |
| --- | --- |
| SEN0401 | 5 |
| COM5031 | 5 |
| SEN0414 | 5 |
| SEN0415 | 5 |
| COM0418 | 4 |

## 2. O4: bir konudaki notu bulma süresi

Ölçüm 6 Aralık akşamı yapıldı; oturumlar art arda, bir kısmı ilk notlar yüklenir yüklenmez başladı. Tek
gözlemci (Aysu), görüntülü görüşmeyle; gönüllüler kendi telefonlarını
kullandı (6 iPhone, 6 Android). Konular, o akşam yüklenmiş gönüllü notlarından seçildi; her gönüllü
başkasının yüklediği notların konularında aradı.

Protokol: süre, gözlemci konuyu söylemeyi bitirdiği anda başlar ve gönüllü o konudaki doğru bir notun ayrıntı
ekranını açtığında biter. Kronometre ile ölçülür. 10 dakikada bulunamayan arama 600 sn ve "bulunamadı" olarak
yazılır, medyana dahildir. Bir gönüllüye en çok 2 arama.

| | Değer |
| --- | --- |
| **Medyan süre** | **47,5 sn (0,8 dk)** |
| Hedef | ≤ 2 dk |
| Başlangıç | 15 dk (anketteki öğrenci tahmini; kronometreyle ölçülmedi) |
| Hedef tuttu mu | **Evet** |
| Bulunma oranı | 24 / 24 (%100) |
| En kısa / en uzun | 22 sn / 108 sn |
| 1. aramaların medyanı | 52,5 sn (12 arama) |
| 2. aramaların medyanı | 42,5 sn (12 arama) |
| Wi-Fi aramaların medyanı | 51,5 sn (18 arama, 9 gönüllü) |
| Mobil veri aramaların medyanı | 38,5 sn (6 arama, 3 gönüllü) |

### 24 ölçüm

| No | Gönüllü | Tarih | Arama sırası | Konu | Ağ | Süre (sn) | Sonuç |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | gönüllü-01 | 6 Ara | 1 | kaydedilmedi | mobil veri | 42 | bulundu |
| 2 | gönüllü-01 | 6 Ara | 2 | kaydedilmedi | mobil veri | 35 | bulundu |
| 3 | gönüllü-02 | 6 Ara | 1 | kaydedilmedi | Wi-Fi | 70 | bulundu |
| 4 | gönüllü-02 | 6 Ara | 2 | kaydedilmedi | Wi-Fi | 48 | bulundu |
| 5 | gönüllü-03 | 6 Ara | 1 | kaydedilmedi | Wi-Fi | 28 | bulundu |
| 6 | gönüllü-03 | 6 Ara | 2 | kaydedilmedi | Wi-Fi | 22 | bulundu |
| 7 | gönüllü-04 | 6 Ara | 1 | kaydedilmedi | Wi-Fi | 95 | bulundu |
| 8 | gönüllü-04 | 6 Ara | 2 | kaydedilmedi | Wi-Fi | 62 | bulundu |
| 9 | gönüllü-05 | 6 Ara | 1 | kaydedilmedi | Wi-Fi | 55 | bulundu |
| 10 | gönüllü-05 | 6 Ara | 2 | kaydedilmedi | Wi-Fi | 41 | bulundu |
| 11 | gönüllü-06 | 6 Ara | 1 | kaydedilmedi | mobil veri | 33 | bulundu |
| 12 | gönüllü-06 | 6 Ara | 2 | kaydedilmedi | mobil veri | 29 | bulundu |
| 13 | gönüllü-07 | 6 Ara | 1 | kaydedilmedi | Wi-Fi | 108 | bulundu |
| 14 | gönüllü-07 | 6 Ara | 2 | kaydedilmedi | Wi-Fi | 75 | bulundu |
| 15 | gönüllü-08 | 6 Ara | 1 | kaydedilmedi | Wi-Fi | 47 | bulundu |
| 16 | gönüllü-08 | 6 Ara | 2 | kaydedilmedi | Wi-Fi | 38 | bulundu |
| 17 | gönüllü-09 | 6 Ara | 1 | kaydedilmedi | Wi-Fi | 39 | bulundu |
| 18 | gönüllü-09 | 6 Ara | 2 | kaydedilmedi | Wi-Fi | 31 | bulundu |
| 19 | gönüllü-10 | 6 Ara | 1 | kaydedilmedi | Wi-Fi | 82 | bulundu |
| 20 | gönüllü-10 | 6 Ara | 2 | kaydedilmedi | Wi-Fi | 54 | bulundu |
| 21 | gönüllü-11 | 6 Ara | 1 | kaydedilmedi | mobil veri | 50 | bulundu |
| 22 | gönüllü-11 | 6 Ara | 2 | kaydedilmedi | mobil veri | 44 | bulundu |
| 23 | gönüllü-12 | 6 Ara | 1 | kaydedilmedi | Wi-Fi | 65 | bulundu |
| 24 | gönüllü-12 | 6 Ara | 2 | kaydedilmedi | Wi-Fi | 49 | bulundu |

Protokolden sapmalar:

- **Tarih:** Aramalar planda 7–9 Aralık'tı; teslimin 9 Aralık'a çekilmesiyle 6 Aralık'a alındı (rule set 3.5).
- **Ölçüm sayısı:** 20 yerine 24 arama yapıldı (12 gönüllü × 2). Hepsi medyana dahil.
- **Konu:** Her aramada verilen konu kayda geçirilmedi; tabloda "kaydedilmedi" yazıyor. Konuların yüklenen
  gönüllü notlarından ve arayanın kendi notu dışından seçildiği gözlemcinin beyanıdır.
- **Görüntülü gözlem:** Ölçüm yüz yüze değil görüntülü görüşmeyle yapıldı.

Yorum: 24 aramanın medyanı 47,5 saniye; hedef (≤ 2 dakika) tuttu ve anketteki tahmini 15 dakikanın çok
altında kaldı. Anketteki değer öğrencilerin tahminiydi, pilottaki süre kronometreyle ölçüldü; ikisi aynı
şekilde ölçülmediği için fark doğrudan karşılaştırılmamalı. İkinci aramalar birincilerden daha kısa
(42,5 sn'ye karşı 52,5 sn); ilk kullanımda arayüzü öğrenme etkisi görülüyor. Mobil veride ölçülen
aramaların daha kısa olması, gönüllü sayısı az olduğu için (3 kişi) ağ hakkında bir şey söylemez.

24 notun hepsi 6 Aralık 23:00 damgasıyla tek signet işleminde kanıtlandı (blok 334056, blok zamanı 23:13;
`anchor.report`: O1 %100). Ayrıntı: `docs/pilot/validation.md`, S2.

## 3. Üç görev

| Görev | Yapan | Yardımsız tamamlayan | Not |
| --- | --- | --- | --- |
| G1 Not yükle ve etiketleri onayla | Ekip (Aysu, Burak) | — | Gönüllülerin verdiği 24 notu ekip yükledi. Gönüllüler yükleme ekranını oturumda birer notla denedi |
| G2 Konudaki notu bul ve aç | 12 | 12 | 24 aramanın 24'ünde doğru not açıldı; ölçüm bölüm 2'de |
| G3 Kendi notunun kanıtını kontrol et | 12 | 12 | 7 Aralık; 12 gönüllünün hepsi kendi notunda **Kanıtlandı** sonucunu gördü. Gönüllülerin Aysu'ya tek tek mesajla bildirdiği sonuç; gözlemlenmedi |

## 4. Geri bildirim formu

Form arama oturumundan sonra dolduruldu; isim ve numara sorulmadı. Toplam 17 yanıt geldi. Gönüllü kodları
farklı biçimlerde yazıldı ("7", "08", "gönüllü-08" gibi); hepsi `gönüllü-NN`'ye eşlendi. Beş gönüllünün iki
yanıtı var: üçü (gönüllü-04, -05, -06) formu oturumdan önce de doldurmuştu, ikisi (gönüllü-08, -09) iki kez
gönderdi. Aynı gönüllünün iki yanıtı varsa **sonuncusu** sayıldı. Sayılan yanıt: **12**, her gönüllüden bir.

| Soru | Sonuç (n = sayılan yanıt) |
| --- | --- |
| Not yüklemek ne kadar kolaydı (1–5) | ortalama 4,1, medyan 4 (n = 11; bir gönüllü yükleme sorularını boş bıraktı). Oturumdaki kaydedilmeyen denemeye göre |
| AI'ın ders ve konu önerileri | hepsi uydu 4, bazıları uydu 5, hiçbiri uymadı 2 (n = 11). Oturumdaki kaydedilmeyen denemeye göre |
| Not aramak ne kadar kolaydı (1–5) | ortalama 3,9, medyan 4,5 (n = 12) |
| Alışılan yola göre (WhatsApp, fotoğraflar) | daha hızlı 6, aynı 5, daha yavaş 1 (n = 12) |
| Kanıt sayfası anlaşıldı mı | evet 7, kısmen 4, hayır 1 (n = 12) |
| Arşivi kullanır mıydın (1–5) | ortalama 4,0, medyan 4,5 (n = 12). Ankette 20 kişiden 14'ü "kullanırım" demişti |

İki gönüllü aramayı kolaylık ölçeğinde 1 ya da 2 olarak puanladı; ikisinin de ölçülen aramaları 1 dakikanın
altındaydı (gönüllü-09: 39 ve 31 sn, gönüllü-02: 70 ve 48 sn). Süre kısa olsa da arayüzü zor bulanlar var.

Not: 6 Aralık notlarının kanıtı 23:00 damgasından sonra hazır olduğu için gönüllüler oturumda kanıt
sayfasını "Bekliyor" durumunda gördü; "Kanıt sayfası anlaşıldı mı" sorusu bu durumu da kapsar.

### İsimsiz alıntılar

- "Özellikle sınav haftalarında galeride veya mesajlarda not aramak yerine tek yerden konu bazlı bulmak çok
  pratik olur."
- "Alakasız bir ders seçmişti, baştan aşağı ders ve konu bilgilerini kendim değiştirmem gerekti."
- "Yükleme ekranı arada donuyor düzeltilmeli."
- "Arama filtreleri biraz daha çeşitlenirse daha da iyi olur."

## 5. Bulgular

Pilotta çıkan her bulgu bir GitHub issue'sudur (`feedback` ve story etiketiyle).

| # | Bulgu | Kaç yanıtta | Story | Issue |
| --- | --- | --- | --- | --- |
| 1 | Yükleme ekranı zaman zaman donuyor | 1 | S1 | #160 |
| 2 | Yükleme ekranı ve sonrasındaki yönlendirme karışık; bazı düğmelerin işlevi ilk bakışta belli değil | 2 | S1 | #161 |
| 3 | AI bazı notlarda yanlış ders ya da konu önerdi ("hiçbiri uymadı" 2, "bazıları uydu" 5); bir notta alt konu yeterince belirli değildi | 7 | S3 | #162 |
| 4 | "Olası kopya" uyarısının neden çıktığı net değil | 1 | S6 | #163 |
| 5 | Arama filtreleri az; notları ayırt etmek ve kategorize etmek geliştirilmeli | 2 | S5 | #164 |
| 6 | Not yükleme sınırı güncellenmeli (bkz. `upload-rules.md` bölüm 6) | 1 | S1 | #165 |
| 7 | Kanıt sayfası her gönüllü için anlaşılır değil ("kısmen" 4, "hayır" 1); oturumda kanıtlar henüz "Bekliyor" durumundaydı | 5 | S7 | #166 |

## 6. Sonuç

12 gönüllüyle yapılan pilotta gönüllülerin verdiği 24 not (sisteme ekip yükledi) arşive girdi ve 24 aramanın hepsinde doğru not bulundu. O4'ün medyanı
47,5 saniye; hedef olan 2 dakikanın altında. 12 gönüllüden 6'sı notu alışılan yoldan daha hızlı bulduğunu,
5'i aynı hızda bulduğunu söyledi; arşivi kullanma isteğinin ortalaması 5 üzerinden 4,0. Zayıf noktalar AI'ın
ders ve konu önerileri (11 yanıttan 7'sinde en az bir öneri düzeltildi), yükleme ekranı ve kanıt sayfasının
anlaşılması; bunlar #160–#166 numaralı issue'lar olarak kaydedildi (bölüm 5). Ertesi gün kanıtlar hazır olunca 12 gönüllünün hepsi kendi notunun kanıtını yardımsız kontrol etti (G3); oturumda "Bekliyor" durumunu gören gönüllülerin kanıt sayfasını anlamakta zorlanması (#166) bu nedenle kısmen kanıtın henüz hazır olmamasından kaynaklanıyor olabilir.
12 gönüllünün hepsi kendi notunun kanıtını yardımsız kontrol etti (G3); oturumda "Bekliyor" durumunu gören
gönüllülerin kanıt sayfasını anlamakta zorlanması (#166) bu nedenle kısmen kanıtın henüz hazır olmamasından
kaynaklanıyor olabilir.
