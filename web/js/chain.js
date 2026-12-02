/*
NOTEPROOF-FILE
module:   web
owner:    erdener         second: burak
story:    S7
contract: 02#6 proof dosyası (txid, merkleRoot, blockHash, network), 02#5.5 OP_RETURN biçimi
depends:  web/js/config.js SIGNET_API_BASE, SIGNET_API_FALLBACK (K-008)
status:   wip
*/
/**
 * Zincir kontrolü: proof'taki işlem signet'te var mı, OP_RETURN çıktısında bu kök mü yazıyor, işlem
 * proof'taki blokta onaylı mı. Arşivin sunucusuna değil, public bir signet API'sine gider (S7).
 *
 * API Esplora biçimindedir (GET {base}/tx/{txid} → vout[].scriptpubkey,
 * status.confirmed/block_height/block_hash/block_time). K-008: mempool.space, yedeği blockstream.info;
 * adresler config.js'te. İlk adrese ulaşılamazsa ya da sunucu hatası dönerse yedek denenir; "işlem yok"
 * yanıtı (404) kesindir, yedeğe gidilmez.
 *
 * OP_RETURN çıktısı anchor/opreturn.py'deki gibidir: 0x6a (OP_RETURN) 0x20 (32 byte) + kök.
 */

import { SIGNET_API_BASE, SIGNET_API_FALLBACK } from "./config.js";

const HEX64 = /^[0-9a-f]{64}$/;

/** Kökün yazıldığı OP_RETURN scriptPubKey'i (hex). */
export function opReturnScript(merkleRoot) {
  return `6a20${merkleRoot}`;
}

/**
 * Esplora'nın döndürdüğü işlemi proof'a karşı denetler (ağa çıkmaz).
 * Dönen: {status, blockHeight, blockTime}
 *   "ok"           kök işlemde, işlem proof'taki blokta onaylı
 *   "root_missing" işlemde bu kökün OP_RETURN'ü yok
 *   "unconfirmed"  işlem henüz bir blokta değil
 *   "other_block"  işlem onaylı ama proof'taki bloktan farklı bir blokta (zincir yeniden düzenlenmiş olabilir)
 */
export function checkTransaction(proof, tx) {
  const scripts = (tx?.vout ?? []).map((o) => String(o.scriptpubkey ?? "").toLowerCase());
  if (!scripts.includes(opReturnScript(proof.merkleRoot))) return { status: "root_missing" };
  const s = tx.status ?? {};
  if (!s.confirmed) return { status: "unconfirmed" };
  const result = {
    blockHeight: s.block_height ?? null,
    blockTime: Number.isFinite(s.block_time) ? new Date(s.block_time * 1000).toISOString() : null,
  };
  if (proof.blockHash && s.block_hash && s.block_hash !== proof.blockHash) return { status: "other_block", ...result };
  return { status: "ok", ...result };
}

/**
 * Proof'u public signet API'sinde denetler.
 * Ek durumlar: "unavailable" (reason "network": regtest gibi public node'u olmayan ağ; reason "no_api":
 * adres henüz yok), "not_found" (işlem bulunamadı), "error" (API'ye ulaşılamadı ya da yanıt bozuk).
 */
export async function checkOnChain(
  proof,
  { apiBase = SIGNET_API_BASE, fallbackBase = SIGNET_API_FALLBACK, fetchImpl = globalThis.fetch } = {},
) {
  if (proof?.network !== "signet") return { status: "unavailable", reason: "network" };
  if (!apiBase) return { status: "unavailable", reason: "no_api" };
  if (!HEX64.test(proof.txid ?? "") || !HEX64.test(proof.merkleRoot ?? "")) return { status: "error" };
  let result = await checkWith(apiBase, proof, fetchImpl);
  if (result.status === "error" && fallbackBase && fallbackBase !== apiBase) {
    result = await checkWith(fallbackBase, proof, fetchImpl);
  }
  return result;
}

/** Tek bir API adresine sorar; ulaşılamazsa ya da yanıt bozuksa "error". */
async function checkWith(base, proof, fetchImpl) {
  let response;
  try {
    response = await fetchImpl(`${base.replace(/\/$/, "")}/tx/${proof.txid}`);
  } catch {
    return { status: "error" };
  }
  if (response.status === 404 || response.status === 400) return { status: "not_found" };
  if (!response.ok) return { status: "error" };
  try {
    return checkTransaction(proof, await response.json());
  } catch {
    return { status: "error" };
  }
}

/** Zincir kontrolü sonucunun Türkçe metni ve kutu türü. */
export function chainText(result) {
  switch (result.status) {
    case "ok":
      return [
        "success",
        "Zincirde doğrulandı: kök bu işlemin OP_RETURN çıktısında, işlem kanıttaki blokta onaylı.",
      ];
    case "root_missing":
      return ["error", "İşlem bulundu ama OP_RETURN çıktısında bu kök yok. Kanıt bu işleme ait değil."];
    case "unconfirmed":
      return ["info", "İşlem bulundu ama henüz bir blokta onaylanmadı."];
    case "other_block":
      return ["error", "İşlem kanıtta yazandan farklı bir blokta. Zincir yeniden düzenlenmiş olabilir."];
    case "not_found":
      return ["error", "İşlem signet'te bulunamadı."];
    case "unavailable":
      return result.reason === "network"
        ? ["info", "Zincir kontrolü bu ağda yapılamıyor (public node yok). Dosya ve Merkle yolu doğrulandı."]
        : ["info", "Zincir kontrolü henüz açık değil. Dosya ve Merkle yolu doğrulandı."];
    default:
      return ["info", "Zincir kontrolü şu an yapılamadı: signet API'sine ulaşılamadı. Yeniden dene."];
  }
}
