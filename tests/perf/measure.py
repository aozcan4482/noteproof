# NOTEPROOF-FILE
# module:   tests/perf
# owner:    emine           second: aleyna
# story:    S1, S5, S6
# contract: 02#5.4 CopyChecker, 02#7 /api
# depends:  register.app.app, copywarn.CopyChecker, evalset.data.load_notes
# status:   stable
"""Performans ölçümü (EMN-5): arşivde 500 not varken kopya denetimi, önizleme, kayıt ve arama süreleri.

Geçici bir veri klasöründe gerçek kayıt servisi çalışır (FastAPI TestClient, Oxigraph, SHACL, kopya havuzu).
Dil modeli FakeLLM'dir: Groq'un yanıt süresi bu ölçüme girmez, ayrıca raporlanır. 500 not, değerlendirme
setindeki notların cümleleri karıştırılarak üretilir (seed sabit); her not 50 hesaptan birine aittir.

Çalıştırma (repo kökünden; birkaç dakika sürer, CI'da çalışmaz):
    python -m tests.perf.measure            # 500 not
    python -m tests.perf.measure --notes 100
"""

from __future__ import annotations

import argparse
import gc
import io
import json
import os
import random
import re
import statistics
import tempfile
import time

N_NOTES = 500
N_ACCOUNTS = 50
REPEATS = 20
LIMIT_SECONDS = 3.0  # proposal: önizleme ve arama 3 saniyenin altında

_SENT = re.compile(r"(?<=[.!?])\s+")


def synthetic_archive(n: int, seed: int = 401) -> list[str]:
    """Değerlendirme seti notlarının cümlelerinden n farklı not üretir (6–12 cümle)."""
    from evalset.data import load_notes

    sentences = [s for note in load_notes() for s in _SENT.split(note.text.strip()) if len(s) > 20]
    r = random.Random(seed)
    return [" ".join(r.sample(sentences, r.randint(6, 12))) + f" ({i})" for i in range(n)]


def timed(fn, repeats: int = REPEATS) -> dict:
    samples = []
    for _ in range(repeats):
        start = time.perf_counter()
        fn()
        samples.append(time.perf_counter() - start)
    samples.sort()
    return {"median": statistics.median(samples), "p95": samples[int(0.95 * (len(samples) - 1))], "max": samples[-1]}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="EMN-5 performans ölçümü")
    ap.add_argument("--notes", type=int, default=N_NOTES)
    ap.add_argument("--json", help="sonucu bu dosyaya da yaz")
    a = ap.parse_args(argv)

    previous = os.environ.get("NOTEPROOF_DATA_DIR")
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["NOTEPROOF_DATA_DIR"] = tmp
        from fastapi.testclient import TestClient

        from copywarn import CopyChecker, RegisteredNote
        from register import state
        from register.app import app
        from tests.register.test_preview import FakeLLM

        state.reset()
        answer = json.dumps({"course": "Course_SEN0401", "topics": ["Topic_TransactionFees"], "summary": "Özet."})
        app.dependency_overrides[state.llm_client] = lambda: FakeLLM(answer)
        client = TestClient(app)
        topics = ["Topic_TransactionFees", "Topic_FeeRate", "Topic_Blockchain", "Topic_BitcoinNetwork",
                  "Topic_MiningAndConsensus", "Topic_KeysAndAddresses"]
        tokens = [client.post("/api/accounts", json={"pseudonym": f"perf_{i:02d}"}).json()["token"]
                  for i in range(N_ACCOUNTS)]

        texts = synthetic_archive(a.notes + 1)
        archive, probe = texts[:-1], texts[-1]
        register_times = []
        for i, text in enumerate(archive):
            token = tokens[i % N_ACCOUNTS]
            start = time.perf_counter()
            files = {"file": (f"not-{i}.txt", io.BytesIO(text.encode()), "text/plain")}
            preview = client.post("/api/notes/preview", files=files, headers={"X-NoteProof-Token": token}).json()
            body = {"previewToken": preview["previewToken"], "title": f"Not {i}", "course": "Course_SEN0401",
                    "topics": [topics[i % len(topics)]], "summary": "Özet.", "confirmed": True}
            r = client.post("/api/notes", json=body, headers={"X-NoteProof-Token": token})
            assert r.status_code == 201, r.text
            register_times.append(time.perf_counter() - start)
        pool = len(state.copy_checker())

        # 1) Yalnızca kopya denetimi: arşivdeki bütün notlarla karşılaştırma.
        checker = CopyChecker()
        for i, text in enumerate(archive):
            checker.add(RegisteredNote(str(i), text, f"perf_{i % N_ACCOUNTS:02d}", "2026-12-01T00:00:00Z"))
        copy_check = timed(lambda: checker.check(probe, author="yeni"))

        # 2) Önizleme uç noktası (tür/boyut denetimi + hash + FakeLLM + kopya denetimi), hiçbir şey kaydetmez.
        probe_bytes = probe.encode()
        token = tokens[0]
        preview = timed(lambda: client.post(
            "/api/notes/preview", files={"file": ("yeni.txt", io.BytesIO(probe_bytes), "text/plain")},
            headers={"X-NoteProof-Token": token}))

        # 3) Arama.
        search = {
            "course": timed(lambda: client.get("/api/search", params={"course": "Course_SEN0401"})),
            "course+topic": timed(lambda: client.get(
                "/api/search", params={"course": "Course_SEN0401", "topic": "Topic_Transactions"})),
            "q": timed(lambda: client.get("/api/search", params={"q": "ücret"})),
        }
        results = len(client.get("/api/search", params={"course": "Course_SEN0401"}).json()["results"])

        app.dependency_overrides.clear()
        client.close()
        state.reset()
        gc.collect()
    if previous is None:
        os.environ.pop("NOTEPROOF_DATA_DIR", None)
    else:
        os.environ["NOTEPROOF_DATA_DIR"] = previous

    out = {
        "notes": a.notes, "pool": pool, "search_results_course": results,
        "register_median": statistics.median(register_times), "register_max": max(register_times),
        "copy_check": copy_check, "preview": preview, "search": search, "limit": LIMIT_SECONDS,
    }
    print(json.dumps(out, indent=1, ensure_ascii=False))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=1, ensure_ascii=False)
    slow = [k for k, v in [("preview", preview), *search.items()] if v["max"] > LIMIT_SECONDS]
    print("3 saniyeyi aşan: " + (", ".join(slow) if slow else "yok"))
    return 1 if slow else 0


if __name__ == "__main__":
    raise SystemExit(main())
