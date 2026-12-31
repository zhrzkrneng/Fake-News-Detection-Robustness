"""How much full cleaning changes the AUC, with 95% intervals over articles: python -m scripts.changes

Uses the stored probabilities of scripts.run and scripts.bert, and stops if a run is missing.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

from newsrobust.stats import paired_change
from scripts.run import CORPORA, PREDICTIONS


def main():
    label = pd.read_pickle("cache/articles.pkl")[0]["label"].to_numpy()
    out = []
    for name, models in (("runs", ["words", "words + style"]), ("bert", ["DistilBERT"])):
        runs = pd.read_json(f"results/{name}.jsonl", lines=True).query("split == 'random'")
        for (version, data, train), g in runs.groupby(["version", "data_version", "train"], sort=False):
            for model in models:
                for test in CORPORA:
                    seeds = []
                    for seed in sorted(g["seed"].unique()):
                        raw, full = (np.load(PREDICTIONS / f"{version} {train} random {level} {seed}.npz")
                                     for level in ("raw", "full"))
                        ids = raw[f"{test}|ids"]
                        assert (ids == full[f"{test}|ids"]).all()
                        seeds.append((ids, label[ids], raw[f"{test}|{model}"], full[f"{test}|{model}"]))
                    out.append(dict(data_version=data, train=train, model=model, test=test, **paired_change(seeds)))
    Path("results/changes.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(out).round(3).to_string())


if __name__ == "__main__":
    main()
