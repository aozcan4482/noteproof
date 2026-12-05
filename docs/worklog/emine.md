# Emine — devir notu ve work log taslağı

Sahip: emine (Quality lead, test engineer, AI engineer) · Modül: `copywarn/`, `evalset/`, `tests/copywarn/`,
`tests/e2e/`, `docs/reports/`. Bu dosyayı yalnızca Emine düzenler (07_KARARLAR K-009).

## Durum (2026-12-05)

Biten (main'de): S6 kodu (#3) · EMN-R2 test planı (#7) · EMN-0 (#39) · EMN-R1 yöntem karşılaştırması (#115) ·
EMN-3 (part) planted copy'ler ve `docs/reports/copywarn.md` (#114) · EMN-4 uçtan uca testler (#116, #133) ·
EMN-5 performans (#118) · EMN-2 (part) 45/60 not (#38, #56, #119)
PR'da: EMN-6 test raporu (#120, Arda'nın incelemesinde)
Sürüyor: EMN-2 — 15 not daha gerekiyor · EMN-3 — set 60 nota çıkınca kopyalar yeniden üretilecek
Beklediklerim: ekipten notlar → EMN-2 · #120 incelemesi (Arda)
Gecikenler: EMN-2 (27 Kas)
Sıradaki adım: EMN-6 güncellemesi ve EMN-7 değerlendirme raporu (10 Aralık; pilot ve 60 not sonrası)
Açık sorular: Groq yanıt süresi pilotta ölçülecek (`docs/reports/performance.md` bölüm 4)
İncelemelerim: #2, #4, #5 (25 Kas) · #8, #9, #10 (26 Kas) · #12–#35 (28 Kas) · #45, #46, #47, #50, #51, #61 (28 Kas) ·
#67, #73, #76 (29 Kas) · #83, #85, #96, #99, #103, #110 (3 Ara) · #117, #122, #123, #124, #131, #132 (4 Ara)

## Work log taslağı

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-19 | P07 | S6 | 2 | Implemented the copy warning (char n-gram cosine and shingle containment), the evaluation-set pipeline and 23 tests | https://github.com/aozcan4482/noteproof/commit/ce3ecf5 | evet (#39) |
| 2026-11-25 | P09 | - | 1 | Set up the work-log draft and handover note under the team rule set v2.0 | https://github.com/aozcan4482/noteproof/pull/6 | evet (#40) |
| 2026-11-25 | P09 | - | 1.5 | Reviewed the seven story test cases and the four DoD criteria against the existing tests and named the owner of each gap | https://github.com/aozcan4482/noteproof/pull/7 | evet (#41) |
| 2026-11-25 | P09 | - | 1 | Reviewed pull requests 2, 4 and 5 against the quality-lead checklist and approved them with notes | https://github.com/aozcan4482/noteproof/pull/4 | evet (#43) |
| 2026-11-26 | P09 | S3 | 1 | Reviewed pull requests 8, 9 and 10, ran the tagger tests and refreshed the test plan after the merge of PR 3 | https://github.com/aozcan4482/noteproof/pull/10 | evet (#44, 1.25 saat girildi) |
| 2026-11-28 | P09 | - | 2 | Reviewed ten pull requests and the pilot plan, ran the tests of the three code pull requests and raised the cross-border data point for the consent text | https://github.com/aozcan4482/noteproof/pull/34 | evet (#45) |
| 2026-11-28 | P07 | S6 | 1.5 | Added the first nine evaluation notes with vocabulary topic IDs and the manifest test | https://github.com/aozcan4482/noteproof/pull/38 | evet (#46) |
| 2026-11-28 | P07 | S6 | 0.5 | Added file headers and contract marks to the copy warning and evaluation-set files | https://github.com/aozcan4482/noteproof/pull/39 | evet (#76) |
| 2026-11-28 | P09 | - | 1 | Reviewed pull requests 45, 46, 47, 50, 51 and 34, ran their tests | https://github.com/aozcan4482/noteproof/pull/47 | evet (#77) |
| 2026-11-29 | P07 | S6 | 1 | Wrote nine evaluation notes for SEN0401 as yazar-02 (sen0401-010 to 018) with vocabulary topic IDs | https://github.com/aozcan4482/noteproof/pull/56 | evet (#96) |
| 2026-11-29 | P07 | S6 | 1 | Added Erdener's nine notes as yazar-03 (sen0401-019 to 027), renumbered them and checked them with the manifest test | https://github.com/aozcan4482/noteproof/pull/56 | evet (#97) |
| 2026-11-29 | P09 | - | 1 | Reviewed pull request 67 (first signet anchor) and checked the hash chain of log pull request 73 | https://github.com/aozcan4482/noteproof/pull/67 | evet (#98) |
| 2026-12-03 | P09 | - | 1 | Reviewed pull requests 83, 85, 96, 99, 103 and 110, ran the tests of the two code pull requests and checked the guide screenshots for personal data | https://github.com/aozcan4482/noteproof/pull/99 | evet (#137) |
| 2026-12-03 | P07 | S6 | 1 | Generated the 20 planted copies and measured the copy warning: 20 of 20 caught, no false alarm, threshold 0.60 kept | https://github.com/aozcan4482/noteproof/pull/114 | evet (#138) |
| 2026-12-03 | P06 | S6 | 1 | Compared four similarity methods on the real and synthetic notes and recorded why sentence embeddings were not added | https://github.com/aozcan4482/noteproof/pull/115 | evet (#139) |
| 2026-12-03 | P09 | S1 | 1 | Wrote ten end-to-end tests from upload to a verified proof, one or more per story | https://github.com/aozcan4482/noteproof/pull/116 | evet (#141) |
| 2026-12-03 | P09 | S5 | 1 | Measured the copy check, preview and search with 500 notes; all under 0.12 seconds | https://github.com/aozcan4482/noteproof/pull/118 | evet (#142) |
| 2026-12-03 | P07 | S6 | 1.25 | Added eighteen evaluation notes from two more authors (SEN0401, SEN0414 and COM0418) with topic IDs; the set now has 45 of 60 notes | https://github.com/aozcan4482/noteproof/pull/119 | evet (#143) |
| 2026-12-03 | P09 | - | 1.5 | Wrote the test report with the tests of every story, the last CI result and the Definition of Done status | https://github.com/aozcan4482/noteproof/pull/120 | evet (#144) |
| 2026-12-04 | P09 | - | 1 | Reviewed pull requests 117, 123 and 124 (phone speed, accessibility audit, Windows setup steps) and checked their results against the README and the test report | https://github.com/aozcan4482/noteproof/pull/123 | evet (#150) |
| 2026-12-04 | P09 | - | 0.75 | Reviewed work-log pull requests 122 and 132 and the steward check 131: recomputed the hash chain and the weekly entry counts | https://github.com/aozcan4482/noteproof/pull/131 | evet (#151) |
| 2026-12-04 | P09 | - | 0.5 | Added the phone speed and accessibility results to the test report and updated the evaluation set count to 45 of 60 | https://github.com/aozcan4482/noteproof/pull/120 | evet (#152) |
| 2026-12-04 | P09 | S3 | 0.5 | Let the end-to-end preview test accept the two-step tagger and ran it with the tagger of pull request 126 | https://github.com/aozcan4482/noteproof/pull/133 | evet (#153) |

Düzeltme kayıtları: #42 (#14 için) ve #140 (#13 için). Kayıt #13'ün (EMN-R1) çıktısı repoya hiç girmemişti; iş
#115'te yeniden yapıldı ve #139 olarak girildi, hemen ardından #140 ile #13 düzeltildi (04 bölüm 9.1).
