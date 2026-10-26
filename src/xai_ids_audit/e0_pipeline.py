"""E0: reproduction of the XAI-IDS RoEduNet-SIMARGL2021 baseline (RF, LightGBM, DNN).

Variants (configs/e0.json):
  R          repo-faithful preprocessing/evaluation order of the authors' scripts
  R_paperHP  R with the paper's Appendix C hyperparameters and a 70/30 split
  C          clean protocol (dedup on raw data, stratified split, train-only
             scaling and oversampling, natural test distribution)

Deviations from the authors' code that are unavoidable or deliberate are
listed in docs/code_audit.md and reports/E0_report.md (e.g. explicit seeds,
consistent label encoding for the DNN, PROTOCOL instead of a misaligned
PROTOCOL_MAP one-hot, LightGBM's unused CV skipped).

Usage:
    python -m xai_ids_audit.e0_pipeline --models RF LGBM --variants R C
    python -m xai_ids_audit.e0_pipeline --models DNN --variants R R_paperHP C
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import sys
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
PROTO_CATS = None  # filled from data (sorted PROTOCOL_MAP categories)


# ----------------------------------------------------------------------------- data
def load_sample(cfg: dict, columns: list[str]) -> pd.DataFrame:
    d = cfg["data"]
    dataset = ds.dataset(ROOT / d["sample_dir"], format="parquet")
    cols = sorted(set(columns) | {LABEL, "SAMPLE_U", "SOURCE_FILE", "ROW_IDX"})
    tbl = dataset.to_table(columns=cols, filter=ds.field("SAMPLE_U") < d["sample_frac"])
    df = tbl.to_pandas()
    # pandas>=2 parses the literal label token "None" (normal traffic) as NA.
    # Verified in data_audit: NA occurs only in ALERT and only in normal-* files.
    na = df[LABEL].isna()
    assert df.loc[na, "SOURCE_FILE"].str.startswith("normal-").all()
    df[LABEL] = df[LABEL].astype("object").where(~na, "None").astype(str)
    # Deterministic base order (file, row) before any seeded shuffle.
    return df.sort_values(["SOURCE_FILE", "ROW_IDX"]).reset_index(drop=True)


def build_features(df: pd.DataFrame, fs_name: str, fs: list[str]) -> pd.DataFrame:
    if "PROTOCOL_MAP_ONEHOT" in fs:
        base = [c for c in fs if c != "PROTOCOL_MAP_ONEHOT"]
        oh = pd.get_dummies(df["PROTOCOL_MAP"].fillna("NA"), prefix="PROTO", dtype=float)
        oh = oh.reindex(columns=[f"PROTO_{c}" for c in PROTO_CATS], fill_value=0.0)
        return pd.concat([df[base].astype("float64"), oh], axis=1)
    return df[fs].astype("float64")


# ----------------------------------------------------------------------------- repo helpers
def repo_oversample_loop(X: pd.DataFrame, y: pd.Series, seed: int):
    """Exact control flow of the authors' balancing loop (RandomOverSampler
    'minority' called while consecutive initial class counts differ)."""
    counter_list = list(Counter(y).values())
    k = 0
    for i in range(1, len(counter_list)):
        if counter_list[i - 1] != counter_list[i]:
            ros = RandomOverSampler(sampling_strategy="minority", random_state=seed * 1000 + k)
            xn, yn = ros.fit_resample(X.to_numpy(), y.to_numpy())
            X, y = pd.DataFrame(xn, columns=X.columns), pd.Series(yn)
            k += 1
    return X, y


def prepare_R(X: pd.DataFrame, y: pd.Series, train_size: float, seed: int):
    rng = np.random.RandomState(seed)
    perm = rng.permutation(len(X))                      # df.sample(frac=1)
    X, y = X.iloc[perm].reset_index(drop=True), y.iloc[perm].reset_index(drop=True)
    X = X.fillna(0)
    for c in X.columns:                                 # x / abs(max) on FULL data
        X[c] = X[c] / abs(X[c].max())
    X = X.fillna(0)
    n0 = len(X)
    d = X.assign(**{LABEL: y.values}).drop_duplicates()
    y, X = d.pop(LABEL), d
    info = {"rows_before_dedup": n0, "rows_after_dedup": len(X),
            "class_counts_after_dedup": dict(Counter(y))}
    Xtr, Xte, ytr, yte = train_test_split(X, y, train_size=train_size, random_state=seed)
    info["train_counts_before_os"] = dict(Counter(ytr))
    info["test_counts_natural"] = dict(Counter(yte))
    Xte_nat, yte_nat = Xte.reset_index(drop=True), yte.reset_index(drop=True)
    Xtr, ytr = repo_oversample_loop(Xtr, ytr, seed)
    Xte, yte = repo_oversample_loop(Xte, yte, seed + 500)
    info["train_counts_after_os"] = dict(Counter(ytr))
    info["test_counts_after_os"] = dict(Counter(yte))
    return Xtr, ytr, {"test_oversampled": (Xte, yte), "test_natural": (Xte_nat, yte_nat)}, info


def prepare_C(X: pd.DataFrame, y: pd.Series, seed: int):
    n0 = len(X)
    d = X.assign(**{LABEL: y.values})
    feat_dups = d.duplicated(subset=list(X.columns), keep=False)
    conflicting = d[feat_dups].groupby(list(X.columns), dropna=False)[LABEL].nunique()
    d = d.drop_duplicates()
    y, X = d.pop(LABEL).reset_index(drop=True), d.reset_index(drop=True)
    info = {"rows_before_dedup": n0, "rows_after_dedup": len(X),
            "feature_vectors_with_conflicting_labels": int((conflicting > 1).sum()),
            "class_counts_after_dedup": dict(Counter(y))}
    Xtr, Xte, ytr, yte = train_test_split(X, y, train_size=0.70, stratify=y, random_state=seed)
    scaler = MinMaxScaler().fit(Xtr)
    Xtr = pd.DataFrame(scaler.transform(Xtr), columns=X.columns)
    Xte = pd.DataFrame(scaler.transform(Xte), columns=X.columns)
    info["train_counts_before_os"] = dict(Counter(ytr))
    info["test_counts_natural"] = dict(Counter(yte))
    ros = RandomOverSampler(sampling_strategy="not majority", random_state=seed)
    xn, yn = ros.fit_resample(Xtr.to_numpy(), ytr.to_numpy())
    Xtr, ytr = pd.DataFrame(xn, columns=X.columns), pd.Series(yn)
    info["train_counts_after_os"] = dict(Counter(ytr))
    return Xtr, ytr, {"test_natural": (Xte, yte.reset_index(drop=True))}, info


# ----------------------------------------------------------------------------- models
def make_model(name: str, hp: dict, n_features: int, seed: int):
    if name == "RF":
        from sklearn.ensemble import RandomForestClassifier
        return RandomForestClassifier(n_estimators=hp["n_estimators"], max_depth=hp["max_depth"],
                                      min_samples_split=hp["min_samples_split"], n_jobs=-1,
                                      random_state=seed)
    if name == "LGBM":
        from lightgbm import LGBMClassifier
        return LGBMClassifier(random_state=seed, verbose=-1, n_jobs=-1)
    if name == "DNN":
        return KerasDNN(hp, n_features, seed)
    raise ValueError(name)


class KerasDNN:
    """Architecture of DNN_final.py: Input -> Dropout -> Dense(relu) -> Dense(3, softmax).
    Labels are encoded with one fixed mapping for train and test (the script maps
    predictions back with the *test* factorize order, which can permute labels)."""

    def __init__(self, hp: dict, n_features: int, seed: int):
        import tensorflow as tf
        tf.keras.utils.set_random_seed(seed)
        hidden = n_features + 1 if hp["hidden"] == "n_features + 1" else int(hp["hidden"])
        self.hp, self.tf = hp, tf
        self.model = tf.keras.Sequential([
            tf.keras.Input(shape=(n_features,)),
            tf.keras.layers.Dropout(hp["dropout"]),
            tf.keras.layers.Dense(hidden, activation="relu"),
            tf.keras.layers.Dense(len(CLASSES), activation="softmax"),
        ])
        self.model.compile(optimizer="adam", loss="sparse_categorical_crossentropy",
                           metrics=["accuracy"])
        self.classes_ = np.array(CLASSES)

    def fit(self, X, y):
        yi = pd.Series(y).map({c: i for i, c in enumerate(CLASSES)}).to_numpy()
        self.model.fit(X.to_numpy("float32"), yi, epochs=self.hp["epochs"],
                       batch_size=self.hp["batch_size"], verbose=0)
        return self

    def predict_proba(self, X):
        return self.model.predict(X.to_numpy("float32"), batch_size=8192, verbose=0)

    def predict(self, X):
        return self.classes_[np.argmax(self.predict_proba(X), axis=1)]


def model_hp(cfg, model, variant):
    which = cfg["variants"][variant]["hyperparams"]
    return dict(cfg["models"][model][which])


# ----------------------------------------------------------------------------- run
def run_one(cfg, df, model, variant, fs_name, seed):
    fs = cfg["feature_sets"][fs_name]
    X = build_features(df, fs_name, fs)
    y = df[LABEL].reset_index(drop=True)
    hp = model_hp(cfg, model, variant)
    t0 = time.time()
    if variant == "C":
        Xtr, ytr, tests, info = prepare_C(X, y, seed)
    else:
        Xtr, ytr, tests, info = prepare_R(X, y, hp["train_size"], seed)
    t_prep = time.time() - t0
    clf = make_model(model, hp, Xtr.shape[1], seed)
    t0 = time.time()
    clf.fit(Xtr, ytr)
    t_fit = time.time() - t0
    labels = list(getattr(clf, "classes_", CLASSES))
    assert sorted(labels) == CLASSES, labels
    res = {"model": model, "variant": variant, "feature_set": fs_name, "seed": seed,
           "n_features": Xtr.shape[1], "features": list(Xtr.columns), "hyperparams": hp,
           "data_info": info, "time_prep_s": round(t_prep, 2), "time_fit_s": round(t_fit, 2),
           "eval": {}}
    for tname, (Xte, yte) in tests.items():
        t0 = time.time()
        proba = clf.predict_proba(Xte)
        pred = np.asarray(labels)[np.argmax(proba, axis=1)]
        m = all_metrics(yte.to_numpy(), pred, proba, labels)
        m["time_pred_s"] = round(time.time() - t0, 2)
        m["n_test"] = len(yte)
        res["eval"][tname] = m
    return res


def environment():
    import sklearn, imblearn
    env = {"python": sys.version.split()[0], "platform": platform.platform(),
           "numpy": np.__version__, "pandas": pd.__version__, "sklearn": sklearn.__version__,
           "imblearn": imblearn.__version__}
    for mod in ("lightgbm", "tensorflow"):
        if mod in sys.modules:
            env[mod] = sys.modules[mod].__version__
    return env


def main(argv=None):
    global PROTO_CATS
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", type=Path, default=CONFIGS / "e0.json")
    ap.add_argument("--models", nargs="+", default=["RF", "LGBM", "DNN"])
    ap.add_argument("--variants", nargs="+", default=["R", "R_paperHP", "C"])
    ap.add_argument("--feature-sets", nargs="+", default=["F15", "ALL26", "F12_RF"])
    ap.add_argument("--seeds", nargs="+", type=int)
    ap.add_argument("--out", type=Path, default=RESULTS / "E0" / "runs.jsonl")
    args = ap.parse_args(argv)
    cfg = json.loads(args.config.read_text())
    seeds = args.seeds or cfg["seeds"]

    all_cols = set()
    for k in ("F15", "ALL26", "F12_RF"):
        all_cols |= set(cfg["feature_sets"][k])
    all_cols = (all_cols - {"PROTOCOL_MAP_ONEHOT"}) | {"PROTOCOL_MAP"}
    df = load_sample(cfg, sorted(all_cols))
    PROTO_CATS = sorted(df["PROTOCOL_MAP"].fillna("NA").unique())
    print(f"loaded {len(df):,} rows; classes {dict(Counter(df[LABEL]))}", flush=True)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    done = set()
    if args.out.exists():
        for line in args.out.read_text().splitlines():
            r = json.loads(line)
            done.add((r["model"], r["variant"], r["feature_set"], r["seed"]))
    for variant in args.variants:
        models = cfg["variants"][variant].get("models", args.models)
        for model in [m for m in args.models if m in models]:
            for fs_name in args.feature_sets:
                # F12_RF is RF_final.py's list; LGBM on it tests whether the paper's
                # LightGBM top-15 run (Fig. 5c shows this feature structure) used it.
                if fs_name == "F12_RF" and model not in ("RF", "LGBM"):
                    continue
                if fs_name == "F12_RF" and variant == "R_paperHP":
                    continue
                for seed in seeds:
                    key = (model, variant, fs_name, seed)
                    if key in done:
                        continue
                    r = run_one(cfg, df, model, variant, fs_name, seed)
                    r["environment"] = environment()
                    r["sample_rows"] = len(df)
                    with open(args.out, "a", encoding="utf-8") as f:
                        f.write(json.dumps(r, default=float) + "\n")
                    ev = r["eval"].get("test_oversampled", r["eval"]["test_natural"])
                    print(f"{variant:<9} {model:<4} {fs_name:<6} seed={seed} "
                          f"acc={ev['accuracy']:.4f} macroF1={ev['macro_f1']:.4f} "
                          f"mcc={ev['mcc']:.4f} repoAcc={ev['repo_Acc']:.4f} "
                          f"fit={r['time_fit_s']}s", flush=True)


if __name__ == "__main__":
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
    main()
