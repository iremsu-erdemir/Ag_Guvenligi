"""Sanity checks for xai_ids_audit.metrics (run: python -m pytest tests -q, from project root
with src on PYTHONPATH, or python tests/test_metrics.py)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from xai_ids_audit.metrics import repo_metrics, standard_metrics  # noqa: E402

LABELS = ["Denial of Service", "None", "Port Scanning"]


def _random_case(seed, n=5000, err=0.3):
    rng = np.random.default_rng(seed)
    y = rng.choice(LABELS, size=n, p=[0.25, 0.62, 0.13])
    pred = y.copy()
    flip = rng.random(n) < err
    pred[flip] = rng.choice(LABELS, size=flip.sum())
    return y, pred


def test_repo_prec_rec_f1_equal_accuracy():
    for s in range(5):
        y, p = _random_case(s)
        r = repo_metrics(y, p, LABELS)
        acc = (y == p).mean()
        assert np.isclose(r["repo_Prec"], acc)
        assert np.isclose(r["repo_Rec"], acc)
        assert np.isclose(r["repo_F1"], acc)


def test_repo_acc_is_pooled_ovr_accuracy():
    for s in range(5):
        y, p = _random_case(s)
        r = repo_metrics(y, p, LABELS)
        acc = (y == p).mean()
        assert np.isclose(r["repo_Acc"], 1 - 2 * (1 - acc) / len(LABELS))


def test_paper_lightgbm_row_consistent():
    # Table 6, LightGBM top-15: Prec=Rec=F1=0.55 -> repo "Acc" should be ~0.70 (paper: 0.69)
    assert abs((1 - 2 * (1 - 0.55) / 3) - 0.70) < 1e-9


def test_standard_metrics_perfect():
    y = np.array(LABELS * 10)
    proba = np.eye(3)[[LABELS.index(v) for v in y]]
    m = standard_metrics(y, y, proba, LABELS)
    assert m["accuracy"] == 1 and m["mcc"] == 1 and m["macro_f1"] == 1 and m["auc_ovr_macro"] == 1


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
