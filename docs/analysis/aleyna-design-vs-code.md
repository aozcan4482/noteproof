# Tasarım modelleri ile kod arasındaki farklar

Görev: Design definition lideri (P05), `uyeler/aleyna.md` bölüm 7 · Sahip: aleyna · Kime: arda (mimar) ·
Kural seti sürüm 3.4

Bu belge, proposal'daki tasarım modellerini `main`'deki kodla karşılaştırır (`main`: `bc50978`, 5 Aralık 2026).
Amaç, Arda'nın hangi farkın kodla, hangisinin tasarım metniyle kapatılacağına karar verebilmesidir.

Yöntem: `proposal/proposal.json` içindeki tasarım metinleri (sınıf modeli, sıra, aktivite, Data, Security,
Interaction, User interface, Architecture, Interface) cümle cümle okundu ve her cümlenin koddaki karşılığı
arandı. Proposal'da diyagramlar çizim olarak değil metin olarak durur; karşılaştırma bu metinlere göredir.
Sınır: kod okundu, uygulama çalıştırılıp denenmedi.

## 1. Farklar

"Kayıtlı" sütunu, farkın `07_KARARLAR.md`'de bir karar olarak yazılı olup olmadığını gösterir.

| No | Tasarımda | Kodda | Yer | Kayıtlı |
| --- | --- | --- | --- | --- |
| F1 | Notun altı durumu var: uploaded, tagged, confirmed, registered, timestamped, superseded (Security modeli; `02` bölüm 3) | `np:status` olarak yalnızca `registered` ve `timestamped` yazılıyor. İlk üç durum kayıttan önce, bellekteki önizlemede geçiyor; `superseded` hiç yazılmıyor | `register/registration.py`, `register/sync_proofs.py`, `register/preview.py` | hayır |
| F2 | Notun yeni sürümü yeni bir nottur ve eskisine `prov:wasRevisionOf` ile bağlanır (sınıf modeli, Security modeli; `01` bölüm 5) | Kodda, API'de ve arayüzde yok; terim yalnızca `ontology/noteproof.ttl` içindeki bir yorumda geçiyor. Değişmiş dosya bağımsız bir not olarak kaydediliyor | `register/`, `web/upload.html` | hayır |
| F3 | Kopya denetimi metnin embedding'ini önceki notlarla karşılaştırır (sıra, Architecture) | Karakter 5-gram kosinüs ve kelime 3-shingle containment, eşik 0,60 | `copywarn/checker.py`, `copywarn/text.py` | K-002 |
| F4 | Tagger dil modeline bir kez sorar (sıra) | İki adım: önce ders ve özet, sonra yalnızca o dersin konuları; boş yanıtta her adım bir kez yeniden sorulur. `main`'de hâlâ tek adım var; iki adım #126'da | `tagger/suggest.py` | hayır |
| F5 | Dil modelini çağıran tek bileşen Tagger'dır (Architecture) | Etiket için hâlâ öyle. Ama arama yanıtı da aynı istemciyle modeli çağırıyor; özellik varsayılan olarak kapalı | `search/answer.py` | K-011 |
| F6 | Proof sayfası bloğu herhangi bir public signet node'undan alır (sıra, aktivite 16, Interface) | Tarayıcı işlemi iki sabit gezgin API'sinden okur (mempool.space, yedeği blockstream.info): OP_RETURN çıktısı, blok hash'i ve zamanı. Regtest'te zincir kontrolü yapılmaz | `web/js/chain.js`, `web/js/config.js` | K-008 |
| F7 | Not kartındaki rozet üç değer alır: pending, proven, altered (User interface) | Kartta yalnızca Beklemede ve Kanıtlandı var. "Değiştirilmiş" sonucu yalnızca proof sayfasında, dosya seçildikten sonra çıkar. `02` bölüm 3 ve 7 kodla aynı (`proofStatus`: `pending`, `proven`) | `web/js/search-page.js`, `web/js/proof-page.js` | hayır |
| F8 | Zaman damgası servisi notu "timestamped" yapar (aktivite 13) | Servis txid'yi, bloğu ve proof dosyalarını yazar. Notu `timestamped` yapan ve `np:hasProof` ile bağlayan, kayıt servisindeki ayrı bir adımdır; sunucu açılışında ve aralıklarla çalışır | `anchor/daily.py`, `register/sync_proofs.py` | hayır |
| F9 | Metni tagger çıkarır, çatalın 4a kolunda (aktivite 4a) | Metin çataldan önce bir kez çıkarılır; tagger ve kopya denetimi aynı metni kullanır. Sıra modelindeki cümle ("the service ... extracts the text") kodla uyumlu | `register/preview.py` | hayır |
| F10 | DailyTimestamp: tarih, Merkle kökü, txid, blok yüksekliği. CopyWarning: benzerlik skoru (sınıf modeli) | Fazlası var: blok hash'i, blok zamanı, ağ, hash algoritması, yaprak ve düğüm önekleri; CopyWarning'de yöntem. Eksik alan yok | `ontology/noteproof.ttl`, `anchor/proof.py`, `register/registration.py` | `02` bölüm 4 ve 6 |

