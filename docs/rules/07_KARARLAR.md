# 07 — Kararlar

Kural seti sürüm 3.6 · 2026-12-09

Bu dosyanın tek amacı: **ekibin verdiği ve vermesi gereken tasarım kararlarını** tek yerde tutmak.
Bir tasarım seçimi yapmadan önce buraya bak. "Verildi" durumundaki bir kararı kod yazarken değiştirme;
"Açık" durumundaki bir kararda geçici değerle çalış ve koda `# NP-DECISION(K-0xx)` yaz.

Yeni karar eklemek ya da bir kararı değiştirmek: `02_MIMARI_SOZLESMELER.md` bölüm 9.

| No | Karar | Durum | Sahibi | Son tarih |
| --- | --- | --- | --- | --- |
| K-001 | Namespace IRI'si | Verildi | eylem, arda | — |
| K-002 | Kopya uyarısının benzerlik yöntemi | Verildi | emine | — |
| K-003 | Web yığını | Verildi | arda, erdener | — |
| K-004 | Depolama | Verildi | arda, burak | — |
| K-005 | Dil modeli sağlayıcısı | Verildi | aleyna | — |
| K-006 | Yükleme sınırları | Verildi (müşteriyle teyit edilecek) | aysu | 27 Kasım |
| K-007 | Hesaplar ve kimlik | Verildi | arda | — |
| K-008 | Proof sayfasının zincir kontrolü | Verildi | burak, erdener | — |
| K-009 | Kişisel ilerleme dosyaları | Verildi | burak | — |
| K-010 | Kural setinin yeri | Verildi | erdener | — |
| K-011 | Arama yanıtı | Verildi | erdener, arda | — |

## K-001 — Namespace IRI'si

Verildi (28 Kasım; Eylem önerdi, Arda onayladı). Namespace `https://github.com/aozcan4482/noteproof/ns#`
olarak kalır; geçici değer kalıcı oldu. `core/ns.py` ve `anchor/proof.py` zaten bu değeri kullanıyor, bu
yüzden kodda değişiklik gerekmez. Adres tarayıcıda bir sayfa açmaz; IRI'ler kimlik olarak kullanılır ve
değişmez, proposal'daki "stable IRIs" şartı bununla karşılanır. Değer yalnızca `core/ns.py`'de yazılır ve
oradan içe aktarılır. Proof dosyaları bu değerle üretildiği için bundan sonra değiştirilmez.

## K-002 — Kopya uyarısının benzerlik yöntemi

`copywarn/` karakter 5-gram kosinüs benzerliği ile kelime 3-shingle containment ölçüsünü kullanır;
eşik 0.60. Proposal "text embeddings" diyor. Bu bilinçli bir sapmadır: mevcut yöntem ek bağımlılık
gerektirmiyor ve sentetik sette hedefi tutturuyor. Gerçek 60 notta O5 (%90) tutmazsa embedding karşılaştırması
isteğe bağlı ikinci bir ölçü olarak eklenir (Emine, Aleyna). Sapma final raporunda yazılır.

## K-003 — Web yığını

API: FastAPI. Arayüz: statik HTML, CSS ve sade JavaScript; çerçeve ve derleme adımı yok. Gerekçe: proof
sayfası arşivin sunucusu olmadan açılabilmeli (S7); statik dosya bunu en basit yoldan sağlar.

## K-004 — Depolama

Arşivin grafiği Oxigraph'ta (`data/graph/`), timestamp kuyruğu SQLite'ta (`data/noteproof.sqlite`),
not dosyaları ve çıkarılan metin dosya sisteminde (`data/notes/`, `data/text/`). Kuyruğun Oxigraph'a
taşınması bu dönemin kapsamında değildir.

## K-005 — Dil modeli sağlayıcısı

