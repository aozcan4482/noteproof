/*
NOTEPROOF-FILE
module:   web
owner:    erdener         second: aysu
story:    S1, S5, S7
contract: -
depends:  -
status:   wip
*/
/**
 * Teknik terimlerin yanındaki "?" düğmeleri ve kısa açıklamaları (deneme oturumu, issue #86).
 *
 * Sayfada kullanım: <button type="button" class="term-help" data-term="hash" data-target="help-hash"></button>
 * (soru işaretini CSS çizer) ve açıklamanın yazılacağı gizli öge: <p id="help-hash" class="term-text" hidden></p>.
 * Metinler tek yerde durur; üç sayfa da buradan okur. Dış kütüphane yok: proof sayfası çevrimdışı açılır.
 */

export const TERM_TEXTS = {
  hash: {
    label: "Dijital parmak izi (hash)",
    text:
      "Dosyanın içeriğinden hesaplanan 64 karakterlik koddur. Dosyada tek bir harf değişse parmak izi de değişir; " +
      "parmak izinden dosyanın içeriğine geri dönülemez.",
  },
  merkle: {
    label: "Merkle yolu",
    text:
      "O günün bütün notlarının parmak izleri ikişer ikişer birleştirilir ve tek bir özet (kök) elde edilir. " +
      "Merkle yolu, senin notunun parmak izinden o köke giden adımlardır; notunun o günün kaydında olduğunu " +
      "gösterir. Bitcoin ağına yalnızca kök yazılır.",
  },
  signet: {
    label: "signet",
    text:
      "Bitcoin'in deneme ağıdır. Gerçek Bitcoin ağıyla aynı biçimde çalışır, ama içindeki paranın gerçek değeri " +
      "yoktur. NoteProof her günün kökünü bu ağa yazar.",
  },
};

/** Sayfadaki bütün "?" düğmelerini doldurur ve açıklamayı aç/kapa yapar. */
export function setupTerms(root = document) {
  for (const button of root.querySelectorAll("button.term-help[data-term]")) {
    const term = TERM_TEXTS[button.dataset.term];
    const target = root.getElementById(button.dataset.target);
    if (!term || !target) continue;
    button.setAttribute("aria-label", `${term.label} nedir?`);
    button.setAttribute("aria-expanded", "false");
    button.setAttribute("aria-controls", target.id);
    target.textContent = term.text;
    button.addEventListener("click", () => {
      target.hidden = !target.hidden;
      button.setAttribute("aria-expanded", String(!target.hidden));
    });
  }
}
