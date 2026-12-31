# Comprehensive Audit

Audited version: commit `699cfa5`, 31 December 2026. No source code, data or result file was changed.
This report describes that version and is not updated. Progress since then is in [`docs/app-issues/`](../app-issues/README.md).

## A. Executive summary
**Purpose.** The project asks how much of a fake-news detector's accuracy survives when marks of the source
are removed and when it is tested on another corpus. It is a research pipeline of Python scripts. It has no
application, API, retrieval system or text generation.

**Verdict: sound design and correct core code, but revise the published results before citing them.**

- **What holds.** The central finding survives a full rerun: words + style trained on raw ISOT reaches an AUC
  of 1.000 at home and 0.354 on BuzzFeed; full cleaning raises the latter to 0.801 (change +0.448, 95% interval
  0.341 to 0.551).
- **What is wrong.** Raw and dateline rows were computed on an older article set (FN-01). One headline names the
  wrong cause (FN-02). Cases where cleaning hurts are not discussed (FN-07). The report fails after a clean
  install (FN-13).
- **Severity.** 2 high, 10 medium, 2 low, none critical.

| Readiness | Assessment |
|---|---|
| Research portfolio | Ready after the P1 issues |
| Paper submission | Not ready: intervals, matched baseline and related work are missing |
| Real-world use | Not suitable, as the README states: labels are per publisher, not per claim |

**Not verified:** ten of the twelve DistilBERT runs were not repeated (section E); label quality of the articles;
statements that need outside literature; behaviour on other hardware.

## B. Architecture and execution maps

| Path | Role |
|---|---|
| `newsrobust/clean.py` | Three cleaning levels and the disguise |
| `newsrobust/data.py` | Loading, deduplication, random and time split |
| `newsrobust/features.py` | 14 style features |
| `newsrobust/models.py` | Four small models and the metrics |
| `scripts/` | `audit`, `prepare`, `shortcuts`, `run`, `bert`, `report` |
| `tests/test_data.py` | Nine tests of cleaning, splits and features |
| `results/` | Raw runs, tables and figures |

```mermaid
flowchart LR
  K[Kaggle files] --> L[data.load]
  L --> A[scripts.audit] --> AJ[audit.json]
  L --> R[remove_repeats] --> P[scripts.prepare] --> C[(cache/articles.pkl)]
  CL[clean.full] -. defines repeats .-> R
  CL --> P
  C --> S[scripts.shortcuts] --> SJ[shortcuts.json]
  C --> RUN[scripts.run] --> RJ[runs.jsonl]
  C --> B[scripts.bert] --> BJ[bert.jsonl]
  W[DistilBERT weights] --> B
  RJ --> REP[scripts.report]
  BJ --> REP
  AJ --> REP
  REP --> T[tables.md, figures]
  T -. copied by hand .-> RM[README]
  SJ -. copied by hand .-> RM
```

The dotted edges are the weak points: a change in cleaning changes the data (FN-01), and README numbers are
copied by hand (FN-03).

```mermaid
flowchart LR
  T[Training part 60%] --> V[Fit TF-IDF and models]
  VA[Validation 20%] --> SEL[Early stopping, choice of C]
  V --> SEL --> E[Score test 20% of each corpus]
  BZ[All BuzzFeed articles] --> E
  E --> DG[ISOT fakes, disguised]
```

External dependencies: Kaggle for data and weights; pandas, scikit-learn, XGBoost, PyTorch, Transformers.

## C. Scientific validity assessment

| Question | Assessment |
|---|---|
| Do the objectives match the implementation? | Yes. All six design questions are implemented. The design commit (`f130b06`) precedes the first scores (`4862518`). |
| Is the method appropriate? | Yes, with a missing ablation of the disguise (FN-02) and a threshold confound (FN-10). |
| Is the data used validly? | Mostly. Vocabulary is fitted on training text only, settings use validation data only, and exact repeats are removed. Problems: FN-01, FN-04, FN-06. |
| Are the metrics correct? | Yes. An independent AUC agrees to 1.1e-7 over all 1,020 rows. |
| Are baselines fair? | Among the four small models, yes. Not for DistilBERT (FN-11). |
| Are results reproducible? | Full-cleaning rows and the repeated DistilBERT runs: exactly. Raw and dateline rows: no (FN-01). |
| Do the results support the conclusions? | The main one, yes. FN-02, FN-07 and the time-split answer (FN-10) need rewording. |

