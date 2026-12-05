# Test raporu (EMN-6)

Görev: EMN-6 · Sahip: emine (Quality Lead, P09 Verification) · Kural seti sürüm 3.3
Sürüm: 4 Aralık teslimi (3 Aralık akşamı `main`) · Güncelleme: 10 Aralık (pilot ve 60 not sonrası)

Bu rapor, proposal'daki yedi story'nin kabul ölçütlerinin hangi otomatik testlerle denetlendiğini, CI'daki
son sonucu ve Definition of Done'ın durumunu kaydeder. Başlangıç noktası `docs/reports/test-plan.md`'dir
(EMN-R2, 25–26 Kasım); oradaki "Missing" ve "Partial" satırlarının hepsi bu sürümde kapandı.

## 1. Son sonuç

| | |
| --- | --- |
| `main` | `71db749` (#118 merge'ü, 3 Aralık 2026) |
| CI: genel testler | [ci #396, `test` işi](https://github.com/aozcan4482/noteproof/actions/runs/47123819325/job/144314626286): **başarılı**. Python: **507 passed, 0 skipped, 1 xfailed**. Tarayıcı testleri (`node --test tests/web`, 45 test): başarılı. Regtest testi CI'da gerçek `bitcoind` ile koşuyor ve atlanmadığı ayrıca denetleniyor |
| CI: kopya uyarısı | [copywarn #37](https://github.com/aozcan4482/noteproof/actions/runs/47123800591): **başarılı**; 20/20 planted copy yakalandı (O5) |
| Yerel (Windows, Python 3.13) | 500 passed, 7 skipped, 1 xfailed. Atlananlar yalnızca makinede kurulu olmayan araçlar: `bitcoind` (1), Tesseract (6). CI'da ikisi de kurulu |
| Beklenen hata (xfail) | `tests/search/test_search.py::test_api_search_wrong_method_is_405`: yeni FastAPI sürümünde bilinen yol + yanlış metot 404 dönüyor. Kullanıcıyı etkilemiyor; sahibi Arda |

Klasöre göre test sayısı (Python): `register` 101 · `copywarn` 108 · `tagger` 66 · `anchor` 63 · `core` 62 ·
`ontology` 52 · `search` 26 · `shapes` 18 · `e2e` 10 · `web` 2 (Python) + 45 (JavaScript).

## 2. Story başına testler

Her story'nin kabul ölçütü en az bir testle denetleniyor ve testin adında story numarası var (`03` bölüm 8).
Uçtan uca testler (`tests/e2e/`, EMN-4) gerçek kayıt servisini, kopya uyarısını, kuyruğu, günlük işi, proof
eşitlemeyi ve aramayı birlikte çalıştırır; yalnızca dil modeli (FakeLLM) ve Bitcoin node'u (FakeRPC) sahtedir.

| Story | Proposal test case | Testler (dosya::test) | Durum |
| --- | --- | --- | --- |
| S1 Yükle ve proof al | Not yükle; hash, kayıt zamanı ve timestamp'ten sonra proof | `e2e/test_e2e.py::test_s1_s2_s7_upload_timestamp_and_verify_the_proof` · `register/test_register.py::test_s1_acceptance_register_gives_hash_time_and_pending_proof` · `e2e/test_e2e.py::test_s1_note_without_confirmation_is_not_registered_or_anchored` · `core/test_hashing.py::test_s1_one_changed_character_gives_a_different_hash` | Covered |
| S2 Günde tek işlem | 40 not kaydet, regtest'te günlük timestamp, her Merkle yolunu işleme karşı doğrula | `anchor/test_regtest.py::test_40_notes_anchored_on_regtest` (CI'da gerçek `bitcoind`) · `anchor/test_daily.py::test_40_notes_one_transaction_and_valid_proofs` · `e2e/test_e2e.py::test_s2_notes_of_one_day_share_a_single_transaction` | Covered |
| S3 AI ders ve konu önerir | 60 notu yükle, önerilen konuları bilinenlerle karşılaştır | `tagger/test_suggest.py::test_s3_acceptance_transaction_fee_note_suggests_sen0401_and_transaction_fees` · `test_s3_ids_not_in_vocabulary_never_reach_the_output` · `register/test_preview.py::test_s3_acceptance_*` · `e2e/test_e2e.py::test_s3_suggestion_contains_only_vocabulary_ids`. Ölçüm: `evalset/run_tagger.py` (CI `tagger-eval` işi) | Covered (test); O3 ölçümü bölüm 4 |
| S4 Bilinmeyen konu reddedilir | Sözlükte olmayan konuyla onayla, ret bekle | `shapes/test_validate.py::test_s4_acceptance_rejects_topic_not_in_vocabulary` · `register/test_register.py::test_s4_acceptance_topic_not_in_vocabulary_is_rejected_and_nothing_saved` · `e2e/test_e2e.py::test_s4_topic_not_in_vocabulary_is_rejected_and_never_anchored` | Covered |
| S5 Arama alt konuları bulur | "İşlemler" ara, alt konulardaki notları bekle | `search/test_search.py::test_s5_acceptance_topic_search_finds_notes_on_narrower_topics` · `ontology/test_ontology_vocab.py::test_s5_acceptance_*` · `e2e/test_e2e.py::test_s5_search_by_topic_finds_notes_of_narrower_topics` | Covered |
| S6 Olası kopya uyarısı | 20 planted copy yükle, kaçının işaretlendiğini say | `copywarn/test_checker.py::test_s6_acceptance_nearly_identical_note_is_linked_to_earlier_proof` · `register/test_register.py::test_s6_acceptance_near_copy_of_earlier_note_is_marked_and_linked` · `e2e/test_e2e.py::test_s6_possible_copy_is_linked_to_the_earlier_proof` · `test_s6_own_earlier_note_is_not_a_copy` · `test_s6_s7_restart_keeps_copy_pool_and_proofs`. Ölçüm: `evalset/run_copywarn.py` (CI `copywarn`) | Covered; O5 bölüm 4 |
| S7 Arşiv olmadan proof kontrolü | Arşivin sunucusu kapalıyken not dosyasını proof sayfasında doğrula | `anchor/test_vectors.py::test_s7_*` (9 test, ortak vektörler) · `tests/web/verify.test.mjs`, `chain.test.mjs` (tarayıcı doğrulayıcısı aynı vektörlerle) · `register/test_sync.py::test_s7_acceptance_synced_proof_makes_the_note_proven` · `e2e/test_e2e.py::test_s7_file_with_one_changed_character_is_not_the_registered_file` | Covered (otomatik); elle kabul: AYS-1 senaryosu, pilotta |

## 3. Zorunlu ret senaryoları (`01` bölüm 7)

| Senaryo | Testler | Durum |
| --- | --- | --- |
| Timestamp'ten sonra tek karakteri değişen dosya → "kayıtlı dosya değil" | `e2e/test_e2e.py::test_s7_file_with_one_changed_character_is_not_the_registered_file` · `anchor/test_vectors.py::test_s7_rejection_changed_sample_note_is_not_the_registered_file` · `anchor/test_daily.py::test_changed_file_is_not_the_registered_file` · tarayıcıda `tests/web/verify.test.mjs` | Covered |
| Sözlükte olmayan konu → not reddedilir | `e2e/test_e2e.py::test_s4_topic_not_in_vocabulary_is_rejected_and_never_anchored` · `register/test_register.py::test_s4_*` · `shapes/test_validate.py::test_s4_*` | Covered |

## 4. Definition of Done

| Ölçüt | Proposal'daki kontrol | Bugün | Durum |
| --- | --- | --- | --- |
| 1. Bütün testler CI'da geçer | Her push'ta GitHub Actions, timestamp testleri için regtest node'u | `ci.yml` her push ve PR'da Python + tarayıcı testlerini çalıştırıyor; regtest testi gerçek `bitcoind` ile, atlanırsa CI kırmızı | **Tamam** |
| 2. Notlar shape'lere uyar | Kayıt servisinin testlerinde pySHACL | `register/test_register.py::test_registered_note_conforms_to_the_shapes`; her kayıtta SHACL denetimi, ihlalde 422 ve kayıt yok | **Tamam** |
| 3. Zincire yalnızca 32 byte'lık kök gider | Test çalışmasındaki bütün OP_RETURN çıktılarını çözen test | `anchor/test_daily.py::test_only_32_byte_roots_reach_the_chain`, `anchor/test_opreturn.py`; signet'te gerçek işlem (#67): tek OP_RETURN, 32 byte | **Tamam** |
| 4. Tagger ve kopya uyarısı hedefleri tutar | 60 notluk değerlendirme seti, CI'da | Kopya uyarısı: 20/20 (hedef ≥ %90), 0 yanlış alarm (`docs/reports/copywarn.md`). Tagger: 27 notta O3 %79,3 (hedef %80; `docs/analysis/aleyna-prompt-v1.md`). Set 45/60 (#119) | **Kısmen**: set 60 nota çıkmadı; O3 bir konu farkla altında |

## 5. Ek ölçümler

| Ölçüm | Sonuç | Kaynak |
| --- | --- | --- |
| Performans, 500 notluk arşiv | Önizleme 0,05 s, en yavaş arama 0,11 s (sınır 3 s); dil modeli hariç | `docs/reports/performance.md` (EMN-5) |
| Benzerlik yöntemleri | Mevcut yöntem iki sette de 20/20, en geniş ayrım payı; K-002 değişmedi | `docs/analysis/emine-similarity-methods.md` (EMN-R1) |
| Telefonda hız (Chrome telefon taklidi: 360 px, Slow 4G, 4x yavaş işlemci; 27 not) | Arama ortanca 0,67 s, en kötü 0,69 s. Kanıt kontrolü ilk denemede 0,56 s, signet zincir kontrolü dahil 1,54 s (sınır 3 s) | `docs/analysis/erdener-hiz-olcumu.md` (ERD-6, #117) |
| Erişilebilirlik (axe-core, WCAG 2.1 A ve AA; 7 ekran, 360 px) | Tek ihlal (kanıt sayfasında başlık sırası) düzeltildi, kalan 0. Klavyeyle odak sırası doğru. Ekran okuyucuyla denenmedi | `docs/analysis/erdener-erisilebilirlik.md` (ERD-6, #123) |

## 6. Açık işler (10 Aralık güncellemesine kadar)

| İş | Sahip | Neden |
| --- | --- | --- |
| Değerlendirme setini 60 nota çıkarmak (şu an 45, #119) | emine (EMN-2), ekipten notlar | DoD 4 |
| Set tamamlanınca planted copy'leri yeniden üretip O5'i yeniden ölçmek | emine (EMN-3) | DoD 4 |
| O3'ü 60 notta ölçmek. İki adımlı istem (#126, incelemede) 27 notta %89 ve %93 verdi | aleyna (ALY-6) | DoD 4, O3 %79,3 (`main`) |
| Pilotta önizleme süresini Groq ile ölçmek | aysu, aleyna | `performance.md` bölüm 4 |
| S7'nin elle kabulü (sunucu kapalıyken proof sayfası) | aysu (AYS-1), pilot | Story kabul senaryosu |
| xfail testi (`405` yerine `404`) | arda | Bilinen FastAPI davranışı |

## 7. Bu rapor nasıl güncellenir

10 Aralık'ta: `main`'deki son CI çalışmasının linki ve sayıları, 60 notluk O3 ve O5 sonuçları, pilottaki elle
kabul sonuçları (AYS-1) bölüm 1, 4 ve 6'ya yazılır. Bir satır yalnızca testi `main`'de ve CI'da yeşilken
"Covered" ya da "Tamam" olur (`05` bölüm 1.1).
