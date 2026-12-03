# NoteProof kullanım kılavuzu

Görev: ERD-7 · Sahibi: erdener · İnceleyen: aysu

NoteProof'u üç kişi kullanır: notunu kaydeden **not yazarı**, not arayan **okuyucu** ve bir notun ne zaman
kaydedildiğini kontrol eden **doğrulayıcı**. Okuyucu ve doğrulayıcının hesap açmasına gerek yoktur.
Sayfalar telefonda da çalışır. Yükleme ve kanıt sayfasından ana sayfaya, sol üstteki **"‹ Ana sayfa"**
düğmesiyle dönülür.

Ekran görüntüleri 360 piksel genişliğinde bir telefon ekranında, örnek (sahte) verilerle alınmıştır.
Teknik bir terimin yanında **?** düğmesi görürsen ona dokun; kısa bir açıklama açılır.

## Önce bilmen gerekenler

- **Dijital parmak izi (hash):** dosyanın içeriğinden hesaplanan 64 karakterlik koddur. Dosyada tek bir harf
  değişse parmak izi de değişir. Sayfalarda kısaltılmış hâli görünür (ör. `7c1a...6950`).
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
  müşteri temsilcisine (Aysu) yaz; bildirimde notun bağlantısı ya da dijital parmak izi yeterli, isim
  gerekmez. Not, dosyası ve kayıtlarıyla birlikte silinir. Zincirdeki 32 byte'lık değer silinmez ama ondan
  notun içeriğine ulaşılamaz.

## 1. Not yazarı: notunu kaydet

Adres: `upload.html` (ana sayfanın üstündeki mavi "Yükle" düğmesi).

