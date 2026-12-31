# Phase 2: Data Integrity & ML Pipeline

[Back to the roadmap](README.md)

## FN-03: Published data counts and rule scores are stale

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

**Checklist**

- [ ] Write the test: Run the check as a test.
- [ ] Rerun `scripts.shortcuts`, correct the README, and add a script that checks README numbers against `results/`.
- [ ] Verify: The check script reports no mismatch.
- [ ] Update the tracker in [README.md](README.md)

## FN-04: BuzzFeed is described as sharing no source, but some publishers overlap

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

**Checklist**

- [ ] Write the test: A test for domain normalisation (scheme, www, trailing slash).
- [ ] Add the overlap to `scripts/audit.py`, correct the sentence, and report BuzzFeed also without the 17 articles.
- [ ] Verify: Overlap is in `results/audit.json` and in the README.
- [ ] Update the tracker in [README.md](README.md)

## FN-05: The WELFake remainder has a near-perfect spacing shortcut that the README omits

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

**Checklist**

- [ ] Write the test: Covered by the README number check of FN-03 (open; checked by hand for now).
- [x] Add it to the README audit section, and note that full cleaning removes it.
- [x] Verify: README lists the rule with its current value.
- [x] Update the tracker in [README.md](README.md)

## FN-06: Near-duplicates survive the first-30-words rule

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

**Checklist**

- [ ] Write the test: A copy with one inserted sentence at the start is found.
- [ ] Report the share and the gain without them. Group splitting is optional, since the effect is small.
- [ ] Verify: Share and sensitivity result are in `results/`.
- [ ] Update the tracker in [README.md](README.md)

