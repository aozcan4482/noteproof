# Kopya uyarısı ölçümü (O5, S6)

Görev: EMN-3 · Sahip: emine · İkinci: aleyna · Kural seti sürüm 3.3

Bu rapor, kopya uyarısının (`copywarn/`) değerlendirme setindeki planted copy'leri ne kadar yakaladığını,
özgün notlarda kaç yanlış alarm verdiğini ve eşiğin (`DEFAULT_THRESHOLD`) neden 0,60'ta kaldığını kaydeder.
Notların metni bu belgede yoktur; yalnızca kimlikler ve sayılar vardır.

## 1. Sonuç

| Ölçü | Hedef | Ulaşılan |
| --- | --- | --- |
| Yakalanan planted copy (O5) | ≥ %90 (20'de en az 18) | **20/20 = %100** |
| Yanlış alarm (özgün notlar) | bilgi amaçlı | **0/27** |
| Eşik | — | **0,60** (değişmedi, K-002) |

Ölçüm komutu (repo kökünden):

```bash
python -m evalset.plant          # evalset/planted/ klasörünü üretir (seed 401, aynı notlar -> aynı kopyalar)
python -m evalset.run_copywarn   # yukarıdaki tabloyu yazar; hedefin altındaysa çıkış kodu 1
```

`copywarn.yml`, `planted/planted.csv` dolu olduğu için artık her `copywarn/` ve `evalset/` değişikliğinde
bu ölçümü çalıştırır ve raporu `copywarn-report` artifact'ı olarak yükler.

## 2. Ölçüm düzeni

| | |
| --- | --- |
| Notlar | `evalset/manifest.csv`, 27 not: yazar-01 (001–009), yazar-02 (010–018), yazar-03 (019–027); hepsi SEN0401 |
| Kopyalar | `python -m evalset.plant`: 27 nottan rastgele seçilen 20 kaynak, 7 dönüşüm sırayla; kopya kaynağın yazarı dışında bir takma adla, kaynaktan 7 gün sonra kaydedilmiş sayılır |
| Sıra | Notlar kayıt zamanına göre arşive eklenir; her not ve her kopya yalnızca kendinden önceki notlarla karşılaştırılır |
| Aynı yazar | Aynı hesabın notları karşılaştırılmaz (revizyon kopya değildir, 02#5.4) |
| Tarih | 3 Aralık 2026 |

## 3. Dönüşüm başına

| Dönüşüm | Ne yapar | Yakalanan | Kaynağa skor (en düşük) |
| --- | --- | --- | --- |
| `reformat` | satır sonu, boşluk, büyük harf | 3/3 | 1,000 |
| `ocr_noise` | harflerin ~%4'ü yanlış okunmuş | 3/3 | 0,953 |
| `ascii_fold` | Türkçe karakterler silinmiş | 3/3 | 1,000 |
| `reorder` | cümle sırası karışık | 3/3 | 0,981 |
| `drop_some` | cümlelerin ~%25'i silinmiş | 3/3 | 0,950 |
| `add_own` | başka bir notun iki cümlesi eklenmiş | 3/3 | 1,000 |
| `mixed` | sıra + silme + OCR birlikte | 2/2 | 0,865 |

## 4. Eşik neden 0,60

Skor, iki ölçünün büyüğüdür: karakter 5-gram kosinüs ve kelime 3-shingle containment (K-002).

| | En düşük | En yüksek |
| --- | --- | --- |
| 20 kopyanın kendi kaynağına skoru | 0,865 (`copy-07`, `mixed`) | 1,000 |
| Farklı yazarların özgün not çiftleri (243 çift) | — | 0,290 (`sen0401-012` ↔ `sen0401-021`, aynı konu) |

Eşiğe göre:

| Eşik | Yakalanan | Yanlış alarm |
| --- | --- | --- |
| 0,20 | 20/20 | 2/27 |
| 0,25 | 20/20 | 1/27 |
| 0,30 – 0,80 | 20/20 | 0/27 |
| 0,90 | 19/20 | 0/27 |

0,30 ile 0,80 arasındaki her eşik iki hedefi de tutuyor. 0,60 bu aralığın ortasında: özgün notlardaki en
yüksek benzerliğin (0,29) iki katından fazla, en zor kopyanın (0,865) da belirgin altında. Bu yüzden eşik
değişmedi ve K-002'deki embedding seçeneğine geçmek gerekmedi.

## 5. Sınırlar

1. **27 not, 60 değil.** Set 60 nota çıkınca (EMN-2) `plant` ve `run_copywarn` yeniden çalıştırılır ve bu
   rapor güncellenir. Aynı konudaki not sayısı arttıkça özgün çiftlerin benzerliği de artabilir; en yüksek
   değer 0,45'i geçerse eşik yeniden tartışılır.
2. **Kopyalar sentetik.** Dönüşümler gerçek hayattaki kopyalara benzer (OCR, Türkçe karakter, sıra, silme,
   ekleme), ama kendi cümleleriyle yeniden yazılmış (paraphrase) bir notu bu yöntem yakalamaz. Bu bilinen
   sınır EMN-R1'de (`docs/analysis/emine-similarity-methods.md`) tartışılır.
3. **Tek ders.** Bütün notlar SEN0401'den. Pilot sonrası başka derslerden not gelirse yanlış alarm yeniden
   ölçülür.
4. **Uyarı karar değildir.** Arayüz uyarıyı "otomatik metin benzerliği, kopya kararı değildir" diye
   gösteriyor (ERD-6, #110); bu ölçüm de yalnızca uyarının doğru nota bağlanıp bağlanmadığını ölçer.
