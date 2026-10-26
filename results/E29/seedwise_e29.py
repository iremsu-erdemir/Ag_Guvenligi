"""E29: seed-wise SHAP rank similarity and share comparison from the stored E6/E9 SHAP records.
Rules fixed in reports/E29_preflight_audit.md section 3 before this script was run.
No model training, no SHAP computation. Reads only the 'shap', 'rows', 'features' keys of the
stored .npz files (allow_pickle=False) and the stored E6/E9 summary CSVs.
Definitions identical to src/xai_ids_audit/shap_e3e6_summarize.py (importances, sim):
  global[f] = mean over rows and classes of |phi|; share = global / sum(global);
  Kendall tau-b = scipy.stats.kendalltau default; Spearman = scipy.stats.spearmanr;
  top-5 overlap = |nlargest(5) & nlargest(5)| on the common features (order of the first vector).
Writes only new files in results/E29/ (refuses to overwrite)."""
import csv
import itertools
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kendalltau, spearmanr

OUT = Path("results/E29")
FILES = ["seedwise_similarity.csv", "seedwise_share_comparison.csv", "seedwise_shares_per_run.csv",
         "seedmatched_cross_condition.csv", "excluded_or_incomplete_conditions.csv", "verification_vs_stored.csv"]
for f in FILES:
    assert not (OUT / f).exists(), f"refusing to overwrite {OUT / f}"
TOL = 1e-12

# ---------- load ----------
R = {}
for stage in ("E6", "E9"):
    for line in (Path("results") / stage / "shap_runs.jsonl").read_text().splitlines():
        r = json.loads(line)
        z = np.load(Path("results") / stage / r["shap_file"], allow_pickle=False)
        phi = z["shap"].astype(np.float64)
        feats = [str(x) for x in z["features"]]
        R[(stage, r["protocol"], r["model"], r["feature_set"], r["seed"])] = {
            "phi": phi, "features": feats, "rows": z["rows"].astype(np.int64),
            "fold": r["fold"] or "", "file": f"results/{stage}/{r['shap_file']}"}


def glob_imp(phi, feats):
    return pd.Series(np.abs(phi).mean(axis=(0, 2)), index=feats)


for v in R.values():
    v["g"] = glob_imp(v["phi"], v["features"])


def sim(a, b, drop_joint_zero=False):
    common = [f for f in a.index if f in b.index]
    a, b = a[common], b[common]
    if drop_joint_zero:
        keep = [f for f in common if not (a[f] == 0 and b[f] == 0)]
        a, b = a[keep], b[keep]
    na, nb = a.nlargest(6), b.nlargest(6)
    tie5 = (len(na) > 5 and na.iloc[4] == na.iloc[5]) or (len(nb) > 5 and nb.iloc[4] == nb.iloc[5])
    return {"n_features": len(a), "kendall_tau_b": float(kendalltau(a, b).statistic),
            "spearman": float(spearmanr(a, b).statistic),
            "top5_overlap": len(set(a.nlargest(5).index) & set(b.nlargest(5).index)), "top5_tie": bool(tie5)}


def share_cmp(a, b):
    common = [f for f in a.index if f in b.index]
    sa, sb = a / a.sum(), b / b.sum()
    d = (sa[common] - sb[common]).abs()
    return {"total_mean_abs_shap_a": float(a.sum()), "total_mean_abs_shap_b": float(b.sum()),
            "magnitude_ratio_max_over_min": float(max(a.sum(), b.sum()) / min(a.sum(), b.sum())),
            "tvd_shares_common": float(0.5 * d.sum()), "max_abs_share_diff": float(d.max()),
            "max_abs_share_diff_feature": d.idxmax(),
            "top1_a": sa.idxmax(), "top1_share_a": float(sa.max()),
            "top1_b": sb.idxmax(), "top1_share_b": float(sb.max()), "same_top1": sa.idxmax() == sb.idxmax(),
            "n_features_common": len(common), "share_sum_common_a": float(sa[common].sum()),
            "share_sum_common_b": float(sb[common].sum())}


conds = sorted({k[:4] for k in R})
SEEDS = (0, 1, 2)
sim_rows, share_rows, excl, ver = [], [], [], []


def base(c, sa, sb):
    return {"stage": c[0], "protocol": c[1], "fold": "03-19" if c[1] == "fold" else "",
            "model": c[2], "feature_set": c[3], "seed_pair": f"{sa}-{sb}", "seed_a": sa, "seed_b": sb}


