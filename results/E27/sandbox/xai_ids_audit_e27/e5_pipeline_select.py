"""E5: leave-one-export-file/period-out evaluation (group = day in file name).

Not a temporal-generalisation test (see reports/E3_data_diagnostics.md, E1 §5).
For every fold the test set is all rows of one file-day group, the training set
all other groups. Within a fold all feature conditions share the same rows.
Scaling (MinMax) and oversampling ('not majority') are fitted on train only.
Hyperparameters are fixed (E0/E1 settings); nothing is tuned.

Metrics: classes with zero test support get recall/F1 = NA (reason recorded);
their precision is NA as well, and the number of false-positive predictions
into that class is reported instead. Macro averages are computed over the
classes present in the test set and flagged with the number of such classes.

Usage:  python -m xai_ids_audit.e5_pipeline --models RF LGBM DUMMY
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
from imblearn.over_sampling import RandomOverSampler
from sklearn.metrics import (balanced_accuracy_score, confusion_matrix, f1_score,
                             matthews_corrcoef, precision_recall_fscore_support)
from sklearn.preprocessing import MinMaxScaler

from xai_ids_audit import e1_pipeline as e1
from xai_ids_audit.paths import CONFIGS, RESULTS

CLASSES = e1.CLASSES


def group_of(fname: str) -> str:
    m = re.search(r"-(\d\d)-(\d\d)-2022-", fname)
    return f"03-{m.group(2)}"


def fold_metrics(y_true, y_pred):
    present = [c for c in CLASSES if (y_true == c).any()]
    p, r, f, s = precision_recall_fscore_support(y_true, y_pred, labels=CLASSES, zero_division=0)
    per_class = {}
    for i, c in enumerate(CLASSES):
        n_pred = int((y_pred == c).sum())
        if s[i] == 0:
            per_class[c] = {"support": 0, "precision": None, "recall": None, "f1": None,
                            "NA_reason": "class absent from test set",
                            "false_positive_predictions_into_class": n_pred}
        else:
            per_class[c] = {"support": int(s[i]), "n_predicted": n_pred,
                            "precision": (float(p[i]) if n_pred > 0 else None),
                            "recall": float(r[i]), "f1": float(f[i]),
                            **({"NA_reason_precision": "class never predicted"} if n_pred == 0 else {})}
    return {
        "n_classes_in_test": len(present),
        "classes_in_test": present,
        "macro_f1_present_classes": f1_score(y_true, y_pred, labels=present, average="macro",
                                             zero_division=0),
        "balanced_accuracy_present_classes": balanced_accuracy_score(y_true, y_pred),
        "mcc": matthews_corrcoef(y_true, y_pred),
        "accuracy": float((y_true == y_pred).mean()),
        "per_class": per_class,
        "confusion_matrix": confusion_matrix(y_true, y_pred, labels=CLASSES).tolist(),
        "labels": CLASSES,
    }


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", type=Path, default=CONFIGS / "e5.json")
    ap.add_argument("--models", nargs="+", default=["RF", "LGBM", "DUMMY"])
    ap.add_argument("--out", type=Path, default=RESULTS / "E5" / "runs.jsonl")
    # ---- E27 additions (optional; absent = original behaviour) ----
    ap.add_argument("--single-cell", action="store_true", help="run exactly one recorded cell (E27)")
    ap.add_argument("--fold", help="fold id, e.g. 03-19 (single-cell mode)")
    ap.add_argument("--feature-set", help="feature-set name from the config (single-cell mode)")
    ap.add_argument("--seed", type=int, help="seed (single-cell mode)")
    ap.add_argument("--dry-run", action="store_true", help="list cells that would run; fit nothing, write nothing")
    args = ap.parse_args(argv)
    cfg = json.loads(args.config.read_text())
    sel_given = [args.fold is not None, args.feature_set is not None, args.seed is not None]
    target = None
    if any(sel_given) and not args.single_cell:
        raise SystemExit("--fold/--feature-set/--seed require --single-cell")
    if args.single_cell:
        if not all(sel_given):
            raise SystemExit("--single-cell requires --fold, --feature-set and --seed")
        if len(args.models) != 1:
            raise SystemExit("--single-cell requires exactly one --models value")
        if args.feature_set not in cfg["feature_sets"]:
            raise SystemExit(f"unknown feature set {args.feature_set!r}")
        if args.seed not in cfg["seeds"]:
            raise SystemExit(f"seed {args.seed} not in config seeds {cfg['seeds']}")
        if args.models[0] == "DUMMY" and args.feature_set != "ALL26":
            raise SystemExit("DUMMY runs only with ALL26 in E5")
        if not args.dry_run:
            od = args.out.parent.resolve()
            if args.out.exists():
                raise SystemExit(f"refusing: {args.out} exists")
            if od.exists() and any(od.iterdir()):
                raise SystemExit(f"refusing: output directory {od} is not empty")
        target = (args.fold, args.models[0], args.feature_set, args.seed)
    cfg_hash = hashlib.sha256(json.dumps({k: cfg[k] for k in ("data", "feature_sets")},
                                         sort_keys=True).encode()).hexdigest()[:16]
    if not args.dry_run:
        args.out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if args.out.exists():   # append-only
        prev = [json.loads(l) for l in args.out.read_text().splitlines()]
        if {r["config_hash"] for r in prev} - {cfg_hash}:
            raise SystemExit(f"{args.out} holds runs from another config; use a new --out")
        done = {(r["fold"], r["model"], r["feature_set"], r["seed"]) for r in prev}
    df = e1.load(cfg)
    df["GROUP"] = df.SOURCE_FILE.map(group_of)
    groups = sorted(df.GROUP.unique())
    print(f"loaded {len(df):,} rows; groups {groups}; config {cfg_hash}", flush=True)
    if target is not None and target[0] not in groups:
        raise SystemExit(f"unknown fold {target[0]!r}; available {groups}")
    planned = []

    fold_info = []
    for g in groups:
        te = np.nonzero((df.GROUP == g).to_numpy())[0]
        tr = np.nonzero((df.GROUP != g).to_numpy())[0]
        assert len(np.intersect1d(tr, te)) == 0 and len(tr) + len(te) == len(df)
        assert not set(df.SOURCE_FILE.iloc[tr]) & set(df.SOURCE_FILE.iloc[te])
        ytr_nat, yte = df[e1.LABEL].iloc[tr], df[e1.LABEL].iloc[te].to_numpy()
        test_support = {c: int((yte == c).sum()) for c in CLASSES}
        info = {"fold": g, "n_train": len(tr), "n_test": len(te),
                "train_counts": {c: int((ytr_nat == c).sum()) for c in CLASSES},
                "test_counts": test_support,
                "train_files": sorted(set(df.SOURCE_FILE.iloc[tr])),
                "test_files": sorted(set(df.SOURCE_FILE.iloc[te])),
                "classes_missing_in_train": [c for c in CLASSES if (ytr_nat == c).sum() == 0],
                "eligible_for_main_summary": all(v >= cfg["min_test_support_for_main_summary"]
                                                 for v in test_support.values()),
                "test_rows_sha": hashlib.sha256(np.sort(te).tobytes()).hexdigest()[:16]}
        fold_info.append(info)
        for seed in cfg["seeds"]:
            for fs_name, feats in cfg["feature_sets"].items():
                for model in args.models:
                    key = (g, model, fs_name, seed)
                    if key in done or (model == "DUMMY" and fs_name != "ALL26"):
                        continue   # the prior model ignores features: one run per fold/seed
                    if target is not None and key != target:
                        continue   # E27 single-cell mode
                    planned.append(key)
                    if args.dry_run:
                        continue
                    Xtr_raw = df.iloc[tr][feats].astype("float64").reset_index(drop=True)
                    Xte_raw = df.iloc[te][feats].astype("float64").reset_index(drop=True)
                    scaler = MinMaxScaler().fit(Xtr_raw)
                    assert np.allclose(scaler.data_min_, Xtr_raw.min().to_numpy())
                    Xtr = pd.DataFrame(scaler.transform(Xtr_raw), columns=feats)
                    Xte = pd.DataFrame(scaler.transform(Xte_raw), columns=feats)
                    t0 = time.time()
                    clf = e1.make_model(model, seed)
                    if model == "DUMMY":
                        clf.fit(np.zeros((len(tr), 1)), ytr_nat.to_numpy())
                        n_train_fit = len(tr)
                    else:
                        ros = RandomOverSampler(sampling_strategy="not majority", random_state=seed)
                        xo, yo = ros.fit_resample(Xtr.to_numpy(), ytr_nat.to_numpy())
                        clf.fit(pd.DataFrame(xo, columns=feats), yo)
                        n_train_fit = len(yo)
                    pred = clf.predict(Xte)
                    assert Counter(yte) == Counter(df[e1.LABEL].iloc[te])   # test untouched
                    r = {"fold": g, "model": model, "feature_set": fs_name, "features": feats,
                         "seed": seed, "config_hash": cfg_hash, "test_rows_sha": info["test_rows_sha"],
                         "n_train_fit": n_train_fit, "time_s": round(time.time() - t0, 2),
                         "eval": fold_metrics(yte, np.asarray(pred))}
                    with open(args.out, "a", encoding="utf-8") as f:
                        f.write(json.dumps(r, default=float) + "\n")
                    ev = r["eval"]
                    print(f"fold={g} {model:<5} {fs_name:<9} seed={seed} "
                          f"macroF1*={ev['macro_f1_present_classes']:.4f} mcc={ev['mcc']:.4f} "
                          f"k={ev['n_classes_in_test']}", flush=True)
    if args.dry_run:
        print(f"DRY RUN: {len(planned)} cell(s) would run", flush=True)
        for k in planned[:5]:
            print("  ", k, flush=True)
        return
    if target is not None and len(planned) != 1:
        raise SystemExit(f"single-cell mode executed {len(planned)} cells (expected 1)")
    # written next to --out (default: results/E5/folds.json, unchanged for E5)
    (args.out.parent / "folds.json").write_text(json.dumps(fold_info, indent=1))


if __name__ == "__main__":
    main()
