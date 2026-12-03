# Günlük timestamp: zamanlama ve işletim kılavuzu

Görev: BRK-7 · Sahibi: burak · İnceleyen: arda · Durum: incelemede (2 gece kendiliğinden çalıştı, 1 gece Mac uykusu yüzünden kaçtı; bölüm 5)

Bu belge, her gün 23:00'te kuyruktaki notları signet'e yazan günlük işin nasıl zamanlandığını ve bir şey ters
gittiğinde ne yapılacağını anlatır. Node kurulumu ve cüzdan: `docs/ops/signet.md`. Signet kullanılamazsa yedek
demo: `docs/ops/demo-regtest.md`.

**Bu belgede asla olmayacaklar:** RPC kullanıcı adı ve şifresi, cüzdan dosyası, özel anahtar.

## 1. Her gece ne olur

cron her gün 23:00'te (bilgisayarın yerel saati, Türkiye: UTC+3) `docs/ops/noteproof-daily.sh` betiğini çalıştırır:

1. RPC bilgilerini yükler: repo kökünde `.env` varsa oradan (02 bölüm 8), yoksa `bitcoin.conf`'un `[signet]`
   bölümünden. Şifre ekrana ve günlüğe yazılmaz.
2. Signet node'u kapalıysa başlatır (`bitcoind -signet -daemon`) ve zincirin güncel olmasını en çok 20 dakika bekler.
3. `python -m anchor.daily`: kuyruk boşsa hiçbir şey göndermez. Doluysa Merkle kökünü tek bir işlemle yazar, bir onay
   bekler (6 blokta onay yoksa ücreti artırır) ve proof'ları `data/proofs/` altına yazar. Önceki gecelerden yarıda
   kalan batch varsa önce onu bitirir.
4. `python -m register.sync_proofs`: proof'ları kayıt servisinin grafiğine işler, notlar "Kanıtlandı" olur.
   Kayıt sunucusu açıksa depo kilitlidir; bu adım atlanır, çünkü sunucu proof'ları 5 dakikada bir kendisi eşitler (ARD-6).

Proof dosyaları önce geçici adla yazılıp tek adımda yerine konur; kayıt servisi hiçbir zaman yarım bir proof okumaz.

Çıkış kodları:

| Kod | Anlamı |
| --- | --- |
| 0 | Tamam (kuyruk boşsa da 0) |
| 1 | Node ya da cüzdan sorunu. Kuyruk ve yarıda kalan batch durur; bir sonraki çalışma devam eder |
| 2 | Ayar eksik (`.venv` yok, RPC bilgileri yok) |
| 3 | Başka bir günlük iş hâlâ çalışıyor; bu çalışma atlandı |

## 2. Kurulum (bir kez)

1. Proje ortamı: repo kökünde `.venv` (`docs/rules/06_KURULUM.md`). Betik `.venv/bin/python`'u kullanır.
2. Betiği elle bir kez çalıştır ve günlükte `=== Günlük iş bitti (çıkış 0)` satırını gör:

   ```
   bash docs/ops/noteproof-daily.sh
   tail -20 ~/Library/Logs/noteproof/daily.log
   ```

3. cron'a ekle: `crontab -e`, açılan dosyaya şu satır (repo yolu kendi bilgisayarındaki):

   ```
   0 23 * * * /bin/bash /Users/<kullanıcı>/code/noteproof/docs/ops/noteproof-daily.sh
   ```

   Kontrol: `crontab -l` bu satırı gösterir.
4. **Bilgisayar 23:00'te uyanık olmalı.** cron uyuyan bilgisayarda çalışmaz ve kaçan işi sonradan da çalıştırmaz.
   macOS'te her gün 22:55'te uyanma (şifre ister, bir kez yapılır):

   ```
   sudo pmset repeat wakeorpoweron MTWRFSU 22:55:00
   ```

   Kontrol: `pmset -g sched`. Dizüstü bilgisayar **fişe takılı ve kapağı açık** kalmalı: pilde ve kapak kapalıyken
   macOS 22:55'te yalnızca birkaç saniye uyanıp yeniden uyur ve 23:00'teki iş kaçar (2 Aralık gecesi böyle oldu).
   Linux'ta bilgisayar açık kalır.

Günlük dosyası: macOS'te `~/Library/Logs/noteproof/daily.log`, Linux'ta `~/.local/state/noteproof/daily.log`.
Günlüğe not içeriği değil yalnızca hash ve txid yazılır (03 bölüm 9).

## 3. Her sabah kontrol

```
tail -30 ~/Library/Logs/noteproof/daily.log
```

İyi bir gece şöyle biter:

```
… Node hazır: 333103 blok (0 sn beklendi)
Batch 4: kök 4d2c9fa4… -> txid 3285188f… (blok 332973)
… anchor.daily çıkış kodu: 0
… === Günlük iş bitti (çıkış 0)
```

Kuyruk boşsa `Kuyruk boş, bugün zincire yazılacak not yok.` yazar; bu da normaldir. txid'yi
`https://mempool.space/signet/tx/<txid>` adresinde görebilirsin.

