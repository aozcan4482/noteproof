# NOTEPROOF-FILE
# module:   tests/e2e
# owner:    emine           second: aleyna
# story:    S1, S2, S3, S4, S5, S6, S7
# contract: 02#5.5 anchor.store.Store, 02#6 proof dosyası, 02#7 /api
# depends:  register.app.app, register.sync_proofs.sync_proofs, anchor.daily.run_daily, anchor.proof
# status:   stable
"""Uçtan uca testler (EMN-4): yükle → önizle → onayla → günlük timestamp → proof eşitleme → arama →
proof'u doğrula.

Gerçek bileşenler birlikte çalışır: kayıt servisi (FastAPI, Oxigraph, SHACL), kopya uyarısı, kuyruk ve
günlük iş, proof eşitleme, arama. Yalnızca dış servisler sahtedir: dil modeli yerine FakeLLM, Bitcoin node'u
yerine FakeRPC (signet gibi davranır). Her testin adında story numarası vardır (test-plan.md).
"""

from __future__ import annotations

import gc
import hashlib
import json

from anchor import daily, proof
from anchor.store import Store
from register import state, sync_proofs

from .conftest import SUGGESTION, Student

FEES = (
    "İşlem ücretleri (transaction fees) madencilere ödenir. Ücret oranı sat/vB ile ölçülür ve yüksek ücretli "
    "işlemler bloğa önce girer. Mempool doluyken düşük ücretli işlemler bekler. Ücret, girdilerin toplamından "
    "çıktıların toplamı çıkarılarak bulunur ve işlemde ayrı bir alan olarak yazılmaz."
).encode("utf-8")
MERKLE = (
    "Merkle ağacında her yaprak bir işlemin hash'idir; iki düğüm birleştirilip yeniden hash'lenir. En üstte "
    "kalan değer Merkle köküdür ve blok başlığına yazılır. Bir işlemin blokta olduğunu göstermek için yalnızca "
    "Merkle yolu yeterlidir."
).encode("utf-8")
KEYS = (
    "Özel anahtar rastgele seçilmiş 256 bitlik bir sayıdır. Açık anahtar secp256k1 eğrisinde üreteç noktasıyla "
    "çarpılarak bulunur ve bu işlem tek yönlüdür. Adres açık anahtarın hash'inden türetilir."
).encode("utf-8")
# FEES'in neredeyse aynısı: başka bir öğrencinin bir kelime ekleyip yüklediği kopya.
FEES_COPY = FEES.replace("madencilere".encode(), "madencilere hemen".encode())


def run_daily_job(data_dir, rpc) -> list:
    """Gece 23:00'teki günlük iş (anchor.daily) ve ardından sunucunun proof eşitlemesi (ARD-6)."""
    store = Store(str(data_dir / "noteproof.sqlite"))
    try:
        batches = daily.run_daily(store, rpc, data_dir / "proofs", day="2026-12-03",
                                  sleep=lambda _: None, before_poll=rpc.mine)
    finally:
        store.close()
    result = sync_proofs.sync_proofs(state.graph_store())
    assert not result.failed, result.failed
    return batches


def card(client, note_hash: str) -> dict:
    response = client.get(f"/api/notes/{note_hash}")
    assert response.status_code == 200, response.text
    return response.json()


def search(client, **params) -> list[str]:
    response = client.get("/api/search", params=params)
    assert response.status_code == 200, response.text
    return [r["noteHash"] for r in response.json()["results"]]


# --- Bütün akış ---------------------------------------------------------------------------------------

def test_s1_s2_s7_upload_timestamp_and_verify_the_proof(client, data_dir, rpc):
    student = Student(client, "mavi_kalem")

    # S1: kayıt hash, zaman ve "pending" proof verir.
    preview = student.preview(FEES).json()
    response = student.confirm(preview["previewToken"])
    assert response.status_code == 201, response.text
    registered = response.json()
    note_hash = registered["noteHash"]
    assert note_hash == hashlib.sha256(FEES).hexdigest() == preview["noteHash"]
    assert registered["proofStatus"] == "pending" and registered["registeredAt"].endswith("Z")
    assert card(client, note_hash)["proofStatus"] == "pending"
    pending = client.get(f"/api/notes/{note_hash}/proof")
    assert pending.status_code == 404 and pending.json()["error"]["code"] == "proof_pending"

    # S2: günlük iş kökü zincire yazar, proof dosyasını üretir; sunucu onu grafiğe bağlar.
    (batch,) = run_daily_job(data_dir, rpc)
    assert batch.status == "confirmed"
    assert card(client, note_hash)["proofStatus"] == "proven"

    # S7: proof dosyası notun kendisiyle internetsiz, sonra node'la doğrulanır.
    proof_file = client.get(f"/api/notes/{note_hash}/proof")
    assert proof_file.status_code == 200, proof_file.text
    p = proof_file.json()
    assert p["noteHash"] == note_hash and p["network"] == "signet"
    assert proof.verify_offline(p, FEES)[0]
    assert proof.verify_on_chain(p, rpc)[0]


def test_s2_notes_of_one_day_share_a_single_transaction(client, data_dir, rpc):
    hashes = [Student(client, name).upload(data)
              for name, data in (("kuzgun", FEES), ("mavi_kalem", MERKLE), ("gece_kusu", KEYS))]

    (batch,) = run_daily_job(data_dir, rpc)

    assert rpc.calls.count("sendrawtransaction") == 1
    proofs = [client.get(f"/api/notes/{h}/proof").json() for h in hashes]
    assert len({p["txid"] for p in proofs}) == 1
    assert len({p["merkleRoot"] for p in proofs}) == 1
    for p, data in zip(proofs, (FEES, MERKLE, KEYS)):
        assert proof.verify_offline(p, data)[0]
    # Kuyruk boşaldı: ertesi gece yeni not yoksa işlem gönderilmez.
    assert run_daily_job(data_dir, rpc) == []
    assert rpc.calls.count("sendrawtransaction") == 1


