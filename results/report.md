# rag-audit report

Runs: `chunk-premise`, `fixed128-o0`, `fixed128-o16`, `fixed256-o0`, `fixed256-o32`, `fixed512-o64`, `heading-notitle`, `hybrid`, `sentence-3-3`, `sentence-4-3`. Main run (failure stages, grounding): `hybrid`.

Questions: 160 (100 single-passage, 30 multi-passage, 30 unanswerable). Retrieval metrics use the answerable questions only.

## 1. Chunking

| Run | Chunking | Chunks | Mean tokens | Answer-split rate | Questions with a split span | Primary retriever | Recall@5 | Evidence recall in 1024 tokens |
|---|---|---|---|---|---|---|---|---|
| `chunk-premise` | heading (max 256) | 716 | 80.8 | 0.0% | 0 | hybrid-rerank | 90.4% | 91.9% |
| `fixed128-o0` | fixed 128/0 | 531 | 108.8 | 13.1% | 21 | hybrid-rerank | 86.2% | 80.4% |
| `fixed128-o16` | fixed 128/16 | 575 | 112.3 | 4.4% | 7 | hybrid-rerank | 88.8% | 90.0% |
| `fixed256-o0` | fixed 256/0 | 305 | 189.4 | 4.4% | 7 | hybrid-rerank | 88.5% | 83.1% |
| `fixed256-o32` | fixed 256/32 | 310 | 202.9 | 0.0% | 0 | hybrid-rerank | 91.5% | 86.5% |
| `fixed512-o64` | fixed 512/64 | 200 | 304.8 | 0.0% | 0 | hybrid-rerank | 92.7% | 80.8% |
| `heading-notitle` | heading (max 256) | 716 | 80.8 | 0.0% | 0 | hybrid-rerank | 86.2% | 90.4% |
| `hybrid` | heading (max 256) | 716 | 80.8 | 0.0% | 0 | hybrid-rerank | 90.4% | 91.9% |
| `sentence-3-3` | sentence 3/3 | 1280 | 45.1 | 7.5% | 12 | hybrid-rerank | 82.7% | 84.6% |
| `sentence-4-3` | sentence 4/3 | 1230 | 60.2 | 0.0% | 0 | hybrid-rerank | 87.7% | 92.3% |

Answer-split rate: share of gold evidence spans that no single chunk contains whole. Recall@5 favours big chunks (five 300-token chunks hold more text than five 80-token ones), so compare chunkings on evidence recall at an equal budget of 1024 context tokens.

## 2. Retrieval

