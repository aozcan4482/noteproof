# Kabul ve doğrulama (AYS-7)

Görev: AYS-7 · Sahip: aysu · İnceleyen: emine, arda · Kural seti sürüm 3.5

**Durum: tamamlandı (9 Aralık).** Kabul senaryoları `v0.9.0` ya da sonrası üzerinde çalıştırıldı. Yedi story'nin
hepsi teslim edildi; O1 dışındaki hedefler tuttu (bölüm 4). S4-A sonucu 9 Aralık 11:05'te geldi, bu belgeye
12:00'deki teslimden sonra eklendi.

"Teslim edildi" kararı kabul senaryosunun sonucuna dayanır (P11, validation lideri Aysu). Kabul kriterleri
proposal'dan aynen alınmıştır ve değiştirilmez; kriter gerçeğe uymuyorsa bu bir not olarak Arda'ya iletilir.

## 1. Story'lerin teslim durumu

| Story | Kısaca | Senaryo | Tarih | Sürüm | Geçti / kaldı | Karar | Kanıt |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | Notu yükle, kaydın kanıtını al | `docs/acceptance/S1.md` | 6 Ara (A), 7 Ara (B) | `main` 6 Ara (pilot sunucusu) | Geçti (A yükleme, B kanıt) | Teslim edildi | `kabul_s1`, hash `b00b052a…4783`; txid `65b96779…f2e1`, blok 334056, blok zamanı 6 Ara 23:13 (kayıttan 4,4 saat sonra), [Burak, #137 yorumu](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7486111407). B için ekran görüntüsü yok |
| S2 | Günün notları tek Bitcoin işleminde | `docs/acceptance/S2.md` | 6–7 Ara | `main` 6 Ara (pilot sunucusu) | Geçti: 6 Ara'nın 26 notu tek işlemde, tek OP_RETURN çıktısında ortak kök; 26 notun 26'sının kendi Merkle yolu doğrulandı | Teslim edildi | txid `65b96779…f2e1`, blok 334056, kök `ce1ed79c…1853`, `anchor.report` (26/26), [Burak, #137 yorumu](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7486111407) |
| S3 | AI ders ve konu önerir, yazar onaylar | `docs/acceptance/S3.md` | 6 Ara | `main` 6 Ara (pilot sunucusu) | Geçti (11 adımın hepsi) | Teslim edildi | `kabul_s3`, hash `541f3043…43de` |
| S4 | Sözlükte olmayan konu reddedilir | `docs/acceptance/S4.md` | 7 Ara (B), 9 Ara (A) | B: `main` (pilot sunucusu); A: `main` `d312983`, yerel sunucu (pilottakiyle aynı kod) | Geçti. B (arayüz): konu yalnızca sözlük listesinden seçilebiliyor, serbest metin kutusu yok; geçerli konuyla ("İşlem girdileri") kaydedildi ve 7 Ara damgasıyla kanıtlandı. A (sunucu): sözlükte olmayan `Topic_QuantumComputing` ile doğrudan istek `422 shape_violation` (`np:topic`) döndü, not kaydedilmedi; aynı not geçerli konuyla `201`. 6 Ara'daki ilk B denemesi sunucuda kayıt bırakmamıştı | Teslim edildi | B: `kabul_s4`, hash `1fde5e71…dbf5`, kayıt 7 Ara 22:05; ekran görüntüleri Emine'de; [Burak, #137 üçüncü yorum](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7494779457). A: [Arda, #137](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7544588869) |
| S5 | Konu araması alt konuları da bulur | `docs/acceptance/S5.md` | 7 Ara | `main` (pilot sunucusu) | Geçti: SEN 401'de "İşlemler" aramasında Not A ("İşlem ücretleri", `kabul_s3`) ve Not B ("Ücret oranı", `kabul_s5b2`) yazar ve tarihle listelendi, Not C ("Madencilik ve uzlaşı", `kabul_s5c`) çıkmadı; "Ücret oranı" aramasında yalnızca Not B. Sunucunun arama yanıtıyla da doğrulandı. 6 Ara'daki ilk deneme geçersiz (`kabul_s5b` hesabında not yok; takma ad tekrar kullanılamadığı için Not B `kabul_s5b2` ile yüklendi) | Teslim edildi | Not A `541f3043…43de`, Not B `970647e6…9841` (kayıt 7 Ara 22:06), Not C `3c49ede2…c2f4`; arama ekran görüntüleri Aysu'da, Emine'ye iletildi; [Burak, #137 üçüncü yorum](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7494779457) |
| S6 | Olası kopya uyarısı | `docs/acceptance/S6.md` | 7 Ara | `main` (pilot sunucusu) | Geçti: önceki not `kabul_s6a2` 7 Ara damgasıyla kanıtlandıktan sonra (blok 334199, 23:01) başka bir hesaptan (`kabul_s6b`) neredeyse aynı not yüklendi; not "Olası kopya" olarak işaretlendi ve önceki notun kanıtına bağlandı (benzerlik 0,976) | Teslim edildi | Önceki not `523707e0…c074`, yeni not `24719586…ac00` (kayıt 7 Ara 23:06), `possibleCopyOf` önceki notun hash'i; [Burak, #137 üçüncü yorum](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7494779457). İlk `kabul_s6a` notu (`90350193…d29c`) S6'da kullanılmadı |
| S7 | Kanıt sayfası arşivin sunucusu olmadan doğrular | `docs/acceptance/S7.md` | 7 Ara | `main` 7 Ara; kanıt sayfası yerelden (`python -m http.server`, `localhost:5500`), arşivin sunucusuna bağlanmadan | Geçti: B (`kabul_s1` notu ve kaydedilmiş kanıt dosyasıyla **Kanıtlandı**, hash, Merkle yolu ve blok zamanı gösterildi); C (tek karakteri değişen kopya: **Değiştirilmiş**) | Teslim edildi | Ekran görüntüsü yok; yürütenin (Aysu) beyanı, 7 Ara. Kullanılan kanıt S1'deki işleme bağlı |

Karar: **teslim edildi** ya da **teslim edilmedi**. Kaldıysa nedeni ve ilgili issue aşağıda yazılır.

## 2. Hedefler (objectives)

Değerler Arda'nın final teslim tablosuyla (`docs/analysis/arda-final-delivery.md`, bölüm 2) aynı kaynaktan
alınır. "Son değer" sütunu 8 Aralık'taki ölçümlerle doldurulur.

| | Hedef | Ölçüm | Şimdiki değer (8 Ara) | Son değer | Kaynak |
| --- | --- | --- | --- | --- | --- |
| O1 | %100 | Pilot notlarından 24 saat içinde onaylı signet işlemine karşı doğrulananların oranı | %100 (31/31), 7 Ara | **%96,9 (31/32), hedef tutmadı.** Geciken not `kabul_s6b` (kabul testi notu): 7 Ara 23:06'da, 23:00 işinden 6 dakika sonra kaydedildi ve ertesi gecenin damgasıyla 24,15 saatte kanıtlandı. Diğer 31 notun en uzunu 5,03 saat. Yalnızca pilot notları: 24/24 = %100. 32 notun proof'u internetsiz de doğrulandı | `python -m anchor.report --since 2026-12-05`, 8 Ara 23:31; [Burak, #137](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7530380254) |
| O2 | %100 | Onaylı etiketleri shape'lerden geçen pilot notlarının oranı | Testlerde %100 | **%100**: pilot notları 24/24, bütün notlar 32/32; uymayan not yok | `python -m register.report --since 2026-12-05`, 8 Ara; [Burak, #137](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7530482144) |
| O3 | ≥ %80 | Değerlendirme notlarında yazarın düzeltmeden onayladığı önerilen konuların oranı | 54 notta 53/61 = %86,9 (7 Ara) | **60 notta 59/67 = %88,1**, iki ölçümün toplamı: 54 not 7 Ara (53/61) ve son 6 not 8 Ara (6/6); tek seferde yapılmış bir 60 notluk ölçüm değil. Yalnızca tam eşleşme 54/67 = %80,6; ders 60/60 | `docs/analysis/aleyna-prompt-v2.md` bölüm 8 ve 9 (Aleyna, #173) |
| O4 | ≤ 2 dk (başlangıç 15 dk) | Pilotta 20 aramanın medyan süresi | **47,5 sn (0,8 dk)**, 24 arama, 6 Ara | **47,5 sn (0,8 dk)**; gönüllülerin aramaları, kronometreyle (Aysu, görüntülü) | `docs/pilot/results.md` (Aysu) |
| O5 | ≥ %90 | 20 planted copy'den kopya uyarısının yakaladığı oran | 20/20 = %100 (önceki ölçüm, #114) | **20/20 = %100**, 60 notta 0 yanlış alarm, eşik 0,60 | `docs/reports/copywarn.md` (Emine, #178) |
| O6 | 0 | 32 byte'lık kök dışında veri taşıyan OP_RETURN + onaysız kayıtlı etiket | Zincir 0 (2 işlem) | **0**: zincir 0 (3 işlem, 3 OP_RETURN çıktısı) + etiket 0 | `anchor.report` ([Burak, #137](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7530380254)) ve `register.report` ([Burak, #137](https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7530482144)) |

## 3. Pilotla doğrulama

Gerçek kullanıcılarla sonuçlar: `docs/pilot/results.md`. Kısaca:

- Notları 12 gönüllü (3. ve 4. sınıf) verdi, her gönüllüden 2 not; sisteme 6 Aralık'ta ekip (Aysu, Burak)
  `gönüllü-01`…`gönüllü-12` takma adlarıyla yükledi. Gönüllüler yükleme ekranını oturumda kaydetmeden denedi.
  24 notun hepsi 6 Aralık 23:00 damgasıyla tek signet işleminde kanıtlandı.
- O4: aramaları gönüllüler 6 Aralık akşamı kendi telefonlarında yaptı; süreleri Aysu görüntülü görüşmede
  kronometreyle ölçtü. 24 aramanın medyanı 47,5 saniye (hedef ≤ 2 dakika); 24 aramanın 24'ünde doğru not bulundu.
- G3: 7 Aralık'ta 12 gönüllünün hepsi kendi notunun kanıtını yardımsız kontrol etti ve **Kanıtlandı** sonucunu
  gördü (gönüllülerin bildirdiği sonuç).
- Geri bildirim formu (12 yanıt): 6 gönüllü notu alışılan yoldan daha hızlı bulduğunu söyledi; arşivi kullanma
  isteği 5 üzerinden 4,0. En zayıf nokta AI'ın ders ve konu önerileri (11 yanıttan 7'sinde en az bir düzeltme).
- Pilotta çıkan 7 bulgu issue olarak açıldı: #160–#166.

## 4. Teslim edilmeyenler ve açık konular

| Konu | Neden | Issue / sahip |
| --- | --- | --- |
| S4-B, S5 ve S6 yeniden çalıştırıldı | 6 Aralık'taki kabul denemelerinin bir kısmı sunucuda kayıt bırakmadı (Burak'ın #137'deki ikinci yorumu). Üçü 7 Aralık'ta yeniden çalıştırıldı ve kayıtlar sunucuyla hash'leriyle eşleştirildi (üçüncü yorum) | aysu (kapandı) |
| O1 hedef tutmadı (%96,9) | Günlük damga işi günde bir kez 23:00'te çalışıyor; hemen sonra kaydedilen not bir sonraki geceyi bekliyor ve blok süresiyle 24 saati aşabiliyor. `v1.0.0` sürüm notuna bilinen eksik olarak yazılacak | burak |

## 5. Kriterle ilgili notlar (Arda'ya)

Kabul kriterinin uygulamaya ya da gerçeğe uymadığı yerler:

- **S6:** Senaryo, önceki notun yeni nottan en az bir hafta önce kaydedilmiş olmasını istiyor. Pilot
  takvimi 9 Aralık'a çekildiği için önceki not aynı akşam kaydedildi ve 23:00 damgasıyla kanıtlandı; yeni not
  damgadan hemen sonra yüklendi. Kopya uyarısının işleyişi notun yaşına bağlı değil; yalnızca önceki notun
  kanıtlanmış olması gerekiyor.
- **S2:** Senaryo aynı gün kaydedilen 40 notla denenmesini istiyor. Pilotta o günün gerçek notlarıyla
  bakıldı: 6 Aralık'ta 26 not (24 pilot notu ve 2 kabul notu) tek işleme girdi. Birden çok notun tek işleme yazılması ayrıca gerçek bir regtest düğümüyle
  uçtan uca test ediliyor (#156, üç not).
- **Test notları:** Kabul senaryoları için değerlendirme setinden ekibin kendi notları kullanıldı
  (`kabul_` takma adlarıyla); pilot sayılarına katılmadı.

## 6. Lessons learned

(İngilizce, en az 80 kelime; proposal'a girer.)

Testing with real students early paid off: the dry run on 29 November with three students produced ten
findings, and eight of them were fixed in the interface before the pilot started. Data protection needed more
attention than we planned. The consent text changed three times: on 28 November for the Groq language
model, and on 5 December for the Cloudflare tunnel and then for the IP address that Cloudflare sees. The
tunnel change came after the volunteers had signed up, so all twelve had to be asked for consent again.
Running the pilot server on one laptop behind a temporary tunnel was fragile: the address changed when the
laptop restarted, so the link had to be sent to every volunteer again and the upload window was extended by
half a day. The volunteers handed their notes to the team, who uploaded them under
pseudonyms; the volunteers only tried the upload screen without saving, so the pilot did not measure students
uploading on their own. During acceptance testing, some scenarios that were recorded as passed left no record on the
server; we learned to check each step against
the server's records and keep a screenshot. Finally, a hash-chained work log only protects history if every pull request is checked for
changed earlier entries, not just for a valid chain.
