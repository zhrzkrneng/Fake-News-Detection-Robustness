# Fake News Detection: Robustness

Fake-news detectors report 95% accuracy and more. How much of that survives when the marks of the
source are removed, and when the model is tested on another corpus?

*Work in progress. The design below was committed before any model was scored.*

## What the data audit found
Before training anything, the four corpora were checked for marks that give the class away.

- **ISOT ("Fake and Real News")**: 99% of the real articles start with a Reuters dateline. Curly
  quotes and apostrophes appear in about half of the real articles and in **none** of the fake ones,
  because they were lost in one class only (`Williams  son`). Removing the dateline, the usual
  advice, leaves this second mark in place.
- **WELFake** contains nearly all of ISOT and all of the McIntire corpus, so it is not an independent
  test of a model trained on them. Its description also states the labels the wrong way round:
  the rows labelled 1 are the fake articles. Only its remaining articles are used here.
- **FakeNewsNet** (this Kaggle copy): the PolitiFact "fake" and "real" files are byte for byte the same
  file, so only the BuzzFeed half can be used.
- Thousands of articles are repeated, within and across corpora.

## Design
| Question | Comparison | Expected if detectors learn the source |
|---|---|---|
| 1. How strong are the marks? | One-line rules and a length-only model | High scores without reading the text |
| 2. Does cleaning help? | Raw text, dateline removed, full cleaning (words only, no publisher names) | Scores on ISOT drop as marks go |
| 3. Does it hold over time? | ISOT random split against training on the past | Lower on the future |
| 4. Does it transfer? | Train on one corpus, test on the others, all repeated articles removed | Close to chance |
| 5. Can it be fooled? | Fake articles dressed as Reuters reports, story unchanged | Raw-text models stop catching them |
| 6. Do more sources help? | Training on two corpora instead of one | Better on the unseen corpus |

Models: length only, style only, words (TF-IDF, logistic regression), words + style (gradient boosting),
and DistilBERT. Settings are chosen on validation articles of the training corpora only. Scores are
ROC-AUC (0.5 is chance) and balanced accuracy, over five seeds.

McIntire and the WELFake remainder took their fake articles from the same crawl, so transfer between
these two is not a test on new sources. ISOT and BuzzFeed are the independent ones.