for c in conds:
    avail = [s for s in SEEDS if c + (s,) in R]
    for s in SEEDS:
        if s not in avail:
            excl.append({"stage": c[0], "protocol": c[1], "model": c[2], "feature_set": c[3], "seed": s,
                         "status": "excluded", "reason": "main SHAP run failed (shap ExplainerError: additivity check); "
                         "diagnostic_only values excluded by E9 protocol (results/E9/run_status.csv)",
                         "affected": f"seed pairs with seed {s} not computed; only {avail} used"})
    for sa, sb in itertools.combinations(avail, 2):
        A, B = R[c + (sa,)], R[c + (sb,)]
        assert A["features"] == B["features"]
        ra, rb = set(A["rows"].tolist()), set(B["rows"].tolist())
        same_rows = ra == rb
        status = "valid" if same_rows else "valid (explained rows differ; seed confounded with split and rows)"
        b0 = base(c, sa, sb)
        rowinfo = {"n_rows_a": len(ra), "n_rows_b": len(rb)}
        p = sim(A["g"], B["g"])
        p1 = sim(A["g"], B["g"], drop_joint_zero=True)
        variants = [("primary (E6/E9 method, all common features)", p, len(ra & rb) if same_rows else "", status),
                    ("S1 joint-zero features removed", p1, len(ra & rb) if same_rows else "", status)]
        if not same_rows:
            common_rows = sorted(ra & rb)
            ia = np.searchsorted(np.sort(A["rows"]), common_rows)
            ma = {r: i for i, r in enumerate(A["rows"].tolist())}
            mb = {r: i for i, r in enumerate(B["rows"].tolist())}
            ga = glob_imp(A["phi"][[ma[r] for r in common_rows]], A["features"])
            gb = glob_imp(B["phi"][[mb[r] for r in common_rows]], B["features"])
            variants.append(("S2 common explained rows only", sim(ga, gb), len(common_rows),
                             "valid (rows matched; split still differs by seed)"))
        for name, v, nrows, st in variants:
            for m in ("kendall_tau_b", "spearman", "top5_overlap"):
                sim_rows.append({**b0, "analysis": name, "metric": m, "value": v[m],
                                 "n_features_compared": v["n_features"], **rowinfo, "n_rows_used_each": nrows if nrows != "" else f"{len(ra)}/{len(rb)}",
                                 "top5_tie_flag": v["top5_tie"], "validity_status": st})
        share_rows.append({**b0, **rowinfo, "same_explained_rows": same_rows, "units": "probability" if c[2] == "RF" else "log-odds",
                           **share_cmp(A["g"], B["g"]), "validity_status": status})

# per-run shares
per_run = []
for k, v in sorted(R.items()):
    g = v["g"]
    s = g / g.sum()
    rk = g.rank(ascending=False, method="average")
    for f in g.index:
        per_run.append({"stage": k[0], "protocol": k[1], "model": k[2], "feature_set": k[3], "seed": k[4],
                        "feature": f, "mean_abs_shap": float(g[f]), "share": float(s[f]), "rank_avg_ties": float(rk[f]),
                        "n_explained": len(v["rows"])})

# ---------- S3: same seed, different condition ----------
cross = []


def add_cross(label, ka, kb, rows_note):
    if ka not in R or kb not in R:
        miss = ka if ka not in R else kb
        cross.append({"comparison": label, "a": "|".join(map(str, ka)), "b": "|".join(map(str, kb)), "seed": ka[4],
                      "metric": "kendall_tau_b", "value": "", "n_features_compared": "", "validity_status":
                      f"excluded: no main SHAP record for {'|'.join(map(str, miss))}"})
        return
    for name, dz in (("primary", False), ("S1 joint-zero removed", True)):
        v = sim(R[ka]["g"], R[kb]["g"], drop_joint_zero=dz)
        for m in ("kendall_tau_b", "spearman", "top5_overlap"):
            cross.append({"comparison": label, "a": "|".join(map(str, ka)), "b": "|".join(map(str, kb)), "seed": ka[4],
                          "analysis": name, "metric": m, "value": v[m], "n_features_compared": v["n_features"],
                          "top5_tie_flag": v["top5_tie"], "validity_status": rows_note})


FS_STAGE = {"ALL26": "E6", "ALL26_M4": "E6", "ALL26_M5_SRC": "E9"}
for s in SEEDS:
    for m in ("RF", "LGBM"):
        for fs in FS_STAGE:
            st = FS_STAGE[fs]
            add_cross("P1 vs P2 (random vs fold 03-19)", (st, "random", m, fs, s), (st, "fold", m, fs, s),
                      "valid (different explained rows by design, as in E6/E9)")
    for p in ("random", "fold"):
        for fs in FS_STAGE:
            st = FS_STAGE[fs]
            add_cross("RF vs LGBM", (st, p, "RF", fs, s), (st, p, "LGBM", fs, s), "valid (same explained rows)")
        for m in ("RF", "LGBM"):
            add_cross("ALL26 vs ALL26_M4 (22 common)", ("E6", p, m, "ALL26", s), ("E6", p, m, "ALL26_M4", s),
                      "valid (same explained rows)")
            add_cross("ALL26_M4 vs ALL26_M5_SRC (21 common)", ("E6", p, m, "ALL26_M4", s), ("E9", p, m, "ALL26_M5_SRC", s),
                      "valid (same explained rows, results/E9/row_identity_check.json)")

