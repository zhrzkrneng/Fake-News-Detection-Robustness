# Fake News Detection: Robustness

Fake-news detectors report 95% accuracy and more. How much of that survives when the marks of the
source are removed, and when the model is tested on another corpus?

**Short answer**
- **The score at home says almost nothing.** A model trained on the popular ISOT corpus reaches a
  ROC-AUC of 1.000 there and 0.343 on BuzzFeed articles, which is worse than guessing.
- **It learned punctuation.** Dressed as a Reuters report, with the story unchanged, **0%** of the
  fake articles are still caught (100% before).
- **Removing the Reuters dateline is not enough.** Quotes and apostrophes were damaged in the fake
  articles only, and give them away just as well.
- **Thorough cleaning helps, but does not solve it.** The same model then reaches 0.647 to 0.801 on
  other corpora. Its decision threshold still does not transfer: balanced accuracy there is only
  0.553 to 0.617.

*DistilBERT is still being trained; its results will be added.* Scores are mean ± standard deviation
over five seeds, from [`results/tables.md`](results/tables.md), built from the raw runs in `results/`.

![Trained on ISOT, tested on four corpora](results/figures/transfer.png)

## What the data audit found
Before training anything, the corpora were checked for marks that give the class away
(`results/audit.json`, `results/shortcuts.json`).

- **ISOT ("Fake and Real News")**: 99% of the real articles start with a Reuters dateline. This one
  rule has a balanced accuracy of 0.996 without any learning. Curly quotes appear in 52% of the real
  articles and in **none** of the fake ones, where they were lost (`Williams  son`).
- **The second mark changes over time.** Until mid-2017 about 97% of the real articles have curly
  quotes, in the last quarter only 16%. The likely cause is a change in how articles were collected.
- **Marks reverse between corpora.** In BuzzFeed, curly quotes are more common in fake articles (98%)
  than in real ones (61%).
- **WELFake** contains all of ISOT and of the McIntire corpus, so it is not an independent test for
  them. Its description also states the labels the wrong way round. Only its remaining articles are
  used here; 16% of the "real" ones name Breitbart, so its labels are debatable too.
- **FakeNewsNet** (this Kaggle copy): the PolitiFact "fake" and "real" files are the same file, so
  only the BuzzFeed half can be used.

![Curly quotes in real ISOT articles by quarter](results/figures/quotes.png)

## Design
Committed before any model was scored.

| Question | Comparison | Expected if detectors learn the source | Found |
|---|---|---|---|
| 1. How strong are the marks? | One-line rules, length and style only | High scores without reading | Yes |
| 2. Does cleaning help? | Raw, dateline removed, full cleaning | ISOT scores drop | **No**, they stay near 1; other corpora improve |
| 3. Does it hold over time? | ISOT random split or training on the past | Lower on the future | Yes, unless fully cleaned |
| 4. Does it transfer? | Train on one corpus, test on the others | Close to chance | Raw with style: yes. Words or cleaned: weak, but above chance |
| 5. Can it be fooled? | Fake articles dressed as Reuters reports | No longer caught | Yes |
| 6. Do more sources help? | Two training corpora instead of one | Better on the unseen corpus | Only where sources are shared |

Models: length only, style only (14 features such as sentence length, capitals and punctuation), words
(TF-IDF, logistic regression) and words + style (gradient boosting). Settings are chosen on validation
articles of the training corpora only.

## Results

### 1. Trained on ISOT, tested everywhere (ROC-AUC, 0.5 is chance)
| Model | Cleaning | ISOT | McIntire | WELFake remainder | BuzzFeed |
|---|---|---|---|---|---|
| Length only | raw | 0.673 ± 0.007 | 0.533 ± 0.011 | 0.485 ± 0.016 | 0.574 ± 0.008 |
| Style only | raw | 0.980 ± 0.001 | 0.388 ± 0.021 | 0.720 ± 0.019 | 0.345 ± 0.015 |
| Words | raw | 1.000 ± 0.000 | 0.711 ± 0.010 | 0.786 ± 0.008 | 0.776 ± 0.004 |
| Words | full | 0.998 ± 0.000 | 0.681 ± 0.014 | 0.741 ± 0.015 | 0.805 ± 0.009 |
| **Words + style** | **raw** | 1.000 ± 0.000 | 0.448 ± 0.024 | 0.584 ± 0.013 | **0.343 ± 0.008** |
| Words + style | dateline removed | 1.000 ± 0.000 | 0.530 ± 0.016 | 0.767 ± 0.019 | 0.506 ± 0.015 |
| **Words + style** | **full** | 0.997 ± 0.000 | 0.647 ± 0.011 | 0.742 ± 0.011 | 0.801 ± 0.010 |

