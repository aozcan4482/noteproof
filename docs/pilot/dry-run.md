# Pilot öncesi deneme oturumu (AYS-5)

Görev: AYS-5 · Sahip: aysu · İnceleyen: emine · Kural seti sürüm 3.2

**Durum: tamam (30 Kasım).** Üç öğrenciyle yapıldı; on bulgunun her biri bir GitHub issue'su (#86–#95).

Amaç: 5–9 Aralık pilotundan önce uygulamadaki, kılavuzdaki ve rıza metnindeki sorunları görmek. Her öğrenci
üç görevi yapar (not yükle, not ara, kanıtı kontrol et); gözlemci yardım etmez, takılınan yerleri not alır.
Akış ve sorular `docs/pilot/plan.md` ile aynıdır. Kişisel veri yok: katılımcılar `deneme-NN` koduyla anılır.

## Oturumlar

| Kod | Sınıf | Tarih | Ortam | Cihaz ve ağ |
| --- | --- | --- | --- | --- |
| deneme-01 | 4 | 29 Kasım 2026, akşam | Arda'nın bilgisayarında çalışan uygulama (`main`, `v0.3.0` etiketi öncesi) | Telefon · Wi-Fi |
| deneme-02 | 4 | 29 Kasım 2026, akşam | Aynı ortam | Telefon · Wi-Fi |
| deneme-03 | 3 | 29 Kasım 2026, akşam | Aynı ortam | Telefon · Mobil veri |

Ortam notu: Uygulamanın nasıl çalıştırıldığını ve telefonların ona nasıl bağlandığını (deneme-03 mobil veriyle
bağlandı) Arda bu PR'ın incelemesinde doğrular. deneme-02 ve deneme-03 yorumlarını 30 Kasım'da not alma
şablonuna yazdı; deneme-01'in notları kendi ham notlarıdır. Arama süreleri kronometreyle ölçülmediği için O4'e
girmez.

### deneme-01

**Görev A — Not yükleme:** Tamamladı.
- Yükle düğmesinin ana sayfada belirgin olması gerektiğini söyledi.
- AI'ın ders ve konu önerisini hızlandırıcı buldu; yanlışsa düzeltebilmenin şart olduğunu belirtti.
- "Etiketleri kontrol ettim" kutusunun küçük ya da sönük olursa gözden kaçacağını söyledi.
- Sonuç ekranındaki "hash"i ilk bakışta anlamadı.
- "Beklemede"yi yükleme hatası sanabileceğini söyledi; "Not kaydedildi, kanıtı hazırlanıyor" gibi bir ifade
  önerdi.
- Kendi cümlesiyle: "Notu yükledim, AI ders ve konuyu bulmaya yardım etti, onayladım, arşive gitti; şimdi o
  tarihte orada olduğunu kanıtlayacak şeyin oluşmasını bekliyorum."

**Görev B — Not arama (SEN 401, İşlemler):** Bulundu.
- Süre: yaklaşık 40 saniye; kronometreyle ölçülmedi (O4 için sayılmaz).
- Ders ve konu seçerek aramayı kolay buldu; "İşlemler" aramasında alt konuların da çıkmasını beğendi.
- Kartlardaki yazar ve tarih bilgisini seçim için yararlı buldu.
- WhatsApp'ta fotoğraf ya da anlamsız adlı dosyaları tek tek kaydırarak aradığını, NoteProof'un daha hızlı
  olacağını söyledi.

**Görev C — Kanıt kontrolü:** Kısmen anladı.
- "Kanıtlandı"yı anladı; Merkle ağacının ne işe yaradığını anlamadı, yanında basit bir açıklama istedi.
- Kopya iddiasında kanıtı tarih göstermek için kullanacağını, ama bunun notu kendisinin yazdığını tek başına
  kanıtlamadığını kendisi belirtti.

**Bitiş soruları:**
1. En çok takıldığı yer: yüklemeden sonraki "Beklemede" durumu; ne zaman biteceği belli değil.
2. Anlaşılmayan kelimeler: hash, Merkle ağacı, signet. Yanlarında "?" ile kısa açıklama; hash yerine
   "dijital parmak izi" önerisi.
