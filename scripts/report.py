"""Rebuild results/tables.md and the figures from the raw runs: python -m scripts.report"""
import json
from pathlib import Path

import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from newsrobust.runs import one_version  # noqa: E402

RES = Path("results")
LEVELS = ["raw", "dateline", "full"]
CORPORA = {"isot": "ISOT", "mcintire": "McIntire", "welfake_rest": "WELFake remainder", "buzzfeed": "BuzzFeed"}
INK, SOFT, GRID, BLUE, ORANGE = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230"


def cell(x):
    return f"{x.mean():.3f} ± {x.std():.3f}" if len(x) > 1 else f"{x.mean():.3f}"


def pivot(d, columns, value):
    return d.pivot_table(index=["train", "model", "level"], columns=columns, values=value, aggfunc=cell,
                         observed=True, sort=False).fillna("")


def style(ax):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#c2c2c2")
    ax.tick_params(length=0, colors=SOFT)
    ax.set_axisbelow(True)


def transfer_figure(d):
    d = d[(d["train"] == "isot") & (d["model"] == "words + style") & (d["split"] == "random")]
    m = d.pivot_table(index="test", columns="level", values="auc", observed=True)
    fig, ax = plt.subplots(figsize=(7.2, 3.1), dpi=200)
    style(ax)
    ax.grid(axis="x", color=GRID, lw=.8)
    ax.axvline(.5, color=SOFT, lw=1.5, ls=(0, (6, 4)), zorder=1)
    ax.text(.5, -.72, "chance 0.5", color=SOFT, ha="center", va="center", fontsize=8,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    for i, k in enumerate(CORPORA):
        a, b = m.loc[k, "raw"], m.loc[k, "full"]
        ax.plot([a, b], [i, i], color="#c2c2c2", lw=2, zorder=2)
        close = abs(a - b) < .03
        for x, c, name, side in ((a, BLUE, "raw text", -1 if a < b else 1), (b, ORANGE, "full cleaning", 1 if a < b else -1)):
            ax.scatter(x, i, s=70, color=c, edgecolor="white", lw=1.5, zorder=3, label=name if i == 0 else None)
            if not close:
                ax.annotate(f"{x:.2f}", (x, i), (side * 8, 0), textcoords="offset points", va="center",
                            ha="left" if side > 0 else "right", color=INK, fontsize=9)
        if close:
            ax.annotate(f"{a:.2f} and {b:.2f}", (min(a, b), i), (-8, 0), textcoords="offset points", va="center",
                        ha="right", color=INK, fontsize=9)
    ax.set_yticks(range(4), [CORPORA[k] + (" (own test part)" if k == "isot" else "") for k in CORPORA], color=INK)
    ax.set(xlim=(.2, 1.03), ylim=(3.5, -1), xlabel="ROC-AUC, mean of the seeds")
    ax.xaxis.label.set_color(SOFT)
    ax.set_title("Trained on ISOT: perfect at home, much weaker on other corpora", loc="left", color=INK, fontsize=11)
    ax.legend(frameon=False, ncols=2, loc="upper center", bbox_to_anchor=(.45, -.2), labelcolor=SOFT, fontsize=9)
    fig.savefig(RES / "figures/transfer.png", bbox_inches="tight", facecolor="white")


def quote_figure():
    q = json.loads((RES / "audit.json").read_text())["share of real ISOT articles with curly quotes, by quarter"]
    fig, ax = plt.subplots(figsize=(7.2, 2.7), dpi=200)
    style(ax)
    ax.grid(axis="y", color=GRID, lw=.8)
    ax.plot(list(q), list(q.values()), color=BLUE, lw=2)
    ax.scatter(list(q)[-1], list(q.values())[-1], s=60, color=BLUE, edgecolor="white", lw=1.5, zorder=3)
    for i in (0, len(q) - 1):
        ax.annotate(f"{list(q.values())[i]:.0%}", (i, list(q.values())[i]), (0, 8), textcoords="offset points",
                    ha="center", color=INK, fontsize=9)
    ax.set(ylim=(0, 1.12), yticks=[0, .5, 1])
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0%}")
    ax.set_title("Share of real ISOT articles with curly quotes (fake articles: 0% throughout)", loc="left",
                 color=INK, fontsize=11)
    fig.savefig(RES / "figures/quotes.png", bbox_inches="tight", facecolor="white")


def main():
    files = [pd.read_json(p, lines=True) for p in (RES / "runs.jsonl", RES / "bert.jsonl") if p.exists()]
    for f in files:
        one_version(f, "version")
    d, changes = pd.concat(files), pd.read_json(RES / "changes.json")
    one_version(pd.concat([d, changes, pd.read_json(RES / "shortcuts.json")]), "data_version")
    d["level"] = pd.Categorical(d["level"], LEVELS)
    d["test"] = pd.Categorical(d["test"], list(CORPORA))
    d = d.sort_values(["train", "model", "level"])
    out = ["Cells are mean ± standard deviation over seeds. Built by `scripts/report.py`.", ""]

    def add(title, t):
        out.extend([f"## {title}", "", t.reset_index().to_markdown(index=False), ""])

    random, time = d[d["split"] == "random"], d[d["split"] == "time"]
    for value, name in (("auc", "ROC-AUC"), ("balanced_accuracy", "Balanced accuracy"), ("accuracy", "Accuracy")):
        add(f"{name} by test corpus", pivot(random, "test", value))
    own = d[(d["test"] == "isot") & d["train"].str.contains("isot") & (d["split"] == "random")]
    caught = own.melt(["train", "model", "level"], ["fake_caught", "dateline_only_fake_caught", "punctuation_only_fake_caught",
                                                     "disguised_fake_caught"], "articles")
    add("ISOT fake articles caught, plain and dressed as Reuters reports", pivot(caught, "articles", "value"))
    both = pd.concat([time, random[(random["test"] == "isot") & (random["train"] == "isot")
                                   & (random["model"] != "DistilBERT")]])
    for value, name in (("auc", "ROC-AUC"), ("balanced_accuracy", "Balanced accuracy")):
        add(f"ISOT, random split against training on the past: {name}", pivot(both, "split", value))
    changes["change [95% interval]"] = [f"{c:+.3f} [{a:+.3f}, {b:+.3f}]" for c, a, b in
                                        changes[["change", "low", "high"]].to_numpy()]
    for k in ("before", "after"):
        changes[k] = [f"{m:.3f} [{a:.3f}, {b:.3f}]" for m, a, b in changes[[k, k + "_low", k + "_high"]].to_numpy()]
    changes["test"] = changes["test"].map(CORPORA)
    add("Change of the ROC-AUC from raw text to full cleaning, 95% bootstrap intervals over articles",
        changes[["train", "model", "test", "before", "after", "change [95% interval]"]].set_index("train"))
    (RES / "tables.md").write_text("\n".join(out))
    (RES / "figures").mkdir(exist_ok=True)
    transfer_figure(random)
    quote_figure()


if __name__ == "__main__":
    main()
