# Work log taslakları ve devir notu — Erdener (`erdener`)

Bu dosyayı yalnızca Erdener düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilen work log kayıtlarının
taslağıdır.

## Durum (2026-12-03)

Biten (main'de): ERD-R1 (#4) · ERD-R2 (#9) · ERD-1 (#13) · ERD-2 (#59) · ERD-3 (#106; K-008 adresleriyle zincir
kontrolü) · ERD-4 ve ERD-5 (#104) · kural seti 3.0 (#31), 3.1 (#55), 3.2 (#62), 3.3 (#105) · work log 78–83
(#65), 86–88
`(part)` olarak main'de: ERD-6 (#70; deneme oturumu düzeltmeleri #108: issue #86, #89–#95) · ERD-7 (#68)
PR'da: ERD-7 kılavuz (`docs/erd-7-guide`: metin yeni ekranlara uyarlandı, 360 piksel altı ekran görüntüsü)
Sürüyor: —
Beklediklerim: Aysu'nun work log PR'ı #109 (113–114); merge edilince kendi kayıtlarımı 115'ten girerim
Sıradaki adım: ERD-6 telefonda 3 saniye ölçümü (Emine'ye) · ERD-7'yi kapatmak için yeni bir kişinin yalnızca
README ile uygulamayı yerelde açması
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
| 2026-11-29 | P09 | - | 0.25 | Verified the mempool.space signet API with the first real anchor transaction and the browser CORS check for K-008 | https://github.com/aozcan4482/noteproof/pull/67 | hayır |
| 2026-11-29 | P09 | - | 0.5 | Reviewed work-log PR 69 and integration test PR 71: checked the hash chain and ran the full test suite | https://github.com/aozcan4482/noteproof/pull/71 | hayır |
| 2026-12-01 | P13 | - | 0.25 | Added AI and abroad transfer, visibility and removal to the user guide after the pilot review | https://github.com/aozcan4482/noteproof/pull/68 | hayır |
| 2026-12-01 | P07 | S5 | 0.25 | Moved vocabulary, note cards and proofs to the register API and tested the endpoint against the ontology | https://github.com/aozcan4482/noteproof/pull/104 | hayır |
| 2026-12-02 | P13 | - | 0.25 | Recorded decision K-008 on the signet API with a fallback service and bumped the rule set to version 3.3 | https://github.com/aozcan4482/noteproof/pull/105 | hayır |
| 2026-12-02 | P07 | S7 | 0.5 | Turned on the signet chain check with the K-008 addresses and a fallback API, tested with the real transaction | https://github.com/aozcan4482/noteproof/pull/106 | hayır |
| 2026-12-02 | P07 | S7 | 0.5 | Applied the dry-run findings: plain-language term help, clearer pending and proof screens, larger touch targets | https://github.com/aozcan4482/noteproof/pull/108 | hayır |
| 2026-12-03 | P13 | - | 0.5 | Updated the user guide to the new screens and added six 360 px screenshots taken with sample data | <bu PR'ın linki> | hayır |

Düzeltme kayıtları: #24 (#11 için) ve #26 (#12 için) girildi.

Chain head (#88): `d39e288105eef3ef0610ac66e49abbf55b0c109f542691cbcc9e9091ae6ecea9`
