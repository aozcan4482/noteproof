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