# ---------- verification against stored summaries ----------
SR = pd.DataFrame(sim_rows)
prim = SR[SR.analysis.str.startswith("primary")]


def stab(stage, protocol, model, fs):
    q = prim[(prim.stage == stage) & (prim.protocol == protocol) & (prim.model == model) & (prim.feature_set == fs)]
    k = q[q.metric == "kendall_tau_b"].value.astype(float)
    sp = q[q.metric == "spearman"].value.astype(float)
    t5 = q[q.metric == "top5_overlap"].value.astype(float)
    return k.mean(), k.min(), sp.mean(), int(t5.min())


def vrow(src, key, field, stored, recomputed, crit):
    if crit == "exact":
        ok = stored == recomputed
        d = ""
    else:
        d = abs(float(stored) - float(recomputed))
        ok = d <= TOL
    ver.append({"source": src, "key": key, "field": field, "stored": stored, "recomputed": recomputed,
                "abs_diff": d, "criterion": crit, "result": "PASS" if ok else "FAIL"})


for _, r in pd.read_csv("results/E6/stability.csv").iterrows():
    km, kmin, spm, t5 = stab("E6", r.protocol, r.model, r.feature_set)
    key = f"{r.protocol}|{r.model}|{r.feature_set}"
    vrow("results/E6/stability.csv", key, "kendall_mean", r.kendall_mean, km, "abs<=1e-12")
    vrow("results/E6/stability.csv", key, "kendall_min", r.kendall_min, kmin, "abs<=1e-12")
    vrow("results/E6/stability.csv", key, "spearman_mean", r.spearman_mean, spm, "abs<=1e-12")
    vrow("results/E6/stability.csv", key, "top5_overlap_min", int(r.top5_overlap_min), t5, "exact")
for _, r in pd.read_csv("results/E9/stability.csv").iterrows():
    km, kmin, spm, t5 = stab("E9", r.protocol, r.model, "ALL26_M5_SRC")
    key = f"{r.protocol}|{r.model}|ALL26_M5_SRC"
    vrow("results/E9/stability.csv", key, "kendall_mean", r.kendall_mean, km, "abs<=1e-12")
    vrow("results/E9/stability.csv", key, "kendall_min", r.kendall_min, kmin, "abs<=1e-12")
    vrow("results/E9/stability.csv", key, "spearman_mean", r.spearman_mean, spm, "abs<=1e-12")
    vrow("results/E9/stability.csv", key, "top5_min", int(r.top5_min), t5, "exact")
    n_pairs = int((prim[(prim.stage == "E9") & (prim.protocol == r.protocol) & (prim.model == r.model)].metric == "kendall_tau_b").sum())
    vrow("results/E9/stability.csv", key, "n_pairs", int(r.n_pairs), n_pairs, "exact")


# seed-averaged comparisons as in E6/E9 (to re-derive the values cited in E20)
def avg(stage, p, m, fs, seeds):
    return pd.concat([R[(stage, p, m, fs, s)]["g"] for s in seeds], axis=1).mean(axis=1)


S012 = [0, 1, 2]
for _, r in pd.read_csv("results/E6/rank_similarity.csv").iterrows():
    if r.comparison.startswith("ALL26 vs"):
        v = sim(avg("E6", r.protocol, r.model, "ALL26", S012), avg("E6", r.protocol, r.model, "ALL26_M4", S012))
    elif r.comparison.startswith("random vs fold"):
        v = sim(avg("E6", "random", r.model, r.feature_set, S012), avg("E6", "fold", r.model, r.feature_set, S012))
    else:
        v = sim(avg("E6", r.protocol, "RF", r.feature_set, S012), avg("E6", r.protocol, "LGBM", r.feature_set, S012))
    key = f"{r.comparison}|{r.protocol}|{r.model}|{r.feature_set}"
    vrow("results/E6/rank_similarity.csv", key, "kendall_tau_b", r.kendall_tau_b, v["kendall_tau_b"], "abs<=1e-12")
    vrow("results/E6/rank_similarity.csv", key, "spearman", r.spearman, v["spearman"], "abs<=1e-12")
    vrow("results/E6/rank_similarity.csv", key, "top5_overlap", int(r.top5_overlap), v["top5_overlap"], "exact")
