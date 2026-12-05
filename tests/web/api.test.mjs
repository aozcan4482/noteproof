/*
NOTEPROOF-FILE
module:   tests/web
owner:    erdener         second: burak
story:    S1, S3, S4, S5
contract: 02#7 HTTP API (istemci tarafı)
depends:  web/js/api.js, web/js/config.js
status:   wip
*/
// Arayüzün API istemcisinin testleri: hangi istek ne zaman gidiyor, hatalar nasıl dönüyor.
// fetch sahtesiyle çalışır; gerçek sunucu gerekmez. Çalıştırma (repo kökünde): node --test

import { test, beforeEach } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

import {
  ApiError,
  clearSession,
  confirmNote,
  createAccount,
  getNote,
  getProof,
  getSession,
  getVocabulary,
  previewNote,
  searchAnswer,
  searchNotes,
} from "../../web/js/api.js";
import { MAX_UPLOAD_BYTES, MOCK_ENDPOINTS, USE_MOCK } from "../../web/js/config.js";

const mockDir = new URL("../../web/mock/", import.meta.url);
const HASH = "7c1a60358b1eec6b402a1fbcb8cf3961cefb793d82c7f37006d46c5121156950";

let calls = [];
let replies = {};

/** fetch sahtesi: /api/... için replies'taki yanıtı, ./mock/... için web/mock/ dosyasını döndürür. */
globalThis.fetch = async (url, options = {}) => {
  calls.push({ url, method: options.method ?? "GET", headers: options.headers ?? {}, body: options.body });
  if (url.startsWith("./mock/")) {
    return new Response(readFileSync(new URL(url.slice("./mock/".length), mockDir)), { status: 200 });
  }
  const key = `${options.method ?? "GET"} ${url.split("?")[0]}`;
  const reply = replies[key];
  if (!reply) return new Response(JSON.stringify({ error: { code: "not_found", message: "-" } }), { status: 404 });
  return new Response(JSON.stringify(reply.body), { status: reply.status });
};

function apiCalls() {
  return calls.filter((c) => c.url.startsWith("/api/"));
}

async function signIn() {
  replies["POST /api/accounts"] = { status: 201, body: { account: "x", token: "gizli-token" } };
  await createAccount("Mavi_Kalem");
  calls = [];
}

beforeEach(() => {
  calls = [];
  replies = {};
  clearSession();
});

test("bütün uç noktalar gerçek API'den okunur", () => {
  assert.equal(USE_MOCK, false);
  assert.deepEqual(MOCK_ENDPOINTS, []);
});

test("takma ad küçük harfe çevrilip gönderilir ve token oturumda saklanır", async () => {
  replies["POST /api/accounts"] = { status: 201, body: { account: "x", token: "gizli-token" } };
  await createAccount("  Mavi_Kalem ");
  assert.deepEqual(JSON.parse(calls[0].body), { pseudonym: "mavi_kalem" });
  assert.deepEqual(getSession(), { pseudonym: "mavi_kalem", token: "gizli-token" });
});

test("alınmış takma ad 409 pseudonym_taken olarak döner ve oturum açılmaz", async () => {
  replies["POST /api/accounts"] = { status: 409, body: { error: { code: "pseudonym_taken", message: "-" } } };
  await assert.rejects(createAccount("kuzgun"), (err) => err instanceof ApiError && err.code === "pseudonym_taken");
  assert.equal(getSession(), null);
});

test("test_s3_acceptance: önizleme yalnızca /api/notes/preview'a gider, kayıt isteği göndermez", async () => {
  await signIn();
  replies["POST /api/notes/preview"] = { status: 200, body: { previewToken: "p1", noteHash: HASH } };
  const file = new File(["Ücret = girdiler - çıktılar"], "ucret.txt", { type: "text/plain" });
  const preview = await previewNote(file);
  assert.equal(preview.previewToken, "p1");
  assert.deepEqual(
    apiCalls().map((c) => `${c.method} ${c.url}`),
    ["POST /api/notes/preview"],
  );
  assert.equal(apiCalls()[0].headers["X-NoteProof-Token"], "gizli-token");
  assert.ok(apiCalls()[0].body instanceof FormData);
  assert.equal(apiCalls()[0].body.get("file").name, "ucret.txt");
});

test("test_s3_acceptance: kayıt isteği yalnızca onayla ve onay gövdesiyle gider", async () => {
  await signIn();
  replies["POST /api/notes"] = {
    status: 201,
    body: { noteHash: HASH, registeredAt: "2026-11-29T00:00:00Z", status: "registered", proofStatus: "pending" },
  };
  const body = {
    previewToken: "p1",
    title: "Ücretler",
    course: "Course_SEN0401",
    topics: ["Topic_TransactionFees"],
    summary: "",
    confirmed: true,
  };
  const created = await confirmNote(body);
  assert.equal(created.noteHash, HASH);
  assert.deepEqual(apiCalls().map((c) => `${c.method} ${c.url}`), ["POST /api/notes"]);
  assert.deepEqual(JSON.parse(apiCalls()[0].body), body);
});

