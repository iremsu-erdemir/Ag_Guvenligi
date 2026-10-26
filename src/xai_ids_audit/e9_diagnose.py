"""DIAGNOSTIC ONLY - E9 failed run: fold 03-19, LGBM, seed 1, ALL26_M5_SRC.

Nothing produced here enters the main E9 analysis. Outputs go to
results/E9/diagnostic_only/ and every file is labelled diagnostic_only.

Steps
 1. Re-fit the model with the unchanged E5 code path (models are not stored)
    and verify its confusion matrix against the stored E8 run.
 2. Re-create the identical explained rows / background rows of shap_e9.
 3. TreeExplainer(interventional) with check_additivity=False (diagnostic only).
 4. Compare expected_value[c] + sum_f phi[:, f, c] with the model's raw margin
    (LGBMClassifier.predict(raw_score=True)) - same class order, same (log-odds) scale.
    Tolerance = the one SHAP uses: |a-b| <= 1e-2 + 1e-2*|b| (np.allclose).
 5. Cross-check with LightGBM's native TreeSHAP (pred_contrib=True, path-dependent),
    which is additive by construction - only to localise the discrepancy.
Usage:  python -m xai_ids_audit.e9_diagnose [--check-additivity]
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd
import shap
from sklearn.metrics import confusion_matrix

from . import e1_pipeline as e1
from .e5_pipeline import group_of
from .error_analysis import fit_like_e5
from .paths import CONFIGS, RESULTS
from .shap_e3e6 import FOLD, N_BG, N_PER_CLASS, scaled_rows
from .shap_e9 import FS, stored_cm_e8

OUT = RESULTS / "E9" / "diagnostic_only"
MODEL, SEED = "LGBM", 1


def stats(d):
    d = np.asarray(d, dtype=float)
    return {"mean": float(d.mean()), "median": float(np.median(d)), "p90": float(np.quantile(d, 0.9)),
            "p95": float(np.quantile(d, 0.95)), "p99": float(np.quantile(d, 0.99)), "max": float(d.max())}


def main():
    import sys
    check = "--check-additivity" in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    cfg = json.loads((CONFIGS / "e8.json").read_text())
    feats = cfg["feature_sets"][FS]
    df = e1.load(cfg)
    df["GROUP"] = df.SOURCE_FILE.map(group_of)
    y = df[e1.LABEL].to_numpy()
    te = np.nonzero((df.GROUP == FOLD).to_numpy())[0]
    tr = np.nonzero((df.GROUP != FOLD).to_numpy())[0]
    expl = np.concatenate([np.random.default_rng(20261018).choice(te[y[te] == c], N_PER_CLASS, replace=False)
                           for c in e1.CLASSES])
    bg = np.random.default_rng(1000 + SEED).choice(tr, N_BG, replace=False)
    assert not np.isin(bg, expl).any() and np.isin(bg, tr).all() and np.isin(expl, te).all()

    clf, Xte, _, _ = fit_like_e5(df, tr, te, feats, MODEL, SEED)
    cm = confusion_matrix(y[te], clf.predict(Xte), labels=e1.CLASSES).tolist()
    verified = cm == stored_cm_e8()[("fold", MODEL, FS, SEED)]
    assert verified, "model not reproduced"
    Xbg, Xex = scaled_rows(df, tr, bg, feats), scaled_rows(df, tr, expl, feats)

    ex = shap.TreeExplainer(clf, data=Xbg, feature_perturbation="interventional")
    if check:   # E6-identical call; only tests whether the original error reproduces
        try:
            sv = np.asarray(ex.shap_values(Xex))
            res = {"label": "diagnostic_only", "check_additivity": True, "error": None}
        except Exception as err:   # noqa: BLE001
            res = {"label": "diagnostic_only", "check_additivity": True, "error": f"{type(err).__name__}: {err}"}
        res["model_verified_against_E8_confusion_matrix"] = verified
        (OUT / "diagnostic_only_fold_LGBM_s1_check_on.json").write_text(json.dumps(res, indent=1))
        print(json.dumps(res, indent=1))
        return
    sv = np.asarray(ex.shap_values(Xex, check_additivity=False))
    if sv.shape[0] == 3 and sv.shape[1] == len(Xex):
        sv = np.transpose(sv, (1, 2, 0))
    ev = np.asarray(ex.expected_value, dtype=float)
    raw = clf.predict(Xex, raw_score=True)                      # (n, 3) log-odds margins
    proba = clf.predict_proba(Xex)
    recon = ev[None, :] + sv.sum(axis=1)                        # (n, 3)
    diff = np.abs(recon - raw)
    tol = 1e-2 + 1e-2 * np.abs(raw)
    exceed = diff > tol
    row_exceed = exceed.any(axis=1)
    pred = np.asarray(clf.classes_)[raw.argmax(1)]
    # native LightGBM TreeSHAP (path-dependent) as cross-check
    contrib = clf.booster_.predict(Xex, pred_contrib=True)      # (n, 3*(f+1))
    k = len(feats) + 1
    native_recon = np.stack([contrib[:, c * k:(c + 1) * k].sum(1) for c in range(3)], axis=1)
    native_diff = np.abs(native_recon - raw)
    # expected value vs mean raw margin over the background
    bg_raw_mean = clf.predict(Xbg, raw_score=True).mean(0)

    yt = y[expl]
    by_class = {}
    for c in e1.CLASSES:
        m = yt == c
        by_class[c] = {"n": int(m.sum()), "rows_exceeding": int(row_exceed[m].sum()),
                       "abs_diff_max": float(diff[m].max())}
    by_pred = {c: {"n": int((pred == c).sum()), "rows_exceeding": int(row_exceed[pred == c].sum())}
               for c in e1.CLASSES}
    mag = np.abs(raw).max(1)
    bins = pd.cut(mag, [0, 5, 10, 20, 50, 1e9], include_lowest=True)
    by_mag = {str(b): {"n": int((bins == b).sum()), "rows_exceeding": int(row_exceed[bins == b].sum())}
              for b in bins.categories}
    out = {
        "label": "diagnostic_only - not part of the main E9 SHAP results",
        "condition": {"protocol": "fold", "fold": FOLD, "model": MODEL, "seed": SEED, "feature_set": FS,
                      "n_features": len(feats)},
        "versions": {"shap": shap.__version__, "lightgbm": __import__("lightgbm").__version__},
        "explainer": {"type": "TreeExplainer", "feature_perturbation": "interventional",
                      "background_rows": N_BG, "check_additivity": False,
                      "model_output_used_by_shap": str(getattr(ex, "model_output", None))},
        "model_verified_against_E8_confusion_matrix": verified,
        "scale_check": {
            "compared_output": "LGBMClassifier.predict(raw_score=True), log-odds, class order " + str(list(clf.classes_)),
            "expected_value": ev.tolist(), "mean_raw_margin_over_background": bg_raw_mean.tolist(),
            "raw_margin_quantiles_abs": stats(np.abs(raw).ravel()),
            "proba_rows_sum_to_1": bool(np.allclose(proba.sum(1), 1))},
        "n_explained": int(len(expl)),
        "tolerance": "|sum - output| <= 0.01 + 0.01*|output| (same as shap check_sum / np.allclose)",
        "cells_exceeding": int(exceed.sum()), "cells_total": int(exceed.size),
        "rows_exceeding_any_class": int(row_exceed.sum()),
        "rows_exceeding_fraction": float(row_exceed.mean()),
        "abs_diff_all_cells": stats(diff.ravel()),
        "abs_diff_exceeding_cells": stats(diff[exceed]) if exceed.any() else None,
        "exceeding_cells_per_output_class": {c: int(exceed[:, i].sum()) for i, c in enumerate(e1.CLASSES)},
        "by_true_class": by_class, "by_predicted_class": by_pred,
        "by_max_abs_raw_margin": by_mag,
        "native_lightgbm_treeshap_cross_check": {"abs_diff_max": float(native_diff.max()),
                                                 "abs_diff_mean": float(native_diff.mean())},
    }
    worst = np.argsort(-diff.max(1))[:10]
    out["worst_rows"] = [{"row": int(expl[i]), "true": str(yt[i]), "pred": str(pred[i]),
                          "raw": [round(float(v), 4) for v in raw[i]],
                          "shap_sum_plus_expected": [round(float(v), 4) for v in recon[i]]} for i in worst]
    (OUT / "diagnostic_only_fold_LGBM_s1.json").write_text(json.dumps(out, indent=1))
    np.savez_compressed(OUT / "diagnostic_only_shap_fold_LGBM_ALL26_M5_SRC_s1.npz",
                        shap=sv.astype(np.float32), rows=expl, raw=raw, recon=recon,
                        features=np.array(feats, dtype="U64"), label=np.array("diagnostic_only"))
    print(json.dumps({k: v for k, v in out.items() if k != "worst_rows"}, indent=1))


if __name__ == "__main__":
    main()
