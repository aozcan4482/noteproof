# Erişilebilirlik denetimi: arama, yükleme ve kanıt sayfaları

Görev: ERD-6 · Sahip: erdener · Kullanan: emine (`docs/reports/`) · Kural seti sürüm 3.3

Faz 3'ün Erdener'e düşen maddelerinden biri erişilebilirlik (`05_PIPELINE.md` bölüm 2). Bu belge 4 Aralık 2026'da
yapılan otomatik denetimi, klavye kontrolünü ve ardından yapılan düzeltmeleri kaydeder.

## Sonuç

Yedi ekranın hepsinde WCAG 2.1 A ve AA kurallarına göre ihlal kalmadı. Denetim bir ihlal buldu (orta önemde,
kanıt sayfasında başlık sırası) ve bu belgeyle aynı PR'da düzeltildi.

| Ekran | İlk denetim | Düzeltmeden sonra |
| --- | --- | --- |
| Arama sonuçları | 0 | 0 |
| Not ayrıntısı | 0 | 0 |
| Yükleme: hesap | 0 | 0 |
| Yükleme: dosya seçme | 0 | 0 |
| Yükleme: öneriler ve onay | 0 | 0 |
| Yükleme: sonuç | 0 | 0 |
| Kanıt sonucu | 1 (başlık sırası) | 0 |

## Yöntem

- **Araç:** axe-core 4 (Deque), kural kümeleri `wcag2a`, `wcag2aa`, `wcag21a`, `wcag21aa` ve `best-practice`.
- **Ortam:** Chrome (başsız), 360 piksel genişlik, Türkçe dil ayarı, `main` 6a46f50. Sayfalar sahte API
  yanıtlarıyla (`web/mock/`) açıldı; her ekran kullanıcının oraya gerçekten ulaştığı adımlarla getirildi (hesap
  açma, dosya seçme, onay ve kayıt, kanıt kontrolü). Kanıt sayfasının zincir kontrolü için signet servisinin yanıtı
  örnek kanıttan üretildi.
- **Klavye:** Ana sayfada Tab tuşuyla 12 adım ilerlendi. Odak sırası sayfadaki sırayla aynı (başlıktaki iki
  bağlantı, ders, arama kutusu, Ara düğmesi, sonuç kartları) ve odaklanan her ögede görünür bir çerçeve var. Konu
  listesi ders seçilmeden kapalı olduğu için sıraya girmiyor; bu beklenen davranış.

## Düzeltmeler

- **Başlık sırası (kanıt sayfası):** "Merkle yolu" başlığı `h1`'den sonra `h3` olarak geliyordu; ekran okuyucu
  kullanan biri için arada bir düzey eksikti. Başlık `h2` yapıldı, görünen boyutu aynı bırakıldı. Bir tarayıcı testi
  (`tests/web/terms.test.mjs`) başlık düzeylerinin birer birer arttığını denetliyor.
- **"?" düğmesinin kayması (öneriler ekranı):** Deneme oturumundan sonra eklenen terim açıklaması düğmesi, dar
  ekranda dijital parmak izinin altına, tek başına bir satıra düşüyordu. Metin ve düğme artık aynı satırda; metin
  gerekirse kendi içinde kırılıyor.

## Daha önce yapılanlar

Kontrast, 44 piksellik dokunma alanları, görünür odak çerçevesi, onay kutusunun zorunlu olduğunun yazılması ve teknik
terimlerin açıklanması #70 ve #108 ile `main`'e girdi. Türkçe metinler deneme oturumu bulgularıyla (#86–#95) gözden
geçirildi.

## Sınırlar

Otomatik denetim WCAG kurallarının yalnızca bir bölümünü yakalar. Ekran okuyucuyla (NVDA, TalkBack) gerçek bir
kullanım denenmedi; pilotta böyle bir gönüllü olursa geri bildirimi bu belgeye eklenir.
