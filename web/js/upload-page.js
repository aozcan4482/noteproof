/*
NOTEPROOF-FILE
module:   web
owner:    erdener         second: aysu
story:    S1, S3, S4, S6
contract: 02#7 POST /api/accounts, GET /api/vocabulary, POST /api/notes/preview, POST /api/notes
depends:  web/js/api.js
status:   wip
*/
/**
 * Yükleme sayfası (web/upload.html). Akış üç adımdır: dosya seçimi → öneriler ve onay → sonuç.
 *
 * Kurallar (01 bölüm 5, S3, S4):
 * - Onaya kadar hiçbir kayıt isteği gitmez; "Vazgeç" hiçbir istek göndermez.
 * - Konu yalnızca sözlük listesinden eklenir; serbest metinle konu yazılamaz.
 * - Kopya uyarısı hüküm değildir: metin "Olası kopya", bağlantı önceki notun kanıtıdır; skor gösterilmez.
 * Sözlük (GET /api/vocabulary) kayıt servisine gelene kadar sahte veriden okunur (config.js MOCK_ENDPOINTS).
 */

import { ApiError, clearSession, confirmNote, createAccount, getSession, getVocabulary, previewNote } from "./api.js";
import {
  COPY_NOTE_TEXT,
  PENDING_TEXT,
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
const VIEWS = ["account-view", "pick-view", "review-view", "done-view"];

let vocabulary = { courses: [] };
let preview = null; // son önizleme yanıtı
let topics = []; // yazarın şu an seçili konuları (yerel kimlikler)

function el(tag, attrs = {}, text) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
  if (text !== undefined) node.textContent = text;
  return node;
}

function show(viewId) {
  for (const id of VIEWS) $(id).hidden = id !== viewId;
}

function showError(err, text) {
  $("error").textContent = text ?? errorText(err instanceof ApiError ? err.code : "unknown");
  $("error").hidden = false;
}

/** Token geçersizse (sunucu yeniden kuruldu, hesap silindi) oturum bırakılır ve hesap adımına dönülür. */
function onUnauthorized(err) {
  clearSession();
  startPick();
  showError(err);
}

function clearError() {
  $("error").hidden = true;
}

/** Proof bağlantısı: API "/api/notes/<hash>/proof" verir; kullanıcıyı proof sayfasına götürürüz. */
function proofPageUrl(noteHash) {
  return `proof.html?hash=${encodeURIComponent(noteHash)}`;
}

// ---------------------------------------------------------------------------
// Hesap
// ---------------------------------------------------------------------------

function startPick() {
  const session = getSession();
  if (!session?.token) {
    show("account-view");
    return;
  }
  $("current-pseudonym").textContent = `@${session.pseudonym}`;
  $("pick-status").textContent = "";
  $("file-input").value = "";
  show("pick-view");
}

async function onCreateAccount(event) {
  event.preventDefault();
  clearError();
  try {
    await createAccount($("pseudonym").value);
    startPick();
  } catch (err) {
    // Sunucu kurala uymayan takma adı invalid_request ile reddeder; kullanıcıya kuralı söyleriz.
    const rule = "Takma ad 3–32 karakter olmalı: küçük harf, rakam, _ ve -.";
    if (err.code === "invalid_request") showError(err, rule);
    else showError(err);
  }
}

// ---------------------------------------------------------------------------
// 3a → 3b: önizleme (hiçbir şey kaydedilmez)
// ---------------------------------------------------------------------------

async function onFile(file) {
  if (!file) return;
  clearError();
  $("pick-status").textContent = "Dosya inceleniyor...";
  try {
    preview = await previewNote(file);
  } catch (err) {
    $("pick-status").textContent = "";
    if (err.code === "unauthorized") onUnauthorized(err);
    else showError(err);
    return;
  }
  renderReview(file.name);
}

