"""Load, deduplicate, clean and store the corpora: python -m scripts.prepare"""
import json
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

from newsrobust.clean import LEVELS
from newsrobust.data import load, remove_repeats
from newsrobust.features import style_matrix
from newsrobust.runs import fingerprint


def versions(texts):
    """Every cleaning level with its style features."""
    out = {}
    for name, f in LEVELS.items():
        t = [f(x) for x in texts]
        out[name] = (t, style_matrix(t))
    return out


def main():
    raw = load("data")
    d = remove_repeats(raw)
    with Pool(4) as pool:
        parts = pool.map(versions, np.array_split(d["text"].to_numpy(), 40))
    Path("cache").mkdir(exist_ok=True)
    V = {k: (np.array(sum((p[k][0] for p in parts), []), dtype=object), np.vstack([p[k][1] for p in parts]))
         for k in parts[0]}
    version = fingerprint(d, *(x for k in V for x in V[k]))
    pd.to_pickle((d, V, version), "cache/articles.pkl")

    def count(x):
        return x.groupby(["data", "label"]).size().unstack().rename(columns={0: "real", 1: "fake"})
    t = pd.concat({"before": count(raw), "after": count(d)}, axis=1)
    t.columns = ["_".join(c) for c in t.columns]
    Path("results").mkdir(exist_ok=True)
    Path("results/corpora.json").write_text(json.dumps({"data_version": version, **t.astype(int).to_dict("index")}, indent=1))
    print(t)


if __name__ == "__main__":
    main()
