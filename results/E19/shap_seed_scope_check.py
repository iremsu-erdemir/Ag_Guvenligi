"""E19: verify every number in the revised Section 8 LightGBM statement from existing files (read only; no training,
no new SHAP computation). Writes results/E19/shap_seed_scope_check.csv (aggregated values only; no row indices).

Sources:
  results/E18/shap_feature_importance_per_run.csv  (from results/E6/shap_fold_LGBM_ALL26_M4_s{0,1,2}.npz; arrays 'shap','features')
  results/E9/summary_tables.md (rows 'FLOW_DURATION_MILLISECONDS' and 'L4_SRC_PORT (removed)', column 'Share M4 (E6, same seeds)')
  results/E8/per_run_fold.csv  (LGBM, ALL26_M4, fold 03-19, seeds 0-2)
Definitions:
  mean_abs_shap[f, seed] = mean over 900 explained rows and 3 class outputs of |phi|   (log-odds units for LightGBM)
  per-seed share          = mean_abs_shap[f, seed] / sum_f mean_abs_shap[f, seed]
  pooled share (seeds S)  = mean_{s in S} mean_abs_shap[f, s] / sum_f mean_{s in S} mean_abs_shap[f, s]   (E9 table formula)
"""
import csv
import re
from pathlib import Path

import pandas as pd

R = Path(".")
p = pd.read_csv(R / "results/E18/shap_feature_importance_per_run.csv")
d = p[(p.experiment == "E6") & (p.protocol == "fold") & (p.model == "LGBM") & (p.feature_set == "ALL26_M4")]
rows = []
add = lambda claim, value, source, definition: rows.append({"claim": claim, "value": value, "source": source, "definition": definition})
SRC6 = "results/E18/shap_feature_importance_per_run.csv ← results/E6/shap_fold_LGBM_ALL26_M4_s{seed}.npz"

for seeds, label in (([0, 2], "seeds 0,2"), ([0, 1, 2], "seeds 0,1,2")):
    imp = d[d.seed.isin(seeds)].groupby("feature").mean_abs_shap.mean()
    sh = (imp / imp.sum()).sort_values(ascending=False)
    for f in ("FLOW_DURATION_MILLISECONDS", "L4_SRC_PORT"):
        add(f"pooled share {f} ({label})", round(sh[f], 4), SRC6, "pooled share (E9 table formula)")
    add(f"largest other pooled share ({label})", round(sh.drop(["FLOW_DURATION_MILLISECONDS", "L4_SRC_PORT"]).max(), 4), SRC6, "pooled share")
for s in (0, 1, 2):
    ds = d[d.seed == s].set_index("feature")
    add(f"seed {s}: sum of mean|SHAP|", round(ds.mean_abs_shap.sum(), 2), SRC6, "sum_f mean_abs_shap (log-odds)")
    for f in ("FLOW_DURATION_MILLISECONDS", "L4_SRC_PORT", "L4_DST_PORT", "TCP_WIN_SCALE_IN", "TCP_WIN_MSS_IN"):
        add(f"seed {s}: share {f}", round(ds.loc[f, "share"], 4), SRC6, "per-seed share")
    add(f"seed {s}: explained rows (count)", int(ds.n_explained.iloc[0]), SRC6, "count only")

# cross-check with the E9 summary table
lines = (R / "results/E9/summary_tables.md").read_text(encoding="utf-8").splitlines()
in_block = False  # only the block whose header reads "Share M5_SRC (seeds 0/2)" (LightGBM, fold 03-19)
for i, l in enumerate(lines, 1):
    if l.startswith("| Rank |"):
        in_block = "(seeds 0/2)" in l
    if in_block and (l.startswith("| 8 | FLOW_DURATION_MILLISECONDS") or l.startswith("| — | L4_SRC_PORT (removed)")):
        val = float(l.rstrip(" |").split("|")[-1])
        feat = "FLOW_DURATION_MILLISECONDS" if "FLOW_DURATION" in l else "L4_SRC_PORT"
        add(f"E9 table: M4 share {feat} (seeds 0,2)", val, f"results/E9/summary_tables.md l.{i}", "as printed (pooled share)")

e8 = pd.read_csv(R / "results/E8/per_run_fold.csv")
q = e8[(e8.model == "LGBM") & (e8.feature_set == "ALL26_M4") & (e8.fold == "03-19") & (e8.seed.isin([0, 1, 2]))]
for _, r in q.iterrows():
    add(f"seed {int(r.seed)}: held-out macro-F1", round(r.macro_f1, 4), "results/E8/per_run_fold.csv", "fold 03-19")
    add(f"seed {int(r.seed)}: PortScan recall", round(r.R_PortScan, 4), "results/E8/per_run_fold.csv", "fold 03-19")

with open(R / "results/E19/shap_seed_scope_check.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=["claim", "value", "source", "definition"], quoting=csv.QUOTE_ALL)
    w.writeheader(); w.writerows(rows)
for r in rows:
    print(r["claim"], "=", r["value"])