| Run | Retriever | Recall@1 | Recall@5 | Recall@10 | MRR | nDCG@10 | p50 latency | p95 latency |
|---|---|---|---|---|---|---|---|---|
| `chunk-premise` | `bm25` | 36.9% | 63.8% | 72.7% | 0.549 | 0.568 | 0.7 ms | 1.2 ms |
| `chunk-premise` | `bge-small` | 55.0% | 87.3% | 91.9% | 0.748 | 0.769 | 9.1 ms | 16 ms |
| `chunk-premise` | `hybrid` | 46.2% | 80.0% | 85.4% | 0.673 | 0.696 | 9.9 ms | 16 ms |
| `chunk-premise` | `hybrid-rerank` | 61.5% | 90.4% | 91.9% | 0.806 | 0.813 | 232 ms | 377 ms |
| `fixed128-o0` | `bm25` | 34.2% | 68.8% | 77.3% | 0.549 | 0.578 | 0.5 ms | 0.9 ms |
| `fixed128-o0` | `bge-small` | 48.5% | 80.8% | 90.8% | 0.691 | 0.722 | 6.5 ms | 12 ms |
| `fixed128-o0` | `hybrid` | 47.7% | 82.7% | 85.8% | 0.683 | 0.702 | 7.1 ms | 12 ms |
| `fixed128-o0` | `hybrid-rerank` | 61.9% | 86.2% | 92.7% | 0.795 | 0.809 | 187 ms | 304 ms |
| `fixed128-o16` | `bm25` | 36.5% | 66.5% | 78.8% | 0.560 | 0.594 | 0.5 ms | 0.9 ms |
| `fixed128-o16` | `bge-small` | 53.1% | 83.5% | 91.5% | 0.716 | 0.748 | 7.3 ms | 17 ms |
| `fixed128-o16` | `hybrid` | 54.2% | 81.2% | 86.5% | 0.721 | 0.733 | 8.0 ms | 18 ms |
| `fixed128-o16` | `hybrid-rerank` | 64.6% | 88.8% | 91.9% | 0.816 | 0.824 | 180 ms | 282 ms |
| `fixed256-o0` | `bm25` | 45.8% | 76.5% | 84.6% | 0.656 | 0.681 | 0.3 ms | 0.6 ms |
| `fixed256-o0` | `bge-small` | 51.9% | 85.8% | 95.0% | 0.726 | 0.763 | 6.3 ms | 11 ms |
| `fixed256-o0` | `hybrid` | 59.2% | 89.6% | 93.1% | 0.781 | 0.799 | 6.6 ms | 11 ms |
| `fixed256-o0` | `hybrid-rerank` | 63.8% | 88.5% | 93.1% | 0.813 | 0.818 | 365 ms | 468 ms |
| `fixed256-o32` | `bm25` | 45.4% | 75.8% | 83.8% | 0.646 | 0.672 | 0.3 ms | 0.6 ms |
| `fixed256-o32` | `bge-small` | 57.3% | 84.6% | 93.8% | 0.763 | 0.783 | 7.6 ms | 17 ms |
| `fixed256-o32` | `hybrid` | 56.9% | 87.7% | 93.1% | 0.763 | 0.785 | 8.1 ms | 17 ms |
| `fixed256-o32` | `hybrid-rerank` | 65.8% | 91.5% | 94.2% | 0.817 | 0.833 | 357 ms | 479 ms |
| `fixed512-o64` | `bm25` | 46.9% | 80.4% | 90.8% | 0.661 | 0.706 | 0.2 ms | 0.4 ms |
| `fixed512-o64` | `bge-small` | 61.9% | 89.6% | 95.4% | 0.799 | 0.818 | 7.0 ms | 14 ms |
| `fixed512-o64` | `hybrid` | 61.9% | 91.2% | 94.6% | 0.809 | 0.829 | 7.4 ms | 15 ms |
| `fixed512-o64` | `hybrid-rerank` | 67.3% | 92.7% | 96.9% | 0.841 | 0.858 | 560 ms | 650 ms |
| `heading-notitle` | `bm25` | 35.4% | 60.0% | 71.5% | 0.524 | 0.547 | 0.7 ms | 1.1 ms |
| `heading-notitle` | `bge-small` | 51.2% | 82.3% | 91.2% | 0.710 | 0.740 | 6.8 ms | 13 ms |
| `heading-notitle` | `hybrid` | 43.5% | 78.5% | 84.6% | 0.645 | 0.670 | 7.6 ms | 14 ms |
| `heading-notitle` | `hybrid-rerank` | 59.2% | 86.2% | 90.4% | 0.770 | 0.781 | 235 ms | 439 ms |
| `hybrid` | `bm25` | 36.9% | 63.8% | 72.7% | 0.549 | 0.568 | 0.7 ms | 1.3 ms |
| `hybrid` | `minilm` | 46.9% | 84.6% | 93.1% | 0.700 | 0.735 | 2.9 ms | 4.0 ms |
| `hybrid` | `bge-small` | 55.0% | 87.3% | 91.9% | 0.748 | 0.769 | 5.4 ms | 6.7 ms |
| `hybrid` | `hybrid` | 46.2% | 80.0% | 85.4% | 0.673 | 0.696 | 6.2 ms | 8.0 ms |
| `hybrid` | `bge-rerank` | 61.2% | 90.0% | 91.9% | 0.799 | 0.811 | 236 ms | 391 ms |
| `hybrid` | `hybrid-rerank` | 61.5% | 90.4% | 91.9% | 0.806 | 0.813 | 228 ms | 363 ms |
| `sentence-3-3` | `bm25` | 28.1% | 54.6% | 66.5% | 0.443 | 0.473 | 1.2 ms | 2.7 ms |
| `sentence-3-3` | `bge-small` | 46.2% | 81.9% | 88.8% | 0.684 | 0.710 | 14 ms | 22 ms |
| `sentence-3-3` | `hybrid` | 41.2% | 72.7% | 82.3% | 0.612 | 0.637 | 15 ms | 23 ms |
| `sentence-3-3` | `hybrid-rerank` | 56.2% | 82.7% | 89.2% | 0.747 | 0.760 | 222 ms | 305 ms |
| `sentence-4-3` | `bm25` | 29.6% | 60.0% | 73.1% | 0.486 | 0.520 | 1.1 ms | 2.4 ms |
| `sentence-4-3` | `bge-small` | 51.9% | 81.9% | 90.0% | 0.726 | 0.735 | 16 ms | 23 ms |
| `sentence-4-3` | `hybrid` | 44.6% | 75.4% | 81.2% | 0.650 | 0.660 | 17 ms | 24 ms |
| `sentence-4-3` | `hybrid-rerank` | 59.6% | 87.7% | 91.9% | 0.789 | 0.798 | 243 ms | 326 ms |

