"""Command line: rag-audit index | run | compare | report."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from . import __version__
from .config import ConfigError, load_config
from .corpus import CorpusError, load_docs, load_questions, question_files
from .models import encode_cached, make_embedder
from .report import build, compare, load_run
from .runner import chunking_audit, load_inputs, run


def cmd_index(args) -> int:
    cfg = load_config(args.config)
    t0 = time.perf_counter()
    docs, questions, chunks = load_inputs(cfg)
    audit = chunking_audit(chunks, questions)
    print(f"{len(docs)} docs, {len(questions)} questions")
    print(
        f"chunking: {cfg.chunking.label()}: {audit['chunks']} chunks, "
        f"mean {audit['tokens_mean']} tokens, max {audit['tokens_max']}"
    )
    print(
        f"answer-split rate: {audit['answer_split_rate']:.1%} "
        f"({audit['split_spans']} of {audit['evidence_spans']} evidence spans)"
    )
    for ex in audit["split_examples"][:3]:
        print(f"  split: {ex['question']} {ex['passage']}")
    for spec in cfg.retrievers:
        if spec.type == "dense":
            t1 = time.perf_counter()
            emb = make_embedder(spec.model, spec.query_prefix)
            vecs = encode_cached(emb, [c.embed_text(cfg.chunking.prepend_title) for c in chunks])
            if hasattr(emb, "close"):
                emb.close()
            print(
                f"embedded {vecs.shape[0]} chunks with {spec.model} "
                f"({time.perf_counter() - t1:.1f}s, cached)"
            )
    print(f"done in {time.perf_counter() - t0:.1f}s")
    return 0


def cmd_run(args) -> int:
    cfg = load_config(args.config)
    if args.out:
        cfg.out_dir = Path(args.out)
    run(cfg)
    return 0


def _find_runs(paths: list[str]) -> list[Path]:
    out = []
    for p in paths:
        path = Path(p)
        if path.is_file():
            out.append(path)
        elif (path / "run.json").is_file():
            out.append(path / "run.json")
        elif path.is_dir():
            out += sorted(path.glob("*/run.json"))
    return out


def cmd_report(args) -> int:
    paths = _find_runs(args.runs or ["runs"])
    if not paths:
        print("no run.json files found; run `rag-audit run --config ...` first", file=sys.stderr)
        return 1
    runs = [load_run(p) for p in paths]
    qtext: dict[str, str] = {}
    for r in runs:
        corpus = Path(r.get("corpus_path", ""))
        if corpus.is_dir():
            try:
                docs = load_docs(corpus)
                qtext.update(
                    {q.id: q.question for q in load_questions(question_files(corpus), docs)}
                )
            except CorpusError:
                pass
    md, summary = build(runs, qtext)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.md").write_text(md, encoding="utf-8")
    (out / "report.json").write_text(json.dumps(summary, indent=1, default=float), encoding="utf-8")
    print(f"wrote {out / 'report.md'} and {out / 'report.json'} from {len(runs)} run(s)")
    return 0


def cmd_compare(args) -> int:
    a, b = load_run(args.run_a), load_run(args.run_b)
    print(compare(a, b, args.a_retriever, args.b_retriever, args.resamples, args.seed))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="rag-audit", description="Measure each stage of a RAG pipeline separately."
    )
    parser.add_argument("--version", action="version", version=f"rag-audit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("index", help="chunk the corpus, audit answer splits, cache embeddings")
    p.add_argument("--config", required=True)
    p.set_defaults(func=cmd_index)

    p = sub.add_parser("run", help="run every stage for one config")
    p.add_argument("--config", required=True)
    p.add_argument("--out", help="output root (default: out_dir in the config, else runs/)")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("compare", help="paired bootstrap comparison of two runs")
    p.add_argument("run_a")
    p.add_argument("run_b")
    p.add_argument("--a-retriever", help="retriever in run A (default: its primary)")
    p.add_argument("--b-retriever", help="retriever in run B (default: its primary)")
    p.add_argument("--resamples", type=int, default=2000)
    p.add_argument("--seed", type=int, default=0)
    p.set_defaults(func=cmd_compare)

    p = sub.add_parser("report", help="write report.md and report.json from runs")
    p.add_argument("runs", nargs="*", help="run dirs or run.json files (default: runs/)")
    p.add_argument("--out", default="results", help="directory for report.md / report.json")
    p.set_defaults(func=cmd_report)

    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (ConfigError, CorpusError, ValueError, KeyError, FileNotFoundError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
