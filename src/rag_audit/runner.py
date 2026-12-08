"""Run one config end to end and write ``runs/<name>/run.json``."""

from __future__ import annotations

import json
import platform
import time
from pathlib import Path

from .budget import budget_curve, context_tokens, evidence_recall, knee, pack
from .chunking import Chunk, chunk_docs, chunk_stats, covered_by, hits, is_split
from .config import RunConfig
from .corpus import Question, load_docs, load_questions, question_files
from .grounding import check_answers, evaluate_checker
from .metrics import first_hit_ranks, ndcg_at_k, percentile, recall_at_k, reciprocal_rank
from .models import make_nli
from .providers import FakeProvider, OpenAICompatibleProvider
from .retrieval import run_retrievers
from .stats import paired_bootstrap
from .textutil import count_tokens

STAGE_SEVERITY = {"retrieval": 4, "chunking": 3, "ranking": 2, "generation": 1, "ok": 0}


def _display_path(p: Path) -> str:
    try:
        return str(p.resolve().relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(p)


def load_inputs(cfg: RunConfig):
    docs = load_docs(cfg.corpus)
    questions = load_questions(question_files(cfg.corpus), docs)
    chunks = chunk_docs(docs, cfg.chunking)
    return docs, questions, chunks


def chunking_audit(chunks: list[Chunk], questions: list[Question]) -> dict:
    by_doc: dict[str, list[Chunk]] = {}
    for c in chunks:
        by_doc.setdefault(c.doc_id, []).append(c)
    n_ev = n_split = q_split = 0
    examples = []
    for q in questions:
        any_split = False
        for ev in q.evidence:
            n_ev += 1
            if is_split(by_doc.get(ev.doc_id, []), ev):
                n_split += 1
                any_split = True
                if len(examples) < 8:
                    examples.append({"question": q.id, "passage": ev.passage_id, "quote": ev.quote})
        q_split += any_split
    n_q = sum(q.answerable for q in questions)
    return {
        **chunk_stats(chunks),
        "evidence_spans": n_ev,
        "split_spans": n_split,
        "answer_split_rate": n_split / n_ev if n_ev else 0.0,
        "questions_with_split": q_split,
        "question_split_rate": q_split / n_q if n_q else 0.0,
        "split_examples": examples,
    }


def per_question_metrics(cfg, q: Question, ranking: list[int], chunks: list[Chunk]) -> dict:
    ranked_hits = [
        {ei for ei, ev in enumerate(q.evidence) if hits(chunks[ci], ev, cfg.hit_fraction)}
        for ci in ranking
    ]
    ranks = first_hit_ranks(ranked_hits, len(q.evidence))
    m = {f"recall@{k}": recall_at_k(ranks, k) for k in cfg.ks}
    m["mrr"] = reciprocal_rank(ranks)
    m["ndcg@10"] = ndcg_at_k(ranks, 10)
    # what sat above the worst-ranked gold span (non-gold chunks only)
    worst = max((r if r is not None else len(ranking) + 1) for r in ranks) if ranks else 1
    above = [i for i, found in zip(ranking[: worst - 1], ranked_hits, strict=False) if not found][
        :3
    ]
    return {
        "metrics": m,
        "gold_ranks": ranks,
        "top": [chunks[i].id for i in ranking[:5]],
        "outranked_by": [chunks[i].id for i in above],
    }


def summarize(rows: list[dict], keys: list[str]) -> dict:
    n = len(rows)
    return {k: sum(r["metrics"][k] for r in rows) / n if n else 0.0 for k in keys}


def run(cfg: RunConfig, log=print) -> Path:
    t_start = time.perf_counter()
    timings: dict[str, float] = {}
    docs, questions, chunks = load_inputs(cfg)
    log(
        f"{cfg.name}: {len(docs)} docs, {len(questions)} questions, {len(chunks)} chunks "
        f"({cfg.chunking.label()})"
    )
    audit = chunking_audit(chunks, questions)
    log(f"  answer-split rate {audit['answer_split_rate']:.1%}")

    t0 = time.perf_counter()
    results = run_retrievers(
        cfg.retrievers,
        chunks,
        [q.question for q in questions],
        cfg.depth,
        cfg.chunking.prepend_title,
        log=log,
    )
    timings["retrieval_s"] = time.perf_counter() - t0

    metric_keys = [f"recall@{k}" for k in cfg.ks] + ["mrr", "ndcg@10"]
    answerable = [qi for qi, q in enumerate(questions) if q.answerable]
    retrieval: dict[str, dict] = {}
    for spec in cfg.retrievers:
        res = results[spec.name]
        rows = {}
        for qi in answerable:
            rows[questions[qi].id] = per_question_metrics(
                cfg, questions[qi], res.rankings[qi], chunks
            )
        by_type = {}
        for t in ("single", "multi"):
            sel = [rows[questions[qi].id] for qi in answerable if questions[qi].type == t]
            by_type[t] = {"n": len(sel), **summarize(sel, metric_keys)}
        curve = budget_curve(res.rankings, chunks, questions, cfg.budgets)
        k_idx = knee([r["budget"] for r in curve], [r["evidence_recall"] for r in curve])
        lat = res.latency_ms
        retrieval[spec.name] = {
            "describe": spec.describe(),
            "type": spec.type,
            "overall": summarize(list(rows.values()), metric_keys),
            "by_type": by_type,
            "latency_ms": {
                "p50": percentile(lat, 50),
                "p95": percentile(lat, 95),
                "mean": sum(lat) / len(lat),
            },
            "budget_curve": curve,
            "knee_budget": curve[k_idx]["budget"] if k_idx is not None else None,
            "questions": rows,
        }

    # differences against the baseline, paired over the same questions
    diffs = {}
    for spec in cfg.retrievers:
        if spec.name == cfg.baseline:
            continue
        diffs[spec.name] = {}
        for key in ("recall@5", "mrr"):
            if key == "recall@5" and 5 not in cfg.ks:
                continue
            a = [
                retrieval[cfg.baseline]["questions"][questions[qi].id]["metrics"][key]
                for qi in answerable
            ]
            b = [
                retrieval[spec.name]["questions"][questions[qi].id]["metrics"][key]
                for qi in answerable
            ]
            diffs[spec.name][key] = paired_bootstrap(
                a, b, cfg.bootstrap_resamples, cfg.bootstrap_seed
            ).to_dict()

    # estimated end-to-end latency and cost per retriever and budget
    q_tokens = sum(count_tokens(q.question) for q in questions) / len(questions)
    estimates = []
    for name, r in retrieval.items():
        for row in r["budget_curve"]:
            prompt = row["mean_context_tokens"] + q_tokens + cfg.llm.prompt_overhead_tokens
            llm_ms = cfg.llm.latency_ms(prompt)
            estimates.append(
                {
                    "run": cfg.name,
                    "retriever": name,
                    "budget": row["budget"],
                    "evidence_recall": row["evidence_recall"],
                    "prompt_tokens": prompt,
                    "retrieval_ms_p50": r["latency_ms"]["p50"],
                    "llm_ms_est": llm_ms,
                    "total_ms_est": r["latency_ms"]["p50"] + llm_ms,
                    "cost_per_1k_queries_est": 1000 * cfg.llm.cost(prompt),
                }
            )

    # answers and grounding
    t0 = time.perf_counter()
    answer_rows, checker_eval = answer_stage(cfg, docs, questions, chunks, results, log)
    timings["answer_and_grounding_s"] = time.perf_counter() - t0

    # failure stage per question
    stages = failure_stages(cfg, questions, chunks, results, retrieval, answer_rows)

    timings["total_s"] = time.perf_counter() - t_start
    out = {
        "name": cfg.name,
        "created": time.strftime("%Y-%m-%d %H:%M:%S"),
        "machine": {
            "platform": platform.platform(),
            "processor": platform.processor(),
            "python": platform.python_version(),
        },
        "config": {
            **cfg.raw,
            "primary": cfg.primary,
            "baseline": cfg.baseline,
            "answer": vars(cfg.answer),
        },
        "corpus_path": _display_path(cfg.corpus),
        "chunking": {"label": cfg.chunking.label(), **audit},
        "counts": {
            "docs": len(docs),
            "questions": len(questions),
            "answerable": len(answerable),
            "by_type": {
                t: sum(q.type == t for q in questions) for t in ("single", "multi", "unanswerable")
            },
        },
        "primary": cfg.primary,
        "baseline": cfg.baseline,
        "retrieval": retrieval,
        "diffs_vs_baseline": diffs,
        "estimates": estimates,
        "llm_estimate_params": vars(cfg.llm),
        "latency_budgets_ms": cfg.latency_budgets_ms,
        "answers": answer_rows,
        "grounding_eval": checker_eval,
        "stages": stages,
        "timings": timings,
    }
    out_dir = cfg.out_dir / cfg.name
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "run.json"
    path.write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    log(f"  wrote {path} in {timings['total_s']:.1f}s")
    return path


def answer_stage(cfg, docs, questions, chunks, results, log):
    a = cfg.answer
    if a.provider in ("none", "", None):
        return {}, None
    if a.provider == "fake":
        provider = FakeProvider(docs, seed=a.seed, inject_rate=a.inject_rate)
    elif a.provider == "openai_compatible":
        provider = OpenAICompatibleProvider(a.model, a.base_url, a.api_key_env)
    else:
        raise ValueError(f"unknown answer provider {a.provider!r}")
    ranking = results[a.retriever].rankings
    items, answers, contexts = [], [], []
    for qi, q in enumerate(questions):
        ctx = [chunks[i] for i in pack(ranking[qi], chunks, a.token_budget)]
        ans = provider.answer(q, ctx)
        answers.append(ans)
        contexts.append(ctx)
        items.append((ans.text, ctx, [s.text for s in ans.sentences] or None))
    nli = make_nli(cfg.grounding.nli_model)
    t0 = time.perf_counter()
    checks = check_answers(items, nli, cfg.grounding)
    log(f"  grounding check ({nli.name}): {time.perf_counter() - t0:.1f}s")
    if hasattr(nli, "close"):
        nli.close()
    rows = {}
    for q, ans, ctx, check in zip(questions, answers, contexts, checks, strict=True):
        rows[q.id] = {
            "answer": ans.text,
            "labels": [(s.label, s.kind) for s in ans.sentences],
            "context_chunks": [c.id for c in ctx],
            "context_tokens": sum(count_tokens(c.context_text()) for c in ctx),
            "check": check.to_dict(),
            "unsupported_flagged": len(check.unsupported),
            "should_have_abstained": (not q.answerable) and not check.abstained,
            "abstained_with_evidence": q.answerable
            and check.abstained
            and all(covered_by(ctx, ev) for ev in q.evidence),
        }
    evaluation = None
    if all(ans.sentences for ans in answers):
        evaluation = evaluate_checker(
            [[(s.label, s.kind) for s in ans.sentences] for ans in answers], checks
        )
        unans = [q for q in questions if not q.answerable]
        truly_answered = [
            q
            for q, ans in zip(questions, answers, strict=True)
            if not q.answerable and not any(s.label == "abstain" for s in ans.sentences)
        ]
        flagged = [q for q in unans if rows[q.id]["should_have_abstained"]]
        tp = len({q.id for q in flagged} & {q.id for q in truly_answered})
        evaluation["unanswerable"] = {
            "questions": len(unans),
            "answered_anyway_true": len(truly_answered),
            "flagged": len(flagged),
            "flagged_correctly": tp,
        }
    return rows, evaluation


def failure_stages(cfg, questions, chunks, results, retrieval, answer_rows) -> dict:
    name = cfg.answer.retriever
    ranking = results[name].rankings
    by_doc: dict[str, list[Chunk]] = {}
    for c in chunks:
        by_doc.setdefault(c.doc_id, []).append(c)
    out = {}
    for qi, q in enumerate(questions):
        ans = answer_rows.get(q.id)
        if not q.answerable:
            stage = "generation" if ans and ans["should_have_abstained"] else "ok"
            detail = "answered a question the docs do not cover" if stage != "ok" else ""
            out[q.id] = {"stage": stage, "detail": detail, "worst_rank": None}
            continue
        packed_idx = pack(ranking[qi], chunks, cfg.answer.token_budget)
        packed = [chunks[i] for i in packed_idx]
        ranks = retrieval[name]["questions"][q.id]["gold_ranks"]
        worst = max((r if r is not None else 10**6) for r in ranks)
        stage, detail = "ok", ""
        for ei, ev in enumerate(q.evidence):
            if covered_by(packed, ev):
                continue
            if is_split(by_doc[ev.doc_id], ev):
                stage, detail = "chunking", f"{ev.passage_id} split across chunks"
            elif ranks[ei] is None:
                stage, detail = "retrieval", f"{ev.passage_id} not in top {cfg.depth}"
            else:
                stage = "ranking"
                detail = (
                    f"{ev.passage_id} at rank {ranks[ei]}, context held {len(packed_idx)} chunks"
                )
            break
        if stage == "ok" and ans:
            if ans["unsupported_flagged"]:
                stage, detail = (
                    "generation",
                    f"{ans['unsupported_flagged']} unsupported sentence(s)",
                )
            elif ans["abstained_with_evidence"]:
                stage, detail = "generation", "abstained although the evidence was in context"
        out[q.id] = {
            "stage": stage,
            "detail": detail,
            "worst_rank": None if worst == 10**6 else worst,
            "evidence_recall_in_context": evidence_recall(q, packed),
            "context_tokens": context_tokens(packed_idx, chunks),
        }
    return out
