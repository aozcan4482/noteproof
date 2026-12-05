# Work log taslakları ve devir notu — Erdener (`erdener`)

Bu dosyayı yalnızca Erdener düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilen work log kayıtlarının
taslağıdır.

## Durum (2026-12-03)

Biten (main'de): ERD-R1 (#4) · ERD-R2 (#9) · ERD-1 (#13) · ERD-2 (#59) · ERD-3 (#106; K-008 adresleriyle zincir
kontrolü) · ERD-4 ve ERD-5 (#104) · kural seti 3.0 (#31), 3.1 (#55), 3.2 (#62), 3.3 (#105) · work log 78–83
(#65), 86–88, 115–125 (#111)
`(part)` olarak main'de: ERD-6 (#70, #108) · ERD-7 (#68; kılavuz ve 360 piksel ekran görüntüleri #110)
PR'da: ERD-6 `(done)` (bu PR: `docs/analysis/erdener-hiz-olcumu.md`, telefonda hız ölçümü) · work log 145–146
Sürüyor: —
Beklediklerim: bu PR'ın ve log PR'ının (145–146) onayı
Sıradaki adım: ERD-7'yi kapatmak için yeni bir kişinin yalnızca README ile uygulamayı yerelde açması · Emine'nin
test raporuna (#120) telefon ölçümünün eklenmesi · öneriler ekranında hash'in "?" düğmesinin alt satıra düşmesi
Açık sorular: Yükleme sayfasında yurt dışı aktarım için ayrı bir onay kutusu gerekli mi (`docs/pilot/upload-rules.md`
bölüm 6, Arda ile ortak); şimdilik bilgi dosya seçiminden önce gösteriliyor · FastAPI 0.165'te `register/app.py`
`_methods_for` include_router ile eklenen yolları görmüyor (`POST /api/search` 405 yerine 404; Arda'ya #63'te yazıldı)

## Work log taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-24 | P05 | S5 | 2 | Drew 360 px text wireframes for the search, note card, upload and proof pages and mapped every API field to them | https://github.com/aozcan4482/noteproof/pull/4 | evet (#23) |
| 2026-11-26 | P13 | - | 1 | Wrote the repository README with the project summary, module owners, setup and test steps | https://github.com/aozcan4482/noteproof/pull/9 | evet (#25) |
| 2026-11-27 | P07 | S5 | 3 | Built the web UI skeleton with search, upload and proof pages on mock API responses | https://github.com/aozcan4482/noteproof/pull/13 | evet (#27) |
| 2026-11-28 | P13 | - | 0.25 | Recorded the register API error codes, the pseudonym rule and the accounts database in rule set 3.1 | https://github.com/aozcan4482/noteproof/pull/55 | evet (#78) |
| 2026-11-28 | P07 | S7 | 0.75 | Built the browser proof verifier with WebCrypto and tested it against all Merkle vectors and the sample proof | https://github.com/aozcan4482/noteproof/pull/59 | evet (#79) |
| 2026-11-29 | P13 | - | 0.25 | Recorded decision K-001 on the permanent namespace IRI and bumped the rule set to version 3.2 | https://github.com/aozcan4482/noteproof/pull/62 | evet (#80) |
| 2026-11-29 | P07 | S5 | 1 | Built the search service with SPARQL topic search over narrower topics, the search API route and the S5 acceptance test | https://github.com/aozcan4482/noteproof/pull/63 | evet (#81) |
| 2026-11-29 | P07 | S3 | 0.75 | Connected the upload page to the register API and added S3 and S4 tests for the API client | https://github.com/aozcan4482/noteproof/pull/64 | evet (#82) |
| 2026-11-29 | P07 | S3 | 2 | Wrote nine evaluation notes on SEN0401 topics not yet covered and prepared their manifest rows | — (takma ad eşleşmesi repoya girmez) | evet (#83) |
| 2026-11-29 | P07 | S7 | 0.5 | Drew the Merkle path as a tree on the proof page and added the signet check of the root in the OP_RETURN output | https://github.com/aozcan4482/noteproof/pull/66 | evet (#86) |
| 2026-11-29 | P13 | - | 0.5 | Updated the README with the current setup, run and test steps and wrote the user guide for the three users | https://github.com/aozcan4482/noteproof/pull/68 | evet (#87) |
| 2026-11-29 | P07 | S5 | 0.5 | Raised form field contrast, pointed the Merkle tree arrows to the parent and blocked double save requests | https://github.com/aozcan4482/noteproof/pull/70 | evet (#88) |
| 2026-11-29 | P09 | - | 0.25 | On 29 Nov verified the mempool.space signet API with the first real anchor transaction and the browser CORS check for K-008 | https://github.com/aozcan4482/noteproof/pull/67 | evet (#115) |
| 2026-11-29 | P09 | - | 0.25 | On 29 Nov reviewed work-log PR 69: recomputed the hash chain and checked that entries 84-85 were only appended | https://github.com/aozcan4482/noteproof/pull/69 | evet (#116) |
| 2026-11-29 | P09 | - | 0.25 | On 29 Nov reviewed PR 71 with the register-to-search integration tests for the ontology and ran the full test suite | https://github.com/aozcan4482/noteproof/pull/71 | evet (#117) |
| 2026-12-01 | P13 | - | 0.25 | On 1 Dec added AI and abroad transfer, visibility and removal to the user guide after the pilot review | https://github.com/aozcan4482/noteproof/pull/68 | evet (#118) |
| 2026-12-01 | P07 | S5 | 0.25 | On 1 Dec moved vocabulary, note cards and proofs to the register API and tested the endpoint against the ontology | https://github.com/aozcan4482/noteproof/pull/104 | evet (#119) |
| 2026-12-02 | P13 | - | 0.25 | On 2 Dec recorded decision K-008 on the signet API with a fallback service and bumped the rule set to version 3.3 | https://github.com/aozcan4482/noteproof/pull/105 | evet (#120) |
| 2026-12-02 | P07 | S7 | 0.5 | On 2 Dec turned on the signet chain check with the K-008 addresses and a fallback API, tested with the real transaction | https://github.com/aozcan4482/noteproof/pull/106 | evet (#121) |
| 2026-12-02 | P07 | S7 | 0.5 | On 2 Dec applied the dry-run findings: plain-language term help, clearer pending and proof screens, larger touch targets | https://github.com/aozcan4482/noteproof/pull/108 | evet (#122) |
| 2026-12-02 | P09 | - | 0.25 | On 2 Dec reviewed work-log fix PR 107: recomputed the hash chain and checked that entry 111 was restored and 112 appended | https://github.com/aozcan4482/noteproof/pull/107 | evet (#123) |
| 2026-12-03 | P09 | - | 0.25 | On 3 Dec reviewed work-log PR 109: recomputed the hash chain and checked that entries 113-114 were only appended | https://github.com/aozcan4482/noteproof/pull/109 | evet (#124) |
| 2026-12-03 | P13 | - | 0.5 | On 3 Dec updated the user guide to the new screens and added six 360 px screenshots taken with sample data | https://github.com/aozcan4482/noteproof/pull/110 | evet (#125) |
| 2026-12-03 | P09 | - | 0.25 | On 3 Dec reviewed work-log PR 112: recomputed the hash chain and checked that entries 126-136 were only appended | https://github.com/aozcan4482/noteproof/pull/112 | evet (#145) |
| 2026-12-03 | P09 | - | 0.75 | On 3 Dec measured search and proof check in phone emulation with 27 notes and the real signet proof: all under 3 seconds | https://github.com/aozcan4482/noteproof/pull/117 | evet (#146) |

Düzeltme kayıtları: #24 (#11 için) ve #26 (#12 için) girildi.

Chain head (#146, log PR'da): `08b0080f137c76807e52aec1faf46072d8c49e939085e0fb70e4578ebfe3c89e`
