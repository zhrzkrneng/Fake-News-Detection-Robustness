# Phase 3: Model Core

[Back to the roadmap](README.md)

The project has no retrieval system or generative model, so this phase covers the DistilBERT experiment only.

## FN-11: DistilBERT has no matched baseline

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

**Checklist**

- [ ] Write the test: Both scripts select identical article ids for one seed.
- [ ] Train words and words + style on the same 1,600 articles, cut to about 128 word pieces, and score them on the same test sample. This is cheap on a CPU.
- [ ] Verify: A matched table with paired intervals.
- [ ] Update the tracker in [README.md](README.md)

