# Benzerlik yöntemleri karşılaştırması (EMN-R1)

Görev: EMN-R1 · Sahip: emine · İkinci: aleyna · Kural seti sürüm 3.3 · Karar: K-002

Bu belge, kopya uyarısı için düşünülen yöntemleri aynı notlar ve aynı planted copy'lerle karşılaştırır ve
K-002'deki seçimin (karakter 5-gram kosinüs + kelime 3-shingle containment, eşik 0,60) gerekçesini kaydeder.
Notların metni bu belgede yoktur; yalnızca sayılar vardır.

## 1. Sonuç

Mevcut yöntem kalıyor. İki sette de bütün kopyaları yakalayan, hiç yanlış alarm vermeyen ve kopyalarla
özgün notlar arasında en geniş payı bırakan yöntem bu. Ek bağımlılık gerektirmiyor. Sentence embedding
ölçülmedi (bölüm 4); K-002'ye göre ancak gerçek 60 notta O5 tutmazsa eklenir.

## 2. Nasıl ölçüldü

```bash
python -m evalset.compare_methods              # evalset/ altındaki notlar
python -m evalset.compare_methods --synthetic  # tests/copywarn/fixtures.py'deki sentetik notlar
```

- Kopyalar `evalset.plant` ile üretilir (seed 401, 20 kopya, 7 dönüşüm: `reformat`, `ocr_noise`, `ascii_fold`,
  `reorder`, `drop_some`, `add_own`, `mixed`). İki set için de aynı üretici kullanılır.
- **copy_min:** kopyaların kendi kaynaklarına en düşük skoru. **orig_max:** farklı yazarların özgün notları
  arasındaki en yüksek skor. **Pay** = copy_min − orig_max. Pay pozitifse aradaki her eşik bütün kopyaları
  yakalar ve hiç yanlış alarm vermez; pay ne kadar genişse eşik o kadar rahat seçilir.
- Yakalanan ve yanlış alarm sayıları 0,60 eşiğindedir.
- Tarih: 3 Aralık 2026.

| Yöntem | Ne ölçer |
| --- | --- |
| `current` | copywarn'ın kendisi: aşağıdaki iki ölçünün büyüğü |
| `char-cosine` | karakter 5-gram sayılarının kosinüsü (sublinear tf) |
| `containment` | kelime 3-shingle kümelerinin containment oranı, iki yönün büyüğü |
| `tfidf-word` | kelime TF-IDF kosinüsü; IDF özgün notlardan hesaplanır |

Bütün yöntemler aynı normalleştirmeyi kullanır (`copywarn/text.py`: küçük harf, Türkçe harfler ASCII'ye,
noktalama atılır).

## 3. Sonuçlar

### Gerçek notlar (27 not, 20 kopya, 243 farklı yazar çifti)

| Yöntem | copy_min | orig_max | Pay | Yakalanan (0,60) | Yanlış alarm (0,60) | En zor kopya |
| --- | --- | --- | --- | --- | --- | --- |
| **current** | **0,865** | 0,290 | **0,575** | **20/20** | **0/243** | `mixed` |
| char-cosine | 0,607 | 0,290 | 0,317 | 20/20 | 0/243 | `add_own` |
| containment | 0,622 | 0,018 | 0,604 | 20/20 | 0/243 | `mixed` |
| tfidf-word | 0,633 | 0,256 | 0,377 | 20/20 | 0/243 | `add_own` |

### Sentetik notlar (8 not, 20 kopya, 28 farklı yazar çifti)

| Yöntem | copy_min | orig_max | Pay | Yakalanan (0,60) | Yanlış alarm (0,60) | En zor kopya |
| --- | --- | --- | --- | --- | --- | --- |
| **current** | **0,806** | 0,209 | **0,597** | **20/20** | **0/28** | `mixed` |
| char-cosine | 0,724 | 0,209 | 0,515 | 20/20 | 0/28 | `drop_some` |
| containment | 0,540 | 0,000 | 0,540 | 18/20 | 0/28 | `mixed` |
| tfidf-word | 0,713 | 0,180 | 0,533 | 20/20 | 0/28 | `mixed` |