test("izin verilmeyen tür, 10 MB'tan büyük ve boş dosya sunucuya hiç gönderilmez", async () => {
  await signIn();
  const exe = new File(["x"], "virus.exe", { type: "application/x-msdownload" });
  await assert.rejects(previewNote(exe), (err) => err.code === "unsupported_type");
  const big = new File([new Uint8Array(MAX_UPLOAD_BYTES + 1)], "buyuk.pdf", { type: "application/pdf" });
  await assert.rejects(previewNote(big), (err) => err.code === "too_large");
  const empty = new File([], "bos.txt", { type: "text/plain" });
  await assert.rejects(previewNote(empty), (err) => err.code === "empty_file");
  assert.deepEqual(apiCalls(), []);
});

test("oturum yokken önizleme istenmez; unauthorized döner", async () => {
  const file = new File(["x"], "not.txt", { type: "text/plain" });
  await assert.rejects(previewNote(file), (err) => err.code === "unauthorized");
  assert.deepEqual(apiCalls(), []);
});

test("test_s4_acceptance: shape ihlali ihlal listesiyle birlikte döner", async () => {
  await signIn();
  const violations = [{ shape: "NoteShape", path: "np:topic", message: "Konu sözlükte yok: 'Topic_Yok'" }];
  replies["POST /api/notes"] = { status: 422, body: { error: { code: "shape_violation", message: "-", violations } } };
  await assert.rejects(
    confirmNote({
      previewToken: "p1",
      title: "t",
      course: "Course_SEN0401",
      topics: ["Topic_Yok"],
      summary: "",
      confirmed: true,
    }),
    (err) => err.status === 422 && err.code === "shape_violation" && err.violations[0].path === "np:topic",
  );
});

test("zaten kayıtlı dosya 409 already_registered olarak döner", async () => {
  await signIn();
  replies["POST /api/notes"] = { status: 409, body: { error: { code: "already_registered", message: "-" } } };
  await assert.rejects(confirmNote({ confirmed: true }), (err) => err.code === "already_registered");
});

test("sözlük, not kartı ve proof gerçek API'den okunur", async () => {
  replies["GET /api/vocabulary"] = { status: 200, body: { courses: [{ id: "Course_SEN0401", topics: [] }] } };
  replies[`GET /api/notes/${HASH}`] = { status: 200, body: { noteHash: HASH } };
  replies[`GET /api/notes/${HASH}/proof`] = {
    status: 404,
    body: { error: { code: "proof_pending", message: "-" } },
  };
  const vocabulary = await getVocabulary();
  assert.equal(vocabulary.courses[0].id, "Course_SEN0401");
  assert.equal((await getNote(HASH)).noteHash, HASH);
  await assert.rejects(getProof(HASH), (err) => err.status === 404 && err.code === "proof_pending");
  assert.deepEqual(
    calls.map((c) => `${c.method} ${c.url}`),
    ["GET /api/vocabulary", `GET /api/notes/${HASH}`, `GET /api/notes/${HASH}/proof`],
  );
});

test("arama gerçek API'ye parametrelerle gider", async () => {
  replies["GET /api/search"] = { status: 200, body: { results: [] } };
  await searchNotes({ course: "Course_SEN0401", topic: "Topic_Transactions", q: "ücret" });
  const url = new URL(calls[0].url, "http://x");
  assert.equal(url.pathname, "/api/search");
  assert.equal(url.searchParams.get("topic"), "Topic_Transactions");
  assert.equal(url.searchParams.get("q"), "ücret");
});

test("s5 arama yanıtı ayrı uç noktaya aramayla aynı parametrelerle gider (ERD-8)", async () => {
  replies["GET /api/search/answer"] = { status: 200, body: { answer: null } };
  const { answer } = await searchAnswer({ topic: "Topic_Transactions", q: "ücret" });
  assert.equal(answer, null);
  const url = new URL(calls[0].url, "http://x");
  assert.equal(url.pathname, "/api/search/answer");
  assert.equal(url.searchParams.get("topic"), "Topic_Transactions");
  assert.equal(url.searchParams.get("q"), "ücret");
  assert.equal(url.searchParams.has("course"), false);
});

test("sahte arama yanıtı yalnızca sahte arama sonucundaki notlara atıf yapar", () => {
  const results = JSON.parse(readFileSync(new URL("search.json", mockDir))).results.map((c) => c.noteHash);
  const { answer } = JSON.parse(readFileSync(new URL("search-answer.json", mockDir)));
  assert.ok(answer.sentences.length > 0);
  for (const s of answer.sentences) {
    assert.ok(s.text.length > 0 && s.notes.length > 0);
    for (const h of s.notes) assert.ok(results.includes(h), h);
  }
});

test("sunucuya ulaşılamazsa network hatası döner", async () => {
  const realFetch = globalThis.fetch;
  globalThis.fetch = async () => {
    throw new TypeError("failed to fetch");
  };
  try {
    await assert.rejects(searchNotes({ q: "x" }), (err) => err.code === "network");
  } finally {
    globalThis.fetch = realFetch;
  }
});
