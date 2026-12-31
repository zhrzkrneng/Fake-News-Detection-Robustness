"""Small models that see different things. Each returns a function from (texts, style) to P(fake)."""
import numpy as np
import xgboost as xgb
from scipy.sparse import csr_matrix, hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score


SETTINGS = dict(boost=dict(n_estimators=400, max_depth=4, learning_rate=.1, subsample=.8, colsample_bytree=.5,
                           tree_method="hist", early_stopping_rounds=20, eval_metric="logloss"),
                words=dict(min_df=3, max_features=50_000, sublinear_tf=True, token_pattern=r"(?u)\S+"),
                C=[1, 10], top_words=5000)


def boost(X, y, Xv, yv, seed):
    m = xgb.XGBClassifier(**SETTINGS["boost"], random_state=seed, n_jobs=1)
    m.fit(X, y, eval_set=[(Xv, yv)], verbose=False)
    return lambda Z: m.predict_proba(Z)[:, 1]


def fit_all(train, valid, seed):
    """train and valid are (texts, style matrix, labels). Vocabulary and settings never see test text."""
    (t, s, y), (tv, sv, yv) = train, valid
    length, style = boost(s[:, :1], y, sv[:, :1], yv, seed), boost(s, y, sv, yv, seed)
    vec = TfidfVectorizer(**SETTINGS["words"])
    X, Xv = vec.fit_transform(t), vec.transform(tv)
    fits = [LogisticRegression(C=c, max_iter=1000).fit(X, y) for c in SETTINGS["C"]]
    words = max(fits, key=lambda m: roc_auc_score(yv, m.decision_function(Xv)))
    top = np.argsort(-np.asarray(X.mean(axis=0)).ravel())[:SETTINGS["top_words"]]
    join = lambda A, b: hstack([A[:, top], csr_matrix(b)], format="csr")
    both = boost(join(X, s), y, join(Xv, sv), yv, seed)
    scorers = {"length": lambda t, s: length(s[:, :1]), "style": lambda t, s: style(s),
               "words": lambda t, s: words.predict_proba(vec.transform(t))[:, 1],
               "words + style": lambda t, s: both(join(vec.transform(t), s))}
    return scorers, (vec.get_feature_names_out(), words.coef_[0])


def scores(y, p):
    hit, y = p > .5, np.asarray(y)
    caught, passed = hit[y == 1].mean(), (~hit[y == 0]).mean()
    return dict(auc=roc_auc_score(y, p), accuracy=float((hit == y).mean()),
                balanced_accuracy=(caught + passed) / 2, fake_caught=caught, real_passed=passed, n=len(y))