Differences against each run's baseline, paired bootstrap 95% CI over questions (sig. = the interval excludes 0):

| Run | Comparison | Recall@5 diff | MRR diff |
|---|---|---|---|
| `chunk-premise` | `bge-small` vs `bm25` | +23.5 pts [+15.4, +31.9] (sig.) | +0.199 [+0.127, +0.271] (sig.) |
| `chunk-premise` | `hybrid` vs `bm25` | +16.2 pts [+10.0, +22.7] (sig.) | +0.124 [+0.085, +0.164] (sig.) |
| `chunk-premise` | `hybrid-rerank` vs `bm25` | +26.5 pts [+19.6, +33.9] (sig.) | +0.257 [+0.192, +0.321] (sig.) |
| `fixed128-o0` | `bge-small` vs `bm25` | +11.9 pts [+5.0, +19.2] (sig.) | +0.141 [+0.073, +0.214] (sig.) |
| `fixed128-o0` | `hybrid` vs `bm25` | +13.9 pts [+7.7, +20.8] (sig.) | +0.134 [+0.083, +0.188] (sig.) |
| `fixed128-o0` | `hybrid-rerank` vs `bm25` | +17.3 pts [+10.8, +24.2] (sig.) | +0.245 [+0.182, +0.311] (sig.) |
| `fixed128-o16` | `bge-small` vs `bm25` | +16.9 pts [+9.6, +25.4] (sig.) | +0.156 [+0.086, +0.227] (sig.) |
| `fixed128-o16` | `hybrid` vs `bm25` | +14.6 pts [+8.5, +21.5] (sig.) | +0.161 [+0.107, +0.217] (sig.) |
| `fixed128-o16` | `hybrid-rerank` vs `bm25` | +22.3 pts [+15.4, +29.6] (sig.) | +0.256 [+0.190, +0.321] (sig.) |
| `fixed256-o0` | `bge-small` vs `bm25` | +9.2 pts [+1.5, +17.3] (sig.) | +0.070 [-0.009, +0.147] |
| `fixed256-o0` | `hybrid` vs `bm25` | +13.1 pts [+7.3, +19.6] (sig.) | +0.125 [+0.072, +0.178] (sig.) |
| `fixed256-o0` | `hybrid-rerank` vs `bm25` | +11.9 pts [+5.8, +18.5] (sig.) | +0.157 [+0.093, +0.225] (sig.) |
| `fixed256-o32` | `bge-small` vs `bm25` | +8.8 pts [+0.8, +17.3] (sig.) | +0.117 [+0.038, +0.193] (sig.) |
| `fixed256-o32` | `hybrid` vs `bm25` | +11.9 pts [+6.2, +18.1] (sig.) | +0.117 [+0.067, +0.170] (sig.) |
| `fixed256-o32` | `hybrid-rerank` vs `bm25` | +15.8 pts [+9.6, +22.3] (sig.) | +0.171 [+0.107, +0.236] (sig.) |
| `fixed512-o64` | `bge-small` vs `bm25` | +9.2 pts [+1.9, +16.5] (sig.) | +0.138 [+0.065, +0.212] (sig.) |
| `fixed512-o64` | `hybrid` vs `bm25` | +10.8 pts [+5.0, +16.9] (sig.) | +0.149 [+0.100, +0.203] (sig.) |
| `fixed512-o64` | `hybrid-rerank` vs `bm25` | +12.3 pts [+6.2, +18.9] (sig.) | +0.180 [+0.122, +0.243] (sig.) |
| `heading-notitle` | `bge-small` vs `bm25` | +22.3 pts [+13.5, +30.8] (sig.) | +0.186 [+0.117, +0.256] (sig.) |
| `heading-notitle` | `hybrid` vs `bm25` | +18.5 pts [+11.9, +25.0] (sig.) | +0.121 [+0.085, +0.159] (sig.) |
| `heading-notitle` | `hybrid-rerank` vs `bm25` | +26.2 pts [+18.5, +33.9] (sig.) | +0.246 [+0.183, +0.310] (sig.) |
| `hybrid` | `minilm` vs `bm25` | +20.8 pts [+13.5, +28.5] (sig.) | +0.151 [+0.076, +0.223] (sig.) |
| `hybrid` | `bge-small` vs `bm25` | +23.5 pts [+15.4, +31.9] (sig.) | +0.199 [+0.127, +0.271] (sig.) |
| `hybrid` | `hybrid` vs `bm25` | +16.2 pts [+10.0, +22.7] (sig.) | +0.124 [+0.085, +0.164] (sig.) |
| `hybrid` | `bge-rerank` vs `bm25` | +26.2 pts [+18.9, +33.9] (sig.) | +0.250 [+0.186, +0.314] (sig.) |
| `hybrid` | `hybrid-rerank` vs `bm25` | +26.5 pts [+19.6, +33.9] (sig.) | +0.257 [+0.192, +0.321] (sig.) |
| `sentence-3-3` | `bge-small` vs `bm25` | +27.3 pts [+19.6, +36.1] (sig.) | +0.241 [+0.168, +0.315] (sig.) |
| `sentence-3-3` | `hybrid` vs `bm25` | +18.1 pts [+11.5, +25.4] (sig.) | +0.169 [+0.123, +0.217] (sig.) |
| `sentence-3-3` | `hybrid-rerank` vs `bm25` | +28.1 pts [+21.1, +36.1] (sig.) | +0.304 [+0.236, +0.373] (sig.) |
| `sentence-4-3` | `bge-small` vs `bm25` | +21.9 pts [+15.0, +29.6] (sig.) | +0.240 [+0.169, +0.307] (sig.) |
| `sentence-4-3` | `hybrid` vs `bm25` | +15.4 pts [+9.2, +21.5] (sig.) | +0.165 [+0.123, +0.208] (sig.) |
| `sentence-4-3` | `hybrid-rerank` vs `bm25` | +27.7 pts [+20.4, +35.4] (sig.) | +0.303 [+0.236, +0.364] (sig.) |

