"""E18: aggregated SHAP summaries from EXISTING E6/E9 outputs (no model training, no new SHAP computation).

Inputs (read only):
  results/E6/shap_{protocol}_{model}_{fs}_s{seed}.npz   (E6: ALL26, ALL26_M4; 24 runs)
  results/E9/shap_{protocol}_{model}_ALL26_M5_SRC_s{seed}.npz  (E9: 11 main runs; diagnostic_only/ excluded by protocol)
  results/E6/stability.csv, results/E6/rank_similarity.csv, results/E9/stability.csv, results/E9/rank_similarity.csv
Formulas (identical to src/xai_ids_audit/shap_e3e6_summarize.py and e9_summarize.py):
  mean_abs_shap[f] = mean over explained rows and the 3 class outputs of |phi[row, f, class]|
  share[f]         = mean_abs_shap[f] / sum_f mean_abs_shap[f]
  group share[G]   = mean over rows and classes of |sum_{f in G} phi| / mean over rows and classes of sum_f |phi|
Only the arrays 'shap' and 'features' are read; row indices ('rows'), labels and predictions are NOT copied.
Outputs (results/E18/): shap_feature_importance_per_run.csv, shap_feature_importance_by_condition.csv,
  shap_group_shares.csv, shap_rank_stability_summary.csv
"""
import re
from pathlib import Path

import numpy as np
import pandas as pd

R = Path(".")
OUT = R / "results/E18"
CLS = ["DoS", "Normal", "PortScan"]
G4 = ["FIRST_SWITCHED", "LAST_SWITCHED", "TOTAL_FLOWS_EXP", "FLOW_ID"]
PORTS = ["L4_SRC_PORT", "L4_DST_PORT"]
PAT = re.compile(r"shap_(random|fold)_(RF|LGBM)_(ALL26(?:_M4|_M5_SRC)?)_s(\d)\.npz$")

files = sorted((R / "results/E6").glob("shap_*.npz")) + sorted((R / "results/E9").glob("shap_*.npz"))
per_run, groups = [], []
for p in files:
    m = PAT.search(p.name)
    if not m:
        continue
    prot, model, fs, seed = m.group(1), m.group(2), m.group(3), int(m.group(4))
    with np.load(p, allow_pickle=True) as z:
        phi = z["shap"].astype(float)
        feats = [str(f) for f in z["features"]]
    exp = "E6" if "E6" in p.parts else "E9"
    a = np.abs(phi)
    g = a.mean(axis=(0, 2))
    share = g / g.sum()
    rank = pd.Series(g).rank(ascending=False, method="min").astype(int).to_numpy()
    for i, f in enumerate(feats):
        per_run.append({"experiment": exp, "protocol": prot, "fold": "03-19" if prot == "fold" else "", "model": model,
                        "feature_set": fs, "seed": seed, "n_explained": phi.shape[0],
                        "model_output": "probability" if model == "RF" else "raw margin (log-odds)",
                        "feature": f, "mean_abs_shap": g[i], "share": share[i], "rank": rank[i],
                        **{f"mean_abs_{c}": a[:, i, k].mean() for k, c in enumerate(CLS)}})
    total = a.sum(axis=1).mean()
    for name, G in (("G4_counter_time_flowid", G4), ("PORTS", PORTS)):
        idx = [feats.index(f) for f in G if f in feats]
        if not idx:
            continue
        s = np.abs(phi[:, idx, :].sum(axis=1))
        groups.append({"experiment": exp, "protocol": prot, "model": model, "feature_set": fs, "seed": seed,
                       "group": name, "members_present": ";".join(feats[i] for i in idx),
                       "group_share": s.mean() / total,
                       "max_single_member_share": max(share[i] for i in idx)})

pr = pd.DataFrame(per_run)
gr = pd.DataFrame(groups)

# cross-check E9 against the existing per_run_importance.csv
old = pd.read_csv(R / "results/E9/per_run_importance.csv")
chk = pr[pr.experiment == "E9"].merge(old, on=["protocol", "model", "seed", "feature"], suffixes=("", "_old"))
max_diff = float((chk["share"] - chk["share_old"]).abs().max())
assert len(chk) == len(old) and max_diff < 1e-9, (len(chk), len(old), max_diff)

keys = ["experiment", "protocol", "model", "feature_set", "feature"]
cond = (pr.groupby(keys)
        .agg(n_seeds=("seed", "nunique"), seeds=("seed", lambda s: ";".join(map(str, sorted(s)))),
             share_mean=("share", "mean"), share_min=("share", "min"), share_max=("share", "max"),
             rank_mean=("rank", "mean"), rank_min=("rank", "min"), rank_max=("rank", "max"))
        .reset_index().sort_values(keys[:-1] + ["share_mean"], ascending=[True] * 4 + [False]))

gcond = (gr.groupby(["experiment", "protocol", "model", "feature_set", "group"])
         .agg(n_seeds=("seed", "nunique"), group_share_mean=("group_share", "mean"),
              group_share_min=("group_share", "min"), group_share_max=("group_share", "max"),
              max_single_member_share_mean=("max_single_member_share", "mean"))
         .reset_index())
gcond.insert(5, "seed", "mean")
gout = pd.concat([gr.assign(seed=gr.seed.astype(str)), gcond], ignore_index=True)

stab = []
for exp in ("E6", "E9"):
    for name in ("stability.csv", "rank_similarity.csv"):
        d = pd.read_csv(R / f"results/{exp}/{name}")
        d.insert(0, "source_file", f"results/{exp}/{name}")
        stab.append(d)
stab = pd.concat(stab, ignore_index=True)

pr.to_csv(OUT / "shap_feature_importance_per_run.csv", index=False, encoding="utf-8-sig")
cond.to_csv(OUT / "shap_feature_importance_by_condition.csv", index=False, encoding="utf-8-sig")
gout.to_csv(OUT / "shap_group_shares.csv", index=False, encoding="utf-8-sig")
stab.to_csv(OUT / "shap_rank_stability_summary.csv", index=False, encoding="utf-8-sig")

# safety: no row-level identifiers or raw values in outputs
for f in ["shap_feature_importance_per_run.csv", "shap_feature_importance_by_condition.csv", "shap_group_shares.csv", "shap_rank_stability_summary.csv"]:
    cols = pd.read_csv(OUT / f, nrows=0).columns
    assert not any(c.lower() in {"rows", "row", "row_idx", "rows_idx", "y", "pred", "ipv4_src_addr", "ipv4_dst_addr"} for c in cols), f
print("runs:", pr.groupby("experiment")[["protocol", "model", "feature_set", "seed"]].apply(lambda d: len(d.drop_duplicates())).to_dict(),
      "| per-run rows:", len(pr), "| condition rows:", len(cond), "| group rows:", len(gout), "| stability rows:", len(stab),
      "| E9 cross-check max |diff| share:", max_diff)