function renderCopyWarnings(warnings) {
  const box = $("copy-warnings");
  box.replaceChildren();
  for (const w of warnings) {
    const strip = el("div", { class: "copy-note" });
    strip.append(el("strong", {}, "! Olası kopya"), el("br"));
    strip.append(COPY_NOTE_TEXT, el("br"));
    strip.append(`@${w.earlierAuthor} · ${formatDate(w.earlierRegisteredAt)} `);
    strip.append(el("a", { href: proofPageUrl(w.earlierNoteHash) }, "Önceki notun kanıtı ›"));
    box.append(strip);
  }
}

function renderReview(fileName) {
  $("file-name").textContent = fileName;
  $("note-hash").textContent = shortHash(preview.noteHash);
  $("violations").hidden = true;
  $("checked").checked = false;
  $("save").disabled = true;

  const already = preview.alreadyRegistered;
  $("already").hidden = !already;
  $("confirm-form").hidden = Boolean(already);
  // Öneri yoksa sunucu boş bir öneri döndürür (ders yok, konu yok); o zaman neden boş olduğunu söyleriz.
  const suggested = Boolean(preview.suggestion?.course || preview.suggestion?.topics?.length);
  $("no-suggestion").hidden = Boolean(already) || suggested;
  if (already) {
    $("already").replaceChildren(
      `Bu dosya ${formatDate(already.registeredAt)} tarihinde @${already.author} tarafından kaydedildi. `,
      el("a", { href: proofPageUrl(preview.noteHash) }, "Kanıtı gör"),
    );
    renderCopyWarnings([]);
    show("review-view");
    return;
  }

  renderCopyWarnings(preview.copyWarnings ?? []);
  const suggestion = preview.suggestion ?? { course: null, topics: [], summary: "" };
  $("title").value = fileName.replace(/\.[^.]+$/, "");
  fillCourses(suggestion.course);
  topics = [...suggestion.topics];
  renderTopics();
  $("summary").value = suggestion.summary;
  show("review-view");
}

// ---------------------------------------------------------------------------
// Ders ve konu seçimi: yalnızca sözlükten
// ---------------------------------------------------------------------------

function fillCourses(selected) {
  const select = $("course");
  select.replaceChildren(el("option", { value: "" }, "Ders seç"));
  for (const course of vocabulary.courses) select.append(el("option", { value: course.id }, course.labelTr));
  select.value = selected && findCourse(vocabulary, selected) ? selected : "";
}

function renderTopics() {
  const list = $("topics");
  list.replaceChildren();
  for (const id of topics) {
    const chip = el("li", { class: "chip" }, labelFor(vocabulary, id));
    const remove = el("button", { type: "button", "aria-label": `${labelFor(vocabulary, id)} konusunu çıkar` }, "×");
    remove.addEventListener("click", () => {
      topics = topics.filter((t) => t !== id);
      renderTopics();
    });
    chip.append(remove);
    list.append(chip);
  }

  const add = $("add-topic");
  add.replaceChildren(el("option", { value: "" }, "+ Listeden konu ekle"));
  const course = findCourse(vocabulary, $("course").value);
  add.disabled = !course;
  if (!course) return;
  for (const item of topicTree(course)) {
    if (topics.includes(item.id)) continue;
    add.append(el("option", { value: item.id }, `${"   ".repeat(item.depth)}${item.label}`));
  }
}

function onCourseChange() {
  // Ders değişince önceki dersin konuları geçersiz olur; yalnızca yeni dersin konuları kalır.
  const course = findCourse(vocabulary, $("course").value);
  const valid = new Set(course ? course.topics.map((t) => t.id) : []);
  topics = topics.filter((t) => valid.has(t));
  renderTopics();
}

function onAddTopic() {
  const id = $("add-topic").value;
  if (id && !topics.includes(id)) topics.push(id);
  renderTopics();
}

// ---------------------------------------------------------------------------
// 3b → 3c: onay (tek kayıt isteği burada)
// ---------------------------------------------------------------------------