- **Style is the trap.** It scores 0.980 at home and points the wrong way on two other corpora. Added
  to words it makes the home score perfect and the transfer worse.
- **Full cleaning does not lower the ISOT score**, against the expectation. What is left is the
  publisher's house style: the words that speak most for "real" are *said*, weekday names and
  *reporters* (`results/top_words.jsonl`). A random split cannot tell that from truth.
- For words alone cleaning makes no clear difference: slightly worse on two corpora, better on one.

### 2. A disguise without changing the story
Share of ISOT fake articles caught, before and after adding a dateline and restoring the punctuation:

| Model trained on ISOT | Cleaning | As published | Disguised |
|---|---|---|---|
| Style only | raw | 0.908 | 0.037 |
| Words | raw | 0.995 | 0.902 |
| **Words + style** | **raw** | **1.000** | **0.000** |
| Words + style | dateline removed | 0.992 | 0.604 |
| Words + style | full | 0.970 | 0.970 |

The last row is unchanged by construction: full cleaning removes exactly this disguise. It says nothing
about articles that are rewritten.

### 3. Trained on the past of ISOT, tested on its last quarter (balanced accuracy)
| Model | Cleaning | Random split | Future |
|---|---|---|---|
| Words | raw | 0.997 ± 0.001 | 0.897 ± 0.000 |
| Words + style | raw | 1.000 ± 0.000 | 0.912 ± 0.148 |
| Words + style | dateline removed | 0.994 ± 0.001 | 0.559 ± 0.054 |
| Words + style | full | 0.977 ± 0.001 | 0.939 ± 0.002 |

With only the dateline removed, as is usually advised, the model leans on the curly quotes and fails
when they disappear in 2017.

### 4. More training sources
| Words, full cleaning (ROC-AUC) | McIntire | BuzzFeed |
|---|---|---|
| Trained on ISOT | 0.681 | 0.805 |
| Trained on ISOT + WELFake remainder | 0.836 | 0.820 |

The large gain is on McIntire, whose fake articles come from the same crawl as those of the WELFake
remainder. On BuzzFeed, which shares no source by design, the change is within the noise of 165 articles.

## Limitations
- **Labels are given per publisher, not per claim** (BuzzFeed's articles were checked one by one). No
  model here detects falsehood; it says which corpus side a text resembles. It should not be used to
  moderate content.
- The full cleaning first missed links with lost dots and author footers ("Follow ... on Twitter").
  This showed in the word weights after all scores were known. It was fixed with a test, and only
  those runs were repeated; the conclusions did not change.
- BuzzFeed has only 165 articles, and the spread over seeds does not include that uncertainty.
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

| Articles (real / fake) | In the files | After removing repeats |
|---|---|---|
| ISOT | 21,417 / 23,481 | 20,706 / 16,641 |
| McIntire | 3,171 / 3,164 | 2,926 / 2,942 |
| WELFake remainder | 35,028 / 37,106 (all of WELFake) | 10,387 / 6,730 |
| BuzzFeed | 91 / 91 | 85 / 80 |

## Run
```bash
pip install -r requirements.txt
kaggle datasets download clmentbisaillon/fake-and-real-news-dataset -p data/isot --unzip
kaggle datasets download saurabhshahane/fake-news-classification -p data/welfake --unzip
kaggle datasets download mdepak/fakenewsnet -p data/fnn --unzip
kaggle datasets download nopdev/real-and-fake-news-dataset -p data/mcintire --unzip
kaggle datasets download mrisdal/fake-news -p data/bsd --unzip
python -m pytest -q
python -m scripts.audit
python -m scripts.prepare      # clean the texts, about 6 minutes
python -m scripts.shortcuts
python -m scripts.run          # about 45 minutes on 4 cores
python -m scripts.report
```
Finished runs are skipped. No GPU or paid service is needed.
