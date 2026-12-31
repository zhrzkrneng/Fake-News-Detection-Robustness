import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from newsrobust.runs import fingerprint, finished, one_version
from newsrobust.stats import paired_change, weighted_auc
from sklearn.metrics import roc_auc_score


def test_fingerprint_changes_with_any_content():
    d = pd.DataFrame({"text": ["a", "b"], "label": [0, 1]})
    x = np.arange(4.)
    base = fingerprint(d, x, {"trees": 400})
    assert base == fingerprint(d.copy(), x.copy(), {"trees": 400})
    assert len({base, fingerprint(d.assign(text=["a", "c"]), x, {"trees": 400}), fingerprint(d, x + 1, {"trees": 400}),
                fingerprint(d, x, {"trees": 401}), fingerprint(d.iloc[:1], x, {"trees": 400})}) == 5


def test_a_run_counts_as_finished_only_for_the_same_version(tmp_path):
    out = tmp_path / "runs.jsonl"
    assert finished(out, ["seed"], "v1") == set()
    out.write_text(json.dumps({"seed": 0, "version": "v1"}) + "\n" + json.dumps({"seed": 1, "version": "v0"}) + "\n"
                   + json.dumps({"seed": 2}) + "\n")
    assert finished(out, ["seed"], "v1") == {(0,)}


def test_mixed_versions_are_refused():
    one_version(pd.DataFrame({"data_version": ["a", "a"]}), "data_version")
    for bad in (["a", "b"], ["a", None]):
        with pytest.raises(ValueError):
            one_version(pd.DataFrame({"data_version": bad}), "data_version")
    with pytest.raises(ValueError):
        one_version(pd.DataFrame({"x": [1]}), "data_version")


def test_weighted_auc_matches_scikit_learn_with_ties():
    rng = np.random.default_rng(0)
    y, p, w = rng.integers(0, 2, 300), rng.integers(0, 20, 300) / 20, rng.poisson(1, (3, 300))
    expected = [roc_auc_score(y, p, sample_weight=k) for k in w]
    assert np.allclose(weighted_auc(y, p, w), expected)


def test_paired_change_finds_a_real_difference_and_none_where_there_is_none():
    rng = np.random.default_rng(1)
    ids, y = np.arange(600), np.arange(600) % 2
    weak, strong = y * .5 + rng.normal(size=600), y * 2 + rng.normal(size=600)
    r = paired_change([(ids, y, weak, strong)])
    assert r["low"] > 0 and r["low"] < r["change"] < r["high"]
    r = paired_change([(ids, y, weak, weak)])
    assert r["change"] == r["low"] == r["high"] == 0


@pytest.mark.parametrize("name", ["runs", "bert"])
def test_published_rows_share_one_version_and_the_same_test_articles(name):
    path = Path("results") / f"{name}.jsonl"
    if not path.exists():
        pytest.skip("not trained yet")
    d = pd.read_json(path, lines=True)
    one_version(d, "version")
    one_version(d, "data_version")
    assert (d.groupby(["split", "test"])["n"].nunique() == 1).all()
    assert (d.groupby(["split", "test", "seed"])["test_articles"].nunique() == 1).all()
