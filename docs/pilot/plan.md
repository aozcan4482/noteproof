# Pilot planı

Görev: AYS-3 · Sahip: aysu · İnceleyen: arda, emine · Kural seti sürüm 2.3

**Durum: tamam (29 Kasım).** Arda onayladı; Emine'nin yorumları işlendi; önceki "öneri" maddeleri
kesinleşti. Pilot dersleri listesi (bölüm 4) Eylem'e iletildi.
Ölçüm protokolü (bölüm 6) pilot başlamadan önce kesinleşir ve pilot sırasında değişmez.

## 1. Amaç

Sistemin gerçek kullanıcılar için çalıştığını göstermek (P11 Validation):

- **O4:** Bir konudaki notu bulmanın medyan süresi. Başlangıç 15 dakika, hedef 2 dakika ya da daha az.
- Gönüllülerin üç ana işi (not yükle, not ara, kanıtı kontrol et) yardımsız yapıp yapamadığı.
- Geri bildirim: neyin anlaşılmadığı, neyin eksik olduğu. Her bulgu bir GitHub issue'su olur.
- Pilot notları O1 (24 saat içinde kanıt) ve O2 (onaylı etiketler shape'lerden geçiyor) ölçümlerinde de
  kullanılır (Burak, Eylem).

## 2. Tarihler

| Tarih | Ne |
| --- | --- |
| 29 Kasım | Deneme oturumu, 3 öğrenci (AYS-5, `docs/pilot/dry-run.md`). Bulgular #86–#95 |
| 2–4 Aralık | Gönüllü çağrısı ve kayıt; dersler listesi Eylem'de (EYL-8, 2 Aralık) |
| 4 Aralık | `v0.9.0` (signet'te günlük timestamp çalışıyor) |
| 5–6 Aralık | **Yükleme:** gönüllüler kendi notlarını yükler |
| 7–9 Aralık | **Arama:** quiz haftasında not arama; O4 ölçümleri; kanıt kontrolü |
| 9 Aralık | Geri bildirim formu kapanır; `docs/pilot/results.md` |
| 10 Aralık | Kabul ve doğrulama yazısı (AYS-7) |

Ön koşul: signet'te günlük timestamp (Burak, BRK-7). Hazır değilse pilot regtest demosuyla yapılmaz;
tarih Arda ile konuşulur.

## 3. Gönüllüler

| | |
| --- | --- |
| Kimler | Yazılım Mühendisliği 3. ve 4. sınıf öğrencileri (müşteri). Ekip üyeleri gönüllü sayılmaz |
| Hedef sayı | **10 gönüllü**, her biri 2 ölçülü arama yapar; O4 için gereken 20 süre çıkar. Biri gelmezse 20 ölçüm yine tamamlansın diye **12 kişiye** ulaşılır |
| Nasıl bulunur | Öğrencilere tek tek mesajla ulaşıldı (1 Aralık); ankete katılanlara öncelik verildi. Gruplara duyuru yapılmadı. Katılım gönüllüdür, karşılığında not ya da ödül yoktur |
| Kayıt | Anonim Google Formu (e-posta toplanmaz, giriş istenmez): https://forms.gle/FJjmBpboEYjm62n97. Formun açıklaması bölüm 7'deki metindir; iki onay kutusu, takma ad, sınıf, dersler ve uygun günler sorulur. Form yanıtları ham veridir, repoya girmez (bölüm 9) |
| Kayıt durumu (1 Aralık) | **12 kayıt:** 4. sınıf 10, 3. sınıf 2; 12'si de iki kutuyu işaretledi. Dersler: SEN0401 6, SEN0415 3, COM5031 2, COM0418 1. Yükleme gününe uygun 9 kişi (5 Ara: 3, 6 Ara: 7), arama gününe uygun 10 kişi (7 Ara: 3, 8 Ara: 6, 9 Ara: 7). Yalnızca yükleme günü seçen 2 kişiye arama günü de soruldu, ikisi de kabul etti; arama yapabilecek kişi sayısı 12 (günleri birlikte ayarlanacak). Yükleyecekleri not sayısı formda sorulmadı; yükleme yapacaklara ayrıca soruluyor |
| Kimlik | Her gönüllü kendi takma adını seçer. Belgelerde `gönüllü-01` … diye anılır. Takma adla `gönüllü-NN` eşleşmesi yalnızca Aysu'nun bilgisayarında tutulur, repoya girmez |

## 4. Dersler (Eylem'e iletilen liste)

Pilotta gönüllülerin kendi notlarını yükleyebilmesi için notlarının olduğu derslerin sözlükte olması
gerekir (EYL-8). Öğrenciler SEN0401'e ek olarak dört ders istedi. Her dersin kaynağı, ana konuları ve alt
konuları (Türkçe ve İngilizce, en çok üç düzey) `docs/pilot/courses.md`'de; liste 29 Kasım'da Eylem'e
iletildi.

| Ders kodu | Ders adı | Durum |
| --- | --- | --- |
| SEN0401 | Özel Konular: Blokzincir / Special Topics: Blockchain | Sözlükte var |
| COM5031 | İşletim Sistemleri / Operating Systems | Sözlükte (#84) |
| SEN0414 | İleri Programlama / Advanced Programming | Sözlükte (#84) |
| SEN0415 | İleri Web Programlama / Advanced Web Programming | Sözlükte (#84) |
| COM0418 | Görüntü İşleme / Image Processing | Sözlükte (#84) |

Gönüllü kayıt formunda yine "Hangi derslerin notunu yükleyebilirsin?" sorulur. Listede olmayan bir ders
çıkarsa Eylem'e ayrıca iletilir.

## 5. Görevler

Her gönüllü üç iş yapar:

| # | Görev | Ne zaman | Başarı |
| --- | --- | --- | --- |
| G1 | **Not yükle:** kendi notlarından en az 2'sini yükle, AI'ın önerdiği ders ve konuları kontrol edip onayla | 5–6 Aralık | Not kaydedildi; etiketler onaylandı |
| G2 | **Not ara:** verilen bir konudaki notu bul ve aç (ölçülür, bölüm 6) | 7–9 Aralık | Doğru not açıldı |
| G3 | **Kanıtı kontrol et:** kendi notunun proof sayfasını aç, dosyanı seç, sonucu gör | 7–9 Aralık (kanıt hazır olduktan sonra) | "Kanıtlandı" görüldü |

## 6. Ölçüm protokolü (O4)

Bu protokol ölçmeden önce kesinleşir ve ölçüm sırasında değişmez.

| | |
| --- | --- |
| Kim ölçer | Aysu; Emine yardım eder. Her ölçümde bir gözlemci, kronometre (telefon) ile |
| Cihaz | Gönüllünün kendi telefonu |
| Konu nasıl verilir | Gözlemci, listeden bir konuyu ders adıyla birlikte söyler (ör. "SEN 401, İşlem ücretleri"). Gönüllü kendi yüklediği notun konusunu almaz |
| Konu listesi | Ölçümden önce yazılır. Her konuda, gönüllünün kendisi dışında biri tarafından yüklenmiş en az bir not bulunur. Liste hem üst konular (ör. "İşlemler") hem alt konular (ör. "Ücret oranı") içerir; böylece S5'teki alt konu araması da sınanır |
| İlk kullanım | Ölçülen ilk aramadan önce gönüllü uygulamayı **1 dakika** serbestçe gezer. Böylece ölçülen süre, ekranı ilk kez görme süresinden ayrılır |
| Süre ne zaman başlar | Gözlemci konuyu söylemeyi bitirdiği anda |
| Süre ne zaman biter | Gönüllü o konudaki doğru bir notun ayrıntı ekranını açtığı anda |
| Doğru not | O konuyla (ya da alt konularından biriyle) etiketli herhangi bir not |
| Yardım | Gözlemci yardım etmez, ipucu vermez. Gönüllü soru sorarsa "sistemde nasıl yapardın?" der |
| Başarısız arama | 10 dakikada bulunamazsa durdurulur ve süre 10 dakika olarak, "bulunamadı" notuyla yazılır. Medyana dahil edilir (dışarıda bırakılmaz) |
| Kaç ölçüm | 20 arama. Bir gönüllüye en çok 2 arama |
| Ne kaydedilir | gönüllü kodu, tarih, **arama sırası (1 / 2)**, konu, **ağ (Wi-Fi / mobil veri)**, süre (saniye), bulundu / bulunamadı, gözlemci notu. İsim yok |
| Sonuç | 20 sürenin medyanı. Hedef ≤ 2 dakika. Yanında **bulunma oranı** (20 aramanın kaçında not bulundu) ayrı yazılır. Öğrenme etkisini görmek için 1. ve 2. aramaların medyanları da ayrı verilir. Ağ sütunu, 3 saniye sınırı (D10) için Erdener'in ölçümüyle karşılaştırılır. Sonuç olduğu gibi yazılır; hedef tutmazsa olası nedeni yazılır |

Not: Anketteki 15 dakika öğrencilerin tahminiydi; pilottaki süre kronometreyle ölçülür. Bu fark sonuç
yazısında belirtilir.

## 7. Bilgilendirme ve açık rıza metni

Gönüllüye katılmadan önce okunur ya da gönderilir. Kayıt formunun ilk sorusu olarak onaylanır.

5 Aralık'ta Cloudflare bilgisi eklendi (uygulama pilotta Cloudflare tüneliyle açık, #143). Bu tarihten önce
kaydolan 12 gönüllüye güncel metin gönderilir ve onayları yeniden alınır; yeniden onay vermeyen gönüllü
pilota katılmaz. Kayıt formunun açıklaması ve onay kutusu da güncel metne göre değiştirilir. Aynı gün
Cloudflare'in bağlanan kişinin IP adresini de gördüğü eklendi (Emine'nin incelemesi); gönüllüler bunun için
ayrıca bilgilendirilir.

> **NoteProof pilotuna katılım hakkında**
>
> **Kısaca, imzalamadan önce bil:**
> - **Yurt dışından geçen:** Uygulamaya ABD merkezli Cloudflare şirketinin sunucuları üzerinden ulaşıyorsun:
>   yüklediğin dosya, takma adın, aramaların ve bağlandığın IP adresi bu sunuculardan geçer. Ayrıca ders ve
>   konu önerisi için notunun metni ABD merkezli Groq'un yurt dışındaki yapay zekâ sunucularına gider;
>   Groq'a takma adın ve dosyanın kendisi gitmez, Groq metni saklamaz.
> - **Kim görür:** Yüklediğin notu arşivi kullanan herkes görebilir; yanında takma adın ve tarih yazar.
>   Şu an "yalnızca ben" ya da "yalnızca sınıf" seçeneği yok.
> - **Zincire giden:** Yalnızca 32 byte'lık bir parmak izi. Notun içeriği, adın ya da numaran gitmez.
> - **Vazgeçersen:** Aysu'ya yaz; notun arşivden silinir.
>
> Ayrıntılar aşağıda.
>
> NoteProof, öğrencilerin kendi ders notlarını kaydettiği ve konuya göre aradığı bir arşivdir. Bu pilot,
> Yazılım Mühendisliği proje dersindeki ekibimizin sistemi gerçek kullanıcılarla denemesi içindir.
>
> **Ne topluyoruz:** yüklediğin notlar, seçtiğin takma ad, not arama süren ölçümleri ve geri bildirim
> formuna verdiğin yanıtlar.
>
> **Ne toplamıyoruz:** adın, öğrenci numaran ya da e-posta adresin. Sistem bunları sormaz ve saklamaz.
>
> **Uygulamaya Cloudflare üzerinden ulaşırsın.** Pilot süresince uygulama bir ekip üyesinin bilgisayarında
> çalışır ve ABD merkezli Cloudflare şirketinin tüneliyle internete açılır. Yüklediğin dosya, takma adın,
> yaptığın aramalar ve bağlandığın IP adresi Cloudflare'in yurt dışındaki sunucularından geçer. Bu yüzden
> notlarına kişisel bilgi yazma; bu, yalnızca arama yapacaksan da geçerlidir, çünkü aramaların da bu
> sunuculardan geçer.
>
> **Notunun metni yurt dışına gider.** Yüklediğin notun dersini ve konularını önermek için notun metni,
> yapay zekâ servisi Groq'un (ABD merkezli bir şirket) yurt dışındaki sunucularına gönderilir. Servis bu
> metni saklamaz. Groq'a adın ya da takma adın gönderilmez. Notunda
> senin ya da başkasının kişisel bilgisi (ad, numara, telefon) varsa o bilgi de yurt dışına gitmiş olur;
> bu yüzden notlarına bu tür bilgileri yazma ya da yüklemeden önce çıkar.
>
> **Notların arşivde herkese açıktır.** Yüklediğin not, arşivi kullanan herkes tarafından aranabilir ve
> açılabilir; notun yanında takma adın ve kayıt tarihin görünür.
>
> **Notların zincire gitmez.** Her gece o günün notlarından hesaplanan 32 byte'lık tek bir değer Bitcoin
> test ağına (signet) yazılır. Bu değerden notun içeriğine ulaşılamaz.
>
> **Kanıtın sınırı:** Kanıt, notunun o tarihte var olduğunu ve onu senin kaydettiğini gösterir. Notu ilk
> kimin yazdığını göstermez.
>
> **Katılım gönüllüdür.** İstediğin zaman bırakabilirsin. Notunun arşivden kaldırılmasını istersen
> Aysu'ya yazman yeterli; not, dosyası ve kayıtlarıyla birlikte silinir.
>
> **Sonuçlar** yalnızca toplu sayılar ve isimsiz alıntılar olarak proje raporunda kullanılır.
>
> ☐ Okudum, pilota gönüllü olarak katılmayı ve uygulamayı kullanırken dosyalarımın, takma adımın,
> aramalarımın ve IP adresimin Cloudflare'in yurt dışındaki sunucularından geçmesini kabul ediyorum.
>
> ☐ Notlarımın metninin etiket önerisi için Groq'un yurt dışındaki sunucularına gönderilmesini kabul ediyorum.
>
> İkinci kutu işaretlenmeden not yüklenmez. Yalnızca arama ve kanıt kontrolü yapmak istersen birinci kutu
> yeterlidir.

## 8. Geri bildirim formu soruları

Google Forms, pilotun sonunda. İsim ve numara sorulmaz. Gönüllü kodunu (`gönüllü-NN`) gözlemci verir.

1. Gönüllü kodun: (kısa yanıt)
2. Not yüklemek ne kadar kolaydı? (1 = çok zor … 5 = çok kolay)
3. AI'ın önerdiği ders ve konular notuna uyuyor muydu? (Hepsi uydu / Bazıları uydu / Hiçbiri uymadı)
4. Önerileri düzeltmen gerekti mi? Gerektiyse neyi? (uzun yanıt)
5. Not aramak ne kadar kolaydı? (1–5)
6. Aradığın notu bulmak, alıştığın yoldan (WhatsApp, fotoğraflar) daha mı hızlıydı? (Daha hızlı / Aynı / Daha yavaş)
7. Kanıt sayfasında ne gördüğünü anladın mı? (Evet / Kısmen / Hayır)
8. "Olası kopya" uyarısı gördüysen ne anladın? (uzun yanıt; görmediysen boş bırak)
9. Takıldığın ya da anlamadığın bir yer oldu mu? (uzun yanıt)
10. Bu arşivi derslerin için kullanır mıydın? (1 = hiç … 5 = kesinlikle)
11. Eklemek istediğin bir şey var mı? (uzun yanıt)

10. soru anketteki 5. soruyla aynı ölçekte. Böylece pilot öncesi ve sonrası karşılaştırılabilir.

## 9. Veri ve gizlilik

- Not metinleri etiket önerisi için Groq'a (ABD merkezli, yurt dışı) gider (K-005). Gönüllülere bu, rıza metninde ayrı bir
  kutuyla sorulur (bölüm 7). Ekip, pilot notlarında kişisel bilgi olmadığını yüklemeden önce hatırlatır.
- Pilotta uygulama Burak'ın bilgisayarında çalışır ve Cloudflare tüneliyle internete açılır; yüklenen dosyalar,
  takma adlar, aramalar ve bağlananların IP adresleri Cloudflare'in (ABD merkezli) sunucularından geçer. Bu,
  rıza metninin ilk kutusunda sorulur (bölüm 7) ve yükleme sayfasındaki bilgi kutusunda da yazar (#143).
- Arama yanıtı (K-011) pilotta kapalıdır. Açılırsa arayanın yazdığı sorgu ve not özetleri de Groq'a gider; bu
  durumda önce rıza metni güncellenir ve gönüllülerden yeniden onay alınır.
- Ham veri (kronometre kayıtları, form yanıtları, takma ad eşleşmeleri) repoya girmez. Ekibin kapalı
  klasöründe tutulur; bu klasöre yalnızca Aysu ve Emine erişir. Ham veri dönem sonunda (22 Aralık 2026)
  silinir.
- Repoya yalnızca `docs/pilot/results.md` girer: katılımcı sayısı, yüklenen not sayısı, 20 süre (gönüllü
  koduyla), medyan, form özetleri, isimsiz alıntılar.
- Pilot bitince isteyen gönüllünün notları kaldırılır (`upload-rules.md` bölüm 4).

## 10. İnceleme

| Kim | Neye bakar | Durum |
| --- | --- | --- |
| Arda | Tarihler, ön koşullar, "öneri" maddeleri, ölçüm protokolü | Onaylandı (28 Kas) |
| Emine | Ölçüm protokolü (O4 raporuna girecek), form soruları | Yorumları işlendi (28 Kas): 12 kişiye ulaşma, bulunma oranı, arama sırası ve ağ sütunları, konu listesi, 1 dakikalık ilk kullanım, Groq'un metni saklamaması, notların görünürlüğü, ham verinin erişimi ve silinmesi |
| Eylem | Dersler listesi (bölüm 4) | İletildi (29 Kas): `docs/pilot/courses.md` |
