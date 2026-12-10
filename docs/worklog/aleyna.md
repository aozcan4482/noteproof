# Work log taslakları ve devir notu — Aleyna (`aleyna`)

Bu dosyayı yalnızca Aleyna düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilecek work log kayıtlarının
taslağıdır.

## Durum (2026-12-10)

Biten (main'de): ALY-R1 — #12 · ALY-R2 — #27 · ALY-1 — K-005 (#31) · ALY-2 — #45 · ALY-3 — #17 · ALY-4 — #46 · ALY-5 — #47 (CI adımı Burak, #50 ve #60) · ALY-6 `(done)` — istem v1, #99; istem v2 (iki adım), #126; 60 notta O3 59/67 = %88,1 (54 not 7 Ara 53/61 + son 6 not 8 Ara 6/6), ders 60/60, #173 (`docs/analysis/aleyna-prompt-v2.md` bölüm 8 ve 9) · ALY-7 `(done)` — öneri önbelleği ve uzun notu kısaltma, #174 (`docs/analysis/aleyna-cache-truncate.md`) · Steward kontrolü 27 Kas — #15 · Steward kontrolü 4 Ara — #131 · Steward kontrolü 10 Ara (teslim günü) — #195 · P05 tasarım–kod karşılaştırması — #140 (F1 ve F2 için Arda #157'yi açtı)
PR'da: —
Beklediklerim: —
Sıradaki adım: — (ALY-R1, ALY-R2 ve ALY-1…ALY-7 tamam; ALY-8 "vakit kalırsa" göreviydi, yapılmadı)
Açık sorular (teslimde açık kalanlar): Üst konu bilinen notlarda alt konu önerisi yanlış sayılıyor (com5031-001…003); manifest'e alt konu eklenmedi (Quality Lead kararı, #151 incelemesi) · `sen0401-013` başka konuya gidiyor (`aleyna-prompt-v2.md` bölüm 8) · `suggest` boş metinde `ValueError` (`NP-TODO(arda)`) · Özetin "iki cümle" olması kodla denetlenmiyor (Emine'nin #10 notu) · 60 notluk O3 iki ayrı günün ölçümünün toplamı; günlük token sınırı tek seferde ikinci bir tam ölçüme yetmedi
Cevaplanan: Dersi bulunamayan SEN0414 notu (`sen0414-002`) 54 notluk ölçümde dersini ve konusunu buldu (7 Ara) · `assert llm.calls == 1` satırları `>= 1` oldu — Emine #133, Arda #135 (5 Ara) · Eski kayıt #7 ve #8 → Correction'larda "was not done" (27 Kas) · `log/` branch'leri açık branch sınırına dahil değil (27 Kas) · O3 ölçüsü: üst konu doğru, konusuz not bir yanlış (Emine, #47 ve grup) · Değerlendirme setine SEN0414 notu da olur (Emine, 3 Ara)

