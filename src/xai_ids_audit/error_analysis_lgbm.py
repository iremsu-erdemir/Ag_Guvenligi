"""Follow-up diagnosis of LightGBM (E5 settings, seed 0, ALL26_M4): why are test
PortScan rows assigned to Normal? No hyperparameter is changed.

Checks per eligible fold:
  * accuracy per class on the (natural, not oversampled) training rows;
  * test PortScan rows whose exact feature vector also occurs among training
    PortScan rows, and the model's prediction for them;
  * number of trees, magnitude of raw scores, and prediction as a function of
    the number of boosting iterations used (staged prediction; diagnostic only,
    NOT a model-selection step - nothing is chosen from it).
Usage:  python -m xai_ids_audit.error_analysis_lgbm
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from . import e1_pipeline as e1
from .e5_pipeline import group_of
from .error_analysis import ELIGIBLE, OUT, fit_like_e5
from .paths import CONFIGS


def main():
    cfg = json.loads((CONFIGS / "e5.json").read_text())
    df = e1.load(cfg)
    df["GROUP"] = df.SOURCE_FILE.map(group_of)
    feats = cfg["feature_sets"]["ALL26_M4"]
    res = {}
    for g in ELIGIBLE:
        te = np.nonzero((df.GROUP == g).to_numpy())[0]
        tr = np.nonzero((df.GROUP != g).to_numpy())[0]
        clf, Xte, Xte_raw, Xtr_raw = fit_like_e5(df, tr, te, feats, "LGBM", 0)
        ytr = df[e1.LABEL].iloc[tr].to_numpy()
        yte = df[e1.LABEL].iloc[te].to_numpy()
        from sklearn.preprocessing import MinMaxScaler
        sc = MinMaxScaler().fit(Xtr_raw)
        Xtr_s = pd.DataFrame(sc.transform(Xtr_raw), columns=feats)
        ptr = clf.predict(Xtr_s)
        train_acc = {c: float((ptr[ytr == c] == c).mean()) for c in e1.CLASSES}
        ps_train = set(map(tuple, Xtr_raw[ytr == "Port Scanning"].to_numpy()))
        ps_te_mask = yte == "Port Scanning"
        te_vecs = list(map(tuple, Xte_raw.to_numpy()))
        seen = np.array([ps_te_mask[i] and te_vecs[i] in ps_train for i in range(len(te_vecs))])
        pte = clf.predict(Xte)
        raw = clf.predict(Xte, raw_score=True)
        booster = clf.booster_
        staged = {}
        for k in (1, 5, 10, 25, 50, 100):
            if k <= booster.num_trees() // 3:
                pk = np.asarray(clf.classes_)[clf.predict_proba(Xte, num_iteration=k).argmax(1)]
                staged[k] = float((pk[ps_te_mask] == "Port Scanning").mean())
        res[g] = {
            "n_iterations": booster.num_trees() // 3,
            "train_accuracy_per_class_natural_rows": train_acc,
            "test_PS_rows": int(ps_te_mask.sum()),
            "test_PS_rows_with_vector_seen_in_train_PS": int(seen.sum()),
            "prediction_for_those_rows": {c: int((pte[seen] == c).sum()) for c in e1.CLASSES},
            "train_PS_rows_with_same_vectors_predicted_PS": None,
            "abs_raw_score_quantiles_test": {q: float(np.quantile(np.abs(raw), q)) for q in (0.5, 0.95, 1.0)},
            "test_PS_recall_by_iteration_diagnostic_only": staged,
        }
        if seen.any():
            sv = set(te_vecs[i] for i in np.nonzero(seen)[0])
            m = np.array([tuple(r) in sv for r in Xtr_raw.to_numpy()]) & (ytr == "Port Scanning")
            res[g]["train_PS_rows_with_same_vectors_predicted_PS"] = \
                float((ptr[m] == "Port Scanning").mean()) if m.any() else None
        print(g, json.dumps(res[g], default=float))
    (OUT / "lgbm_followup.json").write_text(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
