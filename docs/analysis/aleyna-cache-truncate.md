# ALY-7: öneri önbelleği ve uzun notu kısaltma

Görev: ALY-7 · Sahip: aleyna · İnceleyen: eylem, emine · Kural seti sürüm 3.5

Bu belge, `tagger/suggest.py`'ye eklenen iki şeyi ve 8 Aralık 2026'daki denemeyi kaydeder. Notların içeriği
ve modelin ürettiği özetler bu belgede yoktur; yalnızca kimlikler ve sayılar vardır. Önceki adım:
`docs/analysis/aleyna-prompt-v2.md`.

## 1. Neden

- ALY-7: aynı metin için öneri önbelleğe alınır, uzun notta metin kısaltılır, önizleme 10 saniyeyi geçmez.
- Ücretsiz planda dakikada 8.000, günde 200.000 token sınırı var (K-005). Uzun bir not tek başına dakikalık
  sınırın büyük kısmını harcar; sınır dolunca istemci bekler ve önizleme uzar.
- Yazar önizlemeyi yenilediğinde ya da aynı dosyayı yeniden yüklediğinde model yeniden sorulmamalı.

## 2. Ne eklendi

| | Davranış |
| --- | --- |
| Önbellek | Aynı istemci, aynı metin ve aynı sözlük için ikinci çağrıda model sorulmaz. Anahtar: istemler, sözlük ve metnin SHA-256'sı. Her istemcinin kendi önbelleği var; en çok 128 öneri tutulur, en eski kullanılan atılır |
| Önbelleğe girmeyen | Konusu boş kalan öneri (bir sonraki denemede model yeniden sorulur) |
| Kısaltma | 6.000 karakteri aşan notun ilk 4.000 ve son 2.000 karakteri gönderilir; araya `[...]` konur. Kısa not olduğu gibi gider |

Değişmeyenler: `suggest` imzası ve `TagSuggestion` (02#5.3), iki adımlı akış, istemler, `MAX_TOPICS = 2`.
Önbellek yalnızca bellektedir; dosyaya ya da grafiğe hiçbir şey yazılmaz, sunucu yeniden başlayınca boşalır.
Uygulama tek bir istemci kurduğu için (`register/state.py`) önbellek bütün önizlemelerde ortaktır.

## 3. Deneme düzeni

Değerlendirme setindeki en uzun not 2.279 karakter. Sınırı denemek için aynı dersin gerçek notları art arda
eklenerek 10–14 bin karakterlik dört uzun not oluşturuldu. Her biri iki kez soruldu: kısaltılmış (6.000
karakter) ve tam. Bilinen konular, birleştirilen notların manifest'teki konularının birleşimidir; ölçü
`evalset/run_tagger.py` ile aynı (bilinen konu ya da üstü doğru).

| | |
| --- | --- |
| Model | Groq, `openai/gpt-oss-20b`, ücretsiz plan (K-005) |
| Tarih | 8 Aralık 2026, her yapılandırma **bir kez** |
| Çağrılar arası bekleme | 65 saniye (dakikalık sınır bir öncekinden etkilenmesin diye) |

## 4. Sonuçlar

| Not | Karakter | Gönderilen | Ders | Önerilen konu (doğru/toplam) | Süre (sn) |
| --- | --- | --- | --- | --- | --- |
| L1 SEN0414, kısaltılmış | 13.870 | 6.007 | doğru | 2/2 | 1,8 |
| L1 SEN0414, tam | 13.870 | 13.870 | doğru | 1/1 | 24,1 |
| L2 SEN0401, kısaltılmış | 10.496 | 6.007 | doğru | 1/1 | 1,6 |
| L2 SEN0401, tam | 10.496 | 10.496 | doğru | 1/1 | 1,7 |
| L3 SEN0401, kısaltılmış | 9.925 | 6.007 | doğru | konu önerilmedi | 2,7 |
| L3 SEN0401, tam | 9.925 | 9.925 | doğru | 2/2 | 3,0 |
| L4 SEN0401, kısaltılmış | 11.342 | 6.007 | doğru | 1/1 | 1,3 |
| L4 SEN0401, tam | 11.342 | 11.342 | doğru | konu önerilmedi | 4,0 |

Özet:

| | Kısaltılmış | Tam |
| --- | --- | --- |
| Ders doğru | 4/4 | 4/4 |
| Yanlış konu | 0 | 0 |
| Konusuz not | 1 (L3) | 1 (L4) |
| En uzun süre | 2,7 sn | 24,1 sn |

## 5. Çıkarılan dersler

1. **Kısaltma bu dört notta doğruluğu düşürmedi.** Ders her seferinde doğru, önerilen konuların hepsi doğru.
   Konusuz not iki yapılandırmada da birer kez görüldü; bu, kısa notlarda da görülen davranış
   (`aleyna-prompt-v2.md`, ders 4).
2. **Tam metin süreyi sınırın üstüne çıkarabiliyor.** 13.870 karakterlik notun tam hâli 24,1 saniye sürdü:
   iki çağrı dakikalık token sınırını aştı ve istemci bekledi. Kısaltılmış hâllerin en uzunu 2,7 saniye;
   önizleme için 10 saniye ölçütünün altında.
3. **6.000 karakter sınırı kalıyor.** Değerlendirme setindeki notların hiçbiri bu sınıra ulaşmıyor; sınır
   yalnızca çok uzun notlarda devreye girer.
4. **Dört not, birer ölçüm.** Sonuç ölçümden ölçüme oynar; bu deneme sınırı doğrulamak için yeterli, oran
   vermek için değil. 7 Aralık'taki ilk deneme günlük token sınırı dolduğu için yarım kaldı (tek sonuç: L1
   kısaltılmış, ders ve konu doğru, 2,0 saniye).
5. **Önbellek gerçek modelle ayrıca ölçülmedi**; isabet durumunda model çağrılmadığı testlerle denetleniyor
   (`tests/tagger/test_suggest.py`, sekiz yeni test).

## 6. Sınırlar

- Önbellek süreçler arasında paylaşılmaz ve kalıcı değildir.
- Kısaltmada notun ortası modele gitmez; ana konusu yalnızca ortada anlatılan bir notta öneri eksik kalabilir.
- Sözlük ya da istem değişince anahtar değişir; eski öneriler kullanılmaz.
