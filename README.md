# Fake News Detection: Robustness

Fake-news detectors report 95% accuracy and more. How much of that survives when the marks of the
source are removed, and when the model is tested on another corpus?

**Short answer**
- **The score at home says almost nothing.** A model trained on the popular ISOT corpus reaches a
  ROC-AUC of 1.000 there and 0.354 on BuzzFeed articles, which is worse than guessing.
- **It learned the Reuters dateline.** Put a dateline in front of a fake article, change nothing else,
  and **0%** of the fakes are still caught (100% before).
- **Removing the dateline is not enough.** The model then leans on quotes and apostrophes, which were
  lost in the fake articles only. Restoring them lowers the share caught from 99% to 60%.
- **Thorough cleaning often helps on unseen corpora, but not always.** From raw text to full cleaning the
  ROC-AUC rose in 14 of 27 comparisons, fell in 7 and was unclear in 6. It helps most where a model could
  see punctuation and style, and tends to cost a little where it could see only words.
- **The decision threshold does not transfer.** Even fully cleaned, the ISOT model has a balanced accuracy
  of only 0.553 to 0.617 elsewhere.
- **A pretrained language model falls into the same trap.** DistilBERT on raw ISOT text is right on all
  400 sampled ISOT test articles, has a balanced accuracy of 0.515 to 0.525 elsewhere, and misses every
  fake article that gets a dateline.

Scores are mean ± standard deviation over five seeds (three for DistilBERT), from [`results/tables.md`](results/tables.md), built from the raw runs in `results/`.
Intervals in square brackets are 95% bootstrap intervals over the test articles (`results/changes.json`).

![Trained on ISOT, tested on four corpora](results/figures/transfer.png)

## What the data audit found
Before training anything, the corpora were checked for marks that give the class away
(`results/audit.json`, `results/shortcuts.json`).

- **ISOT ("Fake and Real News")**: 99% of the real articles start with a Reuters dateline. This one
  rule has a balanced accuracy of 0.995 without any learning. Curly quotes appear in 52% of the real
  articles and in **none** of the fake ones, where they were lost (`Williams  son`).
- **The second mark changes over time.** Until mid-2017 about 97% of the real articles have curly
  quotes, in the last quarter only 16%. The likely cause is a change in how articles were collected.
- **Marks reverse between corpora.** In BuzzFeed, curly quotes are more common in fake articles (98%)
  than in real ones (61%).
- **WELFake** contains all of ISOT and of the McIntire corpus, so it is not an independent test for
  them. Its description also states the labels the wrong way round. Only its remaining articles are
  used here; 16% of the "real" ones name Breitbart, so its labels are debatable too. It has its own layout mark:
  a double space appears in 99% of the real articles and 11% of the fake ones, a rule with a balanced
  accuracy of 0.940. Full cleaning removes it.
- **FakeNewsNet** (this Kaggle copy): the PolitiFact "fake" and "real" files are the same file, so
  only the BuzzFeed half can be used.

![Curly quotes in real ISOT articles by quarter](results/figures/quotes.png)

## Design
Committed before any model was scored.

| Question | Comparison | Expected if detectors learn the source | Found |
|---|---|---|---|
| 1. How strong are the marks? | One-line rules, length and style only | High scores without reading | Yes |
| 2. Does cleaning help? | Raw, dateline removed, full cleaning | ISOT scores drop | **No**, they stay near 1; other corpora improve in 14 of 27 comparisons and get worse in 7 |
| 3. Does it hold over time? | ISOT random split or training on the past | Lower on the future | Yes with only the dateline removed; little loss when fully cleaned |
| 4. Does it transfer? | Train on one corpus, test on the others | Close to chance | Raw with style: yes. Words or cleaned: weak, but above chance |
| 5. Can it be fooled? | Fake articles dressed as Reuters reports | No longer caught | Yes with style or DistilBERT on raw text; words alone much less |
| 6. Do more sources help? | Two training corpora instead of one | Better on the unseen corpus | Only where sources are shared |