Verildi (27 Kasım, Aleyna). Sağlayıcı: **Groq**. Model: **`openai/gpt-oss-20b`**. Gerekçe ve aday
karşılaştırması: ALY-R2 belgesi (PR #27). Ölçütler: Türkçe not metninde doğruluk, JSON çıktısı, öğrenci
bütçesi, API anahtarının CI'da kullanılabilmesi.

- API anahtarı repoya girmez. Yerelde `.env` içindeki `NOTEPROOF_LLM_API_KEY`'de, CI'da aynı adlı GitHub
  secret'ında durur. CI anahtarını Arda kendi Groq hesabından oluşturur (hesabın Data Controls ayarında ZDR,
  yani verilerin saklanmaması açık) ve repoya secret olarak ekler; anahtar kimseyle paylaşılmaz.
- Kod `tagger/llm.py` içindeki `LLMClient` arayüzünün arkasında kalır; sağlayıcıya özel her şey o dosyadadır.
  Testler ağa çıkmadan `FakeLLM` ile çalışır. Sağlayıcı değişirse yalnızca `tagger/llm.py` ve `.env` değişir.

## K-006 — Yükleme sınırları

Kabul edilen türler: PDF, JPEG, PNG, düz metin, Markdown. En büyük dosya: 10 MB. Arşive yalnızca
öğrencinin kendi notu yüklenir. Yükleme kurallarının sahibi müşteridir (3. ve 4. sınıf öğrencileri);
Aysu bu sınırları onlarla teyit eder ve sonucu `docs/pilot/upload-rules.md`'ye yazar.

## K-007 — Hesaplar ve kimlik

Hesaplar takma adlıdır: öğrenci bir takma ad seçer, sistem bir kez gösterilen bir token üretir; token
özetlenerek saklanır. Gerçek isim, öğrenci numarası, e-posta istenmez ve saklanmaz. Okul girişi, e-posta
doğrulaması gibi gerçek kimlik denetimi kapsam dışıdır.

Takma ad kuralı (Arda, 28 Kasım): küçük harfe çevrilir; 3–32 karakter, yalnızca `a-z`, `0-9`, `_` ve `-`.
Türkçe karakter ve boşluk yoktur; böylece hesap IRI'si temiz kalır ve "Ali" ile "ali" iki ayrı hesap
olmaz. Token özetleri `data/accounts.sqlite`'ta durur, grafiğe girmez (`02` bölüm 2 ve 7).

## K-008 — Proof sayfasının zincir kontrolü

