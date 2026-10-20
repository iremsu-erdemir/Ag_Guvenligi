"""E1: single-feature, three-feature and reference models (protocol C-rec).

Protocol C-rec (differs from E0-C only in where deduplication happens):
  * Data = record-level deduplicated sample (data/interim/..._dedup_v1, built by
    e3_row_index + e3_diagnostics), SAMPLE_U < frac. Deduplication is done once on
    the full raw record, NOT on the model's feature subset, so every feature set
    sees exactly the same rows.
  * One stratified 70/30 split of row ids per seed, shared by all feature sets.
  * MinMaxScaler fit on train only; RandomOverSampler('not majority') on train only;
    test keeps its natural class distribution.
  * Every run asserts the no-leakage invariants (see check_invariants).

Usage:
    python -m xai_ids_audit.e1_pipeline --models RF LGBM            # real run
"""
from __future__ import annotations

import argparse
import hashlib
import json
import time
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.dataset as ds
from imblearn.over_sampling import RandomOverSampler
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

from .metrics import all_metrics
from .paths import CONFIGS, RESULTS, ROOT

LABEL = "ALERT"
CLASSES = ["Denial of Service", "None", "Port Scanning"]


def load(cfg):
    d = cfg["data"]
    cols = sorted({c for fs in cfg["feature_sets"].values() for c in fs if c != "RANDOM_NOISE"}
                  | {LABEL, "SAMPLE_U", "SOURCE_FILE", "ROW_IDX"})
    tbl = ds.dataset(ROOT / d["sample_dir"], format="parquet").to_table(
        columns=cols, filter=ds.field("SAMPLE_U") < d["sample_frac"])
    df = tbl.to_pandas()
    na = df[LABEL].isna()
    assert df.loc[na, "SOURCE_FILE"].str.startswith("normal-").all()
    df[LABEL] = df[LABEL].astype("object").where(~na, "None").astype(str)
    df = df.sort_values(["SOURCE_FILE", "ROW_IDX"]).reset_index(drop=True)
    # label-independent control feature, fixed per row
    df["RANDOM_NOISE"] = np.random.default_rng(cfg["noise_seed"]).random(len(df))
    return df


def split_ids(y: pd.Series, seed: int):
    idx = np.arange(len(y))
    return train_test_split(idx, train_size=0.70, stratify=y, random_state=seed)


def prepare(df, features, tr, te, seed):
    Xtr_raw = df.loc[tr, features].astype("float64").reset_index(drop=True)
    Xte_raw = df.loc[te, features].astype("float64").reset_index(drop=True)
    ytr = df.loc[tr, LABEL].reset_index(drop=True)
    yte = df.loc[te, LABEL].reset_index(drop=True)
    scaler = MinMaxScaler().fit(Xtr_raw)
    Xtr = pd.DataFrame(scaler.transform(Xtr_raw), columns=features)
    Xte = pd.DataFrame(scaler.transform(Xte_raw), columns=features)
    ros = RandomOverSampler(sampling_strategy="not majority", random_state=seed)
    xo, yo = ros.fit_resample(Xtr.to_numpy(), ytr.to_numpy())
    check_invariants(tr, te, scaler, Xtr_raw, yte, df.loc[te, LABEL])
    # diagnostic: share of test rows whose exact feature vector occurs in train
    trk = set(map(tuple, Xtr_raw.to_numpy()))
    overlap = float(np.mean([tuple(r) in trk for r in Xte_raw.to_numpy()]))
    info = {"n_train_before_os": len(ytr), "n_train_after_os": len(yo), "n_test": len(yte),
            "test_counts": dict(Counter(yte)), "train_counts_after_os": dict(Counter(yo)),
            "test_feature_vectors_seen_in_train": overlap}
    return pd.DataFrame(xo, columns=features), pd.Series(yo), Xte, yte, info


