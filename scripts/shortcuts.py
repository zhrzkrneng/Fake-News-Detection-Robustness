"""One-line rules without learning: how well do layout marks alone separate the classes?"""
import json
from pathlib import Path

import pandas as pd

RULES = {"Reuters dateline": r"(?s)^.{0,120}\(Reuters\)", "curly quote": "[“”‘’]",
         "double space": "  ", "no exclamation mark": None}


def main():
    d, _, version = pd.read_pickle("cache/articles.pkl")
    out = []
    for data, g in d.groupby("data"):
        for rule, pattern in RULES.items():
            has = g["text"].str.contains(pattern) if pattern else ~g["text"].str.contains("!")
            real, fake = has[g["label"] == 0].mean(), has[g["label"] == 1].mean()
            out.append(dict(data_version=version, data=data, rule=rule, share_of_real=real, share_of_fake=fake,
                            balanced_accuracy_if_real=(real + 1 - fake) / 2))
    Path("results/shortcuts.json").write_text(json.dumps(out, indent=1))
    print(pd.DataFrame(out).round(3).to_string())


if __name__ == "__main__":
    main()
