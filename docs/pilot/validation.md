# Kabul ve doğrulama (AYS-7)

Görev: AYS-7 · Sahip: aysu · İnceleyen: emine, arda · Kural seti sürüm 3.5

**Durum: sürüyor.** Kabul senaryoları `v0.9.0` ya da sonrası üzerinde çalıştırılır; teslim 9 Aralık 2026, 12:00 (K-012).
Boş hücreler (—) henüz çalıştırılmamış senaryolar ya da ölçülmemiş değerlerdir.

"Teslim edildi" kararı kabul senaryosunun sonucuna dayanır (P11, validation lideri Aysu). Kabul kriterleri
proposal'dan aynen alınmıştır ve değiştirilmez; kriter gerçeğe uymuyorsa bu bir not olarak Arda'ya iletilir.

## 1. Story'lerin teslim durumu

| Story | Kısaca | Senaryo | Tarih | Sürüm | Geçti / kaldı | Karar | Kanıt |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | Notu yükle, kaydın kanıtını al | `docs/acceptance/S1.md` | 6 Ara (A) | `main` 6 Ara (pilot sunucusu) | A (yükleme) geçti; B (kanıt) 7 Ara | — | `kabul_s1`, hash `b00b052a…4783` |
| S2 | Günün notları tek Bitcoin işleminde | `docs/acceptance/S2.md` | — | — | — | — | — |
| S3 | AI ders ve konu önerir, yazar onaylar | `docs/acceptance/S3.md` | 6 Ara | `main` 6 Ara (pilot sunucusu) | Geçti (11 adımın hepsi) | Teslim edildi | `kabul_s3`, hash `541f3043…43de` |
| S4 | Sözlükte olmayan konu reddedilir | `docs/acceptance/S4.md` | 6 Ara | `main` 6 Ara (pilot sunucusu) | B (arayüz) geçti; A (sunucunun reddi) bekleniyor | — | `kabul_s4`; A için Arda |
| S5 | Konu araması alt konuları da bulur | `docs/acceptance/S5.md` | 6 Ara | `main` 6 Ara (pilot sunucusu) | Geçti | Teslim edildi | Telefonda "İşlemler" araması (`kabul_s3`, `kabul_s5b`; `kabul_s5c` yok), ekran görüntüsü Emine'ye iletildi |
| S6 | Olası kopya uyarısı | `docs/acceptance/S6.md` | — | — | Önceki not yüklendi (`kabul_s6a`, 6 Ara); kopya 7 Ara | — | — |
| S7 | Kanıt sayfası arşivin sunucusu olmadan doğrular | `docs/acceptance/S7.md` | — | — | — | — | — |

Karar: **teslim edildi** ya da **teslim edilmedi**. Kaldıysa nedeni ve ilgili issue aşağıda yazılır.

## 2. Hedefler (objectives)

Değerler Arda'nın final teslim tablosuyla (`docs/analysis/arda-final-delivery.md`, bölüm 2) aynı kaynaktan
alınır. "Son değer" sütunu 8 Aralık'taki ölçümlerle doldurulur.

| | Hedef | Ölçüm | Şimdiki değer (6 Ara) | Son değer | Kaynak |
| --- | --- | --- | --- | --- | --- |
| O1 | %100 | Pilot notlarından 24 saat içinde onaylı signet işlemine karşı doğrulananların oranı | — (pilot notlarının kanıtı bekleniyor) | — | `python -m anchor.report` (Burak, 8 Ara) |
| O2 | %100 | Onaylı etiketleri shape'lerden geçen pilot notlarının oranı | Testlerde %100 | — | `python -m register.report` (Arda, 8 Ara) |
| O3 | ≥ %80 | Değerlendirme notlarında yazarın düzeltmeden onayladığı önerilen konuların oranı | 27 notta %89,3 ve %92,6 (iki adımlı istem, #126); önceki istemle %79,3 | — (60 notla) | `docs/analysis/aleyna-prompt-v2.md` (Aleyna, 8 Ara) |
| O4 | ≤ 2 dk (başlangıç 15 dk) | Pilotta 20 aramanın medyan süresi | — | — | `docs/pilot/results.md` (Aysu) |
| O5 | ≥ %90 | 20 planted copy'den kopya uyarısının yakaladığı oran | **20/20 = %100**, 0 yanlış alarm | — (60 notla tekrar) | `docs/reports/copywarn.md` (Emine) |
| O6 | 0 | 32 byte'lık kök dışında veri taşıyan OP_RETURN + onaysız kayıtlı etiket | Testlerde 0 + 0 | — | `anchor.report` (Burak) ve `register.report` (Arda), 8 Ara |

## 3. Pilotla doğrulama

Gerçek kullanıcılarla sonuçlar: `docs/pilot/results.md`. Katılım, O4 ve geri bildirim formunun özeti
buraya kısaca aktarılır.

—

## 4. Teslim edilmeyenler ve açık konular

| Konu | Neden | Issue / sahip |
| --- | --- | --- |
| | | |

## 5. Kriterle ilgili notlar (Arda'ya)

Kabul kriterinin uygulamaya ya da gerçeğe uymadığı yerler:

- **S6:** Senaryo, önceki notun yeni nottan en az bir hafta önce kaydedilmiş olmasını istiyor. Pilot
  takvimi 9 Aralık'a çekildiği için önceki not bir gün önce kaydedildi. Kopya uyarısının işleyişi notun
  yaşına bağlı değil; yalnızca önceki notun kanıtlanmış olması gerekiyor.
- **S2:** Senaryo aynı gün kaydedilen 40 notla denenmesini istiyor. Pilotta o günün gerçek notlarıyla
  bakıldı; sayı aşağıda yazılır. Birden çok notun tek işleme yazılması ayrıca gerçek bir regtest düğümüyle
  uçtan uca test ediliyor (#156, üç not).
- **Test notları:** Kabul senaryoları için değerlendirme setinden ekibin kendi notları kullanıldı
  (`kabul_` takma adlarıyla); pilot sayılarına katılmadı.

## 6. Lessons learned

(İngilizce, en az 80 kelime; proposal'a girer. Taslak: pilot bitince güncellenir.)

Testing with real students early paid off: the dry run on 29 November with three students produced ten
findings, and eight of them were fixed in the interface before the pilot started. Data protection needed more
attention than we planned. The consent text changed three times: on 28 November for the Groq language
model, and on 5 December for the Cloudflare tunnel and then for the IP address that Cloudflare sees. The
tunnel change came after the volunteers had signed up, so all twelve had to be asked for consent again.
Running the pilot server on one laptop behind a temporary tunnel was fragile: the address changed when the
laptop restarted, so the link had to be sent to every volunteer again and the upload window was extended by
half a day. Finally, a hash-chained work log only protects history if every pull request is checked for
changed earlier entries, not just for a valid chain.
