"""Fine-tune DistilBERT on one corpus, test on all: python -m scripts.bert [--trains isot] [--seeds 0]

A CPU cannot train on everything, so each run learns from a class-balanced sample of the training
articles and reads the first 128 word pieces. The sizes were fixed from the measured speed (3 seconds per
step on 4 cores), before any score. Runs in results/bert.jsonl made with the same data and
settings are skipped. The probabilities of every test article go to cache/predictions/.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from safetensors.torch import load_file
from transformers import BertTokenizerFast, DistilBertConfig, DistilBertForSequenceClassification

from newsrobust.clean import DISGUISES, LEVELS
from newsrobust.data import random_split
from newsrobust.models import scores
from newsrobust.runs import fingerprint, finished

OUT, WEIGHTS = Path("results/bert.jsonl"), Path("data/distilbert_st/distilbert-base-uncased")
PREDICTIONS = Path("cache/predictions")
SETTINGS = dict(pieces=128, epochs=2, batch=16, lr=3e-5, weight_decay=.01, warmup=.1)
CORPORA = ["isot", "mcintire", "welfake_rest", "buzzfeed"]


def new_model():
    m = DistilBertForSequenceClassification(DistilBertConfig(num_labels=2))
    state = load_file(WEIGHTS / "model.safetensors")
    lost = m.load_state_dict(state, strict=False)
    assert all(k.startswith(("pre_classifier", "classifier")) for k in lost.missing_keys), lost.missing_keys
    return m


def sample(mask, y, n, rng):
    """n articles, half of each class, or as many as there are."""
    k = min(n // 2, *(int((mask & (y == c)).sum()) for c in (0, 1)))
    return rng.permutation(np.concatenate([rng.choice(np.flatnonzero(mask & (y == c)), k, False) for c in (0, 1)]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trains", nargs="+", default=["isot", "isot+welfake_rest"])
    ap.add_argument("--levels", nargs="+", default=["raw", "full"])
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    ap.add_argument("--n-train", type=int, default=1600)
    ap.add_argument("--n-test", type=int, default=400)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    d, V, data_version = pd.read_pickle("cache/articles.pkl")
    version = fingerprint(data_version, SETTINGS, args.n_train, args.n_test, random_split(d, 0))
    PREDICTIONS.mkdir(exist_ok=True)
    y, tok = d["label"].to_numpy(), BertTokenizerFast(str(WEIGHTS / "vocab.txt"), do_lower_case=True)
    done = finished(args.out, ["train", "level", "seed"], version)

    def batches(texts, size):
        for i in range(0, len(texts), size):
            yield i, tok(list(texts[i:i + size]), truncation=True, max_length=SETTINGS["pieces"], padding=True, return_tensors="pt",
                         return_token_type_ids=False)

    def predict(m, texts):
        m.eval()
        with torch.inference_mode():
            return np.concatenate([m(**b).logits.softmax(1)[:, 1].numpy() for _, b in batches(texts, 64)])

    for seed in args.seeds:
        part = random_split(d, seed).to_numpy()
        for train in args.trains:
            for level in args.levels:
                if (train, level, seed) in done:
                    continue
                torch.manual_seed(seed)
                rng, text, m = np.random.default_rng(seed), V[level][0], new_model()
                own = d["data"].isin(train.split("+")).to_numpy()
                rows = sample(own & (part == "train"), y, args.n_train, rng)
                opt = torch.optim.AdamW(m.parameters(), lr=SETTINGS["lr"], weight_decay=SETTINGS["weight_decay"])
                size, warm = SETTINGS["batch"], SETTINGS["warmup"]
                steps, step = SETTINGS["epochs"] * -(-len(rows) // size), 0
                m.train()
                for _ in range(SETTINGS["epochs"]):
                    rows = rng.permutation(rows)
                    for i, b in batches(text[rows], size):
                        for g in opt.param_groups:
                            g["lr"] = SETTINGS["lr"] * min((step + 1) / (warm * steps), (steps - step) / ((1 - warm) * steps))
                        loss = m(**b, labels=torch.tensor(y[rows[i:i + size]])).loss
                        opt.zero_grad(), loss.backward()
                        torch.nn.utils.clip_grad_norm_(m.parameters(), 1.)
                        opt.step()
                        step += 1
                out, kept = [], {}
                for test in CORPORA:
                    mask = (d["data"] == test).to_numpy() & ((part == "test") | (test == "buzzfeed"))
                    s = sample(mask, y, args.n_test, np.random.default_rng(seed))
                    p = predict(m, text[s])
                    kept[f"{test}|ids"], kept[f"{test}|DistilBERT"] = s, p
                    r = dict(train=train, split="random", level=level, seed=seed, version=version,
                             data_version=data_version, model="DistilBERT", test=test,
                             test_articles=fingerprint(s), n_train=len(rows), **scores(y[s], p))
                    if test == "isot" and "isot" in train:
                        for name, change in DISGUISES.items():
                            dressed = [LEVELS[level](change(x)) for x in V["raw"][0][s[y[s] == 1]]]
                            r[name] = float((predict(m, dressed) > .5).mean())
                    out.append(r)
                    print({k: r[k] for k in ("train", "level", "seed", "test", "auc", "accuracy")}, flush=True)
                np.savez_compressed(PREDICTIONS / f"{version} {train} random {level} {seed}.npz", **kept)
                with open(args.out, "a") as f:      # all at once, so that a stopped run is repeated in full
                    f.write("".join(json.dumps(r) + "\n" for r in out))


if __name__ == "__main__":
    main()
