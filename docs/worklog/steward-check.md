# Work log steward kontrolleri

Her cuma iki steward kontrol eder (uyeler/aleyna.md ve uyeler/eylem.md bölüm 7):
Aleyna → Eylem, Burak, Erdener · Eylem → Arda, Aysu, Aleyna, Emine.

Her kontrol bir satırdır: `main`'deki `proposal/proposal.json` zincirinin sağlam olup olmadığı, kontrol edilen
üyelerin o hafta Workbench'e kayıt girip girmediği ve `docs/worklog/<slug>.md` taslaklarında "hayır" kalan satırlar.
Eksiği olana aynı gün ekip grubundan haber verilir.

| Tarih | Steward | Zincir (`main`) | Kontrol edilen | Bu hafta girilen kayıt | Taslakta bekleyen ("hayır") | Haber verildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-27 | aleyna | Sağlam: 14 kayıt, hash'ler yeniden hesaplandı; son kayıt 2026-10-16 | Eylem | 0 | Taslak dosyası yok | evet (grup, 27 Kas) |
| 2026-11-27 | aleyna | ″ | Burak | 0 | 8 satır, 11 saat (20–26 Kas; `docs/brk-0-worklog-move`, #8) | evet (grup, 27 Kas) |
| 2026-11-27 | aleyna | ″ | Erdener | 0 | 2 satır, 3 saat (24 ve 26 Kas; `docs/readme`, #9) | evet (grup, 27 Kas) |
| 2026-11-27 | eylem | Sağlam: 17 kayıt (Workbench Integrity report, 14:18) | Arda | 0 | 8 satır (`docs/worklog/arda.md`, 28 Kas akşamı) | evet (grup, genel mesaj, 27 Kas) |
| 2026-11-27 | eylem | ″ | Aysu | 0 | Taslak dosyası yok | evet (grup, genel mesaj, 27 Kas) |
| 2026-11-27 | eylem | ″ | Aleyna | 3 (15, 16, 17) | 0 | — |
| 2026-11-27 | eylem | ″ | Emine | 0 | 6 satır (`docs/worklog/emine.md`, 28 Kas akşamı) | evet (grup, genel mesaj, 27 Kas) |
| 2026-12-04 | aleyna | Sağlam: 148 kayıt, hash'ler yeniden hesaplandı; son kayıt 2026-12-04 | Eylem | 4 (84, 85, 99, 112) | 0 | evet (grup, 4 Ara) |
| 2026-12-04 | aleyna | ″ | Burak | 26 (68–75, 89–95, 126–136) | 0 | evet (grup, 4 Ara) |
| 2026-12-04 | aleyna | ″ | Erdener | 22 (78–83, 86–88, 115–125, 145–146) | 8 satır, 3 saat (29 Kas – 3 Ara; `docs/worklog/erdener.md`); hepsi girilmiş (115–122, 125) | evet (grup, 4 Ara) |
| 2026-12-05 | eylem | Sağlam: 153 kayıt, hash'ler yeniden hesaplandı; son kayıt 2026-12-04 | Arda | 12 (47–55, 104–106) | 0 | — |
| 2026-12-05 | eylem | ″ | Aysu | 17 (56–62, 100–103, 107–110, 113–114) | 0 | — |
| 2026-12-05 | eylem | ″ | Aleyna | 9 (63–67, 111, 147–149) | 1 satır (1 Ara); kayıt 111 olarak girilmiş, taslak #126'da güncellendi | evet (grup, 5 Ara) |
| 2026-12-05 | eylem | ″ | Emine | 25 (39–46, 76–77, 96–98, 137–144, 150–153) | 5 satır (3 Ara, saatler "?"); 137–139, 141, 142 olarak girilmiş, taslak #141'de güncellendi | evet (grup, 5 Ara) |

Notlar (2026-11-27):

- Zincir, Workbench'in kendi formülüyle (`SHA-256(prev + U+001E + alanlar)`) yeniden hesaplandı; 14 kaydın hepsi tutuyor.
- Kontrol anında (27 Kasım sabahı) 23–27 Kasım haftasında `main`'e hiçbir üyenin kaydı girmemişti. Sonra Aleyna'nın kayıt 15'i #11 ile 11:31'de `main`'e girdi; zincir 15 kayıtla sağlam.
- Risk: bekleyen kayıtlar tek oturumda girilirse "aynı üyenin 10 dakika içinde 5 kaydı" ihlali oluşur; 10 dakikada en çok 4 kayıt.

Notlar (2026-11-27, eylem):

- Kontrol 27 Kasım 14:18'de Workbench'in Integrity report'uyla yapıldı: 17 kayıt, anomali yok. Satır 28 Kasım'da yazıldı.
- 28 Kasım akşamı `main`'deki zincir aynı formülle yeniden hesaplandı: 75 kayıt, hepsi tutuyor. Bu tarihe kadar dört üyenin de
  kaydı girildi: Arda 47–55, Aysu 36–38 ve 56–62, Aleyna 63–67, Emine 39–46.
- "Taslakta bekleyen" sütunu 28 Kasım akşamki `main`'den sayıldı; kayıtları girilmiş satırların "evet" yapılmamış olması da
  olabilir. Arda ve Emine taslaklarını güncelleyebilir.

Notlar (2026-12-04, aleyna):

- Zincir, Workbench'in formülüyle yeniden hesaplandı; 148 kaydın hepsi tutuyor. "Bu hafta" 28 Kasım – 4 Aralık arasında
  girilen kayıtlardır (kaydın giriş zamanına göre).
- Eylem: 9 Work kaydı, 10,5 saat; saat payı %6,5, planlanan %14'ün yarısı olan %7'nin altında. Kayıt sayısı, kanıt oranı
  (9 kayıttan 7'si) ve süreç sayısı (4) yeterli.
- Burak: 28–35 numaralı 8 kayıt 27 Kasım'da 21:21–21:26 arasında, 6 dakikada girilmiş ("aynı üyenin 10 dakika içinde
  5 kaydı"). 28 Kasım'dan sonraki girişler en çok dörderli ve aralıklı.
- Erdener: taslaktaki 8 "hayır" satırı girilmiş: 115–122 ve 125 numaralı kayıtlar (kanıt PR'ları örtüşüyor; açıklamalar
  "On 29 Nov ..." gibi tarihle başlıyor, bir satır 116 ve 117 olarak iki kayda bölünmüş). Eksik kayıt yok; taslak #117'de
  güncelleniyor. İlk kontrolde açıklamalar birebir eşleşmediği için "bulunamadı" yazılmıştı; Emine'nin incelemesiyle
  düzeltildi (#131).

Notlar (2026-12-05, eylem):

- Cuma kontrolü bir gün gecikti; 5 Aralık cumartesi 11:50'de, o anki `main` üzerinde yapıldı.
- Zincir, Workbench'in formülüyle (`SHA-256(prev + U+001E + alanlar)`) yeniden hesaplandı; 153 kaydın hepsi tutuyor.
  "Bu hafta", Aleyna'nın kontrolündeki gibi 28 Kasım – 4 Aralık arasında girilen kayıtlardır (kaydın giriş zamanına göre).
- Dört üyenin de bu hafta kaydı var. Aleyna ve Emine'nin taslaklarındaki "hayır" satırlarının hepsi Workbench'e girilmişti;
  yalnızca taslaklar güncellenmemişti. İkisine de 5 Aralık'ta gruptan haber verildi, aynı gün düzeltildi (#126, #141).