3. Telefon: filtreler, onay kutusu ve yükle düğmesi parmakla kolay basılacak büyüklükte olmalı.
4. Yurt dışındaki AI servisi: kişisel bilgi olmayan ders notu için sorun görmüyor; verinin saklanıp
   saklanmadığını bilmek istiyor; bu bilginin uzun metnin içinde kaybolmamasını istiyor.
5. Herkese açık olması: anladı; ama her notunu herkese açmak istemeyebilir, kimin göreceğini seçmek istiyor.
6. Kullanır mı: 4/5. Not kalitesine ve gizlilik ayarına bağlı.
7. Tek değişiklik: gizlilik ayarı (herkese açık / yalnızca sınıf / yalnızca ben).

**Öğrencinin "dikkat edilmesi gerekenler" listesi:** AI'ın yanlış etiket atması; onay kutusunun gözden
kaçması; "Beklemede"nin hata sanılıp notun tekrar yüklenmesi; "olası kopya"nın "kopya çekti" diye
anlaşılması; kanıtın yazarlık kanıtı sanılması; rıza metnindeki yurt dışı ve görünürlük bilgisinin fark
edilmemesi.

### deneme-02

**Görev A — Not yükleme:** Tamamladı.
- Yükle düğmesini kolayca buldu.
- AI'ın ders ve konu önerilerini genel olarak uygun buldu; yüklemeden önce kontrol edip değiştirebilmeyi iyi
  buldu.
- "Etiketleri kontrol ettim" kutusunu fark etti.
- Hash'i notun dijital parmak izi, "Beklemede"yi zincirdeki doğrulamanın henüz bitmediği diye anladı.

**Görev B — Not arama:** Bulundu (1. arama). Süre yaklaşık 35 saniye; O4 için sayılmaz.
- Ders ve konu seçimini kolay buldu; kartlarda yazar ve tarihi gördü.
- WhatsApp'ta gruplar ve eski mesajlar arasında aramaya göre daha hızlı ve düzenli buldu.

**Görev C — Kanıt kontrolü:** Kısmen anladı.
- Proof sayfasını buldu; "Kanıtlandı"yı notun belirli bir tarihte var olduğu diye anladı.
- Merkle ağacının ne işe yaradığını ilk bakışta anlamadı; açıklayıcı bir metin istedi.
- Kopya iddiasında kanıtı notun daha önce kendisi tarafından yüklendiğini göstermek için kullanacağını söyledi.

**Bitiş soruları:**
1. En çok proof sayfasında ve Merkle ağacını anlamakta takıldı.
2. Hash, Merkle ve signet herkesin bildiği terimler değil; kısa açıklama istedi.
3. Telefonda genel olarak rahat; bazı açıklama yazıları küçük.
4. Yurt dışındaki AI servisine gönderimi fark etti; daha açık bilgilendirme istedi.
5. Herkese açık olması soru işareti; gizlilik seçeneği istedi.
6. Kullanır mı: 4/5.
7. Tek değişiklik: teknik terimlerin basitçe açıklanması ve kanıt ekranının daha anlaşılır olması.

Hata ya da beklenmeyen bir şey olmadı.

### deneme-03

**Görev A — Not yükleme:** Yardımla tamamladı.
- Yükle düğmesini ilk başta fark etmedi, ekrana bir süre baktıktan sonra buldu.
- AI'ın önerdiği ders doğruydu; konu etiketlerinden birini değiştirdi. Alt konu önerisini beğendi.
- "Etiketleri kontrol ettim" kutusunu fark etti ama işaretlemenin zorunlu olup olmadığını anlamadı.
- Hash'i nota özel bir kod diye anladı; "Beklemede"nin işlemin bitmediğini gösterdiğini anladı ama neden
  beklediğini anlamadı.

