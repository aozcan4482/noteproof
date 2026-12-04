/*
NOTEPROOF-FILE
module:   tests/web
owner:    erdener         second: burak
story:    S1, S5, S7
contract: -
depends:  web/js/terms.js
status:   wip
*/
// Terim açıklamalarının testleri (issue #86): her "?" düğmesinin bir metni ve sayfada bir hedefi var mı.
// Çalıştırma (repo kökünde): node --test

import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

import { TERM_TEXTS } from "../../web/js/terms.js";

const PAGES = ["index.html", "upload.html", "proof.html"];
const page = (name) => readFileSync(new URL(`../../web/${name}`, import.meta.url), "utf8");

test("hash, Merkle yolu ve signet için açıklama var", () => {
  for (const term of ["hash", "merkle", "signet"]) {
    assert.ok(TERM_TEXTS[term].label.length > 0, term);
    assert.ok(TERM_TEXTS[term].text.length > 40, term);
  }
  assert.match(TERM_TEXTS.hash.label, /parmak izi/);
});

test("sayfalardaki her ? düğmesinin terimi tanımlı ve hedef ögesi sayfada", () => {
  let count = 0;
  for (const name of PAGES) {
    const html = page(name);
    for (const [, term, target] of html.matchAll(/class="term-help" data-term="([^"]+)" data-target="([^"]+)"/g)) {
      count += 1;
      assert.ok(TERM_TEXTS[term], `${name}: ${term}`);
      assert.match(html, new RegExp(`id="${target}" class="term-text" hidden`), `${name}: ${target}`);
    }
  }
  assert.ok(count >= 6);
});

test("proof sayfasında üç terim de açıklanır; dış kaynak yüklenmez", () => {
  const html = page("proof.html");
  for (const term of ["hash", "merkle", "signet"]) assert.match(html, new RegExp(`data-term="${term}"`));
  assert.doesNotMatch(html, /(src|href)="https?:/);
});

test("kanıtın sınırı sonucun hemen altında yazar (issue #90)", () => {
  const html = page("proof.html");
  const verdict = html.indexOf('id="verdict"');
  const limit = html.indexOf('id="verdict-limit"');
  const facts = html.indexOf('<dl class="facts">');
  assert.ok(verdict < limit && limit < facts);
  assert.match(html, /Notu ilk kimin yazdığını göstermez/);
});

test("kanıt sayfasında başlık düzeyleri birer birer artar (erişilebilirlik)", () => {
  const html = page("proof.html");
  const levels = [...html.matchAll(/<h([1-6])\b/g)].map((m) => Number(m[1]));
  for (let i = 1; i < levels.length; i++) assert.ok(levels[i] - levels[i - 1] <= 1, `h${levels[i - 1]} → h${levels[i]}`);
});
