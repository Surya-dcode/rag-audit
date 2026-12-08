"""Run configuration, loaded from YAML."""

from __future__ import annotations

from dataclasses import dataclass, field, fields
from pathlib import Path

import yaml

from .budget import LLMCostModel
from .chunking import ChunkingConfig
from .grounding import GroundingConfig
from .retrieval import RetrieverSpec


class ConfigError(ValueError):
    pass


@dataclass
class AnswerConfig:
    provider: str = "fake"  # fake | openai_compatible | none
    retriever: str = ""  # default: primary
    token_budget: int = 1024
    seed: int = 0
    inject_rate: float = 0.35
    model: str = ""
    base_url: str = ""
    api_key_env: str = ""


@dataclass
class RunConfig:
    name: str
    corpus: Path
    chunking: ChunkingConfig
    retrievers: list[RetrieverSpec]
    primary: str
    baseline: str
    depth: int = 50
    ks: list[int] = field(default_factory=lambda: [1, 3, 5, 10, 20])
    hit_fraction: float = 0.5
    budgets: list[int] = field(default_factory=lambda: [128, 256, 512, 1024, 2048, 4096, 8192])
    latency_budgets_ms: list[int] = field(default_factory=lambda: [2000, 3000, 5000])
    llm: LLMCostModel = field(default_factory=LLMCostModel)
    answer: AnswerConfig = field(default_factory=AnswerConfig)
    grounding: GroundingConfig = field(default_factory=GroundingConfig)
    bootstrap_resamples: int = 2000
    bootstrap_seed: int = 0
    out_dir: Path = Path("runs")
    raw: dict = field(default_factory=dict)


def _build(cls, data: dict | None, where: str):
    data = data or {}
    names = {f.name for f in fields(cls)}
    unknown = sorted(set(data) - names)
    if unknown:
        raise ConfigError(f"{where}: unknown key(s) {unknown}")
    try:
        return cls(**data)
    except TypeError as exc:
        raise ConfigError(f"{where}: {exc}") from exc


def load_config(path: str | Path) -> RunConfig:
    path = Path(path)
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    base = path.parent
    for key in ("name", "corpus", "retrievers"):
        if key not in data:
            raise ConfigError(f"{path}: missing required key {key!r}")
    specs = [
        _build(RetrieverSpec, r, f"{path}: retrievers[{i}]")
        for i, r in enumerate(data["retrievers"])
    ]
    names = [s.name for s in specs]
    if len(names) != len(set(names)):
        raise ConfigError(f"{path}: retriever names must be unique")
    primary = data.get("primary", names[-1])
    baseline = data.get("baseline", names[0])
    for label, value in (("primary", primary), ("baseline", baseline)):
        if value not in names:
            raise ConfigError(f"{path}: {label} {value!r} is not a retriever name")
    answer = _build(AnswerConfig, data.get("answer"), f"{path}: answer")
    if not answer.retriever:
        answer.retriever = primary
    if answer.retriever not in names:
        raise ConfigError(f"{path}: answer.retriever {answer.retriever!r} is not a retriever name")
    boot = data.get("bootstrap") or {}
    corpus = Path(data["corpus"])
    if not corpus.is_absolute():
        corpus = (base / corpus).resolve()
    return RunConfig(
        name=data["name"],
        corpus=corpus,
        chunking=_build(ChunkingConfig, data.get("chunking"), f"{path}: chunking"),
        retrievers=specs,
        primary=primary,
        baseline=baseline,
        depth=int(data.get("depth", 50)),
        ks=list(data.get("ks", [1, 3, 5, 10, 20])),
        hit_fraction=float(data.get("hit_fraction", 0.5)),
        budgets=list(data.get("budgets", [128, 256, 512, 1024, 2048, 4096, 8192])),
        latency_budgets_ms=list(data.get("latency_budgets_ms", [2000, 3000, 5000])),
        llm=_build(LLMCostModel, data.get("llm_estimate"), f"{path}: llm_estimate"),
        answer=answer,
        grounding=_build(GroundingConfig, data.get("grounding"), f"{path}: grounding"),
        bootstrap_resamples=int(boot.get("resamples", 2000)),
        bootstrap_seed=int(boot.get("seed", 0)),
        out_dir=Path(data.get("out_dir", "runs")),
        raw=data,
    )
