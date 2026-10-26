"""Synthetic-data checks of the E1 protocol (no real data is used).
Run: python tests/test_protocol_leakage.py"""
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from xai_ids_audit.e1_pipeline import prepare, split_ids  # noqa: E402

CLASSES = ["Denial of Service", "None", "Port Scanning"]


def _df(n=3000, seed=0):
    rng = np.random.default_rng(seed)
    y = rng.choice(CLASSES, size=n, p=[0.2, 0.65, 0.15])
    return pd.DataFrame({"a": rng.normal(size=n) * 100, "b": rng.integers(0, 5, n).astype(float),
                         "ALERT": y})


def test_split_disjoint_stratified_and_shared():
    df = _df()
    tr, te = split_ids(df.ALERT, 0)
    assert len(np.intersect1d(tr, te)) == 0 and len(tr) + len(te) == len(df)
    p_all = df.ALERT.value_counts(normalize=True)
    p_te = df.ALERT.iloc[te].value_counts(normalize=True)
    assert (p_all - p_te).abs().max() < 0.01
    tr2, te2 = split_ids(df.ALERT, 0)          # same seed -> identical split for every feature set
    assert np.array_equal(te, te2)


def test_scaler_train_only_and_test_untouched():
    df = _df()
    tr, te = split_ids(df.ALERT, 1)
    # put an extreme value in the TEST part only: train scaling must ignore it
    df.loc[te[0], "a"] = 1e9
    Xtr, ytr, Xte, yte, info = prepare(df, ["a", "b"], tr, te, 1)
    assert Xtr["a"].max() <= 1.0 + 1e-12          # train scaled with train max
    assert Xte["a"].max() > 1.0                    # test value outside train range -> not refit
    assert Counter(yte) == Counter(df.ALERT.iloc[te])   # natural test distribution
    assert info["n_test"] == len(te)


def test_oversampling_train_only():
    df = _df()
    tr, te = split_ids(df.ALERT, 2)
    Xtr, ytr, Xte, yte, info = prepare(df, ["a", "b"], tr, te, 2)
    c = Counter(ytr)
    assert len(set(c.values())) == 1                       # train balanced
    assert len(yte) == len(te) and len(set(Counter(yte).values())) > 1   # test not balanced


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
