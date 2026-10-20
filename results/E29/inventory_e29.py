"""E29 preflight inventory (read-only): structure of the stored E6/E9 SHAP records.
No model training, no SHAP computation, no similarity computation.
Reads results/E6/shap_runs.jsonl, results/E9/shap_runs.jsonl and the listed .npz files
(allow_pickle=False; only the keys 'shap', 'rows', 'features' are read).
Writes results/E29/preflight_inventory.csv and results/E29/preflight_row_relations.csv
(both must not exist yet)."""
import csv
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np

OUT = Path("results/E29")
for f in ("preflight_inventory.csv", "preflight_row_relations.csv"):
    assert not (OUT / f).exists(), f"refusing to overwrite {OUT / f}"


def load(stage, rec):
    z = np.load(Path("results") / stage / rec["shap_file"], allow_pickle=False)
    return z["shap"].astype(np.float64), [str(x) for x in z["features"]], z["rows"].astype(np.int64)


runs = []
for stage in ("E6", "E9"):
    for line in (Path("results") / stage / "shap_runs.jsonl").read_text().splitlines():
        r = json.loads(line)
        phi, feats, rows = load(stage, r)
        g = np.abs(phi).mean(axis=(0, 2))
        verified = r.get("model_verified_against_stored_confusion_matrix",
                         r.get("model_verified_against_stored_E8_confusion_matrix"))
        runs.append({"stage": stage, "protocol": r["protocol"], "fold": r["fold"] or "", "model": r["model"],
                     "feature_set": r["feature_set"], "seed": r["seed"], "shap_file": r["shap_file"],
                     "shap_shape": "x".join(map(str, phi.shape)), "n_explained_record": r["n_explained"],
                     "n_background": r["n_background"], "explainer": r["explainer"], "model_output": r["model_output"],
                     "model_verified": verified, "n_features": len(feats),
                     "features_sha16": hashlib.sha256(json.dumps(feats).encode()).hexdigest()[:16],
                     "rows_sha16": hashlib.sha256(np.sort(rows).tobytes()).hexdigest()[:16],
                     "n_unique_importance_values": len(np.unique(g)), "n_zero_importance": int((g == 0).sum()),
                     "_rows": set(rows.tolist())})
cols = [k for k in runs[0] if not k.startswith("_")]
with open(OUT / "preflight_inventory.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, cols, extrasaction="ignore")
    w.writeheader()
    w.writerows(runs)
rel = []
cond = lambda r: (r["stage"], r["protocol"], r["model"], r["feature_set"])
for a, b in itertools.combinations(runs, 2):
    if cond(a) == cond(b):
        ra, rb = a["_rows"], b["_rows"]
        rel.append({"stage": a["stage"], "protocol": a["protocol"], "model": a["model"], "feature_set": a["feature_set"],
                    "seed_a": a["seed"], "seed_b": b["seed"], "n_rows_a": len(ra), "n_rows_b": len(rb),
                    "n_common_rows": len(ra & rb), "identical": ra == rb,
                    "b_subset_of_a": rb <= ra, "a_subset_of_b": ra <= rb,
                    "same_features": a["features_sha16"] == b["features_sha16"]})
with open(OUT / "preflight_row_relations.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, list(rel[0]))
    w.writeheader()
    w.writerows(rel)
print(len(runs), "runs;", len(rel), "within-condition seed pairs")
for r in runs:
    print(r["stage"], r["protocol"], r["model"], r["feature_set"], r["seed"], r["shap_shape"], r["model_verified"],
          "uniq", r["n_unique_importance_values"], "zero", r["n_zero_importance"])
for r in rel:
    print(r["stage"], r["protocol"], r["model"], r["feature_set"], (r["seed_a"], r["seed_b"]), r["n_rows_a"], r["n_rows_b"],
          "common", r["n_common_rows"], "ident", r["identical"], "sub", r["b_subset_of_a"], r["a_subset_of_b"], "feat", r["same_features"])
