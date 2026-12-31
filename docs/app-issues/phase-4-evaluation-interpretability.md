# Phase 4: Evaluation & Interpretability

[Back to the roadmap](README.md)

## FN-02: The headline "It learned punctuation" is not what the raw disguise result shows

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

**Checklist**

- [x] Write the test: The two parts composed equal `disguise()`; each leaves the other mark untouched.
- [x] Add both single-part disguises to `scripts/run.py` and `scripts/bert.py`, report them, and reword the headline.
- [x] Verify: The table shows both parts separately and the headline matches it.
- [x] Update the tracker in [README.md](README.md)

## FN-07: Cases where cleaning does not help or hurts are not reported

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

**Checklist**

- [ ] Write the test: Covered by the README number check of FN-03 (open; checked by hand for now).
- [x] Reword the headline, add a table for the other training corpora, and replace "no clear difference" for words on the WELFake remainder.
- [x] Verify: Every training corpus appears in the README with its raw-to-full change.
- [x] Update the tracker in [README.md](README.md)

## FN-08: Spread over seeds is shown where uncertainty over articles is needed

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

**Checklist**

- [ ] Write the test: Bootstrap on data with a known AUC covers it.
- [ ] Store predictions and add bootstrap intervals to the tables and the figure.
- [ ] Verify: Each README comparison has an interval.
- [ ] Update the tracker in [README.md](README.md)

## FN-10: A fixed 0.5 threshold mixes a changed class balance with a loss of ranking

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

**Checklist**

- [ ] Write the test: A threshold function that uses validation labels only.
- [ ] Add AUC to the table, state the class balance, choose the threshold on validation data as a second setting, and reword the answer to question 3.
- [ ] Verify: Table 3 has both metrics and the class balance.
- [ ] Update the tracker in [README.md](README.md)

