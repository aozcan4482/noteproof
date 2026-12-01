# Pilot dersleri sözlüğü (EYL-8)

Hazırlayan: Eylem Sarıbal (`eylem`) · Tarih: 2026-11-30 · Reviewer: Aleyna Cebeci (`aleyna`)

Bu belge, EYL-8'de `ontology/courses.ttl` dosyasına eklenen dört pilot dersinin kimliklerini verir.
Derslerin listesi ve konuları (Türkçe ve İngilizce etiketler, hiyerarşi) Aysu'nun listesinden alındı:
`docs/pilot/courses.md` (AYS-3, #78). Bu belge yalnızca kimlikleri ve kimlik kararlarını ekler. SEN0401'in
kapsamı ayrı belgededir (`docs/analysis/eylem-vocabulary-scope.md`); SEN0401'in kimliklerinden hiçbiri
değişmedi.

## 1. Dersler

| Ders kodu | Ders adı | Konu sayısı | Sözlükte |
| --- | --- | --- | --- |
| SEN0401 | Özel Konular: Blokzincir | 18 | Zaten vardı (EYL-2) |
| COM5031 | İşletim Sistemleri | 18 | EYL-8 ile eklendi |
| SEN0414 | İleri Programlama | 28 | EYL-8 ile eklendi |
| SEN0415 | İleri Web Programlama | 26 | EYL-8 ile eklendi |
| COM0418 | Görüntü İşleme | 8 | EYL-8 ile eklendi |

Sözlükte toplam 5 ders ve 98 konu var. Etiketler ve hiyerarşi `docs/pilot/courses.md` ile birebir aynıdır;
izlence dosyaları repoya konmadı.

## 2. Kimlik kararları

`eylem-vocabulary-scope.md` bölüm 1'deki kurallar aynen geçerlidir: `Topic_<PascalCase>` kimlikler,
iki dilde etiket, dersin altında en çok üç düzey konu, `main`'e giren kimlik yeniden adlandırılmaz.

- Kimlikler İngilizce etiketten türetildi; uzun etiketler kısaltıldı (ör. "Pattern matching with regular
  expressions" → `Topic_RegularExpressions`).
- Bütün dersler aynı namespace'te durduğu için başka derslerle çakışabilecek genel adlar belirginleştirildi:
  SEN0414'ün 1. kısmındaki bölümlere `Python` öneki (`Topic_PythonLoops`, `Topic_PythonFunctions`),
  SEN0415'te `Topic_DenoScheduledTasks` ("Zamanlanmış görevler"), `Topic_BiPluginDevelopment`
  ("Eklenti geliştirme").
- COM5031'in kodu izlencede boşluklu ("COM 5031"); kimlik kalıbında boşluk olmadığı için `Course_COM5031`.
- En derin zincir COM5031'de: Dosyalar ve depolama → Dosya soyutlaması → Düşük seviyeli G/Ç API'leri
  (izin verilen 3. düzey).

## 3. Diğer modüllere etkisi

- **Tagger (Aleyna):** istem artık beş dersi de içerir. `evalset` notları SEN0401'de olduğu için ders
  seçimi zorlaşabilir; `run_tagger` ölçümü yeniden çalıştırılmalı.
- **Arayüz (Erdener, Burak):** `web/mock/vocabulary.json`, `python -m tests.web.test_mock_vocabulary` ile
  yeniden üretildi; SEN0401 bölümü aynı kaldı.
- **Değerlendirme seti (Emine):** SEN0401 kimlikleri değişmediği için `evalset/manifest.csv` etkilenmez.
- **Pilot (Aysu):** gönüllüler bu beş dersin notlarını yükleyebilir. O4 konu listesi bu kimliklerden seçilir.

## 4. COM5031 — İşletim Sistemleri

Ders kavramı: `Course_COM5031` · `skos:notation "COM5031"` · "İşletim Sistemleri"@tr · "Operating Systems"@en · 18 konu.
Kaynak: Operating System Concepts, 10. baskı (Silberschatz, Galvin, Gagne, 2019) ve izlencedeki haftalık konular.

| Konu kimliği | Düzey | Türkçe etiket | İngilizce etiket | Üst kavram |
| --- | --- | --- | --- | --- |
| `Topic_OperatingSystemConcepts` | 1 | İşletim sistemi kavramları | Operating system concepts | `Course_COM5031` |
| `Topic_HardwareIntegration` | 2 | Donanımla bütünleşme | Hardware integration | `Topic_OperatingSystemConcepts` |
| `Topic_FilesAndStorage` | 1 | Dosyalar ve depolama | Files and storage | `Course_COM5031` |
| `Topic_FileAbstraction` | 2 | Dosya soyutlaması | File abstraction | `Topic_FilesAndStorage` |
| `Topic_LowLevelIoApis` | 3 | Düşük seviyeli G/Ç API'leri | Low-level I/O APIs | `Topic_FileAbstraction` |
| `Topic_StreamIoApis` | 3 | Akış G/Ç API'leri | Stream I/O APIs | `Topic_FileAbstraction` |
| `Topic_FileSystemsAndStorageManagement` | 2 | Dosya sistemleri ve depolama yönetimi | File systems and storage management | `Topic_FilesAndStorage` |
| `Topic_UserManagement` | 1 | Kullanıcı yönetimi | User management | `Course_COM5031` |
| `Topic_Processes` | 1 | Süreçler | Processes | `Course_COM5031` |
| `Topic_ProcessConcept` | 2 | Süreç kavramı | Process concept | `Topic_Processes` |
| `Topic_CommandPipeliningAndIoRedirection` | 2 | Komut boru hattı ve G/Ç yönlendirme | Command pipelining and I/O redirection | `Topic_Processes` |
| `Topic_CooperatingProcesses` | 2 | İş birliği yapan süreçler | Cooperating processes | `Topic_Processes` |
| `Topic_ProcessScheduling` | 2 | Süreç zamanlama | Process scheduling | `Topic_Processes` |
| `Topic_MultithreadedProgramming` | 1 | Çok iş parçacıklı programlama | Multithreaded programming | `Course_COM5031` |
| `Topic_ConcurrencyControl` | 1 | Eşzamanlılık denetimi | Concurrency control | `Course_COM5031` |
| `Topic_PosixSemaphores` | 2 | POSIX semaforları | POSIX semaphores | `Topic_ConcurrencyControl` |
| `Topic_CriticalSections` | 2 | Kritik bölgeler | Critical sections | `Topic_ConcurrencyControl` |
| `Topic_Deadlocks` | 2 | Kilitlenmeler | Deadlocks | `Topic_ConcurrencyControl` |

## 5. SEN0414 — İleri Programlama

Ders kavramı: `Course_SEN0414` · `skos:notation "SEN0414"` · "İleri Programlama"@tr · "Advanced Programming"@en · 28 konu.
Kaynak: Automate the Boring Stuff with Python, 3. baskı (Sweigart, 2025): kitabın kısım ve bölümleri.

| Konu kimliği | Düzey | Türkçe etiket | İngilizce etiket | Üst kavram |
| --- | --- | --- | --- | --- |
| `Topic_PythonFundamentals` | 1 | Python temelleri | Python fundamentals | `Course_SEN0414` |
| `Topic_PythonBasics` | 2 | Python'a giriş | Python basics | `Topic_PythonFundamentals` |
| `Topic_PythonFlowControl` | 2 | Koşullar ve akış denetimi | If-else and flow control | `Topic_PythonFundamentals` |
| `Topic_PythonLoops` | 2 | Döngüler | Loops | `Topic_PythonFundamentals` |
| `Topic_PythonFunctions` | 2 | Fonksiyonlar | Functions | `Topic_PythonFundamentals` |
| `Topic_PythonDebugging` | 2 | Hata ayıklama | Debugging | `Topic_PythonFundamentals` |
| `Topic_PythonLists` | 2 | Listeler | Lists | `Topic_PythonFundamentals` |
| `Topic_PythonDictionaries` | 2 | Sözlükler ve veri yapılandırma | Dictionaries and structuring data | `Topic_PythonFundamentals` |
| `Topic_TextFilesAndFilesystem` | 1 | Metin, dosyalar ve dosya sistemi | Text, files and the filesystem | `Course_SEN0414` |
| `Topic_StringsAndTextEditing` | 2 | Dizgiler ve metin düzenleme | Strings and text editing | `Topic_TextFilesAndFilesystem` |
| `Topic_RegularExpressions` | 2 | Düzenli ifadelerle desen eşleme | Pattern matching with regular expressions | `Topic_TextFilesAndFilesystem` |
| `Topic_ReadingAndWritingFiles` | 2 | Dosya okuma ve yazma | Reading and writing files | `Topic_TextFilesAndFilesystem` |
| `Topic_OrganizingFiles` | 2 | Dosyaları düzenleme | Organizing files | `Topic_TextFilesAndFilesystem` |
| `Topic_CommandLinePrograms` | 2 | Komut satırı programları | Command line programs | `Topic_TextFilesAndFilesystem` |
| `Topic_WebSpreadsheetsAndDatabases` | 1 | Web, tablolar ve veritabanları | The web, spreadsheets and databases | `Course_SEN0414` |
| `Topic_WebScraping` | 2 | Web kazıma | Web scraping | `Topic_WebSpreadsheetsAndDatabases` |
| `Topic_ExcelSpreadsheets` | 2 | Excel tabloları | Excel spreadsheets | `Topic_WebSpreadsheetsAndDatabases` |
| `Topic_GoogleSheets` | 2 | Google E-Tablolar | Google Sheets | `Topic_WebSpreadsheetsAndDatabases` |
| `Topic_SqliteDatabases` | 2 | SQLite veritabanları | SQLite databases | `Topic_WebSpreadsheetsAndDatabases` |
| `Topic_PdfAndWordDocuments` | 2 | PDF ve Word belgeleri | PDF and Word documents | `Topic_WebSpreadsheetsAndDatabases` |
| `Topic_CsvJsonAndXmlFiles` | 2 | CSV, JSON ve XML dosyaları | CSV, JSON and XML files | `Topic_WebSpreadsheetsAndDatabases` |
| `Topic_DesktopAutomation` | 1 | Masaüstünü otomatikleştirme | Automating the desktop | `Course_SEN0414` |
| `Topic_TimeAndScheduling` | 2 | Zaman, görev zamanlama ve program başlatma | Keeping time, scheduling tasks and launching programs | `Topic_DesktopAutomation` |
| `Topic_EmailTextsAndNotifications` | 2 | E-posta, SMS ve anlık bildirim | Sending email, texts and push notifications | `Topic_DesktopAutomation` |
| `Topic_GraphsAndImageManipulation` | 2 | Grafik çizme ve görüntüleri düzenleme | Making graphs and manipulating images | `Topic_DesktopAutomation` |
| `Topic_TextRecognitionInImages` | 2 | Görüntülerdeki metni tanıma | Recognizing text in images | `Topic_DesktopAutomation` |
| `Topic_KeyboardAndMouseControl` | 2 | Klavye ve fare denetimi | Controlling the keyboard and mouse | `Topic_DesktopAutomation` |
| `Topic_SpeechEngines` | 2 | Metinden konuşma ve konuşma tanıma | Text-to-speech and speech recognition | `Topic_DesktopAutomation` |

## 6. SEN0415 — İleri Web Programlama

Ders kavramı: `Course_SEN0415` · `skos:notation "SEN0415"` · "İleri Web Programlama"@tr · "Advanced Web Programming"@en · 26 konu.
Kaynak: İzlencedeki haftalık plan (Güz 2026); başlıca kaynaklar Eloquent JavaScript (4. baskı), TypeScript Handbook, Deno 2.x belgeleri.

| Konu kimliği | Düzey | Türkçe etiket | İngilizce etiket | Üst kavram |
| --- | --- | --- | --- | --- |
| `Topic_WebFundamentals` | 1 | Web temelleri | Web fundamentals | `Course_SEN0415` |
| `Topic_HtmlAndCss` | 2 | HTML ve CSS | HTML and CSS | `Topic_WebFundamentals` |
| `Topic_HttpDnsAndOsi` | 2 | HTTP, DNS ve OSI modeli | HTTP, DNS and the OSI model | `Topic_WebFundamentals` |
| `Topic_WebDevTooling` | 2 | Geliştirme araçları (Vite, Biome) | Tooling (Vite, Biome) | `Topic_WebFundamentals` |
| `Topic_JavaScriptAndTypeScript` | 1 | JavaScript ve TypeScript | JavaScript and TypeScript | `Course_SEN0415` |
| `Topic_ModernJavaScript` | 2 | Modern JavaScript | Modern JavaScript | `Topic_JavaScriptAndTypeScript` |
| `Topic_TypeScriptBasics` | 2 | TypeScript temelleri | TypeScript basics | `Topic_JavaScriptAndTypeScript` |
| `Topic_ZodValidation` | 2 | Zod ile çalışma zamanı doğrulama | Runtime validation with Zod | `Topic_JavaScriptAndTypeScript` |
| `Topic_React` | 1 | React | React | `Course_SEN0415` |
| `Topic_ReactComponentsStateAndProps` | 2 | Bileşenler, durum ve özellikler | Components, state and props | `Topic_React` |
| `Topic_ConditionalRenderingAndLists` | 2 | Koşullu gösterim ve listeler | Conditional rendering and lists | `Topic_React` |
| `Topic_TailwindAndShadcnUi` | 2 | Tailwind CSS ve shadcn/ui | Tailwind CSS and shadcn/ui | `Topic_React` |
| `Topic_ReactStateManagement` | 2 | Durum yönetimi (Context API, Zustand) | State management (Context API, Zustand) | `Topic_React` |
| `Topic_LocalDataPersistence` | 2 | Yerel veri saklama | Local data persistence | `Topic_React` |
| `Topic_DenoServerSide` | 1 | Deno ile sunucu tarafı | Server side with Deno | `Course_SEN0415` |
| `Topic_DenoRestApi` | 2 | Deno ile REST API | REST APIs with Deno | `Topic_DenoServerSide` |
| `Topic_DenoKvCrud` | 2 | Deno KV ile CRUD | CRUD with Deno KV | `Topic_DenoServerSide` |
| `Topic_DenoScheduledTasks` | 2 | Zamanlanmış görevler | Scheduled tasks | `Topic_DenoServerSide` |
| `Topic_FreshFramework` | 2 | Fresh çatısı | Fresh framework | `Topic_DenoServerSide` |
| `Topic_FrontendBackendIntegration` | 1 | Ön yüz ve arka yüz entegrasyonu | Frontend-backend integration | `Course_SEN0415` |
| `Topic_TanStackQuery` | 2 | TanStack Query ile veri çekme | Data fetching with TanStack Query | `Topic_FrontendBackendIntegration` |
| `Topic_HonoRouting` | 2 | Hono ile yönlendirme | Routing with Hono | `Topic_FrontendBackendIntegration` |
| `Topic_BusinessIntelligenceAndMonitoring` | 1 | İş zekâsı ve izleme araçları | Business intelligence and monitoring | `Course_SEN0415` |
| `Topic_GrafanaAndSuperset` | 2 | Grafana ve Apache Superset | Grafana and Apache Superset | `Topic_BusinessIntelligenceAndMonitoring` |
| `Topic_BiPluginDevelopment` | 2 | Eklenti geliştirme | Plugin development | `Topic_BusinessIntelligenceAndMonitoring` |
| `Topic_DataVisualization` | 2 | Veri görselleştirme | Data visualization | `Topic_BusinessIntelligenceAndMonitoring` |

## 7. COM0418 — Görüntü İşleme

Ders kavramı: `Course_COM0418` · `skos:notation "COM0418"` · "Görüntü İşleme"@tr · "Image Processing"@en · 8 konu.
Kaynak: Digital Image Processing (Gonzalez, Woods), Two-Dimensional Signal and Image Processing (Lim) ve izlencedeki haftalık plan.

| Konu kimliği | Düzey | Türkçe etiket | İngilizce etiket | Üst kavram |
| --- | --- | --- | --- | --- |
| `Topic_ImageProcessingIntroduction` | 1 | Görüntü işlemeye giriş | Introduction to image processing | `Course_COM0418` |
| `Topic_PointProcessing` | 1 | Nokta işlemleri | Point processing | `Course_COM0418` |
| `Topic_SpatialProcessing` | 1 | Uzamsal işlemler | Spatial processing | `Course_COM0418` |
| `Topic_NeighborhoodProcessing` | 1 | Komşuluk işlemleri | Neighborhood processing | `Course_COM0418` |
| `Topic_FrequencyDomainTechniques` | 1 | Frekans alanı teknikleri | Frequency domain techniques | `Course_COM0418` |
| `Topic_ImageRestoration` | 1 | Görüntü onarımı | Image restoration | `Course_COM0418` |
| `Topic_ImageSegmentation` | 1 | Görüntü bölütleme | Image segmentation | `Course_COM0418` |
| `Topic_ColorProcessing` | 1 | Renk işleme | Color processing | `Course_COM0418` |
