# Fernhill help center (test corpus)

Fernhill is a made-up project management and time tracking product. This folder is a help center for it, written for this repository so the corpus can be shipped, changed and labeled freely. Any resemblance to a real product is accidental. It is released under the same MIT license as the code.

## What is in it

- `docs/`: 150 articles in five categories of 30 (`billing`, `projects`, `time`, `integrations`, `admin`), about 47,500 words. Each file has front matter (`id`, `title`, `category`) and a Markdown body with `##` sections. Lengths are mixed on purpose: roughly a third are short (80 to 150 words), a third medium, and a third long (400 to 700 words, with procedures, tables and troubleshooting).
- `questions/`: 160 labeled questions, 32 per category: 100 single-passage, 30 multi-passage (two evidence spans from two different articles, both needed) and 30 unanswerable.

A question looks like this:

```json
{"id": "time-q06", "question": "I forgot to stop my timer before going home. Will it run all night?",
 "type": "single",
 "answer": "No. By default timers are stopped automatically after 12 hours and the entry is capped at 12 hours.",
 "evidence": [{"doc_id": "time-auto-stop-overnight-timers",
               "quote": "With **Auto-stop timers** turned on (the default), any timer that has been running for 12 hours is stopped automatically and the entry is cut to 12 hours."}]}
```

`quote` is a verbatim span of the article (one or two sentences). It is the gold passage: the loader finds it in the article and keeps its character offsets, so every chunking strategy is scored against the same span. Its passage id is `<doc id>#<section heading slug>`.

## How it was made

1. A one-page set of shared product facts (plans, prices, limits, roles, retention periods) was fixed first so the five categories would not contradict each other.
2. Each category was written as a batch: the articles first, then the questions against them. The writing brief asked for hard negatives (neighbouring articles with overlapping wording and different numbers, such as exporting timesheets vs reports vs project data), for questions phrased the way a customer types them, about half of them paraphrased away from the article's wording, and for quotes taken from all parts of articles, including deep sections and single list items.
3. Unanswerable questions were written close to covered topics (so retrieval finds related text) and checked by searching the whole corpus for anything that answers them.
4. `scripts/check_corpus.py` checks the format: front matter, unique ids, no dash characters, and that every quote occurs exactly once in its article. `tests/test_corpus.py` repeats the quote check in CI.
5. A random sample of 22 questions was read by hand against the articles. All 22 evidence quotes supported their questions and none of the unanswerable ones in the sample is answered by the corpus. One reference answer (`billing-q08`) adds a detail from the next list item that is not in its quote.

## Limits

- The articles and the questions were written in the same pass, so the questions lean towards facts that are stated in one clear sentence. Real support questions are vaguer and more often depend on account state.
- Questions and quotes were written by the same process, so the labels share its blind spots. Only a sample was checked by hand.
- One quote per evidence item. If the same fact is stated in two articles, retrieving the other one counts as a miss.
- Multi-passage questions only combine articles from the same category.
- 160 questions give wide confidence intervals: one question is 0.8 points of recall on the 130 answerable ones. The report shows paired bootstrap intervals for that reason.
