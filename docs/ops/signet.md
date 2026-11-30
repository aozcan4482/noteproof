# Signet node'u ve test coin'i

Görev: BRK-R2 (bölüm 1–5), BRK-5 (bölüm 6) · Sahibi: burak · İnceleyen: arda · Durum: tamam

Bu belge, günlük zaman damgasının yazılacağı Bitcoin signet node'unun nasıl kurulduğunu ve hazır olduğunun
nasıl doğrulandığını kayda geçirir. Proposal'daki eski kayıt (#10, "signet node'u kuruldu, faucet'ten coin
alındı") için repoda kanıt yoktu; bu iş sıfırdan yapıldı ve kanıtı bu belgedir.

**Bu belgede asla olmayacaklar:** RPC şifresi, cüzdan dosyası, özel anahtar ya da seed. RPC kullanıcı adı da
yazılmaz. Bunlar yalnızca node'un çalıştığı bilgisayarda durur.

## 1. Kurulum

| Ne | Değer |
| --- | --- |
| Yazılım | Bitcoin Core v32.1.0 (`bitcoind`, `bitcoin-cli`), macOS'ta `brew install bitcoin` |
| Veri klasörü | macOS: `~/Library/Application Support/Bitcoin/` (signet verisi `signet/` alt klasöründe) |
| Ağ | signet (mainnet'e bağlanılmaz; `anchor/daily.py` mainnet'i zaten reddeder) |
| RPC portu | 38332 (signet'in varsayılanı) |

`bitcoin.conf` (şifre ve kullanıcı adı burada gösterilmiyor):

```
signet=1
server=1
[signet]
rpcuser=<yerelde seçildi>
rpcpassword=<yerelde seçildi>
rpcport=38332
```

Kullanıcı adı ve şifre rastgele üretildi. Dosyanın izinleri yalnızca sahibine açık (`chmod 600`).

Başlatma ve durdurma:

```
bitcoind -signet -daemon
bitcoin-cli -signet stop
```

## 2. Senkron

Node'un bütün signet zincirini indirip doğrulaması gerekir. Bitene kadar `initialblockdownload` değeri `true`
kalır ve cüzdan bakiyesi tam görünmez.

| Zaman (UTC) | `chain` | `blocks` / `headers` | `verificationprogress` | `initialblockdownload` |
| --- | --- | --- | --- | --- |
| 2026-11-20 08:51 | signet | 0 / 0 | 0.00 | true (başlatıldı) |
| 2026-11-23 15:38 | signet | 236475 / 332169 | 0.45 | true |
| 2026-11-24 08:59 | **signet** | 332266 / 332266 | 1.00 | **false** (senkron tamam) |

Not: Node 20 Kasım'da ve 23–24 Kasım gecesi bilgisayar kapandığı için durdu; her seferinde kaldığı yerden
yeniden başlatıldı. Node kapalıyken günlük iş çalışamaz; zamanlayıcı betiği node'u kendisi başlatır (`docs/ops/daily.md`).

Kontrol komutu:

```
bitcoin-cli -signet getblockchaininfo
```

## 3. Cüzdan

| Ne | Değer |
| --- | --- |
| Cüzdan adı | `noteproof` (`.env` içindeki `NOTEPROOF_RPC_WALLET` ile aynı) |
| Tür | Descriptor cüzdanı, Bitcoin Core'un varsayılanı |
| Açılışta yükleme | Açık: node her başladığında `noteproof` cüzdanı kendiliğinden yüklenir |
| Faucet adresi | `tb1p60zdl7zrp8uh8h8jj9wz992ta8pwqx8j2e4htj2xf5jsasft9amsy3xpk9` (bech32m) |

Adres herkese açık bir bilgidir; zincirde zaten görünür. Cüzdanın özel anahtarları yalnızca veri klasöründe durur.

Oluşturma komutları:

```
bitcoin-cli -signet createwallet noteproof
bitcoin-cli -signet -rpcwallet=noteproof getnewaddress "faucet" bech32m
```

## 4. Test coin'i (faucet)

| Ne | Değer |
| --- | --- |
| Faucet | `alt.signetfaucet.com` (ana site `signetfaucet.com` 2026-11-23'te yanıt vermiyordu) |
| İstek zamanı (UTC) | 2026-11-23, yaklaşık 15:45 |
| Onaylanan işlem (txid) | `0c4af8b479c714196b0df09b99e945893f349b9276bfa34e811dc9cb76bb39a5` · 1.858.050 sat · blok 332171 · 2026-11-23 15:50:37 UTC |
| Bakiye | 0,0185805 signet BTC (`trusted`, 2026-11-24 08:59 UTC) |

Not: Faucet sayfası istekten hemen sonra `b325287d…6a6175d8` kimlikli, 3.353.611 sat'lık onaysız bir işlem
gösterdi. Bu işlem bloğa girmedi; beş dakika sonra yukarıdaki işlem onaylandı. Faucet'in ilk işlemini başka
bir işlemle değiştirdiği düşünülüyor; public API istek sınırına takıldığı için bu doğrulanamadı. Cüzdana
onaylı olarak gelen tek işlem yukarıdakidir.

Bakiye kontrolü:

```
bitcoin-cli -signet -rpcwallet=noteproof getbalances
```

## 5. BRK-R2 kabul ölçütü

- [x] `getblockchaininfo` çıktısında `chain: signet` ve `initialblockdownload: false` (bölüm 2)
- [x] Cüzdan bakiyesi sıfırdan büyük: 0,0185805 signet BTC (bölüm 4)
- [x] Coin'in hangi faucet'ten ne zaman alındığı yazılı (bölüm 4)
- [x] Şifre, cüzdan dosyası ve özel anahtar belgede yok

## 6. İlk gerçek günlük timestamp (BRK-5)

2026-11-29'da üç test notu kuyruğa alındı ve `python -m anchor.daily` ile signet'e yazıldı. K-001 kapandığı için
proof'lardaki namespace (`https://github.com/aozcan4482/noteproof/ns#`) kalıcıdır.

| Ne | Değer |
| --- | --- |
| Notlar | `docs/ops/brk5/notes/test-note-1.txt`, `-2.txt`, `-3.txt` (`.gitattributes` ile byte byte korunur) |
| Merkle kökü | `4d2c9fa465b4b4eac73dd43acd859c7ea9771b74783a75770370f8cfadd4dbfa` (3 yaprak; 3. not tek kaldığı için bir üst seviyeye taşındı, path'i 1 adım) |
| İşlem (txid) | `3285188fb91a73cb32dbea1ebd5a2a6a4340ee6ac538822cd91e5a9237acb966` |
| OP_RETURN çıktısı | `6a20` + kök (34 byte); işlemde başka OP_RETURN yok |
| Ücret | 310 sat, 154 vB (yaklaşık 2 sat/vB) |
| Gönderim | 2026-11-29 10:59:56 UTC |
| Blok | 332973 · `0000000f6bbe12a09608882c2bd7daeb1f084ba21ee6ac9d4ad6334955c4c312` · 2026-11-29 11:15:08 UTC |
| Proof'lar | `docs/ops/brk5/proofs/test-note-<n>.proof.json` (`data/proofs/<hash>.json`'ın kopyası) |
| Bakiye sonrası | 0,0185774 signet BTC |

İşlem herkese açık bir gezginde de görülebilir: `https://mempool.space/signet/tx/<txid>`. Hangi public servisin
proof sayfasında kullanılacağı ayrı bir karardır (K-008, BRK-6).

### Adımlar

1. Node'u başlat ve güncel olduğunu kontrol et (`initialblockdownload: false`, `blocks` = `headers`):

   ```
   bitcoind -signet -daemon
   bitcoin-cli -signet getblockchaininfo
   ```

2. Notların SHA-256 hash'lerini kuyruğa al (`Store.enqueue`, 02 bölüm 5.5; kayıt servisi bunu her onaylanan not için yapar):

   ```
   python - <<'PY'
   import hashlib, pathlib
   from anchor.store import Store
   s = Store(None)  # data/noteproof.sqlite
   for f in sorted(pathlib.Path("docs/ops/brk5/notes").glob("*.txt")):
       s.enqueue(hashlib.sha256(f.read_bytes()).hexdigest())
   PY
   ```

3. RPC bilgilerini ortam değişkenine ver (`NOTEPROOF_RPC_USER`, `NOTEPROOF_RPC_PASSWORD`, `NOTEPROOF_RPC_WALLET=noteproof`;
   değerler `bitcoin.conf`'ta, belgeye yazılmaz) ve günlük işi çalıştır:

   ```
   python -m anchor.daily
   ```

   İş işlemi gönderir, bir onay gelene kadar 30 saniyede bir kontrol eder ve proof'ları `data/proofs/` altına yazar.
   Çıktı: `Batch 1: kök 4d2c9fa4… -> txid 3285188f… (blok 332973)`.

4. Proof'ları doğrula:

   ```
   python - <<'PY'
   import hashlib, json, pathlib
   from anchor.proof import verify_offline, verify_on_chain
   from anchor.rpc import BitcoinRPC
   rpc = BitcoinRPC.from_env()
   for n in (1, 2, 3):
       note = pathlib.Path(f"docs/ops/brk5/notes/test-note-{n}.txt").read_bytes()
       proof = json.loads(pathlib.Path(f"docs/ops/brk5/proofs/test-note-{n}.proof.json").read_text())
       print(n, verify_offline(proof, note), verify_on_chain(proof, rpc))
   PY
   ```

### Sonuç

| Not | `verify_offline` | `verify_on_chain` | Tarayıcı (`web/js/verify.js`, `verifyProof`) | Bir byte değişince |
| --- | --- | --- | --- | --- |
| test-note-1 | geçti | geçti | `ok: true` | `hash eşleşmiyor` |
| test-note-2 | geçti | geçti | `ok: true` | `hash eşleşmiyor` |
| test-note-3 | geçti | geçti | `ok: true` | `hash eşleşmiyor` |

### İlk denemede çıkan sorun: ücret tahmini

İlk çalıştırmada `fundrawtransaction` şu hatayı verdi: `Fee estimation failed. Fallbackfee is disabled.` Node yeni
başladığında ücret tahmini için yeterli blok görmemiş oluyor. İşlem gönderilmeden durdu; batch `built` olarak kaldı ve
ikinci çalıştırmada kaldığı yerden devam etti (yarıda kalan batch'ler önce bitirilir).

Çözüm, `bitcoin.conf`'un `[signet]` bölümüne yedek ücret eklemek (regtest testi de `-fallbackfee` kullanır):

```
fallbackfee=0.00002
```

Bu, ücret tahmini yokken 2 sat/vB demektir. Ayarlandıktan sonra node yeniden başlatılır.

### BRK-5 kabul ölçütü

- [x] Onaylı bir signet txid: `3285188f…acb966`, blok 332973
- [x] Üretilen proof'lar `verify_offline` ve `verify_on_chain`'den geçiyor (üç not da)
- [x] txid ve adımlar bu belgede