## 2. Karar gerektirenler

**F1 ve F2 birbirine bağlı.** Sürüm özelliği yazılmadığı için `superseded` durumu da yok. İki yol var:

- Özellik yazılır: onay gövdesine önceki notun hash'i eklenir, `prov:wasRevisionOf` üçlüsü yazılır, eski not
  `superseded` olur. Sözleşme (`02` bölüm 7) değişir.
- Tasarım koda göre güncellenir: final raporunda sürüm bağlantısının yapılmadığı yazılır; `02` bölüm 3'teki
  durum listesinde hangi değerlerin grafiğe yazıldığı belirtilir.

Hangisi olacağına Arda karar verir. Bu belge bir yolu önermez; yalnızca farkı bildirir.

**F4** benim modülümde. #126 `main`'e girince sıra modelinin metni ("asks the language model") iki çağrıyı
anlatacak biçimde güncellenebilir. İmza ve `TagSuggestion` değişmedi (`02` bölüm 5.3).

**F7, F8 ve F9** diyagram metninde birer cümlelik düzeltmedir; kodda değişiklik gerektirmez.

**F3, F5, F6 ve F10** zaten karar ya da sözleşme olarak yazılı. Final raporunda "tasarımdan sapmalar" başlığı
altında anılmaları yeterlidir; K-002 bunu açıkça istiyor.

## 3. Tasarımla uyuşanlar

| Tasarımda | Kodda | Yer |
| --- | --- | --- |
| Tagger ve kopya denetimi paralel çalışır (aktivite 4) | İki iş aynı anda başlatılır | `register/preview.py` |
| Dosya türü ve boyutu denetlenir (aktivite 2) | 10 MB sınırı ve beş tür (K-006) | `register/preview.py` |
| Hash zaten kayıtlıysa önceki kayıt ve proof'u gösterilir (aktivite 3) | Öneri ve kopya denetimi yapılmaz; kayıt isteği 409 döner | `register/preview.py`, `register/app.py` |
| Yazar vazgeçerse hiçbir şey kaydedilmez (aktivite 6) | Önizleme yalnızca bellekte tutulur; "Vazgeç" istek göndermez | `register/preview.py`, `web/js/upload-page.js` |
| pySHACL onaylanan etiketleri denetler; ihlaller adıyla döner (aktivite 7, Interface) | Shape'ler geçmezse hiçbir şey yazılmaz; yanıt 422 ve shape, path, ileti | `register/registration.py`, `register/app.py` |
| Benzer önceki not varsa not olası kopya olarak işaretlenir ve bağlanır (aktivite 8) | `np:CopyWarning` yazılır; kartta önceki notun kanıtına bağlantı | `register/registration.py`, `web/js/search-page.js` |
| Not ve PROV-O kaydı saklanır, hash kuyruğa girer (aktivite 9) | Kayıt etkinliği, hesap ve zaman yazılır; hash kuyruğa eklenir | `register/registration.py` |
| Zincire yalnızca 32 byte'lık kök gider (aktivite 11) | OP_RETURN çıktısında 32 byte | `anchor/opreturn.py` |
| Bir onay beklenir; 6 blokta onay yoksa ücret artırılır (aktivite 12) | `bumpfee`, varsayılan 6 blok | `anchor/daily.py` |
| Günlük iş her gün 23:00'te çalışır (aktivite B) | macOS'te launchd, Linux'ta cron | `docs/ops/daily.md` |
| Arama alt konuları da kapsar (aktivite 14) | `skos:narrower*` | `search/service.py` |
| Tarayıcı hash'i yeniden hesaplar ve yolu yürür (aktivite 16) | Web Crypto ile SHA-256; yol ağaç olarak çizilir | `web/js/verify.js`, `web/js/proof-page.js` |
| Proof küçük bir JSON-LD dosyasıdır (Interface) | Alanları `02` bölüm 6 ile aynı | `anchor/proof.py` |
| Hesap takma adlıdır; hiçbir sınıf gerçek isim ya da numara tutmaz (Data) | `np:StudentAccount` yalnızca takma ad taşır | `ontology/noteproof.ttl`, `register/accounts.py` |
| Türkçe etiketler, önce telefon (User interface) | Sayfalar `lang="tr"` ve telefon görünümüyle | `web/*.html` |

## 4. Sonraki adım

Arda F1 ve F2 için yolu seçer. Seçime göre ya kayıt servisinde görev açılır ya da tasarım metni ve `02` bölüm 3
güncellenir (Erdener, `02` bölüm 9'daki yolla). #126 girdikten sonra F4 için sıra modelinin cümlesi bu belgeden
alınabilir.