**Görev B — Not arama:** Bulundu (2. arama). Süre yaklaşık 52 saniye; O4 için sayılmaz.
- Önce dersi, sonra konuyu seçti; ilk denemede yanlış konuya baktığı için geri dönüp yeniden aradı.
- Kartlardaki yazar ve tarih bilgisini seçim için yararlı buldu.
- WhatsApp'a göre daha düzenli buldu; filtrelerin ilk kullanımda daha anlaşılır olabileceğini söyledi.

**Görev C — Kanıt kontrolü:** Kısmen anladı.
- Proof sayfasını biraz aradıktan sonra buldu.
- "Kanıtlandı"yı notun sisteme yüklendiğinin doğrulanması diye anladı.
- Merkle ağacını anlamadı; notların doğrulanmasıyla ilgili teknik bir sistem diye düşündü.
- Kopya iddiasında sayfayı göstereceğini, ama sistemin bunu nasıl kanıtladığını bilmediğini söyledi.

**Bitiş soruları:**
1. En çok kanıt sayfasında ve teknik terimlerde takıldı.
2. Hash, Merkle ve signet'i anlamadı; soru işareti ya da kısa açıklama istedi.
3. Telefonda rahat; açıklama metinleri daha büyük olabilir.
4. Yurt dışındaki AI servisine gönderimi fark etti ve tereddüt etti; hangi bilgilerin gönderildiğinin açıkça
   yazmasını istedi.
5. Herkese açık olması onu rahatsız etti; gizlilik ya da yalnızca belirli kişilere gösterme seçeneği istedi.
6. Kullanır mı: 3/5. Fikir kullanışlı, gizlilik ve kullanım kolaylığı geliştirilmeli.
7. Tek değişiklik: notları özel ya da herkese açık ayarlayabilme.

Beklenmeyen şey: İlk aramada yanlış konu seçtiği için notu bulamadı; filtreyi değiştirmesi gerekti.

## Bulgular ve issue'lar

| # | Bulgu | Kaç öğrenci | Kime | Issue |
| --- | --- | --- | --- | --- |
| 1 | Hash, Merkle ağacı, signet anlaşılmıyor; kısa açıklama ("?"), hash yerine "dijital parmak izi" | 3 | Erdener | #86 |
| 2 | Gizlilik seçeneği: herkese açık / yalnızca sınıf / yalnızca ben | 3 | Arda | #87 |
| 3 | Rıza metninde yurt dışı aktarım (hangi bilgi gidiyor, saklanıyor mu) ve görünürlük kısa ve öne çıkmış olmalı | 3 | Aysu | #88 |
| 4 | "Beklemede"nin anlamı ve ne zaman biteceği belli değil; hata sanılabilir | 2 | Erdener | #89 |
| 5 | Kanıt sayfası zor bulunuyor ve neyi kanıtladığı (tarih, yazarlık değil) anlaşılmıyor | 3 | Erdener | #90 |
| 6 | Yükle düğmesi ana sayfada yeterince belirgin değil | 2 | Erdener | #91 |
| 7 | Açıklama yazıları telefonda küçük; onay kutusu ve düğmeler parmakla kolay basılmalı | 3 | Erdener | #92 |
| 8 | "Etiketleri kontrol ettim" kutusunun zorunlu olduğu anlaşılmıyor | 1 | Erdener | #93 |
| 9 | Ders ve konu filtreleri ilk kullanımda anlaşılmıyor; yanlış konu seçilince sonuç yok | 1 | Erdener | #94 |
| 10 | "Olası kopya" uyarısı hüküm gibi anlaşılabilir | 1 | Erdener, Emine | #95 |

Kullanır mı (1–5): 4, 4, 3.

## Pilottan önce değişmesi gerekenler

1. Rıza metni (bulgu 3): yurt dışına giden bilgi ve görünürlük, metnin başında kısa maddeler hâlinde. Aysu, `plan.md` bölüm 7.
2. Terimler ve kanıt ekranı (bulgu 1, 4, 5): pilot gönüllüleri kanıt görevini yapacağı için öncelikli. Erdener.
3. Gizlilik seçeneği (bulgu 2): pilota yetişmezse gönüllülere notlarının herkese açık olacağı oturumdan önce
   açıkça söylenir. Karar Arda'nın.