Models: length only, style only (14 features such as sentence length, capitals and punctuation), words
(TF-IDF, logistic regression) and words + style (gradient boosting). Settings are chosen on validation
articles of the training corpora only.

DistilBERT is fine-tuned at a size a CPU can handle: 1,600 training articles, the first 128 word pieces
of each, two epochs, fixed settings without tuning, three seeds. It is tested on 400 articles per corpus
(160 for BuzzFeed). The other models learn from all training articles and full texts, so its scores
**do not rank it against them**; they show whether the same failures appear.

## Results

### 1. Trained on ISOT, tested everywhere (ROC-AUC, 0.5 is chance)
| Model | Cleaning | ISOT | McIntire | WELFake remainder | BuzzFeed |
|---|---|---|---|---|---|
| Length only | raw | 0.670 ± 0.001 | 0.528 ± 0.015 | 0.481 ± 0.016 | 0.572 ± 0.007 |
| Style only | raw | 0.981 ± 0.001 | 0.396 ± 0.011 | 0.716 ± 0.016 | 0.343 ± 0.008 |
| Words | raw | 1.000 ± 0.000 | 0.690 ± 0.009 | 0.788 ± 0.012 | 0.780 ± 0.002 |
| Words | full | 0.998 ± 0.000 | 0.681 ± 0.014 | 0.741 ± 0.015 | 0.805 ± 0.009 |
| **Words + style** | **raw** | 1.000 ± 0.000 | 0.442 ± 0.028 | 0.554 ± 0.029 | **0.354 ± 0.026** |
| Words + style | dateline removed | 1.000 ± 0.000 | 0.519 ± 0.011 | 0.774 ± 0.013 | 0.501 ± 0.015 |
| **Words + style** | **full** | 0.997 ± 0.000 | 0.647 ± 0.011 | 0.742 ± 0.011 | 0.801 ± 0.010 |
| DistilBERT (small sample) | raw | 1.000 ± 0.000 | 0.446 ± 0.018 | 0.592 ± 0.028 | 0.709 ± 0.036 |
| DistilBERT (small sample) | full | 0.987 ± 0.003 | 0.684 ± 0.021 | 0.676 ± 0.034 | 0.685 ± 0.027 |

- **Style is the trap.** It scores 0.981 at home and points the wrong way on two other corpora. Added
  to words it makes the home score perfect and the transfer worse.
- **Full cleaning does not lower the ISOT score**, against the expectation. What is left is the
  publisher's house style: the words that speak most for "real" are *said*, weekday names and
  *reporters* (`results/top_words.jsonl`). A random split cannot tell that from truth.
- **DistilBERT repeats the pattern**: perfect at home on raw text, below chance on McIntire. Its balanced
  accuracy elsewhere rises from 0.515–0.525 to 0.562–0.616 with full cleaning.

**What full cleaning changes on corpora the model has not seen** (ROC-AUC, full minus raw). Bold: worse,
with an interval below zero.

| Trained on | Model | ISOT | McIntire | WELFake remainder | BuzzFeed |
|---|---|---|---|---|---|
| ISOT | Words | | −0.009 [−0.018, +0.001] | **−0.047 [−0.052, −0.042]** | +0.026 [−0.026, +0.075] |
| ISOT | Words + style | | +0.205 [+0.178, +0.230] | +0.188 [+0.175, +0.201] | +0.448 [+0.341, +0.549] |
| ISOT | DistilBERT | | +0.237 [+0.203, +0.275] | +0.084 [+0.052, +0.117] | −0.024 [−0.099, +0.059] |
| McIntire | Words | **−0.015 [−0.018, −0.012]** | | **−0.020 [−0.023, −0.017]** | **−0.068 [−0.104, −0.034]** |
| McIntire | Words + style | +0.090 [+0.084, +0.096] | | +0.101 [+0.094, +0.108] | **−0.071 [−0.123, −0.022]** |
| WELFake remainder | Words | +0.072 [+0.067, +0.077] | +0.009 [+0.003, +0.016] | | +0.027 [−0.042, +0.092] |
| WELFake remainder | Words + style | +0.363 [+0.355, +0.373] | +0.051 [+0.036, +0.066] | | +0.117 [+0.020, +0.205] |
| ISOT + WELFake | Words | | **−0.057 [−0.067, −0.048]** | | +0.060 [−0.001, +0.124] |
| ISOT + WELFake | Words + style | | −0.016 [−0.033, +0.000] | | +0.217 [+0.131, +0.295] |
| ISOT + WELFake | DistilBERT | | **−0.125 [−0.151, −0.098]** | | +0.161 [+0.063, +0.253] |