By question type (`hybrid`):

| Retriever | Single recall@5 | Multi recall@5 | Multi recall@10 |
|---|---|---|---|
| `bm25` | 66.0% | 56.7% | 68.3% |
| `minilm` | 91.0% | 63.3% | 83.3% |
| `bge-small` | 92.0% | 71.7% | 81.7% |
| `hybrid` | 82.0% | 73.3% | 83.3% |
| `bge-rerank` | 93.0% | 80.0% | 85.0% |
| `hybrid-rerank` | 93.0% | 81.7% | 85.0% |

## 3. Context budget

Evidence recall in the context sent (mean tokens actually used), `hybrid`:

| Token budget | `bm25` | `minilm` | `bge-small` | `hybrid` | `bge-rerank` | `hybrid-rerank` |
|---|---|---|---|---|---|---|
| 128 | 23.8% (66) | 32.7% (71) | 36.2% (67) | 30.0% (64) | 37.3% (62) | 37.7% (61) |
| 256 | 50.8% (201) | 63.8% (203) | 69.2% (197) | 61.5% (201) | 76.9% (204) | 77.3% (204) |
| 512 | 63.5% (453) | 84.6% (454) | 83.8% (454) | 79.2% (456) | 90.0% (451) | 89.6% (452) |
| 1024 | 71.5% (972) | 93.1% (968) | 93.1% (963) | 85.0% (967) | 91.9% (962) | 91.9% (963) |
| 2048 | 85.4% (1995) | 94.6% (1997) | 94.6% (1990) | 93.8% (1991) | 94.2% (1990) | 94.2% (1986) |
| 4096 | 86.9% (4032) | 97.7% (4037) | 97.3% (4035) | 96.5% (4039) | 97.3% (4035) | 96.5% (4039) |
| 8192 | 86.9% (5067) | 98.8% (4772) | 98.1% (4967) | 96.9% (4958) | 98.1% (4967) | 96.9% (4958) |

