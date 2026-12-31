"""Train on some corpora, test on all: python -m scripts.run [--seeds 0 1 2 3 4]

Runs in results/runs.jsonl that were made with the same data and settings are skipped. The probabilities of
every test article go to cache/predictions/.
"""
import argparse
import json
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

from newsrobust.clean import DISGUISES, LEVELS
from newsrobust.data import random_split, time_split
from newsrobust.features import style_matrix
from newsrobust.models import SETTINGS, fit_all, scores
from newsrobust.runs import fingerprint, finished

OUT, PREDICTIONS = Path("results/runs.jsonl"), Path("cache/predictions")
CORPORA = ["isot", "mcintire", "welfake_rest", "buzzfeed"]
KEY = ["train", "split", "level", "seed"]
TRAIN = ["isot", "mcintire", "welfake_rest", "isot+welfake_rest"]


def job(task):
    train, split, level, seed = task
    d, text = D, V[level]
    part = random_split(d, seed) if split == "random" else time_split(d[d["data"] == "isot"]).reindex(d.index)
    own = d["data"].isin(train.split("+"))
    y = d["label"].to_numpy()

    def take(mask):
        return text[0][mask], text[1][mask], y[mask]
    fits, (vocabulary, weights) = fit_all(take(own & (part == "train")), take(own & (part == "valid")), seed)
    rows, kept = [], {}
    base = dict(train=train, split=split, level=level, seed=seed, version=VERSION, data_version=DATA_VERSION)
    for test in CORPORA if split == "random" else ["isot"]:
        # BuzzFeed is small and never trained on, so all of it is test data
        mask = (d["data"] == test) & ((part == "test") | (test == "buzzfeed"))
        t, s, yt = take(mask)
        ids = np.flatnonzero(mask)
        kept[f"{test}|ids"] = ids
        if test == "isot" and "isot" in train:
            dressed = {}
            for name, change in DISGUISES.items():
                td = np.array([LEVELS[level](change(x)) for x in V["raw"][0][ids[yt == 1]]], dtype=object)
                dressed[name] = td, style_matrix(td)
        for name, f in fits.items():
            p = kept[f"{test}|{name}"] = f(t, s)
            r = dict(base, model=name, test=test, test_articles=fingerprint(ids), **scores(yt, p))
            if test == "isot" and "isot" in train:
                r.update({k: float((f(*x) > .5).mean()) for k, x in dressed.items()})
            rows.append(r)
    order = np.argsort(weights)
    top = dict(base, fake=list(vocabulary[order[::-1][:25]]), real=list(vocabulary[order[:25]]))
    np.savez_compressed(PREDICTIONS / f"{VERSION} {train} {split} {level} {seed}.npz", **kept)
    return rows, top


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=range(5))
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    global D, V, VERSION, DATA_VERSION
    D, V, DATA_VERSION = pd.read_pickle("cache/articles.pkl")
    VERSION = fingerprint(DATA_VERSION, SETTINGS, random_split(D, 0), time_split(D[D["data"] == "isot"]))
    PREDICTIONS.mkdir(exist_ok=True)
    done = finished(OUT, KEY, VERSION)
    tasks = [(t, s, l, seed) for seed in args.seeds for l in LEVELS
             for t, s in [(t, "random") for t in TRAIN] + [("isot", "time")]]
    with Pool(args.jobs) as pool, open(OUT, "a") as f, open(OUT.with_name("top_words.jsonl"), "a") as g:
        for rows, top in pool.imap_unordered(job, [t for t in tasks if t not in done]):
            f.write("".join(json.dumps(r) + "\n" for r in rows)), f.flush()
            g.write(json.dumps(top) + "\n"), g.flush()
            print(top["train"], top["split"], top["level"], top["seed"], flush=True)


if __name__ == "__main__":
    main()
