/*
NOTEPROOF-FILE
module:   web
owner:    erdener         second: aysu
story:    S7
contract: 02#6 proof dosyası, 02#7 GET /api/notes/{hash}/proof
depends:  web/js/api.js, web/js/verify.js, web/js/chain.js
status:   wip
*/
/**
 * Proof sayfası (web/proof.html). Hesap gerekmez.
 *
 * Kanıt iki yoldan okunur: bağlantıdaki hash ile sunucudan (proof.html?hash=…) ya da kullanıcının
 * seçtiği yerel proof dosyasından. Sunucuya ulaşılamazsa sayfa yerel dosyaya yönlendirir; böylece
 * arşivin sunucusu kapalıyken de çalışır (S7).
 *
 * Not dosyasının hash'i ve Merkle yolu tarayıcıda doğrulanır (verify.js); dosya cihazdan çıkmaz.
 * Yol, yapraktan köke bir ağaç olarak çizilir. Dosya doğrulanırsa kökün zincirde olup olmadığı public bir
 * signet API'sinden denetlenir (chain.js); bu adım arşivin sunucusuna hiç gitmez.
 */

import { getProof } from "./api.js";
import { errorText, formatDateTime, shortHash } from "./helpers.js";
import { chainText, checkOnChain } from "./chain.js";
import { SIGNET_EXPLORER_TX_URL } from "./config.js";
import { setupTerms } from "./terms.js";
import { leafOf, merkleLevels, verifyProof } from "./verify.js";

const $ = (id) => document.getElementById(id);
const HEX64 = /^[0-9a-f]{64}$/;
const params = new URLSearchParams(location.search);
const linkHash = HEX64.test(params.get("hash") ?? "") ? params.get("hash") : null;

function showError(text) {
  $("error").textContent = text;
  $("error").hidden = false;
}

function selectSource(source) {
  $(source === "server" ? "source-server" : "source-local").checked = true;
  $("proof-file").disabled = source !== "local";
  $("proof-file-button").setAttribute("aria-disabled", String(source !== "local"));
}

/** Seçilen dosyanın adını düğmenin yanında gösterir (tarayıcının kendi metni dile göre değişir). */
function showFileName(inputId, labelId) {
  $(inputId).addEventListener("change", () => {
    $(labelId).textContent = $(inputId).files[0]?.name ?? "Dosya seçilmedi";
  });
}

async function readLocalProof(file) {
  try {
    return JSON.parse(await file.text());
  } catch {
    return null;
  }
}

async function loadProof() {
  if ($("source-server").checked) {
    try {
      return await getProof(linkHash);
    } catch (err) {
      if (err.code === "network") {
        selectSource("local");
        showError("Sunucuya ulaşılamadı. Kanıt dosyan varsa bilgisayarından seç.");
      } else {
        showError(errorText(err.code));
      }
      return null;
    }
  }
  const file = $("proof-file").files[0];
  if (!file) {
    showError("Kanıt dosyasını seç.");
    return null;
  }
  return readLocalProof(file);
}

/** Doğrulama sonucunun kutu rengi ve kullanıcıya gösterilen metni. */
function verdictOf(check) {
  if (check.ok) {
    return [
      "success",
      "Kanıtlandı: bu dosya kayıtlı dosyanın aynısı ve Merkle yolu kanıttaki köke varıyor.",
    ];
  }
  if (check.reason === "hash_mismatch") {
    return [
      "error",
      "Bu dosya kayıtlı dosya değil. Dosyanın dijital parmak izi (hash) kanıttakiyle eşleşmiyor; " +
        "dosya değiştirilmiş ya da başka bir dosya seçilmiş.",
    ];
  }
  if (check.reason === "root_mismatch") {
    return ["error", "Kanıt dosyası bozuk: Merkle yolu kanıttaki köke varmıyor."];
  }
  return ["error", "Bu kanıt dosyası NoteProof'un kurallarıyla üretilmemiş (hash algoritması ya da önekler farklı)."];
}

/** İşlem kimliği; gezgin adresi varsa (K-008) işlemi signet gezgininde açan bağlantı. */
function renderTxid(proof) {
  const short = shortHash(proof.txid ?? "");
  if (SIGNET_EXPLORER_TX_URL && proof.network === "signet" && proof.txid) {
    const link = document.createElement("a");
    link.href = `${SIGNET_EXPLORER_TX_URL}${proof.txid}`;
    link.target = "_blank";
    link.rel = "noopener";
    link.textContent = short;
    $("r-txid").replaceChildren(link);
  } else {
    $("r-txid").textContent = short;
  }
}

function node(hash, label, own) {
  const box = document.createElement("span");
  box.className = own ? "node own" : "node";
  const value = document.createElement("span");
  value.className = "mono";
  value.textContent = shortHash(hash);
  value.title = hash;
  const caption = document.createElement("small");
  caption.textContent = label;
  box.append(value, caption);
  return box;
}

/**
 * Ağacın bir satırı. up: bu satırdaki düğümlerin birleşip verdiği üst düğümün, bir üst satırdaki yeri
 * ("left", "right" ya da "center"); ok o yöne çizilir. İlk satırın (kök) üstü yoktur.
 */
