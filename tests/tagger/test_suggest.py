# NOTEPROOF-FILE
# module:   tagger
# owner:    aleyna          second: eylem
# story:    S3
# contract: 02#5.3
# depends:  tagger.suggest.suggest, ontology.vocab.Vocabulary
# status:   wip
"""tagger/suggest.py testleri: story S3'ün kabul kriteri ve tagger'ın üç sınırı.

Testler dil modeli yerine FakeLLM, sözlük olarak Eylem'in gerçek sözlüğünü (ontology/courses.ttl) kullanır.
"""

from __future__ import annotations

import json
import os

import pytest
import rdflib

from ontology.vocab import Vocabulary
from tagger.suggest import CACHE_SIZE, CUT_MARK, MAX_NOTE_CHARS, TagSuggestion, shorten, suggest

from .fake_llm import FakeLLM

FEE_NOTE = (
    "İŞLEM ÜCRETLERİ\n"
    "1. Bloğa hangi işlemin gireceğini o bloğu üreten madenci seçer.\n"
    "2. Ücret, girdilerin toplamı ile çıktıların toplamı arasındaki farktır.\n"
    "3. Madenci ücreti işlemin boyutuna böler; en yüksek ücret oranını (sat/vB) seçer.\n"
)


def answer(course=None, topics=(), summary="") -> str:
    return json.dumps({"course": course, "topics": list(topics), "summary": summary}, ensure_ascii=False)


@pytest.fixture
def vocab() -> Vocabulary:
    return Vocabulary.load()


def test_s3_acceptance_transaction_fee_note_suggests_sen0401_and_transaction_fees(vocab):
    # Given: transaction fee hakkında bir not  When: yüklendiğinde
    # Then: AI, SEN0401 dersini ve sözlükten "Transaction fees" konusunu önerir
    llm = FakeLLM(
        answer(
            "Course_SEN0401",
            ["Topic_TransactionFees"],
            "İşlem ücreti girdiler ile çıktılar arasındaki farktır. "
            "Madenciler ücret oranı yüksek işlemleri seçer.",
        )
    )
    s = suggest(FEE_NOTE, vocab, llm)
    assert s.course == "Course_SEN0401"
    assert s.topics == ["Topic_TransactionFees"]
    assert s.summary.startswith("İşlem ücreti")


def test_s3_prompts_are_built_from_the_vocabulary_in_two_steps(vocab):
    # İstem sözlükten üretilir (elle yazılmış liste yok). 1. adım dersleri, 2. adım yalnızca seçilen dersin
    # konularını taşır (ALY-6, istem v2).
    llm = FakeLLM(answer("Course_SEN0401", ["Topic_TransactionFees"], "Özet."))
    suggest(FEE_NOTE, vocab, llm)
    (course_prompt, course_system), (topic_prompt, topic_system) = llm.calls
    for course in vocab.courses():
        assert course.id in course_prompt and course.label_tr in course_prompt and course.label_en in course_prompt
    for topic in vocab.topics("Course_SEN0401"):
        assert topic.id in topic_prompt and topic.label_tr in topic_prompt and topic.label_en in topic_prompt
    other = {t.id for t in vocab.topics("Course_SEN0414")} - {t.id for t in vocab.topics("Course_SEN0401")}
    assert other and not any(t in topic_prompt for t in other)  # başka dersin konusu 2. adıma girmez
    assert FEE_NOTE.strip() in course_prompt and FEE_NOTE.strip() in topic_prompt
    assert "JSON" in course_system and "JSON" in topic_system


def test_no_course_means_the_topic_step_is_not_asked(vocab):
    llm = FakeLLM(answer(None, [], "Özet."))
    s = suggest(FEE_NOTE, vocab, llm)
    assert (s.course, s.topics, s.summary) == (None, [], "Özet.")
    assert len(llm.calls) == 1


def test_an_empty_answer_is_asked_once_more(vocab):
    # gpt-oss arada bir boş içerik döndürüyor; her adım bir kez yeniden sorulur.
    good = answer("Course_SEN0401", ["Topic_TransactionFees"], "Özet.")
    llm = FakeLLM("", good, "", good)
    s = suggest(FEE_NOTE, vocab, llm)
    assert (s.course, s.topics) == ("Course_SEN0401", ["Topic_TransactionFees"])
    assert len(llm.calls) == 4