AV9 = lambda p, m: [s for s in S012 if ("E9", p, m, "ALL26_M5_SRC", s) in R]
for _, r in pd.read_csv("results/E9/rank_similarity.csv").iterrows():
    c = r.comparison
    if c.startswith("random vs fold 03-19 (M5_SRC)"):
        v = sim(avg("E9", "random", r.model, "ALL26_M5_SRC", AV9("random", r.model)),
                avg("E9", "fold", r.model, "ALL26_M5_SRC", AV9("fold", r.model)))
    elif c.startswith("E6 random vs fold"):
        v = sim(avg("E6", "random", r.model, "ALL26_M4", AV9("random", r.model)),
                avg("E6", "fold", r.model, "ALL26_M4", AV9("fold", r.model)))
    elif c.startswith("M4 vs M5_SRC"):
        p = "random" if "random" in c else "fold"
        v = sim(avg("E6", p, r.model, "ALL26_M4", AV9(p, r.model)), avg("E9", p, r.model, "ALL26_M5_SRC", AV9(p, r.model)))
    else:
        p = "random" if "random" in c else "fold"
        v = sim(avg("E9", p, "RF", "ALL26_M5_SRC", AV9(p, "RF")), avg("E9", p, "LGBM", "ALL26_M5_SRC", AV9(p, "LGBM")))
    key = f"{c}|{r.model}"
    vrow("results/E9/rank_similarity.csv", key, "kendall_tau_b", r.kendall_tau_b, v["kendall_tau_b"], "abs<=1e-12")
    vrow("results/E9/rank_similarity.csv", key, "spearman", r.spearman, v["spearman"], "abs<=1e-12")
    vrow("results/E9/rank_similarity.csv", key, "top5_overlap", int(r.top5_overlap), v["top5_overlap"], "exact")

# per-run importances vs E18 (cross-check of the importance definition)
e18 = pd.read_csv("results/E18/shap_feature_importance_per_run.csv")
mx, nchk = 0.0, 0
for _, r in e18.iterrows():
    k = (r.experiment, r.protocol, r.model, r.feature_set, int(r.seed))
    if k in R:
        mx = max(mx, abs(R[k]["g"][r.feature] - r.mean_abs_shap))
        nchk += 1
vrow("results/E18/shap_feature_importance_per_run.csv", f"{nchk} feature-run rows", "max |mean_abs_shap diff|", 0.0, mx, "abs<=1e-12")

# not-available conditions (no SHAP records)
for what, why in [("seeds 3 and 4 (all SHAP conditions)", "SHAP planned and computed only for seeds 0-2 (E6, E9)"),
                  ("E9 fold LGBM ALL26_M5_SRC diagnostic_only seed 1", "diagnostic re-computation; excluded by E9 protocol; not used"),
                  ("E9 pre-recovery partial files (9 of 12)", "superseded by final E9 records; not used"),
                  ("ALL26_M5_DST, M3, M6, other folds (15/16/17/18/20 March)", "no SHAP computed"),
                  ("same-seed P1 vs P2 / M4 vs M5_SRC for LGBM fold seed 1", "requires E9 fold LGBM seed 1 (excluded)")]:
    excl.append({"stage": "", "protocol": "", "model": "", "feature_set": what, "seed": "", "status": "not available / not used",
                 "reason": why, "affected": "no comparison computed; no value imputed"})


def write(name, rows):
    cols = []
    for r in rows:
        for k in r:
            if k not in cols:
                cols.append(k)
    with open(OUT / name, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, cols)
        w.writeheader()
        w.writerows(rows)


write("seedwise_similarity.csv", sim_rows)
write("seedwise_share_comparison.csv", share_rows)
write("seedwise_shares_per_run.csv", per_run)
write("seedmatched_cross_condition.csv", cross)
write("excluded_or_incomplete_conditions.csv", excl)
write("verification_vs_stored.csv", ver)

V = pd.DataFrame(ver)
print("verification:", V.result.value_counts().to_dict())
print(V[V.result == "FAIL"].to_string())
print("seed pairs (primary):", int((prim.metric == "kendall_tau_b").sum()))
pd.set_option("display.width", 250)
pv = SR[SR.metric == "kendall_tau_b"].pivot_table(index=["stage", "protocol", "model", "feature_set", "seed_pair"],
                                                    columns="analysis", values="value", aggfunc="first")
print(pv.round(4).to_string())
SH = pd.DataFrame(share_rows)
print(SH[["stage", "protocol", "model", "feature_set", "seed_pair", "total_mean_abs_shap_a", "total_mean_abs_shap_b",
          "magnitude_ratio_max_over_min", "tvd_shares_common", "max_abs_share_diff", "max_abs_share_diff_feature",
          "top1_a", "top1_b"]].round(4).to_string())
CR = pd.DataFrame(cross)
q = CR[(CR.metric == "kendall_tau_b") | CR.value.eq("")]
print(q.pivot_table(index=["comparison", "a", "b"], columns="analysis", values="value", aggfunc="first").round(4).to_string()
      if "analysis" in q else q.to_string())
print(CR[CR.value.eq("")][["comparison", "a", "b", "validity_status"]].to_string())