- Cleaning removes shortcuts, and useful or shared signal with them. Three of the seven losses are between
  McIntire and WELFake, whose fake articles come from the same crawl: marks shared by both can help there
  without saying anything about truth.
- The intervals cover the choice of test articles, not of training articles, and are not corrected for
  the 27 comparisons.

### 2. A disguise without changing the story
Share of ISOT fake articles caught when a dateline is added, when the lost punctuation is restored, and
with both:

| Model trained on ISOT | Cleaning | As published | Dateline only | Punctuation only | Both |
|---|---|---|---|---|---|
| Style only | raw | 0.908 | 0.898 | 0.041 | 0.038 |
| Words | raw | 0.995 | 0.962 | 0.983 | 0.902 |
| **Words + style** | **raw** | **1.000** | **0.000** | 0.927 | **0.000** |
| Words + style | dateline removed | 0.993 | 0.993 | 0.599 | 0.599 |
| Words + style | full | 0.970 | 0.970 | 0.970 | 0.970 |
| DistilBERT (small sample) | raw | 1.000 | 0.000 | 1.000 | 0.000 |
| DistilBERT (small sample) | full | 0.923 | 0.923 | 0.923 | 0.923 |

On raw text the dateline alone decides for words + style and for DistilBERT. Punctuation becomes the main
mark once the dateline is gone, and for the style model, which cannot see the dateline as such.

The rows with full cleaning are unchanged by construction: full cleaning removes exactly this disguise. It says nothing
about articles that are rewritten.

### 3. Trained on the past of ISOT, tested on its last quarter
| Model | Cleaning | ROC-AUC, random split | ROC-AUC, future | Balanced accuracy, random split | Balanced accuracy, future |
|---|---|---|---|---|---|
| Words | raw | 1.000 ± 0.000 | 0.998 ± 0.000 | 0.997 ± 0.000 | 0.898 ± 0.000 |
| Words + style | raw | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.964 ± 0.024 |
| Words + style | dateline removed | 1.000 ± 0.000 | 0.758 ± 0.124 | 0.994 ± 0.001 | 0.596 ± 0.007 |
| Words + style | full | 0.997 ± 0.000 | 0.989 ± 0.001 | 0.977 ± 0.002 | 0.939 ± 0.002 |

- The class balance changes too: 60% of the training articles are fake, but only 12% of the 9,506 articles
  of the last quarter (`results/time_split.json`). A fixed threshold of 0.5 then costs balanced accuracy
  even when the ranking (ROC-AUC) holds.
- **With only the dateline removed, as is usually advised, the ranking itself breaks**: the model leans on
  the curly quotes, which disappear in 2017.
- The raw model keeps its score because the dateline is still there in the last quarter. That is the
  shortcut surviving, not a sign of robustness.

### 4. More training sources
| Words, full cleaning (ROC-AUC) | McIntire | BuzzFeed |
|---|---|---|
| Trained on ISOT | 0.681 | 0.805 |
| Trained on ISOT + WELFake remainder | 0.836 | 0.820 |

The large gain is on McIntire, whose fake articles come from the same crawl as those of the WELFake
remainder. On BuzzFeed the change is small for a test of 165 articles; no interval was
computed for this comparison.

DistilBERT agrees on McIntire (0.684 to 0.751 with full cleaning, 0.446 to 0.876 on raw text). On BuzzFeed
its score with the second source is lower on raw text (0.709 to 0.551) and similar with full cleaning
(0.685 to 0.711).

