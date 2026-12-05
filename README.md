# NoteProof

**Öğrencilerin kendi ders notları için Bitcoin zaman damgalı, yapay zekâ ile etiketlenmiş bir arşiv.**

SEN0401 — Special Topics in Software Engineering (Blockchain), 2026-2027 Güz dönemi ekip projesi.
Müşteri: İstanbul Kültür Üniversitesi Yazılım Mühendisliği 3. ve 4. sınıf öğrencileri.

## Proje ne yapar

Öğrenci notunu (PDF, fotoğraf ya da metin) yükler. Sistem:

1. Notun SHA-256 hash'ini hesaplar ve kimin ne zaman kaydettiğini PROV-O ile tutar.
2. Bir yapay zekâ, notun dersini, konularını ve iki cümlelik özetini ortak bir SKOS sözlüğünden **önerir**;
   yazar onaylamadan hiçbir etiket kaydedilmez.
3. Not önceki notlara çok benziyorsa **"Olası kopya"** uyarısı gösterir ve önceki notun kanıtına bağlar.
4. Günde bir kez, o günün bütün hash'lerinden bir Merkle ağacı kurar ve yalnızca 32 byte'lık kökü
   Bitcoin **signet** ağına OP_RETURN çıktısı olarak yazar. Her not kendi Merkle path'ini (proof) alır.
5. Okuyucular notları ders ve konuya göre arar; arama alt konuları da kapsar.
6. Herkes, hesap açmadan ve arşivin sunucusu kapalıyken bile, bir not dosyasını proof sayfasında
   Bitcoin işlemine karşı kontrol edebilir.

**Neyi kanıtlamaz:** zaman damgası, dosyanın o tarihte var olduğunu ve hangi hesabın kaydettiğini gösterir;
notu ilk kimin yazdığını göstermez. Sistem intihal kararı vermez.

Zincire not içeriği, isim ya da öğrenci numarası gitmez. Hesaplar takma adlıdır; gerçek kimlik istenmez.

## Modüller ve sahipleri

| Klasör | İçerik | Sahip | İkinci (reviewer) |
| --- | --- | --- | --- |
| `anchor/` | Bitcoin timestamp servisi: Merkle ağacı, OP_RETURN, kuyruk, günlük iş, proof | Burak Sami Şirin | Arda Özcan |
| `copywarn/` | Kopya uyarısı (karakter 5-gram kosinüs ve kelime 3-shingle containment, K-002) | Emine Esra Çiçek | Aleyna Cebeci |
| `evalset/` | Değerlendirme seti (60 not, 20 planted copy) ve ölçüm betikleri | Emine Esra Çiçek | Aleyna Cebeci |
| `core/` | Ortak çekirdek: namespace, IRI üreticiler, hash, ayarlar, grafik deposu | Arda Özcan | Burak Sami Şirin |
| `register/` | Kayıt servisi ve HTTP API (FastAPI); web sayfalarını da sunar | Arda Özcan | Burak Sami Şirin |
| `ontology/`, `shapes/` | Not ontolojisi, SKOS ders ve konu sözlüğü, SHACL shape'leri | Eylem Sarıbal | Aleyna Cebeci |
| `tagger/` | Metin çıkarma (PDF, OCR), dil modeli istemcisi, etiket önerisi | Aleyna Cebeci | Eylem Sarıbal |
| `search/` | SPARQL arama servisi ve `GET /api/search` | Erdener Çimen | Aysu Akdüzen |
| `web/` | Statik sayfalar: arama, yükleme, proof; tarayıcıda proof doğrulama | Erdener Çimen | Aysu Akdüzen |
| `docs/acceptance/`, `docs/pilot/` | Kabul senaryoları, pilot planı ve sonuçları | Aysu Akdüzen | Emine Esra Çiçek |
| `proposal/` | Proposal ve SHA-256 zincirli work log | Arda Özcan | Erdener Çimen |

Testler `tests/<paket>/` altında durur ve paketin sahibine aittir. Ortak yapılandırma
(`pyproject.toml`, `.gitignore`, `.github/`) Burak'ındır. Bir klasörün sahibi olmayan üye o klasörde
dosya oluşturmaz ve değiştirmez; değişiklik isteği sahibine iletilir.

