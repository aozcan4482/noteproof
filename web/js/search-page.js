/*
NOTEPROOF-FILE
module:   web
owner:    erdener         second: aysu
story:    S5, S6
contract: 02#7 GET /api/vocabulary, GET /api/search, GET /api/notes/{hash}
depends:  web/js/api.js
status:   wip
*/
/**
 * Arama sayfası (web/index.html): ders ve konu süzgeçleri, not kartları, kart ayrıntısı.
 * Ayrıntı aynı sayfada ayrı bir görünümdür; adres "#not/<hash>" olur, geri tuşu listeye döner.
 * Yazar olarak yalnızca takma ad gösterilir; kopya için metin her zaman "Olası kopya"dır.
 */

import { getNote, getVocabulary, searchAnswer, searchNotes } from "./api.js";
import {
  COPY_NOTE_TEXT,
  PENDING_TEXT,
  badgeText,
  errorText,
  findCourse,
  formatDate,
  formatDateTime,
  labelFor,
  shortHash,
  topicTree,
} from "./helpers.js";
import { setupTerms } from "./terms.js";

const $ = (id) => document.getElementById(id);
let vocabulary = { courses: [] };

function el(tag, attrs = {}, text) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
  if (text !== undefined) node.textContent = text;
  return node;
}

function badge(proofStatus) {
  return el("span", { class: `badge ${proofStatus === "proven" ? "proven" : "pending"}` }, badgeText(proofStatus));
}

/** "Olası kopya" satırı: hüküm vermez (issue #95), önceki notun proof sayfasına bağlanır. */
function copyNote(possibleCopyOf) {
  const box = el("div", { class: "copy-note" });
  box.append(el("strong", {}, "! Olası kopya"), el("br"));
  box.append(`${COPY_NOTE_TEXT} `);
  box.append(el("a", { href: `proof.html?hash=${encodeURIComponent(possibleCopyOf)}` }, "Önceki notun kanıtı ›"));
  return box;
}

function courseLine(card) {
  const topics = card.topics.map((t) => labelFor(vocabulary, t)).join(", ");
  return `${labelFor(vocabulary, card.course)} · ${topics}`;
}

// ---------------------------------------------------------------------------
// Süzgeçler
// ---------------------------------------------------------------------------

function fillCourses() {
  const select = $("course");
  for (const course of vocabulary.courses) select.append(el("option", { value: course.id }, course.labelTr));
}

function fillTopics() {
  const select = $("topic");
  select.replaceChildren(el("option", { value: "" }, "Bütün konular"));
  const course = findCourse(vocabulary, $("course").value);
  select.disabled = !course;
  if (!course) return;
  for (const item of topicTree(course)) {
    // Alt konular girintiyle gösterilir; girinti için bölünmez boşluk kullanılır.
    select.append(el("option", { value: item.id }, `${"   ".repeat(item.depth)}${item.label}`));
  }
}

// ---------------------------------------------------------------------------
// Sonuç listesi
// ---------------------------------------------------------------------------

function renderResults(results) {
  const list = $("results");
  list.replaceChildren();
  $("result-count").textContent = results.length ? `${results.length} not bulundu` : "";
  $("empty").hidden = results.length > 0;
  // Sonuç yoksa ve bir konu seçiliyse en sık neden yanlış konudur (issue #94): tek dokunuşla bütün konular.
  const topicChosen = Boolean($("topic").value);
  $("empty-text").textContent = topicChosen
    ? "Bu konuda kayıtlı not bulunamadı. Konuyu \"Bütün konular\" yapıp yeniden dene."
    : "Bu aramaya uyan kayıtlı not yok.";
  $("all-topics").hidden = !topicChosen;

  for (const card of results) {
    const item = el("li", { class: "card" });
    const link = el("a", { class: "card-link", href: `#not/${card.noteHash}` });
    link.append(
      el("p", { class: "card-title" }, card.title),
      el("p", { class: "meta" }, courseLine(card)),
      el("p", { class: "meta" }, `@${card.author} · ${formatDate(card.registeredAt)}`),
      badge(card.proofStatus),
    );
    if (card.proofStatus === "pending") link.append(el("p", { class: "meta" }, PENDING_TEXT));
    item.append(link);
    if (card.possibleCopyOf) item.append(copyNote(card.possibleCopyOf));
    list.append(item);
  }
}

/**
 * Arama yanıtı (ERD-8). Cümlelerdeki numara, notun listedeki sırasıdır ve not ayrıntısına bağlanır.
 * Yanıt gelmezse, hata verirse ya da bu arama artık güncel değilse kutu gizli kalır.
 */
