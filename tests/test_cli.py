import json
import shutil

import pytest
from conftest import TINY

from rag_audit.cli import main


@pytest.fixture()
def work(tmp_path, monkeypatch):
    shutil.copytree(TINY, tmp_path / "tiny")
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_index_run_report_compare(work, capsys):
    cfg = "tiny/config.yaml"
    assert main(["index", "--config", cfg]) == 0
    out = capsys.readouterr().out
    assert "answer-split rate" in out and "hashing:256" in out

    assert main(["run", "--config", cfg]) == 0
    run = json.loads((work / "runs" / "tiny" / "run.json").read_text())
    assert set(run["retrieval"]) == {"bm25", "hash", "hybrid", "hybrid-rerank"}
    assert run["counts"]["answerable"] == 4
    assert 0 <= run["retrieval"]["bm25"]["overall"]["recall@5"] <= 1
    assert run["grounding_eval"]["rules"]["combined"]["tp"] >= 0
    assert set(run["stages"]) == {"t-q1", "t-q2", "t-q3", "t-q4", "t-q5"}

    # a second config with different chunking, to compare
    text = (work / "tiny" / "config.yaml").read_text()
    text = text.replace("name: tiny", "name: tiny-heading").replace(
        "{strategy: fixed, size: 24, overlap: 4, prepend_title: true}", "{strategy: heading}"
    )
    (work / "tiny" / "heading.yaml").write_text(text)
    assert main(["run", "--config", "tiny/heading.yaml"]) == 0

    capsys.readouterr()
    assert main(["compare", "runs/tiny", "runs/tiny-heading", "--resamples", "100"]) == 0
    out = capsys.readouterr().out
    assert "recall@5" in out and "95% CI" in out

    assert main(["report", "runs", "--out", "results"]) == 0
    md = (work / "results" / "report.md").read_text()
    assert "## 1. Chunking" in md and "## 5. Where questions fail" in md
    summary = json.loads((work / "results" / "report.json").read_text())
    assert len(summary["runs"]) == 2


def test_bad_config_reports_error(work, capsys):
    (work / "bad.yaml").write_text(
        "name: x\ncorpus: tiny\nretrievers:\n  - {name: a, type: bm25, nope: 1}\n"
    )
    assert main(["run", "--config", "bad.yaml"]) == 2
    assert "unknown key" in capsys.readouterr().err
