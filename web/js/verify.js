/*
NOTEPROOF-FILE
module:   web
owner:    erdener         second: burak
story:    S7
contract: 02#6 proof dosyası, 02#5.5 Merkle kuralları
depends:  -
status:   wip
*/
/**
 * Proof doğrulaması: dosyanın SHA-256 hash'i ve Merkle path'in yürünmesi. Tamamen tarayıcıda çalışır
 * (WebCrypto); ağa çıkmaz ve DOM'a dokunmaz. Zincir kontrolü (txid, blok zamanı) burada değil, chain.js'te.
 *
 * Kurallar anchor/ ile aynıdır (02 bölüm 5.5):
 *   yaprak    = SHA256(0x00 ‖ noteHash)
 *   iç düğüm  = SHA256(0x01 ‖ sol ‖ sağ)
 *   adım      = {side, sibling}; side "left" ise kardeş soldadır, "right" ise sağdadır.
 * Boş path, tek yapraklı ağaç demektir: kök yaprağın kendisidir.
 */

const HEX64 = /^[0-9a-f]{64}$/;

/** Byte parçalarını uç uca ekleyip SHA-256 özetini byte olarak döndürür. */
async function sha256(...parts) {
  const total = parts.reduce((n, p) => n + p.length, 0);
  const buf = new Uint8Array(total);
  let offset = 0;
  for (const p of parts) {
    buf.set(p, offset);
    offset += p.length;
  }
  return new Uint8Array(await crypto.subtle.digest("SHA-256", buf));
}

function toBytes(data) {
  if (data instanceof Uint8Array) return data;
  if (data instanceof ArrayBuffer) return new Uint8Array(data);
  if (ArrayBuffer.isView(data)) return new Uint8Array(data.buffer, data.byteOffset, data.byteLength);
  throw new TypeError("Dosya içeriği byte dizisi olmalı (Uint8Array ya da ArrayBuffer).");
}

function hexToBytes(hex) {
  const out = new Uint8Array(hex.length / 2);
  for (let i = 0; i < out.length; i++) out[i] = parseInt(hex.slice(i * 2, i * 2 + 2), 16);
  return out;
}

function bytesToHex(bytes) {
  return Array.from(bytes, (b) => b.toString(16).padStart(2, "0")).join("");
}

/** Dosyanın SHA-256 hash'i, 64 karakter küçük harf hex. */
export async function sha256Hex(data) {
  return bytesToHex(await sha256(toBytes(data)));
}

/** Path'in biçimi doğru mu: her adımda side "left|right", sibling 64 hex. */
export function isValidPath(merklePath) {
  return (
    Array.isArray(merklePath) &&
    merklePath.every((s) => s && (s.side === "left" || s.side === "right") && HEX64.test(s.sibling ?? ""))
  );
}

/** Not hash'inden başlayıp path'i yürüyerek kökü hesaplar. */
export async function merkleRootFrom(noteHash, merklePath) {
  if (!HEX64.test(noteHash ?? "")) throw new TypeError("noteHash 64 karakter küçük harf hex olmalı.");
  if (!isValidPath(merklePath)) throw new TypeError("merklePath biçimi geçersiz.");
  let cur = await sha256(Uint8Array.of(0x00), hexToBytes(noteHash));
  for (const step of merklePath) {
    const sibling = hexToBytes(step.sibling);
    cur =
      step.side === "left"
        ? await sha256(Uint8Array.of(0x01), sibling, cur)
        : await sha256(Uint8Array.of(0x01), cur, sibling);
  }
  return bytesToHex(cur);
}

/**
 * Ağaç çizimi için path'in her düzeyi, yapraktan köke: [{own, sibling, side, parent}].
 * own: bu düzeyde notun dalındaki düğüm (ilki yaprak), sibling: kardeşi, side: kardeşin tarafı,
 * parent: ikisinden hesaplanan üst düğüm. Son düzeyin parent'ı köktür. Boş path için boş liste.
 */
export async function merkleLevels(noteHash, merklePath) {
  if (!HEX64.test(noteHash ?? "")) throw new TypeError("noteHash 64 karakter küçük harf hex olmalı.");
  if (!isValidPath(merklePath)) throw new TypeError("merklePath biçimi geçersiz.");
  const levels = [];
  let cur = await sha256(Uint8Array.of(0x00), hexToBytes(noteHash));
  for (const step of merklePath) {
    const sibling = hexToBytes(step.sibling);
    const parent =
      step.side === "left"
        ? await sha256(Uint8Array.of(0x01), sibling, cur)
        : await sha256(Uint8Array.of(0x01), cur, sibling);
    levels.push({ own: bytesToHex(cur), sibling: step.sibling, side: step.side, parent: bytesToHex(parent) });
    cur = parent;
  }
  return levels;
}

/** Notun yaprak düğümü: SHA256(0x00 ‖ noteHash). Tek yapraklı ağaçta kökün kendisidir. */
export async function leafOf(noteHash) {
  if (!HEX64.test(noteHash ?? "")) throw new TypeError("noteHash 64 karakter küçük harf hex olmalı.");
  return bytesToHex(await sha256(Uint8Array.of(0x00), hexToBytes(noteHash)));
}

/** Path, bu hash'i bu köke bağlıyor mu. Biçimi bozuk girdi için false (hata fırlatmaz). */
export async function verifyMerkle(noteHash, merklePath, merkleRoot) {
  if (!HEX64.test(merkleRoot ?? "")) return false;
  try {
    return (await merkleRootFrom(noteHash, merklePath)) === merkleRoot;
  } catch {
    return false;
  }
}

/**
 * Dosyayı proof'a karşı doğrular.
 *
 * Dönen değer: {ok, reason, fileHash, computedRoot}
 *   reason null           → dosya kayıtlı dosyadır ve path kökü veriyor
 *   "bad_proof"           → proof 02 bölüm 6'daki biçimde değil
 *   "unsupported_proof"   → hashAlgorithm / leafPrefix / nodePrefix beklenenden farklı
 *   "hash_mismatch"       → dosyanın hash'i proof'taki noteHash değil (dosya değişmiş ya da başka dosya)
 *   "root_mismatch"       → hash doğru ama path proof'taki köke varmıyor (proof bozulmuş)
 */
export async function verifyProof(fileBytes, proof) {
  const result = { ok: false, reason: "bad_proof", fileHash: null, computedRoot: null };
  if (
    !proof ||
    typeof proof !== "object" ||
    !HEX64.test(proof.noteHash ?? "") ||
    !HEX64.test(proof.merkleRoot ?? "") ||
    !isValidPath(proof.merklePath)
  ) {
    return result;
  }
  if (proof.hashAlgorithm !== "SHA-256" || proof.leafPrefix !== "00" || proof.nodePrefix !== "01") {
    return { ...result, reason: "unsupported_proof" };
  }
  result.fileHash = await sha256Hex(fileBytes);
  if (result.fileHash !== proof.noteHash) return { ...result, reason: "hash_mismatch" };
  result.computedRoot = await merkleRootFrom(proof.noteHash, proof.merklePath);
  if (result.computedRoot !== proof.merkleRoot) return { ...result, reason: "root_mismatch" };
  return { ...result, ok: true, reason: null };
}
