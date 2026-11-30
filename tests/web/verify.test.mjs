/*
NOTEPROOF-FILE
module:   tests/web
owner:    erdener         second: burak
story:    S7
contract: 02#6 proof dosyası, 02#5.5 Merkle kuralları
depends:  web/js/verify.js, tests/vectors/ (BRK-3)
status:   wip
*/
// Tarayıcıdaki doğrulayıcının testleri. Burak'ın vektörleri (tests/vectors/) Python tarafında da
// kullanılıyor; iki taraf aynı dosyada aynı sonucu vermeli.
// Çalıştırma (repo kökünde): node --test

import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

import { merkleRootFrom, sha256Hex, verifyMerkle, verifyProof } from "../../web/js/verify.js";

const vectorsUrl = new URL("../vectors/", import.meta.url);
const vectors = JSON.parse(readFileSync(new URL("merkle_vectors.json", vectorsUrl), "utf8"));
const sampleNote = new Uint8Array(readFileSync(new URL("sample_note.txt", vectorsUrl)));
const sampleProof = JSON.parse(readFileSync(new URL("sample_proof.json", vectorsUrl), "utf8"));

test("sha256Hex bilinen değerleri verir", async () => {
  const enc = new TextEncoder();
  assert.equal(
    await sha256Hex(enc.encode("")),
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  );
  assert.equal(
    await sha256Hex(enc.encode("abc")),
    "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
  );
  // ArrayBuffer da kabul edilir (File.arrayBuffer() bunu döndürür).
  assert.equal(await sha256Hex(enc.encode("abc").buffer), await sha256Hex(enc.encode("abc")));
});

test("vektör dosyası beklenen kuralları anlatıyor", () => {
  assert.equal(vectors.hashAlgorithm, "SHA-256");
  assert.equal(vectors.leafPrefix, "00");
  assert.equal(vectors.nodePrefix, "01");
  assert.deepEqual(
    vectors.trees.map((t) => t.leafCount),
    [1, 2, 3, 5, 8],
  );
});

for (const tree of vectors.trees) {
  test(`${tree.leafCount} yapraklı ağaç: her yaprağın path'i köke varıyor`, async () => {
    assert.equal(tree.proofs.length, tree.leafCount);
    for (const p of tree.proofs) {
      assert.equal(p.noteHash, tree.noteHashes[p.index]);
      assert.equal(await merkleRootFrom(p.noteHash, p.merklePath), tree.merkleRoot, `yaprak ${p.index}`);
      assert.equal(await verifyMerkle(p.noteHash, p.merklePath, tree.merkleRoot), p.expected, `yaprak ${p.index}`);
    }
  });
}

test("bozulmuş vektörlerin hepsi reddediliyor", async () => {
  assert.ok(vectors.negative.length > 0);
  for (const n of vectors.negative) {
    assert.equal(await verifyMerkle(n.noteHash, n.merklePath, n.merkleRoot), n.expected, n.name);
    assert.equal(n.expected, false, n.name);
  }
});

test("test_s7_acceptance: örnek not örnek proof ile doğrulanıyor", async () => {
  const r = await verifyProof(sampleNote, sampleProof);
  assert.equal(r.reason, null);
  assert.equal(r.ok, true);
  assert.equal(r.fileHash, sampleProof.noteHash);
  assert.equal(r.computedRoot, sampleProof.merkleRoot);
});

test("test_s7_rejection: tek karakteri değişen not reddediliyor (01 bölüm 7)", async () => {
  const changed = sampleNote.slice();
  changed[0] = changed[0] === 0x41 ? 0x42 : 0x41;
  const r = await verifyProof(changed, sampleProof);
  assert.equal(r.ok, false);
  assert.equal(r.reason, "hash_mismatch");
  assert.notEqual(r.fileHash, sampleProof.noteHash);
});

test("arayüzün sahte verisi (web/mock) kendi içinde tutarlı", async () => {
  const mockUrl = new URL("../../web/mock/", import.meta.url);
  const note = new Uint8Array(readFileSync(new URL("ornek-not.txt", mockUrl)));
  const proof = JSON.parse(readFileSync(new URL("proof.json", mockUrl), "utf8"));
  assert.deepEqual(await verifyProof(note, proof), {
    ok: true,
    reason: null,
    fileHash: proof.noteHash,
    computedRoot: proof.merkleRoot,
  });
});

test("path'i ya da kökü bozulmuş proof reddediliyor", async () => {
  const wrongRoot = { ...sampleProof, merkleRoot: "0".repeat(64) };
  assert.equal((await verifyProof(sampleNote, wrongRoot)).reason, "root_mismatch");

  const flipped = {
    ...sampleProof,
    merklePath: sampleProof.merklePath.map((s, i) =>
      i === 0 ? { ...s, side: s.side === "left" ? "right" : "left" } : s,
    ),
  };
  assert.equal((await verifyProof(sampleNote, flipped)).reason, "root_mismatch");
});

test("biçimi bozuk ya da farklı kurallı proof doğrulanmıyor", async () => {
  assert.equal((await verifyProof(sampleNote, null)).reason, "bad_proof");
  assert.equal((await verifyProof(sampleNote, { ...sampleProof, noteHash: "abc" })).reason, "bad_proof");
  assert.equal(
    (await verifyProof(sampleNote, { ...sampleProof, merklePath: [{ side: "up", sibling: "0".repeat(64) }] })).reason,
    "bad_proof",
  );
  assert.equal(
    (await verifyProof(sampleNote, { ...sampleProof, hashAlgorithm: "SHA-1" })).reason,
    "unsupported_proof",
  );
  assert.equal((await verifyProof(sampleNote, { ...sampleProof, leafPrefix: "01" })).reason, "unsupported_proof");
});