def test_a_broken_topic_answer_keeps_the_course_and_the_summary(vocab):
    llm = FakeLLM(answer("Course_SEN0401", [], "Özet."), "bozuk", "yine bozuk")
    s = suggest(FEE_NOTE, vocab, llm)
    assert s == TagSuggestion("Course_SEN0401", [], "Özet.")
    assert len(llm.calls) == 3  # ders + konu + konu için bir yeniden deneme; daha fazlası yok


def test_s3_ids_not_in_vocabulary_never_reach_the_output(vocab):
    # Model sözlükte olmayan bir konu uydurursa çıktıya giremez (02#5.3). Tekrarlar da bir kez kalır.
    llm = FakeLLM(answer("Course_SEN0401", ["Topic_Uydurma", "Topic_FeeRate", "Topic_FeeRate", 42, None]))
    s = suggest(FEE_NOTE, vocab, llm)
    assert s.topics == ["Topic_FeeRate"]
    assert all(vocab.is_topic(t) for t in s.topics)


def test_at_most_two_topics_are_kept_in_the_model_order(vocab):
    # ALY-6: istem v0 not başına 3-5 konu öneriyordu; en çok MAX_TOPICS konu kalır, ilk önerilenler.
    many = ["Topic_FeeRate", "Topic_TransactionFees", "Topic_Transactions", "Topic_Blockchain"]
    s = suggest(FEE_NOTE, vocab, FakeLLM(answer("Course_SEN0401", many, "Özet.")))
    assert s.topics == ["Topic_FeeRate", "Topic_TransactionFees"]


def test_s3_prompt_asks_for_the_main_topic_only(vocab):
    llm = FakeLLM(answer("Course_SEN0401"))
    suggest(FEE_NOTE, vocab, llm)
    _, system = llm.calls[1]  # 2. adım: konu istemi
    assert "ANA konu" in system and "En fazla iki konu" in system


def test_s3_unknown_course_gives_no_course_and_no_topics(vocab):
    # Model sözlükte olmayan bir ders döndürürse ders None, konu boş: yazar listeden kendisi seçer.
    for bad_course in ["Course_UYDURMA", "Topic_TransactionFees", None, 7]:
        s = suggest(FEE_NOTE, vocab, FakeLLM(answer(bad_course, ["Topic_TransactionFees"], "Özet.")))
        assert s.course is None
        assert s.topics == []


@pytest.mark.parametrize(
    "broken",
    [
        "Bu notun dersi SEN0401.",  # JSON yok
        '{"course": "Course_SEN0401", "topics": [',  # yarım JSON
        '["Course_SEN0401"]',  # nesne değil liste
        '{"course": "Course_SEN0401", "topics": "Topic_TransactionFees"}',  # topics liste değil
        "",
    ],
)
def test_s3_broken_model_answer_gives_empty_suggestion_not_an_error(vocab, broken):
    s = suggest(FEE_NOTE, vocab, FakeLLM(broken))
    assert isinstance(s, TagSuggestion)
    assert s.topics == []
    assert s.course in (None, "Course_SEN0401")


def test_s3_json_wrapped_in_a_code_block_is_still_read(vocab):
    wrapped = "İşte yanıt:\n```json\n" + answer("Course_SEN0401", ["Topic_TransactionFees"], "Özet.") + "\n```"
    s = suggest(FEE_NOTE, vocab, FakeLLM(wrapped))
    assert (s.course, s.topics) == ("Course_SEN0401", ["Topic_TransactionFees"])


def test_s3_suggest_saves_nothing(vocab, tmp_path, monkeypatch):
    # "Yazar onaylayana kadar hiçbir şey kaydedilmez": suggest çalışırken hiçbir dosya oluşmamalı.
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("NOTEPROOF_DATA_DIR", str(tmp_path / "data"))
    s = suggest(FEE_NOTE, vocab, FakeLLM(answer("Course_SEN0401", ["Topic_TransactionFees"], "Özet.")))
    assert s.course == "Course_SEN0401"
    assert os.listdir(tmp_path) == []
    with pytest.raises(AttributeError):
        s.course = "Course_BASKA"  # öneri değiştirilemez; onaylanan hâli kayıt servisi ayrı kurar