### Okuma

1. **İki ölçü birbirinin açığını kapatıyor.** Karakter kosinüsü, başka bir notun cümleleri eklenince
   (`add_own`) düşüyor (0,607). Shingle containment ise harf hataları ve silme birlikte gelince (`mixed`)
   düşüyor ve sentetik sette 0,60'ın altında kalıyor (18/20). İkisinin büyüğünü almak en zor kopyayı
   0,865'e çıkarıyor.
2. **Containment'ın yanlış alarmı neredeyse sıfır** (gerçek notlarda en yüksek 0,018), çünkü aynı konuyu
   anlatan iki özgün not nadiren üç kelimelik aynı diziyi paylaşıyor. Tek başına kullanılınca ise OCR'lı
   kopyaları kaçırıyor.
3. **Kelime TF-IDF, karakter kosinüsünden pek farklı değil.** Ortak konu kelimelerinin ağırlığını
   düşürdüğü için özgün çiftlerde biraz daha düşük skor veriyor (0,256), ama OCR hatası kelimeyi tamamen
   değiştirdiği için kopyalarda da düşüyor. Mevcut yönteme bir şey katmıyor.
4. **Özgün notlar arasındaki en yüksek benzerlik aynı konudan geliyor** (0,290, `sen0401-012` ↔
   `sen0401-021`). Set 60 nota ve birden çok derse çıktıkça bu değer artabilir; `docs/reports/copywarn.md`
   bölüm 5'teki 0,45 sınırı bu yüzden izleniyor.

## 4. Sentence embedding neden ölçülmedi

| | Mevcut yöntem | Sentence embedding |
| --- | --- | --- |
| Ek bağımlılık | yok (standart kütüphane) | `sentence-transformers` + `torch` (yüzlerce MB) ya da ONNX çalışma zamanı, ayrıca model dosyası |
| İlk çalıştırma | anında | modelin indirilmesi; CI'da her çalıştırmada önbellek gerekir |
| Kendi cümleleriyle yeniden yazılmış not (paraphrase) | yakalamaz | yakalayabilir |
| Aynı konudaki özgün notlar | 0,29'a kadar | anlamı benzer olduğu için yüksek skor beklenir: yanlış alarm riski artar |
| Açıklanabilirlik | "şu cümleler aynı" diye gösterilebilir | tek bir sayı |

Proposal "text embeddings" diyor; K-002 bunu bilinçli bir sapma olarak kaydetti. Bu ölçüm sapmanın
gerekçesini destekliyor: hedeflenen kopya türlerinde (OCR, Türkçe karakter, sıra, silme, ekleme) mevcut
yöntem hedefi rahatça tutuyor. Embedding'in tek üstünlüğü paraphrase'i yakalamak, ama aynı konudaki özgün
notları da birbirine benzetme riski taşıyor ve bu riski ölçmek için 60 not gerekiyor.

Embedding şu durumda yeniden açılır (K-002): gerçek 60 notta O5 %90'ın altına düşerse ya da pilotta
paraphrase edilmiş bir kopya örneği görülürse. O zaman `compare_methods.py`'ye `embedding` yöntemi eklenir ve
aynı tablo yeniden çıkarılır (Emine, Aleyna).

## 5. Sınırlar

- Kopyalar sentetik dönüşümlerle üretildi; paraphrase dönüşümü yok, çünkü bunu ancak bir insan yazabilir.
- Gerçek notlar 27 tane ve tek dersten (SEN0401). Set 60 nota çıkınca bu belge yeniden çalıştırılır.
- Sentetik set küçük (8 not); yalnızca yöntemlerin tutarlılığını görmek için.