let answerRequest = 0;
async function loadAnswer(params, results) {
  const box = $("answer");
  box.hidden = true;
  const mine = ++answerRequest;
  if (!results.length) return;
  let answer = null;
  try {
    ({ answer } = await searchAnswer(params));
  } catch {
    return;
  }
  if (mine !== answerRequest || !answer?.sentences?.length) return;
  const order = new Map(results.map((card, i) => [card.noteHash, { n: i + 1, title: card.title }]));
  const body = $("answer-sentences");
  body.replaceChildren();
  for (const sentence of answer.sentences) {
    const cited = sentence.notes.filter((h) => order.has(h));
    if (!cited.length) continue; // listede olmayan nota atıf gösterilmez
    const p = el("p", {}, `${sentence.text} `);
    for (const h of cited) {
      const { n, title } = order.get(h);
      p.append(el("a", { class: "cite", href: `#not/${h}`, "aria-label": `Kaynak ${n}: ${title}` }, `[${n}]`), " ");
    }
    body.append(p);
  }
  box.hidden = body.childElementCount === 0;
}

async function runSearch() {
  const submit = $("search-form").querySelector('button[type="submit"]');
  $("search-error").hidden = true;
  // İstek sürerken: düğme kapalı, liste meşgul, sayaç satırı ekran okuyucuya "Aranıyor" der (aria-live).
  submit.disabled = true;
  $("results").setAttribute("aria-busy", "true");
  $("result-count").textContent = "Aranıyor...";
  $("answer").hidden = true;
  answerRequest++; // önceki aramanın geç gelen yanıtı gösterilmez
  try {
    const params = { course: $("course").value, topic: $("topic").value, q: $("q").value.trim() };
    const { results } = await searchNotes(params);
    renderResults(results);
    loadAnswer(params, results); // beklenmez: sonuçlar yanıtı beklemeden görünür
  } catch (err) {
    renderResults([]);
    $("empty").hidden = true;
    $("search-error").textContent = errorText(err.code);
    $("search-error").hidden = false;
  } finally {
    submit.disabled = false;
    $("results").removeAttribute("aria-busy");
  }
}

// ---------------------------------------------------------------------------
// Ayrıntı görünümü
// ---------------------------------------------------------------------------

async function showDetail(noteHash) {
  $("search-view").hidden = true;
  $("detail-view").hidden = false;
  $("detail").hidden = true;
  $("detail-error").hidden = true;
  $("d-copy-status").textContent = "";

  let card;
  try {
    card = await getNote(noteHash);
  } catch (err) {
    $("detail-error").textContent = errorText(err.code);
    $("detail-error").hidden = false;
    return;
  }

  $("d-title").textContent = card.title;
  $("d-course").textContent = labelFor(vocabulary, card.course);
  $("d-topics").replaceChildren(...card.topics.map((t) => el("li", { class: "chip static" }, labelFor(vocabulary, t))));
  $("d-summary").textContent = card.summary || "Özet girilmemiş.";
  $("d-author").textContent = `@${card.author}`;
  $("d-registered").textContent = formatDateTime(card.registeredAt);

  const proven = card.proofStatus === "proven";
  $("d-badge").replaceWith(Object.assign(badge(card.proofStatus), { id: "d-badge" }));
  $("d-proof-text").textContent = proven
    ? "Bu dosya Bitcoin'e damgalandı. Kanıtı hesap açmadan kontrol edebilirsin."
    : `${PENDING_TEXT} Bu bir hata değil; notu yeniden yüklemen gerekmez.`;
  $("d-proof-link").hidden = !proven;
  $("d-proof-link").href = `proof.html?hash=${encodeURIComponent(card.noteHash)}`;

  const copy = $("d-copy");
  copy.hidden = !card.possibleCopyOf;
  if (card.possibleCopyOf) copy.replaceChildren(...copyNote(card.possibleCopyOf).childNodes);

  $("d-hash").textContent = shortHash(card.noteHash);
  $("d-copy-hash").onclick = async () => {
    try {
      await navigator.clipboard.writeText(card.noteHash);
      $("d-copy-status").textContent = "Hash kopyalandı.";
    } catch {
      $("d-copy-status").textContent = card.noteHash;
    }
  };
  $("detail").hidden = false;
}

function showList() {
  $("detail-view").hidden = true;
  $("search-view").hidden = false;
}

function route() {
  const match = location.hash.match(/^#not\/([0-9a-f]{64})$/);
  if (match) showDetail(match[1]);
  else showList();
}

// ---------------------------------------------------------------------------
// Başlangıç
// ---------------------------------------------------------------------------

async function init() {
  try {
    vocabulary = await getVocabulary();
  } catch (err) {
    $("search-error").textContent = errorText(err.code);
    $("search-error").hidden = false;
  }
  fillCourses();
  $("course").addEventListener("change", fillTopics);
  $("search-form").addEventListener("submit", (event) => {
    event.preventDefault();
    runSearch();
  });
  $("all-topics").addEventListener("click", () => {
    $("topic").value = "";
    runSearch();
  });
  setupTerms();
  $("reset-filters").addEventListener("click", () => {
    $("search-form").reset();
    fillTopics();
    runSearch();
  });
  window.addEventListener("hashchange", route);
  route();
  runSearch();
}

init();
