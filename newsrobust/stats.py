"""Uncertainty over articles, which the spread over seeds does not show."""
import numpy as np


def weighted_auc(y, p, w):
    """ROC-AUC for each row of article weights w (resamples x articles); ties count one half."""
    order = np.argsort(p, kind="stable")
    starts = np.flatnonzero(np.r_[True, np.diff(p[order]) > 0])
    w = np.atleast_2d(w)[:, order].astype(float)
    fake = np.add.reduceat(w * (y[order] == 1), starts, axis=1)
    real = np.add.reduceat(w * (y[order] == 0), starts, axis=1)
    below = np.cumsum(real, axis=1) - real / 2
    return (fake * below).sum(1) / (fake.sum(1) * real.sum(1))


def paired_change(seeds, resamples=1000):
    """Mean AUC of two models over seeds and the 95% bootstrap interval of the change.

    seeds: one (article ids, labels, scores before, scores after) per seed. Articles are resampled, and an
    article has the same weight in every seed and for both models.
    """
    ids = np.unique(np.concatenate([s[0] for s in seeds]))
    w = np.random.default_rng(0).multinomial(len(ids), np.full(len(ids), 1 / len(ids)), resamples)
    w = np.vstack([np.ones(len(ids), int), w])
    before, after = (np.mean([weighted_auc(y, s[k], w[:, np.searchsorted(ids, i)]) for s in seeds
                              for i, y in [s[:2]]], axis=0) for k in (2, 3))
    d = after - before
    out = dict(before=before[0], after=after[0], change=d[0])
    for name, x in (("before_", before), ("after_", after), ("", d)):
        out[name + "low"], out[name + "high"] = np.percentile(x[1:], [2.5, 97.5])
    return {k: float(v) for k, v in out.items()}