Checked and found correct: fake labels of ISOT match WELFake label 1, so the described labels are indeed reversed;
the two PolitiFact files are identical; no style feature is NaN or infinite; the time split never trains on the future;
encoder weights are checked when loaded; `safetensors` is used instead of a pickle; no secrets are in the repository;
no article text is redistributed.

### Rerun against committed values (trained on ISOT, AUC)
| Model | Cleaning | Corpus | Committed | Rerun |
|---|---|---|---|---|
| Words | raw | McIntire | 0.711 ± 0.010 | 0.690 ± 0.009 |
| Words | raw | WELFake remainder | 0.786 ± 0.008 | 0.788 ± 0.012 |
| Words | raw | BuzzFeed | 0.776 ± 0.004 | 0.780 ± 0.002 |
| Words + style | raw | McIntire | 0.448 ± 0.024 | 0.442 ± 0.028 |
| Words + style | raw | WELFake remainder | 0.584 ± 0.013 | 0.554 ± 0.029 |
| Words + style | raw | BuzzFeed | 0.343 ± 0.008 | 0.354 ± 0.026 |
| Words + style | dateline removed | McIntire | 0.530 ± 0.016 | 0.519 ± 0.011 |
| Words + style | dateline removed | WELFake remainder | 0.767 ± 0.019 | 0.774 ± 0.013 |
| Words + style | dateline removed | BuzzFeed | 0.506 ± 0.015 | 0.501 ± 0.015 |
| All small models | full | all | identical | identical |

### Parts of the audit brief that do not apply
Retrieval, indexing, grounding, citations, prompts, generation, hallucination, abstention, LLM judges, user
interface, API security and patient data: the project has none of these. No metric is reported for them.
Interpretability is limited to a list of the strongest word weights of a linear model. These describe the model
and are not presented as causes; no further explanation method is used.

## D. Detailed findings

### FN-01: Raw and dateline scores come from an older article set than the full-cleaning scores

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

### FN-02: The headline "It learned punctuation" is not what the raw disguise result shows

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| README, disguise experiment | Unsupported claim / missing ablation | High | P1 | Confirmed | 4 |

**Problem.** The disguise changes two things at once, and the README credits the fall from 100% to 0% to punctuation. For the raw model the dateline alone causes all of it.

**Evidence.**

Ablation on the rerun (words + style, trained on ISOT, five seeds, share of ISOT fakes caught):

| Cleaning | Published | Dateline only | Punctuation only | Both |
|---|---|---|---|---|
| raw | 1.000 | **0.000** | 0.927 | 0.000 |
| dateline removed | 0.993 | 0.993 | **0.599** | 0.599 |
| full | 0.970 | 0.970 | 0.970 | 0.970 |

- **Files:** `README.md:9-10`; `newsrobust/clean.py:36-40`; `scripts/run.py:39-41`
- **Reproduce:** Split `disguise()` into its dateline part and its punctuation part and score each with the trained models.
- **Root cause:** No ablation of the two parts of the disguise.
- **Current:** "It learned punctuation", supported by the raw 0% result.
- **Expected:** "It learned the Reuters dateline; once that is removed, it leans on punctuation."
- **Recommended solution:** Add both single-part disguises to `scripts/run.py` and `scripts/bert.py`, report them, and reword the headline.
- **Scientific impact:** The mechanism is misattributed. The punctuation effect is real, but belongs to the dateline-removed model.
- **Technical impact:** Two more scores per run.
- **Reader impact:** Easily challenged in a review or interview.
- **Reason for priority:** It is a headline conclusion and the ablation contradicts its explanation.
- **Dependencies:** FN-01
- **Acceptance criteria:** The table shows both parts separately and the headline matches it.
- **Required tests:** The two parts composed equal `disguise()`; each leaves the other mark untouched.

### FN-03: Published data counts and rule scores are stale

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| results/shortcuts.json, README | Result provenance | Medium | P2 | Confirmed | 2 |

