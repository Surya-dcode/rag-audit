# rag-audit

[![CI](https://github.com/Surya-dcode/rag-audit/actions/workflows/ci.yml/badge.svg)](https://github.com/Surya-dcode/rag-audit/actions/workflows/ci.yml)

When a retrieval-augmented generation (RAG) pipeline gives a bad answer, grading that answer can't tell you which stage caused it. `rag-audit` measures each stage on its own: how the documents are chunked, how well each retriever ranks the right passage, how much of the right text fits in the context you send, and whether each sentence of the answer is supported by that context. It then assigns each bad answer to the stage where it went wrong.

Everything runs locally with no API keys, using BM25, small embedding models, a cross-encoder reranker, an NLI model for the grounding check, and a fake answer provider. The repo ships with a test corpus (a 150-article help center for a made-up product) and 160 labeled questions, so you can reproduce the tables below on a laptop.

## The problem

When a support assistant gives a wrong answer, the usual fix is to edit the prompt or try another model. In many of those cases the model never saw the answer, because the passage that answers the question:

- was never retrieved, because the customer used different words than the article;
- was retrieved at rank 9 and cut off, because only 1,000 tokens of context are sent;
- was split across two chunks, so neither chunk contains the whole answer;
- or arrived with 8,000 tokens of other text, so the answer was right but took seconds longer than it needed to.

Grading final answers can't tell these cases apart. Each has a different fix (another retriever, a reranker, other chunk sizes, a bigger or smaller context budget), and each fix costs latency. This tool scores every stage against the same gold passages, so you can see where questions are lost and what fixing each stage would buy.

It does not compare LLMs. For choosing a model on quality, latency and cost, see [llm-eval-harness](https://github.com/Surya-dcode/llm-eval-harness).

## The design

Gold passages are stored as character spans. Each labeled question names one or two evidence quotes copied verbatim from an article, and the loader finds each quote and stores its character offsets. Every chunk is also a character range of an article, so for any chunking strategy the tool can say whether a chunk holds the whole answer, part of it, or none of it. That means changing the chunker never requires relabeling.

A run (`rag-audit run --config configs/hybrid.yaml`) has five stages:

1. Chunking audit. Splits the corpus with the configured strategy (`fixed` token windows with overlap, `heading` sections, or `sentence` windows) and reports the answer-split rate: the share of gold spans that no single chunk contains whole.
2. Retrieval audit. Runs each retriever on every question, one query at a time, and records recall@k, MRR, nDCG@10 and per-query latency. Retrievers are `bm25`, `dense` (any sentence-transformers model), `hybrid` (reciprocal rank fusion of earlier retrievers) and `rerank` (a cross-encoder over the top N of an earlier retriever). For each question it keeps the rank of every gold span and the chunks ranked above it. Each retriever is compared with a baseline by paired bootstrap, so a one-question gain shows up as noise.
3. Context budget. For budgets from 128 to 8,192 tokens, packs chunks in rank order until the budget is full and measures evidence recall: the share of gold spans fully inside the context. It finds the knee of each curve and estimates end-to-end latency and cost as measured retrieval latency plus an LLM stage computed from throughput and price parameters you set.
4. Grounding check. Produces an answer for each question, then checks each sentence against the context it was given: word overlap with the best chunk, whether every number in the sentence appears in the context, and the best entailment probability from a local NLI cross-encoder (`cross-encoder/nli-deberta-v3-small`). Answers to unanswerable questions that don't say "not in the docs" are flagged. The default answer provider is a fake that injects unsupported sentences at a known rate (changed numbers, invented claims, facts from unrelated articles) and records the true label of each sentence, so the checker's own precision and recall are measured too.
5. Failure stage per question. Each question gets the first stage where it failed: `retrieval` (gold span not in the top 50), `chunking` (gold span split and incomplete in the context), `ranking` (retrieved, but below what fit in the budget), `generation` (the evidence was in context but the answer was flagged), or `ok`.

`rag-audit report` turns one or more runs into `report.md` and `report.json`: the per-stage tables, the best config at each latency budget, and the 10 worst questions with their failure stage. `rag-audit compare runA runB` runs a paired bootstrap between two runs, or two retrievers of one run, on every retrieval metric.

```
src/rag_audit/
  corpus.py      load Markdown docs and labeled questions, locate quotes as spans
  chunking.py    fixed / heading / sentence chunkers, split and coverage checks
  retrieval.py   BM25, dense, RRF hybrid, cross-encoder rerank, per-query timing
  metrics.py     recall@k, MRR, nDCG, RRF
  stats.py       paired bootstrap confidence intervals
  budget.py      context packing, evidence recall per budget, knee, latency/cost model
  providers.py   fake answer provider, optional OpenAI-compatible provider
  grounding.py   sentence support check (overlap, numbers, NLI) and its evaluation
  runner.py      one config end to end -> runs/<name>/run.json
  report.py      report.md / report.json, compare
```

## Quick start

```bash
git clone https://github.com/Surya-dcode/rag-audit.git
cd rag-audit
python3.11 -m venv .venv && source .venv/bin/activate
pip install -e ".[models,dev]"

rag-audit index --config configs/hybrid.yaml     # chunk, audit splits, cache embeddings
rag-audit run --config configs/hybrid.yaml       # all stages -> runs/hybrid/run.json
rag-audit report runs --out results              # results/report.md and report.json
rag-audit compare runs/hybrid runs/hybrid --a-retriever bge-small --b-retriever bge-rerank
```

The first run downloads four small models from the Hugging Face Hub, about 900 MB in total (two embedding models, a reranker and an NLI model). No API key is used. `scripts/run_all.sh` reruns every config behind the tables below.

To audit your own documents, put Markdown files under `<dir>/docs/` (front matter `id` and `title`) and questions in `<dir>/questions.jsonl` in the format described in [corpus/fernhill/README.md](corpus/fernhill/README.md), then point `corpus:` in a config at that directory. `python scripts/check_corpus.py <dir>` checks that every quote is found exactly once.

## Results

These numbers come from `scripts/run_all.sh` on an Apple M4 laptop with 17 GB of RAM, with every model on the CPU. Other jobs were running on the machine at the same time (load average 3 to 6), so treat latencies as rough: they moved by up to 2x between repeated runs of one config. The quality metrics are deterministic and repeat exactly. The full report is in [results/report.md](results/report.md).

Data: 150 articles and 160 questions (100 single-passage, 30 multi-passage, 30 unanswerable). Retrieval metrics use the 130 answerable questions. For a multi-passage question, recall@k is the share of its two gold spans found in the top k.

### Retrieval (heading chunks, main run)

| Retriever | Recall@1 | Recall@5 | Recall@10 | MRR | nDCG@10 | p50 latency |
|---|---|---|---|---|---|---|
| BM25 | 36.9% | 63.8% | 72.7% | 0.549 | 0.568 | 0.7 ms |
| all-MiniLM-L6-v2 | 46.9% | 84.6% | 93.1% | 0.700 | 0.735 | 2.9 ms |
| bge-small-en-v1.5 | 55.0% | 87.3% | 91.9% | 0.748 | 0.769 | 5.4 ms |
| RRF(BM25 + bge-small) | 46.2% | 80.0% | 85.4% | 0.673 | 0.696 | 6.2 ms |
| bge-small, top 30 reranked | 61.2% | 90.0% | 91.9% | 0.799 | 0.811 | 236 ms |
| RRF, top 30 reranked | 61.5% | 90.4% | 91.9% | 0.806 | 0.813 | 228 ms |

The reranker is `cross-encoder/ms-marco-MiniLM-L-6-v2`. Differences with paired bootstrap 95% intervals (2,000 resamples, `rag-audit compare`):

| Comparison | Recall@5 | MRR |
|---|---|---|
| bge-small vs BM25 | +23.5 pts [+15.4, +31.9] | +0.199 [+0.127, +0.271] |
| RRF hybrid vs bge-small | -7.3 pts [-13.5, -1.5] | -0.075 [-0.133, -0.022] |
| bge-small + rerank vs bge-small | +2.7 pts [-1.1, +6.5] | +0.051 [-0.004, +0.104] |
| RRF + rerank vs bge-small + rerank | +0.4 pts [0.0, +1.1] | +0.007 [-0.002, +0.022] |

On this corpus:

- Customers' wording is far from the articles' wording, and BM25 misses a third of the answers in its top 5.
- Fusing BM25 into the dense ranking with plain RRF made retrieval worse. When one of the two rankers is this weak, equal-weight fusion pulls its mistakes up.
- The reranker's gain over bge-small alone is at the top of the list (recall@3 +7.3 pts [+1.9, +12.7]); its recall@5 gain is within noise. It costs about 230 ms per query on this CPU.
- Multi-passage questions separate the rankers most: recall@5 on them is 56.7% for BM25, 71.7% for bge-small and 81.7% with the reranker.

### Chunking

The same four retrievers were run on each chunking strategy; the table shows the reranked hybrid. Recall@5 favours large chunks (five 300-token chunks hold more text than five 80-token ones), so the fairer column is evidence recall with the same 1,024 tokens of context.

| Chunking | Chunks | Mean tokens | Answer-split rate | Recall@5 | Evidence recall in 1,024 tokens |
|---|---|---|---|---|---|
| fixed 128, no overlap | 531 | 109 | 13.1% | 86.2% | 80.4% |
| fixed 128, overlap 16 | 575 | 112 | 4.4% | 88.8% | 90.0% |
| fixed 256, no overlap | 305 | 189 | 4.4% | 88.5% | 83.1% |
| fixed 256, overlap 32 | 310 | 203 | 0.0% | 91.5% | 86.5% |
| fixed 512, overlap 64 | 200 | 305 | 0.0% | 92.7% | 80.8% |
| 3-sentence windows, no overlap | 1,280 | 45 | 7.5% | 82.7% | 84.6% |
| 4-sentence windows, stride 3 | 1,230 | 60 | 0.0% | 87.7% | 92.3% |
| heading sections (max 256), title embedded | 716 | 81 | 0.0% | 90.4% | 91.9% |
| heading sections, title not embedded | 716 | 81 | 0.0% | 86.2% | 90.4% |

- Without overlap, fixed 128-token chunks split 13% of the gold answers. A 16-token overlap brings that down to 4%.
- The 512-token chunks have the best recall@5 and nearly the worst evidence recall at 1,024 tokens, because only two or three of them fit.
- Prepending the article title to each chunk before embedding raised recall@5 from 86.2% to 90.4%.

### Context budget

This table shows evidence recall in the context sent at each token budget, using heading chunks. Mean tokens actually used are in parentheses.

| Token budget | BM25 | MiniLM | bge-small | bge-small + rerank |
|---|---|---|---|---|
| 256 | 50.8% (201) | 63.8% (203) | 69.2% (197) | 76.9% (204) |
| 512 | 63.5% (453) | 84.6% (454) | 83.8% (454) | 90.0% (451) |
| 1,024 | 71.5% (972) | 93.1% (968) | 93.1% (963) | 91.9% (962) |
| 2,048 | 85.4% (1,995) | 94.6% (1,997) | 94.6% (1,990) | 94.2% (1,990) |
| 4,096 | 86.9% (4,032) | 97.7% (4,037) | 97.3% (4,035) | 97.3% (4,035) |

The knee (Kneedle on a log2 budget axis) is at 512 tokens for every dense retriever and at 2,048 for BM25. Past 1,024 tokens, each doubling of the context buys the dense retrievers 1 to 3 points of recall.

The next table picks the best config at each latency budget across all 10 runs. Retrieval latency is measured, but the LLM stage is only an estimate, built from placeholder parameters in the config: 400 ms overhead, 1,500 prompt tokens/s, 60 output tokens/s, 120 output tokens, and prices of 1.0 and 4.0 units per 1M input and output tokens. Replace them with your own model's numbers.

| Latency budget | Best config | Token budget | Evidence recall | Est. latency | Est. cost / 1k queries |
|---|---|---|---|---|---|
| 3.0 s | RRF + rerank | 512 | 89.6% | 2.99 s | 1.03 |
| 3.5 s | bge-small | 1,024 | 93.1% | 3.11 s | 1.54 |
| 4.0 s | bge-small | 2,048 | 94.6% | 3.80 s | 2.57 |
| 6.0 s | MiniLM | 8,192 | 98.8% | 5.65 s | 5.35 |

Under this cost model the reranker pays off only when the budget forces a small context. Once 1,024 tokens fit, plain bge-small reaches the same recall without the extra 230 ms.

### Grounding check

These are fake-provider answers over the reranked context (1,024 tokens). Half of the answers whose evidence was in the context got one injected unsupported sentence, which gives 68 unsupported and 141 supported sentences. The positive class is an unsupported sentence.

| Rule | Precision | Recall | F1 |
|---|---|---|---|
| overlap and numbers only | 59.6% | 95.6% | 0.73 |
| NLI only, premise = whole chunk | 44.7% | 100.0% | 0.62 |
| NLI only, premise = 2-sentence windows | 70.3% | 94.1% | 0.81 |
| combined: numbers ok and (NLI or overlap), windows | 79.2% | 89.7% | 0.84 |

- Given a whole chunk as the premise, the small NLI model calls most correct paraphrases "neutral". Windows of two consecutive sentences, picked by word overlap, cut its false flags on correct reference answers from 59% to 21%. I chose windows after seeing these results, so the window numbers are tuned on this data.
- The combined rule still flags 12% of correct paraphrased answers. It missed 3 of 12 changed numbers, because the wrong number appeared elsewhere in the context.
- The abstention check flagged all 10 fake answers to unanswerable questions that did not abstain, with no false flags. It is a phrase match, so this only shows it works on the fake provider's wording.

### Where questions fail

With answers built from the reranked hybrid at 1,024 tokens, 6 answerable questions fail at retrieval (gold span not in the top 50), 9 at ranking (gold span at ranks 11 to 43, below what fit) and none at chunking. Here are three from the worst-10 list:

| Question | Stage | Detail |
|---|---|---|
| Can our bookkeeper and a couple of other people get copies of every invoice? | retrieval | the billing contact article is not in the top 50; the invoices article ranks first |
| For a nightly sync, how do I only pull tasks changed since last run, and what's the most I can get per request? | retrieval | the page-size section is not in the top 50; calendar and GitHub sync articles rank above it |
| If I close my Fernhill account, is there a window to change my mind? | ranking | the account deletion section is at rank 25, below "delete a workspace" |

With the fake provider, the `generation` count in the report is the injected errors plus the checker's false flags, so it says nothing about any model.

### Run times

All ten runs in `scripts/run_all.sh` took about 10 minutes with embeddings cached, and peak memory was about 1 GB. The main run takes 97 s: 85 s of retrieval (each of the two reranked retrievers takes 40 s for 160 queries of 30 pairs) and 10 s for answers and the NLI check. The first run also downloads the models and embeds the corpus, which took 80 s for both embedding models.

## Config reference

See [configs/hybrid.yaml](configs/hybrid.yaml), where every key has a comment. Paths are relative to the config file.

| Section | Keys |
|---|---|
| `chunking` | `strategy` (`fixed`, `heading`, `sentence`), `size`, `overlap`, `max_tokens`, `window`, `stride`, `prepend_title` |
| `retrievers` | a list of `{name, type: bm25}`, `{name, type: dense, model, query_prefix}`, `{name, type: hybrid, of: [names], rrf_k}` and `{name, type: rerank, base, model, candidates}`. The embedding model `hashing:<dim>` and the reranker `lexical` need no download |
| top level | `baseline`, `primary`, `depth`, `ks`, `hit_fraction`, `budgets`, `latency_budgets_ms`, `out_dir` |
| `llm_estimate` | `prefill_tokens_per_s`, `decode_tokens_per_s`, `overhead_ms`, `output_tokens`, `prompt_overhead_tokens`, `price_in_per_mtok`, `price_out_per_mtok` |
| `answer` | `provider` (`fake`, `openai_compatible`, `none`), `retriever`, `token_budget`, `seed`, `inject_rate`, and for a real model `model`, `base_url`, `api_key_env` |
| `grounding` | `nli_model` (`stub` needs no download), `entail_threshold`, `overlap_threshold`, `nli_premise` (`window` or `chunk`), `nli_window`, `nli_top_premises`, `min_content_words` |
| `bootstrap` | `resamples`, `seed` |

Set `RAG_AUDIT_DEVICE=mps` (or `cuda`) to run the models on a GPU; the tables above use the CPU. Embeddings are cached in `.rag_audit_cache/` (or `$RAG_AUDIT_CACHE`).

To use a real model, start from [configs/openai_compatible.example.yaml](configs/openai_compatible.example.yaml). It sends the packed context to any OpenAI-compatible `/chat/completions` endpoint, including a local server. It is off by default, and the key is read only from the environment variable you name. Real answers have no sentence labels, so the report then shows the checker's flags but cannot score the checker. None of the results above use it.

## How the metrics are defined

- A chunk **retrieves** a gold span when it holds at least half of the span's characters (`hit_fraction`). Each gold span counts once, at the first rank that retrieves it.
- **Recall@k** is the share of a question's gold spans retrieved in the top k. **MRR** is 1 / rank of the first retrieved gold span. **nDCG@10** gives each gold span a gain of 1 at its first rank and divides by the ideal, where the spans take the top ranks.
- **RRF** scores each chunk as the sum over rankings of 1 / (60 + rank). Ties go to the better single rank, then the lower chunk index.
- **Evidence recall** at a budget is the share of gold spans whose every character is inside the packed context. Two halves of a split span that are both in the context count as covered.
- **Latency** is wall time per query, one query at a time, after a warm-up call. Hybrid latency is the sum of its parts, since they are not run in parallel. Reranked latency includes the base retriever.
- **Tokens** are counted with a regex tokenizer (words and punctuation marks). For English prose it is close to BPE counts and it keeps chunk boundaries exact, but it is an approximation.

## Tests

```bash
pip install -e ".[dev]"
ruff check . && ruff format --check .
pytest
```

The 48 tests take about a second and need no model downloads or network. They cover:

- recall@k, MRR, nDCG and RRF against hand-computed cases;
- chunker invariants on the whole shipped corpus: no text lost for any strategy, fixed-window overlap exact to the token, heading chunks under the size cap;
- answer-split and coverage detection;
- bootstrap determinism with a seed, and a one-question difference that must not come out significant;
- the grounding checker on small fixtures with a stub NLI model;
- the fake provider, and the OpenAI-compatible provider against `httpx.MockTransport`;
- a CLI smoke test (`index`, `run`, `compare`, `report`) on a three-article corpus with a hashing embedder.

CI runs the same commands on Python 3.11 and 3.12.

## Limits

- The corpus and questions were written for this repo in one process, and only a sample was checked by hand. Questions lean towards facts stated in a single sentence. See [corpus/fernhill/README.md](corpus/fernhill/README.md).
- With 130 answerable questions the intervals are wide: one question is worth 0.8 points of recall, and many differences in the tables are within noise. Read the intervals before the point estimates.
- A fact stated in two articles is labeled in only one, so retrieving the other counts as a miss.
- LLM latency and cost come from a throughput model with placeholder numbers. Retrieval latency was measured on a shared, busy laptop.
- The fake provider's errors are synthetic. A real model's unsupported sentences are subtler, so the checker's recall here is an upper bound. The reference answers used as supported sentences are assumed to be faithful to their quotes.
- The grounding check judges each sentence against at most four short premises, so a sentence that needs two passages to be true can be flagged.
- The abstention check is a phrase list and will miss abstentions worded differently.
- Hybrid fusion is unweighted RRF. Weighted fusion is not implemented.

## License

MIT. See [LICENSE](LICENSE). The Fernhill corpus is under the same license.
