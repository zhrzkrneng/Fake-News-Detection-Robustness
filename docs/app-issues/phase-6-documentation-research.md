# Phase 6: Documentation & Research

[Back to the roadmap](README.md)

## FN-13: The report fails after a clean install, and versions are not pinned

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

**Checklist**

- [ ] Write the test: CI installs from `requirements.txt` and runs the report (open with FN-12; done once by hand in an empty environment).
- [x] Add both packages, pin the versions above, state Python 3.13, and add SHA-256 sums of the data files.
- [x] Verify: The README steps run in a new environment.
- [x] Update the tracker in [README.md](README.md)

## FN-14: Missing citations and code licence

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

**Checklist**

- [ ] Write the test: None (documentation).
- [ ] Cite the papers named on the data pages, give a source for the BuzzFeed labels, add a short related-work section from papers actually read, and choose a licence for the code.
- [ ] Verify: Each data set has a citation; a licence file exists.
- [ ] Update the tracker in [README.md](README.md)