**Problem.** Three places in the README and one results file predate the last data preparation.

**Evidence.**

| Quantity | README | Current data |
|---|---|---|
| ISOT real / fake | 20,706 / 16,641 | 20,765 / 16,642 |
| McIntire | 2,926 / 2,942 | 2,927 / 2,945 |
| WELFake remainder | 10,387 / 6,730 | 10,383 / 6,729 |
| Dateline rule, balanced accuracy | 0.996 | 0.995 (0.9948) |

`results/corpora.json` already holds the current counts. `results/shortcuts.json` was not regenerated after the cleaning fix (0.9963 stored, 0.9948 now). `README.md:110` says ± 0.001 where `results/tables.md:239` says ± 0.002.

- **Files:** `README.md:27-28,110` and the table under "Data"; `results/shortcuts.json`; `results/corpora.json`; `results/tables.md:239`
- **Reproduce:** Compare the README table with `results/corpora.json`; run `python -m scripts.shortcuts` in a copy and compare.
- **Root cause:** README numbers are typed by hand and no step detects outdated files.
- **Current:** README, `corpora.json` and `shortcuts.json` disagree.
- **Expected:** All agree with one data version.
- **Recommended solution:** Rerun `scripts.shortcuts`, correct the README, and add a script that checks README numbers against `results/`.
- **Scientific impact:** Negligible effect on conclusions.
- **Technical impact:** Undetected drift.
- **Reader impact:** Visible inconsistency for careful readers.
- **Reason for priority:** Small numerical errors, but they break the rule that every number comes from the current results.
- **Dependencies:** FN-01
- **Acceptance criteria:** The check script reports no mismatch.
- **Required tests:** Run the check as a test.

### FN-04: BuzzFeed is described as sharing no source, but some publishers overlap

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| Corpora, README | Test-set independence | Medium | P2 | Confirmed | 2 |

**Problem.** "Shares no source by design" is wrong at publisher level when the WELFake remainder is used for training.

**Evidence.**

- At least 17 of the 165 BuzzFeed articles (13 fake, 4 real) come from sites in the BS Detector crawl, the source of 99% of the WELFake remainder's fake articles. Shortened links in `source` can hide more.
- About 6% of the raw BuzzFeed articles match a WELFake text by their first 200 letters. Deduplication keeps them in BuzzFeed only: after it no pair has a cosine above 0.8. The description of WELFake names BuzzFeed Political as one of its sources.

- **Files:** `README.md:34-36,121-122`; `scripts/audit.py:13-31`
- **Reproduce:** Compare the domain in `source` of the BuzzFeed rows with `site_url` in `data/bsd/fake.csv`.
- **Root cause:** The audit checked identical texts of ISOT and McIntire only, not BuzzFeed and not publishers.
- **Current:** Claimed fully independent.
- **Expected:** Overlap stated, and a score without the shared sites given.
- **Recommended solution:** Add the overlap to `scripts/audit.py`, correct the sentence, and report BuzzFeed also without the 17 articles.
- **Scientific impact:** The remaining 148 articles make a cleaner but smaller test. The effect on the scores was not measured.
- **Technical impact:** Small.
- **Reader impact:** Credibility of the transfer claim.
- **Reason for priority:** BuzzFeed is the only corpus presented as independent.
- **Dependencies:** FN-01
- **Acceptance criteria:** Overlap is in `results/audit.json` and in the README.
- **Required tests:** A test for domain normalisation (scheme, www, trailing slash).

### FN-05: The WELFake remainder has a near-perfect spacing shortcut that the README omits

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| results/shortcuts.json, README | Dataset artefact | Medium | P2 | Confirmed | 2 |

**Problem.** Readers cannot tell that the second training corpus is also separable by layout.

**Evidence.**

Double spaces occur in 99.4% of its real articles and 11.4% of its fake ones: a one-line rule with balanced accuracy 0.940. The value is in `results/shortcuts.json`, but the README describes only the ISOT marks.

