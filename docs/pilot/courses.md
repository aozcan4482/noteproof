# Pilot dersleri (EYL-8 için)

Görev: AYS-3 · Sahip: aysu · İnceleyen: emine · Kural seti sürüm 3.2

Pilot gönüllülerinin not paylaşmak istediği dersler. Liste öğrencilerin istediği dört dersle SEN0401'den
oluşur. Konular her dersin Güz 2026 izlencesinden (syllabus) alınmıştır; en çok üç düzey
(konu → alt konu → alt-alt konu). Kimlik kalıbı ve sözlüğe ekleme Eylem'indir (EYL-8); bu liste yalnızca
içeriği verir.

| Ders kodu | Ders adı | Durum |
| --- | --- | --- |
| SEN0401 | Özel Konular: Blokzincir / Special Topics: Blockchain | Sözlükte var |
| COM5031 | İşletim Sistemleri / Operating Systems | Yeni |
| SEN0414 | İleri Programlama / Advanced Programming | Yeni |
| SEN0415 | İleri Web Programlama / Advanced Web Programming | Yeni |
| COM0418 | Görüntü İşleme / Image Processing | Yeni |

---

## COM5031 – İşletim Sistemleri / Operating Systems

Kaynak: Silberschatz, Galvin, Gagne, *Operating System Concepts*, Enhanced Edition, 10. baskı, Wiley 2019
(ISBN 978-1-119-32091-3); haftalık konular izlenceden (Prof. Dr. Murat Taylı, Güz 2026).

- İşletim sistemi kavramları / Operating system concepts
  - Donanımla bütünleşme / Hardware integration
- Dosyalar ve depolama / Files and storage
  - Dosya soyutlaması / File abstraction
    - Düşük seviyeli G/Ç API'leri / Low-level I/O APIs
    - Akış G/Ç API'leri / Stream I/O APIs
  - Dosya sistemleri ve depolama yönetimi / File systems and storage management
- Kullanıcı yönetimi / User management
- Süreçler / Processes
  - Süreç kavramı / Process concept
  - Komut boru hattı ve G/Ç yönlendirme / Command pipelining and I/O redirection
  - İş birliği yapan süreçler / Cooperating processes
  - Süreç zamanlama / Process scheduling
- Çok iş parçacıklı programlama / Multithreaded programming
- Eşzamanlılık denetimi / Concurrency control
  - POSIX semaforları / POSIX semaphores
  - Kritik bölgeler / Critical sections
  - Kilitlenmeler / Deadlocks

## SEN0414 – İleri Programlama / Advanced Programming

Kaynak: Al Sweigart, *Automate the Boring Stuff with Python*, 3. baskı, No Starch Press 2025
(ISBN 9781718503403); konular kitabın kısım ve bölümleri (izlence, Yusuf Altunel, Güz 2026).

- Python temelleri / Python fundamentals
  - Python'a giriş / Python basics
  - Koşullar ve akış denetimi / If-else and flow control
  - Döngüler / Loops
  - Fonksiyonlar / Functions
  - Hata ayıklama / Debugging
  - Listeler / Lists
  - Sözlükler ve veri yapılandırma / Dictionaries and structuring data
- Metin, dosyalar ve dosya sistemi / Text, files and the filesystem
  - Dizgiler ve metin düzenleme / Strings and text editing
  - Düzenli ifadelerle desen eşleme / Pattern matching with regular expressions
  - Dosya okuma ve yazma / Reading and writing files
  - Dosyaları düzenleme / Organizing files
  - Komut satırı programları / Command line programs
- Web, tablolar ve veritabanları / The web, spreadsheets and databases
  - Web kazıma / Web scraping
  - Excel tabloları / Excel spreadsheets
  - Google E-Tablolar / Google Sheets
  - SQLite veritabanları / SQLite databases
  - PDF ve Word belgeleri / PDF and Word documents
  - CSV, JSON ve XML dosyaları / CSV, JSON and XML files
