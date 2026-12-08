# Work log taslakları ve devir notu — Aysu (`aysu`)

Bu dosyayı yalnızca Aysu düzenler (K-009). En üstteki "Durum" bölümü her oturumun sonunda güncellenir;
bir sonraki oturum buradan devam eder. Alttaki tablo, Workbench'e girilen work log kayıtlarının
taslağıdır.

## Durum (2026-12-08, akşam)

Biten (main'de): AYS-R1 ve AYS-R2 (#30) · AYS-1 (#32) · AYS-2 (#33, KVKK eki #51) · AYS-3 (#34, #78; rıza
metnine kısa özet #96; Cloudflare ve IP adresi #145, #147) · AYS-4: Erdener'in #117, #123, #129 ve #130 PR'ları
incelendi ve onaylandı · AYS-5 (#85: deneme oturumu, 29 Kasım akşamı 3 öğrenci) · Gönüllü kaydı (#103)
Pilot: 12 gönüllü (12'si de 5 Aralık'ta Cloudflare için yeniden onay verdi) 6 Aralık'ta 24 not yükledi; O4
ölçümü 6 Aralık akşamı 24 aramayla yapıldı (medyan 47,5 sn); G3 7 Aralık'ta 12/12. Pilot bulguları #160–#166
Kabul: S1, S2, S3, S5, S6, S7 geçti; S4-B geçti. 6 Aralık'taki S4-B, S5 ve S6 denemeleri sunucuda kayıt
bırakmadığı için 7 Aralık'ta yeniden yapıldı ve sunucu kayıtlarıyla eşleştirildi (Burak, #137 yorumları)
İncelemede: AYS-6 `docs/pilot/results.md` (#138) ve AYS-7 `docs/pilot/validation.md` (#137); inceleyenler
Emine ve Arda
Beklediklerim: S4-A, sunucunun sözlük dışı konuyu 422 ile reddetmesi (Arda) · O2 `register.report` (Arda) ·
O5'in son değeri (Emine) · O1'in son hâli, `kabul_s6b` 8 Aralık damgasından sonra (Burak) · O3 60 notla (Aleyna;
54 notta %86,9)
Sıradaki adım: 9 Aralık 12:00'ye kadar inceleme yorumlarını düzeltmek, gelen değerleri `validation.md`'ye
yazmak, son log kaydı
Açık sorular: Öğrencilerin yükleme istekleri (Word, 25 MB, kendi notunu silme düğmesi, ses kaydı) Arda'da
(`docs/pilot/upload-rules.md` bölüm 6; #165) · #87 gizlilik seçeneği (Arda)
Ham veri: kronometre kayıtları, form yanıtları ve takma ad eşleşmeleri yalnızca Aysu ve Emine'nin kapalı
klasöründe; 22 Aralık 2026'da silinecek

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
| 2026-12-04 | P09 | - | 1 | On 4 Dec reviewed and approved Erdener's pull requests for the search answer contract, search answers, phone speed measurement and accessibility audit | https://github.com/aozcan4482/noteproof/pull/130 | evet (#164) |
| 2026-12-05 | P11 | - | 3 | Prepared the pilot: checked the pilot setup, built the feedback form and the stopwatch sheet, and added the results and validation skeletons | https://github.com/aozcan4482/noteproof/pull/138 | evet (#165) |
| 2026-12-05 | P11 | - | 2 | Added the Cloudflare tunnel to the consent text, upload rules and sign-up form, got renewed consent from all twelve volunteers, sent the pilot address and reviewed the search answer test | https://github.com/aozcan4482/noteproof/pull/145 | evet (#166) |
| 2026-12-06 | P11 | - | 4 | Ran the acceptance scenarios S3 and S5 and the first parts of S1, S4 and S6 on the pilot server, sorted out the pilot address with Burak, re-sent it to the volunteers and recorded the results in the validation draft | https://github.com/aozcan4482/noteproof/pull/137 | evet (#185) |
| 2026-12-06 | P11 | - | 3 | Ran the O4 search session with twelve volunteers (24 timed searches), summarised the feedback form, wrote the pilot results draft and opened the pilot findings as issues 160 to 166 | https://github.com/aozcan4482/noteproof/pull/138 | evet (#186) |
| 2026-12-07 | P11 | - | 4 | Ran the acceptance scenarios on the pilot server, matched the results with the server records, reran S4-B, S5 and the earlier S6 note with saved screenshots, and had the twelve volunteers check their own proofs | https://github.com/aozcan4482/noteproof/pull/137 | evet (#194) |

Düzeltme kayıtları: #57 (#2 için) ve #58 (#4 için) girildi. Eski #2 ve #4 kayıtlarının çıktısı repoya hiç girmemişti; iş yeniden yapılıp #56 ile kaydedildi.