- **Files:** `results/shortcuts.json` (welfake_rest, double space); `README.md:23-38`; `newsrobust/features.py:22`
- **Reproduce:** `python -m scripts.shortcuts`
- **Root cause:** Finding was computed but not reported.
- **Current:** Not mentioned.
- **Expected:** Listed among the audit findings.
- **Recommended solution:** Add it to the README audit section, and note that full cleaning removes it.
- **Scientific impact:** Explains the raw home scores near 1.0 on this corpus.
- **Technical impact:** None.
- **Reader impact:** Strengthens the project's own argument.
- **Reason for priority:** It is a training corpus of the project and has the same flaw the project warns about.
- **Dependencies:** FN-03
- **Acceptance criteria:** README lists the rule with its current value.
- **Required tests:** Covered by the README number check of FN-03.

### FN-06: Near-duplicates survive the first-30-words rule

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| newsrobust/data.py | Leakage between splits | Low | P3 | Confirmed | 2 |

**Problem.** Copies with a changed opening are not recognised.

**Evidence.**

- Test articles with a training article at TF-IDF cosine above 0.8 (seed 0): ISOT 0.9%, McIntire 2.8% (5.6% of fakes), WELFake remainder 3.2% (8.3% of fakes).
- 486 of 5,872 McIntire articles have a match above 0.7 in ISOT or the WELFake remainder; 98% of them are fake.
- Without those 486, the gain from the second source on McIntire is 0.151 instead of 0.155 (words, full cleaning).

- **Files:** `newsrobust/data.py:11-13,36-45`
- **Reproduce:** TF-IDF cosine between test and training articles after full cleaning.
- **Root cause:** The key is the exact first 30 cleaned words.
- **Current:** Exact match of the opening.
- **Expected:** Near-duplicates kept in one split, or their share reported.
- **Recommended solution:** Report the share and the gain without them. Group splitting is optional, since the effect is small.
- **Scientific impact:** Slightly inflated home scores on McIntire and WELFake.
- **Technical impact:** Similarity search takes about a minute.
- **Reader impact:** Low.
- **Reason for priority:** Measured, and the effect on the reported gain is small.
- **Dependencies:** FN-01
- **Acceptance criteria:** Share and sensitivity result are in `results/`.
- **Required tests:** A copy with one inserted sentence at the start is found.

### FN-07: Cases where cleaning does not help or hurts are not reported

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| README | Selective reporting | Medium | P1 | Confirmed | 4 |

**Problem.** "Thorough cleaning helps" holds for words + style trained on ISOT. Runs trained on McIntire or the WELFake remainder alone are in the tables but never discussed.

**Evidence.**

Paired bootstrap over articles on the rerun (AUC, raw to full, 95% interval of the change):

| Trained on | Model | Tested on | Raw | Full | Change |
|---|---|---|---|---|---|
| ISOT | words + style | McIntire | 0.442 | 0.647 | +0.205 [0.141, 0.260] |
| ISOT | words + style | WELFake remainder | 0.554 | 0.742 | +0.188 [0.135, 0.261] |
| ISOT | words + style | BuzzFeed | 0.354 | 0.801 | +0.448 [0.341, 0.551] |
| ISOT | words | McIntire | 0.690 | 0.681 | -0.009 [-0.044, 0.021] |
| ISOT | words | WELFake remainder | 0.788 | 0.741 | **-0.047 [-0.065, -0.031]** |
| ISOT | words | BuzzFeed | 0.780 | 0.805 | +0.026 [-0.023, 0.077] |
| McIntire | words + style | BuzzFeed | 0.813 | 0.742 | **-0.071 [-0.126, -0.012]** |
| WELFake remainder | words + style | BuzzFeed | 0.560 | 0.677 | +0.117 [0.029, 0.203] |

The intervals are not corrected for multiple comparisons.

- **Files:** `README.md:13-15,86`; `results/tables.md` (rows trained on McIntire and WELFake remainder)
- **Reproduce:** Compare raw and full rows in `results/tables.md` for `mcintire`.
- **Root cause:** The README discusses ISOT-trained models only.
- **Current:** A general headline.
- **Expected:** The claim is limited to the cases where it holds.
- **Recommended solution:** Reword the headline, add a table for the other training corpora, and replace "no clear difference" for words on the WELFake remainder.
- **Scientific impact:** Cleaning removes shortcuts, but also useful signal; the net effect depends on the corpus and the model.
- **Technical impact:** None.
- **Reader impact:** A more credible and more interesting result.
- **Reason for priority:** It limits a headline claim and the project promises to report negative results.
- **Dependencies:** FN-01, FN-08
- **Acceptance criteria:** Every training corpus appears in the README with its raw-to-full change.
- **Required tests:** Covered by the README number check of FN-03.