function row(up, ...nodes) {
  const li = document.createElement("li");
  li.className = nodes.length === 2 ? "pair" : "single";
  if (up) li.dataset.up = up;
  li.append(...nodes);
  return li;
}

/**
 * Merkle yolunun ağaç çizimi, kökten yaprağa: her satırda notun dalındaki düğüm (vurgulu) ve kardeşi,
 * gerçek yerlerinde (sol/sağ). En altta dosyanın hash'i. Ekran okuyucu için sıralı bir liste.
 */
async function renderTree(proof) {
  const levels = await merkleLevels(proof.noteHash, proof.merklePath);
  const rows = [];
  const root = levels.length ? levels[levels.length - 1].parent : await leafOf(proof.noteHash);
  rows.push(row(null, node(root, "kök", true)));
  let parentAt = "center"; // bir üst satırda notun dalındaki düğümün yeri
  for (let i = levels.length - 1; i >= 0; i--) {
    const { own, sibling, side } = levels[i];
    const ownNode = node(own, i === 0 ? "yaprak" : "senin dalın", true);
    const siblingNode = node(sibling, "kardeş", false);
    rows.push(side === "left" ? row(parentAt, siblingNode, ownNode) : row(parentAt, ownNode, siblingNode));
    parentAt = side === "left" ? "right" : "left";
  }
  rows.push(row(parentAt, node(proof.noteHash, "dosyanın parmak izi", true)));
  $("tree").replaceChildren(...rows);
}

/** Zincir kontrolü sonucu gelince kutuyu doldurur; dosya doğrulanmadıysa çağrılmaz. */
async function renderChain(proof) {
  const box = $("chain");
  box.className = "notice info";
  box.textContent = "Zincir kontrol ediliyor...";
  const result = await checkOnChain(proof);
  const [kind, text] = chainText(result);
  box.className = `notice ${kind}`;
  box.textContent = text;
}

/**
 * Sunucudan alınan kanıtı dosya olarak indirme bağlantısı (issue #90). İndirilen dosya, "Bilgisayarımdan seç"
 * ile yeniden okunabilen aynı JSON'dur; böylece sunucu kapalıyken de kontrol yapılabilir (S7).
 */
let downloadUrl = null;
function renderDownload(proof, fromServer) {
  if (downloadUrl) URL.revokeObjectURL(downloadUrl);
  downloadUrl = null;
  $("download").hidden = !fromServer;
  if (!fromServer) return;
  downloadUrl = URL.createObjectURL(new Blob([JSON.stringify(proof, null, 2)], { type: "application/json" }));
  $("download-proof").href = downloadUrl;
  $("download-proof").download = `noteproof-kanit-${String(proof.noteHash).slice(0, 8)}.json`;
}

function renderProof(proof, check) {
  const [kind, text] = verdictOf(check);
  $("verdict").className = `notice ${kind}`;
  $("verdict").textContent = text;
  // Sınır cümlesi "Kanıtlandı"nın hemen altında gösterilir; o zaman sayfanın altındaki tekrar gizlenir.
  $("verdict-limit").hidden = !check.ok;
  $("honesty").hidden = check.ok;
  $("r-hash").textContent = shortHash(proof.noteHash);
  $("r-network").textContent = proof.network ?? "—";
  $("r-block").textContent = Number.isInteger(proof.blockHeight) ? `#${proof.blockHeight.toLocaleString("tr")}` : "—";
  $("r-time").textContent = formatDateTime(proof.blockTime);
  renderTxid(proof);
  $("r-root").textContent = shortHash(proof.merkleRoot);
  $("tree-section").hidden = !check.ok;
  $("chain").hidden = !check.ok;
  $("result").hidden = false;
}

async function onSubmit(event) {
  event.preventDefault();
  $("error").hidden = true;
  $("result").hidden = true;
  $("honesty").hidden = false;
  const noteFile = $("note-file").files[0];
  if (!noteFile) {
    showError("Not dosyasını seç.");
    return;
  }
  const fromServer = $("source-server").checked;
  const proof = await loadProof();
  if (!proof) return;
  const check = await verifyProof(new Uint8Array(await noteFile.arrayBuffer()), proof);
  if (check.reason === "bad_proof") {
    showError("Kanıt dosyası okunamadı. NoteProof'tan indirilen .json dosyasını seç.");
    return;
  }
  renderProof(proof, check);
  renderDownload(proof, fromServer && check.ok);
  if (check.ok) {
    await renderTree(proof);
    await renderChain(proof);
  }
}

function init() {
  if (linkHash) {
    $("server-hash").textContent = `(${shortHash(linkHash)})`;
    selectSource("server");
  } else {
    $("source-server").disabled = true;
    selectSource("local");
  }
  for (const radio of document.querySelectorAll('input[name="source"]')) {
    radio.addEventListener("change", () => selectSource(radio.value));
  }
  showFileName("note-file", "note-file-name");
  showFileName("proof-file", "proof-file-name");
  setupTerms();
  $("proof-form").addEventListener("submit", onSubmit);
}

init();