## Limitations
- **Labels are given per publisher, not per claim** (BuzzFeed's articles were checked one by one). No
  model here detects falsehood; it says which corpus side a text resembles. It should not be used to
  moderate content.
- The full cleaning first missed links with lost dots and author footers ("Follow ... on Twitter").
  This showed in the word weights after all scores were known, and was fixed with a test. At first only the
  fully cleaned runs were repeated, although the fix also changed which articles count as repeats. An
  [audit](docs/audits/comprehensive-audit.md) found this; all runs were then repeated on one data version,
  which is now checked by the code.
- DistilBERT was trained on a small sample with short texts; a full training run could transfer better or
  worse. Its size was set from the measured speed before any of its scores.
- BuzzFeed has only 165 articles, and the ± over seeds does not include that uncertainty; the intervals do.
  Some of its publishers also appear in the crawl behind the McIntire and WELFake fake articles, so it is
  not fully independent of those two.
- McIntire and the WELFake remainder share the source of their fake articles, so transfer between them
  is not a test on new sources.
- All corpora are in English and from 2015 to 2018, mostly on US politics.
- Repeated articles are found by their first 30 words; rewritten copies can remain.

## Data
No article is redistributed here. Licences as stated on Kaggle:
[ISOT](https://www.kaggle.com/datasets/clmentbisaillon/fake-and-real-news-dataset) (CC BY-NC-SA 4.0),
[WELFake](https://www.kaggle.com/datasets/saurabhshahane/fake-news-classification) (CC BY 4.0),
[FakeNewsNet](https://www.kaggle.com/datasets/mdepak/fakenewsnet) (CC BY-NC-SA 4.0),
[McIntire](https://www.kaggle.com/datasets/nopdev/real-and-fake-news-dataset) (other).
The [BS Detector crawl](https://www.kaggle.com/datasets/mrisdal/fake-news) (CC0) is used only for the audit.
The [DistilBERT weights](https://www.kaggle.com/datasets/jojofarhan/distilbert-base-model-uncased) are Apache-2.0.

| Articles (real / fake) | In the files | After removing repeats |
|---|---|---|
| ISOT | 21,417 / 23,481 | 20,765 / 16,642 |
| McIntire | 3,171 / 3,164 | 2,927 / 2,945 |
| WELFake remainder | 35,028 / 37,106 (all of WELFake) | 10,383 / 6,729 |
| BuzzFeed | 91 / 91 | 85 / 80 |

## Run
Tested with Python 3.13 and the pinned versions in `requirements.txt`.

```bash
pip install -r requirements.txt
kaggle datasets download clmentbisaillon/fake-and-real-news-dataset -p data/isot --unzip
kaggle datasets download saurabhshahane/fake-news-classification -p data/welfake --unzip
kaggle datasets download mdepak/fakenewsnet -p data/fnn --unzip
kaggle datasets download nopdev/real-and-fake-news-dataset -p data/mcintire --unzip
kaggle datasets download mrisdal/fake-news -p data/bsd --unzip
kaggle datasets download jojofarhan/distilbert-base-model-uncased -f distilbert-base-uncased/model.safetensors -p data/distilbert_st/distilbert-base-uncased
kaggle datasets download jojofarhan/distilbert-base-model-uncased -f distilbert-base-uncased/vocab.txt -p data/distilbert_st/distilbert-base-uncased
sha256sum -c checksums.sha256   # same data files as used here
python -m pytest -q
python -m scripts.audit
python -m scripts.prepare      # clean the texts, about 3 minutes
python -m scripts.shortcuts
python -m scripts.run          # about 30 minutes on 4 cores
python -m scripts.bert         # about 2 hours on 4 cores
python -m scripts.changes      # intervals over the test articles
python -m scripts.report
```
Finished runs are skipped if the data and settings have not changed.
The intervals need the stored predictions, which are not in the repository: to rebuild them, delete
`results/runs.jsonl` and `results/bert.jsonl` first. No GPU or paid service is needed.
