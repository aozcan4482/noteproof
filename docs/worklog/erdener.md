# Work log taslakları ve devir notu — Erdener (`erdener`)

Bu dosyayı yalnızca Erdener düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilen work log kayıtlarının
taslağıdır.

## Durum (2026-11-29)

Biten (main'de): ERD-R1 (#4) · ERD-R2 (#9) · ERD-1 (#13) · ERD-2 (#59) · kural seti 3.0 (#31) ve 3.1 (#55)
PR'da: kural seti 3.2 / K-001 (#62) · ERD-5 `(part)` (#63) · ERD-4 `(part)` (#64, #63'ten sonra merge edilir) ·
ERD-3 `(part)` (`feature/erd-3-proof-page`: Merkle ağaç çizimi ve zincir kontrolü; signet adresi K-008'i bekliyor)
Sürüyor: —
Beklediklerim: ARD-5 (`GET /api/vocabulary`, `GET /api/notes/{hash}`, proof; gelince `web/js/config.js`
`MOCK_ENDPOINTS` boşalır ve ERD-4, ERD-5 `(done)` olur) · K-008 / BRK-6 (Esplora biçiminde public signet API
adresi ve gezgin adresi; gelince `web/js/config.js`'e yazılır ve ERD-3 `(done)` olur)
Sıradaki adım: ERD-7 (README ve kullanım kılavuzu) ya da ERD-6 (hız ve kullanılabilirlik); K-008 gelince ERD-3
Açık sorular: FastAPI 0.165'te `register/app.py` `_methods_for` include_router ile eklenen yolları görmüyor
(`POST /api/search` 405 yerine 404; Arda'ya #63'te yazıldı) · Değerlendirme notları Esra'ya gönderildi
(9 not; numara ve takma adı Esra verecek)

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

Düzeltme kayıtları: #24 (#11 için) ve #26 (#12 için) girildi.

Chain head (#83): `daa5c9fa24ba0bedd3313bbac66ebef0f12189a298250646c839acabaf1748a5`
