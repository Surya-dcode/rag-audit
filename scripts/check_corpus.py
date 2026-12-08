"""Check the help-center corpus and question files for format problems.

Usage:
    python scripts/check_corpus.py corpus/fernhill            # whole corpus
    python scripts/check_corpus.py corpus/fernhill billing    # one category

Checks: front matter, unique ids, no dash characters, every question's
evidence quote appears exactly once (whitespace-insensitive) in its document.
Standard library only.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BAD_CHARS = {"\u2014": "em dash", "\u2013": "en dash"}


def parse_doc(path: Path) -> tuple[dict, str]:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        raise ValueError("missing front matter")
    end = raw.index("\n---\n", 4)
    meta = {}
    for line in raw[4:end].splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    return meta, raw[end + 5 :]


def count_occurrences(quote: str, text: str) -> int:
    pattern = r"\s+".join(re.escape(part) for part in quote.split())
    return len(re.findall(pattern, text))


def main(argv: list[str]) -> int:
    root = Path(argv[1])
    only = argv[2] if len(argv) > 2 else None
    problems: list[str] = []
    docs: dict[str, str] = {}
    for path in sorted((root / "docs").rglob("*.md")):
        if only and path.parent.name != only:
            # still load for cross-category evidence, but do not report
            try:
                meta, body = parse_doc(path)
                docs[meta.get("id", path.stem)] = body
            except ValueError:
                pass
            continue
        text = path.read_text(encoding="utf-8")
        for ch, name in BAD_CHARS.items():
            if ch in text:
                problems.append(f"{path}: contains {name}")
        try:
            meta, body = parse_doc(path)
        except ValueError as exc:
            problems.append(f"{path}: {exc}")
            continue
        for key in ("id", "title", "category"):
            if not meta.get(key):
                problems.append(f"{path}: front matter missing {key}")
        if meta.get("id") != path.stem:
            problems.append(f"{path}: id {meta.get('id')!r} does not match file name")
        if meta.get("id") in docs:
            problems.append(f"{path}: duplicate id {meta.get('id')}")
        docs[meta.get("id", path.stem)] = body
        if not body.lstrip().startswith("# "):
            problems.append(f"{path}: body should start with '# Title'")

    qfiles = sorted((root / "questions").glob("*.jsonl"))
    if only:
        qfiles = [q for q in qfiles if q.stem == only]
    seen: set[str] = set()
    n_questions = 0
    for qfile in qfiles:
        text = qfile.read_text(encoding="utf-8")
        for ch, name in BAD_CHARS.items():
            if ch in text:
                problems.append(f"{qfile}: contains {name}")
        for lineno, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            where = f"{qfile}:{lineno}"
            try:
                q = json.loads(line)
            except json.JSONDecodeError as exc:
                problems.append(f"{where}: bad JSON ({exc})")
                continue
            n_questions += 1
            for key in ("id", "question", "type", "answer", "evidence"):
                if key not in q:
                    problems.append(f"{where}: missing {key}")
            if q.get("id") in seen:
                problems.append(f"{where}: duplicate question id {q.get('id')}")
            seen.add(q.get("id"))
            qtype = q.get("type")
            evidence = q.get("evidence", [])
            if qtype == "unanswerable" and evidence:
                problems.append(f"{where}: unanswerable question has evidence")
            if qtype == "single" and len(evidence) != 1:
                problems.append(f"{where}: single question needs exactly 1 evidence item")
            if qtype == "multi" and len(evidence) < 2:
                problems.append(f"{where}: multi question needs 2+ evidence items")
            if qtype not in ("single", "multi", "unanswerable"):
                problems.append(f"{where}: bad type {qtype!r}")
            for ev in evidence:
                body = docs.get(ev.get("doc_id"))
                if body is None:
                    problems.append(f"{where}: unknown doc_id {ev.get('doc_id')!r}")
                    continue
                n = count_occurrences(ev.get("quote", ""), body)
                if n != 1:
                    problems.append(
                        f"{where}: quote found {n} times in {ev['doc_id']}: {ev.get('quote')!r}"
                    )
    for p in problems:
        print(p)
    print(f"{len(docs)} docs, {n_questions} questions, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