def test_empty_note_text_is_an_explicit_error(vocab):
    with pytest.raises(ValueError):
        suggest("   \n", vocab, FakeLLM(answer()))


def test_empty_vocabulary_is_an_explicit_error():
    # Vocabulary.load() boş sözlüğe izin vermez; suggest'in kendi denetimi için kurucu doğrudan çağrılır.
    with pytest.raises(ValueError):
        suggest(FEE_NOTE, Vocabulary(rdflib.Graph(), {}), FakeLLM(answer()))


# --- ALY-7: önbellek ve uzun notun kısaltılması ---------------------------------------------------------


FEE_ANSWERS = (
    answer(course="Course_SEN0401", summary="Ücretleri anlatır."),
    answer(topics=["Topic_TransactionFees"]),
)


def test_the_same_text_is_not_asked_twice(vocab):
    llm = FakeLLM(*FEE_ANSWERS)
    first = suggest(FEE_NOTE, vocab, llm)
    second = suggest(FEE_NOTE, vocab, llm)
    assert second == first
    assert len(llm.calls) == 2  # iki adım, yalnızca ilk çağrıda


def test_a_cached_suggestion_cannot_be_changed_by_the_caller(vocab):
    llm = FakeLLM(*FEE_ANSWERS)
    suggest(FEE_NOTE, vocab, llm).topics.append("Topic_Uydurma")
    assert suggest(FEE_NOTE, vocab, llm).topics == ["Topic_TransactionFees"]


def test_a_different_text_is_asked_again(vocab):
    llm = FakeLLM(*FEE_ANSWERS, *FEE_ANSWERS)
    suggest(FEE_NOTE, vocab, llm)
    suggest(FEE_NOTE + "4. Ücret piyasası blok dolunca oluşur.\n", vocab, llm)
    assert len(llm.calls) == 4


def test_each_client_has_its_own_cache(vocab):
    suggest(FEE_NOTE, vocab, FakeLLM(*FEE_ANSWERS))
    other = FakeLLM(*FEE_ANSWERS)
    suggest(FEE_NOTE, vocab, other)
    assert len(other.calls) == 2


def test_a_suggestion_without_topics_is_not_cached(vocab):
    llm = FakeLLM(answer(course="Course_SEN0401", summary="Özet."), answer(topics=[]))
    suggest(FEE_NOTE, vocab, llm)
    before = len(llm.calls)
    suggest(FEE_NOTE, vocab, llm)
    assert len(llm.calls) > before


def test_the_cache_keeps_a_limited_number_of_suggestions(vocab):
    llm = FakeLLM(*(FEE_ANSWERS * (CACHE_SIZE + 2)))
    for i in range(CACHE_SIZE + 1):
        suggest(f"{FEE_NOTE}{i}", vocab, llm)
    before = len(llm.calls)
    suggest(f"{FEE_NOTE}{CACHE_SIZE}", vocab, llm)  # en yeni: önbellekte
    assert len(llm.calls) == before
    suggest(f"{FEE_NOTE}0", vocab, llm)  # en eski: atıldı, yeniden sorulur
    assert len(llm.calls) == before + 2


def test_a_short_note_is_sent_whole():
    assert shorten("  kısa not \n") == "kısa not"


def test_a_long_note_is_cut_to_its_beginning_and_end(vocab):
    long_note = "BAŞ " + "orta " * 3000 + "SON"
    cut = shorten(long_note)
    assert len(cut) <= MAX_NOTE_CHARS + len(CUT_MARK)
    assert cut.startswith("BAŞ ") and cut.endswith("SON") and CUT_MARK in cut

    llm = FakeLLM(*FEE_ANSWERS)
    suggest(long_note, vocab, llm)
    for prompt, _ in llm.calls:
        assert cut in prompt and len(prompt) < len(long_note)
