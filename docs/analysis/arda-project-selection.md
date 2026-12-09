# Proje seçimi: dört fikrin karşılaştırılması (ARD-R1)

Görev: ARD-R1 · Sahip: arda · Kural seti sürüm 3.5
Eski kayıt: work log #1 (16 Ekim 2026, "Compared four project ideas … and chose NoteProof with the team")

## 0. Bu belgenin tarihi ve kaynağı

Ekip 16 Ekim 2026'da dört proje fikrini konuştu ve NoteProof'u seçti. O günkü karşılaştırma repoya hiç
konmadı; work log #1'in kanıt alanı boştur. Bu belge karşılaştırmayı **9 Aralık 2026'da yeniden yapar**
(`arda.md` bölüm 4.1: kanıtı olmayan iş sıfırdan yapılır).

- Fikirlerin tanımları ve NoteProof'un seçilme gerekçeleri Arda'nın 9 Aralık'taki beyanıdır.
- 16 Ekim'de her fikrin ölçüt ölçüt nasıl değerlendirildiği kayıtlı değildir. Aşağıdaki tablo o günün
  puanları değil, aynı ölçütlerle bugün yapılan değerlendirmedir. Arda'nın beyanı: "Diğer fikirler bu
  ölçütlerde NoteProof kadar iyi sonuç vermiyordu."
- NoteProof sütunundaki bilgiler proposal'dan (`proposal/proposal.json`) ve repodaki belgelerden gelir.

## 1. Fikirler

| Fikir | Kısaca |
| --- | --- |
| **Repair passport** | Bir cihazın (telefon, bilgisayar) tamir geçmişinin değiştirilemez bir kaydı |
| **Signet quests** | Bitcoin signet üzerinde, öğrencilerin görevleri tamamlayarak Bitcoin'i öğrendiği oyunlaştırılmış bir uygulama |
| **Lecture-note proof (NoteProof)** | Öğrencinin ders notunu kaydedip o gün elinde olduğunun Bitcoin signet üzerinde kanıtını alması; notların ortak bir ders ve konu sözlüğüyle etiketlenip aranması |
| **Designer artwork proof** | Tasarımcıların çizimlerinin kime ait olduğunu ve ne zaman yapıldığını kanıtlayan bir sistem |

## 2. Ölçütler

| # | Ölçüt | Neden önemli |
| --- | --- | --- |
| K1 | **Kullanıcıya ulaşım** | Proposal, gerçek kullanıcılarla doğrulama (anket, deneme, pilot) istiyor; kullanıcıya 7 hafta içinde birkaç kez ulaşılabilmeli |
| K2 | **Problemin kanıtlanabilmesi** | Problem ve başlangıç değerleri (baseline) ölçülebilmeli; hedefler (objectives) bunlara göre konur |
| K3 | **Dersin gereksinimlerine uyum** | Bilgi grafiği (RDF, SKOS, SHACL, PROV-O) ve Bitcoin zaman damgası projenin merkezinde olmalı; ikisi süs olarak değil, problemin çözümü olarak gerekmeli |
| K4 | **7 haftada yapılabilirlik** | Yedi kişilik ekip, her üyeye ayrı bir modül; veri ve test seti ekibin kendi elinde olmalı |

## 3. Karşılaştırma

Değerlendirme 9 Aralık 2026'da yapıldı (bölüm 0). İşaretler: ✓ güçlü, ~ kısmen, ✗ zayıf.

| Ölçüt | Repair passport | Signet quests | **NoteProof** | Designer artwork proof |
| --- | --- | --- | --- | --- |
| K1 Kullanıcıya ulaşım | ✗ Kullanıcılar tamirciler ve cihaz sahipleri; ekibin doğrudan ulaşabildiği bir grup değil | ~ Öğrencilere ulaşılabilir, ama kullanıcının bir sorunu değil bir öğrenme etkinliği | ✓ Kullanıcılar ekibin kendi bölümündeki 3. ve 4. sınıf öğrencileri; anket aynı gün WhatsApp gruplarında paylaşıldı | ~ Tasarımcılar ekibin dışında; ulaşmak için ayrı bir topluluk gerekir |
| K2 Problemin kanıtlanabilmesi | ✗ Tamir geçmişi sorununun ölçümü için tamircilerden veri gerekir | ✗ Ölçülebilir bir kullanıcı sorunu yok; başarı oyun deneyimine bağlı | ✓ Seçimden sonra aynı gün yapılan anket (`docs/pilot/survey-summary.md`): 20 yanıtın 17'si notunu paylaşıyor, 5'inin notu izinsiz paylaşılmış, bir konunun notunu bulmak medyan 10–20 dakika | ~ Sahiplik sorunu bilinir, ama ekip kendi verisiyle ölçemez |
| K3 Dersin gereksinimlerine uyum | ~ Zaman damgası uygun; bilgi grafiği ikinci planda kalır | ~ Bitcoin merkezde, ama bilgi grafiğinin çözdüğü bir sorun yok | ✓ Zaman damgası "kim önce yazdı" sorununu, SKOS sözlüğü ve SPARQL "notu konuya göre bulma" sorununu çözüyor; proje türü `PK_ChainProv` + `PK_Search` | ~ Zaman damgası uygun; görsellerin konuya göre etiketlenmesi metinden zor |
| K4 7 haftada yapılabilirlik | ✗ Gerçek tamir kayıtları ekipte yok | ✓ Yapılabilir | ✓ Ekibin kendi ders notları değerlendirme seti olarak kullanılabilir (60 not, `evalset/`); modüller yedi kişiye bölünebilir | ~ Görsel veri ve telif konuları ek iş getirir |

## 4. Gerekçe: neden NoteProof

NoteProof dört ölçütün dördünde de en güçlü fikirdi (K4'te signet quests'le eşit):

1. **Kullanıcı ekibin yanında.** Not yazan ve not arayan öğrenciler ekibin kendi bölümünde; anket, deneme
   (29 Kasım, `docs/pilot/dry-run.md`) ve pilot (6–8 Aralık) aynı gruba yapılabildi.
2. **Problem ölçülebildi.** Anket, notların dağınık olduğunu, sahipliğin kanıtlanamadığını ve aramanın uzun
   sürdüğünü sayılarla gösterdi; hedeflerin başlangıç değerleri (ör. O4: 15 dakika) buradan geldi.
3. **İki teknoloji de bir sorunu çözüyor.** Bitcoin zaman damgası "bu not o gün bu kişinin elindeydi"
   kanıtını, bilgi grafiği (SKOS, SHACL, PROV-O) notun doğru ders ve konuyla aranabilmesini sağlıyor.
4. **Veri ekibin elinde.** Değerlendirme seti için ekip kendi ders notlarını verebildi; kişisel veri riski
   takma adlarla yönetilebilir oldu.

Diğer üç fikir en az üç ölçütte NoteProof'un gerisinde kaldı: repair passport dördünde (en zayıf yanları
kullanıcıya ve veriye ulaşım), signet quests K1–K3'te (en zayıf yanı ölçülebilir bir kullanıcı sorununun
olmaması; K4'te NoteProof'la eşit), designer artwork proof dördünde (hiçbirinde zayıf değil, ama hiçbirinde
güçlü de değil: kullanıcıya ulaşım ve görsel verinin etiketlenmesi ek iş getirir).

## 5. Onay

Bu belge PR ile ekibe sunulur; PR'ı onaylayan üye belgeyi ekip adına okumuş sayılır (ARD-R1 kabul ölçütü:
"ekipçe okunup onaylanmış").
