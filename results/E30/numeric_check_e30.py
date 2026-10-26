"""E30: check every number introduced in reports/E30_manuscript_revision.md against the E29 CSV outputs.
Read-only on E29 and on the drafts; writes results/E30/numeric_check_E30.csv (refuses to overwrite)."""
import csv
from pathlib import Path

import pandas as pd

OUT = Path("results/E30/numeric_check_E30.csv")
assert not OUT.exists(), f"refusing to overwrite {OUT}"
D = Path("reports/E30_manuscript_revision.md").read_text(encoding="utf-8")
S = pd.read_csv("results/E29/seedwise_similarity.csv", encoding="utf-8-sig")
C = pd.read_csv("results/E29/seedmatched_cross_condition.csv", encoding="utf-8-sig")
SH = pd.read_csv("results/E29/seedwise_share_comparison.csv", encoding="utf-8-sig")
P = pd.read_csv("results/E29/seedwise_shares_per_run.csv", encoding="utf-8-sig")
V = pd.read_csv("results/E29/verification_vs_stored.csv", encoding="utf-8-sig")
rows = []
f2 = lambda x: f"{x:.2f}"


def chk(cid, text, expected_text, computed, source):
    ok = (expected_text == text) and (text in D)
    rows.append({"check_id": cid, "text_in_E30": text, "found_in_E30": text in D, "value_from_E29": computed,
                 "expected_text": expected_text, "source": source, "result": "PASS" if ok else "FAIL"})


tb = S[S.metric == "kendall_tau_b"]
k = ["stage", "protocol", "model", "feature_set", "seed_pair"]
prim = tb[tb.analysis.str.startswith("primary")]
s1 = tb[tb.analysis.str.startswith("S1")]
e6 = prim[prim.stage == "E6"]
chk("N1", "24 seed pairs", f"{len(e6)} seed pairs", len(e6), "seedwise_similarity.csv")
chk("N2", "all 34 within-condition seed pairs", f"all {len(prim)} within-condition seed pairs", len(prim), "seedwise_similarity.csv")
chk("N3", "τ_b was 0.74–0.97", f"τ_b was {f2(e6.value.min())}–{f2(e6.value.max())}", (e6.value.min(), e6.value.max()), "seedwise_similarity.csv primary E6")
chk("N3b", "(pairwise Kendall τ_b 0.74–0.97)", f"(pairwise Kendall τ_b {f2(prim.value.min())}–{f2(prim.value.max())})", (prim.value.min(), prim.value.max()), "all 34 pairs")
cm = e6.groupby(k[:4]).value.mean()
chk("N4", "condition means 0.80–0.95", f"condition means {f2(cm.min())}–{f2(cm.max())}", (cm.min(), cm.max()), "seedwise_similarity.csv")
t5 = S[(S.metric == "top5_overlap") & S.analysis.str.startswith("primary")]
chk("N5", "at least four of their top-5 features in every pair", "at least four of their top-5 features in every pair" if t5.value.min() == 4 else "?", t5.value.min(), "seedwise_similarity.csv (all 34)")
c = C[(C.metric == "kendall_tau_b") & (C.analysis == "primary")]
p12 = c[c.comparison.str.startswith("P1")]
chk("N6", "(0.78–0.97)", f"({f2(p12.value.min())}–{f2(p12.value.max())})", (p12.value.min(), p12.value.max(), len(p12)), "seedmatched_cross_condition.csv P1 vs P2, E6+E9")
chk("N6b", "0.78–0.97 when each seed is compared under both protocols", f"{f2(p12.value.min())}–{f2(p12.value.max())} when each seed is compared under both protocols", None, "same")
d = prim.set_index(k).value - s1.set_index(k).value
chk("N7", "by 0.01–0.10, mean 0.042", f"by {f2(d.min())}–{f2(d.max())}, mean {d.mean():.3f}", (d.min(), d.max(), d.mean()), "primary minus S1")
chk("N8", "range 0.65–0.96 over all 34 pairs", f"range {f2(s1.value.min())}–{f2(s1.value.max())} over all {len(s1)} pairs", (s1.value.min(), s1.value.max()), "S1")
zero = sorted(set.intersection(*[set(g[g.mean_abs_shap == 0].feature) for _, g in P.groupby(["stage", "protocol", "model", "feature_set", "seed"])]))
chk("N9", "MIN_IP_PKT_LEN, MAX_IP_PKT_LEN, TOTAL_PKTS_EXP and TOTAL_BYTES_EXP",
    "MIN_IP_PKT_LEN, MAX_IP_PKT_LEN, TOTAL_PKTS_EXP and TOTAL_BYTES_EXP" if zero == sorted(["MIN_IP_PKT_LEN", "MAX_IP_PKT_LEN", "TOTAL_PKTS_EXP", "TOTAL_BYTES_EXP"]) else "?",
    "; ".join(zero), "seedwise_shares_per_run.csv (zero in all 35 runs)")
