"""Retrievers: BM25, dense, hybrid (reciprocal rank fusion) and reranked.

Each retriever returns, per question, the top ``depth`` chunk indices and the
measured wall time of answering that one query. Queries run one at a time so
the latency is what a single user request would see on this machine.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field

import numpy as np
from rank_bm25 import BM25Okapi

from .chunking import Chunk
from .metrics import rrf_fuse
from .models import encode_cached, make_embedder, make_reranker
from .textutil import words


@dataclass
class RetrieverSpec:
    name: str
    type: str  # bm25 | dense | hybrid | rerank
    model: str = ""
    query_prefix: str = ""
    of: list[str] = field(default_factory=list)  # hybrid
    rrf_k: int = 60  # hybrid
    base: str = ""  # rerank
    candidates: int = 30  # rerank

    def describe(self) -> str:
        if self.type == "bm25":
            return "BM25"
        if self.type == "dense":
            return f"dense {self.model.split('/')[-1]}"
        if self.type == "hybrid":
            return "RRF(" + " + ".join(self.of) + f"), k={self.rrf_k}"
        if self.type == "rerank":
            return f"{self.base} top {self.candidates} reranked by {self.model.split('/')[-1]}"
        return self.type


@dataclass
class RetrievalResult:
    name: str
    rankings: list[list[int]]  # per question, chunk indices
    latency_ms: list[float]  # per question


def bm25_tokens(text: str) -> list[str]:
    return words(text)


def run_bm25(spec, chunks, questions, depth, prepend_title) -> RetrievalResult:
    index = BM25Okapi([bm25_tokens(c.embed_text(prepend_title)) for c in chunks])
    rankings, lat = [], []
    for q in questions:
        t0 = time.perf_counter()
        scores = index.get_scores(bm25_tokens(q))
        top = np.argsort(-scores, kind="stable")[:depth]
        lat.append((time.perf_counter() - t0) * 1000)
        rankings.append([int(i) for i in top])
    return RetrievalResult(spec.name, rankings, lat)


def run_dense(spec, chunks, questions, depth, prepend_title) -> RetrievalResult:
    embedder = make_embedder(spec.model, spec.query_prefix)
    doc_vecs = encode_cached(embedder, [c.embed_text(prepend_title) for c in chunks])
    embedder.encode(["warm up"], query=True)
    rankings, lat = [], []
    for q in questions:
        t0 = time.perf_counter()
        qv = embedder.encode([q], query=True)[0]
        scores = doc_vecs @ qv
        top = np.argsort(-scores, kind="stable")[:depth]
        lat.append((time.perf_counter() - t0) * 1000)
        rankings.append([int(i) for i in top])
    if hasattr(embedder, "close"):
        embedder.close()
    return RetrievalResult(spec.name, rankings, lat)


def run_hybrid(spec, done: dict[str, RetrievalResult], depth) -> RetrievalResult:
    parts = [done[n] for n in spec.of]
    rankings, lat = [], []
    for qi in range(len(parts[0].rankings)):
        t0 = time.perf_counter()
        fused = rrf_fuse([p.rankings[qi] for p in parts], k=spec.rrf_k, depth=depth)
        fuse_ms = (time.perf_counter() - t0) * 1000
        rankings.append(fused)
        lat.append(sum(p.latency_ms[qi] for p in parts) + fuse_ms)
    return RetrievalResult(spec.name, rankings, lat)


def run_rerank(spec, done, chunks, questions, depth, prepend_title) -> RetrievalResult:
    base = done[spec.base]
    reranker = make_reranker(spec.model)
    reranker.score("warm up", ["warm up"])
    rankings, lat = [], []
    for qi, q in enumerate(questions):
        cands = base.rankings[qi][: spec.candidates]
        t0 = time.perf_counter()
        scores = reranker.score(q, [chunks[i].embed_text(prepend_title) for i in cands])
        order = sorted(range(len(cands)), key=lambda j: (-scores[j], j))
        lat.append(base.latency_ms[qi] + (time.perf_counter() - t0) * 1000)
        reranked = [cands[j] for j in order] + base.rankings[qi][spec.candidates :]
        rankings.append(reranked[:depth])
    if hasattr(reranker, "close"):
        reranker.close()
    return RetrievalResult(spec.name, rankings, lat)


def run_retrievers(
    specs: list[RetrieverSpec],
    chunks: list[Chunk],
    questions: list[str],
    depth: int = 50,
    prepend_title: bool = True,
    log=print,
) -> dict[str, RetrievalResult]:
    done: dict[str, RetrievalResult] = {}
    for spec in specs:
        t0 = time.perf_counter()
        if spec.type == "bm25":
            res = run_bm25(spec, chunks, questions, depth, prepend_title)
        elif spec.type == "dense":
            res = run_dense(spec, chunks, questions, depth, prepend_title)
        elif spec.type == "hybrid":
            missing = [n for n in spec.of if n not in done]
            if missing:
                raise ValueError(f"{spec.name}: list {missing} before it in retrievers")
            res = run_hybrid(spec, done, depth)
        elif spec.type == "rerank":
            if spec.base not in done:
                raise ValueError(f"{spec.name}: list {spec.base} before it in retrievers")
            res = run_rerank(spec, done, chunks, questions, depth, prepend_title)
        else:
            raise ValueError(f"unknown retriever type {spec.type!r}")
        done[spec.name] = res
        log(f"  retriever {spec.name}: {time.perf_counter() - t0:.1f}s")
    return done
