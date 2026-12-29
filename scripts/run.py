"""Train on some corpora, test on all: python -m scripts.run [--seeds 0 1 2 3 4]

Finished runs in results/runs.jsonl are skipped.
"""
import argparse
import json
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

from newsrobust.clean import LEVELS
from newsrobust.data import random_split, time_split
from newsrobust.models import fit_all, scores

OUT = Path("results/runs.jsonl")
CORPORA = ["isot", "mcintire", "welfake_rest", "buzzfeed"]
TRAIN = ["isot", "mcintire", "welfake_rest", "isot+welfake_rest"]


def job(task):
    train, split, level, seed = task
    d, text = D, V[level]
    part = random_split(d, seed) if split == "random" else time_split(d[d["data"] == "isot"]).reindex(d.index)
    own = d["data"].isin(train.split("+"))
    y = d["label"].to_numpy()

    def take(mask, version=text):
        return version[0][mask], version[1][mask], y[mask]
    fits, (vocabulary, weights) = fit_all(take(own & (part == "train")), take(own & (part == "valid")), seed)
    rows, base = [], dict(train=train, split=split, level=level, seed=seed)
    for test in CORPORA if split == "random" else ["isot"]:
        # BuzzFeed is small and never trained on, so all of it is test data
        mask = (d["data"] == test) & ((part == "test") | (test == "buzzfeed"))
        t, s, yt = take(mask)
        for name, f in fits.items():
            r = dict(base, model=name, test=test, **scores(yt, f(t, s)))
            if test == "isot" and "isot" in train:
                td, sd, _ = take(mask & (d["label"] == 1), V[level + " disguised"])
                r["disguised_fake_caught"] = float((f(td, sd) > .5).mean())
            rows.append(r)
    order = np.argsort(weights)
    top = dict(base, fake=list(vocabulary[order[::-1][:25]]), real=list(vocabulary[order[:25]]))
    return rows, top


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=range(5))
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    global D, V
    D, V = pd.read_pickle("cache/articles.pkl")
    done = {(r["train"], r["split"], r["level"], r["seed"])
            for r in map(json.loads, OUT.read_text().splitlines())} if OUT.exists() else set()
    tasks = [(t, s, l, seed) for seed in args.seeds for l in LEVELS
             for t, s in [(t, "random") for t in TRAIN] + [("isot", "time")]]
    with Pool(args.jobs) as pool, open(OUT, "a") as f, open(OUT.with_name("top_words.jsonl"), "a") as g:
        for rows, top in pool.imap_unordered(job, [t for t in tasks if t not in done]):
            f.write("".join(json.dumps(r) + "\n" for r in rows)), f.flush()
            g.write(json.dumps(top) + "\n"), g.flush()
            print(top["train"], top["split"], top["level"], top["seed"], flush=True)


if __name__ == "__main__":
    main()