Verildi (29 Kasım; Erdener önerdi, Burak doğruladı, #67). Tarayıcı, işlemin OP_RETURN çıktısını ve blok
zamanını mempool.space'in signet API'sinden okur: `https://mempool.space/signet/api` (Esplora biçimi,
`GET /tx/{txid}`). İşlemin bağlantısı `https://mempool.space/signet/tx/<txid>` gezginine açılır. Yedek:
`https://blockstream.info/signet/api` (aynı biçim); mempool.space'e ulaşılamazsa ona geçilir. İkisi de
tarayıcıdan erişime izin veriyor (`Access-Control-Allow-Origin: *`). Doğrulama BRK-5'in gerçek işlemiyle
yapıldı (blok 332973): kök OP_RETURN çıktısında, blok hash'i ve zamanı proof'la aynı. Adresler
`web/js/config.js`'tedir. Regtest demolarında public node olmadığı için sayfa çevrimdışı kontrolü yapar ve
"zincir kontrolü bu ağda yapılamıyor" der.

## K-009 — Kişisel ilerleme dosyaları

`BURAK_ILERLEME.md` gibi kişisel dosyalar `main`'e girmez. Her üyenin ilerleme ve work log taslağı
`docs/worklog/<slug>.md` dosyasında tutulur; bu dosya `main`'e girer ve yalnızca o üye düzenler.

## K-010 — Kural setinin yeri

Verildi (27 Kasım). Kural seti repodadır: `AGENTS.md` kökte, diğer dosyalar `docs/rules/` altında. Zip ile
dağıtım kalktı. Gerekçe: proje zaten açıkça yapay zekâ destekli yürüyor; kuralların repoda olması herkesin
aynı sürümle çalışmasını `git` ile sağlıyor, değişiklikleri PR review'una bağlıyor ve repo klasöründe çalışan
araçların kökteki `AGENTS.md`'yi kendiliğinden okumasını sağlıyor. Kural setinin sorumlusu Erdener'dir;
değişiklikleri yalnızca o yapar (`04` bölüm 6).

## K-011 — Arama yanıtı

Verildi (4 Aralık; Erdener önerdi, Arda onayladı). D7'nin ikinci yarısı ("answers that cite the notes", ERD-8)
ayrı bir uç noktadır: `GET /api/search/answer`. Arama yanıtı beklemez; yanıt gelmezse arama sayfası bugünküyle
aynıdır. Model yalnızca aramanın bulduğu notların başlığını, konularını ve özetini görür; her cümle not
numaralarıyla döner. Kod atıfsız cümleyi, aramada olmayan nota atıf yapan cümleyi ve atıf yaptığı notlarla
ortak anlamlı sözcüğü olmayan cümleyi atar. Model K-005'teki istemcidir (`tagger.llm.client_from_env`).
Özellik `NOTEPROOF_SEARCH_ANSWERS` ile açılır, varsayılan kapalı: pilotta (5–9 Aralık) Groq kotası etiket
önerilerine kalsın diye. Açmak ekibin kararıdır. Aynı arama aynı notlarla tekrarlanırsa yanıt bellekten verilir.

## K-012 — Final teslim tarihi

Verildi (5 Aralık; Erdener ekibe duyurdu). Final teslim 11 Aralık Cuma'dan 9 Aralık Çarşamba'ya çekildi.
`05` bölüm 3'teki final kapıları aynen geçerli; hiçbiri kaldırılmadı. Faz 4 sıkıştırıldı: pilotun arama
aşaması 6–8 Aralık, geri bildirim formu 8 Aralık 22:00'de kapanır, raporlar 9 Aralık 12:00'ye, proposal ve
`v1.0.0` 9 Aralık 18:00'e kadar. 7 Aralık Pazartesi toplantısı yapılmaz; yerine herkes takvimdeki işinin
durumunu grupta yazar. Ayrıntılı takvim `05` bölüm 2, Faz 4'tedir.

## K-013 — Teslim saati ve kod dondurma

Verildi (9 Aralık; Arda önerdi, ekip grupta kabul etti). Teslim 10 Aralık Perşembe 23:55'tir. Kod dondurma
10 Aralık 12:00'dir: bundan sonra `main`'e yalnızca raporlar, proposal, work log ve teslim dosyası girer; acil
hata düzeltmesi Arda'nın onayıyla. Son work log kayıtları 10 Aralık 18:00'e kadar `main`'e girer; proposal
work log'u da içerdiği için Arda'nın final güncellemesi bundan sonra yapılır. `v1.0.0` kod dondurmadan sonra
atılır. Takvim `05` bölüm 2, Faz 4'tedir.

## K-014 — Teslim dosyasında ekip bilgileri

Verildi (9 Aralık; Erdener önerdi, Arda bu kuralın PR'ında onaylar). Dersin teslim sayfası `submission/` klasörüne ekip üyelerinin adını,
öğrenci numarasını ve okul e-postasını yazar. Bu bilgiler dersin istediği bilgilerdir ve proposal'da
(`proposal/proposal.md`, "Team, roles and work distribution") zaten bulunur; teslim dosyası yeni bir kişisel
veri eklemez. "Repoda kişisel veri yok" kuralı (`04` bölüm 11, DoD) kullanıcıların verisi içindir:
gönüllülerin ve not yazarlarının adı, numarası, yanıtları, takma ad eşleşmesi repoya girmez. `submission/`
dosyasına ekip üyeleri dışında kimsenin bilgisi yazılmaz.
