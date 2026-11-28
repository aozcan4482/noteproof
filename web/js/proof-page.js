/*
NOTEPROOF-FILE
module:   web
owner:    erdener         second: aysu
story:    S7
contract: 02#6 proof dosyası, 02#7 GET /api/notes/{hash}/proof
depends:  web/js/api.js, web/js/verify.js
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
 * Ağaç çizimi ve zincir kontrolü (chain.js) ERD-3'te eklenir.
 */

import { getProof } from "./api.js";
import { errorText, formatDateTime, shortHash } from "./helpers.js";
import { verifyProof } from "./verify.js";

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
      "Kanıtlandı: bu dosya kayıtlı dosyanın aynısı ve Merkle yolu kanıttaki köke varıyor. " +
        "Blok zamanının zincirde kontrolü bir sonraki sürümde eklenecek.",
    ];
  }
  if (check.reason === "hash_mismatch") {
    return [
      "error",
      "Bu dosya kayıtlı dosya değil. Dosyanın hash'i kanıttaki hash'le eşleşmiyor; " +
        "dosya değiştirilmiş ya da başka bir dosya seçilmiş.",
    ];
  }
  if (check.reason === "root_mismatch") {
    return ["error", "Kanıt dosyası bozuk: Merkle yolu kanıttaki köke varmıyor."];
  }
  return ["error", "Bu kanıt dosyası NoteProof'un kurallarıyla üretilmemiş (hash algoritması ya da önekler farklı)."];
}

function renderProof(proof, check) {
  const [kind, text] = verdictOf(check);
  $("verdict").className = `notice ${kind}`;
  $("verdict").textContent = text;
  $("r-hash").textContent = shortHash(proof.noteHash);
  $("r-network").textContent = proof.network ?? "—";
  $("r-block").textContent = Number.isInteger(proof.blockHeight) ? `#${proof.blockHeight.toLocaleString("tr")}` : "—";
  $("r-time").textContent = formatDateTime(proof.blockTime);
  $("r-txid").textContent = shortHash(proof.txid ?? "");
  $("r-path").replaceChildren(
    ...proof.merklePath.map((step) => {
      const li = document.createElement("li");
      li.textContent = `${step.side === "left" ? "sol" : "sağ"} kardeş: ${shortHash(step.sibling)}`;
      return li;
    }),
  );
  $("r-root").textContent = shortHash(proof.merkleRoot);
  $("result").hidden = false;
}

async function onSubmit(event) {
  event.preventDefault();
  $("error").hidden = true;
  $("result").hidden = true;
  const noteFile = $("note-file").files[0];
  if (!noteFile) {
    showError("Not dosyasını seç.");
    return;
  }
  const proof = await loadProof();
  if (!proof) return;
  const check = await verifyProof(new Uint8Array(await noteFile.arrayBuffer()), proof);
  if (check.reason === "bad_proof") {
    showError("Kanıt dosyası okunamadı. NoteProof'tan indirilen .json dosyasını seç.");
    return;
  }
  renderProof(proof, check);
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
  $("proof-form").addEventListener("submit", onSubmit);
}

init();