### FN-08: Spread over seeds is shown where uncertainty over articles is needed

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| scripts/report.py | Statistical reliability | Medium | P2 | Confirmed | 4 |

**Problem.** ± 0.010 can be read as the precision of the estimate.

**Evidence.**

Words + style, full cleaning, BuzzFeed: README 0.801 ± 0.010; bootstrap over its 165 articles gives a 95% interval of 0.742 to 0.867. BuzzFeed is the same test set in every seed. Words on the time split has a spread of 0.000, because nothing varies. No comparison in the README has an interval or test.

- **Files:** `scripts/report.py:19-20`; `scripts/run.py:34-35`; `README.md:19,137`
- **Reproduce:** Class-stratified bootstrap of the BuzzFeed articles with the saved predictions of a rerun.
- **Root cause:** Predictions are not stored (FN-09), so only seed statistics are available.
- **Current:** Mean ± standard deviation over seeds.
- **Expected:** Also a 95% interval over articles, paired for comparisons.
- **Recommended solution:** Store predictions and add bootstrap intervals to the tables and the figure.
- **Scientific impact:** DistilBERT raw against full on BuzzFeed (0.709 and 0.685 on 160 articles) should not be interpreted without one.
- **Technical impact:** Minutes of extra time.
- **Reader impact:** Expected by scientific reviewers.
- **Reason for priority:** It understates uncertainty most on the key test corpus, though the limitation is partly disclosed.
- **Dependencies:** FN-09
- **Acceptance criteria:** Each README comparison has an interval.
- **Required tests:** Bootstrap on data with a known AUC covers it.

### FN-09: Finished runs are skipped without checking data or code version; no predictions are kept

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| scripts/run.py, scripts/bert.py | Experiment management | Medium | P1 | Confirmed | 5 |

**Problem.** Old and new results mix silently.

**Evidence.**

The key of a finished run is `(train, split, level, seed)`, for DistilBERT `(train, level, seed)`. Rows hold no data hash, commit, library version or time. `--n-train` and `--n-test` are not part of the DistilBERT key, so a run with another size is skipped as finished.

- **Files:** `scripts/run.py:55-60`; `scripts/bert.py:49-50,66-67`
- **Reproduce:** Change `full()`, run `scripts.prepare`, then `scripts.run`: nothing is recomputed.
- **Root cause:** Resume logic is based on names only.
- **Current:** Silent reuse.
- **Expected:** A run is reused only if data and settings are the same.
- **Recommended solution:** Write a hash of the prepared articles and the settings into each row, include it in the key, refuse mixed hashes in `scripts.report`, and store predictions in `cache/`.
- **Scientific impact:** Prevents invalid comparisons.
- **Technical impact:** Small change in three scripts.
- **Reader impact:** Saves reruns after mistakes.
- **Reason for priority:** It is the root cause of FN-01 and blocks FN-08.
- **Dependencies:** None; do this first
- **Acceptance criteria:** After a change of the data, all affected runs are repeated; the report stops on mixed hashes.
- **Required tests:** Two data hashes give two keys; mixed results raise an error.

### FN-10: A fixed 0.5 threshold mixes a changed class balance with a loss of ranking

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| newsrobust/models.py, time split | Metric interpretation | Medium | P2 | Confirmed | 4 |

**Problem.** The README shows balanced accuracy only. The raw models still rank future articles almost perfectly, probably because the dateline persists; their loss is a threshold effect. Only the dateline-removed model really fails.

**Evidence.**

ISOT training part of the time split: 60% fake. Its test quarter: 12% fake (1,111 of 9,506). Rerun, mean of five seeds:

| Model | Cleaning | AUC | Balanced accuracy at 0.5 | Best possible on the test set |
|---|---|---|---|---|
| Words | raw | 0.998 | 0.898 | 0.983 |
| Words + style | raw | 1.000 | 0.964 | 0.999 |
| Words + style | dateline removed | 0.758 | 0.596 | 0.734 |
| Words + style | full | 0.989 | 0.939 | 0.952 |

The last column uses test labels. It is a diagnosis, not an achievable score.

- **Files:** `newsrobust/models.py:35-39`; `newsrobust/data.py:56-61`; `README.md:49,104-113`
- **Reproduce:** Compute AUC next to balanced accuracy for `split == "time"`.
- **Root cause:** One metric for two different failures.
- **Current:** "Lower on the future: yes, unless fully cleaned".
- **Expected:** Ranking and threshold are reported separately.
- **Recommended solution:** Add AUC to the table, state the class balance, choose the threshold on validation data as a second setting, and reword the answer to question 3.
- **Scientific impact:** Separates calibration from generalisation.
- **Technical impact:** Small.
- **Reader impact:** Avoids a wrong reading.
- **Reason for priority:** It changes how the time-split result must be read.
- **Dependencies:** FN-01
- **Acceptance criteria:** Table 3 has both metrics and the class balance.
- **Required tests:** A threshold function that uses validation labels only.

### FN-11: DistilBERT has no matched baseline

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| scripts/bert.py | Baseline fairness | Medium | P2 | Confirmed | 3 |

**Problem.** Architecture, training size, text length and test sample differ at once.

**Evidence.**

DistilBERT: 1,600 articles, 128 word pieces, fixed settings, 400 test articles, three seeds. Other models: all training articles, full texts, five seeds. It also has no dateline-removed level and no time split.

- **Files:** `scripts/bert.py:40-45,54,88`; `README.md:58-61`
- **Reproduce:** Compare the settings in both scripts.
- **Root cause:** CPU limits.
- **Current:** Shown in the same table with a warning.
- **Expected:** At least one baseline on exactly the same articles and text length.
- **Recommended solution:** Train words and words + style on the same 1,600 articles, cut to about 128 word pieces, and score them on the same test sample. This is cheap on a CPU.
- **Scientific impact:** No statement about model classes is possible at present.
- **Technical impact:** An hour or less is a rough estimate; it was not measured.
- **Reader impact:** "Is the language model better?" is the first question readers ask.
- **Reason for priority:** The README warns about it, but the experiment cannot say what the language model adds.
- **Dependencies:** FN-09
- **Acceptance criteria:** A matched table with paired intervals.
- **Required tests:** Both scripts select identical article ids for one seed.

### FN-12: Tests cover data preparation only; there is no CI

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| tests/ | Test coverage | Medium | P2 | Confirmed | 5 |

**Problem.** A regression in scores, resume logic or the report would go unnoticed.

**Evidence.**

Nine tests in one file, all passing in about a second. None imports `newsrobust.models` or any script. There is no `.github/` folder. The metric code itself was checked in this audit: an independent rank-based AUC matches it to 1.1e-7.

- **Files:** `tests/test_data.py:1-78`
- **Reproduce:** `python -m pytest -q`; search the tests for `models` or `scripts`.
- **Root cause:** Tests were written for cleaning and splitting only.
- **Current:** No test of models, metrics or report.
- **Expected:** Small synthetic tests for each.
- **Recommended solution:** Add tests for `scores`, for `fit_all` on toy data, and for the report on a few rows. Add a free GitHub Actions workflow that runs them.
- **Scientific impact:** Protects validity.
- **Technical impact:** Runs in seconds.
- **Reader impact:** A visible quality signal.
- **Reason for priority:** Metrics, training and reporting are untested, and those produced the findings above.
- **Dependencies:** None
- **Acceptance criteria:** CI runs all tests on each push.
- **Required tests:** The tests are the deliverable.

### FN-13: The report fails after a clean install, and versions are not pinned

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| requirements.txt | Reproducibility | Medium | P1 | Confirmed | 6 |

**Problem.** A new user cannot rebuild the tables.

**Evidence.**

