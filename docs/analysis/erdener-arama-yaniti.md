# Arama yanıtı: gerçek modelle deneme

Görev: ERD-8 · Sahip: erdener · Kural seti sürüm 3.4 · Karar: K-011

Bu belge, arama sonucunun üstündeki "Notlardan kısa yanıt" kutusunu (`search/answer.py`, #130) gerçek dil
modeliyle dener. ERD-8'in kabul ölçütü iki parçadır: yanıtta grafikten (aramanın bulduğu notlardan) gelmeyen
bilgi olmamalı; model kapalıyken arama yanıtsız ama çalışır olmalı. İkinci parça birim testleriyle
(`tests/search/test_answer.py`, 18 test) zaten gösterildi; burada birinci parça gerçek modelle ölçüldü.
Deneme 5 Aralık 2026'da yapıldı.

## Sonuç

| Ölçüt | Sonuç |
| --- | --- |
| Arama sayısı | 6 (3 ders; konuyla, metinle) |
| Ekrana çıkan cümle | 16 |
| Atfı doğru notu gösteren cümle | 16 / 16 |
| Notta olmayan yeni bilgi içeren cümle | 0 |
| Notun bilgisini yanlış ilişkilendiren cümle | 1 (aşağıda) |
| Konuyla zayıf ilgili ama doğru cümle | 1 (aşağıda) |
| Modelin "yanıt yok" dediği arama | 1 (notun özetinde aranan bilgi yoktu; kutu gizli kaldı) |
| Elenen cümle (`parse_answer`) | 1 (aynı bilgiyi tekrar eden, notla ortak kelimesi az bir cümle) |
| Model yanıt süresi | 0,62–0,86 sn |

Kabul ölçütü karşılandı: model notlarda olmayan bir bilgi eklemedi ve her cümle doğru nota bağlandı. Bir cümlede
model notun iki bilgisini birbirine bağlarken anlamı kaydırdı; bu, arayüzdeki "Yanlış olabilir: emin olmak için
notun kendisine bak" uyarısının neden gerektiğini gösteriyor. Yanıt süresi aramanın kendisinden (ortanca 669 ms,
`erdener-hiz-olcumu.md`) bağımsız: kartlar önce gelir, yanıt kutusu ardından açılır.

## Yöntem

**Model.** K-005: Groq, `openai/gpt-oss-20b`, `tagger.llm.client_from_env` ile (Erdener'in kendi anahtarı; anahtar
hiçbir dosyaya yazılmadı). Kod `main` 1c05b59.

**Veri.** `evalset/notes/` altındaki değerlendirme notları. Her nottan bir not kartı kuruldu: başlık notun ilk
satırı, özet metnin devamının ilk 400 karakteri (pilotta özeti yükleyen kişi yazar; burada en kötü durum olarak
notun düzenlenmemiş başı kullanıldı). Arama, ders ve konu eşleşmesiyle ya da başlık ve özette metin geçmesiyle
taklit edildi; kartlar `answer_from_cards`'a uygulamadaki sırayla verildi. Modelin ham yanıtı da kaydedildi ki
elenen cümleler görülebilsin.

**Değerlendirme.** Her cümle, modelin gördüğü özetle elle karşılaştırıldı.

| Arama | Not | Cümle | Değerlendirme |
| --- | --- | --- | --- |
| SEN0401 · İşlem ücretleri | 3 | 3 | İkisi ücretin girdi ile çıktı farkı olduğunu doğru söylüyor [1]. Üçüncüsü UTXO'yu doğru tanımlıyor [2, 3] ama ücret sorusuyla zayıf ilgili. |
| SEN0401 · "RBF" | 2 | 2 (+1 elendi) | Birincisi RBF'yi doğru tanımlıyor [1]. İkincisi "RBF relative timelock ile birlikte kullanılabilir" diyor [2]; notta yazan, girdinin sequence alanının hem RBF hem relative timelock için kullanıldığı. Bilgi nottan geliyor ama ilişki yanlış kurulmuş. |
| SEN0401 · Madencilik ve uzlaşma | 2 | 4 | Dördü de notlarla destekleniyor (proof-of-work ve nonce [1]; 80 baytlık başlık ve Merkle kökü [2]). |
| SEN0401 · İkinci katman | 2 | 3 | Üçü de destekleniyor (ödeme kanalları [1]; zincir dışında işlem fikri [2]). |
| SEN0414 · Python listeleri | 2 | 4 | Dördü de destekleniyor (indeksleme [1]; liste metotları [2]). |
| COM0418 · "histogram" | 1 | 0 | Notun özetinde histogram anlatılmıyor; model boş yanıt verdi, kutu açılmadı. |

## Sınırlar

- Deneme 6 aramayla sınırlı; model aynı girdiye her seferinde aynı yanıtı vermeyebilir. Servis aynı arama için
  yanıtı bellekte tuttuğu için (son 128 arama) aynı aramayı yapanlar servis yeniden başlayana kadar aynı yanıtı
  görür.
- Kodun cümle denetimi (`parse_answer`, K-011) atfı ve notla ortak sözcükleri kapsar; anlamın doğru kurulduğunu
  denetleyemez (RBF örneği). Arayüzdeki uyarı bu yüzden var.
- Özellik varsayılan olarak kapalı (`NOTEPROOF_SEARCH_ANSWERS`). Açılırsa her yeni arama bir model çağrısı
  demektir ve Groq kotası etiket önerileriyle ortaktır; pilotta açılıp açılmayacağına ekip karar verir.
- Uygulama `.env` dosyasını kendisi okumuyor; değişkenler uygulamayı başlatan terminalde tanımlı olmalı (README).