Sayfanın üstündeki mavi kutu, notunun metninin yurt dışına gönderildiğini hatırlatır (yukarıdaki "Yapay zekâ
ve yurt dışı" maddesi). Dosyanı seçmeden önce oku.

<img src="img/1-yukle-dosya-sec.png" width="300" alt="Yükleme sayfası: yurt dışı aktarım bilgisi ve dosya seçme alanı">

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
4. **"Olası kopya" uyarısı** görürsen: notun daha önce kaydedilmiş bir nota benziyor demektir. Uyarı yalnızca
   otomatik bir metin benzerliğidir, kopya kararı değildir. Uyarıdaki "Önceki notun kanıtı" bağlantısı önceki
   notun kanıtını açar. Kendi notunsa kaydetmeye devam edebilirsin.
5. **Çerçeveli "Etiketleri kontrol ettim" kutusunu işaretle ve Kaydet'e bas.** Kutu işaretlenmeden Kaydet
   düğmesi çalışmaz. Kayıt isteği yalnızca bu adımda gider; "Vazgeç" hiçbir şey kaydetmez.

   <img src="img/2-yukle-oneriler.png" width="300" alt="Öneriler ekranı: olası kopya uyarısı, ders, konular, özet ve onay kutusu">

6. **Sonuç ekranı: "Not kaydedildi".** Notun dijital parmak izi ve kayıt zamanı görünür. Yanındaki
   **Beklemede** rozeti bir hata değildir; notu yeniden yüklemen gerekmez. O günün notları gece 23:00'te toplu
   olarak Bitcoin'e yazılır ve işlem onaylanınca kanıt hazır olur (genellikle ertesi sabah); rozet o zaman
   **Kanıtlandı**'ya döner. **"Kanıt sayfası"** düğmesi notunun kanıt sayfasını açar; ertesi sabah oradan
   kontrol edebilirsin.

   <img src="img/3-yukle-sonuc.png" width="300" alt="Sonuç ekranı: Not kaydedildi, Beklemede rozeti ve Kanıt sayfası düğmesi">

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

1. Önce **ders**, sonra istersen **konu** seç; konudan emin değilsen "Bütün konular"da bırak. Bir konu seçince
   onun **alt konularındaki** notlar da gelir: "İşlemler" arandığında "İşlem ücretleri" ve "Ücret oranı"
   etiketli notlar da listelenir.
2. İstersen **kelime** yaz; başlıkta ve özette aranır. Büyük/küçük harf ve Türkçe karakter fark etmez
   ("ucret" yazmak "Ücret"i de bulur).
3. Her sonuç kartında başlık, yazarın takma adı, kayıt tarihi ve kanıt rozeti görünür:
   **Kanıtlandı** (Bitcoin'e damgalandı) ya da **Beklemede** (kanıtı bu gece hazırlanıyor).
4. Kartta **"Olası kopya"** kutusu varsa, not daha önceki bir nota benziyor demektir. Bu otomatik bir metin
   benzerliğidir, kopya kararı değildir; kutudaki bağlantı önceki notun kanıtını açar. Karar senin.
5. Kartı açınca notun özeti, konuları, dijital parmak izi ve **"Kanıtı kontrol et"** bağlantısı görünür.

<img src="img/4-arama.png" width="300" alt="Arama sonuçları: Kanıtlandı ve Beklemede rozetli kartlar, olası kopya kutusu">

Seçtiğin konuda not yoksa sayfa bunu söyler ve **"Bütün konularda ara"** düğmesini gösterir; dokununca aynı
derste bütün konular aranır. "Süzgeçleri sıfırla" ise her şeyi baştan alır.

<img src="img/5-arama-sonuc-yok.png" width="300" alt="Sonuç yok ekranı: Bütün konularda ara düğmesi">

## 3. Doğrulayıcı: bir notun kanıtını kontrol et

Adres: `proof.html` (ana sayfanın üstündeki "Kanıt kontrol et" bağlantısı ya da bir notun kartındaki
"Kanıtı kontrol et"). Hesap gerekmez; NoteProof'un sunucusu kapalıyken de çalışır.

1. **Not dosyasını seç.** Dosya bilgisayarından ya da telefonundan çıkmaz; parmak izi (hash) tarayıcıda
   hesaplanır.
2. **Kanıtı seç:** bir nottan geldiysen "Sunucudan al" hazır işaretlidir. Sunucuya ulaşılamıyorsa elindeki
   kanıt dosyasını (`.json`) "Bilgisayarımdan seç" ile yükle.
3. **Kontrol et'e bas.** Olası sonuçlar:
   - **Kanıtlandı** (yeşil): dosya kayıtlı dosyanın aynısı ve kanıttaki Merkle yolu kökü veriyor. Hemen
     altında kanıtın sınırı yazar: notu ilk kimin yazdığını göstermez.
   - **Bu dosya kayıtlı dosya değil** (kırmızı): dosyada tek bir karakter bile değişmişse ya da başka bir dosya
     seçildiyse bu çıkar.
   - **Kanıt dosyası bozuk** ya da **NoteProof'un kurallarıyla üretilmemiş**: kanıt dosyası değiştirilmiş ya da
     başka bir sistemden gelmiş.
4. Sonuç yeşilse altında şunlar görünür:
   - **Kanıt dosyasını indir:** kanıtı sunucudan aldıysan bu düğmeyle `.json` dosyası olarak kaydet. Sunucu
     kapalıyken bu dosyayla, 2. adımdaki "Bilgisayarımdan seç" seçeneğiyle aynı kontrolü yapabilirsin.
   - **Ağ, blok, zaman ve işlem:** kökün yazıldığı Bitcoin işlemi ve bloğun zamanı.
   - **Zincir kontrolü:** kökün gerçekten o işlemin içinde ve işlemin onaylı olduğu, herkese açık bir signet
     servisinden ayrıca kontrol edilir. Deneme ağında (regtest) bu adım yapılamaz; sayfa bunu söyler.
   - **Merkle yolu:** dosyanın parmak izinden köke giden yol bir ağaç olarak çizilir. Yeşil kutular senin
     dalındır; her düzeyde senin dalın ve kardeşi birleşip bir üst düğümü verir. En üstteki düğüm, Bitcoin'e
     yazılan köktür.

   **?** düğmeleri dijital parmak izini, signet'i (Bitcoin'in deneme ağı) ve Merkle yolunu kısaca açıklar.

   <img src="img/6-kanit-sonuc.png" width="300" alt="Kanıt sonucu: Kanıtlandı, kanıtın sınırı, Kanıt dosyasını indir, zincir kontrolü ve Merkle yolu">

Kanıt, dosyanın o tarihte var olduğunu gösterir. İki notun hangisinin "asıl" olduğuna karar vermez.
