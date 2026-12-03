# NoteProof kullanım kılavuzu

Görev: ERD-7 · Sahibi: erdener · İnceleyen: aysu

NoteProof'u üç kişi kullanır: notunu kaydeden **not yazarı**, not arayan **okuyucu** ve bir notun ne zaman
kaydedildiğini kontrol eden **doğrulayıcı**. Okuyucu ve doğrulayıcının hesap açmasına gerek yoktur.
Sayfalar telefonda da çalışır.

<!-- NP-TODO(erdener): her bölüme 360 px ekran görüntüleri; deneme oturumu düzeltmeleri (#86–#95) girince -->

## Önce bilmen gerekenler

- **Kanıt neyi gösterir:** dosyanın bu tarihte var olduğunu ve hangi takma adın kaydettiğini. Notu ilk kimin
  yazdığını göstermez.
- **Bitcoin'e ne gider:** yalnızca o günün bütün notlarından hesaplanan 32 byte'lık bir özet (Merkle kökü).
  Notun kendisi, adın ya da öğrenci numaran zincire gitmez.
- **Yalnızca kendi notunu yükle.** Hoca slaytı, kitap sayfası ya da başkasının notu yüklenmez.
- **Gerçek adını yazma.** Hesaplar takma adlıdır; takma adına adını ya da öğrenci numaranı koyma.
- **Yapay zekâ ve yurt dışı (KVKK):** Notunun metni, ders ve konu önerisi için yurt dışındaki bir yapay zekâ
  servisine (Groq, ABD) gönderilir; servis metni saklamaz. Notuna adını, öğrenci numaranı ya da başkasının
  kişisel bilgisini yazma.
- **Görünürlük:** Yüklediğin not, arşivi kullanan herkes tarafından aranabilir ve açılabilir; notun yanında
  takma adın ve kayıt tarihin görünür.
- **Kaldırma:** Notunun arşivden kaldırılmasını istersen ya da bir notun sana ait olduğunu düşünüyorsan
  müşteri temsilcisine (Aysu) yaz; bildirimde notun bağlantısı ya da hash'i yeterli, isim gerekmez. Not,
  dosyası ve kayıtlarıyla birlikte silinir. Zincirdeki 32 byte'lık değer silinmez ama ondan notun içeriğine
  ulaşılamaz.

## 1. Not yazarı: notunu kaydet

Adres: `upload.html` (ana sayfanın üstündeki "Yükle" düğmesi).

1. **Hesap oluştur.** Bir takma ad seç: 3–32 karakter, küçük harf, rakam, alt çizgi (`_`) ve tire (`-`).
   Örnek: `mavi_kalem`. Hesap bu tarayıcıda saklanır; tarayıcı verilerini silersen ya da başka bir cihaza
   geçersen yeni bir hesap açman gerekir. Aynı takma ad ikinci kez alınamaz.
2. **Dosyayı seç ya da sürükle.** PDF, JPEG, PNG ya da metin dosyası; en çok 10 MB. Bu adımda hiçbir şey
   kaydedilmez; sistem dosyayı inceler ve sana öneriler gösterir.
3. **Önerileri kontrol et.** Yapay zekâ notun dersini, konularını ve iki cümlelik bir özetini önerir.
   - Yanlış konuyu `×` ile çıkar; eksik konuyu "+ Listeden konu ekle" ile ekle. Konular yalnızca listeden
     seçilir, elle yazılamaz.
   - Başlığı ve özeti istediğin gibi düzelt.
   - Öneri gelmediyse (ör. fotoğraftaki yazı okunamadıysa) ders ve konuyu listeden kendin seç.
4. **"Olası kopya" uyarısı** görürsen: notun daha önce kaydedilmiş bir nota çok benziyor demektir. Bu bir
   suçlama değil, bilgidir. Uyarıdaki bağlantı önceki notun kanıtını açar. Kendi notunsa kaydetmeye devam
   edebilirsin.
5. **"Etiketleri kontrol ettim" kutusunu işaretle ve Kaydet'e bas.** Kayıt isteği yalnızca bu adımda gider.
   "Vazgeç" hiçbir şey kaydetmez.
6. **Sonuç ekranı:** notun hash'i (dosyanın parmak izi) ve kayıt zamanı. Kanıt, o günün notları gece 23:00'te
   toplu olarak Bitcoin'e yazıldıktan ve işlem onaylandıktan sonra hazır olur; notun rozeti o zaman
   "Beklemede"den "Kanıtlandı"ya döner.

Sık görülen mesajlar:

| Mesaj | Ne yapmalı |
| --- | --- |
| Bu dosya türü desteklenmiyor | Dosyayı PDF, JPEG, PNG ya da metin olarak kaydet; Word dosyasını Word'de "Farklı Kaydet → PDF" ile PDF olarak kaydet |
| Dosya 10 MB'tan büyük | PDF'i sıkıştır ya da sayfaları ayır |
| Bu dosya zaten kayıtlı | Aynı dosya daha önce kaydedilmiş; ekrandaki bağlantı o kaydın kanıtını açar |
| Etiketler kurallara uymuyor. Konuyu listeden seç. | İşaretli alanda dersi ya da konuyu listeden yeniden seç |
| Önizlemenin süresi doldu | Dosyayı yeniden yükle |

## 2. Okuyucu: not ara

Adres: ana sayfa (`/`).

1. **Ders** ve istersen **konu** seç. Bir konu seçince onun **alt konularındaki** notlar da gelir: "İşlemler"
   arandığında "İşlem ücretleri" ve "Ücret oranı" etiketli notlar da listelenir.
2. İstersen **kelime** yaz; başlıkta ve özette aranır. Büyük/küçük harf ve Türkçe karakter fark etmez
   ("ucret" yazmak "Ücret"i de bulur).
3. Her sonuç kartında başlık, yazarın takma adı, kayıt tarihi ve kanıt rozeti görünür:
   **Kanıtlandı** (Bitcoin'e damgalandı) ya da **Beklemede** (bu gecenin damgasını bekliyor).
4. Kartta **"Olası kopya"** satırı varsa, not daha önceki bir nota çok benziyor demektir; satır önceki notun
   kanıtına bağlanır. Karar senin; sistem intihal kararı vermez.
5. Kartı açınca notun özeti, konuları, hash'i ve **"Kanıtı kontrol et"** bağlantısı görünür.

Sonuç çıkmazsa "Süzgeçleri sıfırla" ile baştan ara ya da daha genel bir konu seç.

## 3. Doğrulayıcı: bir notun kanıtını kontrol et

Adres: `proof.html`. Hesap gerekmez; NoteProof'un sunucusu kapalıyken de çalışır.

1. **Not dosyasını seç.** Dosya bilgisayarından ya da telefonundan çıkmaz; parmak izi (hash) tarayıcıda
   hesaplanır.
2. **Kanıtı seç:** bir nottan geldiysen "Sunucudan al" hazır işaretlidir. Sunucuya ulaşılamıyorsa elindeki
   kanıt dosyasını (`.json`) "Bilgisayarımdan seç" ile yükle.
3. **Kontrol et'e bas.** Olası sonuçlar:
   - **Kanıtlandı** (yeşil): dosya kayıtlı dosyanın aynısı ve kanıttaki Merkle yolu kökü veriyor.
   - **Bu dosya kayıtlı dosya değil** (kırmızı): dosyada tek bir karakter bile değişmişse ya da başka bir dosya
     seçildiyse bu çıkar.
   - **Kanıt dosyası bozuk** ya da **NoteProof'un kurallarıyla üretilmemiş**: kanıt dosyası değiştirilmiş ya da
     başka bir sistemden gelmiş.
4. Sonuç yeşilse altında şunlar görünür:
   - **Ağ, blok, zaman ve işlem:** kökün yazıldığı Bitcoin işlemi ve bloğun zamanı.
   - **Zincir kontrolü:** kökün gerçekten o işlemin içinde ve işlemin onaylı olduğu, herkese açık bir signet
     servisinden ayrıca kontrol edilir. Deneme ağında (regtest) bu adım yapılamaz; sayfa bunu söyler.
   - **Merkle yolu:** dosyanın hash'inden köke giden yol bir ağaç olarak çizilir. Yeşil kutular senin
     dalındır; her düzeyde senin dalın ve kardeşi birleşip bir üst düğümü verir. En üstteki düğüm, Bitcoin'e
     yazılan köktür.

Kanıt, dosyanın o tarihte var olduğunu gösterir. İki notun hangisinin "asıl" olduğuna karar vermez.
