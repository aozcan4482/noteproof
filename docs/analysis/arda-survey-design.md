# Anket tasarımı: öğrenci anketinin soruları ve paylaşımı (ARD-R2)

Görev: ARD-R2 · Sahip: arda · Kural seti sürüm 3.5
Eski kayıt: work log #3 (16 Ekim 2026, "Designed the five-question student survey and shared it in the 3rd- and
4th-year WhatsApp groups")

## 0. Bu belgenin kaynağı

Anket 16 Ekim 2026'da tasarlandı ve paylaşıldı, ama tasarımı repoya hiç konmadı; work log #3'ün kanıt alanı
boştur. Bu belge, soruların ve seçeneklerin tam metnini **9 Aralık 2026'da Google Forms'taki formdan olduğu gibi**
aktarır. Sayılar ve sonuçlar bu belgede değil, Aysu'nun özetindedir: `docs/pilot/survey-summary.md`.

Formun bağlantısı bu belgeye bilerek konmadı: form hâlâ yanıt kabul ediyor ve repo herkese açık (bölüm 4).

## 1. Form

| | |
| --- | --- |
| Başlık | SEN 0401 Special Topics in SWE Project Survey |
| Araç | Google Forms |
| Açıklama metni | Yok (formun başında soru dışında metin yok) |
| Kişisel veri | Sorulmuyor: isim, öğrenci numarası ya da e-posta alanı yok |
| Soru sayısı | 5 |

## 2. Sorular ve seçenekler

Metinler formdaki gibidir. Soru türleri formun görünümünden okunmuştur. Hangi soruların zorunlu olduğu
formun açık sayfasında görünmüyor.

**Soru 1.** Kendi ders notlarını başkalarıyla paylaşıyor musun?
Tür: tek seçim.

- Evet, düzenli olarak
- Evet, ara sıra
- Hayır

**Soru 2.** Paylaşıyorsan nerede paylaşıyorsun?
Tür: çok seçimli (birden çok seçenek işaretlenebilir).

- WhatsApp grupları
- Google Drive / OneDrive
- Telegram
- Instagram
- Notun fotoğrafını çekip gönderiyorum
- Paylaşmıyorum
- Diğer: (serbest metin)

**Soru 3.** Senin yazdığın bir not adın verilmeden, başkasının adıyla ya da izinsiz paylaşıldı veya satıldı mı?
Tür: tek seçim.

- Evet
- Hayır
- Emin değilim

**Soru 4.** Sınavdan önce bir konunun notunu bulmak ortalama kaç dakikanı alıyor?
Tür: tek seçim.

- 5 dakikadan az
- 5–10 dakika
- 10–20 dakika
- 20–30 dakika
- 30–60 dakika
- 1 saatten fazla

**Soru 5.** Notların derse ve konuya göre arandığı, kimin notu olduğunun kanıtlandığı bir arşivi kullanır mıydın?
Tür: doğrusal ölçek, 1–5. Uç etiketler: 1 = "Kesinlikle kullanmazdım", 5 = "Kesinlikle kullanırdım".

## 3. Sorular neyi ölçmek için seçildi

| Soru | Proposal'da neye dayanak oldu |
| --- | --- |
| 1, 2 | Problem: notlar paylaşılıyor ama WhatsApp gruplarına ve fotoğraflara dağılıyor |
| 3 | Problem: notun kime ait olduğu ve kimin önce yazdığı kanıtlanamıyor (G1, kanıt sayfası) |
| 4 | O4'ün başlangıç değeri (baseline): medyan yanıt "10–20 dakika", aralığın ortası 15 dakika |
| 5 | Arşive ilgi: proposal'daki "kullanırdı" sayısı 4 ya da 5 verenlerdir (`survey-summary.md` bölüm 5) |

## 4. Paylaşım ve yanıtlar

| | |
| --- | --- |
| Hedef grup | İstanbul Kültür Üniversitesi Yazılım Mühendisliği 3. ve 4. sınıf öğrencileri |
| Nerede | 3. ve 4. sınıfın WhatsApp grupları |
| Ne zaman | 16 Ekim 2026 |
| Yanıtlar | 24, hepsi 16 Ekim tarihli. Proposal'daki sayılar ilk 20 yanıta dayanıyor (`survey-summary.md` bölüm 2) |
| Ham yanıtlar | Repoda yok (kişisel veri kuralı). Dışa aktarım (.csv) 27 Kasım'da alındı ve Aysu tarafından sayıldı (`survey-summary.md` bölüm 1) |
| Formun durumu (9 Aralık) | Hâlâ yanıt kabul ediyor. Sonuçlar 16 Ekim'deki yanıtlara dayandığı için form yanıta kapatılmalı (Google Forms → Yanıtlar → "Yanıt kabul ediliyor" kapatılır) |

## 5. Tasarımdaki sınırlar

- Soru 4 öğrencinin kendi tahminidir, ölçüm değildir. Pilottaki O4 değeri ise kronometreyle ölçüldü; iki
  sayının yöntemi farklıdır (`survey-summary.md` bölüm 6).
- Soru 1 ile soru 2 birbirini denetlemiyor: bir yanıtta soru 1'e "Evet, ara sıra", soru 2'ye "Paylaşmıyorum"
  denmiş (`survey-summary.md` bölüm 5). Soru 2'nin yalnızca soru 1'e "Evet" diyenlere gösterilmesi bunu önlerdi.
- Anket tek bir bölümün iki sınıfına yapıldı; sonuçlar başka bölümlere genellenemez.
