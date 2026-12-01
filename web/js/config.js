/*
NOTEPROOF-FILE
module:   web
owner:    erdener         second: aysu
story:    S1, S3, S4, S5, S6, S7
contract: 02#7 HTTP API (taban yol)
depends:  -
status:   wip
*/
/**
 * Arayüzün bütün adresleri ve anahtarları burada durur (03 bölüm 6).
 * Başka hiçbir dosyada adres yazılmaz; ağ çağrıları api.js ve chain.js'tedir.
 */

/** Kayıt servisinin (Arda, register/app.py) taban yolu. Sayfalar aynı sunucudan açılır. */
export const API_BASE = "/api";

/**
 * Sahte veri anahtarı. true iken api.js bütün çağrılarda gerçek API yerine web/mock/*.json dosyalarını okur;
 * sayfalar sunucu olmadan (ör. python -m http.server) denenebilir. Kayıt servisiyle çalışırken false'tur.
 */
export const USE_MOCK = false;

/**
 * USE_MOCK kapalıyken de sahte veriden okunan uç noktalar: kayıt servisinde henüz yoklar.
 * "vocabulary" = GET /api/vocabulary, "note" = GET /api/notes/{hash}, "proof" = GET /api/notes/{hash}/proof.
 * NP-TODO(arda): ARD-5 main'e girince bu üçü listeden çıkarılacak (liste boş kalır).
 */
export const MOCK_ENDPOINTS = ["vocabulary", "note", "proof"];

/** Sahte yanıtların klasörü; sayfalara göre göreli. */
export const MOCK_BASE = "./mock";

/**
 * Public signet API'si (proof sayfasının zincir kontrolü, ERD-3; K-008). Esplora biçimi: GET {adres}/tx/{txid}.
 * Burak BRK-5'in gerçek işlemiyle doğruladı (#67): CORS açık, yanıt proof'la aynı.
 */
export const SIGNET_API_BASE = "https://mempool.space/signet/api";

/** Yedek API (aynı biçim, CORS açık): ilk adrese ulaşılamazsa ya da sunucu hatası dönerse kullanılır. */
export const SIGNET_API_FALLBACK = "https://blockstream.info/signet/api";

/** İşlemi tarayıcıda açan public signet gezgini; sonuna txid eklenir (K-008). */
export const SIGNET_EXPLORER_TX_URL = "https://mempool.space/signet/tx/";

/** En büyük dosya boyutu (K-006). Sunucu da denetler; burada yalnızca erken uyarı içindir. */
export const MAX_UPLOAD_BYTES = 10 * 1024 * 1024;

/** Kabul edilen dosya türleri (K-006). */
export const ALLOWED_TYPES = ["application/pdf", "image/jpeg", "image/png", "text/plain", "text/markdown"];

/** Takma ad ve token'ın tarayıcıda saklandığı anahtar (K-007). */
export const SESSION_STORAGE_KEY = "noteproof.session";
