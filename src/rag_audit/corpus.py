"""Load a Markdown corpus and a labeled question set.

A corpus directory looks like::

    corpus/<name>/docs/**/<doc-id>.md      front matter (id, title, category) + Markdown
    corpus/<name>/questions/*.jsonl        or a single questions.jsonl

Each evidence item names a document and a verbatim quote. The quote is
located once at load time and kept as character offsets into the document
body, so every chunking strategy is judged against the same gold spans.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from .textutil import Span, find_span, slugify

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$", re.MULTILINE)


@dataclass
class Doc:
    id: str
    title: str
    category: str
    text: str  # Markdown body without front matter

    def heading_at(self, pos: int) -> str:
        """The nearest heading at or before pos (the title if none)."""
        heading = self.title
        for m in HEADING_RE.finditer(self.text):
            if m.start() > pos:
                break
            heading = m.group(2).strip()
        return heading


@dataclass
class Evidence:
    doc_id: str
    quote: str
    start: int = -1
    end: int = -1
    passage_id: str = ""

    @property
    def span(self) -> Span:
        return Span(self.start, self.end)


@dataclass
class Question:
    id: str
    question: str
    type: str  # single | multi | unanswerable
    answer: str
    evidence: list[Evidence] = field(default_factory=list)

    @property
    def answerable(self) -> bool:
        return self.type != "unanswerable"


class CorpusError(ValueError):
    pass


def parse_doc(path: Path) -> Doc:
    raw = path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    body = raw
    if raw.startswith("---\n"):
        end = raw.find("\n---\n", 4)
        if end == -1:
            raise CorpusError(f"{path}: unterminated front matter")
        for line in raw[4:end].splitlines():
            key, _, value = line.partition(":")
            meta[key.strip()] = value.strip()
        body = raw[end + 5 :]
    doc_id = meta.get("id") or path.stem
    title = meta.get("title") or doc_id
    return Doc(id=doc_id, title=title, category=meta.get("category", ""), text=body.strip("\n"))


def load_docs(root: str | Path) -> list[Doc]:
    root = Path(root)
    doc_dir = root / "docs" if (root / "docs").is_dir() else root
    docs = [parse_doc(p) for p in sorted(doc_dir.rglob("*.md"))]
    ids = [d.id for d in docs]
    if len(ids) != len(set(ids)):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        raise CorpusError(f"duplicate doc ids: {dupes}")
    if not docs:
        raise CorpusError(f"no .md documents under {doc_dir}")
    return docs


def question_files(root: str | Path) -> list[Path]:
    root = Path(root)
    if (root / "questions.jsonl").is_file():
        return [root / "questions.jsonl"]
    return sorted((root / "questions").glob("*.jsonl"))


def load_questions(paths: list[Path], docs: list[Doc]) -> list[Question]:
    by_id = {d.id: d for d in docs}
    questions: list[Question] = []
    for path in paths:
        for lineno, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            row = json.loads(line)
            evidence = []
            for ev in row.get("evidence", []):
                doc = by_id.get(ev["doc_id"])
                if doc is None:
                    raise CorpusError(f"{path}:{lineno}: unknown doc_id {ev['doc_id']!r}")
                span = find_span(doc.text, ev["quote"])
                if span is None:
                    raise CorpusError(f"{path}:{lineno}: quote not found in {doc.id}")
                passage = f"{doc.id}#{slugify(doc.heading_at(span.start))}"
                evidence.append(Evidence(doc.id, ev["quote"], span.start, span.end, passage))
            questions.append(
                Question(
                    id=row["id"],
                    question=row["question"],
                    type=row.get("type", "single" if evidence else "unanswerable"),
                    answer=row.get("answer", ""),
                    evidence=evidence,
                )
            )
    ids = [q.id for q in questions]
    if len(ids) != len(set(ids)):
        raise CorpusError("duplicate question ids")
    return questions