- `scripts/report.py` needs `matplotlib` and, through `to_markdown`, `tabulate`. Neither is in `requirements.txt`, and a dry-run install of it does not bring them in. With each one blocked, the report stops with an import error.
- No version is pinned. scikit-learn 1.10 warns that `LogisticRegression(C=...)` will be removed in 1.14.
- The README does not state the Python version or checksums of the downloaded data.
- Used in this audit: Python 3.13.18, numpy 2.5.5, pandas 3.1.2, scikit-learn 1.10.0, scipy 1.18.1, xgboost 3.5.0, torch 2.16.0, transformers 5.27.1, matplotlib 3.11.2, tabulate 0.10.0.

- **Files:** `requirements.txt`; `scripts/report.py:5-9,87`; `newsrobust/models.py:24`
- **Reproduce:** Install `requirements.txt` in a new environment and run `python -m scripts.report`.
- **Root cause:** Packages were present in the development environment.
- **Current:** Missing and unpinned packages.
- **Expected:** The documented steps work in a new environment.
- **Recommended solution:** Add both packages, pin the versions above, state Python 3.13, and add SHA-256 sums of the data files.
- **Scientific impact:** Blocks independent reproduction.
- **Technical impact:** Minutes.
- **Reader impact:** First impression of anyone who tries the code.
- **Reason for priority:** The documented steps fail, and the fix takes minutes.
- **Dependencies:** None
- **Acceptance criteria:** The README steps run in a new environment.
- **Required tests:** CI installs from `requirements.txt` and runs the report.

### FN-14: Missing citations and code licence

| Module | Category | Severity | Priority | Confidence | Phase |
|---|---|---|---|---|---|
| README | Documentation | Low | P3 | Confirmed | 6 |

**Problem.** Provenance and reuse rights are incomplete.

**Evidence.**

The README links to Kaggle pages but cites no paper, although the FakeNewsNet page asks for citation of its papers. The claim that BuzzFeed's articles were checked one by one has no source. There is no licence file, so others have no stated right to reuse the code. Related work on source shortcuts is not discussed.

- **Files:** `README.md:129` and section "Data"; repository root
- **Reproduce:** Read the README and list the root folder.
- **Root cause:** Not written yet.
- **Current:** Kaggle links only.
- **Expected:** Papers cited, code licence chosen by the owner.
- **Recommended solution:** Cite the papers named on the data pages, give a source for the BuzzFeed labels, add a short related-work section from papers actually read, and choose a licence for the code.
- **Scientific impact:** Novelty cannot be judged without related work.
- **Technical impact:** None.
- **Reader impact:** Matters for a research portfolio.
- **Reason for priority:** No effect on results.
- **Dependencies:** The licence is the owner's decision
- **Acceptance criteria:** Each data set has a citation; a licence file exists.
- **Required tests:** None (documentation).

## E. Validation summary

| Check | Result |
|---|---|
| Existing tests | 9 run, 9 passed, 0 failed |
| Rerun of all 75 small-model runs (1,020 rows) | Done. Full rows identical; raw and dateline rows differ (FN-01) |
| Rerun of DistilBERT (ISOT, raw and full, seed 0) | 2 of 12 runs, all 8 rows identical |
| Independent AUC | Matches on all rows, largest difference 1.1e-7 |
| Bootstrap intervals, disguise ablation, near-duplicates | Computed (FN-02, FN-06, FN-07, FN-08, FN-10) |
| Report with a missing dependency | Fails as described (FN-13) |
| Full install in a new environment | **Not run**; only a dry-run of the dependency resolution |
| Other 10 DistilBERT runs | **Not repeated** |
| `scripts.audit` and `scripts.prepare` | **Not rerun**; their outputs were checked by separate code |
| Dependency vulnerability scan | **Not run** |

**Method notes.** Intervals are 95% percentile bootstraps with 400 resamples, stratified by class and paired between
models. They cover the articles and seeds at hand, not other corpora, and are not corrected for multiple comparisons.
The rerun used the existing `cache/articles.pkl` on the same machine. Audit outputs were kept outside the
repository; the values needed to judge each finding are quoted above.

**Tools.** The two skills named in the audit request (`grill-with-docs`, `codebase-design`) were not available and were
not used. A general checklist for validating data analyses was used instead.
