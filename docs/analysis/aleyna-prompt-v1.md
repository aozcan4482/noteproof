# İstem v1 ve O3 ölçümü (27 not)

Görev: ALY-6 (part) · Sahip: aleyna · İnceleyen: eylem, emine · Kural seti sürüm 3.2

Bu belge, istem v0'dan v1'e geçişi, O3 ölçüsüne eklenen iki kuralı ve 1 Aralık 2026'daki ölçümleri kaydeder.
Notların içeriği ve modelin ürettiği özetler bu belgede yoktur; yalnızca kimlikler ve sayılar vardır.

## 1. Neden değişti

- 30 Kasım'da sözlük 1 dersten 5 derse çıktı (18 konudan 98 konuya, #84). Aynı 9 notta O3, CI'da %64 ve %75'e düştü.
- #56'daki yeni notlarla (toplam 27) istem v0 not başına ortalama 3 konu öneriyordu; manifest'te çoğu notun tek konusu var.
- Aynı 9 notta sonuç çalıştırmadan çalıştırmaya %64 ile %90 arasında oynuyordu.

## 2. Ne değişti

| Yer | v0 | v1 |
| --- | --- | --- |
| İstem (`tagger/suggest.py`, `SYSTEM_PROMPT`) | "notun dersini ve konularını seç" | Numaralı kurallar: önce ders; notun **ana** konusu (notun tamamını kapsayan en dar konu); yalnızca adı geçen konular eklenmez; en fazla iki konu, önce ana konu |
| Kod sınırı (`MAX_TOPICS`) | yok | Model ikiden fazla konu döndürürse ilk ikisi kalır |
| Sıcaklık (`tagger/llm.py`) | sağlayıcının varsayılanı | 0 |
| Ölçü (`evalset/run_tagger.py`) | doğru / önerilen; yalnızca tam eşleşme | Aşağıdaki iki kural; tam eşleşme oranı ayrıca raporlanır |

Ölçüdeki iki kural Quality Lead'in (Emine) kararıdır (#47 review ve ekip grubu):

1. **Üst konu doğru sayılır.** Bilinen konu `Topic_FeeRate` iken önerilen `Topic_TransactionFees` ya da `Topic_Transactions` doğrudur. Alt konu ve kardeş konu doğru sayılmaz.
2. **Konusuz not bir yanlış sayılır.** Payda: önerilen konu sayısı + hiç konu önerilmeyen not sayısı.

## 3. Ölçüm düzeni

| | |
| --- | --- |
| Notlar | #56'nın son hâlindeki 27 not: yazar-01 (001–009), yazar-02 (010–018), yazar-03 (019–027) |
| Sözlük | main, 5 ders ve 98 konu |
| Model | Groq, `openai/gpt-oss-20b`, ücretsiz plan, hesapta Zero Data Retention açık |
| Tarih | 1 Aralık 2026; her yapılandırma **bir kez** çalıştırıldı |
| Sayım | Üç satır da yeni ölçüyle (bölüm 2) sayıldı; v0'ın ham yanıtları yeni kuralla yeniden sayıldı |

## 4. Sonuçlar

| Yapılandırma | O3 (yeni ölçü) | Yalnızca tam eşleşme | Önerilen konu | Konusuz not | Ders doğru | Hata |
| --- | --- | --- | --- | --- | --- | --- |
| v0 istem, varsayılan sıcaklık | 27/82 = **%32,9** | %31,7 | 82 | 0 | 27/27 | 0 |
| **v1 istem, sıcaklık 0** (bu PR) | 23/29 = **%79,3** | %72,4 | 26 | 3 | 25/27 | 0 |
| v1 + `reasoning_effort: low` + `max_tokens: 4096` | 16/27 = %59,3 | %55,6 | 19 | 8 | 26/27 | 1 (HTTP 429) |

Yazara göre (yeni ölçü):

| Notlar | v0 | v1 |
| --- | --- | --- |
| yazar-01 (001–009) | 10/12 = %83,3 | 7/9 = %77,8 |
| yazar-02 (010–018) | 7/45 = %15,6 | 6/10 = %60,0 |
| yazar-03 (019–027) | 10/25 = %40,0 | 10/10 = %100 |

