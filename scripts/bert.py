"""Fine-tune DistilBERT on one corpus, test on all: python -m scripts.bert [--trains isot] [--seeds 0]

A CPU cannot train on everything, so each run learns from a class-balanced sample of the training
articles and reads the first 128 word pieces. The sizes were fixed from the measured speed (3 seconds per
step on 4 cores), before any score. Finished runs in results/bert.jsonl are skipped.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from safetensors.torch import load_file
from transformers import BertTokenizerFast, DistilBertConfig, DistilBertForSequenceClassification

from newsrobust.data import random_split
from newsrobust.models import scores

OUT, WEIGHTS = Path("results/bert.jsonl"), Path("data/distilbert_st/distilbert-base-uncased")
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
    d, V = pd.read_pickle("cache/articles.pkl")
    y, tok = d["label"].to_numpy(), BertTokenizerFast(str(WEIGHTS / "vocab.txt"), do_lower_case=True)
    done = {(r["train"], r["level"], r["seed"])
            for r in map(json.loads, args.out.read_text().splitlines())} if args.out.exists() else set()

    def batches(texts, size):
        for i in range(0, len(texts), size):
            yield i, tok(list(texts[i:i + size]), truncation=True, max_length=128, padding=True, return_tensors="pt",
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
                opt = torch.optim.AdamW(m.parameters(), lr=3e-5, weight_decay=.01)
                steps, step = 2 * -(-len(rows) // 16), 0
                m.train()
                for _ in range(2):
                    rows = rng.permutation(rows)
                    for i, b in batches(text[rows], 16):
                        for g in opt.param_groups:
                            g["lr"] = 3e-5 * min((step + 1) / (.1 * steps), (steps - step) / (.9 * steps))
                        loss = m(**b, labels=torch.tensor(y[rows[i:i + 16]])).loss
                        opt.zero_grad(), loss.backward()
                        torch.nn.utils.clip_grad_norm_(m.parameters(), 1.)
                        opt.step()
                        step += 1
                out = []
                for test in CORPORA:
                    mask = (d["data"] == test).to_numpy() & ((part == "test") | (test == "buzzfeed"))
                    s = sample(mask, y, args.n_test, np.random.default_rng(seed))
                    r = dict(train=train, split="random", level=level, seed=seed, model="DistilBERT", test=test,
                             n_train=len(rows), **scores(y[s], predict(m, text[s])))
                    if test == "isot" and "isot" in train:
                        p = predict(m, V[level + " disguised"][0][s[y[s] == 1]])
                        r["disguised_fake_caught"] = float((p > .5).mean())
                    out.append(r)
                    print({k: r[k] for k in ("train", "level", "seed", "test", "auc", "accuracy")}, flush=True)
                with open(args.out, "a") as f:      # all at once, so that a stopped run is repeated in full
                    f.write("".join(json.dumps(r) + "\n" for r in out))


if __name__ == "__main__":
    main()
