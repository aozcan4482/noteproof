# Work log taslakları ve devir notu — Aleyna (`aleyna`)

Bu dosyayı yalnızca Aleyna düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilecek work log kayıtlarının
taslağıdır.

## Durum (2026-12-04)

Biten (main'de): ALY-R1 — #12 · ALY-R2 — #27 · ALY-1 — K-005 (#31) · ALY-2 — #45 · ALY-3 — #17 · ALY-4 — #46 · ALY-5 — #47 (CI adımı Burak, #50 ve #60) · ALY-6 (part) — istem v1, #99 · Steward kontrolü 27 Kas — #15
PR'da: ALY-6 (part) — istem v2, iki adım (önce ders, sonra o dersin konuları), boş yanıtta bir kez yeniden sorma; 27 notta iki ölçüm %89,3 ve %92,6; branch `feature/S3-two-step-prompt` (#126) · Steward kontrolü 4 Ara — #131 (onaylandı)
Beklediklerim: `assert llm.calls == 1` satırı — Arda (`tests/register/test_preview.py`), 04 bölüm 8 isteği; o zamana kadar v2 PR'ı CI'da kırmızı. Emine'nin satırı (`tests/e2e/test_e2e.py`) #133'te düzeltildi (onaylandı) · EMN-2 — main'de 27 not; 9 SEN0414 notum hazır, Emine'ye teslim ediliyor
Sıradaki adım: Dersi bulunamayan SEN0414 notunu incelemek · 013 için Eylem'e bildirim · ALY-7 (önbellek, uzun notu kısaltma; süre ölçüldü: öneri başına 1–2 sn) · 60 notta ölçüm
Açık sorular: Birden çok konuyu ayrıntılı anlatan notlarda manifest'e ikinci konu (Emine; 022'de başladı) · `suggest` boş metinde `ValueError` (`NP-TODO(arda)`) · Özetin "iki cümle" olması kodla denetlenmiyor (Emine'nin #10 notu)
Cevaplanan: Eski kayıt #7 ve #8 → Correction'larda "was not done" (27 Kas) · `log/` branch'leri açık branch sınırına dahil değil (27 Kas) · O3 ölçüsü: üst konu doğru, konusuz not bir yanlış (Emine, #47 ve grup) · Değerlendirme setine SEN0414 notu da olur (Emine, 3 Ara)

## Work log taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-26 | P07 | S3 | 8 | Set up Python 3.12 and Tesseract with Turkish data, then wrote the tag suggestion module, the LLM client interface, FakeLLM and the S3 acceptance tests | https://github.com/aozcan4482/noteproof/pull/10 | evet (kayıt 15, #11) |
| 2026-11-27 | P07 | S3 | 2 | Wrote the text extraction module for PDF, scanned PDF, phone photos and text files with twenty-two synthetic tests | https://github.com/aozcan4482/noteproof/pull/17 | evet (kayıt 16, #21) |
| 2026-11-27 | P09 | S5 | 2 | Reviewed the SKOS vocabulary pull request, ran the tagger tests against it and checked the work log chain | https://github.com/aozcan4482/noteproof/pull/16 | evet (kayıt 17, #21) |
| 2026-11-26 | P06 | S3 | 4 | Wrote three handwritten note pages and compared pypdf and Tesseract on three photos and three PDFs for the text extraction decision | https://github.com/aozcan4482/noteproof/pull/12 | evet (kayıt 63, Correction 64; #54) |
| 2026-11-27 | P05 | S3 | 6 | Tested the vocabulary-limited tagging prompt on three notes with two Groq models and wrote the comparison for the K-005 model decision | https://github.com/aozcan4482/noteproof/pull/27 | evet (kayıt 65, Correction 66; #54) |
| 2026-11-28 | P07 | S3 | 2 | Wrote the Groq client with retries on rate limits, moved the tagger tests to the real vocabulary and wrote the O3 tagger measurement with offline tests | https://github.com/aozcan4482/noteproof/pull/45 | evet (kayıt 67, #54) |
| 2026-12-01 | P07 | S3 | 1 | Changed the tagging prompt to pick the main topic with at most two topics, added the two O3 measure rules and measured the 27 evaluation notes | https://github.com/aozcan4482/noteproof/pull/99 | evet (kayıt 111, #100) |
| 2026-12-03 | P07 | S3 | 1 | Split the tag suggestion into a course step and a topic step, added one retry on empty answers and measured the 27 evaluation notes twice | https://github.com/aozcan4482/noteproof/pull/126 | evet (kayıt 147, #128) |
| 2026-12-03 | P09 | S6 | 0.5 | Reviewed three pull requests on the copy warning by rerunning the planted copies, the method comparison and the 500-note timing locally | https://github.com/aozcan4482/noteproof/pull/115 | evet (kayıt 148, #128) |
| 2026-12-04 | P09 | - | 1 | Checked the work log of three members for the Friday steward check: recomputed the hash chain and compared entries with the drafts | https://github.com/aozcan4482/noteproof/pull/131 | evet (kayıt 149, #132) |

ALY-R1 ve ALY-R2'nin Work + Correction çiftleri 28 Kasım'da 63–66 olarak girildi (#54).
