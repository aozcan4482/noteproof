# Work log taslakları ve devir notu — Aysu (`aysu`)

Bu dosyayı yalnızca Aysu düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilen work log kayıtlarının
taslağıdır.

## Durum (2026-12-04, akşam)

Biten (main'de): AYS-R1 ve AYS-R2 (#30) · AYS-1 (#32) · AYS-2 (#33, KVKK eki #51) · AYS-3 (#34, #78; rıza
metnine kısa özet #96) · AYS-5 (#85: deneme oturumu, 29 Kasım akşamı 3 öğrenci) · Gönüllü kaydı (#103) ·
Pilot dersleri sözlükte (Eylem, #84) · #68 kılavuz incelemesi onaylandı ve merge edildi
Sürüyor: AYS-6 pilot. 1 Aralık'ta 12 öğrenci anonim formla kaydoldu (4. sınıf 10, 3. sınıf 2); yükleme
gününe uygun 9, arama yapabilecek 12 kişi. Yükleme 5–6 Aralık, arama ve O4 ölçümleri 7–9 Aralık ·
AYS-4: Erdener'in PR'larının incelemesi (#117, #123, #124, #129, #130 bekliyor; #129'da başka onay yok)
Deneme bulguları: #86–#95'ten sekizi kapandı (Erdener #108, Emine #95); #88 #96 ile kapandı; açık: #87
gizlilik seçeneği (Arda)
Beklediklerim: `v0.9.0` (Burak, teslimi 4 Aralık; henüz etiket yok). Pilot yüklemesi hangi sürüm ve adresle
yapılacak, Burak ve Arda ile netleşecek
Sıradaki adım: Gönüllülerle yükleme ve arama günlerini kesinleştirmek, yükleme yapacaklara kaç not
yükleyeceklerini sormak; ölçüm konu listesini yüklenen notlara göre yazmak; AYS-7 (10 Aralık)
Açık sorular: Öğrencilerin yükleme istekleri (Word, 25 MB, kendi notunu silme düğmesi, ses kaydı) Arda'da
(`docs/pilot/upload-rules.md` bölüm 6) · Kabul senaryolarındaki açık noktalar (S2, S4, S7) Arda ve Emine'de ·
Değerlendirme seti için 9 not Emine'ye verilecek

## Work log taslakları

| Tarih | Process | Story | Saat | Açıklama | Kanıt | Workbench'e girildi |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-11-27 | P03 | S1 | 0.75 | Wrote acceptance scenarios for stories S1 to S7 with the fixed criteria, manual steps and result tables | https://github.com/aozcan4482/noteproof/pull/32 | evet (#36) |
| 2026-11-27 | P02 | S1 | 0.5 | Drafted the upload rules and asked eight 3rd- and 4th-year students about them | https://github.com/aozcan4482/noteproof/pull/33 | evet (#37) |
| 2026-11-27 | P11 | - | 0.25 | Drafted the pilot plan with the O4 measurement protocol, the consent text and the feedback form | https://github.com/aozcan4482/noteproof/pull/34 | evet (#38) |
| 2026-11-27 | P02 | S1 | 0.5 | Recounted the survey from the Google Forms export and checked the baselines of objectives O1 to O6 against it | https://github.com/aozcan4482/noteproof/pull/30 | evet (#56) |
| 2026-11-28 | P09 | - | 1 | Reviewed the rule set move against version 2.3 and the work-log pull requests 36 and 52 and left review notes | https://github.com/aozcan4482/noteproof/pull/31 | evet (#59) |
| 2026-11-28 | P11 | S5 | 1 | Set up GitHub Desktop and the repository and checked the web pages on mock data for the review of web pull requests | https://github.com/aozcan4482/noteproof/pull/13 | evet (#60) |
| 2026-11-28 | P09 | - | 0.25 | Recorded work-log entries 36 to 38 and 56 to 58 and opened and merged the work-log pull request | https://github.com/aozcan4482/noteproof/pull/37 | evet (#61) |
| 2026-11-28 | P02 | S1 | 0.5 | Added the cross-border transfer of note text to the upload rules and the pilot consent text after the quality review | https://github.com/aozcan4482/noteproof/pull/51 | evet (#62) |
| 2026-11-28 | P11 | - | 1 | Applied the quality review and the team lead's approval to the pilot plan: protocol columns, topic list rules, consent text and data rules | https://github.com/aozcan4482/noteproof/pull/34 | evet (#100) |
| 2026-11-29 | P09 | S5 | 1 | Reviewed the user guide and the accessibility changes of the web pages and asked for the KVKK, visibility and removal points in the guide | https://github.com/aozcan4482/noteproof/pull/68 | evet (#101) |
| 2026-11-29 | P11 | - | 1 | Prepared the pilot course list with sources and bilingual topics from five syllabi for the vocabulary | https://github.com/aozcan4482/noteproof/pull/78 | evet (#102) |
| 2026-11-29 | P09 | - | 0.25 | Wrote the work-log draft and handover note with the session status and every recorded entry | https://github.com/aozcan4482/noteproof/pull/76 | evet (#103) |
| 2026-11-29 ve 30 | P11 | - | 2.5 | Prepared the dry-run questions and project intro, ran the dry run with three students (29 Nov evening), collected the session notes and coordinated the environment check with Arda | https://github.com/aozcan4482/noteproof/pull/85 | evet (#107) |
| 2026-11-30 | P11 | - | 1 | Wrote the dry-run report with the three sessions and ten findings | https://github.com/aozcan4482/noteproof/pull/85 | evet (#108) |
| 2026-11-30 | P11 | - | 0.25 | Opened ten issues for the dry-run findings (#86-#95) with feedback and story labels | https://github.com/aozcan4482/noteproof/issues/86 | evet (#109) |
| 2026-11-30 | P11 | - | 0.25 | Added a four-point summary to the top of the pilot consent text (issue #88) | https://github.com/aozcan4482/noteproof/pull/96 | evet (#110) |
| 2026-12-01 | P11 | - | 1.5 | On 1 Dec built the anonymous pilot sign-up form with the consent text, reached twelve 3rd- and 4th-year students and checked their registrations | https://github.com/aozcan4482/noteproof/pull/103 | evet (#113) |
| 2026-12-02 | P09 | - | 0.5 | On 2 Dec re-reviewed the user guide after the fix and approved it: the KVKK, visibility and removal points match the consent text | https://github.com/aozcan4482/noteproof/pull/68 | evet (#114) |

Düzeltme kayıtları: #57 (#2 için) ve #58 (#4 için) girildi. Eski #2 ve #4 kayıtlarının çıktısı repoya hiç girmemişti; iş yeniden yapılıp #56 ile kaydedildi.
