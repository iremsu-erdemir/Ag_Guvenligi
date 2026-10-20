"""Error analysis of E1/E5 (no new models, no tuning).

1. Confusion matrices per fold / seed from the stored runs (E5 runs.jsonl, E1 runs.jsonl).
2. Re-fits the E5 seed-0 models with exactly the E5 code path (same data, rows,
   preprocessing, hyperparameters, seed) to obtain predicted probabilities, and
   verifies each re-fit by comparing its confusion matrix with the stored one.
3. LightGBM / PortScan: where PortScan test rows go, probability distributions,
   LightGBM split-gain importance.
4. RF / DoS 03-15: probabilities and feature profile vs. DoS of the other eligible
   groups and vs. training Normal.
5. Train-vs-test distribution differences per fold and class (two-sample KS
   statistic per feature; descriptive only).

Usage:  python -m xai_ids_audit.error_analysis
Outputs: results/error_analysis/*
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd
from imblearn.over_sampling import RandomOverSampler
from scipy.stats import ks_2samp
from sklearn.metrics import confusion_matrix
from sklearn.preprocessing import MinMaxScaler

from . import e1_pipeline as e1
from .e5_pipeline import group_of
from .paths import CONFIGS, RESULTS

OUT = RESULTS / "error_analysis"
CLASSES = e1.CLASSES
SHORT = {"Denial of Service": "DoS", "None": "Normal", "Port Scanning": "PortScan"}
ELIGIBLE = ["03-15", "03-16", "03-19", "03-20"]


def stored_confusions():
    rows = []
    for name in ("E5", "E1"):
        for l in (RESULTS / name / "runs.jsonl").read_text().splitlines():
            r = json.loads(l)
            ev = r["eval"] if name == "E5" else r["eval"]["test_natural"]
            rows.append({"exp": name, "fold": r.get("fold", "random70/30"), "model": r["model"],
                         "feature_set": r["feature_set"], "seed": r["seed"],
                         "cm": ev["confusion_matrix"]})
    return pd.DataFrame(rows)


def fit_like_e5(df, tr, te, feats, model, seed):
    """Identical to the e5_pipeline code path for non-dummy models."""
    Xtr_raw = df.iloc[tr][feats].astype("float64").reset_index(drop=True)
    Xte_raw = df.iloc[te][feats].astype("float64").reset_index(drop=True)
    scaler = MinMaxScaler().fit(Xtr_raw)
    Xtr = pd.DataFrame(scaler.transform(Xtr_raw), columns=feats)
    Xte = pd.DataFrame(scaler.transform(Xte_raw), columns=feats)
    ros = RandomOverSampler(sampling_strategy="not majority", random_state=seed)
    xo, yo = ros.fit_resample(Xtr.to_numpy(), df[e1.LABEL].iloc[tr].to_numpy())
    clf = e1.make_model(model, seed)
    clf.fit(pd.DataFrame(xo, columns=feats), yo)
    return clf, Xte, Xte_raw, Xtr_raw


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cms = stored_confusions()
    # ---- 1. confusion matrices (markdown, row-normalised + counts), seed 0 and seed-summed
    md = ["# Confusion matrices (rows = true DoS/Normal/PortScan, cols = predicted)\n",
          "Source: stored results/E5/runs.jsonl and results/E1/runs.jsonl (not recomputed).\n"]
    for exp in ("E1", "E5"):
        for model in ("RF", "LGBM"):
            for fs in ("ALL26", "ALL26_M3", "ALL26_M4", "THREE", "FS"):
                sub = cms[(cms.exp == exp) & (cms.model == model) & (cms.feature_set == fs)]
                for fold, g in sub.groupby("fold"):
                    tot = np.sum([np.array(c) for c in g.cm], axis=0)
                    rown = tot / np.maximum(tot.sum(1, keepdims=True), 1)
                    cells = "; ".join(
                        f"{SHORT[CLASSES[i]]}→[" + ", ".join(f"{rown[i, j]:.3f}" for j in range(3)) + f"] (n={tot[i].sum() // len(g)})"
                        for i in range(3))
                    md.append(f"- {exp} {model} {fs} fold {fold} (sum over {len(g)} seeds, row-normalised): {cells}")
    (OUT / "confusion_matrices.md").write_text("\n".join(md), encoding="utf-8")

    # ---- 2. re-fit E5 seed-0 models
    cfg = json.loads((CONFIGS / "e5.json").read_text())
    df = e1.load(cfg)
    df["GROUP"] = df.SOURCE_FILE.map(group_of)
    stored = {(r["fold"], r["model"], r["feature_set"], r["seed"]): r["eval"]["confusion_matrix"]
              for r in map(json.loads, (RESULTS / "E5" / "runs.jsonl").read_text().splitlines())}
    report = {"refit_verification": [], "lgbm_portscan": {}, "rf_dos_0315": {}, "ks_shift": {}}
    M4 = cfg["feature_sets"]["ALL26_M4"]
    for g in ELIGIBLE:
        te = np.nonzero((df.GROUP == g).to_numpy())[0]
        tr = np.nonzero((df.GROUP != g).to_numpy())[0]
        yte = df[e1.LABEL].iloc[te].to_numpy()
        for model, fs in (("LGBM", "ALL26_M4"), ("RF", "ALL26_M4"), ("LGBM", "ALL26"), ("RF", "ALL26")):
            feats = cfg["feature_sets"][fs]
            clf, Xte, Xte_raw, Xtr_raw = fit_like_e5(df, tr, te, feats, model, 0)
            proba = clf.predict_proba(Xte)
            pred = np.asarray(clf.classes_)[proba.argmax(1)]
            pred_e5 = clf.predict(Xte)
            cm = confusion_matrix(yte, pred_e5, labels=CLASSES).tolist()
            ok = cm == stored[(g, model, fs, 0)]
            report["refit_verification"].append({"fold": g, "model": model, "feature_set": fs,
                                                 "confusion_matrix_identical_to_E5": ok,
                                                 "argmax_equals_predict": bool((pred == pred_e5).all())})
            cls_idx = {c: i for i, c in enumerate(clf.classes_)}
            # ---- 3. PortScan rows (LightGBM and RF, M4 and ALL26)
            ps = yte == "Port Scanning"
            pp = proba[ps]
            report["lgbm_portscan"].setdefault(f"{model}|{fs}", {})[g] = {
                "n_portscan_test": int(ps.sum()),
                "assigned_to": {SHORT[c]: int((pred_e5[ps] == c).sum()) for c in CLASSES},
                "recall": float((pred_e5[ps] == "Port Scanning").mean()),
                "P(PortScan)_quantiles": {q: float(np.quantile(pp[:, cls_idx["Port Scanning"]], q))
                                          for q in (0.05, 0.25, 0.5, 0.75, 0.95)},
                "P(Normal)_median": float(np.median(pp[:, cls_idx["None"]])),
                "P(DoS)_median": float(np.median(pp[:, cls_idx["Denial of Service"]])),
            }
            if model == "LGBM" and fs == "ALL26_M4":
                imp = pd.Series(clf.booster_.feature_importance("gain"), index=feats)
                report["lgbm_portscan"][f"{model}|{fs}"][g]["top_gain_features"] = \
                    (imp / imp.sum()).sort_values(ascending=False).head(8).round(4).to_dict()
            if g == "03-15" and model == "RF":
                dos = yte == "Denial of Service"
                pd_ = proba[dos]
                report["rf_dos_0315"][fs] = {
                    "n": int(dos.sum()),
                    "assigned_to": {SHORT[c]: int((pred_e5[dos] == c).sum()) for c in CLASSES},
                    "P(DoS)_quantiles": {q: float(np.quantile(pd_[:, cls_idx["Denial of Service"]], q))
                                         for q in (0.05, 0.5, 0.95)},
                    "P(Normal)_median": float(np.median(pd_[:, cls_idx["None"]]))}
        # ---- 5. KS train-vs-test per class on M4 features (raw values)
        ytr = df[e1.LABEL].iloc[tr].to_numpy()
        Xtr_raw = df.iloc[tr][M4].astype("float64")
        Xte_raw = df.iloc[te][M4].astype("float64")
        report["ks_shift"][g] = {}
        for c in CLASSES:
            a, b = Xtr_raw[ytr == c], Xte_raw[yte == c]
            ks = {f: float(ks_2samp(a[f], b[f]).statistic) for f in M4}
            top = dict(sorted(ks.items(), key=lambda kv: -kv[1])[:6])
            report["ks_shift"][g][SHORT[c]] = {"n_train": int(len(a)), "n_test": int(len(b)),
                                              "top_KS": {k: round(v, 3) for k, v in top.items()},
                                              "median_KS_all_features": round(float(np.median(list(ks.values()))), 3)}
        # test PortScan vs train Normal / train PortScan on the most-used LGBM features
        if g in ("03-19", "03-20"):
            ps_te = Xte_raw[yte == "Port Scanning"]
            comp = {}
            for f in ("L4_SRC_PORT", "L4_DST_PORT", "TCP_WIN_MAX_IN", "TCP_FLAGS", "IN_BYTES",
                      "FLOW_DURATION_MILLISECONDS"):
                comp[f] = {"test_PS_median": float(ps_te[f].median()),
                           "train_PS_median": float(Xtr_raw[ytr == "Port Scanning"][f].median()),
                           "train_Normal_median": float(Xtr_raw[ytr == "None"][f].median()),
                           "frac_test_PS_within_train_PS_range": float(ps_te[f].between(
                               Xtr_raw[ytr == "Port Scanning"][f].min(),
                               Xtr_raw[ytr == "Port Scanning"][f].max()).mean())}
            report["lgbm_portscan"].setdefault("feature_comparison", {})[g] = comp

    # ---- 4. DoS 03-15 profile vs other eligible groups (raw values, M4 features)
    d = df[df[e1.LABEL] == "Denial of Service"]
    prof = d.groupby("GROUP")[M4].median().loc[ELIGIBLE].T
    prof.to_csv(OUT / "dos_median_profile_by_group.csv")
    exact = set(map(tuple, df[(df[e1.LABEL] == "None") & (df.GROUP != "03-15")][M4].to_numpy()))
    d15 = d[d.GROUP == "03-15"][M4].to_numpy()
    report["rf_dos_0315"]["frac_0315_DoS_vectors_identical_to_a_train_Normal_vector_M4"] = \
        float(np.mean([tuple(r) in exact for r in d15]))
    report["rf_dos_0315"]["ks_0315_DoS_vs_other_eligible_DoS"] = {
        f: round(float(ks_2samp(d[d.GROUP == "03-15"][f], d[d.GROUP.isin(["03-16", "03-19", "03-20"])][f]).statistic), 3)
        for f in M4}
    (OUT / "error_analysis.json").write_text(json.dumps(report, indent=1, default=float))
    print(json.dumps({k: report[k] for k in ("refit_verification",)}, indent=1))


if __name__ == "__main__":
    main()
