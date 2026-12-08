# Günlük timestamp: zamanlama ve işletim kılavuzu

Görev: BRK-7 · Sahibi: burak · İnceleyen: arda · Durum: kabul tamam (launchd ile 6, 7 ve 8 Ara gecelerinde art arda kendiliğinden damgaladı; bölüm 5)

Bu belge, her gün 23:00'te kuyruktaki notları signet'e yazan günlük işin nasıl zamanlandığını ve bir şey ters
gittiğinde ne yapılacağını anlatır. Node kurulumu ve cüzdan: `docs/ops/signet.md`. Signet kullanılamazsa yedek
demo: `docs/ops/demo-regtest.md`.

**Bu belgede asla olmayacaklar:** RPC kullanıcı adı ve şifresi, cüzdan dosyası, özel anahtar.

## 1. Her gece ne olur

Zamanlayıcı her gün 23:00'te (bilgisayarın yerel saati, Türkiye: UTC+3) `docs/ops/noteproof-daily.sh` betiğini
çalıştırır. macOS'te zamanlayıcı launchd'dir: Mac 23:00'te uykudaysa iş, Mac uyandığında bir kez çalışır. Linux'ta cron'dur.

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

3. **macOS:** zamanlayıcıyı kur (şifre istemez):

   ```
   bash docs/ops/install-daily-macos.sh
   ```

   Betik `~/Library/LaunchAgents/noteproof.daily.plist` dosyasını yazar, launchd'ye yükler ve varsa eski cron
   satırını kaldırır. Kontrol: `launchctl print gui/$(id -u)/noteproof.daily | grep -E 'state|runs|last exit'`.
   İşi hemen bir kez çalıştırmak için: `launchctl kickstart gui/$(id -u)/noteproof.daily`.
   Kaldırmak için: `bash docs/ops/install-daily-macos.sh --uninstall`.

   **Neden cron değil:** cron, bilgisayar 23:00'te uykudaysa o geceki işi hiç çalıştırmaz ve sonradan da çalıştırmaz.
   2 ve 3 Aralık gecelerinde Mac pilde ve uykudaydı, iki gece de iş kaçtı ve not kuyrukta bekledi. launchd'nin takvimli
   işi ise uyku yüzünden kaçırılırsa Mac uyandığında çalışır. İş `caffeinate -i` ile başlar: sürerken Mac boşta
   kaldığı için uyumaz.

   **Linux:** `crontab -e`, açılan dosyaya şu satır (repo yolu kendi bilgisayarındaki); kontrol: `crontab -l`.

   ```
   0 23 * * * /bin/bash /home/<kullanıcı>/code/noteproof/docs/ops/noteproof-daily.sh
   ```

