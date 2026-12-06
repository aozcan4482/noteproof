# Final teslim taslağı: proposal'ın "Delivery and evidence" bölümü (ARD-9)

Görev: ARD-9 · Sahip: arda · İnceleyen: burak · Kural seti sürüm 3.4 (3.5: #153)
Durum: taslak, 6 Aralık 2026. Son hâli 9 Aralık 18:00'de Workbench'e girilir (K-012).

Bu belge, Workbench'te **Submission stage: Final** seçildiğinde dolması gereken alanların taslağıdır. Değerler
İngilizce yazılır (proposal metni, `03` bölüm 1), çünkü olduğu gibi Workbench'e yapıştırılacak. Eksik bir değer
**kimden ve ne zamana kadar** beklendiğiyle işaretlidir. Workbench'te final aşamasında puanlanan ölçütler
(proposal aracının kendi kuralları):

| Ölçüt (Workbench) | Puan | Bu belgede |
| --- | --- | --- |
| Every story has a delivery status and evidence | 3 | Bölüm 1 |
| At least 60% of the stories delivered | 3 | Bölüm 1 |
| Every objective has its achieved value and how it was measured | 3 | Bölüm 2 |
| A tagged release in the repository | 2 | Bölüm 3 |
| Test results reported with a report link | 2 | Bölüm 3 |
| Validated with end users; lessons learned written (80 words or more) | 2 | Bölüm 4 |

Kanıt linkleri `main`'deki dosyalara gider; 9 Aralık'ta gerekirse `v1.0.0` etiketine çevrilir.

## 1. Story teslim durumları (`storyDelivery`)

Durum değerleri: `delivered`, `partial`, `not`. Aşağıdaki durumlar otomatik testlere göre önerilmiştir; son karar
pilottaki kabul denemesidir (Aysu, AYS-7; `docs/acceptance/S1.md`–`S7.md`). Bir story pilotta kalırsa durumu
`partial` yapılır ve nota nedeni yazılır.

| Story | Önerilen durum | Evidence (link) | Note (İngilizce, Workbench'e) |
| --- | --- | --- | --- |
| S1 | delivered | `tests/register/test_integration_regtest.py` (#156) | Upload gives the SHA-256 hash and registration time; after the daily timestamp the note links to a signet transaction (end to end on a real regtest node in CI) |
| S2 | delivered | `docs/ops/signet.md` (#67) · `tests/anchor/test_regtest.py` | One signet transaction per day carries the Merkle root (first real anchor in block 332973); 40 notes share one regtest transaction, each with its own Merkle path |
| S3 | delivered | `tests/register/test_register.py` · `tests/tagger/test_suggest.py` | The tagger suggests the course and vocabulary topics; nothing is saved until the author confirms |
| S4 | delivered | `tests/register/test_register.py::test_s4_*` · `tests/shapes/test_validate.py` | A topic outside the vocabulary fails the SHACL shapes; the note is rejected and nothing is stored |
| S5 | delivered | `tests/search/test_search.py` · `tests/register/test_read.py` | Searching a topic also returns notes on its narrower topics, with author and date |
| S6 | delivered | `docs/reports/copywarn.md` · `tests/register/test_register.py::test_s6_*` | A near-identical note by another student is marked as a possible copy and linked to the earlier note's proof (20 of 20 planted copies caught) |
| S7 | delivered | `tests/web/` · `tests/anchor/test_vectors.py` · K-008 | The proof page recomputes the hash, walks the Merkle path and reads the block from a public signet API with the archive server off |

Öneriyle teslim oranı 7/7 = %100 (eşik %60).

## 2. Objective değerleri (`objectiveResults`)

| Obj. | Hedef | Ölçüm (nasıl) | Bugünkü değer | Pilot değeri: kimden, ne zaman | Evidence |
| --- | --- | --- | --- | --- | --- |
| O1 | %100 | `python -m anchor.report` (#113): Merkle path onaylı bir signet işlemine karşı, kayıttan sonraki 24 saat içinde | — | Burak, 8 Aralık (6 Aralık notlarının kanıtı 7 Aralık'ta hazır) | `anchor/report.py` + çıktı dosyası |
| O2 | %100 | `python -m register.report` (bu PR): her pilot notu `validate_note` ile yeniden denetlenir | Testlerde %100 | Arda, 8 Aralık akşamı (`--since 2026-12-05`) | `register/report.py` + çıktı dosyası |
| O3 | ≥ %80 | `evalset/run_tagger.py` (Aleyna): yazarın düzeltmeden onayladığı önerilen konuların oranı | 27 notta %79,3 (`main`); iki adımlı istemle (#126) 27 notta %89–%93 | Aleyna, 60 notla, 8 Aralık | `docs/analysis/aleyna-prompt-v1.md` |
| O4 | 15 dk → ≤ 2 dk | Pilot: 20 arama kronometreyle (Aysu, AYS-6) | — | Aysu, 8 Aralık | `docs/pilot/` sonuç belgesi |
| O5 | ≥ %90 | Kopya uyarısı ölçümü, CI'da (Emine) | **20/20 = %100**, 0 yanlış alarm | Emine; 60 notla tekrar | `docs/reports/copywarn.md` |
| O6 | 0 | Zincir: `anchor.report` (32 byte dışı veri taşıyan OP_RETURN) + etiket: `register.report` (onaylanmamış kayıtlı etiket) | Testlerde 0 + 0 | Burak (zincir) ve Arda (etiket), 8 Aralık | iki çıktı dosyası |

Workbench'e girilecek `achieved` metni şu kalıpla yazılır (örnek, değerler pilottan gelince):

```
O2  "<k> of <n> pilot notes conform to the shapes (<p>%), re-validated with register.report on <date>"
O6  "0 OP_RETURN outputs with data beyond the 32-byte root (anchor.report) + 0 unconfirmed stored tags (register.report)"
```

## 3. Testler ve sürüm

| Alan | Değer | Kimden |
| --- | --- | --- |
| `testsRun` / `testsPassed` | 9 Aralık öğlen `main`'in son CI çalışması (bugün: 600 passed, 0 skipped; 45 tarayıcı testi) | Emine, test raporunun son hâli |
| `testReport` | `https://github.com/aozcan4482/noteproof/blob/main/docs/reports/test-report.md` | Emine (EMN-6) |
| `release` | `https://github.com/aozcan4482/noteproof/releases/tag/v1.0.0` (bugün `v0.3.0` ve `v0.9.0` var) | Burak, 9 Aralık 18:00 |

## 4. Son kullanıcılarla doğrulama ve lessons learned

`validations` (grup, tarih, bulgular). Kişisel veri yok; katılımcılar kodla anılır.

| Group | Date | Findings (İngilizce) | Kaynak |
| --- | --- | --- | --- |
| 3rd- and 4th-year students (dry run, 3 students) | 2026-11-29 | Ten findings on the app, the guide and the consent text, each a GitHub issue (#86–#95), before the pilot | `docs/pilot/dry-run.md` (Aysu) |
| Pilot volunteers | 2026-12-05 to 2026-12-08 | Aysu doldurur: yükleme, arama, kanıt kontrolü; O4 süreleri; geri bildirim formu | AYS-6, AYS-7 |

`lessons` (en az 80 kelime, İngilizce): Aysu yazar (`05` bölüm 3), ekip 9 Aralık 12:00'ye kadar okur.

## 5. 9 Aralık için sıra (Arda)

1. 8 Aralık akşamı: `python -m register.report --since 2026-12-05 --out <dosya>`; sonucu Emine'ye (O2, O6 etiket).
2. 9 Aralık 12:00: Aysu (kabul, doğrulama, lessons), Emine (test raporu, objective değerleri), Burak (O1, O6
   zincir) girdilerinin gelip gelmediğini kontrol et; eksik varsa ekip grubuna yaz.
3. 9 Aralık 18:00'den önce: güncel `main`'i çek, Workbench'te `proposal/proposal.json`'ı aç, **Submission stage:
   Final**, bölüm 1–4'ü gir, kaydet; `log/...` gibi kısa bir PR ile `main`'e (yalnızca `proposal/`).
4. Burak `v1.0.0`'ı atınca `release` linkinin açıldığını kontrol et.
