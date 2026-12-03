/*
NOTEPROOF-FILE
module:   tests/web
owner:    erdener         second: burak
story:    S7
contract: 02#6 proof dosyası, 02#5.5 OP_RETURN biçimi
depends:  web/js/chain.js, web/js/verify.js, tests/vectors/ (BRK-3)
status:   wip
*/
// Proof sayfasının zincir kontrolü ve ağaç çizimi için Merkle düzeyleri. Ağa çıkmaz: signet API'si
// Esplora biçiminde sahte yanıtlarla taklit edilir. Çalıştırma (repo kökünde): node --test

import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

import { chainText, checkOnChain, checkTransaction, opReturnScript } from "../../web/js/chain.js";
import { SIGNET_API_BASE, SIGNET_API_FALLBACK, SIGNET_EXPLORER_TX_URL } from "../../web/js/config.js";
import { leafOf, merkleLevels } from "../../web/js/verify.js";

const vectors = JSON.parse(readFileSync(new URL("../vectors/merkle_vectors.json", import.meta.url), "utf8"));
const sampleProof = JSON.parse(readFileSync(new URL("../vectors/sample_proof.json", import.meta.url), "utf8"));
const signetProof = { ...sampleProof, network: "signet" };
const API = "https://signet.example/api";
const FALLBACK = "https://yedek.example/api";

/** Esplora GET /tx/{txid} yanıtı: kök OP_RETURN'de, işlem proof'taki blokta onaylı. */
function esploraTx(proof, overrides = {}) {
  return {
    txid: proof.txid,
    vout: [
      { scriptpubkey: "0014" + "ab".repeat(20), value: 9000 },
      { scriptpubkey: opReturnScript(proof.merkleRoot), value: 0 },
    ],
    status: { confirmed: true, block_height: 101, block_hash: proof.blockHash, block_time: 1795910400 },
    ...overrides,
  };
}

function fakeFetch(status, body) {
  const calls = [];
  const fn = async (url) => {
    calls.push(url);
    return new Response(JSON.stringify(body), { status });
  };
  fn.calls = calls;
  return fn;
}

test("OP_RETURN scripti anchor/opreturn.py ile aynı: 6a 20 + kök", () => {
  assert.equal(opReturnScript("ab".repeat(32)), "6a20" + "ab".repeat(32));
});

test("test_s7_acceptance: kök işlemde ve işlem proof'taki blokta onaylıysa zincirde doğrulanır", async () => {
  const fetchImpl = fakeFetch(200, esploraTx(signetProof));
  const result = await checkOnChain(signetProof, { apiBase: API, fetchImpl });
  assert.equal(result.status, "ok");
  assert.equal(result.blockHeight, 101);
  assert.equal(result.blockTime, new Date(1795910400 * 1000).toISOString());
  assert.deepEqual(fetchImpl.calls, [`${API}/tx/${signetProof.txid}`]);
  assert.equal(chainText(result)[0], "success");
});

test("işlemde bu kök yoksa reddedilir", () => {
  const tx = esploraTx(signetProof, { vout: [{ scriptpubkey: opReturnScript("00".repeat(32)) }] });
  assert.equal(checkTransaction(signetProof, tx).status, "root_missing");
});

test("onaysız işlem ve başka bloktaki işlem ayrı durumlar", () => {
  const pending = esploraTx(signetProof, { status: { confirmed: false } });
  assert.equal(checkTransaction(signetProof, pending).status, "unconfirmed");
  const moved = esploraTx(signetProof, {
    status: { confirmed: true, block_height: 102, block_hash: "ff".repeat(32), block_time: 1795911000 },
  });
  assert.equal(checkTransaction(signetProof, moved).status, "other_block");
});

test("regtest proof'u ve API adresi olmadan ağa hiç çıkılmaz", async () => {
  const fetchImpl = fakeFetch(200, {});
  assert.deepEqual(await checkOnChain(sampleProof, { apiBase: API, fetchImpl }), {
    status: "unavailable",
    reason: "network",
  });
  assert.deepEqual(await checkOnChain(signetProof, { apiBase: null, fetchImpl }), {
    status: "unavailable",
    reason: "no_api",
  });
  assert.deepEqual(fetchImpl.calls, []);
});

test("bulunamayan işlem, bozuk yanıt ve ağ hatası", async () => {
  assert.equal((await checkOnChain(signetProof, { apiBase: API, fetchImpl: fakeFetch(404, {}) })).status, "not_found");
  assert.equal((await checkOnChain(signetProof, { apiBase: API, fetchImpl: fakeFetch(500, {}) })).status, "error");
  const down = async () => {
    throw new TypeError("failed to fetch");
  };
  assert.equal((await checkOnChain(signetProof, { apiBase: API, fetchImpl: down })).status, "error");
});

test("K-008 adresleri: mempool.space signet API'si, blockstream.info yedeği, mempool.space gezgini", () => {
  assert.equal(SIGNET_API_BASE, "https://mempool.space/signet/api");
  assert.equal(SIGNET_API_FALLBACK, "https://blockstream.info/signet/api");
  assert.equal(SIGNET_EXPLORER_TX_URL, "https://mempool.space/signet/tx/");
});

test("ilk API'ye ulaşılamazsa yedek API denenir", async () => {
  const calls = [];
  const fetchImpl = async (url) => {
    calls.push(url);
    if (url.startsWith(API)) throw new TypeError("failed to fetch");
    return new Response(JSON.stringify(esploraTx(signetProof)), { status: 200 });
  };
  const result = await checkOnChain(signetProof, { apiBase: API, fallbackBase: FALLBACK, fetchImpl });
  assert.equal(result.status, "ok");
  assert.deepEqual(calls, [`${API}/tx/${signetProof.txid}`, `${FALLBACK}/tx/${signetProof.txid}`]);
});

test("işlem bulunamadıysa (404) yedeğe gidilmez", async () => {
  const fetchImpl = fakeFetch(404, {});
  const result = await checkOnChain(signetProof, { apiBase: API, fallbackBase: FALLBACK, fetchImpl });
  assert.equal(result.status, "not_found");
  assert.equal(fetchImpl.calls.length, 1);
});

test("her zincir durumunun Türkçe bir metni var", () => {
  for (const status of ["ok", "root_missing", "unconfirmed", "other_block", "not_found", "unavailable", "error"]) {
    const [kind, text] = chainText({ status, reason: "network" });
    assert.ok(["success", "error", "info"].includes(kind), status);
    assert.ok(text.length > 20, status);
  }
});

test("ağaç çizimi: her düzeyin üst düğümü bir sonrakinin dalı, sonuncusu kök", async () => {
  for (const tree of vectors.trees) {
    for (const p of tree.proofs) {
      const levels = await merkleLevels(p.noteHash, p.merklePath);
      assert.equal(levels.length, p.merklePath.length);
      if (levels.length === 0) {
        assert.equal(await leafOf(p.noteHash), tree.merkleRoot);
        continue;
      }
      assert.equal(levels[0].own, await leafOf(p.noteHash));
      for (let i = 1; i < levels.length; i++) assert.equal(levels[i].own, levels[i - 1].parent);
      assert.equal(levels.at(-1).parent, tree.merkleRoot);
      assert.deepEqual(
        levels.map((l) => [l.side, l.sibling]),
        p.merklePath.map((s) => [s.side, s.sibling]),
      );
    }
  }
});
