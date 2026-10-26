"""E3 (SHAP part) and E6 (explanation change / stability).

Models are re-fitted with exactly the E1 (random 70/30, seed s) and E5
(leave-one-file/period-out, fold 03-19, seed s) code paths and verified against
the stored confusion matrices. No tuning; test data is used only for
explanation, never for training or selection.

Design (fixed before looking at any SHAP output):
  * protocols: random (E1 split of seed s) and fold 03-19 (eligible fold with the
    largest minimum class count, chosen from test composition only);
  * feature sets: ALL26, ALL26_M4; models: RF, LGBM; seeds 0,1,2;
  * explanation rows: 300 per true class from the protocol's test set (fixed RNG
    20261018), identical across models/feature sets/seeds of a protocol;
  * background: 200 rows drawn (fixed RNG) from the natural, not oversampled,
    training rows of the protocol (same rows for all models of a protocol/seed);
  * explainer: shap.TreeExplainer(model, data=background,
    feature_perturbation="interventional"); RF output = class probability,
    LGBM output = raw margin (log-odds) -> magnitudes are not comparable across
    models, rankings are; check_additivity left on (default);
  * groups: G4 = {FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID};
    PORTS = {L4_SRC_PORT, L4_DST_PORT}. Group attribution = sum of member SHAP
    values per row and class (additivity of SHAP; this is the summed attribution,
    not an Owen/group-Shapley value).
Outputs: results/E6/shap_runs.jsonl (+ npz arrays), summaries by shap_e3e6_summarize.

Usage:  python -m xai_ids_audit.shap_e3e6
"""
from __future__ import annotations

import argparse
import json
import time

import numpy as np
import pandas as pd
import psutil
import shap
from sklearn.metrics import confusion_matrix

from . import e1_pipeline as e1
from .e5_pipeline import group_of
from .error_analysis import fit_like_e5
from .paths import CONFIGS, RESULTS

OUT = RESULTS / "E6"
FOLD = "03-19"
G4 = ["FIRST_SWITCHED", "LAST_SWITCHED", "TOTAL_FLOWS_EXP", "FLOW_ID"]
PORTS = ["L4_SRC_PORT", "L4_DST_PORT"]
N_PER_CLASS, N_BG = 300, 200


def stored_cm():
    d = {}
    for l in (RESULTS / "E1" / "runs.jsonl").read_text().splitlines():
        r = json.loads(l)
        d[("random", r["model"], r["feature_set"], r["seed"])] = r["eval"]["test_natural"]["confusion_matrix"]
    for l in (RESULTS / "E5" / "runs.jsonl").read_text().splitlines():
        r = json.loads(l)
        if r["fold"] == FOLD:
            d[("fold", r["model"], r["feature_set"], r["seed"])] = r["eval"]["confusion_matrix"]
    return d


def fit_like_e1(df, tr, te, feats, model, seed):
    Xtr, ytr, Xte, yte, info = e1.prepare(df, feats, tr, te, seed)
    clf = e1.make_model(model, seed)
    clf.fit(Xtr, ytr)
    return clf, Xte


def scaled_rows(df, tr, rows, feats):
    from sklearn.preprocessing import MinMaxScaler
    sc = MinMaxScaler().fit(df.iloc[tr][feats].astype("float64"))
    return pd.DataFrame(sc.transform(df.iloc[rows][feats].astype("float64")), columns=feats)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", nargs="+", type=int, default=[0, 1, 2])
    ap.add_argument("--models", nargs="+", default=["RF", "LGBM"])
    ap.add_argument("--protocols", nargs="+", default=["random", "fold"])
    ap.add_argument("--out", default="shap_runs.jsonl")
    args = ap.parse_args(argv)
    OUT.mkdir(parents=True, exist_ok=True)
    cfg = json.loads((CONFIGS / "e5.json").read_text())   # same data/feature sets as E1 for ALL26/M4
    df = e1.load(cfg)
    df["GROUP"] = df.SOURCE_FILE.map(group_of)
    y = df[e1.LABEL].to_numpy()
    cms = stored_cm()
    rng = np.random.default_rng(20261018)
    done = set()
    outp = OUT / args.out
    if outp.exists():
        done = {(r["protocol"], r["model"], r["feature_set"], r["seed"])
                for r in map(json.loads, outp.read_text().splitlines())}
    for protocol in args.protocols:
        for seed in args.seeds:
            if protocol == "random":
                tr, te = e1.split_ids(df[e1.LABEL], seed)
                # explanation rows fixed per protocol: drawn from the seed-0 test set
                te0 = e1.split_ids(df[e1.LABEL], 0)[1]
            else:
                te = np.nonzero((df.GROUP == FOLD).to_numpy())[0]
                tr = np.nonzero((df.GROUP != FOLD).to_numpy())[0]
                te0 = te
            r_ex = np.random.default_rng(20261018)
            expl = np.concatenate([r_ex.choice(te0[y[te0] == c], N_PER_CLASS, replace=False)
                                   for c in e1.CLASSES])
            if protocol == "random" and seed != 0:
                # seed-s model must not have trained on these rows
                expl = expl[np.isin(expl, te)]
            r_bg = np.random.default_rng(1000 + seed)
            bg = r_bg.choice(tr, N_BG, replace=False)
            for fs in ("ALL26", "ALL26_M4"):
                feats = cfg["feature_sets"][fs]
                for model in args.models:
                    key = (protocol, model, fs, seed)
                    if key in done:
                        continue
                    t0 = time.time()
                    if protocol == "random":
                        clf, Xte = fit_like_e1(df, tr, te, feats, model, seed)
                    else:
                        clf, Xte, _, _ = fit_like_e5(df, tr, te, feats, model, seed)
                    pred = clf.predict(Xte)
                    cm = confusion_matrix(y[te], pred, labels=e1.CLASSES).tolist()
                    verified = cm == cms[(protocol, model, fs, seed)]
                    Xbg = scaled_rows(df, tr, bg, feats)
                    Xex = scaled_rows(df, tr, expl, feats)
                    expl_obj = shap.TreeExplainer(clf, data=Xbg, feature_perturbation="interventional")
                    sv = np.asarray(expl_obj.shap_values(Xex))        # (n, f, k)
                    if sv.ndim == 3 and sv.shape[0] == len(e1.CLASSES) and sv.shape[1] == len(Xex):
                        sv = np.transpose(sv, (1, 2, 0))
                    assert sv.shape == (len(Xex), len(feats), len(e1.CLASSES)), sv.shape
                    classes = list(clf.classes_)
                    assert classes == e1.CLASSES
                    tag = f"{protocol}_{model}_{fs}_s{seed}"
                    np.savez_compressed(OUT / f"shap_{tag}.npz", shap=sv.astype(np.float32),
                                        rows=expl, y=y[expl], pred=clf.predict(Xex),
                                        features=np.array(feats), expected=np.asarray(expl_obj.expected_value))
                    rec = {"protocol": protocol, "model": model, "feature_set": fs, "seed": seed,
                           "fold": FOLD if protocol == "fold" else None,
                           "model_verified_against_stored_confusion_matrix": verified,
                           "n_explained": int(len(expl)), "n_background": N_BG,
                           "explainer": "TreeExplainer interventional",
                           "model_output": "probability" if model == "RF" else "raw margin (log-odds)",
                           "shap_file": f"shap_{tag}.npz", "seconds": round(time.time() - t0, 1),
                           "rss_MB": round(psutil.Process().memory_info().rss / 1e6)}
                    with open(outp, "a", encoding="utf-8") as f:
                        f.write(json.dumps(rec) + "\n")
                    print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