Belgeler: `docs/analysis/` (üyelerin analiz ve taslakları), `docs/ops/` (signet node'u ve işletim),
`docs/reports/` (test ve değerlendirme raporları), `docs/worklog/<üye>.md` (her üyenin devir notu ve
work log taslakları).

## Kurulum

Gerekenler: Git, GitHub Desktop, Python 3.11 ya da üstü (ekip 3.12 kullanır), tarayıcı testleri için
Node.js 22 ya da üstü.

```
# 1. Repoyu klonla: GitHub Desktop → File → Clone repository → aozcan4482/noteproof
#    (Yol içinde OneDrive ya da iCloud gibi eşitlenen bir klasör olmasın.)

# 2. Repo kökünde sanal ortam (bir kez)
py -3.12 -m venv .venv            # Windows
python3.12 -m venv .venv          # macOS

# 3. Sanal ortamı etkinleştir (her yeni terminalde)
.venv\Scripts\Activate.ps1        # Windows (PowerShell)
source .venv/bin/activate         # macOS

# 4. Bağımlılıklar (bütün modüller ve test araçları)
python -m pip install --upgrade pip
python -m pip install -e ".[dev,all]"
```

Windows'ta 3. adımda "running scripts is disabled" hatası gelirse bir kez
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` çalıştırılır. Okul ya da iş bilgisayarında bu reddedilirse
yalnızca o pencere için `Set-ExecutionPolicy -Scope Process Bypass` yazılır. Satırın başında `(.venv)` görünmelidir.

Windows'ta 2. adımda `py` bulunamazsa Python kurulu değildir (`python --version` Microsoft Store'u açar ya da hata
verir). `winget install -e --id Python.Python.3.12` ile kurulur; ardından **PowerShell penceresi kapatılıp yeniden
açılır**, yoksa açık pencere yeni kurulan `py`'yi görmez. Yeni pencerede de bulunamazsa:
`& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -m venv .venv`.

Repo kökünde bir `.env` dosyası oluştur (repoya girmez). Herkes için tek satır yeterlidir
(PowerShell'de: `Set-Content .env "NOTEPROOF_DATA_DIR=./data"`):

```
NOTEPROOF_DATA_DIR=./data
```

İsteğe bağlı ayarlar (yalnızca o parçayı çalıştıracaksan):

| Ne için | Değişkenler | Yoksa ne olur |
| --- | --- | --- |
| Yapay zekâ etiket önerisi (K-005: Groq) | `NOTEPROOF_LLM_PROVIDER=groq`, `NOTEPROOF_LLM_MODEL=openai/gpt-oss-20b`, `NOTEPROOF_LLM_API_KEY` | Yükleme çalışır, öneri gelmez; ders ve konu listeden seçilir |
| Günlük Bitcoin timestamp (signet) | `NOTEPROOF_RPC_URL`, `NOTEPROOF_RPC_USER`, `NOTEPROOF_RPC_PASSWORD`, `NOTEPROOF_RPC_WALLET` | Notlar kaydedilir, proof "Beklemede" kalır |
| Arama sonucunun üstünde notlardan kısa yanıt (K-011) | Yapay zekâ satırındaki üç değişken ve `NOTEPROOF_SEARCH_ANSWERS=1` | Arama çalışır, yanıt kutusu görünmez |
| Fotoğraftan metin (OCR) | Bilgisayara Tesseract kurulur (`tur` ve `eng` dil paketleriyle) | Fotoğraf kaydedilir ama metni çıkmaz; o not için öneri ve kopya uyarısı çalışmaz |

Uygulama `.env` dosyasını kendisi okumaz. Bu değişkenleri, uygulamayı başlatacağın PowerShell penceresinde
tanımla (örnek: `$env:NOTEPROOF_SEARCH_ANSWERS = "1"`); API anahtarını `$env:NOTEPROOF_LLM_API_KEY = Read-Host`
ile yapıştır ve ardından `cls` ile ekranı temizle. Değişkenler o pencere kapanınca silinir.

Bitcoin Core'un kurulumu ve signet node'u `docs/ops/signet.md`'dedir. API anahtarı, RPC şifresi ve cüzdan
dosyası hiçbir zaman repoya girmez.

## Uygulamayı çalıştırma

Repo kökünde, sanal ortam etkinken:

```
python -m uvicorn register.app:app --reload --port 8000
```

| Adres | Ne |
| --- | --- |
| `http://localhost:8000/` | Arama: ders ve konuya göre (alt konular dahil) ve metinle |
| `http://localhost:8000/upload.html` | Not yükleme: takma adlı hesap, öneriler, onay, kayıt |
| `http://localhost:8000/proof.html` | Proof kontrolü: not dosyası + kanıt dosyası, hesap gerekmez |
| `http://localhost:8000/api/health` | Sağlık kontrolü: `{"status": "ok"}` |
| `http://localhost:8000/api/docs` | HTTP API'nin otomatik belgesi |

Çalışma verisi (`data/`: notlar, grafik deposu, kuyruk, proof'lar) ilk kayıtta oluşur ve repoya girmez.
Arayüz verileri kayıt servisinden okur. Kayıt servisinde henüz olmayan bir uç nokta `web/js/config.js`'teki
`MOCK_ENDPOINTS` listesine yazılırsa arayüz onu `web/mock/` altındaki örnek yanıttan okur.

Sayfalara sunucu olmadan bakmak için `web/js/config.js`'te `USE_MOCK = true` yapılır ve `web/` klasöründe
`python -m http.server 8000` çalıştırılır; bütün veriler `web/mock/`'tan gelir. Bu değişiklik commit edilmez.

Günlük timestamp işi (Bitcoin Core bağlantısı gerekir):

```
python -m anchor.daily
```

Gün içinde kaydedilen bütün notların hash'lerinden Merkle ağacı kurar, kökü signet'e OP_RETURN ile yazar ve
her not için `data/proofs/<hash>.json` proof dosyasını üretir.

## Testleri çalıştırma

Repo kökünde, sanal ortam etkinken:

```
python -m pytest -q     # Python modülleri
node --test             # tarayıcı kodu (tests/web/)
```

Son satırda `failed` olmamalıdır. Bazı testler bilgisayarda olmayan bir şey istediği için kendiliğinden
atlanır (`skipped`): gerçek `bitcoind` (`@pytest.mark.regtest`), Tesseract ya da dil modeli anahtarı.
`node --test`'e klasör adı verilmez; Node 22 ve üstü `node --test tests/web/` biçimini kabul etmez.

Hedef ölçümleri (proposal'daki objective'ler):

```
python -m evalset.run_copywarn    # O5: planted copy'lerin yakalanma oranı
python -m evalset.run_tagger      # O3: düzeltilmeden kabul edilen konu önerileri (dil modeli anahtarı gerekir)
```

## Katkı kuralları (özet)

- `main`'e doğrudan commit atılmaz. Her görev kendi branch'inde yapılır ve PR ile `main`'e girer:
  **bir görev → bir branch → bir PR → `main` → branch silinir.**
- Branch adları: `feature/S<no>-<kısa-ad>`, `infra/<kısa-ad>`, `docs/<kısa-ad>`, `fix/<kısa-ad>`, `log/<üye>-<no>`.
- Commit mesajları İngilizce; açıklamada `Task: <görev> (part|done)` satırı bulunur.
- Merge yöntemi: merge commit (squash yok). Merge'i Burak yapar; onaydan 24 saat sonra PR sahibi de
  merge edebilir. Work log PR'larını sahibi merge eder.
- `proposal/proposal.json` elle düzenlenmez; work log kayıtları yalnızca Proposal Workbench ile eklenir.
- Repoya girmeyenler: `data/`, `.env`, `.venv/`, cüzdan dosyaları, API anahtarları, gerçek isim ve öğrenci
  numarası, anket ham verisi.

## Ekip kuralları

Ekibin ayrıntılı çalışma kuralları (proje kapsamı, mimari sözleşmeler, kod kuralları, git akışı, takvim,
kararlar ve her üyenin görev listesi) repodadır: giriş dosyası kökteki `AGENTS.md`, diğerleri `docs/rules/`
altında. Geçerli kurallar `main`'deki hâlidir. Kural setinin sorumlusu Erdener Çimen'dir (documentation lead);
değişiklikler `docs/rules-...` PR'larıyla yapılır.