rl = c[(c.comparison == "RF vs LGBM") & c.a.str.startswith("E6|")]
chk("N10", "0.48–0.65 for the same seed, ALL26 and M4", f"{f2(rl.value.min())}–{f2(rl.value.max())} for the same seed, ALL26 and M4", (rl.value.min(), rl.value.max(), len(rl)), "seedmatched RF vs LGBM E6")
rm = c[c.comparison.str.startswith("ALL26_M4 vs") & c.a.str.contains("|RF|", regex=False)]
chk("N11", "0.88–0.96 for the same seed)", f"{f2(rm.value.min())}–{f2(rm.value.max())} for the same seed)", (rm.value.min(), rm.value.max(), len(rm)), "seedmatched RF M4 vs M5_SRC")
inc = {}
for m, seeds in (("RF", (0, 1, 2)), ("LGBM", (0, 2))):
    inc[m] = sum(float(p12[p12.a == f"E9|random|{m}|ALL26_M5_SRC|{s}"].value.iloc[0]) > float(p12[p12.a == f"E6|random|{m}|ALL26_M4|{s}"].value.iloc[0]) for s in seeds)
chk("N12", "(RF: 3 of 3 seeds; LightGBM: both available seeds)", f"(RF: {inc['RF']} of 3 seeds; LightGBM: {'both' if inc['LGBM'] == 2 else inc['LGBM']} available seeds)", inc, "seedmatched P1 vs P2 M4 vs M5_SRC")
lm = c[c.comparison.str.startswith("ALL26_M4 vs") & c.a.str.startswith("E6|fold|LGBM")].set_index("seed").value
chk("N13", "(0.84 and 0.80 for each seed)", f"({f2(lm[0])} and {f2(lm[2])} for each seed)", dict(lm), "seedmatched LGBM fold M4 vs M5_SRC")
q = SH[(SH.stage == "E6") & (SH.protocol == "fold") & (SH.model == "LGBM") & (SH.feature_set == "ALL26_M4")].set_index("seed_pair")
pq = prim[(prim.stage == "E6") & (prim.protocol == "fold") & (prim.model == "LGBM") & (prim.feature_set == "ALL26_M4")].set_index("seed_pair").value
chk("N14", "(τ_b 0.87 and 0.86)", f"(τ_b {f2(pq['0-1'])} and {f2(pq['1-2'])})", dict(pq), "seedwise_similarity.csv")
chk("N15", "was 0.86 in both pairs", f"was {f2(q.loc['0-1'].tvd_shares_common)} in both pairs" if f2(q.loc['0-1'].tvd_shares_common) == f2(q.loc['1-2'].tvd_shares_common) else "?", (q.loc['0-1'].tvd_shares_common, q.loc['1-2'].tvd_shares_common), "seedwise_share_comparison.csv")
chk("N16", "factors of 213 and 93", f"factors of {q.loc['0-1'].magnitude_ratio_max_over_min:.0f} and {q.loc['1-2'].magnitude_ratio_max_over_min:.0f}", (q.loc['0-1'].magnitude_ratio_max_over_min, q.loc['1-2'].magnitude_ratio_max_over_min), "seedwise_share_comparison.csv")
chk("N17", "a factor of 2.3 in magnitude (distance 0.08)", f"a factor of {q.loc['0-2'].magnitude_ratio_max_over_min:.1f} in magnitude (distance {f2(q.loc['0-2'].tvd_shares_common)})", (q.loc['0-2'].magnitude_ratio_max_over_min, q.loc['0-2'].tvd_shares_common), "seedwise_share_comparison.csv")
o = SH.drop(SH[(SH.stage == "E6") & (SH.protocol == "fold") & (SH.model == "LGBM") & (SH.feature_set == "ALL26_M4")].index)
chk("N18", "In the other 31 seed pairs, the distance was at most 0.11 and magnitudes differed by at most 4%",
    f"In the other {len(o)} seed pairs, the distance was at most {f2(o.tvd_shares_common.max())} and magnitudes differed by at most {round((o.magnitude_ratio_max_over_min.max() - 1) * 100)}%",
    (len(o), o.tvd_shares_common.max(), o.magnitude_ratio_max_over_min.max()), "seedwise_share_comparison.csv")
tr = lambda s: s.replace(".", ",")
chk("N19", "(çift bazında Kendall τ_b 0,74–0,97)", tr(f"(çift bazında Kendall τ_b {f2(prim.value.min())}–{f2(prim.value.max())})"), None, "N3b")
chk("N20", "protokoller arasında (0,78–0,97)", tr(f"protokoller arasında ({f2(p12.value.min())}–{f2(p12.value.max())})"), None, "N6")
# retained E20 numbers: verified in E29 against stored tables
for cid, t, key in [("R1", "τ_b 0.84–0.89", "random vs fold 03-19"), ("R2", "τ_b 0.53–0.62", "RF vs LGBM"),
                    ("R3", "τ_b 0.93–0.96", "M4 vs M5_SRC"), ("R4", "0.849→0.912", "E6 random vs fold"),
                    ("R5", "0.867→0.922", "E6 random vs fold"), ("R6", "τ_b = 0.824", "M4 vs M5_SRC, fold")]:
    sub = V[V.key.str.contains(key, regex=False)]
    rows.append({"check_id": cid, "text_in_E30": t, "found_in_E30": t in D, "value_from_E29": f"{len(sub)} verification rows, all PASS: {bool((sub.result == 'PASS').all())}",
                 "expected_text": t, "source": "results/E29/verification_vs_stored.csv", "result": "PASS" if (t in D and len(sub) and (sub.result == 'PASS').all()) else "FAIL"})
with open(OUT, "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, list(rows[0]))
    w.writeheader()
    w.writerows(rows)
R = pd.DataFrame(rows)
print(R.result.value_counts().to_dict())
print(R[R.result != "PASS"].to_string())
