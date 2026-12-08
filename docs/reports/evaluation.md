# Değerlendirme raporu (EMN-7)

Görev: EMN-7 · Sahip: emine (Quality Lead) · İkinci: arda · Kural seti sürüm 3.5
Durum: **taslak, 8 Aralık 2026 akşamı.** O1'in son hâli, O2 ve O6'nın etiket kısmı 9 Aralık sabahı gelince
doldurulur; boş hücreler (—) henüz gelmemiş değerlerdir. Teslim: 9 Aralık 12:00 (K-012).

Bu rapor, proposal'daki altı objective'in (O1–O6) her biri için ulaşılan değeri, nasıl ölçüldüğünü ve ölçüm
komutunu ya da kaynağını tek yerde toplar. Sayılar ilgili üyelerden gelir (`05` bölüm 4: Burak O1 ve O6,
Arda O2 ve O6'nın etiket kısmı, Aleyna O3, Aysu O4, Emine O5). Notların metni ve kişisel veri bu belgede yoktur.

## 1. Özet

| | Objective | Hedef | Ulaşılan | Tuttu mu | Kaynak |
| --- | --- | --- | --- | --- | --- |
| O1 | 24 saat içinde geçerli kanıtı olan not | %100 | **%100 (31/31)**, 7 Aralık; son hâli — | Evet (şimdilik) | `python -m anchor.report` (Burak), #137 |
| O2 | Geçerli ders ve konularla etiketli not | %100 | Testlerde %100; pilot notları — | — | `python -m register.report` (Arda) |
| O3 | Düzeltmeden onaylanan AI konu önerisi | ≥ %80 | **54 notta 53/61 = %86,9** | Evet | `python -m evalset.run_tagger` (Aleyna), #173 |
| O4 | Bir konudaki notu bulma süresi (medyan) | 15 dk → ≤ 2 dk | **47,5 sn** (24 arama, 24/24 bulundu) | Evet, sınırlarıyla (bölüm 3) | `docs/pilot/results.md` (Aysu), #138 |
| O5 | Kopya uyarısının yakaladığı planted copy | ≥ %90 | **20/20 = %100**, 0/60 yanlış alarm | Evet | `python -m evalset.run_copywarn` (Emine), #178 |
| O6 | Zincire ya da kayda sızan veri | 0 | Zincir: **0** (2 işlem); etiket: testlerde 0, pilot — | Evet (zincir) | `anchor.report` (Burak) + `register.report` (Arda) |

## 2. Objective başına

### O1: 24 saat içinde geçerli kanıt (G1)

| | |
| --- | --- |
| Ölçü | Pilot notlarından, yüklendikten sonraki 24 saat içinde Merkle yolu onaylı bir signet işlemine karşı doğrulananların oranı |
| Komut | `python -m anchor.report` (#113): her notun Merkle yolunu kendi işlemine karşı yeniden hesaplar, kayıt ve blok zamanını karşılaştırır |
| Değer (7 Aralık 23:08) | **31/31 = %100**: 6 ve 7 Aralık damgaları; 24 pilot notu ve 7 kabul notu. 6 Aralık'ın 26 notu tek işlemde (blok 334056) |
| Son değer (9 Aralık sabahı) | — (`kabul_s6b` 8 Aralık damgasını bekliyordu) |

O1 sistemin davranışını ölçer: yüklenen her notun günlük damgaya girip girmediğini ve kanıtının doğrulanıp
doğrulanmadığını. Bu yüzden notu kimin yüklediğinden bağımsızdır (bölüm 3).

### O2: Geçerli etiket (G2)

| | |
| --- | --- |
| Ölçü | Onaylı etiketleri shape'lerden geçen pilot notlarının oranı |
| Komut | `python -m register.report --since 2026-12-05` (#158): her pilot notu `validate_note` ile yeniden denetlenir |
| Değer | Testlerde %100: kayıt servisi her onayda SHACL denetimi yapıyor, ihlalde 422 dönüyor ve not kaydedilmiyor (`tests/register/test_register.py::test_registered_note_conforms_to_the_shapes`, `test_s4_*`) |
| Pilot değeri | — (Arda, pilot sunucusunda) |

O1 gibi O2 de sistemin davranışını ölçer.

### O3: Düzeltmeden onaylanan konu önerisi (G2)

| | |
| --- | --- |
| Ölçü | Değerlendirme notlarında, tagger'ın önerdiği konulardan yazarın düzeltmeden onaylayacaklarının oranı (önerilen konu, notun bilinen konusu ya da onun üst/alt konusuysa doğru sayılır; ayrıntı `docs/analysis/aleyna-prompt-v2.md`) |
| Komut | `python -m evalset.run_tagger` (Aleyna), gerçek dil modeliyle (Groq) |
| İstem | v2, iki adım: önce ders, sonra yalnızca o dersin konuları (#126) |
| Değer (7 Aralık) | **54 notta 53/61 = %86,9**. Yalnızca tam eşleşme: 50/61 = %82,0. Ders doğru: 54/54. Konusuz not: 1 |
| Önceki değerler | v1, 27 not: %79,3 · v2, 27 not: %89,3 ve %92,6 · v2, 36 not: %89,2 ve %91,7 |

Notlar:

1. **Ölçüm 60 değil 54 notta.** Son 6 not (COM5031, yazar-07, #177) ölçümden sonra eklendi. 54 nottaki
   COM5031 sonucu 2/5 olduğu için bu 6 notun oranı düşürmesi mümkün; O3 60 notta ölçülmüş sayılmaz.
2. **yazar-06'nın notları oranı düşürdü, yükseltmedi.** Bu dokuz not sözlükteki konu adlarını yakından
   izlediği için (#151) oranı yapay olarak yükseltebileceği düşünülmüştü. Ölçümde tersi çıktı: önceki 45 not
   41/45 = %91,1, yazar-06'nın notları 12/16 = %75,0. Yanlışların çoğu bilinen konunun alt konusunun
   önerilmesi (model notun saydığı alt başlıklardan birini seçiyor).
3. **"Yazarın onayı" yaklaşık ölçülüyor.** Gerçek yazarlar önerileri tek tek onaylamadı; bilinen konular
   manifest'te yazıyor ve öneri bunlarla karşılaştırılıyor. Proposal'daki ölçüm türü de bu yüzden
   "judged" (`Meas_Judged`).

### O4: Bir konudaki notu bulma süresi (G3)

| | |
| --- | --- |
| Ölçü | Bir öğrencinin bir konudaki notu bulması için gereken medyan süre. Başlangıç: anketteki medyan yanıtın ortası (10–20 dk → 15 dk, 20 öğrenci). Pilotta: 20 arama kronometreyle |
| Kaynak | `docs/pilot/results.md` bölüm 2 (Aysu, AYS-6), #138 |
| Belgedeki değer | 24 aramanın medyanı **47,5 sn**; 24/24 bulundu; en kısa 22 sn, en uzun 108 sn |
| Nasıl ölçüldü | 24 aramayı 12 gönüllü 6 Aralık akşamı kendi telefonlarında yaptı; süreleri Aysu görüntülü görüşmede kronometreyle ölçtü |
| Sonuç | **Evet**: 47,5 sn ≤ 2 dk. Sınırları bölüm 3'te |

Başlangıç değeri (15 dk) öğrencilerin tahminidir, kronometreyle ölçülmedi; pilottaki değer gerçekten
kronometreyle ölçülmüş olsa da ikisi aynı şekilde ölçülmediği için fark doğrudan karşılaştırılmamalıdır.

### O5: Yakalanan planted copy (G3)

| | |
| --- | --- |
| Ölçü | Değerlendirme setindeki 20 planted copy'den kopya uyarısının işaretlediklerinin oranı |
| Komut | `python -m evalset.plant` (seed 401) ve `python -m evalset.run_copywarn`; CI'da `copywarn.yml` |
| Değer (8 Aralık, 60 not) | **20/20 = %100**; 60 özgün notta **0 yanlış alarm**; eşik 0,60 |
| Ayrıntı | `docs/reports/copywarn.md`: en zor kopya (`mixed`) 0,901; farklı yazarların 1539 not çiftinde en yüksek benzerlik 0,29; 0,30–0,90 arasındaki her eşik iki hedefi de tutuyor |
| Önceki değer | 3 Aralık, 27 not: 20/20, 0/27 |

Sınır: kopyalar sentetik dönüşümlerle üretildi (OCR gürültüsü, Türkçe karakter silme, sıra değiştirme,
cümle silme ve ekleme). Kendi cümleleriyle yeniden yazılmış bir notu bu yöntem yakalamaz
(`docs/analysis/emine-similarity-methods.md`).

### O6: Sızan veri (G4)

| | |
| --- | --- |
| Ölçü | 32 byte'lık kök dışında veri taşıyan OP_RETURN çıktısı sayısı + yazarın onaylamadığı kayıtlı etiket sayısı |
| Zincir | `anchor.report` (Burak): pilot boyunca atılan 2 signet işleminde (6 ve 7 Aralık) **0**; her işlemde tek OP_RETURN, 32 byte |
| Etiket | Testlerde 0: onaysız not kaydedilmiyor (`tests/e2e/test_e2e.py::test_s1_note_without_confirmation_is_not_registered_or_anchored`); pilot notlarında `register.report` — (Arda) |
| Testte | `tests/anchor/test_daily.py::test_only_32_byte_roots_reach_the_chain` |

## 3. Pilot verisinin kaynağı

O1, O2 ve O6 sistemin davranışını ölçer; notu kimin yüklediği bu üç ölçüyü değiştirmez. O4 ise öğrencinin
davranışını ölçer ve ancak gerçek kullanıcılarla yapıldıysa hedefe ulaşıldığını gösterir.

`docs/pilot/results.md` bölüm 1 (#138) ve `docs/pilot/validation.md` bölüm 3 (#137), 8 Aralık akşamı şöyle
açıklıyor:

- **Notlar:** 12 gönüllü 2'şer not verdi; sisteme 6 Aralık'ta ekip (Aysu ve Burak) `gönüllü-01` …
  `gönüllü-12` takma adlarıyla yükledi ve etiketleri onayladı. Gönüllüler yükleme ekranını ve AI önerilerini
  oturumda birer notla, kaydetmeden denedi.
- **O4:** 24 aramayı gönüllüler kendi telefonlarında yaptı; süreleri Aysu görüntülü görüşmede kronometreyle ölçtü.
- **G3:** gönüllülerin hepsi kendi notunun kanıtını yardımsız kontrol etti; geri bildirim formunu kendileri doldurdu.

Bu raporda bunun sonuçları:

- O4 gerçek kullanıcıların aramasıyla ölçüldüğü için **tuttu** sayılır. Sınırları: 12 kişi ve 24 arama; süreyi
  ekipten biri görüntülü görüşmede tuttu; başlangıç değeri (15 dk) bir anket tahmini.
- O1'deki 24 pilot notu gönüllülerin notlarıdır, ama yüklemeyi ekip yaptı. Pilot, öğrencilerin kendi başına
  not yüklemesini ölçmedi; formdaki yükleme soruları kaydedilmeyen denemeye dayanıyor.
- O1, O2 ve O6 sistemin davranışını ölçtüğü için yüklemeyi kimin yaptığından etkilenmez.

## 4. Workbench için (`objectiveResults`, İngilizce)

Arda'nın final teslim taslağına (`docs/analysis/arda-final-delivery.md`, bölüm 2) olduğu gibi yapıştırılabilir.
Boş kalanlar 9 Aralık sabahı doldurulur.

```
O1  31 of 31 notes (100%) verified against a confirmed signet transaction within 24 hours (anchor.report, 7 Dec; final run on 9 Dec: —)
O2  — of — pilot notes conform to the shapes (—%), re-validated with register.report; 100% in the automated tests
O3  53 of 61 suggested topics (86.9%) match the known topics on 54 evaluation notes, real model, two-step prompt (run_tagger, 7 Dec)
O4  median 47.5 s (0.8 min) over 24 searches, 24 of 24 found; 12 volunteers searched on their own phones, timed by stopwatch on a video call (docs/pilot/results.md, 6 Dec)
O5  20 of 20 planted copies (100%) flagged, 0 false alarms on 60 original notes, threshold 0.60 (run_copywarn, 8 Dec)
O6  0 OP_RETURN outputs with data beyond the 32-byte root in 2 signet transactions (anchor.report) + — unconfirmed stored tags (register.report)
```

## 5. Bu raporda olmayanlar

- Testlerin listesi ve CI sonuçları: `docs/reports/test-report.md` (EMN-6).
- Kabul senaryolarının sonuçları: `docs/pilot/validation.md` (AYS-7).
- Performans: `docs/reports/performance.md` (EMN-5).
