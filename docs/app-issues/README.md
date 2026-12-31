# Remediation Roadmap

Findings of the [audit](../audits/comprehensive-audit.md) of commit `699cfa5`. Each issue is described once, in its phase file.

## Issues in order of implementation
| Order | ID | Issue | Priority | Severity | Phase | Depends on |
|---|---|---|---|---|---|---|
| 1 | FN-09 | Finished runs are skipped without checking data or code version; no predictions are kept | P1 | Medium | [5](phase-5-architecture-performance.md) | None; do this first |
| 2 | FN-13 | The report fails after a clean install, and versions are not pinned | P1 | Medium | [6](phase-6-documentation-research.md) | None |
| 3 | FN-01 | Raw and dateline scores come from an older article set than the full-cleaning scores | P1 | High | [1](phase-1-critical-issues.md) | FN-09 first, so that it cannot recur |
| 4 | FN-03 | Published data counts and rule scores are stale | P2 | Medium | [2](phase-2-data-integrity-ml-pipeline.md) | FN-01 |
| 5 | FN-02 | The headline "It learned punctuation" is not what the raw disguise result shows | P1 | High | [4](phase-4-evaluation-interpretability.md) | FN-01 |
| 6 | FN-08 | Spread over seeds is shown where uncertainty over articles is needed | P2 | Medium | [4](phase-4-evaluation-interpretability.md) | FN-09 |
| 7 | FN-07 | Cases where cleaning does not help or hurts are not reported | P1 | Medium | [4](phase-4-evaluation-interpretability.md) | FN-01, FN-08 |
| 8 | FN-10 | A fixed 0.5 threshold mixes a changed class balance with a loss of ranking | P2 | Medium | [4](phase-4-evaluation-interpretability.md) | FN-01 |
| 9 | FN-04 | BuzzFeed is described as sharing no source, but some publishers overlap | P2 | Medium | [2](phase-2-data-integrity-ml-pipeline.md) | FN-01 |
| 10 | FN-05 | The WELFake remainder has a near-perfect spacing shortcut that the README omits | P2 | Medium | [2](phase-2-data-integrity-ml-pipeline.md) | FN-03 |
| 11 | FN-12 | Tests cover data preparation only; there is no CI | P2 | Medium | [5](phase-5-architecture-performance.md) | None |
| 12 | FN-11 | DistilBERT has no matched baseline | P2 | Medium | [3](phase-3-model-core.md) | FN-09 |
| 13 | FN-06 | Near-duplicates survive the first-30-words rule | P3 | Low | [2](phase-2-data-integrity-ml-pipeline.md) | FN-01 |
| 14 | FN-14 | Missing citations and code licence | P3 | Low | [6](phase-6-documentation-research.md) | The licence is the owner's decision |

The order follows dependencies, not only priority: FN-09 comes first because it prevents the mistake behind FN-01.

**Priorities.** P0: invalidates important results or exposes data (none found). P1: substantially undermines a claim or
reproduction. P2: reliability or quality. P3: limited impact.

## Progress tracker
`[ ]` not started, `[/]` in progress, `[x]` completed, `[!]` blocked

- [x] FN-09: Finished runs are skipped without checking data or code version; no predictions are kept
- [/] FN-13: The report fails after a clean install, and versions are not pinned (waiting for the final check of the README steps in a new copy)
- [x] FN-01: Raw and dateline scores come from an older article set than the full-cleaning scores
- [/] FN-03: Published data counts and rule scores are stale (numbers corrected; the automatic check of README numbers is still to be added)
- [x] FN-02: The headline "It learned punctuation" is not what the raw disguise result shows
- [/] FN-08: Spread over seeds is shown where uncertainty over articles is needed (intervals added for raw against full cleaning; not yet for the comparison of training corpora or in the figure)
- [x] FN-07: Cases where cleaning does not help or hurts are not reported
- [/] FN-10: A fixed 0.5 threshold mixes a changed class balance with a loss of ranking (ROC-AUC and class balance added; a threshold chosen on validation data is still to be added)
- [/] FN-04: BuzzFeed is described as sharing no source, but some publishers overlap (wording corrected in the README; the measured overlap is still to be added to the results)
- [x] FN-05: The WELFake remainder has a near-perfect spacing shortcut that the README omits
- [ ] FN-12: Tests cover data preparation only; there is no CI
- [ ] FN-11: DistilBERT has no matched baseline
- [ ] FN-06: Near-duplicates survive the first-30-words rule
- [ ] FN-14: Missing citations and code licence

## Blocked items
None. FN-14 needs the owner's choice of a code licence.

## Completion criteria
- **Citable results:** all P1 issues are completed and the README is rebuilt from one data version.
- **Ready for a paper draft:** all P2 issues are completed too, and related work is reviewed.
- Every acceptance criterion is met, all tests pass, and the README steps run in a new environment.

## Cost
All steps can run on a CPU with free tools. Rerunning the small models took about 30 minutes on 4 cores and each
DistilBERT run about 10 minutes.
