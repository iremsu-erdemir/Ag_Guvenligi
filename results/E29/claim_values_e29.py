"""E29: extract the values needed to classify the E20 SHAP stability claims.
Reads only results/E29/*.csv produced by seedwise_e29.py (no SHAP recomputation, no training).
Writes results/E29/e20_claim_values.csv (refuses to overwrite)."""
import csv
from pathlib import Path

import pandas as pd

OUT = Path("results/E29/e20_claim_values.csv")
assert not OUT.exists(), f"refusing to overwrite {OUT}"
S = pd.read_csv("results/E29/seedwise_similarity.csv", encoding="utf-8-sig")
SH = pd.read_csv("results/E29/seedwise_share_comparison.csv", encoding="utf-8-sig")
C = pd.read_csv("results/E29/seedmatched_cross_condition.csv", encoding="utf-8-sig")
P = pd.read_csv("results/E29/seedwise_shares_per_run.csv", encoding="utf-8-sig")
rows = []


def add(claim, quantity, value, source):
    rows.append({"claim_id": claim, "quantity": quantity, "value": value, "source": source})


def rng(x):
    x = pd.to_numeric(x, errors="coerce").dropna()
    return f"{x.min():.4f}–{x.max():.4f} (n={len(x)})"


tb = S[S.metric == "kendall_tau_b"]
prim = tb[tb.analysis.str.startswith("primary")]
s1 = tb[tb.analysis.str.startswith("S1")]
s2 = tb[tb.analysis.str.startswith("S2")]
e6p, e6s1 = prim[prim.stage == "E6"], s1[s1.stage == "E6"]
add("C4", "E6 within-condition pairwise tau_b, per-condition means", rng(e6p.groupby(["protocol", "model", "feature_set"]).value.mean()), "seedwise_similarity.csv primary")
add("C4", "E6 within-condition pairwise tau_b, all 24 pairs", rng(e6p.value), "seedwise_similarity.csv primary")
add("C4", "E6 pairwise tau_b, S1 joint-zero removed, all 24 pairs", rng(e6s1.value), "seedwise_similarity.csv S1")
add("C4", "E6 pairwise tau_b, S1, per-condition means", rng(e6s1.groupby(["protocol", "model", "feature_set"]).value.mean()), "seedwise_similarity.csv S1")
add("C4", "E6 random pairs tau_b, S2 common rows", rng(s2[s2.stage == "E6"].value), "seedwise_similarity.csv S2")
add("C4", "E9 within-condition pairwise tau_b, all 10 pairs", rng(prim[prim.stage == "E9"].value), "seedwise_similarity.csv primary")
add("C4", "E9 pairwise tau_b, S1, all 10 pairs", rng(s1[s1.stage == "E9"].value), "seedwise_similarity.csv S1")
add("C4", "all 34 pairs tau_b primary", rng(prim.value), "seedwise_similarity.csv primary")
add("C4", "all 34 pairs tau_b S1", rng(s1.value), "seedwise_similarity.csv S1")
t5 = S[(S.metric == "top5_overlap") & S.analysis.str.startswith("primary")]
add("C4", "all 34 pairs top-5 overlap (primary)", rng(t5.value), "seedwise_similarity.csv primary")

ct = C[C.metric == "kendall_tau_b"]
cp, cs1 = ct[ct.analysis == "primary"], ct[ct.analysis.str.startswith("S1", na=False)]
for lab, cid, filt in [("P1 vs P2 (random vs fold 03-19)", "C5", "E6|"), ("RF vs LGBM", "C6", "E6|")]:
    q = cp[(cp.comparison == lab) & cp.a.str.startswith(filt)]
    add(cid, f"{lab}, E6 same-seed tau_b primary", rng(q.value), "seedmatched_cross_condition.csv")
    q1 = cs1[(cs1.comparison == lab) & cs1.a.str.startswith(filt)]
    add(cid, f"{lab}, E6 same-seed tau_b S1", rng(q1.value), "seedmatched_cross_condition.csv")
    for _, r in q.iterrows():
        add(cid, f"{lab}: {r.a} vs {r.b}", round(float(r.value), 4), "seedmatched_cross_condition.csv")
q = cp[(cp.comparison.str.startswith("ALL26_M4 vs")) & cp.a.str.contains("RF")]
add("C7", "RF M4 vs M5_SRC same-seed tau_b primary (fold+random, seeds 0-2)", rng(q.value), "seedmatched_cross_condition.csv")
add("C7", "RF M4 vs M5_SRC same-seed tau_b S1", rng(cs1[(cs1.comparison.str.startswith("ALL26_M4 vs")) & cs1.a.str.contains("RF")].value), "seedmatched_cross_condition.csv")
for _, r in q.iterrows():
    add("C7", f"{r.a} vs {r.b}", round(float(r.value), 4), "seedmatched_cross_condition.csv")