`sync_proofs: bazı proof'lar atlandı … not grafikte kayıtlı değil` satırı, kayıt servisinden gelmeyen notlar
içindir (ör. BRK-5'in `docs/ops/brk5/` test notları). Bunlar her gece atlanır, sorun değildir. Kayıt servisinden gelen
bir not için bu satırı görürsen nedeni satırın sonunda yazar.

## 4. Bir şey ters giderse

Her durum bir kez denendi; "Denendi" sütunu nerede ve nasıl olduğunu söyler.

| Durum | Günlükte ne görürsün | Ne yapılır | Denendi |
| --- | --- | --- | --- |
| Node kapalı | `Node kapalı; başlatılıyor` ve ardından `Node hazır` | Hiçbir şey: betik node'u kendisi başlatır | 30 Kas, signet: node kapalıyken betik çalıştı, node'u açtı, 15 sn sonra iş tamamlandı |
| Node açılmıyor ya da yetişmiyor | `HATA: bitcoind başlatılamadı` ya da `node 1200 saniyede güncellenmedi` | Elle: `bitcoind -signet -daemon`, sonra `bitcoin-cli -signet getblockchaininfo` ile `blocks` = `headers` olana kadar bekle, sonra betiği elle çalıştır (aşağıda) | Kısmen: güncellik denetimi 30 Kas'ta signet'te çalıştı; 20 dakikalık zaman aşımı denenmedi |
| Bakiye bitti | `Bitcoin node hatası: RPC hata -4: The total exceeds your balance …` ve `Cüzdanda yeterli signet coin yok` | Faucet'ten coin al (`docs/ops/signet.md` bölüm 4, cüzdan adresi orada). Coin onaylanınca betiği elle çalıştır: yarıda kalan batch kaldığı yerden devam eder, notlar kaybolmaz | 30 Kas, regtest: boş cüzdanla iş durdu, batch `built` kaldı; coin gelince yeniden çalıştırma aynı batch'i bitirdi |
| İşlem takıldı (6 blok onay yok) | İş bekler; 6 blok sonra kendiliğinden `bumpfee` yapar ve yeni txid'yi bekler | Hiçbir şey. İş bu sırada kesildiyse (bilgisayar kapandı) bir sonraki çalışma eski ve yeni txid'lerin ikisini de izleyerek devam eder | 30 Kas, regtest: ilk işlem madencide bekletildi, 6 blok sonra ücret artırıldı, yeni işlem onaylandı (batch'te 2 txid) |
| Bilgisayar 23:00'te kapalı ya da uykudaydı | O gece için hiç satır yok | Ertesi sabah betiği elle çalıştır ya da ertesi geceyi bekle; kuyruk durur, hiçbir not kaybolmaz | 30 Kas, signet: betik elle çalıştırıldı. 2 Ara, signet: gerçekten oldu (Mac pilde, kapak kapalı, 22:55'te 8 sn uyandı); not kuyrukta kaldı |
| İki çalışma üst üste | `Başka bir günlük iş hâlâ çalışıyor … atlandı` (çıkış 3) | Hiçbir şey: ilk çalışma işi bitirir | 30 Kas: canlı bir kilitle ikinci çalışma 3 ile çıktı; ölü süreçten kalan kilit kendiliğinden temizlendi |
| Ücret tahmini yok | `Fee estimation failed. Fallbackfee is disabled.` | `bitcoin.conf` `[signet]` bölümüne `fallbackfee=0.00002`, node'u yeniden başlat (`docs/ops/signet.md` bölüm 6) | 29 Kas, signet (BRK-5) |

Elle çalıştırma (her durumda aynı):

```
bash docs/ops/noteproof-daily.sh
tail -30 ~/Library/Logs/noteproof/daily.log
```

Bakiye ve bekleyen işlem kontrolü:

```
bitcoin-cli -signet -rpcwallet=noteproof getbalances
bitcoin-cli -signet -rpcwallet=noteproof listtransactions "*" 5
```

Bir proof'un sonradan doğrulanması: `docs/ops/signet.md` bölüm 6, adım 4.

## 5. Kabul: art arda 3 gün kendiliğinden timestamp

Her gün 23:00'ten önce kuyrukta en az bir not olmalı. Pilot başlayana kadar not, kayıt sunucusundan
(`python -m uvicorn register.app:app --port 8000`, yükleme sayfası) sentetik bir test notu yüklenerek eklenir.
Gece cron'un çalıştırdığı işin txid'si sabah günlükten bu tabloya yazılır.

| Gece | Not sayısı | txid | Blok | Elle müdahale |
| --- | --- | --- | --- | --- |
| 30 Kas | 1 | `c769854c84390a5b165fc5fb88cf06a3cdde5be53f7b35d7dc21951f5bf0e440` | 333167 | yok |
| 1 Ara | 1 | `51bd9c28ac199294264a7d415b85961681ef79ef8ac2ec58a2399d02bf445c03` | 333308 | yok |
| 2 Ara | 1 (kuyrukta kaldı) | — | — | çalışmadı: Mac pilde ve kapağı kapalıydı; 22:55'teki uyanma 8 saniye sürdü, 23:00'te Mac uykudaydı (`pmset -g log`). Kod çalışmadı, hata vermedi |

Kabul ölçütü: üç gece de "Elle müdahale" sütunu "yok" ve her txid onaylı.

Sonuç (3 Ara): iki gece (30 Kas, 1 Ara) elle müdahale olmadan geçti, ikisinin işlemi de onaylı ve proof'ları
internetsiz doğrulandı. Üçüncü gece kodla ilgisi olmayan bir nedenle (bilgisayar uykudaydı) kaçtı; ölçüt tam olarak
tutmuyor. Kabul kararı inceleyicide (#83). Kaçan not ertesi gece kuyruktan işlenir.
