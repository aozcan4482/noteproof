# Work log taslakları ve devir notu — Erdener (`erdener`)

Bu dosyayı yalnızca Erdener düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilen work log kayıtlarının
taslağıdır.

## Durum (2026-12-09)

Biten (main'de): ERD-R1 (#4) · ERD-R2 (#9) · ERD-1 (#13) · ERD-2 (#59) · ERD-3 (#106; K-008 adresleriyle zincir
kontrolü) · ERD-4 ve ERD-5 (#104) · ERD-6 (#70, #108; telefonda hız ölçümü #117; erişilebilirlik #123) · pilot
öncesi deneme ve düzeltmeler (#127) · ERD-8 (#130 kod; #139 gerçek modelle deneme) · pilot bakımı: yükleme
sayfasında Cloudflare ve IP adresi bilgisi (#143, #148) · kural seti 3.0 (#31), 3.1 (#55), 3.2 (#62), 3.3 (#105),
3.4 (#129; K-011), 3.5 (#153; K-012 final 9 Aralık) · work log 78–83 (#65), 86–88, 115–125 (#111), 145–146 (#122),
156–163 (#144)
`(part)` olarak main'de: ERD-7 (#68; kılavuz ve 360 piksel ekran görüntüleri #110; Windows kurulumu #124); README'yi
yeni bir kişinin tek başına denemesi yapılmadı
PR'da: kural seti 3.6 (bu PR; K-013 teslim 10 Aralık 23:55 ve kod dondurma 10 Aralık 12:00, K-014 teslim
dosyasında ekip bilgileri)
Sürüyor: —
Beklediklerim: bu PR'ın onayı (Arda)
Sıradaki adım: son work log kayıtları (aşağıda "hayır" olanlar), 10 Aralık 18:00'den önce
Açık sorular: Uygulama `.env` dosyasını kendisi okumuyor (python-dotenv yok); README değişkenlerin PowerShell'de
nasıl tanımlanacağını yazıyor (#139), `06_KURULUM.md` bölüm 5 hâlâ yalnızca `.env`'yi tarif ediyor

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
| 2026-12-04 | P09 | S7 | 0.25 | On 4 Dec ran an axe accessibility check on seven screens and fixed the heading order on the proof page | https://github.com/aozcan4482/noteproof/pull/123 | evet (#156) |
| 2026-12-04 | P13 | - | 0.25 | On 4 Dec added the Windows Python install, script policy and .env steps to the README setup | https://github.com/aozcan4482/noteproof/pull/124 | evet (#157) |
| 2026-12-04 | P09 | - | 0.25 | On 4 Dec reviewed test report PR 120 and checked its speed figures and test commands against my runs | https://github.com/aozcan4482/noteproof/pull/120 | evet (#158) |
| 2026-12-04 | P09 | S1 | 0.5 | On 4 Dec ran the pilot smoke test and fixed the empty file error, the missing suggestion notice and empty summaries | https://github.com/aozcan4482/noteproof/pull/127 | evet (#159) |
| 2026-12-04 | P13 | - | 0.25 | On 4 Dec recorded decision K-011 on search answers with the answer API and bumped the rule set to version 3.4 | https://github.com/aozcan4482/noteproof/pull/129 | evet (#160) |
| 2026-12-04 | P07 | S5 | 1.5 | On 4 Dec built search answers that cite the found notes with the K-005 model, off by default, with 18 tests | https://github.com/aozcan4482/noteproof/pull/130 | evet (#161) |
| 2026-12-04 | P09 | - | 0.25 | On 4 Dec reviewed work-log PR 128: recomputed the hash chain and checked that entries 147-148 were only appended | https://github.com/aozcan4482/noteproof/pull/128 | evet (#162) |
| 2026-12-05 | P09 | S5 | 0.5 | On 5 Dec tested search answers with the real model on six searches: all 16 sentences cited the right note | https://github.com/aozcan4482/noteproof/pull/139 | evet (#163) |
| 2026-12-05 | P13 | S1 | 0.25 | On 5 Dec added Cloudflare to the foreign-transfer notice on the upload page after the KVKK note | https://github.com/aozcan4482/noteproof/pull/143 | hayır |
| 2026-12-05 | P13 | S1 | 0.25 | On 5 Dec added the connecting IP address to the Cloudflare notice on the upload page to match the consent text | https://github.com/aozcan4482/noteproof/pull/148 | hayır |
| 2026-12-05 | P13 | - | 0.5 | On 5 Dec moved the final delivery to 9 Dec in rule set 3.5: compressed phase 4 calendar and decision K-012 | https://github.com/aozcan4482/noteproof/pull/153 | hayır |
| 2026-12-09 | P13 | - | 0.5 | On 9 Dec set the 10 Dec 23:55 delivery and 12:00 code freeze in rule set 3.6 and recorded K-014 on team data in the submission | <bu PR'ın linki> | hayır |
| 2026-12-09 | P09 | - | 0.25 | On 9 Dec reviewed work-log PR 190: recomputed the hash chain and checked that entries 221-222 were only appended | https://github.com/aozcan4482/noteproof/pull/190 | hayır |

Düzeltme kayıtları: #24 (#11 için) ve #26 (#12 için) girildi.

Chain head (#220, main): `091dc6b88e56d2fd7fb0628d245ae2044e1de6883abec3f21cb57bcc80f55ece`
