from rag_audit.chunking import Chunk
from rag_audit.grounding import GroundingConfig, check_answers, evaluate_checker
from rag_audit.models import StubNLI


def ctx(*texts):
    return [Chunk(f"d::{i}", "d", 0, len(t), t, "T", "T", 0) for i, t in enumerate(texts)]


CONTEXT = ctx(
    "Recovery codes: Fernhill gives you **10** recovery codes. Each code works only once.",
    "Sessions last 30 days on the web app.",
)
CFG = GroundingConfig(nli_model="stub", entail_threshold=0.5, overlap_threshold=0.8)


class FixedNLI:
    """Returns a fixed probability, to test that the NLI signal is used."""

    name = "fixed"

    def __init__(self, p):
        self.p = p
        self.calls = 0

    def entailment(self, pairs):
        self.calls += len(pairs)
        return [self.p] * len(pairs)


def test_supported_sentence_passes():
    [check] = check_answers([("Fernhill gives you 10 recovery codes.", CONTEXT)], StubNLI(), CFG)
    s = check.sentences[0]
    assert s.supported and s.numbers_ok and s.overlap >= 0.8


def test_number_swap_is_flagged_even_with_full_overlap():
    [check] = check_answers([("You get 12 recovery codes.", CONTEXT)], StubNLI(), CFG)
    s = check.sentences[0]
    assert not s.numbers_ok
    assert not s.supported
    assert s.verdict["overlap_only"] is False


def test_fabricated_sentence_is_flagged():
    text = "You get 10 recovery codes. Codes can be printed from the mobile app settings."
    [check] = check_answers([(text, CONTEXT)], StubNLI(), CFG)
    assert [s.supported for s in check.sentences] == [True, False]
    assert len(check.unsupported) == 1


def test_abstention_detected_and_not_checked():
    [check] = check_answers([("I could not find this in the docs.", CONTEXT)], StubNLI(), CFG)
    assert check.abstained
    assert check.sentences[0].abstain
    assert check.unsupported == []


def test_nli_signal_can_rescue_paraphrase():
    text = "A web session stays valid for a month."  # low overlap, no numbers
    nli = FixedNLI(0.9)
    [check] = check_answers([(text, CONTEXT)], nli, CFG)
    s = check.sentences[0]
    assert s.overlap < 0.8 and s.supported
    assert s.verdict["nli_only"] and not s.verdict["overlap_only"]
    # premises are 2-sentence windows: two from the first chunk, one from the second
    assert nli.calls == 3
    [check] = check_answers([(text, CONTEXT)], FixedNLI(0.1), CFG)
    assert not check.sentences[0].supported


def test_evaluate_checker_counts():
    answers = [
        ("You get 10 recovery codes. You get 12 recovery codes.", CONTEXT),
        ("Sessions last 30 days on the web app.", CONTEXT),
        ("I could not find this in the docs.", CONTEXT),
    ]
    labels = [
        [("supported", "reference"), ("unsupported", "number_swap")],
        [("unsupported", "fabricated")],  # deliberately mislabeled: a false negative
        [("abstain", "abstain")],
    ]
    checks = check_answers(answers, StubNLI(), CFG)
    ev = evaluate_checker(labels, checks)
    m = ev["rules"]["combined"]
    assert (m["tp"], m["fp"], m["fn"]) == (1, 0, 1)
    assert m["precision"] == 1.0 and m["recall"] == 0.5
    assert ev["recall_by_kind"]["number_swap"]["combined"] == 1.0
    assert ev["recall_by_kind"]["fabricated"]["combined"] == 0.0


def test_chunk_premise_mode_uses_whole_chunks():
    nli = FixedNLI(0.9)
    cfg = GroundingConfig(nli_model="stub", nli_premise="chunk")
    check_answers([("A web session stays valid for a month.", CONTEXT)], nli, cfg)
    assert nli.calls == 2


def test_short_sentences_are_not_checked_except_numbers():
    nli = FixedNLI(0.0)
    [check] = check_answers([("Yes. Not 45 times.", CONTEXT)], nli, CFG)
    yes, num = check.sentences
    assert yes.short and yes.supported
    assert num.short and not num.supported  # 45 is not in the context
    assert nli.calls == 0


def test_given_sentences_are_used_as_is():
    text = "You get 10 recovery codes, e.g. for a lost phone. Sessions last 30 days."
    given = ["You get 10 recovery codes, e.g. for a lost phone.", "Sessions last 30 days."]
    [check] = check_answers([(text, CONTEXT, given)], StubNLI(), CFG)
    assert [s.text for s in check.sentences] == given
