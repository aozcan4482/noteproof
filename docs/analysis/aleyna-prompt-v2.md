# İstem v2: iki adımlı etiketleme ve O3 ölçümü

Görev: ALY-6 (part) · Sahip: aleyna · İnceleyen: eylem, emine · Kural seti sürüm 3.3

Bu belge, istem v1'den v2'ye geçişi ve 3–4 Aralık 2026'daki ölçümleri kaydeder. Notların içeriği ve modelin
ürettiği özetler bu belgede yoktur; yalnızca kimlikler ve sayılar vardır. Önceki adım:
`docs/analysis/aleyna-prompt-v1.md`.

## 1. Neden değişti

- v1, 27 notta %79,3'te kaldı; hedef %80 (v1 belgesi, bölüm 4).
- v1'de her istek 5 dersin 98 konusunu taşıyordu. Model yalnızca bir dersin konularına ihtiyaç duyuyor.
- v1'deki konusuz notların en az biri modelin tamamen boş yanıt vermesinden kaynaklanıyordu.

## 2. Ne değişti

| Yer | v1 | v2 |
| --- | --- | --- |
| Akış (`tagger/suggest.py`) | Tek çağrı: bütün sözlük + not → ders, konular, özet | İki çağrı. 1. adım: ders listesi (her dersin ana konu başlıklarıyla) + not → ders ve özet. 2. adım: yalnızca seçilen dersin konuları + not → konular |
| İstemler | `SYSTEM_PROMPT` | `COURSE_PROMPT` ve `TOPIC_PROMPT`; konu seçme kuralları (ana konu, en fazla iki konu) v1 ile aynı |
| Boş ya da okunamayan yanıt | Boş öneri | Her adım bir kez yeniden sorulur; yine okunamazsa boş öneri |
| Ders bulunamazsa | Konu önerilmez | Aynı; 2. adım hiç sorulmaz |

