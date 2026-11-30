# Work log taslakları ve devir notu — Arda (`arda`)

Bu dosyayı yalnızca Arda düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilecek work log kayıtlarının
taslağıdır.

## Durum (2026-11-30)

Kural seti: 3.2
Biten (main'de): ARD-0 (#24) · ARD-1 (#41) · ARD-2 (#44) · ARD-3 (#48)
PR'da: ARD-4 `(done)` işareti ve ARD-5 (branch: `feature/S5-note-endpoints`)
Sürüyor: —
Beklediklerim: —
Sıradaki adım: ARD-6 — açılışta kopya havuzunu grafikten yükleme; `python -m register.sync_proofs` (`data/proofs/` → `timestamped`, `np:hasProof`)
Açık sorular: ARD-R1 ve ARD-R2 bilerek ertelendi (ARD-6'dan sonra) · Değerlendirme seti için 9 kendi notum (Emine, `evalset/README.md`; Faz 3, 4 Aralık) · Yönetici ayarları 30 Kasım'da yapıldı: "Require branches to be up to date" kapalı (test zorunlu), "Automatically delete head branches" açık
Not: 27 Kasım kayıtları 28 Kasım'da geç girildi, açıklamalarda tarih yazıyor (tek seferlik sapma, 04 bölüm 9). 47–55'te Story seçilmedi; sonraki kayıtlarda seçilecek.

## Work log taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-27 | P07 | S1 | 3 | On 27 Nov built the core package with the namespace, IRI builders, SHA-256 hashing, data directory and Oxigraph store, with 62 tests | https://github.com/aozcan4482/noteproof/pull/24 | evet (47) |
| 2026-11-27 | P10 | - | 0.5 | On 27 Nov reviewed and merged the repository setup and general CI pull requests 14 and 18 | https://github.com/aozcan4482/noteproof/pull/18 | evet (48) |
| 2026-11-28 | P07 | S1 | 1.5 | Wrote the register FastAPI app with the health check, the common error format and static web serving, and fixed its CI skip | https://github.com/aozcan4482/noteproof/pull/41 | evet (49) |
| 2026-11-28 | P10 | - | 0.5 | Reviewed and merged pull requests 35, 40 and 43 and approved the copy-warning file headers in 39 | https://github.com/aozcan4482/noteproof/pull/43 | evet (50) |
| 2026-11-28 | P12 | S3 | 0.5 | Set up the Groq account with zero data retention and added the CI language-model key as a repository secret (K-005) | - | evet (51) |
| 2026-11-28 | P07 | S1 | 1 | Added pseudonymous accounts with a one-time token stored only as a hash and the X-NoteProof-Token check | https://github.com/aozcan4482/noteproof/pull/44 | evet (52) |
| 2026-11-28 | P07 | S3 | 1 | Added the note preview endpoint with type and size checks, parallel tag suggestion and copy check, and nothing saved | https://github.com/aozcan4482/noteproof/pull/48 | evet (53) |
| 2026-11-28 | P07 | S4 | 1 | Added note registration with the PROV-O record, SHACL check, queueing for the daily timestamp and rollback on failure | https://github.com/aozcan4482/noteproof/pull/49 | evet (54) |
| 2026-11-28 | P07 | S5 | 1 | Added the read endpoints for the note card, the proof file and the course vocabulary, checked against the web mock responses | - | evet (55) |
