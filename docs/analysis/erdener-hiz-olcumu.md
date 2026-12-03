# Telefonda hız ölçümü: arama ve kanıt kontrolü

Görev: ERD-6 · Sahip: erdener · Kullanan: emine (`docs/reports/`) · Kural seti sürüm 3.3

Bu belge D10'un hız şartını ölçer: arama sonucu ve kanıt kontrolü telefonda 3 saniyenin altında olmalı
(Faz 3 kapısı, `05_PIPELINE.md` bölüm 2). Ölçüm 3 Aralık 2026'da, ağ ve işlemcisi yavaşlatılmış telefon
taklidiyle yapıldı.

## Sonuç

| Ölçüm | Deneme | Ortanca | En kötü | 3 saniye sınırı |
| --- | --- | --- | --- | --- |
| Arama: "Ara"dan 27 kartın ekranda görünmesine | 10 | 669 ms | 686 ms | Geçti |
| Kanıt kontrolü: "Kontrol et"ten sonucun görünmesine | 5 | 14 ms | 556 ms (ilk deneme) | Geçti |
| Kanıt kontrolü, signet zincir kontrolü dahil | 5 | 602 ms | 1540 ms (ilk deneme) | Geçti |

İki işlem de sınırın en az iki katı altında. Aramanın süresinin neredeyse tamamı ağ isteği
(`/api/search`: 628–656 ms); sayfanın kartları çizmesi 30–45 ms sürüyor. Kanıt kontrolünde dosyanın
doğrulanması tarayıcıda yapılıyor ve ağ beklemiyor; zincir kontrolündeki ~600 ms, mempool.space signet
servisine giden isteğin yavaş ağdaki süresi.

## Yöntem

**Ortam.** Kayıt servisi yerelde çalıştı (`python -m uvicorn register.app:app --port 8000`, `main` 94623cb).
Sayfalar Chrome'da açıldı ve geliştirici araçlarıyla telefon taklit edildi:

| Ayar | Değer |
| --- | --- |
| Ekran | Cihaz modu, 360 piksel genişlik |
| Ağ | Slow 4G (Chrome'un hazır ayarı) |
| İşlemci | 4x yavaşlatma (Performance sekmesindeki CPU ayarı) |

**Veri.** Yerel arşive `evalset/notes/` altındaki 27 değerlendirme notu, uygulamanın kendi yükleme
fonksiyonlarıyla (`web/js/api.js`: önizleme ve onay) kaydedildi. Arama ders ve konu seçilmeden yapıldı; böylece
27 notun hepsi listelendi, en ağır durum ölçüldü. Kanıt kontrolünde BRK-5'in gerçek signet kaydı kullanıldı:
`docs/ops/brk5/notes/test-note-1.txt` ve `docs/ops/brk5/proofs/test-note-1.proof.json` (blok 332973). Zincir
kontrolü gerçek mempool.space servisine gitti (K-008).

**Ölçüm.** Konsolda çalışan kısa bir betik düğmeye bastı ve `performance.now()` ile bitişe kadar geçen süreyi
ölçtü; denemeler arasında 1,5 saniye beklendi.

- Arama: bitiş, sonuç listesinin "meşgul" işaretinin (`aria-busy`) kalkması ve tarayıcının iki kare çizmesi.
  Ayrıca her denemede `/api/search` isteğinin kendi süresi (`PerformanceResourceTiming`) ve sekmenin görünür
  olup olmadığı kaydedildi.
- Kanıt: birinci bitiş sonuç kutusunun görünmesi, ikinci bitiş zincir kontrolü kutusunun son metnine geçmesi.

## Ham sonuçlar

Arama (10 deneme, sekme hepsinde görünür):

| Deneme | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Toplam (ms) | 669 | 664 | 657 | 678 | 679 | 672 | 684 | 662 | 686 | 664 |
| İstek (ms) | 634 | 634 | 628 | 638 | 638 | 630 | 640 | 631 | 656 | 635 |

Kanıt kontrolü (5 deneme):

| Deneme | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Sonuç (ms) | 556 | 12 | 14 | 33 | 14 |
| Zincir dahil (ms) | 1540 | 598 | 602 | 597 | 603 |

İlk kanıt denemesi daha yavaş, çünkü tarayıcı doğrulama kodunu ve zincir servisine bağlantıyı o anda ilk kez
hazırlıyor. Kullanıcının bir kez kontrol edeceği düşünülürse gerçekçi süre ilk denemedir: 0,6 saniyede sonuç,
1,5 saniyede zincir kontrolü.

## Bir aykırı ölçüm

Aramanın ilk ölçüm serisinde (5 deneme: 662, 48367, 692, 661, 660 ms) ikinci deneme 48 saniye sürdü. Bu seride
isteğin kendi süresi ve sekmenin görünürlüğü kaydedilmiyordu, bu yüzden nedeni kesin bilinmiyor. Aynı ayarlarla
tekrarlanan 10 denemelik seride, istek süresi ve görünürlük de kaydedilerek, böyle bir gecikme görülmedi. En
olası açıklama, ölçüm sırasında sekmenin arka plana düşmesi: Chrome arka plandaki sekmelerin zamanlayıcılarını
yavaşlatır ve betiğin bekleme döngüsü bundan etkilenir. Sunucu tarafında bir takılma olasılığını dışlamak için
pilot sırasında aramanın yavaş kaldığı bir durum görülürse kayıt servisinin konsol çıktısı saklanmalı.

## Sınırlar

- Ölçüm gerçek telefonda değil, Chrome'un telefon taklidinde yapıldı. Ağ yavaşlatması gerçek bir mobil ağın
  dalgalanmasını içermez.
- Kayıt servisi ölçümü yapan bilgisayarda çalıştı; sunucuya giden yol yalnızca taklit edilen ağ kadar yavaştı.
  Pilot sunucusu başka bir makinedeyse onun ağ gecikmesi buna eklenir.
- Arşivde 27 not vardı. Arama süresinin not sayısıyla nasıl değiştiği burada ölçülmedi; 500 notluk ölçüm
  EMN-5'te.

ERD-6'nın diğer kabul maddeleri (klavyeyle kullanım, kontrast, hata durumları, boş sonuç ekranı ve deneme
oturumu bulguları) #70 ve #108 ile `main`'e girdi.