Değişmeyenler: `suggest` imzası ve `TagSuggestion` (02#5.3), sözlükte olmayan kimliğin çıktıya girememesi,
`MAX_TOPICS = 2`, model ve sıcaklık (K-005, 0), ölçü (`evalset/run_tagger.py`).

İstem boyutu (1.000 karakterlik bir notla, sistem istemi dahil karakter sayısı):

| | Karakter |
| --- | --- |
| v1, tek çağrı | 12.288 |
| v2, 1. adım | 3.603 |
| v2, 2. adım | 2.597 – 4.894 (derse göre; SEN0401 için 3.465) |

İki çağrının toplamı v1'in tek çağrısının yaklaşık %50–70'i. Token sayısı ayrıca ölçülmedi.

## 3. Ölçüm düzeni

| | |
| --- | --- |
| Notlar | main'deki 27 not (SEN0401; yazar-01, 02, 03) |
| Ek notlar | EMN-2 için hazırlanan, henüz main'de olmayan 9 SEN0414 notu; yalnızca yerelde ölçüldü, ayrı satırda raporlanır |
| Sözlük | main, 5 ders ve 98 konu |
| Model | Groq, `openai/gpt-oss-20b`, ücretsiz plan, hesapta Zero Data Retention açık |
| Tarih | 3–4 Aralık 2026; aynı yapılandırma **iki kez** çalıştırıldı (v1 belgesi, ders 2) |
| Komut | `python -m evalset.run_tagger --delay 12` |

## 4. Sonuçlar

27 not (main):

| Yapılandırma | O3 | Yalnızca tam eşleşme | Önerilen konu | Konusuz not | Ders doğru | Hata |
| --- | --- | --- | --- | --- | --- | --- |
| v1 (1 Aralık, tek ölçüm) | 23/29 = %79,3 | %72,4 | 26 | 3 | 25/27 | 0 |
| **v2, 1. ölçüm** | 25/28 = **%89,3** | %89,3 | 27 | 1 | 27/27 | 0 |
| **v2, 2. ölçüm** | 25/27 = **%92,6** | %92,6 | 26 | 1 | 27/27 | 0 |

Yazara göre (v2; 1. ölçüm / 2. ölçüm):

| Notlar | 1. ölçüm | 2. ölçüm |
| --- | --- | --- |
| yazar-01 (001–009) | 9/9 | 8/9 |
| yazar-02 (010–018) | 7/10 | 8/9 |
| yazar-03 (019–027) | 9/9 | 9/9 |

v2'de yanlış sayılanlar:

| Not | Bilinen | 1. ölçüm | 2. ölçüm |
| --- | --- | --- | --- |
| 013 | `Topic_AuthorizationAndAuthentication` | `Topic_Transactions` | `Topic_TransactionInputs` |
| 011 | `Topic_HowBitcoinWorks` | doğru konu + `Topic_Transactions` (ikinci konu yanlış) | doğru |
| 017 | `Topic_BitcoinSecurity` | konu önerilmedi | doğru |
| 004 | `Topic_TransactionOutputs` | doğru | konu önerilmedi |

9 SEN0414 notu (yerel; main'de değil):

| Ölçüm | O3 | Yalnızca tam eşleşme | Ders doğru | Not |
| --- | --- | --- | --- | --- |
| 1. ve 2. ölçüm (aynı sonuç) | 8/9 = %88,9 | %66,7 | 8/9 | Bir notta ders bulunamadı; iki notta üst konu (`Topic_PythonFundamentals`) önerildi |
| 3. ölçüm (yalnızca bu 9 not) | 7/9 = %77,8 | %66,7 | 8/9 | Aynı notta ders bulunamadı; bir not bu kez konusuz kaldı |

36 notun tamamında: 1. ölçüm 33/37 = %89,2, 2. ölçüm 33/36 = %91,7.

Süre (6 not, gerçek model, çağrılar arasında bekleme yok):

| | Saniye |
| --- | --- |
| Bir öneri (iki çağrı), medyan | 1,31 |
| Bir öneri, en yüksek | 1,74 |
| 1. adım | 0,59 – 1,02 |
| 2. adım | 0,33 – 0,72 |

## 5. Çıkarılan dersler

1. **İki adım hedefi geçirdi.** 27 notta iki ölçüm de %80'in üstünde (%89,3 ve %92,6); v1 %79,3'teydi.
2. **Ders seçimi SEN0401'de artık hatasız** (27/27; v1'de 25/27). Model 2. adımda başka dersin konusunu
   göremediği için karışma olmuyor.
3. **Sonuç yine oynuyor ama dar bir aralıkta.** İki ölçüm arasında üç notun sonucu değişti; toplam fark
   bir konu. Tek ölçümle karar verilmemeli.
4. **Konusuz not hâlâ var** (ölçüm başına bir tane, her seferinde farklı bir not). Yeniden sorma boş
   yanıtı yakalıyor; kalanlarda model geçerli bir JSON içinde boş liste döndürüyor.
5. **013 iki ölçümde de yanlış.** `AuthorizationAndAuthentication` notu `Transactions` ailesine gidiyor;
   v1'de de aynıydı. Eylem'e bildirilecek (etiket ya da hiyerarşi).
6. **SEN0414'te bir not üç ölçümde de dersini bulamadı** (Excel'de grafik çizen kodun açıklaması). 1. adımda
   model yalnızca derslerin ana konu başlıklarını görüyor; "Excel" ve "grafik" kelimeleri o başlıklarda
   geçmiyor olabilir. Neden henüz incelenmedi.
7. **Süre sorun değil.** İki çağrı toplam 1–2 saniye; önizleme için 3 saniye sınırının altında. Dakikalık
   token sınırına takılınca istemci bekler; o durum bu ölçümde yok.

## 6. Başkasının testleri (04 bölüm 8)

İki test "önizlemede model tam bir kez çağrılır" diye denetliyor ve bu PR ile kırılıyor:

| Dosya | Sahip | Satır |
| --- | --- | --- |
| `tests/register/test_preview.py` | arda | `assert llm.calls == 1` |
| `tests/e2e/test_e2e.py` | emine | `assert llm.calls == 1` |

Sözleşme (02#5.3) çağrı sayısını sabitlemiyor. İstek: iki satır `assert llm.calls >= 1` olsun (ya da
kaldırılsın). Bu hâli hem v1 hem v2 ile geçer; sahipleri kendi branch'lerinde önce merge edebilir. Bu PR
o zamana kadar CI'da kırmızı kalır. `tagger/suggest.py`'de `NP-TODO(arda)` ve `NP-TODO(emine)` var.

## 7. Sıradaki adımlar (ALY-6 açık kalıyor)

| Adım | Neden |
| --- | --- |
| Dersi bulunamayan SEN0414 notunu incelemek; gerekirse 1. adıma dersin bütün konu etiketlerini (kimliksiz) eklemek | Ders 6 |
| 013 için Eylem'e bildirim | Ders 5 |
| Geçerli ama boş konu listesinde 2. adımı bir kez yeniden sormak (ölçerek) | Ders 4 |
| 60 notta ölçüm | ALY-6 kabul ölçütü; EMN-2 bekleniyor |
| ALY-7: aynı metin için önbellek, uzun notu kısaltma | Maliyet; süre bu belgede ölçüldü |