function showViolations(violations) {
  const box = $("violations");
  const list = el("ul");
  for (const v of violations) list.append(el("li", {}, v.message));
  box.replaceChildren(el("span", {}, "Konuyu listeden seç."), list);
  box.hidden = false;
  for (const [path, id] of [["np:topic", "add-topic"], ["np:course", "course"]]) {
    if (!violations.some((v) => v.path === path)) continue;
    $(id).classList.add("field-invalid");
    $(id).setAttribute("aria-invalid", "true");
  }
  const reduce = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
  box.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
}

async function onConfirm(event) {
  event.preventDefault();
  clearError();
  $("violations").hidden = true;
  for (const id of ["add-topic", "course"]) {
    $(id).classList.remove("field-invalid");
    $(id).removeAttribute("aria-invalid");
  }

  const body = {
    previewToken: preview.previewToken,
    title: $("title").value.trim(),
    course: $("course").value,
    topics: [...topics],
    summary: $("summary").value.trim(),
    confirmed: $("checked").checked,
  };
  // Kaydet düğmesi istek sürerken kapalı: çift tıklama ikinci bir kayıt isteği (409) göndermesin.
  $("save").disabled = true;
  $("confirm-form").setAttribute("aria-busy", "true");
  try {
    const created = await confirmNote(body);
    $("done-hash").textContent = shortHash(created.noteHash);
    $("done-registered").textContent = formatDateTime(created.registeredAt);
    $("done-view-note").href = `index.html#not/${created.noteHash}`;
    $("done-proof").href = proofPageUrl(created.noteHash);
    $("done-copy").onclick = () => navigator.clipboard?.writeText(created.noteHash);
    show("done-view");
  } catch (err) {
    if (err.code === "shape_violation") showViolations(err.violations);
    else if (err.code === "unauthorized") onUnauthorized(err);
    else if (err.code === "preview_expired") {
      preview = null;
      startPick();
      showError(err);
    } else showError(err);
  } finally {
    $("confirm-form").removeAttribute("aria-busy");
    $("save").disabled = !$("checked").checked;
  }
}

function onCancel() {
  // Vazgeç: hiçbir istek gönderilmez, önizleme unutulur.
  preview = null;
  topics = [];
  clearError();
  startPick();
}

// ---------------------------------------------------------------------------
// Başlangıç
// ---------------------------------------------------------------------------

function setupDropzone() {
  const zone = $("dropzone");
  zone.addEventListener("dragover", (event) => {
    event.preventDefault();
    zone.classList.add("dragover");
  });
  zone.addEventListener("dragleave", () => zone.classList.remove("dragover"));
  zone.addEventListener("drop", (event) => {
    event.preventDefault();
    zone.classList.remove("dragover");
    onFile(event.dataTransfer.files[0]);
  });
  $("file-input").addEventListener("change", (event) => onFile(event.target.files[0]));
}

async function init() {
  try {
    vocabulary = await getVocabulary();
  } catch (err) {
    showError(err);
  }
  $("account-form").addEventListener("submit", onCreateAccount);
  // Takma ad sunucuda küçük harfe çevrilir; kullanıcı yazarken de küçük harfi görsün.
  $("pseudonym").addEventListener("input", (event) => {
    event.target.value = event.target.value.toLowerCase();
  });
  $("change-account").addEventListener("click", () => {
    clearSession();
    startPick();
  });
  setupDropzone();
  $("course").addEventListener("change", onCourseChange);
  $("add-topic").addEventListener("change", onAddTopic);
  $("checked").addEventListener("change", () => {
    $("save").disabled = !$("checked").checked;
  });
  $("confirm-form").addEventListener("submit", onConfirm);
  $("cancel").addEventListener("click", onCancel);
  $("new-note").addEventListener("click", onCancel);
  $("done-pending").textContent = PENDING_TEXT;
  setupTerms();
  startPick();
}

init();