for m, seeds in (("RF", (0, 1, 2)), ("LGBM", (0, 2))):
    for s in seeds:
        fs4 = cp[(cp.comparison.str.startswith("P1 vs P2")) & (cp.a == f"E6|random|{m}|ALL26_M4|{s}")].value.iloc[0]
        fs5 = cp[(cp.comparison.str.startswith("P1 vs P2")) & (cp.a == f"E9|random|{m}|ALL26_M5_SRC|{s}")].value.iloc[0]
        add("C9", f"{m} seed {s}: same-seed P1-P2 tau_b M4 -> M5_SRC", f"{float(fs4):.4f} -> {float(fs5):.4f}", "seedmatched_cross_condition.csv")
for s in (0, 2):
    v = cp[(cp.comparison.str.startswith("ALL26_M4 vs")) & (cp.a == f"E6|fold|LGBM|ALL26_M4|{s}")].value.iloc[0]
    add("C10", f"LGBM fold M4 vs M5_SRC same-seed tau_b, seed {s}", round(float(v), 4), "seedmatched_cross_condition.csv")


def sh(stage, p, m, fs, s, f):
    q = P[(P.stage == stage) & (P.protocol == p) & (P.model == m) & (P.feature_set == fs) & (P.seed == s) & (P.feature == f)]
    return float(q.share.iloc[0])


def pooled(stage, p, m, fs, seeds):
    q = P[(P.stage == stage) & (P.protocol == p) & (P.model == m) & (P.feature_set == fs) & P.seed.isin(seeds)]
    g = q.groupby("feature").mean_abs_shap.mean()
    return g / g.sum()


pl = pooled("E6", "fold", "LGBM", "ALL26_M4", [0, 2])
add("C8", "LGBM fold M4 pooled share FLOW_DURATION (seeds 0,2)", round(pl["FLOW_DURATION_MILLISECONDS"], 4), "seedwise_shares_per_run.csv")
add("C8", "LGBM fold M4 pooled share L4_SRC_PORT (seeds 0,2)", round(pl["L4_SRC_PORT"], 4), "seedwise_shares_per_run.csv")
add("C8", "LGBM fold M4 pooled max other share (seeds 0,2)", round(pl.drop(["FLOW_DURATION_MILLISECONDS", "L4_SRC_PORT"]).max(), 4), "seedwise_shares_per_run.csv")
pl3 = pooled("E6", "fold", "LGBM", "ALL26_M4", [0, 1, 2])
add("C8", "pooled shares FLOW_DURATION / L4_SRC_PORT (seeds 0,1,2)", f"{pl3['FLOW_DURATION_MILLISECONDS']:.4f} / {pl3['L4_SRC_PORT']:.4f}", "seedwise_shares_per_run.csv")
for f in ("FLOW_DURATION_MILLISECONDS", "L4_DST_PORT", "TCP_WIN_SCALE_IN", "TCP_WIN_MSS_IN", "L4_SRC_PORT"):
    add("C8", f"LGBM fold M4 seed 1 share {f}", round(sh("E6", "fold", "LGBM", "ALL26_M4", 1, f), 4), "seedwise_shares_per_run.csv")
q = SH[(SH.stage == "E6") & (SH.protocol == "fold") & (SH.model == "LGBM") & (SH.feature_set == "ALL26_M4")]
for _, r in q.iterrows():
    add("C8/C12", f"LGBM fold M4 seeds {r.seed_pair}: totals / ratio / TVD / tau_b",
        f"{r.total_mean_abs_shap_a:.2f} vs {r.total_mean_abs_shap_b:.2f} / {r.magnitude_ratio_max_over_min:.1f} / {r.tvd_shares_common:.3f} / "
        f"{float(prim[(prim.stage == 'E6') & (prim.protocol == 'fold') & (prim.model == 'LGBM') & (prim.feature_set == 'ALL26_M4') & (prim.seed_pair == r.seed_pair)].value.iloc[0]):.4f}",
        "seedwise_share_comparison.csv + seedwise_similarity.csv")
oth = SH[~((SH.stage == "E6") & (SH.protocol == "fold") & (SH.model == "LGBM") & (SH.feature_set == "ALL26_M4"))]
add("C12", "all other 31 pairs: TVD of shares", rng(oth.tvd_shares_common), "seedwise_share_comparison.csv")
add("C12", "all other 31 pairs: magnitude ratio", rng(oth.magnitude_ratio_max_over_min), "seedwise_share_comparison.csv")
for s in (0, 2):
    m4 = P[(P.stage == "E6") & (P.protocol == "fold") & (P.model == "LGBM") & (P.feature_set == "ALL26_M4") & (P.seed == s)].set_index("feature").share
    m5 = P[(P.stage == "E9") & (P.protocol == "fold") & (P.model == "LGBM") & (P.feature_set == "ALL26_M5_SRC") & (P.seed == s)].set_index("feature").share
    add("C10", f"seed {s}: FLOW_DURATION share M4 -> M5_SRC", f"{m4['FLOW_DURATION_MILLISECONDS']:.4f} -> {m5['FLOW_DURATION_MILLISECONDS']:.4f}", "seedwise_shares_per_run.csv")
    add("C10", f"seed {s}: top-1 feature M5_SRC (share)", f"{m5.idxmax()} ({m5.max():.4f})", "seedwise_shares_per_run.csv")
with open(OUT, "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, list(rows[0]))
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print(r["claim_id"], "|", r["quantity"], "|", r["value"])