def check_invariants(tr, te, scaler, Xtr_raw, yte, yte_source):
    assert len(np.intersect1d(tr, te)) == 0, "train/test overlap"
    assert np.allclose(scaler.data_min_, Xtr_raw.min().to_numpy()), "scaler not fit on train"
    assert np.allclose(scaler.data_max_, Xtr_raw.max().to_numpy()), "scaler not fit on train"
    assert Counter(yte) == Counter(yte_source), "test distribution altered"


def make_model(name, seed):
    if name == "RF":
        from sklearn.ensemble import RandomForestClassifier
        return RandomForestClassifier(n_estimators=50, max_depth=10, min_samples_split=2,
                                      n_jobs=-1, random_state=seed)
    if name == "LGBM":
        from lightgbm import LGBMClassifier
        return LGBMClassifier(random_state=seed, verbose=-1, n_jobs=-1)
    if name == "DUMMY":
        from sklearn.dummy import DummyClassifier
        return DummyClassifier(strategy="prior")
    raise ValueError(name)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", type=Path, default=CONFIGS / "e1.json")
    ap.add_argument("--models", nargs="+", default=["RF", "LGBM"])
    ap.add_argument("--feature-sets", nargs="+")
    ap.add_argument("--seeds", nargs="+", type=int)
    ap.add_argument("--out", type=Path, default=RESULTS / "E1" / "runs.jsonl")
    args = ap.parse_args(argv)
    raw_cfg = args.config.read_text()
    cfg = json.loads(raw_cfg)
    cfg_hash = hashlib.sha256(json.dumps({k: cfg[k] for k in ("data", "noise_seed", "feature_sets")},
                                         sort_keys=True).encode()).hexdigest()[:16]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if args.out.exists():   # results are only ever appended; never overwritten
        prev = [json.loads(l) for l in args.out.read_text().splitlines()]
        bad = {r.get("config_hash") for r in prev} - {cfg_hash}
        if bad:
            raise SystemExit(f"{args.out} holds runs from another config {bad}; use a new --out")
        done = {(r["model"], r["feature_set"], r["seed"]) for r in prev}
    df = load(cfg)
    print(f"loaded {len(df):,} rows {dict(Counter(df[LABEL]))}; config {cfg_hash}", flush=True)
    for seed in args.seeds or cfg["seeds"]:
        tr, te = split_ids(df[LABEL], seed)
        for fs_name in args.feature_sets or list(cfg["feature_sets"]):
            feats = cfg["feature_sets"][fs_name]
            for model in args.models:
                if (model, fs_name, seed) in done:
                    continue
                Xtr, ytr, Xte, yte, info = prepare(df, feats, tr, te, seed)
                clf = make_model(model, seed)
                t0 = time.time()
                if model == "DUMMY":   # class-prior reference: natural (not oversampled) train prior
                    clf.fit(np.zeros((len(tr), 1)), df.loc[tr, LABEL].to_numpy())
                else:
                    clf.fit(Xtr, ytr)
                fit_s = time.time() - t0
                labels = list(clf.classes_)
                assert sorted(labels) == CLASSES
                proba = clf.predict_proba(Xte)
                pred = np.asarray(labels)[np.argmax(proba, axis=1)]
                r = {"model": model, "feature_set": fs_name, "features": feats, "seed": seed,
                     "config_hash": cfg_hash, "row_ids_test_sha": hashlib.sha256(np.sort(te).tobytes()).hexdigest()[:16],
                     "data_info": info, "time_fit_s": round(fit_s, 2),
                     "eval": {"test_natural": {**all_metrics(yte.to_numpy(), pred, proba, labels),
                                               "n_test": len(yte)}}}
                with open(args.out, "a", encoding="utf-8") as f:
                    f.write(json.dumps(r, default=float) + "\n")
                ev = r["eval"]["test_natural"]
                print(f"{model:<5} {fs_name:<10} seed={seed} macroF1={ev['macro_f1']:.4f} "
                      f"mcc={ev['mcc']:.4f} bacc={ev['balanced_accuracy']:.4f} "
                      f"seen={info['test_feature_vectors_seen_in_train']:.3f}", flush=True)


if __name__ == "__main__":
    main()
