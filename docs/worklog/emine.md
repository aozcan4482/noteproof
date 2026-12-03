# Emine — devir notu ve work log taslağı

Sahip: emine (Quality lead, test engineer, AI engineer) · Modül: `copywarn/`, `evalset/`, `tests/copywarn/`,
`tests/e2e/`, `docs/reports/`. Bu dosyayı yalnızca Emine düzenler (07_KARARLAR K-009).

## Durum (2026-12-03)

Biten (main'de): S6 kodu (#3) · EMN-R2 test planı (#7) · EMN-0 (#39) · EMN-2 (part) 27/60 not (#38, #56)
PR'da: EMN-3 (part) planted copy'ler ve `docs/reports/copywarn.md` (#114) · EMN-R1 yöntem karşılaştırması (#115) ·
EMN-4 uçtan uca testler (#116) · EMN-5 performans (#118)
Sürüyor: EMN-2 — 33 not daha gerekiyor (sözlükte artık 5 ders var, #84; başka derslerden de not alınabilir) ·
EMN-3 — set 60 nota çıkınca kopyalar yeniden üretilecek
Beklediklerim: ekipten notlar → EMN-2 · #114–#118 incelemeleri (Aleyna; #116 için Arda ve Burak)
Gecikenler: EMN-2 (27 Kas)
Sıradaki adım: EMN-6 test raporu (`docs/reports/test-report.md`, 4 Aralık; #116 merge olunca, açık branch
sınırı yüzünden) · EMN-7 değerlendirme raporu (10 Aralık)
Açık sorular: Manifest'te birden çok konuyu ayrıntılı anlatan notlara ikinci konu (Aleyna, #99) — EMN-2 ile ·
Groq yanıt süresi pilotta ölçülecek (`docs/reports/performance.md` bölüm 4)
İncelemelerim: #2, #4, #5 (25 Kas) · #8, #9, #10 (26 Kas) · #12–#35 (28 Kas) · #45, #46, #47, #50, #51, #61 (28 Kas) ·
#67, #73, #76 (29 Kas) · #83, #85, #96, #99, #103, #110 onaylandı (3 Ara)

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
| 2026-12-03 | P09 | - | ? | Reviewed pull requests 83, 85, 96, 99, 103 and 110, ran the tests of the two code pull requests and checked the guide screenshots for personal data | https://github.com/aozcan4482/noteproof/pull/99 | hayır |
| 2026-12-03 | P07 | S6 | ? | Generated the 20 planted copies and measured the copy warning: 20 of 20 caught, no false alarm, threshold 0.60 kept | https://github.com/aozcan4482/noteproof/pull/114 | hayır |
| 2026-12-03 | P06 | S6 | ? | Compared four similarity methods on the real and synthetic notes and recorded why sentence embeddings were not added | https://github.com/aozcan4482/noteproof/pull/115 | hayır |
| 2026-12-03 | P09 | S1 | ? | Wrote ten end-to-end tests from upload to a verified proof, one or more per story | https://github.com/aozcan4482/noteproof/pull/116 | hayır |
| 2026-12-03 | P09 | S5 | ? | Measured the copy check, preview and search with 500 notes; all under 0.12 seconds | https://github.com/aozcan4482/noteproof/pull/118 | hayır |

`?` olan saatleri Emine Workbench'e girerken kendi harcadığı süreye göre yazar.

Düzeltme kaydı: #42 (#14 için) girildi. Kayıt #13'ün (EMN-R1) çıktısı repoya hiç girmemişti; iş #115'te
yeniden yapıldı. 04 bölüm 9.1'e göre #115 **merge olunca** iki kayıt birlikte girilir: yukarıdaki P06 satırı
(Work) ve hemen ardından Correction of an entry → Corrects entry no. **13**, saat 0.25, açıklama:
`Output of entry 13 was never committed; the similarity-method comparison was redone and delivered in entry <no>`.
