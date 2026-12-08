"""Embedders, rerankers and NLI models.

Real models load through sentence-transformers (``pip install -e ".[models]"``)
and run locally. ``hashing``, ``lexical`` and ``stub`` stand-ins need no
download and are used by the tests.
"""

from __future__ import annotations

import gc
import hashlib
import os
import zlib
from pathlib import Path
from typing import Protocol

import numpy as np

from .textutil import content_words, numbers, words


def cache_dir() -> Path:
    return Path(os.environ.get("RAG_AUDIT_CACHE", ".rag_audit_cache"))


def _device() -> str:
    return os.environ.get("RAG_AUDIT_DEVICE", "cpu")


def _require_st():
    try:
        import sentence_transformers  # noqa: F401
    except ImportError as exc:  # pragma: no cover - depends on the install
        raise SystemExit('This config needs local models: pip install -e ".[models]"') from exc
    return sentence_transformers


# ---- embedders ----------------------------------------------------------


class Embedder(Protocol):
    name: str

    def encode(self, texts: list[str], *, query: bool = False) -> np.ndarray: ...


class HashingEmbedder:
    """Feature-hashed bag of words and word bigrams, L2 normalised."""

    def __init__(self, dim: int = 512):
        self.dim = dim
        self.name = f"hashing-{dim}"

    def encode(self, texts: list[str], *, query: bool = False) -> np.ndarray:
        out = np.zeros((len(texts), self.dim), dtype=np.float32)
        for row, text in enumerate(texts):
            ws = content_words(text)
            feats = ws + [f"{a}_{b}" for a, b in zip(ws, ws[1:], strict=False)]
            for f in feats:
                h = zlib.crc32(f.encode())
                out[row, h % self.dim] += 1.0 if (h >> 31) & 1 else -1.0
        norms = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.maximum(norms, 1e-9)


class SentenceTransformerEmbedder:
    def __init__(self, model: str, query_prefix: str = "", doc_prefix: str = ""):
        self.name = model
        self.query_prefix = query_prefix
        self.doc_prefix = doc_prefix
        self._model = None

    def _load(self):
        if self._model is None:
            st = _require_st()
            self._model = st.SentenceTransformer(self.name, device=_device())
        return self._model

    def encode(self, texts: list[str], *, query: bool = False) -> np.ndarray:
        prefix = self.query_prefix if query else self.doc_prefix
        model = self._load()
        vecs = model.encode(
            [prefix + t for t in texts],
            batch_size=32,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=False,
        )
        return np.asarray(vecs, dtype=np.float32)

    def close(self) -> None:
        self._model = None
        gc.collect()


def make_embedder(model: str, query_prefix: str = "", doc_prefix: str = "") -> Embedder:
    if model.startswith("hashing"):
        _, _, dim = model.partition(":")
        return HashingEmbedder(int(dim) if dim else 512)
    return SentenceTransformerEmbedder(model, query_prefix, doc_prefix)


def encode_cached(embedder: Embedder, texts: list[str]) -> np.ndarray:
    """Encode documents once per (model, texts) and keep the vectors on disk."""
    h = hashlib.sha256()
    h.update(embedder.name.encode())
    h.update(getattr(embedder, "doc_prefix", "").encode())
    for t in texts:
        h.update(b"\x00" + t.encode())
    path = cache_dir() / "embeddings" / f"{h.hexdigest()[:24]}.npy"
    if path.is_file():
        return np.load(path)
    vecs = embedder.encode(texts)
    path.parent.mkdir(parents=True, exist_ok=True)
    np.save(path, vecs)
    return vecs


# ---- rerankers ----------------------------------------------------------


class Reranker(Protocol):
    name: str

    def score(self, query: str, passages: list[str]) -> list[float]: ...


class LexicalReranker:
    """Share of the query's content words found in the passage. For tests."""

    name = "lexical"

    def score(self, query: str, passages: list[str]) -> list[float]:
        q = set(content_words(query))
        out = []
        for p in passages:
            pw = set(content_words(p))
            out.append(len(q & pw) / max(1, len(q)))
        return out


class CrossEncoderReranker:
    def __init__(self, model: str, max_length: int = 512):
        self.name = model
        self.max_length = max_length
        self._model = None

    def score(self, query: str, passages: list[str]) -> list[float]:
        if self._model is None:
            st = _require_st()
            self._model = st.CrossEncoder(self.name, max_length=self.max_length, device=_device())
        if not passages:
            return []
        scores = self._model.predict([(query, p) for p in passages], batch_size=32)
        return [float(s) for s in np.asarray(scores).reshape(len(passages), -1)[:, 0]]

    def close(self) -> None:
        self._model = None
        gc.collect()


def make_reranker(model: str) -> Reranker:
    if model == "lexical":
        return LexicalReranker()
    return CrossEncoderReranker(model)


# ---- NLI ----------------------------------------------------------------


class NLIModel(Protocol):
    name: str

    def entailment(self, pairs: list[tuple[str, str]]) -> list[float]:
        """Probability that each premise entails its hypothesis."""
        ...


class StubNLI:
    """Entails when every content word and number of the hypothesis is in the
    premise. Deterministic, for tests and dry runs."""

    name = "stub"

    def entailment(self, pairs: list[tuple[str, str]]) -> list[float]:
        out = []
        for premise, hyp in pairs:
            pw = set(words(premise))
            hw = set(content_words(hyp))
            if not numbers(hyp) <= numbers(premise):
                out.append(0.0)
                continue
            out.append(len(hw & pw) / max(1, len(hw)))
        return out


class CrossEncoderNLI:
    """A cross-encoder NLI model; the entailment column is found from the
    model's label names."""

    def __init__(self, model: str, max_length: int = 512):
        self.name = model
        self.max_length = max_length
        self._model = None
        self._entail_idx = 1

    def entailment(self, pairs: list[tuple[str, str]]) -> list[float]:
        if not pairs:
            return []
        if self._model is None:
            st = _require_st()
            self._model = st.CrossEncoder(self.name, max_length=self.max_length, device=_device())
            labels = getattr(self._model.model.config, "id2label", {}) or {}
            for idx, label in labels.items():
                if str(label).lower().startswith("entail"):
                    self._entail_idx = int(idx)
        logits = np.asarray(self._model.predict(pairs, batch_size=16, apply_softmax=False))
        logits = logits - logits.max(axis=1, keepdims=True)
        probs = np.exp(logits) / np.exp(logits).sum(axis=1, keepdims=True)
        return [float(p) for p in probs[:, self._entail_idx]]

    def close(self) -> None:
        self._model = None
        gc.collect()


def make_nli(model: str) -> NLIModel:
    if model == "stub":
        return StubNLI()
    return CrossEncoderNLI(model)