Knee of each curve (Kneedle on a log2 budget axis): `bm25` 2048, `minilm` 512, `bge-small` 512, `hybrid` 512, `bge-rerank` 512, `hybrid-rerank` 512.

**Estimated** end-to-end latency and cost. Retrieval latency is measured; the model stage is a throughput model: 400 ms overhead, 1500 prompt tokens/s, 60 output tokens/s, 120 output tokens, prices 1.0 / 4.0 per 1M tokens in / out. These are placeholders set in the config, not measurements of any model.

| Latency budget | Best config | Token budget | Evidence recall | Est. latency | Est. cost / 1k queries |
|---|---|---|---|---|---|
| 3,000 ms | `hybrid` / `hybrid-rerank` | 512 | 89.6% | 2,994 ms | 1.029 |
| 3,500 ms | `hybrid` / `bge-small` | 1024 | 93.1% | 3,112 ms | 1.539 |
| 4,000 ms | `hybrid` / `bge-small` | 2048 | 94.6% | 3,796 ms | 2.566 |
| 6,000 ms | `hybrid` / `minilm` | 8192 | 98.8% | 5,648 ms | 5.348 |

## 4. Grounding check

Answers from the fake provider over `hybrid-rerank` context (1024 tokens), with known labels per sentence. Positive class = unsupported sentence.

| Run | NLI premise | Rule | TP | FP | FN | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|---|
| `chunk-premise` | chunk | combined | 65 | 30 | 3 | 68.4% | 95.6% | 0.80 |
| `chunk-premise` | chunk | nli_only | 68 | 84 | 0 | 44.7% | 100.0% | 0.62 |
| `chunk-premise` | chunk | overlap_only | 65 | 44 | 3 | 59.6% | 95.6% | 0.73 |
| `hybrid` | window | combined | 61 | 16 | 7 | 79.2% | 89.7% | 0.84 |
| `hybrid` | window | nli_only | 64 | 27 | 4 | 70.3% | 94.1% | 0.81 |
| `hybrid` | window | overlap_only | 65 | 44 | 3 | 59.6% | 95.6% | 0.73 |

Recall by kind of unsupported sentence, and false-flag rate on supported ones (`hybrid`):

