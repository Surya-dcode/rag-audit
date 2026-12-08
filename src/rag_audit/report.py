"""Build the Markdown report and JSON summary from one or more run.json files."""

from __future__ import annotations

import json
from pathlib import Path

from .runner import STAGE_SEVERITY
from .stats import paired_bootstrap


def load_run(path: str | Path) -> dict:
    path = Path(path)
    if path.is_dir():
        path = path / "run.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _pct(x: float | None) -> str:
    return "n/a" if x is None else f"{100 * x:.1f}%"


def _f(x: float, nd: int = 3) -> str:
    return f"{x:.{nd}f}"


def _ms(x: float) -> str:
    return f"{x:,.0f} ms" if x >= 10 else f"{x:.1f} ms"


def _ci(d: dict, pct: bool = True) -> str:
    scale = 100 if pct else 1
    unit = " pts" if pct else ""
    star = " (sig.)" if d["lo"] > 0 or d["hi"] < 0 else ""
    return (
        f"{scale * d['diff']:+.1f}{unit} [{scale * d['lo']:+.1f}, {scale * d['hi']:+.1f}]{star}"
        if pct
        else f"{d['diff']:+.3f} [{d['lo']:+.3f}, {d['hi']:+.3f}]{star}"
    )


def table(headers: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def winners(estimates: list[dict], budgets_ms: list[int]) -> list[dict]:
    out = []
    for limit in budgets_ms:
        ok = [e for e in estimates if e["total_ms_est"] <= limit]
        if not ok:
            out.append({"latency_budget_ms": limit, "winner": None})
            continue
        best = max(ok, key=lambda e: (round(e["evidence_recall"], 4), -e["total_ms_est"]))
        out.append({"latency_budget_ms": limit, "winner": best})
    return out


def worst_questions(run: dict, n: int = 10) -> list[dict]:
    rows = []
    for qid, st in run["stages"].items():
        if st["stage"] == "ok":
            continue
        rank = st.get("worst_rank")
        rows.append(
            {
                "question": qid,
                **st,
                "_key": (STAGE_SEVERITY[st["stage"]], rank if rank is not None else 10**6),
            }
        )
    rows.sort(key=lambda r: r["_key"], reverse=True)
    for r in rows:
        r.pop("_key")
    return rows[:n]


def build(runs: list[dict], question_text: dict[str, str] | None = None) -> tuple[str, dict]:
    question_text = question_text or {}
    main = max(runs, key=lambda r: len(r["retrieval"]) + (1 if r.get("grounding_eval") else 0))
    md: list[str] = ["# rag-audit report", ""]
    md.append(
        "Runs: "
        + ", ".join(f"`{r['name']}`" for r in runs)
        + f". Main run (failure stages, grounding): `{main['name']}`."
    )
    c = main["counts"]
    md.append(
        f"\nQuestions: {c['questions']} ({c['by_type']['single']} single-passage, "
        f"{c['by_type']['multi']} multi-passage, {c['by_type']['unanswerable']} unanswerable). "
        "Retrieval metrics use the answerable questions only.\n"
    )

    # 1. chunking
    md += ["## 1. Chunking", ""]
    rows = []
    equal_budget = 1024
    for r in runs:
        ch = r["chunking"]
        prim = r["retrieval"][r["primary"]]["overall"]
        curve = {row["budget"]: row for row in r["retrieval"][r["primary"]]["budget_curve"]}
        at_budget = curve.get(equal_budget, {}).get("evidence_recall")
        rows.append(
            [
                f"`{r['name']}`",
                ch["label"],
                ch["chunks"],
                ch["tokens_mean"],
                _pct(ch["answer_split_rate"]),
                f"{ch['questions_with_split']}",
                r["primary"],
                _pct(prim.get("recall@5")),
                _pct(at_budget),
            ]
        )
    md.append(
        table(
            [
                "Run",
                "Chunking",
                "Chunks",
                "Mean tokens",
                "Answer-split rate",
                "Questions with a split span",
                "Primary retriever",
                "Recall@5",
                f"Evidence recall in {equal_budget} tokens",
            ],
            rows,
        )
    )
    md.append(
        "\nAnswer-split rate: share of gold evidence spans that no single chunk contains whole. "
        "Recall@5 favours big chunks (five 300-token chunks hold more text than five 80-token "
        f"ones), so compare chunkings on evidence recall at an equal budget of {equal_budget} "
        "context tokens.\n"
    )

    # 2. retrieval
    md += ["## 2. Retrieval", ""]
    rows = []
    for r in runs:
        for name, ret in r["retrieval"].items():
            o = ret["overall"]
            rows.append(
                [
                    f"`{r['name']}`",
                    f"`{name}`",
                    _pct(o.get("recall@1")),
                    _pct(o.get("recall@5")),
                    _pct(o.get("recall@10")),
                    _f(o["mrr"]),
                    _f(o["ndcg@10"]),
                    _ms(ret["latency_ms"]["p50"]),
                    _ms(ret["latency_ms"]["p95"]),
                ]
            )
    md.append(
        table(
            [
                "Run",
                "Retriever",
                "Recall@1",
                "Recall@5",
                "Recall@10",
                "MRR",
                "nDCG@10",
                "p50 latency",
                "p95 latency",
            ],
            rows,
        )
    )
    md.append(
        "\nDifferences against each run's baseline, paired bootstrap 95% CI over questions "
        "(sig. = the interval excludes 0):\n"
    )
    rows = []
    for r in runs:
        for name, d in r["diffs_vs_baseline"].items():
            rows.append(
                [
                    f"`{r['name']}`",
                    f"`{name}` vs `{r['baseline']}`",
                    _ci(d["recall@5"]) if "recall@5" in d else "",
                    _ci(d["mrr"], pct=False),
                ]
            )
    md.append(table(["Run", "Comparison", "Recall@5 diff", "MRR diff"], rows))

    md += ["", f"By question type (`{main['name']}`):", ""]
    rows = []
    for name, ret in main["retrieval"].items():
        bt = ret["by_type"]
        rows.append(
            [
                f"`{name}`",
                _pct(bt["single"].get("recall@5")),
                _pct(bt["multi"].get("recall@5")),
                _pct(bt["multi"].get("recall@10")),
            ]
        )
    md.append(table(["Retriever", "Single recall@5", "Multi recall@5", "Multi recall@10"], rows))

    # 3. context budget
    md += ["", "## 3. Context budget", ""]
    names = list(main["retrieval"])
    budgets = [row["budget"] for row in main["retrieval"][names[0]]["budget_curve"]]
    rows = []
    for i, b in enumerate(budgets):
        cells = [str(b)]
        for n in names:
            row = main["retrieval"][n]["budget_curve"][i]
            cells.append(f"{_pct(row['evidence_recall'])} ({row['mean_context_tokens']:.0f})")
        rows.append(cells)
    md.append(
        f"Evidence recall in the context sent (mean tokens actually used), `{main['name']}`:\n"
    )
    md.append(table(["Token budget", *[f"`{n}`" for n in names]], rows))
    md.append(
        "\nKnee of each curve (Kneedle on a log2 budget axis): "
        + ", ".join(f"`{n}` {main['retrieval'][n]['knee_budget']}" for n in names)
        + ".\n"
    )

    p = main["llm_estimate_params"]
    md.append(
        "**Estimated** end-to-end latency and cost. Retrieval latency is measured; the model "
        f"stage is a throughput model: {p['overhead_ms']:.0f} ms overhead, "
        f"{p['prefill_tokens_per_s']:.0f} prompt tokens/s, {p['decode_tokens_per_s']:.0f} "
        f"output tokens/s, {p['output_tokens']} output tokens, prices "
        f"{p['price_in_per_mtok']} / {p['price_out_per_mtok']} per 1M tokens in / out. "
        "These are placeholders set in the config, not measurements of any model.\n"
    )
    all_est = [e for r in runs for e in r["estimates"]]
    win = winners(all_est, main["latency_budgets_ms"])
    rows = []
    for w in win:
        e = w["winner"]
        if e is None:
            rows.append([_ms(w["latency_budget_ms"]), "nothing fits", "", "", "", ""])
            continue
        rows.append(
            [
                _ms(w["latency_budget_ms"]),
                f"`{e['run']}` / `{e['retriever']}`",
                str(e["budget"]),
                _pct(e["evidence_recall"]),
                _ms(e["total_ms_est"]),
                f"{e['cost_per_1k_queries_est']:.3f}",
            ]
        )
    md.append(
        table(
            [
                "Latency budget",
                "Best config",
                "Token budget",
                "Evidence recall",
                "Est. latency",
                "Est. cost / 1k queries",
            ],
            rows,
        )
    )

    # 4. grounding
    ge = main.get("grounding_eval")
    md += ["", "## 4. Grounding check", ""]
    if ge:
        md.append(
            f"Answers from the fake provider over `{main['config']['answer']['retriever']}` "
            f"context ({main['config']['answer'].get('token_budget', 1024)} tokens), with "
            "known labels per sentence. Positive class = unsupported sentence.\n"
        )
        rows = []
        for r in runs:
            if not r.get("grounding_eval"):
                continue
            g = r["config"].get("grounding") or {}
            premise = g.get("nli_premise", "window")
            for rule, m in r["grounding_eval"]["rules"].items():
                rows.append(
                    [
                        f"`{r['name']}`",
                        premise,
                        rule,
                        m["tp"],
                        m["fp"],
                        m["fn"],
                        _pct(m["precision"]),
                        _pct(m["recall"]),
                        _f(m["f1"], 2),
                    ]
                )
        md.append(
            table(
                ["Run", "NLI premise", "Rule", "TP", "FP", "FN", "Precision", "Recall", "F1"],
                rows,
            )
        )
        md.append(
            f"\nRecall by kind of unsupported sentence, and false-flag rate on supported ones "
            f"(`{main['name']}`):\n"
        )
        rows = []
        for kind, rec in ge["recall_by_kind"].items():
            rows.append(
                [
                    f"unsupported: {kind}",
                    ge["counts"][kind],
                    *[_pct(rec[r]) for r in ("combined", "nli_only", "overlap_only")],
                ]
            )
        for kind, rate in ge["false_flag_rate_by_kind"].items():
            rows.append(
                [
                    f"supported: {kind} (flagged)",
                    "",
                    *[_pct(rate[r]) for r in ("combined", "nli_only", "overlap_only")],
                ]
            )
        md.append(table(["Sentences", "n", "combined", "nli_only", "overlap_only"], rows))
        u = ge.get("unanswerable")
        if u:
            md.append(
                f"\nUnanswerable questions: {u['questions']}. The fake provider answered "
                f"{u['answered_anyway_true']} of them anyway; the abstention check flagged "
                f"{u['flagged']}, of which {u['flagged_correctly']} were correct.\n"
            )
    else:
        md.append("No answer stage in these runs.\n")

    # 5. failure stages
    md += ["## 5. Where questions fail", ""]
    counts: dict[str, int] = {}
    for st in main["stages"].values():
        counts[st["stage"]] = counts.get(st["stage"], 0) + 1
    order = ["retrieval", "chunking", "ranking", "generation", "ok"]
    answer_retriever = main["config"]["answer"].get("retriever") or main["primary"]
    md.append(f"`{main['name']}`, answers built from `{answer_retriever}`:\n")
    md.append(table(["Stage", "Questions"], [[s, counts.get(s, 0)] for s in order]))
    md.append(
        "\n- retrieval: a gold span is not in the top results at all\n"
        "- chunking: a gold span is split across chunks and the context lacks part of it\n"
        "- ranking: the gold span was retrieved but ranked below what fit in the token budget\n"
        "- generation: the context had the evidence but the answer had a flagged sentence, "
        "abstained, or answered an unanswerable question\n"
    )
    if main["config"]["answer"].get("provider") == "fake":
        md.append(
            "With the fake provider the generation count is not a finding: it is the injected "
            "errors plus the checker's false flags. The retrieval, chunking and ranking counts "
            "do not depend on the answers.\n"
        )
    worst = worst_questions(main)
    rows = []
    for w in worst:
        qtext = question_text.get(w["question"], "")
        outranked = (
            main["retrieval"]
            .get(main["config"]["answer"].get("retriever", main["primary"]), {})
            .get("questions", {})
            .get(w["question"], {})
        )
        above = ", ".join(outranked.get("outranked_by", [])[:2])
        rows.append([w["question"], qtext, w["stage"], w["detail"], above])
    md.append("Worst 10 questions:\n")
    md.append(table(["Question", "Text", "Stage", "Detail", "Outranked by"], rows))
    md.append("")

    summary = {
        "runs": [
            {
                "name": r["name"],
                "chunking": {k: v for k, v in r["chunking"].items() if k != "split_examples"},
                "retrieval": {
                    n: {
                        "overall": x["overall"],
                        "latency_ms": x["latency_ms"],
                        "knee_budget": x["knee_budget"],
                        "by_type": x["by_type"],
                    }
                    for n, x in r["retrieval"].items()
                },
                "diffs_vs_baseline": r["diffs_vs_baseline"],
            }
            for r in runs
        ],
        "winners_by_latency_budget": win,
        "grounding_eval": ge,
        "stage_counts": counts,
        "worst_questions": worst,
    }
    return "\n".join(md), summary


def compare(
    run_a: dict,
    run_b: dict,
    retr_a: str | None,
    retr_b: str | None,
    resamples: int = 2000,
    seed: int = 0,
) -> str:
    ra = run_a["retrieval"][retr_a or run_a["primary"]]["questions"]
    rb = run_b["retrieval"][retr_b or run_b["primary"]]["questions"]
    shared = sorted(set(ra) & set(rb))
    if not shared:
        raise ValueError("the runs share no answerable questions")
    keys = [k for k in ra[shared[0]]["metrics"] if k in rb[shared[0]]["metrics"]]
    rows = []
    for k in keys:
        d = paired_bootstrap(
            [ra[q]["metrics"][k] for q in shared],
            [rb[q]["metrics"][k] for q in shared],
            resamples,
            seed,
        ).to_dict()
        lo_hi = f"[{d['lo']:+.3f}, {d['hi']:+.3f}]"
        verdict = (
            "B better" if d["lo"] > 0 else "A better" if d["hi"] < 0 else "no clear difference"
        )
        rows.append([k, _f(d["mean_a"]), _f(d["mean_b"]), f"{d['diff']:+.3f}", lo_hi, verdict])
    a_name = f"{run_a['name']}/{retr_a or run_a['primary']}"
    b_name = f"{run_b['name']}/{retr_b or run_b['primary']}"
    head = f"A = {a_name}, B = {b_name}, {len(shared)} questions, {resamples} paired resamples\n\n"
    return head + table(["Metric", "A", "B", "B - A", "95% CI", "Verdict"], rows)
