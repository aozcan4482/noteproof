# Performans ölçümü (EMN-5)

Görev: EMN-5 · Sahip: emine · Kural seti sürüm 3.3 · Tarih: 3 Aralık 2026

Soru: arşivde 500 not varken tek bir not için kopya denetimi, önizleme ve arama ne kadar sürüyor? Sınır:
önizleme ve arama 3 saniyenin altında.

## 1. Sonuç

**Hiçbir ölçüm 3 saniyeye yaklaşmıyor.** En yavaş arama 0,11 s, önizleme en fazla 0,05 s. Bu yüzden
sahiplerine `NP-TODO` ya da issue açılmadı. Önizlemenin asıl süresi dil modelinin (Groq) yanıt süresidir;
o bu ölçüme girmiyor (bölüm 4).

| Ölçüm (500 notluk arşiv) | Medyan | p95 | En yüksek | 3 s sınırı |
| --- | --- | --- | --- | --- |
| Kopya denetimi (`CopyChecker.check`, 500 notla karşılaştırma) | 0,036 s | 0,036 s | 0,037 s | — |
| Önizleme `POST /api/notes/preview` (dil modeli hariç) | 0,044 s | 0,050 s | 0,051 s | geçti |
| Arama `GET /api/search?course=` (500 sonuç) | 0,054 s | 0,061 s | 0,112 s | geçti |
| Arama `?course=&topic=Topic_Transactions` (alt konularla) | 0,030 s | 0,033 s | 0,059 s | geçti |
| Arama `?q=ücret` (başlık ve özette) | 0,034 s | 0,037 s | 0,040 s | geçti |
| Kayıt: önizleme + onay, not başına (500 kayıt) | 0,045 s | — | 0,112 s | — |

Her ölçüm 20 kez tekrarlandı. 50 notluk arşivde aynı değerler 0,005–0,031 s; süre arşivle birlikte
doğrusal artıyor (kopya denetimi 50 notta 0,005 s, 500 notta 0,036 s).

## 2. Nasıl ölçüldü

```bash
python -m tests.perf.measure              # 500 not, birkaç dakika sürer; CI'da çalışmaz
python -m tests.perf.measure --notes 100  # farklı arşiv boyutu
```

- Geçici bir veri klasöründe **gerçek kayıt servisi** çalışır: FastAPI (TestClient), Oxigraph, SHACL
  denetimi, kopya havuzu, arama. Ağa çıkılmaz.
- 500 not, değerlendirme setindeki 27 notun cümleleri karıştırılarak üretilir (her not 6–12 cümle, seed
  sabit). Notlar 50 takma adlı hesaba dağıtılır ve altı farklı konuyla etiketlenir. Notların metni rapora
  yazılmaz.
- Notlar API üzerinden tek tek kaydedilir (önizleme + onay); ölçülen not arşivde yoktur.
- Makine: ekip üyesinin dizüstü bilgisayarı (Intel 11. nesil, Windows 11, Python 3.13). Sunucu ve istemci
  aynı süreçte; ağ gecikmesi yok.

## 3. Okuma

1. **Kopya denetimi doğrusal büyüyor** (her notla tek tek karşılaştırma). 500 notta 0,036 s; aynı hızla
   10.000 notta yaklaşık 0,7 s olur. Pilotta ve bu dönemde arşiv 500 notun altında kalacağı için bir indeks
   (ör. MinHash) gerekmiyor.
2. **Arama, sonuç sayısıyla büyüyor.** Bütün dersi listeleyen arama (500 kart) en yavaşı; konu süzgeci
   sonucu daralttığı için daha hızlı.
3. **Kayıt** SHACL denetimi ve grafik yazımıyla birlikte not başına 0,1 s'nin altında.

## 4. Sınırlar

- **Dil modeli hariç.** Gerçek önizlemede Groq çağrısı (`openai/gpt-oss-20b`) eklenir. Bu çağrı modelin
  akıl yürütme token'larına ve ücretsiz planın dakika başına token sınırına bağlı; ALY-6 ölçümünde
  sınıra takılınca istekler bekletildi (`docs/analysis/aleyna-prompt-v1.md`). Pilotta önizleme süresi
  gönüllülerle ölçülmeli; 3 saniyeyi aşarsa arayüz "öneriler hazırlanıyor" göstermeli (Erdener, Aleyna).
- **Tek makine, tek istemci.** Aynı anda birden çok öğrencinin yüklemesi ölçülmedi; pilotta en fazla 10
  gönüllü var.
- **Sentetik arşiv.** Notlar gerçek notların cümlelerinden üretildi; gerçek notların uzunluk dağılımı
  benzer ama aynı değil.
