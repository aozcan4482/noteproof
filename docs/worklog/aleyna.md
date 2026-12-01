# Work log taslakları ve devir notu — Aleyna (`aleyna`)

Bu dosyayı yalnızca Aleyna düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilecek work log kayıtlarının
taslağıdır.

## Durum (2026-12-01)

Biten (main'de): ALY-R1 — #12 · ALY-R2 — #27 · ALY-1 — K-005 (#31) · ALY-2 — #45 · ALY-3 — #17 · ALY-4 — #46 (EYL-3 #61 ile `(done)`, K-001 "Verildi") · ALY-5 — #47 (CI adımı Burak, #50 ve #60) · Steward kontrolü 27 Kas — #15
PR'da: ALY-6 — istem v1, en çok iki konu, `temperature` 0; ölçüde Emine'nin iki kuralı (üst konu doğru, konusuz not bir yanlış); branch `feature/S3-prompt-v1`
Beklediklerim: EMN-2 — #56'da 27 not (onayladım), 60 bekleniyor
Sıradaki adım: ALY-6'yı 60 notta tekrar ölçmek · ALY-7 (önbellek, uzun notu kısaltma, önizleme ≤ 10 sn) · Cuma 4 Ara steward kontrolü
Açık sorular: Birden çok konuyu ayrıntılı anlatan notlarda manifest'e ikinci konu (Emine; 022'de başladı) · `suggest` boş metinde `ValueError` (`NP-TODO(arda)`) · Özetin "iki cümle" olması kodla denetlenmiyor (Emine'nin #10 notu)
Cevaplanan: Eski kayıt #7 ve #8 → Correction'larda "was not done" (27 Kas) · `log/` branch'leri açık branch sınırına dahil değil (27 Kas) · O3 ölçüsü: üst konu doğru, konusuz not bir yanlış (Emine, #47 ve grup)

## Work log taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-26 | P07 | S3 | 8 | Set up Python 3.12 and Tesseract with Turkish data, then wrote the tag suggestion module, the LLM client interface, FakeLLM and the S3 acceptance tests | https://github.com/aozcan4482/noteproof/pull/10 | evet (kayıt 15, #11) |
| 2026-11-27 | P07 | S3 | 2 | Wrote the text extraction module for PDF, scanned PDF, phone photos and text files with twenty-two synthetic tests | https://github.com/aozcan4482/noteproof/pull/17 | evet (kayıt 16, #21) |
| 2026-11-27 | P09 | S5 | 2 | Reviewed the SKOS vocabulary pull request, ran the tagger tests against it and checked the work log chain | https://github.com/aozcan4482/noteproof/pull/16 | evet (kayıt 17, #21) |
| 2026-11-26 | P06 | S3 | 4 | Wrote three handwritten note pages and compared pypdf and Tesseract on three photos and three PDFs for the text extraction decision | https://github.com/aozcan4482/noteproof/pull/12 | evet (kayıt 63, Correction 64; #54) |
| 2026-11-27 | P05 | S3 | 6 | Tested the vocabulary-limited tagging prompt on three notes with two Groq models and wrote the comparison for the K-005 model decision | https://github.com/aozcan4482/noteproof/pull/27 | evet (kayıt 65, Correction 66; #54) |
| 2026-11-28 | P07 | S3 | 2 | Wrote the Groq client with retries on rate limits, moved the tagger tests to the real vocabulary and wrote the O3 tagger measurement with offline tests | https://github.com/aozcan4482/noteproof/pull/45 | evet (kayıt 67, #54) |
| 2026-12-01 | P07 | S3 | 1 | Changed the tagging prompt to pick the main topic with at most two topics, added the two O3 measure rules and measured the 27 evaluation notes | https://github.com/aozcan4482/noteproof/pull/99 | hayır (bugün) |

ALY-R1 ve ALY-R2'nin Work + Correction çiftleri 28 Kasım'da 63–66 olarak girildi (#54).