4. **Bilgisayar 23:00'te uyanık olsun.** launchd kaçan işi sonradan çalıştırır, ama o zaman notlar sabaha kalır ve
   O1'in 24 saat sınırına yaklaşır. macOS'te her gün 22:55'te uyanma (şifre ister, bir kez yapılır):

   ```
   sudo pmset repeat wakeorpoweron MTWRFSU 22:55:00
   ```

   Kontrol: `pmset -g sched`. Dizüstü bilgisayar **fişe takılı ve kapağı açık** kalmalı: pilde ve kapak kapalıyken
   macOS 22:55'te yalnızca birkaç saniye uyanıp yeniden uyur (2 ve 3 Aralık gecelerinde böyle oldu). Pilot boyunca
   (5–9 Ara) Mac akşamları fişte ve kapağı açık kalır. Linux'ta bilgisayar açık kalır.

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
| Bilgisayar 23:00'te kapalı ya da uykudaydı | macOS (launchd): o gece satır yok, Mac uyandığında `=== Günlük iş başladı` satırı gelir. Linux (cron): o gece için hiç satır yok | macOS: hiçbir şey, iş uyanınca çalışır; sabah günlükte o satırı kontrol et. Linux: betiği elle çalıştır. Kuyruk durur, hiçbir not kaybolmaz | 2 ve 3 Ara, signet: cron ile gerçekten oldu (Mac pilde, kapak kapalı, 22:55'te birkaç saniye uyandı), iki gece de iş kaçtı. 4 Ara, signet, launchd: Mac pilde ve uykudaydı (22:55'te 7 saniye uyandı, `pmset -g log`); 23:07'de uyandığında iş kendiliğinden çalıştı (`=== Günlük iş başladı` 23:07:31, kuyruk boştu, çıkış 0) |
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
Gece zamanlayıcının çalıştırdığı işin txid'si sabah günlükten bu tabloya yazılır.

| Gece | Not sayısı | txid | Blok | Elle müdahale |
| --- | --- | --- | --- | --- |
| 30 Kas | 1 | `c769854c84390a5b165fc5fb88cf06a3cdde5be53f7b35d7dc21951f5bf0e440` | 333167 | yok |
| 1 Ara | 1 | `51bd9c28ac199294264a7d415b85961681ef79ef8ac2ec58a2399d02bf445c03` | 333308 | yok |
| 2 Ara | 1 (kuyrukta kaldı) | — | — | çalışmadı: Mac pilde ve kapağı kapalıydı; 22:55'teki uyanma 8 saniye sürdü, 23:00'te Mac uykudaydı (`pmset -g log`). Kod çalışmadı, hata vermedi |
| 3 Ara | 1 (kuyrukta kaldı) | — | — | çalışmadı: aynı neden (Mac pilde, %66, uykuda; cron kaçan işi çalıştırmadı) |

Kabul ölçütü: üç gece de "Elle müdahale" sütunu "yok" ve her txid onaylı.

Sonuç (4 Ara): iki gece (30 Kas, 1 Ara) elle müdahale olmadan geçti, ikisinin işlemi de onaylı ve proof'ları
internetsiz doğrulandı. Sonraki iki gece (2 ve 3 Ara) bilgisayar uykudaydı ve cron işi çalıştırmadı; ölçüt tutmuyor.
4 Ara'da zamanlayıcı launchd'ye taşındı (bölüm 2) ve kuyrukta bekleyen not launchd'nin elle tetiklenmesiyle
(`launchctl kickstart`) zincire yazıldı: node kapalıydı, betik açtı; batch 4, txid
`2b7d0f5c007a2c6d585c8f33015ca6f56616761f216d8dd0597c111eaa24278e`, blok 333681, çıkış 0. Bu bir kabul gecesi değildir. Kabul, launchd ile art arda 3 gecenin yeniden geçmesiyle verilir; geceler aşağıya eklenir.

| Gece (launchd) | Not sayısı | txid | Blok | Elle müdahale |
| --- | --- | --- | --- | --- |
| 4 Ara | 0 (kuyruk boş) | — | — | yok. Mac 23:00'te uykudaydı; iş 23:07'de Mac uyanınca çalıştı. Kuyruk boş olduğu için kabul gecesi sayılmaz |
| 5 Ara | 0 (kuyruk boş) | — | — | yok. İş 23:00'te çalıştı; pilot yüklemeleri 6 Ara'da başladığı için kuyruk boştu. Kabul gecesi sayılmaz |
| 6 Ara | 26 (pilot: 24 gönüllü notu ve 2 kabul notu) | `65b9677935223ba8a0bd6eebed21e3d4121ba9defebdb5b9ae52a1888971f2e1` | 334056 | yok |
| 7 Ara | 5 (kabul notları) | `0470580bf9854cf9f7c253996337ea94ee45d2fb5bcbdba444f65733051a3f19` | 334199 | yok |
| 8 Ara | 1 (kabul notu) | `cbd980db4dfee58aa2f9442582c1b4a58cebde64489a9ffc27306c767e0a83b5` | 334353 | yok |

Sonuç (8 Ara): 6, 7 ve 8 Ara gecelerinde iş launchd ile 23:00'te kendiliğinden çalıştı, elle müdahale olmadı ve üç
işlem de onaylı (batch 5, 6, 7). Bu üç batch'teki 32 notun proof'u, not dosyalarıyla `verify_offline` ile
internetsiz doğrulandı (32 geçerli, 0 geçersiz). Kabul ölçütü karşılandı.