## Work log taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-26 | P07 | S3 | 8 | Set up Python 3.12 and Tesseract with Turkish data, then wrote the tag suggestion module, the LLM client interface, FakeLLM and the S3 acceptance tests | https://github.com/aozcan4482/noteproof/pull/10 | evet (kayıt 15, #11) |
| 2026-11-27 | P07 | S3 | 2 | Wrote the text extraction module for PDF, scanned PDF, phone photos and text files with twenty-two synthetic tests | https://github.com/aozcan4482/noteproof/pull/17 | evet (kayıt 16, #21) |
| 2026-11-27 | P09 | S5 | 2 | Reviewed the SKOS vocabulary pull request, ran the tagger tests against it and checked the work log chain | https://github.com/aozcan4482/noteproof/pull/16 | evet (kayıt 17, #21) |
| 2026-11-26 | P06 | S3 | 4 | Wrote three handwritten note pages and compared pypdf and Tesseract on three photos and three PDFs for the text extraction decision | https://github.com/aozcan4482/noteproof/pull/12 | evet (kayıt 63, Correction 64; #54) |
| 2026-11-27 | P05 | S3 | 6 | Tested the vocabulary-limited tagging prompt on three notes with two Groq models and wrote the comparison for the K-005 model decision | https://github.com/aozcan4482/noteproof/pull/27 | evet (kayıt 65, Correction 66; #54) |
| 2026-11-28 | P07 | S3 | 2 | Wrote the Groq client with retries on rate limits, moved the tagger tests to the real vocabulary and wrote the O3 tagger measurement with offline tests | https://github.com/aozcan4482/noteproof/pull/45 | evet (kayıt 67, #54) |
| 2026-12-01 | P07 | S3 | 1 | Changed the tagging prompt to pick the main topic with at most two topics, added the two O3 measure rules and measured the 27 evaluation notes | https://github.com/aozcan4482/noteproof/pull/99 | evet (kayıt 111, #100) |
| 2026-12-03 | P07 | S3 | 1 | Split the tag suggestion into a course step and a topic step, added one retry on empty answers and measured the 27 evaluation notes twice | https://github.com/aozcan4482/noteproof/pull/126 | evet (kayıt 147, #128) |
| 2026-12-03 | P09 | S6 | 0.5 | Reviewed three pull requests on the copy warning by rerunning the planted copies, the method comparison and the 500-note timing locally | https://github.com/aozcan4482/noteproof/pull/115 | evet (kayıt 148, #128) |
| 2026-12-04 | P09 | - | 1 | Checked the work log of three members for the Friday steward check: recomputed the hash chain and compared entries with the drafts | https://github.com/aozcan4482/noteproof/pull/131 | evet (kayıt 149, #132) |
| 2026-12-05 | P05 | - | 1 | Compared the design models of the proposal with the code in main and reported ten differences to the architect | https://github.com/aozcan4482/noteproof/pull/140 | evet (kayıt 167, #149) |
| 2026-12-07 | P09 | S6 | 0.5 | Reviewed the nine new evaluation notes: ran the tests, checked the topic ids against the vocabulary and the similarity to other authors | https://github.com/aozcan4482/noteproof/pull/151 | evet (kayıt 191, #171) |
| 2026-12-07 | P09 | - | 1 | Reviewed the steward check of 5 Dec: recomputed the hash chain and compared the entry counts of four members with the table | https://github.com/aozcan4482/noteproof/pull/154 | evet (kayıt 192, #171) |
| 2026-12-07 | P09 | S3 | 1 | Measured the tagger on 54 evaluation notes with the real model: 53 of 61 suggested topics correct, 86.9 percent against the 80 percent target | https://github.com/aozcan4482/noteproof/pull/151#pullrequestreview-6227443526 | evet (kayıt 193, #171) |
| 2026-12-08 | P09 | S3 | 1 | Wrote up the tagger measurement on 54 evaluation notes in the prompt v2 note with results by course and by author and the list of wrong suggestions, and ran a second measurement that covered 53 of the 54 notes: 50 of 57 suggested topics correct | https://github.com/aozcan4482/noteproof/pull/173 | evet (kayıt 201, #182) |
| 2026-12-08 | P07 | S3 | 4 | Added a suggestion cache and shortening of long notes to the tagger with eight new tests, tried four long notes with the real model in shortened and full form, kept the 6000 character limit and wrote the design note | https://github.com/aozcan4482/noteproof/pull/174 | evet (kayıt 202, #182) |
| 2026-12-08 | P09 | S6 | 0.5 | Reviewed the six new COM5031 evaluation notes: checked the manifest rows and topic identifiers against the vocabulary, checked the notes for personal data and ran the tests | https://github.com/aozcan4482/noteproof/pull/177 | evet (kayıt 203, #182) |
| 2026-12-08 | P09 | S6 | 0.5 | Reviewed the copy warning measurement on 60 notes: regenerated the 20 planted copies, reran the measurement and recomputed the scores, the 1539 note pairs and the threshold table in the report | https://github.com/aozcan4482/noteproof/pull/178 | evet (kayıt 204, #182) |
| 2026-12-08 | P09 | S3 | 0.5 | On 8 Dec measured the tagger on the six new evaluation notes with the real model: 6 of 6 suggested topics correct, 59 of 67 over the 60 notes, 88.1 percent against the 80 percent target, and added the result as section 9 of the prompt v2 note | https://github.com/aozcan4482/noteproof/pull/173 | evet (kayıt 230, #196) |
| 2026-12-10 | P09 | - | 1 | Checked the work log of three members for the delivery-day steward check: recomputed the hash chain of 229 entries, compared the entries since 5 Dec with the drafts and opened their evidence links | https://github.com/aozcan4482/noteproof/pull/195 | evet (kayıt 231, #196) |
| 2026-12-10 | P09 | S3 | 0.5 | Closed the handover note with ALY-6 and ALY-7 done and the open points at delivery, compared the O3 value in the validation, evaluation and test reports and reported the outdated value in the evaluation report to the Quality Lead | https://github.com/aozcan4482/noteproof/pull/195 | evet (kayıt 232, #196) |

ALY-R1 ve ALY-R2'nin Work + Correction çiftleri 28 Kasım'da 63–66 olarak girildi (#54).
