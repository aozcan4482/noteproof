# Work log taslakları ve devir notu — Burak (`burak`)

Bu dosyayı yalnızca Burak düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilecek work log kayıtlarının
taslağıdır.

## Durum (2026-11-29)

Kural seti: 3.2
Biten (main'de): BRK-R1 (#2) · BRK-R2 (#5) · BRK-0 (#8) · BRK-2 (#18) · BRK-4 (#35) · BRK-1 (#14; "Require status checks" ile `test` zorunlu, 29 Kas) · BRK-3 (#20; tarayıcı tarafı Erdener'in #59'u)
PR'da: BRK-5 — signet'te ilk gerçek timestamp (branch: `feature/S2-first-signet-anchor`)
Sürüyor: —
Beklediklerim: Arda — `v0.3.0` kararı (BRK-9) · Aleyna — tagger-eval'de 429 için bekleme (#60 ile aynı anda tek ölçüm çalışıyor)
Sıradaki adım: BRK-6 — K-008: public signet API adaylarının (mempool.space, blockstream.info) CORS'unu ve bu PR'daki gerçek proof'la `web/js/chain.js`'i doğrula, adresleri Erdener'e bildir
Açık sorular: `v0.3.0` ertelensin mi? · Commit yazar e-postasında öğrenci numarası var (03 bölüm 9)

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
| 2026-11-28 | P10 | - | 1 | Added httpx to the dev dependencies, scoped the regtest check to its file and added the rule set paths to CODEOWNERS | https://github.com/aozcan4482/noteproof/pull/43 | hayır |
| 2026-11-28 | P10 | S1 | 1.5 | Reviewed the register pull requests 41, 44, 48 and 49 by running their tests and API checks with main and merged them | https://github.com/aozcan4482/noteproof/pull/49 | hayır |
| 2026-11-28 | P10 | S3 | 0.5 | Added the tagger measurement job to CI and the register package to the package list | https://github.com/aozcan4482/noteproof/pull/50 | hayır |
| 2026-11-28 | P10 | S3 | 0.5 | Limited the tagger measurement in CI to one run at a time after two parallel runs hit the Groq rate limit | https://github.com/aozcan4482/noteproof/pull/60 | hayır |
| 2026-11-29 | P10 | S5 | 1.5 | Reviewed the search, upload and proof-page pull requests with the open pull requests merged together and merged five of them in order | https://github.com/aozcan4482/noteproof/pull/66 | hayır |
| 2026-11-29 | P12 | S2 | 2 | Anchored the first real daily Merkle root of three test notes on signet and verified their proofs offline and on chain | https://github.com/aozcan4482/noteproof/pull/67 | hayır |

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
