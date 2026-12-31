# Phase 1: Critical Issues

[Back to the roadmap](README.md)

No finding is rated critical. This phase holds the one that affects the validity of a published comparison.

## FN-01: Raw and dateline scores come from an older article set than the full-cleaning scores

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| scripts/run.py, results/runs.jsonl | Invalid comparison / data versioning | High | P1 | Confirmed | 1 |

**Problem.** Changing `full()` also changed which articles count as repeats, so the articles and every random split changed. Only the full rows were recomputed.

**Evidence.**

- Test sizes in `results/runs.jsonl`: ISOT 7,469 (raw, dateline) against 7,481 (full); McIntire 1,173 against 1,174; ISOT time split 9,484 against 9,506.
- All 75 runs were repeated on the current `cache/articles.pkl`. All full rows are identical to the committed ones (largest difference 0.0). Raw and dateline rows are not: single runs differ by up to 0.126 AUC and 0.299 balanced accuracy.
- Commits `a311913` and `3f6ede3` removed and repeated the full rows only.

- **Files:** `results/runs.jsonl`; `newsrobust/data.py:11-13,41` (deduplication calls `full`); `scripts/run.py:55-60`; `README.md:68-74,93-96,107-109,132-134`
- **Reproduce:** Group `results/runs.jsonl` by `split, test, level` and list the unique `n`. Then run `python -m scripts.run` in a copy without `results/runs.jsonl` and compare.
- **Root cause:** Deduplication depends on the cleaning function, and finished runs are recognised by name only (see FN-09).
- **Current:** Raw and dateline rows: old articles. Full and DistilBERT rows: current articles. `README.md:133-134` says only the full runs needed repeating.
- **Expected:** Every row of a comparison uses the same articles and split.
- **Recommended solution:** Delete the raw and dateline rows by script, rerun them on the current cache, rebuild tables, figure and README, and correct the limitation note.
- **Scientific impact:** Differences between cleaning levels mix the effect of cleaning with a different sample. Main effect after the rerun: words + style on BuzzFeed 0.354 raw, 0.801 full (committed 0.343, 0.801). One claim does change: the future score of raw words + style is 0.964 ± 0.024, not 0.912 ± 0.148, and so no longer below full cleaning (0.939).
- **Technical impact:** Published rows cannot be reproduced from the committed code.
- **Reader impact:** A reviewer who reruns the code gets other numbers than the README.
- **Reason for priority:** The central table compares rows computed on different articles. P1 and not P0 because the rerun shows the main conclusion survives.
- **Dependencies:** FN-09 first, so that it cannot recur
- **Acceptance criteria:** For every `split, test`, all levels have one `n`; a rerun of any run gives the stored values; the README quotes the new values.
- **Required tests:** A test on `results/runs.jsonl` that `n` is equal across levels.

**Checklist**

- [ ] Write the test: A test on `results/runs.jsonl` that `n` is equal across levels.
- [ ] Delete the raw and dateline rows by script, rerun them on the current cache, rebuild tables, figure and README, and correct the limitation note.
- [ ] Verify: For every `split, test`, all levels have one `n`; a rerun of any run gives the stored values; the README quotes the new values.
- [ ] Update the tracker in [README.md](README.md)