- Masaüstünü otomatikleştirme / Automating the desktop
  - Zaman, görev zamanlama ve program başlatma / Keeping time, scheduling tasks and launching programs
  - E-posta, SMS ve anlık bildirim / Sending email, texts and push notifications
  - Grafik çizme ve görüntüleri düzenleme / Making graphs and manipulating images
  - Görüntülerdeki metni tanıma / Recognizing text in images
  - Klavye ve fare denetimi / Controlling the keyboard and mouse
  - Metinden konuşma ve konuşma tanıma / Text-to-speech and speech recognition

## SEN0415 – İleri Web Programlama / Advanced Web Programming

Kaynak: izlencedeki haftalık plan (Mehmet F. Yüce, Güz 2026); başlıca kaynaklar *Eloquent JavaScript*
(4. baskı, 2024), TypeScript Handbook, Deno 2.x belgeleri. Ders kitabı yok; malzeme haftalık olarak CATS'te.

- Web temelleri / Web fundamentals
  - HTML ve CSS / HTML and CSS
  - HTTP, DNS ve OSI modeli / HTTP, DNS and the OSI model
  - Geliştirme araçları (Vite, Biome) / Tooling (Vite, Biome)
- JavaScript ve TypeScript / JavaScript and TypeScript
  - Modern JavaScript / Modern JavaScript
  - TypeScript temelleri / TypeScript basics
  - Zod ile çalışma zamanı doğrulama / Runtime validation with Zod
- React / React
  - Bileşenler, durum ve özellikler / Components, state and props
  - Koşullu gösterim ve listeler / Conditional rendering and lists
  - Tailwind CSS ve shadcn/ui / Tailwind CSS and shadcn/ui
  - Durum yönetimi (Context API, Zustand) / State management (Context API, Zustand)
  - Yerel veri saklama / Local data persistence
- Deno ile sunucu tarafı / Server side with Deno
  - Deno ile REST API / REST APIs with Deno
  - Deno KV ile CRUD / CRUD with Deno KV
  - Zamanlanmış görevler / Scheduled tasks
  - Fresh çatısı / Fresh framework
- Ön yüz ve arka yüz entegrasyonu / Frontend-backend integration
  - TanStack Query ile veri çekme / Data fetching with TanStack Query
  - Hono ile yönlendirme / Routing with Hono
- İş zekâsı ve izleme araçları / Business intelligence and monitoring
  - Grafana ve Apache Superset / Grafana and Apache Superset
  - Eklenti geliştirme / Plugin development
  - Veri görselleştirme / Data visualization

## COM0418 – Görüntü İşleme / Image Processing

Kaynak: Rafael C. Gonzalez ve Richard E. Woods, *Digital Image Processing*; Jae S. Lim, *Two-Dimensional
Signal and Image Processing*, Prentice Hall (izlencede baskı yazmıyor); haftalık konular izlenceden
(Dr. Öğr. Üyesi Necip Gökhan Kasapoğlu, Güz 2026).

- Görüntü işlemeye giriş / Introduction to image processing
- Nokta işlemleri / Point processing
- Uzamsal işlemler / Spatial processing
- Komşuluk işlemleri / Neighborhood processing
- Frekans alanı teknikleri / Frequency domain techniques
- Görüntü onarımı / Image restoration
- Görüntü bölütleme / Image segmentation
- Renk işleme / Color processing

## Notlar

- COM5031'in kodu izlencede "COM 5031" diye boşluklu yazıyor; kimlikte boşluk olmadığı için `COM5031`
  yazıldı.
- COM0418'in ders tanımında morfolojik işlemler ve öznitelik çıkarma da geçiyor ama haftalık planda ayrı
  bir hafta yok; bu yüzden konu olarak eklenmedi. Gönüllü notlarında çıkarsa sonradan eklenebilir.
- SEN0415'te izlencedeki örnek proje (görev yöneticisi) konu olarak alınmadı; konular teknolojilere göre
  düzenlendi.