def test_s7_file_with_one_changed_character_is_not_the_registered_file(client, data_dir, rpc):
    note_hash = Student(client, "mavi_kalem").upload(FEES)
    run_daily_job(data_dir, rpc)
    p = client.get(f"/api/notes/{note_hash}/proof").json()

    changed = FEES.replace(b"sat/vB", b"sat/vb")  # tek karakter
    ok, message = proof.verify_offline(p, changed)

    assert not ok and "kayıtlı dosya değil" in message
    assert proof.verify_offline(p, FEES)[0]


# --- Önizleme ve onay -----------------------------------------------------------------------------------

def test_s3_suggestion_contains_only_vocabulary_ids(client, llm):
    preview = Student(client, "mavi_kalem").preview(FEES)

    assert preview.status_code == 200, preview.text
    suggestion = preview.json()["suggestion"]
    assert suggestion["course"] == SUGGESTION["course"]
    assert suggestion["topics"] == ["Topic_TransactionFees"]  # "Topic_Uydurma" süzüldü
    # ALY-6 istem v2 (#126): dil modeli iki adımda (ders, sonra konular) ve boş yanıtta bir kez daha çağrılır;
    # çağrı sayısı değil, çağrıldığı denetlenir.
    assert llm.calls >= 1


def test_s4_topic_not_in_vocabulary_is_rejected_and_never_anchored(client, data_dir, rpc):
    student = Student(client, "mavi_kalem")
    preview = student.preview(FEES).json()

    response = student.confirm(preview["previewToken"], topics=["Topic_Uydurma"])

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "shape_violation"
    assert response.json()["error"]["violations"]
    assert search(client, course="Course_SEN0401") == []
    assert run_daily_job(data_dir, rpc) == []
    assert "sendrawtransaction" not in rpc.calls


def test_s1_note_without_confirmation_is_not_registered_or_anchored(client, data_dir, rpc):
    student = Student(client, "mavi_kalem")
    preview = student.preview(FEES).json()

    response = student.confirm(preview["previewToken"], confirmed=False)

    assert response.status_code == 400 and response.json()["error"]["code"] == "not_confirmed"
    assert client.get(f"/api/notes/{preview['noteHash']}").status_code == 404
    assert run_daily_job(data_dir, rpc) == []
    assert "sendrawtransaction" not in rpc.calls


# --- Arama ---------------------------------------------------------------------------------------------

def test_s5_search_by_topic_finds_notes_of_narrower_topics(client):
    fee_rate = Student(client, "kuzgun").upload(FEES, topics=["Topic_FeeRate"])
    merkle = Student(client, "mavi_kalem").upload(MERKLE, title="Merkle ağacı", topics=["Topic_Blockchain"])

    assert search(client, course="Course_SEN0401", topic="Topic_FeeRate") == [fee_rate]
    assert search(client, course="Course_SEN0401", topic="Topic_TransactionFees") == [fee_rate]
    assert search(client, course="Course_SEN0401", topic="Topic_Transactions") == [fee_rate]
    assert search(client, course="Course_SEN0401", topic="Topic_Blockchain") == [merkle]
    assert sorted(search(client, course="Course_SEN0401")) == sorted([fee_rate, merkle])


# --- Kopya uyarısı -------------------------------------------------------------------------------------

def test_s6_own_earlier_note_is_not_a_copy(client):
    student = Student(client, "mavi_kalem")
    student.upload(FEES)

    preview = student.preview(FEES_COPY).json()

    assert preview["copyWarnings"] == []


def test_s6_possible_copy_is_linked_to_the_earlier_proof(client, data_dir, rpc):
    earlier = Student(client, "kuzgun").upload(FEES)
    run_daily_job(data_dir, rpc)

    copier = Student(client, "mavi_kalem")
    preview = copier.preview(FEES_COPY).json()
    (warning,) = preview["copyWarnings"]
    assert warning["earlierNoteHash"] == earlier and warning["earlierAuthor"] == "kuzgun"
    assert warning["score"] >= 0.6

    # Uyarıdaki bağlantı önceki notun proof'unu açar ve o proof önceki dosyayı doğrular.
    earlier_proof = client.get(warning["earlierProofUrl"])
    assert earlier_proof.status_code == 200, earlier_proof.text
    assert proof.verify_offline(earlier_proof.json(), FEES)[0]

    # Uyarı kaydı engellemez; kayıttan sonra kart önceki nota bağlıdır.
    later = copier.confirm(preview["previewToken"]).json()["noteHash"]
    assert card(client, later)["possibleCopyOf"] == earlier
    assert card(client, earlier)["possibleCopyOf"] is None


def test_s6_s7_restart_keeps_copy_pool_and_proofs(client, data_dir, rpc):
    earlier = Student(client, "kuzgun").upload(FEES)
    run_daily_job(data_dir, rpc)

    state.reset()  # sunucu yeniden başladı: bellekteki havuz ve önbellekler gitti, data/ duruyor
    gc.collect()

    assert card(client, earlier)["proofStatus"] == "proven"
    p = client.get(f"/api/notes/{earlier}/proof").json()
    assert proof.verify_offline(p, FEES)[0]
    (warning,) = Student(client, "mavi_kalem").preview(FEES_COPY).json()["copyWarnings"]
    assert warning["earlierNoteHash"] == earlier
