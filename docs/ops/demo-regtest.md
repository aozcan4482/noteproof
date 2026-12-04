# Yedek demo: regtest

Görev: BRK-7 · Sahibi: burak · İnceleyen: arda

Signet kullanılamazsa (node yetişmiyor, faucet çalışmıyor, sunum makinesinde internet yok) günlük timestamp
akışı aynı kodla, bilgisayarın içinde kurulan özel bir zincirde (regtest) gösterilir. Regtest'te bloklar
komutla üretilir; dakikalar değil saniyeler sürer. Gerçek signet işinden ayrı tutulur: ayrı bir veri klasörü
(`/tmp/np-demo`) ve ayrı bir node kullanır, signet cüzdanına ve `data/` klasörüne dokunmaz.

**Sınır:** Proof sayfası bloğu public signet servisinden okur (K-008); regtest bloğu orada yoktur. Regtest'te
proof internetsiz doğrulanır (`verify_offline`) ve zincir kontrolü yerel node'la yapılır (`verify_on_chain`).

## Adımlar

Repo kökünde, `.venv` etkinken (`source .venv/bin/activate`).

1. Regtest node'u ve iki cüzdan (biri madenci, biri NoteProof):

   ```
   mkdir -p /tmp/np-demo/node
   bitcoind -regtest -datadir=/tmp/np-demo/node -rpcport=18555 -port=18556 -rpcuser=demo -rpcpassword=demo -fallbackfee=0.0002 -listen=0 -daemon
   alias cli='bitcoin-cli -regtest -datadir=/tmp/np-demo/node -rpcport=18555 -rpcuser=demo -rpcpassword=demo'
   cli createwallet noteproof
   cli createwallet miner
   cli generatetoaddress 101 "$(cli -rpcwallet=miner getnewaddress)"
   cli -rpcwallet=miner sendtoaddress "$(cli -rpcwallet=noteproof getnewaddress)" 1
   cli generatetoaddress 1 "$(cli -rpcwallet=miner getnewaddress)"
   ```

   Regtest'in şifresi yalnızca bu demo içindir; signet'in şifresiyle ilgisi yoktur.

2. Günlük işi regtest'e yönlendir:

   ```
   export NOTEPROOF_DATA_DIR=/tmp/np-demo/data NOTEPROOF_RPC_URL=http://127.0.0.1:18555
   export NOTEPROOF_RPC_USER=demo NOTEPROOF_RPC_PASSWORD=demo NOTEPROOF_RPC_WALLET=noteproof
   ```

3. Kuyruğa not al. Kayıt sunucusu aynı `NOTEPROOF_DATA_DIR` ile açılırsa (`python -m uvicorn register.app:app --port 8000`)
   yükleme sayfasından; sunucusuz göstermek için doğrudan:

   ```
   python -c "import hashlib; from anchor.store import Store; Store(None).enqueue(hashlib.sha256(open('docs/ops/brk5/notes/test-note-1.txt','rb').read()).hexdigest())"
   ```

4. Günlük işi çalıştır. Regtest'te blok kendiliğinden çıkmadığı için ikinci bir terminalde 2 saniyede bir blok üret:

   ```
   while sleep 2; do cli generatetoaddress 1 "$(cli -rpcwallet=miner getnewaddress)" >/dev/null; done
   ```

   ```
   python -m anchor.daily --poll 1
   ```

   Çıktı: `Batch 1: kök … -> txid … (blok …)`; proof `/tmp/np-demo/data/proofs/<hash>.json`.

5. Proof'u doğrula:

   ```
   python - <<'PY'
   import hashlib, json, pathlib
   from anchor.proof import verify_offline, verify_on_chain
   from anchor.rpc import BitcoinRPC
   note = pathlib.Path("docs/ops/brk5/notes/test-note-1.txt").read_bytes()
   proof = json.loads(pathlib.Path(f"/tmp/np-demo/data/proofs/{hashlib.sha256(note).hexdigest()}.json").read_text())
   print(verify_offline(proof, note), verify_on_chain(proof, BitcoinRPC.from_env()))
   PY
   ```

   Beklenen: `(True, 'Hash ve Merkle path geçerli') (True, …)`.

6. Bitince: blok üreten döngüyü Ctrl+C ile durdur, `cli stop`, `rm -rf /tmp/np-demo`.

## Denendi

30 Kas 2026, macOS, Bitcoin Core v32.1.0: 1–6. adımlar yazıldığı gibi çalıştırıldı. `test-note-1.txt` blok 103'te
yazıldı; 5. adımın çıktısı `(True, 'Hash ve Merkle path geçerli') (True, 'Kök zincirde, işlem onaylı')`. Aynı gün
boş cüzdan ve takılan işlem durumları da regtest'te denendi (`docs/ops/daily.md` bölüm 4).