v1'de yanlış sayılanlar:

| Not | Bilinen | Önerilen |
| --- | --- | --- |
| 010 | `Topic_BitcoinIntroduction` | `Topic_HowBitcoinWorks` |
| 013 | `Topic_AuthorizationAndAuthentication` | `Topic_Transactions` |
| 016 | `Topic_BitcoinNetwork` | `Topic_BitcoinCore` |
| 004, 008, 011 | — | konu önerilmedi |

004, 008 ve 011 ölçümden sonra tek tek yeniden soruldu: 004 ve 008 bu kez doğru konuyu aldı
(`Topic_TransactionOutputs`, `Topic_MiningAndConsensus`); 011'de modelin yanıtı bir kez tamamen boş geldi,
bir sonraki denemede `Topic_Transactions` ve `Topic_MiningAndConsensus` (yanlış) geldi.

## 5. Çıkarılan dersler

1. **Asıl kazanç istemden geldi.** Not başına önerilen konu 3,0'dan 1,0'a indi; O3 %32,9'dan %79,3'e çıktı. Hedef (%80) 27 notta bir konu farkla tutmadı.
2. **Sıcaklık 0 sonucu sabitlemiyor.** Aynı not aynı ayarla bir kez boş, bir kez dolu yanıt aldı. Tek çalıştırmalık sonuçlar ±birkaç puan oynayabilir.
3. **Boş yanıt ayrı bir sorun.** v1'deki üç konusuz notun en az biri modelin hiç metin döndürmemesinden. gpt-oss yanıttan önce akıl yürütme token'ı harcıyor (bir örnekte 985 tamamlama token'ının 881'i); sınır 2048.
4. **`reasoning_effort: low` işe yaramadı.** `max_tokens: 4096` ile birlikte denendi; 8 not konusuz kaldı. İkisi ayrı ayrı ölçülmedi, bu yüzden bu PR'da ikisi de varsayılan değil.
5. **Token bütçesi sınırlayıcı.** 5 derslik sözlükle bir istek yaklaşık 3.160 istem token'ı. Ücretsiz planın sınırları: dakikada 8.000 token, günde 200.000 token, günde 1.000 istek. 1 Aralık'ta yaklaşık 87 çağrıdan sonra günlük sınır doldu; 27 notluk son ölçüm 17 dakika sürdü. 60 notluk ölçümün bir güne sığıp sığmadığı ölçülmedi; CI her main push'unda ölçerse (Arda'nın anahtarı) aynı günlük sınıra takılabilir.
6. **Kalan yanlışlar komşu geniş konular.** Giriş, "nasıl çalışır", ağ ve Core gibi bölüm düzeyindeki konular birbirine karışıyor. Sık karışan çiftler Eylem'e bildirilecek: `BitcoinIntroduction` ↔ `HowBitcoinWorks`, `BitcoinNetwork` ↔ `BitcoinCore`, `AuthorizationAndAuthentication` ↔ `Transactions`.

## 6. Sıradaki adımlar (ALY-6 açık kalıyor)

| Adım | Neden |
| --- | --- |
| İki adımlı istem: önce yalnızca ders listesiyle ders, sonra yalnızca o dersin konularıyla konu | İstem token'ını ve başka derslerin dikkat dağıtan konularını azaltır (ders 5, 6) |
| `max_tokens: 4096`'yı tek başına ölçmek; boş yanıtta bir kez yeniden sormak | Boş yanıt (ders 3, 4) |
| Aynı yapılandırmayı en az iki kez çalıştırıp aralığı raporlamak | Tek çalıştırma yanıltabilir (ders 2) |
| CI'da ölçümü yalnızca `tagger/`, `evalset/`, `ontology/` değişince ya da günde bir kez çalıştırmak (Burak'a istek) | Günlük token sınırı (ders 5) |
| Birden çok konuyu ayrıntılı anlatan notlarda manifest'e ikinci konu (Emine; 022'de var) | O3 "yazarın düzeltmeden onayladığı öneri"yi ölçmeli |
| 60 notta ölçüm | ALY-6 kabul ölçütü; EMN-2 bekleniyor |