| Sentences | n | combined | nli_only | overlap_only |
|---|---|---|---|---|
| unsupported: fabricated | 32 | 90.6% | 90.6% | 100.0% |
| unsupported: number_swap | 12 | 75.0% | 100.0% | 75.0% |
| unsupported: off_topic | 24 | 95.8% | 95.8% | 100.0% |
| supported: copied (flagged) |  | 0.0% | 0.0% | 0.0% |
| supported: reference (flagged) |  | 12.2% | 20.6% | 33.6% |

Unanswerable questions: 30. The fake provider answered 10 of them anyway; the abstention check flagged 10, of which 10 were correct.

## 5. Where questions fail

`hybrid`, answers built from `hybrid-rerank`:

| Stage | Questions |
|---|---|
| retrieval | 6 |
| chunking | 0 |
| ranking | 9 |
| generation | 73 |
| ok | 72 |

- retrieval: a gold span is not in the top results at all
- chunking: a gold span is split across chunks and the context lacks part of it
- ranking: the gold span was retrieved but ranked below what fit in the token budget
- generation: the context had the evidence but the answer had a flagged sentence, abstained, or answered an unanswerable question

With the fake provider the generation count is not a finding: it is the injected errors plus the checker's false flags. The retrieval, chunking and ranking counts do not depend on the answers.

Worst 10 questions:

| Question | Text | Stage | Detail | Outranked by |
|---|---|---|---|---|
| billing-q16 | Can our bookkeeper and a couple of other people get copies of every invoice? | retrieval | billing-change-billing-contact#update-the-contact not in top 50 | billing-invoices-receipts::1, billing-faq-troubleshooting::8 |
| billing-q23 | If we get our annual plan refunded, how many people can keep using the workspace afterwards? | retrieval | billing-free-plan-limits#what-free-includes not in top 50 | billing-refunds::0, billing-cancel-subscription::2 |
| integrations-q06 | Can a client who isn't in our workspace see a board I embedded on our portal? | retrieval | integrations-embedding-views#get-the-embed-code not in top 50 | billing-roles-permissions::0, projects-permissions-and-private-projects::5 |
| integrations-q23 | For a nightly sync, how do I only pull tasks changed since last run, and what's the most I can get per request? | retrieval | integrations-api-pagination#page-size not in top 50 | integrations-google-calendar::2, integrations-github::3 |
| integrations-q24 | Which API failures should my client retry automatically, and how do I stop a retried create call from making a duplicate? | retrieval | integrations-idempotency-keys#how-to-use-them not in top 50 | integrations-webhook-retries::1, integrations-api-rate-limits::3 |
| time-q23 | How do I get a profit column in the summary report? | retrieval | time-cost-rates#set-a-cost-rate not in top 50 | time-cost-rates::2, time-detailed-report::4 |
| time-q22 | We raised a rate and want old work repriced, but some of it is on invoices we already sent. Will those change, and how would I fix them? | ranking | time-edit-delete-entries#when-an-entry-can-no-longer-be-changed at rank 43, context held 8 chunks | time-billable-vs-non-billable::0, billing-taxes-vat::3 |
| integrations-q25 | Can I add tasks with /fernhill before connecting my accounts, and how long do I have to click the connect button? | ranking | integrations-slack-commands#slack-slash-commands at rank 42, context held 9 chunks | integrations-outlook-calendar::1, integrations-google-calendar::1 |
| admin-q25 | I tried switching my login to my work address but it says the address is already taken. How do I fix that and what carries over? | ranking | admin-merge-duplicate-accounts#how-to-merge at rank 33, context held 8 chunks | admin-change-email-address::1, billing-workspace-settings::2 |
| admin-q13 | If I close my Fernhill account, is there a window to change my mind? | ranking | admin-gdpr-requests-and-account-deletion#delete-your-account at rank 25, context held 10 chunks | billing-delete-workspace::5, admin-change-email-address::2 |
