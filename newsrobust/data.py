"""Load four corpora to title, text, label (1 = fake), source, date, data and remove repeated articles."""
from pathlib import Path

import pandas as pd

from newsrobust.clean import full

COLUMNS = ["title", "text", "label", "source", "date", "data"]


def opening(text, words=30):
    """Articles with the same first 30 cleaned words count as the same article."""
    return " ".join(full(text).split()[:words])


def load(folder):
    folder = Path(folder)
    isot = pd.concat([pd.read_csv(folder / "isot/Fake.csv").assign(label=1),
                      pd.read_csv(folder / "isot/True.csv").assign(label=0)])
    isot["date"] = pd.to_datetime(isot["date"].str.strip(), errors="coerce", format="mixed")
    isot["source"] = isot.pop("subject")
    mc = pd.read_csv(folder / "mcintire/news.csv")
    mc["label"] = (mc["label"] == "FAKE").astype(int)
    # Only the BuzzFeed half of FakeNewsNet: both PolitiFact files of this copy are identical.
    buzz = pd.concat([pd.read_csv(folder / f"fnn/BuzzFeed_{k}_news_content.csv").assign(label=int(k == "fake"))
                      for k in ("fake", "real")])
    # The description of WELFake says 1 = real, but its rows labelled 1 are the fake articles of ISOT.
    wel = pd.read_csv(folder / "welfake/WELFake_Dataset.csv")
    parts = [d.assign(data=k) for k, d in
             (("isot", isot), ("buzzfeed", buzz), ("mcintire", mc), ("welfake_rest", wel))]
    d = pd.concat(parts, ignore_index=True).reindex(columns=COLUMNS)
    d["title"], d["text"] = d["title"].fillna("").astype(str), d["text"].fillna("").astype(str).str.strip()
    return d


def remove_repeats(d, min_words=30):
    """One copy per article over all corpora, so that they are disjoint; the first corpus keeps it.

    Articles that carry both labels are dropped, and so are texts too short to judge.
    """
    key = d["text"].map(opening)
    d = d[key.str.count(" ") >= min_words - 1]
    key = key[d.index]
    d = d[d.groupby(key)["label"].transform("nunique") == 1]
    return d[~key[d.index].duplicated()].reset_index(drop=True)


def random_split(d, seed):
    """60/20/20 within every corpus and class."""
    order = d.sample(frac=1, random_state=seed)
    g = order.groupby(["data", "label"])
    share = (g.cumcount() + .5) / g["label"].transform("size")
    return pd.cut(share, [0, .6, .8, 1], labels=["train", "valid", "test"]).astype(str).reindex(d.index)


def time_split(d, valid="2017-07-01", test="2017-10-01"):
    """ISOT only: past, then the third quarter of 2017, then the last one. Undated rows are left out."""
    part = pd.Series("train", index=d.index)
    part[d["date"] >= valid], part[d["date"] >= test] = "valid", "test"
    part[d["date"].isna() | (d["date"] < "2016-01-13")] = "unused"      # real articles start here
    return part
