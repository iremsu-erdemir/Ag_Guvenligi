"""E9: SHAP for the E8 condition ALL26_M5_SRC (= ALL26_M4 minus L4_SRC_PORT).

Exactly the E6 design (src/xai_ids_audit/shap_e3e6.py, unchanged) applied to one
new feature condition; the E6 functions and constants are imported, not copied:
  * protocols: E1 random 70/30 split of seed s, and E5 file/period-out fold 03-19;
  * seeds 0, 1, 2; models RF, LGBM (E0/E1 settings, no tuning);
  * explanation rows: 300 per class from the seed-0 test set (RNG 20261018); for
    the random protocol with seed 1/2 only rows that are also in that seed's test set;
    hence the explained rows are identical to those of the E6 ALL26_M4 runs;
  * background: 200 rows from the natural training rows (RNG 1000 + seed) -> the
    same background rows as E6 for the same protocol/seed;
  * TreeExplainer(interventional); RF output = probability, LGBM = raw margin.
Every re-fitted model is verified against the stored E8 confusion matrix.
Test rows are only explained, never used for training/selection; background rows
come from the training rows only (asserted disjoint from the explained rows).

Usage:  python -m xai_ids_audit.shap_e9 [--only fold:RF:2 fold:LGBM:2]
"""
from __future__ import annotations

import json
import time

import numpy as np
import psutil
import shap
from sklearn.metrics import confusion_matrix

from . import e1_pipeline as e1
from .e5_pipeline import group_of
from .error_analysis import fit_like_e5
from .paths import CONFIGS, RESULTS
from .shap_e3e6 import FOLD, N_BG, N_PER_CLASS, fit_like_e1, scaled_rows

OUT = RESULTS / "E9"
FS = "ALL26_M5_SRC"


def stored_cm_e8():
    d = {}
    for l in (RESULTS / "E8" / "random" / "runs.jsonl").read_text().splitlines():
        r = json.loads(l)
        d[("random", r["model"], r["feature_set"], r["seed"])] = r["eval"]["test_natural"]["confusion_matrix"]
    for l in (RESULTS / "E8" / "fold" / "runs.jsonl").read_text().splitlines():
        r = json.loads(l)
        if r["fold"] == FOLD:
            d[("fold", r["model"], r["feature_set"], r["seed"])] = r["eval"]["confusion_matrix"]
    return d


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", help="restrict to protocol:model:seed items, e.g. fold:RF:2")
    only = set(ap.parse_args().only or [])
    OUT.mkdir(parents=True, exist_ok=True)
    cfg = json.loads((CONFIGS / "e8.json").read_text())
    feats = cfg["feature_sets"][FS]
    df = e1.load(cfg)
    df["GROUP"] = df.SOURCE_FILE.map(group_of)
    y = df[e1.LABEL].to_numpy()
    cms = stored_cm_e8()
    outp = OUT / "shap_runs.jsonl"
    done = set()
    if outp.exists():
        done = {(r["protocol"], r["model"], r["seed"]) for r in map(json.loads, outp.read_text().splitlines())}
    for protocol in ("random", "fold"):
        for seed in (0, 1, 2):
            if protocol == "random":
                tr, te = e1.split_ids(df[e1.LABEL], seed)
                te0 = e1.split_ids(df[e1.LABEL], 0)[1]
            else:
                te = np.nonzero((df.GROUP == FOLD).to_numpy())[0]
                tr = np.nonzero((df.GROUP != FOLD).to_numpy())[0]
                te0 = te
            r_ex = np.random.default_rng(20261018)
            expl = np.concatenate([r_ex.choice(te0[y[te0] == c], N_PER_CLASS, replace=False)
                                   for c in e1.CLASSES])
            if protocol == "random" and seed != 0:
                expl = expl[np.isin(expl, te)]
            bg = np.random.default_rng(1000 + seed).choice(tr, N_BG, replace=False)
            assert not np.isin(bg, expl).any() and np.isin(bg, tr).all() and np.isin(expl, te).all()
            for model in ("RF", "LGBM"):
                if (protocol, model, seed) in done:
                    continue
                if only and f"{protocol}:{model}:{seed}" not in only:
                    continue
                t0 = time.time()
                if protocol == "random":
                    clf, Xte = fit_like_e1(df, tr, te, feats, model, seed)
                else:
                    clf, Xte, _, _ = fit_like_e5(df, tr, te, feats, model, seed)
                cm = confusion_matrix(y[te], clf.predict(Xte), labels=e1.CLASSES).tolist()
                verified = cm == cms[(protocol, model, FS, seed)]
                if not verified:
                    raise SystemExit(f"model not reproduced: {(protocol, model, seed)}; stopping")
                Xbg = scaled_rows(df, tr, bg, feats)
                Xex = scaled_rows(df, tr, expl, feats)
                ex = shap.TreeExplainer(clf, data=Xbg, feature_perturbation="interventional")
                sv = np.asarray(ex.shap_values(Xex))
                if sv.ndim == 3 and sv.shape[0] == len(e1.CLASSES) and sv.shape[1] == len(Xex):
                    sv = np.transpose(sv, (1, 2, 0))
                assert sv.shape == (len(Xex), len(feats), len(e1.CLASSES)), sv.shape
                assert list(clf.classes_) == e1.CLASSES
                tag = f"{protocol}_{model}_{FS}_s{seed}"
                np.savez_compressed(OUT / f"shap_{tag}.npz", shap=sv.astype(np.float32),
                                    rows=expl, features=np.array(feats, dtype="U64"),
                                    expected=np.asarray(ex.expected_value, dtype=np.float64))
                rec = {"protocol": protocol, "model": model, "feature_set": FS, "seed": seed,
                       "fold": FOLD if protocol == "fold" else None, "features": feats,
                       "model_verified_against_stored_E8_confusion_matrix": verified,
                       "n_explained": int(len(expl)), "n_background": N_BG,
                       "explained_rows_sha": __import__("hashlib").sha256(np.sort(expl).tobytes()).hexdigest()[:16],
                       "background_rows_sha": __import__("hashlib").sha256(np.sort(bg).tobytes()).hexdigest()[:16],
                       "explainer": "TreeExplainer interventional",
                       "model_output": "probability" if model == "RF" else "raw margin (log-odds)",
                       "shap_file": f"shap_{tag}.npz", "seconds": round(time.time() - t0, 1),
                       "rss_MB": round(psutil.Process().memory_info().rss / 1e6)}
                with open(outp, "a", encoding="utf-8") as fh:
                    fh.write(json.dumps(rec) + "\n")
                print(json.dumps({k: v for k, v in rec.items() if k != "features"}), flush=True)


if __name__ == "__main__":
    main()
