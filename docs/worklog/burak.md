# Work log taslakları ve devir notu — Burak (`burak`)

Bu dosyayı yalnızca Burak düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilecek work log kayıtlarının
taslağıdır.

## Durum (2026-12-09)

Kural seti: 3.5
Biten (main'de): BRK-R1 (#2) · BRK-R2 (#5) · BRK-0 (#8) · BRK-1 (#14; `test` zorunlu kontrol) · BRK-2 (#18) · BRK-3 (#20) · BRK-4 (#35) · BRK-5 (#67) · BRK-6 (K-008 #105, adresler #106) · BRK-7 (launchd ile 6, 7, 8 Ara; #183) · BRK-8 (`anchor.report`, #113) · BRK-9 (`v0.3.0`, `v0.9.0`, `v1.0.0` 9 Ara: https://github.com/aozcan4482/noteproof/releases/tag/v1.0.0)
PR'da: —
Sürüyor: Pilot sunucusu Mac'te, Cloudflare tüneliyle; Arda teslim edene kadar açık
Beklediklerim: Arda — teslim dosyasının ("Delivery and evidence") doldurulması ve teslim · Erdener — kod dondurmanın 10 Ara 12:00'ye alınması için kural PR'ı (K-013)
Sıradaki adım: 9 Ara akşamının work log kayıtları (10 Ara, "On 9 Dec" önekiyle; Arda'nın proposal güncellemesiyle çakışmayacak bir saatte) · teslimden sonra pilot izleyicisinin, tünelin ve sunucunun kapatılması
Açık sorular: Commit yazar e-postasında öğrenci numarası var (03 bölüm 9)

## Work log taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-20 | P06 | S2 | 2 | Summarised Nakamoto sections 3, 7 and 8 and mapped them to the anchor/ timestamp files | https://github.com/aozcan4482/noteproof/commit/b5a7263800c485c3529e27f2ef8c41912a1ad4b9 | evet |
| 2026-11-20 | P06 | S2 | 2 | Summarised the Mastering Bitcoin OP_RETURN section and wrote the end-to-end anchoring flow with a source-to-test table | https://github.com/aozcan4482/noteproof/commit/d6a97f0927566266bc47c48aad7db63f29d266b4 | evet |
| 2026-11-23 | P12 | S2 | 2 | Restarted the signet node, created the noteproof wallet and documented the node setup in docs/ops/signet.md | https://github.com/aozcan4482/noteproof/commit/e6187681acb160d478ecc9adbda4965f9f1928e1 | evet |
| 2026-11-24 | P12 | S2 | 1.5 | Finished the signet sync, confirmed the faucet coins and completed the BRK-R2 signet record | https://github.com/aozcan4482/noteproof/commit/0d194e3a6905cf9e26d5f6445eb0482178232951 | evet |
| 2026-11-24 | P10 | S2 | 0.5 | Reviewed the TestBranch pull request, ran its 61 tests and requested removal of the personal log | https://github.com/aozcan4482/noteproof/pull/3 | evet |
| 2026-11-25 | P10 | - | 1 | Reviewed the open pull request queue and merged the approved UI sketches pull request into main | https://github.com/aozcan4482/noteproof/pull/4 | evet |
| 2026-11-26 | P10 | - | 1 | Merged the approved BRK-R1 and BRK-R2 pull requests into main and deleted their branches | https://github.com/aozcan4482/noteproof/pull/5 | evet |
| 2026-11-26 | P10 | - | 1 | Moved the old personal progress log into the work-log file and closed the BRK-0 task | https://github.com/aozcan4482/noteproof/pull/8 | evet |
| 2026-11-27 | P10 | - | 2.5 | Tested and merged seven approved pull requests and reviewed the web skeleton and work-log pull requests | https://github.com/aozcan4482/noteproof/pull/13 | evet |
| 2026-11-27 | P10 | - | 1.5 | Added the build system, package list, dependency groups, CODEOWNERS and ignore rules for BRK-1 | https://github.com/aozcan4482/noteproof/pull/14 | evet |
| 2026-11-27 | P10 | - | 1 | Wrote the general CI workflow with a verified Bitcoin Core download and a regtest check that cannot be skipped | https://github.com/aozcan4482/noteproof/pull/18 | evet |
| 2026-11-27 | P09 | S7 | 1 | Generated the shared Merkle test vectors and a sample note with its proof and tested them against anchor/ | https://github.com/aozcan4482/noteproof/pull/20 | evet |

### Düzeltme kayıtları (04 bölüm 9.1)

Girildi: 9 numaralı kaydın düzeltmesi 30 (28–29'u gösteriyor), 10 numaralı kaydın düzeltmesi 74 (68–69'u gösteriyor).

### 28 Kasım'dan kalanlar ve 29 Kasım

28 Kasım'ın işi; Workbench'e girerken açıklamanın başına "On 28 Nov " eklenir (kayıt girildiği günün tarihini alır).

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-28 | P10 | - | 1 | Added httpx to the dev dependencies, scoped the regtest check to its file and added the rule set paths to CODEOWNERS | https://github.com/aozcan4482/noteproof/pull/43 | evet (89) |
| 2026-11-28 | P10 | S1 | 1.5 | Reviewed the register pull requests 41, 44, 48 and 49 by running their tests and API checks with main and merged them | https://github.com/aozcan4482/noteproof/pull/49 | evet (90) |
| 2026-11-28 | P10 | S3 | 0.5 | Added the tagger measurement job to CI and the register package to the package list | https://github.com/aozcan4482/noteproof/pull/50 | evet (91) |
| 2026-11-28 | P10 | S3 | 0.5 | Limited the tagger measurement in CI to one run at a time after two parallel runs hit the Groq rate limit | https://github.com/aozcan4482/noteproof/pull/60 | evet (92) |
| 2026-11-29 | P10 | S5 | 1.5 | Reviewed the search, upload and proof-page pull requests with the open pull requests merged together and merged five of them in order | https://github.com/aozcan4482/noteproof/pull/66 | evet (93) |
| 2026-11-29 | P12 | S2 | 2 | Anchored the first real daily Merkle root of three test notes on signet and verified their proofs offline and on chain | https://github.com/aozcan4482/noteproof/pull/67 | evet (94) |
| 2026-11-29 | P09 | S7 | 0.5 | Checked the mempool.space and blockstream.info signet APIs with the first real transaction and browser CORS for decision K-008 | https://github.com/aozcan4482/noteproof/pull/67 | evet (95) |

### 30 Kasım

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-30 | P10 | - | 0.5 | Merged the pilot, handover and accessibility pull requests after the up-to-date branch rule was turned off | https://github.com/aozcan4482/noteproof/pull/70 | evet (126) |
| 2026-11-30 | P10 | S5 | 1 | Reviewed the note endpoints, found the note card and search disagreeing on proof status and merged them after the fix | https://github.com/aozcan4482/noteproof/pull/80 | evet (127) |
| 2026-11-30 | P10 | S7 | 1 | Reviewed the proof sync with the real signet proofs of the first anchor and merged it | https://github.com/aozcan4482/noteproof/pull/81 | evet (128) |
| 2026-11-30 | P12 | S2 | 2.5 | Scheduled the daily timestamp job and tried the node down, empty wallet and stuck transaction cases on signet and regtest | https://github.com/aozcan4482/noteproof/pull/83 | evet (129) |
| 2026-11-30 | P10 | - | 0.5 | Tagged release v0.3.0 for the integration phase and wrote its short release note | https://github.com/aozcan4482/noteproof/releases/tag/v0.3.0 | evet (130) |

### 1 Aralık

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-01 | P10 | - | 1 | Reviewed and merged five pull requests: the evaluation notes, the README and user guide, the K-008 rule update and the register API pages | https://github.com/aozcan4482/noteproof/pull/104 | evet (131) |
| 2026-12-01 | P10 | S3 | 0.5 | Limited the tagger measurement job in CI to changes in tagger, evalset or ontology | https://github.com/aozcan4482/noteproof/pull/101 | evet (132) |
| 2026-12-01 | P12 | S2 | 0.5 | Checked the first two acceptance nights of the daily job and recorded their signet transactions | https://github.com/aozcan4482/noteproof/pull/83 | evet (133) |

### 2 Aralık

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-02 | P10 | S7 | 1 | Reviewed the signet chain check and the dry-run fixes on the search, upload and proof pages and merged them | https://github.com/aozcan4482/noteproof/pull/108 | evet (134) |

### 3 Aralık

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-03 | P12 | S2 | 1 | Found from the power log why the third night did not run and added the lid and power rule to the operations guide | https://github.com/aozcan4482/noteproof/pull/83 | evet (135) |
| 2026-12-03 | P10 | - | 0.5 | Checked the open pull request queue and deleted eighteen merged branches without touching open pull requests | - | evet (136) |

### 3 Aralık (ek)

3–5 Aralık'ın işleri. Workbench'e 6 Aralık'ta girildi (#167); açıklamaların başında "On 3 Dec ", "On 4 Dec "
ya da "On 5 Dec " var. 179, iki işin birleşimidir (4 Aralık'taki merge'ler ve opentelemetry CI hatası).

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-03 | P07 | S2 | 2.5 | Built anchor.report to measure O1 and the chain part of O6 from the anchor database, with nine tests | https://github.com/aozcan4482/noteproof/pull/113 | evet (175) |
| 2026-12-03 | P09 | S2 | 0.5 | Ran the O1 and O6 report against the signet node and checked it on the anchored nights | https://github.com/aozcan4482/noteproof/pull/113 | evet (176) |

### 4 Aralık

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-04 | P12 | S2 | 1.5 | Moved the daily timestamp job from cron to launchd so a night missed in sleep runs on wake, and tested it | https://github.com/aozcan4482/noteproof/pull/125 | evet (177) |
| 2026-12-04 | P10 | - | 1 | Reviewed the upload message fixes, the proof page accessibility fix and the search answer pull requests | https://github.com/aozcan4482/noteproof/pull/130 | evet (178) |
| 2026-12-04 | P10 | - | 1.25 | Merged three approved pull requests and traced the failing CI runs to opentelemetry-api 1.46.0, fixed by 1.46.1 | https://github.com/aozcan4482/noteproof/pull/136 | evet (179) |

### 5 Aralık

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-05 | P10 | - | 0.75 | Merged seven approved pull requests in order, including rule set 3.4, search answers and the accessibility fix | https://github.com/aozcan4482/noteproof/pull/130 | evet (180) |
| 2026-12-05 | P10 | - | 1 | Tagged release v0.9.0 and wrote its release note with the phase 3 gate status and the known gaps | https://github.com/aozcan4482/noteproof/commit/b2ff107cd0deaa1feb5a679f41c1614c27ae253a | evet (181) |
| 2026-12-05 | P12 | S3 | 2 | Set up the pilot server on my Mac with Turkish OCR, the Groq model, the register service and a Cloudflare tunnel | - | evet (182) |
| 2026-12-05 | P09 | S3 | 0.5 | Tested suggestions on the pilot server and traced empty answers to the model spending all tokens on reasoning | - | evet (183) |
| 2026-12-05 | P10 | - | 0.75 | Reviewed and merged the preview test fix, approved work-log PR 144 and merged three approved pull requests | https://github.com/aozcan4482/noteproof/pull/135 | evet (184) |

### 6 Aralık

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-06 | P10 | - | 1.5 | Merged nine approved pull requests, including rule set 3.5, the regtest flow and the 405 fix, and reviewed the note revision pull request | https://github.com/aozcan4482/noteproof/pull/156 | evet (205) |
| 2026-12-06 | P12 | S2 | 1.5 | Kept the pilot server running and checked the first pilot night: 26 notes anchored in one signet transaction | - | evet (206) |

### 7 Aralık

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-07 | P12 | S2 | 1.5 | Kept the pilot server up through four tunnel address changes and checked the second pilot night: 5 acceptance notes anchored | - | evet (207) |
| 2026-12-07 | P09 | S6 | 2 | Checked the S4, S5 and S6 acceptance notes on the pilot server and posted their hashes, proof status and the O1 and O6 values to the acceptance pull request | https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7494779457 | evet (208) |

### 8 Aralık

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-08 | P10 | - | 1.5 | Merged six approved pull requests in order, approved two work-log pull requests and re-reviewed the note revision pull request against main | https://github.com/aozcan4482/noteproof/pull/157#issuecomment-7514619740 | evet (209) |
| 2026-12-08 | P12 | S2 | 1 | Recorded the launchd nights of 4 to 8 Dec and the real wake-from-sleep run, and closed the three-night acceptance of the daily job | https://github.com/aozcan4482/noteproof/pull/183 | evet (210) |
| 2026-12-08 | P09 | S2 | 1 | Ran anchor.report and register.report after the last night and posted the final O1, O2 and O6 values to the acceptance pull request | https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7530380254 | evet (211) |

### 9 Aralık

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-09 | P10 | - | 2 | Reviewed and merged the removal pull request, the tagger cache, the survey design and three final reports after testing each against main | https://github.com/aozcan4482/noteproof/pull/157 | evet (212) |
| 2026-12-10 | P09 | - | 1 | On 9 Dec reviewed the evaluation report against the anchor.report and register.report results, approved and merged it, and merged the tagger measurement note | https://github.com/aozcan4482/noteproof/pull/180 | evet (238) |
| 2026-12-10 | P10 | - | 1 | On 9 Dec released v1.0.0 from main after CI passed, with a release note listing the delivered stories, the O1 to O6 results and the known gaps, and closed BRK-9 | https://github.com/aozcan4482/noteproof/releases/tag/v1.0.0 | evet (239) |
| 2026-12-10 | P09 | - | 0.75 | On 9 and 10 Dec reviewed and approved the work-log pull requests 190, 194, 196 and 198, merged the steward check and the O3 update, and aligned O3 in the v1.0.0 release note | https://github.com/aozcan4482/noteproof/pull/197 | evet (240) |

## `anchor/` dosya rehberi

`BURAK_ILERLEME.md`'den taşındı (K-009, BRK-0). O dosya 10–12 Kasım'da eski `burak` branch'inde tutuluyordu
ve `main`'e girmedi. Rehber, `anchor/`'ın `main`'e girdiği 2026-11-25 hâlini anlatır; varsayılan yolların `data/`
altına taşınması BRK-4'te yapılacak.

Okuma sırası önerisi: `merkle.py` → `opreturn.py` → `store.py` → `daily.py` → `proof.py` → `rpc.py`.

#### `anchor/` — Bitcoin timestamp servisi (benim modülüm)

| Dosya | Ne yapıyor |
| --- | --- |
| `anchor/__init__.py` | Paketin genel açıklaması: 5 adımlık akış ve hangi adımın hangi dosyada olduğu. |
| `anchor/merkle.py` | Merkle tree. Not hash'lerinden 32 byte'lık kökü hesaplar, her not için Merkle path üretir ve path'i doğrular (`build_tree`, `verify_path`). Yaprak için `0x00`, iç düğüm için `0x01` öneki kullanılır; tek kalan düğüm kopyalanmaz, yukarı taşınır. |
| `anchor/opreturn.py` | OP_RETURN çıktısı. Kökü `6a 20 <32 byte>` scriptine çevirir ve bir işlemin yalnızca 32 byte'lık kök taşıyıp taşımadığını kontrol eder (KVKK kuralı). |
| `anchor/store.py` | SQLite kuyruğu. **Arda'nın kayıt servisiyle sözleşme burada:** `Store.enqueue(note_hash_hex)`. Ayrıca batch kayıtları (kök, txid, blok, durum: `built → broadcast → confirmed`) tutulur. |
| `anchor/rpc.py` | Bitcoin Core JSON-RPC istemcisi (bitcoin-cli'nin Python karşılığı). Ayarlar ortam değişkenlerinden okunur: `NOTEPROOF_RPC_URL`, `NOTEPROOF_RPC_USER`, `NOTEPROOF_RPC_PASSWORD`, `NOTEPROOF_RPC_WALLET`. |
| `anchor/daily.py` | Günlük iş (proposal aktivite modeli B, adım 10–13): kuyruğu topla, ağacı kur, işlemi gönder, onay bekle, 6 blokta onay yoksa `bumpfee`, proof dosyalarını yaz. Mainnet'te çalışmayı reddeder. Yarıda kalan batch'leri bir sonraki çalışmada tamamlar. Çalıştırma: `python -m anchor.daily --db noteproof.sqlite --out proofs/` |
| `anchor/proof.py` | Proof dosyası (JSON-LD): `noteHash`, `merklePath`, `merkleRoot`, `txid`, `blockHeight`, `blockHash`, `blockTime`. `verify_offline` dosya + proof ile internetsiz kontrol yapar, `verify_on_chain` ise kökün gerçekten o işlemin OP_RETURN'ünde olduğunu node'dan kontrol eder. |

#### `tests/anchor/` — testler

| Dosya | Ne test ediyor |
| --- | --- |
| `test_merkle.py` | 1–101 not için her path'in doğrulandığını; yanlış not, bozulmuş path, yanlış kök ve "iç düğümü yaprak gibi gösterme" saldırısının reddedildiğini. |
| `test_opreturn.py` | Yalnızca 32 byte'lık kökün kabul edildiğini, başka bütün OP_RETURN biçimlerinin reddedildiğini. |
| `test_daily.py` | Sahte node ile bütün akış: 40 not → tek işlem; her proof geçerli; tek karakteri değişen dosya "kayıtlı dosya değil"; boş kuyruk; aynı hash iki kez kuyruğa girmez; mainnet reddi; 6 blok sonra fee bump; yarıda kalan batch'in tamamlanması. |
| `fake_rpc.py` | Testler için sahte Bitcoin node'u (bitcoind olmadan akışı denemek için). |
| `test_regtest.py` | Gerçek `bitcoind -regtest` ile 40 not testi. bitcoind kurulu değilse otomatik atlanır. |

#### Kök dizin

| Dosya | Ne yapıyor |
| --- | --- |
| `pyproject.toml` | Proje tanımı ve pytest ayarları. Ek bağımlılık yok, yalnızca standart kütüphane kullanılıyor. |
| `.gitignore` | `__pycache__`, `*.sqlite`, `proofs/` gibi çalışma çıktılarını repoya sokmaz. |

Testleri çalıştırmak için: `python -m pytest -q`

### Eski günlükten tamamlananlar (10–12 Kasım)

- 2026-11-10: Repo klonlandı, proposal okundu, görevler çıkarıldı; `burak` branch'i açıldı.
- 2026-11-12: `anchor/` paketi (merkle, opreturn, store, rpc, daily, proof) ve testleri yazıldı.
- 2026-11-12: Bitcoin Core v32.1.0 kuruldu; gerçek regtest testi geçti (40 not → tek işlem, 40 proof doğrulandı).

Bu işler 2026-11-25'te PR #3 (`16aeaaf`) ile `main`'e girdi.
