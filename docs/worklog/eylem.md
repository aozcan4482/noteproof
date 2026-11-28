# Work log taslakları ve devir notu — Eylem (`eylem`)

Bu dosyayı yalnızca Eylem düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilecek work log kayıtlarının
taslağıdır.

## Durum (2026-11-28)

Biten (main'de): EYL-R1, EYL-R2 (#19) · EYL-2, EYL-3 (#16) · EYL-4 (#22) · EYL-5 (#23) · EYL-6 (#16 açıklaması)
PR'da: EYL-1, EYL-2, EYL-3, EYL-4, EYL-5 `(done)` (branch: feature/S5-close-ontology-tasks; K-001 kararından sonra merge edilir)
Sürüyor: —
Beklediklerim: K-001 "Verildi" (Arda kabul eder, Erdener 07_KARARLAR.md'yi günceller) · EYL-7 için ARD-4 (#49) ve ERD-5 · EYL-8 için Aysu'nun pilot ders listesi
Sıradaki adım: #49 merge edilince EYL-7: kayıt servisinin gerçek not grafiğini shape'lerden geçiren testleri incelemek
Açık sorular: —

## Work log taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-26 | P07 | S5 | 2.5 | Wrote the SKOS course vocabulary and the Vocabulary reader with 24 tests | https://github.com/aozcan4482/noteproof/pull/16 | evet (kayıt 18, #26) |
| 2026-11-27 | P05 | S4 | 1 | Wrote the note ontology (noteproof.ttl) and the JSON-LD context with 11 tests | https://github.com/aozcan4482/noteproof/pull/22 | evet (kayıt 19, #26) |
| 2026-11-27 | P06 | S5 | 0.5 | Extracted the 14 chapters of Mastering Bitcoin 3rd ed. into topic IDs and drafted the Transactions hierarchy | https://github.com/aozcan4482/noteproof/pull/19 | evet (kayıt 20, #28) |
| 2026-11-27 | P06 | S3 | 0.25 | Correction of entry 5: entry 5 was not done at the time; delivered in entry 20 | https://github.com/aozcan4482/noteproof/pull/19 | evet (kayıt 21, #28) |
| 2026-11-27 | P05 | S4 | 0.25 | Correction of entry 6: entry 6 was not done at the time; delivered in entry 20 | https://github.com/aozcan4482/noteproof/pull/19 | evet (kayıt 22, #28) |
| 2026-11-27 | P07 | S4 | 0.5 | Wrote the SHACL note shapes and validate_note with 18 tests, and mapped the API note fields in the JSON-LD context after review | https://github.com/aozcan4482/noteproof/pull/23 | hayır |
| 2026-11-28 | P07 | S5 | 1 | Closed the ontology tasks: core.ns import, removed fallbacks and skips, marked the files stable | PR_LINKI_F | hayır |
