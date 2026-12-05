# Kabul ve doğrulama (AYS-7)

Görev: AYS-7 · Sahip: aysu · İnceleyen: emine, arda · Kural seti sürüm 3.4

**Durum: sürüyor.** Kabul senaryoları `v0.9.0` ya da sonrası üzerinde çalıştırılır; teslim 10 Aralık 2026.
Boş hücreler (—) henüz çalıştırılmamış senaryolar ya da ölçülmemiş değerlerdir.

"Teslim edildi" kararı kabul senaryosunun sonucuna dayanır (P11, validation lideri Aysu). Kabul kriterleri
proposal'dan aynen alınmıştır ve değiştirilmez; kriter gerçeğe uymuyorsa bu bir not olarak Arda'ya iletilir.

## 1. Story'lerin teslim durumu

| Story | Kısaca | Senaryo | Tarih | Sürüm | Geçti / kaldı | Karar | Kanıt |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1 | Notu yükle, kaydın kanıtını al | `docs/acceptance/S1.md` | — | — | — | — | — |
| S2 | Günün notları tek Bitcoin işleminde | `docs/acceptance/S2.md` | — | — | — | — | — |
| S3 | AI ders ve konu önerir, yazar onaylar | `docs/acceptance/S3.md` | — | — | — | — | — |
| S4 | Sözlükte olmayan konu reddedilir | `docs/acceptance/S4.md` | — | — | — | — | — |
| S5 | Konu araması alt konuları da bulur | `docs/acceptance/S5.md` | — | — | — | — | — |
| S6 | Olası kopya uyarısı | `docs/acceptance/S6.md` | — | — | — | — | — |
| S7 | Kanıt sayfası arşivin sunucusu olmadan doğrular | `docs/acceptance/S7.md` | — | — | — | — | — |

Karar: **teslim edildi** ya da **teslim edilmedi**. Kaldıysa nedeni ve ilgili issue aşağıda yazılır.

## 2. Hedefler (objectives)

| | Hedef | Ölçüm | Sonuç | Kaynak |
| --- | --- | --- | --- | --- |
| O1 | %100 | Pilot notlarından 24 saat içinde onaylı signet işlemine karşı doğrulananların oranı | — | `python -m anchor.report` (Burak) |
| O2 | %100 | Onaylı etiketleri shape'lerden geçen pilot notlarının oranı | — | Eylem |
| O3 | ≥ %80 | 60 değerlendirme notunda düzeltmeden onaylanan AI konu önerileri | — | Aleyna |
| O4 | ≤ 2 dk (başlangıç 15 dk) | Pilotta 20 aramanın medyan süresi | — | `docs/pilot/results.md` |
| O5 | ≥ %90 | 20 planted copy'den kopya uyarısının yakaladığı oran | — | `docs/reports/copywarn.md` (Emine) |
| O6 | 0 | 32 byte'lık kök dışında veri taşıyan OP_RETURN + onaysız kayıtlı etiket | — | `python -m anchor.report` (Burak) |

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

-

## 6. Lessons learned

(İngilizce, en az 80 kelime; proposal'a girer.)

—
