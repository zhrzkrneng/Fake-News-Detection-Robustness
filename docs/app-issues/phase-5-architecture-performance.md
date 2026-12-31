# Phase 5: Architecture & Performance

[Back to the roadmap](README.md)

## FN-09: Finished runs are skipped without checking data or code version; no predictions are kept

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

**Checklist**

- [x] Write the test: Two data hashes give two keys; mixed results raise an error.
- [x] Write a hash of the prepared articles and the settings into each row, include it in the key, refuse mixed hashes in `scripts.report`, and store predictions in `cache/`.
- [x] Verify: After a change of the data, all affected runs are repeated; the report stops on mixed hashes.
- [x] Update the tracker in [README.md](README.md)

## FN-12: Tests cover data preparation only; there is no CI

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

**Checklist**

- [ ] Write the test: The tests are the deliverable.
- [ ] Add tests for `scores`, for `fit_all` on toy data, and for the report on a few rows. Add a free GitHub Actions workflow that runs them.
- [ ] Verify: CI runs all tests on each push.
- [ ] Update the tracker in [README.md](README.md)

