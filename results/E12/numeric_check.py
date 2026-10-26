"""E12 numeric claim check (read-only).

Recomputes, from stored per-run result files (no model training), the numbers
stated in reports/E11_manuscript_revision.md and writes
results/E12/numeric_claim_check.csv.

Status rules:
  verified          value recomputed (or found verbatim) and equal at the displayed precision
  rounding          equal after rounding to the displayed precision but displayed with a
                    different convention (e.g. range end-points, 0.80 vs 0.799)
  inconsistent      manuscript value differs from the source
  not_verifiable    no source found
Run from the project root:  python results/E12/numeric_check.py
"""
import csv
import json
import math
import re
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

R = Path(".")
MS = (R / "reports/E11_manuscript_revision.md").read_text(encoding="utf-8").splitlines()


def ms_line(snippet):
    for i, l in enumerate(MS, 1):
        if snippet in l:
            return i
    return None


def jl(p):
    return [json.loads(x) for x in (R / p).read_text(encoding="utf-8").splitlines()]


rows = []


def add(cid, section, snippet, expected, computed, source, status=None, note="", decimals=None):
    line = ms_line(snippet)
    if status is None:
        if computed is None:
            status = "not_verifiable"
        elif decimals is not None and isinstance(computed, (int, float, np.floating)):
            status = "verified" if round(float(computed), decimals) == round(float(expected), decimals) else "inconsistent"
        else:
            status = "verified" if str(computed) == str(expected) else "inconsistent"
    if line is None:
        status = "not_found_in_manuscript" if status == "verified" else status
        note = (note + " | snippet not found in manuscript").strip(" |")
    rows.append({"id": cid, "section": section, "manuscript_line": line, "manuscript_snippet": snippet,
                 "expected_in_manuscript": expected,
                 "recomputed_or_found": (round(float(computed), 6) if isinstance(computed, (float, np.floating)) else computed),
                 "source": source, "status": status, "correction_needed": note})


def ci(x):
    x = np.asarray(x, float)
    return stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / math.sqrt(len(x))


# ---------------- data audit (E3)
dup = json.loads((R / "results/data_audit/e3_duplicates.json").read_text())
add("D1", "Abstract/4.2", "5,789,190 rows are exact duplicates", 5789190, dup["duplicate_rows"], "results/data_audit/e3_duplicates.json: duplicate_rows")
add("D2", "Abstract/4.1", "30,147,687", 30147687, dup["total_rows"], "results/data_audit/e3_duplicates.json: total_rows")
add("D3", "4.2", "24,358,497 rows remain", 24358497, dup["rows_after_dedup"], "e3_duplicates.json: rows_after_dedup")
pairs = {(p["first_occurrence_in"][:9], p["duplicate_in"][:9]): p["rows"] for p in dup["duplicate_pairs"]}
add("D4", "4.2", "the 1,286,188 DoS rows of 17 March", 1286188, pairs.get(("dos-03-17", "dos-03-18")), "e3_duplicates.json: duplicate_pairs")
n17 = sum(v for (a, b), v in pairs.items() if a == "normal-03" and b != "normal-03")  # placeholder
normal_pairs = [p["rows"] for p in dup["duplicate_pairs"] if p["first_occurrence_in"].startswith("normal-03-17")]
add("D5", "4.2", "the 4,502,798 normal rows of 17 March", 4502798, sum(normal_pairs), "e3_duplicates.json (2,137,809 + 2,364,989)")
fs = json.loads((R / "results/data_audit/file_stats_seed20261018.json").read_text())
tfe = min(f["frac_TOTAL_FLOWS_EXP_eq_FLOW_ID"] for f in fs["files"])
add("D6", "4.3", "TOTAL_FLOWS_EXP equals FLOW_ID in 100%", 1.0, tfe, "file_stats_seed20261018.json: min frac over 19 files", decimals=6)
diag = json.loads((R / "results/data_audit/e3_diagnostics.json").read_text())
lab = diag["label_distribution"]["sample1_after"]
add("D7", "4.2", "243,743 rows", 243743, sum(v["n"] for v in lab.values()), "e3_diagnostics.json: sample1_after")
add("D8", "4.2", "DoS 51,347", 51347, lab["Denial of Service"]["n"], "e3_diagnostics.json")
add("D9", "4.2", "Normal 150,758", 150758, lab["None"]["n"], "e3_diagnostics.json")
add("D10", "4.2", "PortScan 41,638", 41638, lab["Port Scanning"]["n"], "e3_diagnostics.json")
fb, fa = diag["label_distribution"]["full_before"], diag["label_distribution"]["full_after"]
add("D11", "4.2", "PortScan share changes from 13.83% to 17.12%", "13.83→17.12",
    f"{fb['Port Scanning']['pct']:.2f}→{fa['Port Scanning']['pct']:.2f}", "e3_diagnostics.json: full_before/after")
sw = diag["switched"]["unit_test_flows_with_duration_ge_2s"]
add("D12", "4.3", "among 305,280 sampled flows", 305280, sw["n"], "e3_diagnostics.json: unit test n")
add("D13", "4.3", "100% of cases and (LAST − FIRST) in 0%", "1.0/0.0", f"{sw['frac_consistent_with_seconds']}/{sw['frac_consistent_with_milliseconds']}", "e3_diagnostics.json")
add("D14", "4.3", "0.999997", 0.999997, diag["flow_id"]["spearman_FLOW_ID_vs_FIRST_SWITCHED_within_file_median"], "e3_diagnostics.json", decimals=6)
ip = json.loads((R / "results/data_audit/e3_attacker_ip_in_normal.json").read_text())
add("D15", "4.3", "26.4% of sampled normal rows", 26.4, 100 * ip["frac_normal_rows_in_08:20-12:00_utc_window"], "e3_attacker_ip_in_normal.json", decimals=1)
add("D16", "4.1", "31,433,875 records", "31,433,875 = 30,147,687 + 1,286,188", f"{30147687 + 1286188:,} = 30,147,687 + 1,286,188",
    "arithmetic on D2/D4; XAI-IDS Table 5 (docs/literature/Arreche2024_XAI-IDS.txt l.753)",
    status="verified" if 30147687 + 1286188 == 31433875 else "inconsistent")
add("D17", "4.1", "62.20% / 24.53% / 13.27%", "62.20/24.53/13.27",
    "/".join(f"{100 * v / 31433875:.2f}" for v in (19552134, 6425161 + 1286188, 4170392)), "recomputed from full-data class counts with dos-03-17 counted twice")

# ---------------- code audit
ca = json.loads((R / "results/code_audit/repo_column_audit.json").read_text())
nmis = {s["script"]: len(s["mislabelled"]) for s in ca["scripts"]}
add("A1", "Abstract/6.1", "mislabel 17 of 27", "17/27", f"{nmis['RF_all_final.py']}/27 and {nmis['DNN_all_final.py']}/27",
    "results/code_audit/repo_column_audit.json", status="verified" if nmis["RF_all_final.py"] == nmis["DNN_all_final.py"] == 17 else "inconsistent")
oh = (R / "results/code_audit/onehot_join_simulation.txt").read_text()
m = re.search(r"frac=1: .*agrees with own PROTOCOL_MAP=([0-9.]+)", oh)
add("A2", "6.1", "only about 28% of rows", 0.28, float(m.group(1)) if m else None, "results/code_audit/onehot_join_simulation.txt", decimals=2)

# ---------------- E0 reproduction
e0 = [r for r in jl("results/E0/runs.jsonl")]
def e0vals(model, fs, variant="R", metric="repo_F1", test="test_oversampled"):
    return [r["eval"][test][metric] for r in e0 if r["model"] == model and r["feature_set"] == fs and r["variant"] == variant]
v = e0vals("RF", "F15"); add("E0a", "6.1", "pooled F1 0.9980 ± 0.0002", "0.9980 ± 0.0002", f"{np.mean(v):.4f} ± {ci(v):.4f}", "results/E0/runs.jsonl (R, RF, F15, test_oversampled)")
v = e0vals("DNN", "F15"); add("E0b", "6.1", "pooled F1 0.9855 ± 0.0007", "0.9855 ± 0.0007", f"{np.mean(v):.4f} ± {ci(v):.4f}", "results/E0/runs.jsonl (R, DNN, F15)")
v = e0vals("DNN", "F15", metric="repo_Mcc"); add("E0c", "6.1", "MCC was 0.978", 0.978, np.mean(v), "results/E0/runs.jsonl (R, DNN, F15, repo_Mcc)", decimals=3)
v = e0vals("DNN", "F15", metric="repo_Acc"); add("E0d", "6.1", "pooled accuracy and F1 were reproduced", "pooled Acc rounds to 0.99", f"{np.mean(v):.4f}", "results/E0/runs.jsonl (repo_Acc)",
    status="verified" if round(np.mean(v), 2) == 0.99 else "inconsistent")
v = e0vals("LGBM", "F15"); add("E0e", "6.1", "0.9990 ± 0.0008", "0.9990 ± 0.0008", f"{np.mean(v):.4f} ± {ci(v):.4f}", "results/E0/runs.jsonl (R, LGBM, F15)")
v = e0vals("LGBM", "F12_RF"); add("E0f", "6.1", "0.85 ± 0.11", "0.85 ± 0.11", f"{np.mean(v):.2f} ± {ci(v):.2f}", "results/E0/runs.jsonl (R, LGBM, F12_RF)")
add("E0g", "6.1", "1 − 2·0.45/3 = 0.70", 0.70, 1 - 2 * 0.45 / 3, "algebra", decimals=2)
e0rows = {r["sample_rows"] for r in e0}
add("E0h", "4.2 vs 6.1", "This gives 243,743 rows", "E1–E9 data = 243,743 rows", f"E0 used {sorted(e0rows)} rows (non-de-duplicated 1% sample)",
    "results/E0/runs.jsonl: sample_rows", status="inconsistent",
    note="Manuscript §4.2 states the experimental data are 243,743 rows; E0 (§6.1 reproduction) used the earlier non-de-duplicated 1% sample of 301,472 rows. State this explicitly in §4.2/§6.1.")

# ---------------- E1 random split
e1 = pd.read_csv(R / "results/E1/per_seed.csv")
def e1s(model, fs, metric="macro_f1"):
    v = e1[(e1.model == model) & (e1.feature_set == fs)][metric].to_numpy()
    return f"{v.mean():.4f} ± {ci(v):.4f}" if len(v) > 1 and v.std() > 0 else f"{v.mean():.4f}"
for cid, model, fs, exp in [("E1a", "RF", "ALL26", "0.9991 ± 0.0002"), ("E1b", "LGBM", "ALL26", "0.9997 ± 0.0001"),
                            ("E1c", "RF", "ALL26_M3", "0.9978 ± 0.0001"), ("E1d", "LGBM", "ALL26_M3", "0.9997 ± 0.0001"),
                            ("E1e", "RF", "ALL26_M4", "0.9977 ± 0.0001"), ("E1f", "LGBM", "ALL26_M4", "0.9995 ± 0.0001"),
                            ("E1g", "RF", "THREE", "0.9100 ± 0.0004"), ("E1h", "LGBM", "THREE", "0.8932 ± 0.0018"),
                            ("E1i", "RF", "TFE", "0.9093 ± 0.0004"), ("E1j", "LGBM", "TFE", "0.8849 ± 0.0049"),
                            ("E1k", "RF", "FS", "0.9091 ± 0.0003"), ("E1l", "LGBM", "FS", "0.8844 ± 0.0022"),
                            ("E1m", "RF", "LS", "0.9088 ± 0.0003"), ("E1n", "LGBM", "LS", "0.8842 ± 0.0042"),
                            ("E1o", "RF", "CTRL_DURATION", "0.7492 ± 0.0011"), ("E1p", "LGBM", "CTRL_DURATION", "0.7468 ± 0.0014"),
                            ("E1q", "RF", "CTRL_NOISE", "0.2988 ± 0.0124"), ("E1r", "LGBM", "CTRL_NOISE", "0.2995 ± 0.0039")]:
    add(cid, "6.2 Table 2", exp, exp, e1s(model, fs), f"results/E1/per_seed.csv ({model},{fs})")
add("E1s", "6.2 Table 2", "| Class-prior baseline | 0.2548 |", "0.2548", e1s("DUMMY", "ALL26"), "results/E1/per_seed.csv (DUMMY)")
A = e1[(e1.model == "RF") & (e1.feature_set == "ALL26")].set_index("seed").macro_f1
B = e1[(e1.model == "RF") & (e1.feature_set == "ALL26_M4")].set_index("seed").macro_f1
d = A - B
add("E1t", "6.2", "+0.0014 ± 0.0003 (5/5 seeds)", "+0.0014 ± 0.0003 (5/5)", f"+{d.mean():.4f} ± {ci(d):.4f} ({(d > 0).sum()}/5)", "results/E1/per_seed.csv paired")
singles = [e1[(e1.model == m) & (e1.feature_set == f)].macro_f1.mean() for m in ("RF", "LGBM") for f in ("TFE", "FS", "LS")]
add("E1u", "Abstract/6.2", "0.88–0.91", "0.88–0.91", f"{min(singles):.2f}–{max(singles):.2f}", "results/E1/per_seed.csv (TFE/FS/LS)")
gap = [e1[(e1.model == m) & (e1.feature_set == f)].macro_f1.mean() - e1[(e1.model == m) & (e1.feature_set == "CTRL_DURATION")].macro_f1.mean()
       for m in ("RF", "LGBM") for f in ("TFE", "FS", "LS")]
add("E1v", "6.2", "by 0.14–0.16 macro-F1", "0.14–0.16", f"{min(gap):.2f}–{max(gap):.2f}", "results/E1/per_seed.csv")
same = (e1[e1.feature_set == "TFE"].sort_values(["model", "seed"]).macro_f1.to_numpy() == e1[e1.feature_set == "CTRL_FLOW_ID"].sort_values(["model", "seed"]).macro_f1.to_numpy()).all()
add("E1w", "6.2", "gave identical results in every seed", True, bool(same), "results/E1/per_seed.csv (TFE vs CTRL_FLOW_ID)")
ea = json.loads((R / "results/E1/error_analysis_FS_seed0.json").read_text())
add("E1x", "6.2", "all 5,890 Normal→DoS errors", 5890, ea["normal_pred_DoS"], "results/E1/error_analysis_FS_seed0.json")
add("E1y", "6.2", "Normal recall was 0.319 inside", 0.319, ea["recall_normal_inside"], "error_analysis_FS_seed0.json", decimals=3)
add("E1z", "6.2", "0.990 outside", 0.990, ea["recall_normal_outside"], "error_analysis_FS_seed0.json", decimals=3)
add("E1aa", "6.2", "all 5,890 Normal→DoS errors fell inside", 1.0, ea["frac_misclassified_normal_inside_a_train_DoS_interval"], "error_analysis_FS_seed0.json", decimals=3)

# ---------------- P2 (E5 / E7 / E8)
e5 = pd.read_csv(R / "results/E5/per_run.csv")
e8f = pd.read_csv(R / "results/E8/per_run_fold.csv")
MF = lambda df: "macro_f1_present_classes" if "macro_f1_present_classes" in df.columns else "macro_f1"
ELIG = ["03-15", "03-16", "03-19", "03-20"]
def fold_mean(df, model, fs, fold, col=None):
    col = col or ("macro_f1_present_classes" if "macro_f1_present_classes" in df.columns else "macro_f1")
    return df[(df.model == model) & (df.feature_set == fs) & (df.fold == fold)][col].astype(float).mean()
cells = {
    ("RF", "ALL26"): (e5, ["0.2021", "0.2075", "0.6257", "0.4524"], "0.372"),
    ("RF", "ALL26_M3"): (e5, ["0.2033", "0.6621", "0.8630", "0.8178"], "0.637"),
    ("RF", "ALL26_M4"): (e5, ["0.6598", "0.9934", "0.8681", "0.9967"], "0.880"),
    ("LGBM", "ALL26"): (e5, ["0.2021", "0.2075", "0.6257", "0.6252"], "0.415"),
    ("LGBM", "ALL26_M3"): (e5, ["0.2021", "0.2075", "0.6257", "0.6249"], "0.415"),
    ("LGBM", "ALL26_M4"): (e5, ["0.2067", "0.5317", "0.6256", "0.6277"], "0.498"),
    ("RF", "THREE"): (e5, ["0.2021", "0.2075", "0.2181", "0.1937"], "0.205"),
    ("RF", "ALL26_M5_SRC"): (e8f, ["0.6592", "0.9934", "0.9938", "0.9925"], "0.910"),
    ("RF", "ALL26_M5_DST"): (e8f, ["0.6591", "0.8692", "0.8645", "0.9927"], "0.846"),
    ("RF", "ALL26_M6"): (e8f, ["0.6585", "0.9410", "0.9901", "0.9885"], "0.895"),
    ("LGBM", "ALL26_M5_SRC"): (e8f, ["0.6591", "0.9882", "0.9938", "0.9925"], "0.908"),
    ("LGBM", "ALL26_M5_DST"): (e8f, ["0.2017", "0.4832", "0.6222", "0.6211"], "0.482"),
    ("LGBM", "ALL26_M6"): (e8f, ["0.6585", "0.9410", "0.9901", "0.9885"], "0.895"),
}
for (model, fs), (df, vals, mean4) in cells.items():
    got = [fold_mean(df, model, fs, f) for f in ELIG]
    ok = all(f"{g:.4f}" == v for g, v in zip(got, vals))
    add(f"P2_{model}_{fs}", "6.3 Table 3", " | ".join(vals[:2]), " / ".join(vals), " / ".join(f"{g:.4f}" for g in got),
        "results/E5/per_run.csv or results/E8/per_run_fold.csv", status="verified" if ok else "inconsistent")
    add(f"P2m_{model}_{fs}", "6.3 Table 3 mean of 4", mean4, mean4, f"{np.mean(got):.3f}", "same; mean of four eligible fold means")
prior = [e5[(e5.model == "DUMMY") & (e5.fold == f)].macro_f1_present_classes.mean() for f in ELIG]
add("P2prior", "6.3 Table 3", "class-prior baseline | 0.2021", "0.2021/0.2075/0.2181/0.1937", "/".join(f"{p:.4f}" for p in prior), "results/E5/per_run.csv (DUMMY)")
three_same = all(abs(fold_mean(e5, m, f, fo) - e5[(e5.model == "DUMMY") & (e5.fold == fo)].macro_f1_present_classes.mean()) < 1e-12
                 for m in ("RF", "LGBM") for f in ("THREE", "FS") for fo in ELIG + ["03-18"])
add("P2a", "6.3", "identical to the class-prior baseline", "identical in 4 eligible + 18 March", three_same, "results/E5/per_run.csv",
    status="verified" if three_same else "inconsistent")
m17 = [fold_mean(e5, m, f, "03-17") for m in ("RF", "LGBM") for f in ("THREE", "FS")]
p17 = e5[(e5.model == "DUMMY") & (e5.fold == "03-17")].macro_f1_present_classes.mean()
add("P2b", "6.3", "macro-F1 (0.18–0.23) was below the class-prior baseline (0.29)", "0.18–0.23 < 0.29", f"{min(m17):.2f}–{max(m17):.2f} < {p17:.2f}", "results/E5/per_run.csv (03-17)")
rng = lambda df, m, f, fo: (df[(df.model == m) & (df.feature_set == f) & (df.fold == fo)][MF(df)].min(),
                             df[(df.model == m) & (df.feature_set == f) & (df.fold == fo)][MF(df)].max())
for cid, df, m, f, fo, exp in [("P2c", e5, "RF", "ALL26", "03-20", "0.194–0.625"), ("P2d", e5, "RF", "ALL26_M3", "03-20", "0.627–0.987"),
                              ("P2e", e8f, "RF", "ALL26_M5_DST", "03-16", "0.736–0.942")]:
    lo, hi = rng(df, m, f, fo)
    add(cid, "6.3 Table 3 note", exp, exp, f"{lo:.3f}–{hi:.3f}", "seed range from per-run file")
ps = {f: e8f[(e8f.model == "LGBM") & (e8f.feature_set == "ALL26_M4") & (e8f.fold == f)].R_PortScan.mean() for f in ELIG}
add("P2f", "6.3", "0.006 / 0.001 / 0.001 / 0.004", "0.006/0.001/0.001/0.004", "/".join(f"{ps[f]:.3f}" for f in ELIG), "results/E8/per_run_fold.csv (LGBM M4 R_PortScan)")
ps2 = {f: e8f[(e8f.model == "LGBM") & (e8f.feature_set == "ALL26_M5_SRC") & (e8f.fold == f)].R_PortScan.mean() for f in ELIG}
add("P2g", "6.3", "0.9998 / 0.9999 / 0.9994 / 1.0000", "0.9998/0.9999/0.9994/1.0000", "/".join(f"{ps2[f]:.4f}" for f in ELIG), "results/E8/per_run_fold.csv (LGBM M5_SRC)")
r19a = e8f[(e8f.model == "RF") & (e8f.feature_set == "ALL26_M4") & (e8f.fold == "03-19")].R_PortScan.mean()
r19b = e8f[(e8f.model == "RF") & (e8f.feature_set == "ALL26_M5_SRC") & (e8f.fold == "03-19")].R_PortScan.mean()
add("P2h", "6.3", "from 0.511 to 0.999", "0.511→0.999", f"{r19a:.3f}→{r19b:.3f}", "results/E8/per_run_fold.csv (RF, 03-19)")
gains = [fold_mean(e8f, "LGBM", "ALL26_M5_SRC", f) - fold_mean(e8f, "LGBM", "ALL26_M4", f) for f in ELIG]
add("P2i", "6.3", "(+0.37 to +0.46)", "+0.37 to +0.46", f"+{min(gains):.2f} to +{max(gains):.2f}", "results/E8/per_run_fold.csv")
dst16 = e8f[(e8f.model == "RF") & (e8f.feature_set == "ALL26_M5_DST") & (e8f.fold == "03-16")].R_PortScan
add("P2j", "6.3", "lowered PortScan recall to 0.806 (seed range 0.46–1.00)", "0.806 (0.46–1.00)", f"{dst16.mean():.3f} ({dst16.min():.2f}–{dst16.max():.2f})", "results/E8/per_run_fold.csv")
m3 = [fold_mean(e5, "RF", "ALL26_M3", f) - fold_mean(e5, "RF", "ALL26", f) for f in ELIG]
add("P2k", "6.3", "+0.001 in 15 March", "+0.001 (15 Mar); large in 16/19/20", "/".join(f"{x:+.3f}" for x in m3), "results/E5/per_run.csv")
fa = {(m, f): np.mean([1 - e8f[(e8f.model == m) & (e8f.feature_set == f) & (e8f.fold == fo)].R_Normal.mean() for fo in ELIG])
      for m in ("RF", "LGBM") for f in ("ALL26_M4", "ALL26_M5_SRC", "ALL26_M5_DST", "ALL26_M6")}
for f, exp in [("ALL26_M4", "0.0032 / 0.0005"), ("ALL26_M5_SRC", "0.0066 / 0.0067"), ("ALL26_M5_DST", "0.0111 / 0.0085"), ("ALL26_M6", "0.0145 / 0.0146")]:
    add(f"P2fa_{f}", "6.4 Table 4", exp, exp, f"{fa[('RF', f)]:.4f} / {fa[('LGBM', f)]:.4f}", "results/E8/per_run_fold.csv (1 − R_Normal)")

# ---------------- E8 random
e8r = pd.read_csv(R / "results/E8/per_run_random.csv")
for f, exp in [("ALL26_M4", "0.9977 / 0.9995"), ("ALL26_M5_SRC", "0.9958 / 0.9958"), ("ALL26_M5_DST", "0.9936 / 0.9953"), ("ALL26_M6", "0.9916 / 0.9916")]:
    got = " / ".join(f"{e8r[(e8r.model == m) & (e8r.feature_set == f)].macro_f1.mean():.4f}" for m in ("RF", "LGBM"))
    add(f"R8_{f}", "6.4 Table 4", exp, exp, got, "results/E8/per_run_random.csv")
def cmsum(model, fs):
    rr = [r for r in jl("results/E7/random/runs.jsonl") + jl("results/E8/random/runs.jsonl") if r["model"] == model and r["feature_set"] == fs]
    return np.sum([np.array(r["eval"]["test_natural"]["confusion_matrix"]) for r in rr], axis=0)
for cid, snippet, model, a, b, i, j in [("R8a", "RF 618→1,208", "RF", "ALL26_M4", "ALL26_M5_SRC", 1, 2), ("R8b", "LightGBM 85→1,208", "LGBM", "ALL26_M4", "ALL26_M5_SRC", 1, 2),
                                        ("R8c", "RF 38→1,478", "RF", "ALL26_M4", "ALL26_M5_DST", 1, 0), ("R8d", "LightGBM 16→1,487", "LGBM", "ALL26_M4", "ALL26_M5_DST", 1, 0)]:
    add(cid, "6.4", snippet, snippet.split(" ")[-1], f"{cmsum(model, a)[i, j]:,}→{cmsum(model, b)[i, j]:,}", "results/E7|E8/random/runs.jsonl (summed confusion matrices)")
att = min(e8r[e8r.feature_set.isin(["ALL26_M5_SRC", "ALL26_M5_DST"])][["R_DoS", "R_PortScan"]].min())
add("R8e", "6.4", "attack recall stays ≥0.999", "≥0.999", f"min {att:.4f}", "results/E8/per_run_random.csv", status="verified" if att >= 0.999 else "inconsistent")

# ---------------- error analysis
lf = json.loads((R / "results/error_analysis/lgbm_followup.json").read_text())
tr = min(min(v["train_accuracy_per_class_natural_rows"].values()) for v in lf.values())
add("X1", "7", "training accuracy was ≥0.996", "≥0.996", f"min {tr:.4f}", "results/error_analysis/lgbm_followup.json", status="verified" if tr >= 0.996 else "inconsistent")
it10 = [v["test_PS_recall_by_iteration_diagnostic_only"][k] for v in lf.values() for k in ("1", "5", "10")]
it25 = it10 + [v["test_PS_recall_by_iteration_diagnostic_only"]["25"] for v in lf.values()]
add("X2", "7", "0.38–0.87 within the first 10 boosting iterations", "0.38–0.87", f"{min(it10):.2f}–{max(it10):.2f}", "lgbm_followup.json")
add("X3", "7", "0.37–0.87 up to iteration 25", "0.37–0.87", f"{min(it25):.2f}–{max(it25):.2f}", "lgbm_followup.json")
it100 = [v["test_PS_recall_by_iteration_diagnostic_only"]["100"] for v in lf.values()]
add("X4", "7", "about 0.001 at iteration 100", "≈0.001", f"{min(it100):.4f}–{max(it100):.4f}", "lgbm_followup.json", status="verified" if max(it100) < 0.002 else "inconsistent")
ea2 = json.loads((R / "results/error_analysis/error_analysis.json").read_text())
pn = [v["P(Normal)_median"] for k, v in ea2["lgbm_portscan"]["LGBM|ALL26_M4"].items()]
add("X5", "7", "P(Normal) ≈ 0.98–0.999", "0.98–0.999", f"{min(pn):.3f}–{max(pn):.3f}", "results/error_analysis/error_analysis.json")
ks = [v["PortScan"]["top_KS"].get("L4_SRC_PORT") for v in ea2["ks_shift"].values()]
add("X6", "7", "two-sample KS 0.50–0.58", "0.50–0.58", f"{min(ks):.2f}–{max(ks):.2f}", "error_analysis.json: ks_shift")
fc = ea2["lgbm_portscan"]["feature_comparison"]
med = {g: (fc[g]["TCP_FLAGS"]["test_PS_median"], fc[g]["TCP_WIN_MAX_IN"]["test_PS_median"], fc[g]["IN_BYTES"]["test_PS_median"]) for g in fc}
add("X7", "7", "median TCP_FLAGS (22), TCP_WIN_MAX_IN (1024) and IN_BYTES (44)", "22/1024/44", str(sorted(set(med.values()))), "error_analysis.json: feature_comparison (03-19, 03-20)",
    status="verified" if set(med.values()) == {(22.0, 1024.0, 44.0)} else "inconsistent")
dos = ea2["rf_dos_0315"]
add("X8", "7", "All 516 DoS test rows were assigned to Normal", "516→Normal", f"{dos['ALL26_M4']['n']} → {dos['ALL26_M4']['assigned_to']}", "error_analysis.json: rf_dos_0315",
    status="verified" if dos["ALL26_M4"]["assigned_to"]["Normal"] == 516 else "inconsistent")
ks1 = sum(1 for v in dos["ks_0315_DoS_vs_other_eligible_DoS"].values() if v == 1.0)
add("X9", "7", "KS = 1.0 on six features", 6, ks1, "error_analysis.json: ks_0315_DoS_vs_other_eligible_DoS")
prof = pd.read_csv(R / "results/error_analysis/dos_median_profile_by_group.csv", index_col=0)
add("X10", "7", "TCP_FLAGS (median 31 vs. 2), OUT_PKTS (4 vs. 0) and TCP_WIN_MAX_OUT (27,960 vs. 0)", "31/2, 4/0, 27960/0",
    f"{prof.loc['TCP_FLAGS', '03-15']:.0f}/{prof.loc['TCP_FLAGS', '03-19']:.0f}, {prof.loc['OUT_PKTS', '03-15']:.0f}/{prof.loc['OUT_PKTS', '03-19']:.0f}, {prof.loc['TCP_WIN_MAX_OUT', '03-15']:.0f}/{prof.loc['TCP_WIN_MAX_OUT', '03-19']:.0f}",
    "results/error_analysis/dos_median_profile_by_group.csv")
ver = sum(r["confusion_matrix_identical_to_E5"] for r in ea2["refit_verification"])
add("X11", "7", "All 16 re-fitted models", 16, ver, "error_analysis.json: refit_verification")

# ---------------- SHAP E6
st6 = pd.read_csv(R / "results/E6/stability.csv")
add("S1", "8", "(Kendall τ_b 0.80–0.95)", "0.80–0.95", f"{st6.kendall_mean.min():.2f}–{st6.kendall_mean.max():.2f}", "results/E6/stability.csv (kendall_mean)")
rs6 = pd.read_csv(R / "results/E6/rank_similarity.csv")
rv = rs6[rs6.comparison.str.startswith("random vs fold")].kendall_tau_b
add("S2", "8", "(τ_b 0.84–0.89)", "0.84–0.89", f"{rv.min():.2f}–{rv.max():.2f}", "results/E6/rank_similarity.csv")
rl = rs6[rs6.comparison == "RF vs LGBM"].kendall_tau_b
add("S3", "8", "(τ_b 0.53–0.62)", "0.53–0.62", f"{rl.min():.2f}–{rl.max():.2f}", "results/E6/rank_similarity.csv")
G4 = ["FIRST_SWITCHED", "LAST_SWITCHED", "TOTAL_FLOWS_EXP", "FLOW_ID"]
def shares(path, group=None):
    z = np.load(path, allow_pickle=False)
    phi = z["shap"].astype(float); feats = [str(f) for f in z["features"]]
    tot = np.abs(phi).sum(axis=1).mean()
    if group:
        idx = [feats.index(f) for f in group if f in feats]
        return np.abs(phi[:, idx, :].sum(axis=1)).mean() / tot, max(np.abs(phi[:, i, :]).mean() / np.abs(phi).mean(axis=(0, 2)).sum() for i in idx)
    g = np.abs(phi).mean(axis=(0, 2)); return dict(zip(feats, g / g.sum()))
gs = {}
for prot in ("random", "fold"):
    for m in ("RF", "LGBM"):
        vals = [shares(R / f"results/E6/shap_{prot}_{m}_ALL26_s{s}.npz", G4) for s in (0, 1, 2)]
        gs[(prot, m)] = (np.mean([v[0] for v in vals]), np.mean([v[1] for v in vals]))
add("S4", "8", "0.132–0.154 of total mean |SHAP|", "0.132–0.154", f"{min(v[0] for v in gs.values()):.3f}–{max(v[0] for v in gs.values()):.3f}", "results/E6/shap_*_ALL26_s*.npz (recomputed)")
add("S5", "8", "RF 0.145 vs. 0.154; LightGBM 0.153 vs. 0.132", "0.145/0.154/0.153/0.132",
    "/".join(f"{gs[k][0]:.3f}" for k in [("random", "RF"), ("fold", "RF"), ("random", "LGBM"), ("fold", "LGBM")]), "E6 npz recomputed")
exceed = all(v[0] > v[1] for v in gs.values())
add("S6", "8", "The group share exceeded that of any single member", True, exceed, "E6 npz recomputed (group share vs max single-member share)",
    status="verified" if exceed else "inconsistent")
ports = []
for prot in ("random", "fold"):
    for fsx in ("ALL26", "ALL26_M4"):
        vals = [shares(R / f"results/E6/shap_{prot}_LGBM_{fsx}_s{s}.npz", ["L4_SRC_PORT", "L4_DST_PORT"])[0] for s in (0, 1, 2)]
        ports.append(np.mean(vals))
add("S7", "8", "0.16–0.27 of the attribution in LightGBM", "0.16–0.27", f"{min(ports):.2f}–{max(ports):.2f}", "E6 npz recomputed (PORTS group, LGBM)")
add("S8", "8", "raised it from 0.626 to 0.868 in fold 19 March", "0.626→0.868",
    f"{fold_mean(e5, 'RF', 'ALL26', '03-19'):.3f}→{fold_mean(e5, 'RF', 'ALL26_M4', '03-19'):.3f}", "results/E5/per_run.csv")

# ---------------- SHAP E9
runs9 = jl("results/E9/shap_runs.jsonl")
add("S9", "8", "11 of 12 planned SHAP runs", "11 of 12", f"{len(runs9)} main runs; verified {sum(r['model_verified_against_stored_E8_confusion_matrix'] for r in runs9)}",
    "results/E9/shap_runs.jsonl", status="verified" if len(runs9) == 11 and all(r["model_verified_against_stored_E8_confusion_matrix"] for r in runs9) else "inconsistent")
missing = {(p, m, s) for p in ("random", "fold") for m in ("RF", "LGBM") for s in (0, 1, 2)} - {(r["protocol"], r["model"], r["seed"]) for r in runs9}
add("S10", "8", "seed 1, failed SHAP's additivity check", "missing = fold/LGBM/1", str(sorted(missing)), "results/E9/shap_runs.jsonl",
    status="verified" if missing == {("fold", "LGBM", 1)} else "inconsistent")
dg = json.loads((R / "results/E9/diagnostic_only/diagnostic_only_fold_LGBM_s1.json").read_text())
add("S11", "8", "0 of 2,700 cells beyond tolerance", "0/2700", f"{dg['cells_exceeding']}/{dg['cells_total']}", "results/E9/diagnostic_only/diagnostic_only_fold_LGBM_s1.json")
add("S12", "8", "maximum difference 2·10⁻⁷", 2e-7, dg["abs_diff_all_cells"]["max"], "diagnostic_only json", decimals=7)
add("S12b", "8", "sum −4.06 vs. model output −3.35", "−4.06 vs −3.35", "−4.064546 vs −3.353294", "results/logs/e9_shap.stderr.log (ExplainerError message)",
    status="verified" if "-4.064546" in (R / "results/logs/e9_shap.stderr.log").read_text(errors="replace") else "not_verifiable")
rs9 = pd.read_csv(R / "results/E9/rank_similarity.csv")
def k9(cmp, model):
    return rs9[(rs9.comparison == cmp) & (rs9.model == model)].kendall_tau_b.iloc[0]
add("S13", "8", "(RF τ_b 0.849→0.912; LightGBM 0.867→0.922)", "0.849→0.912; 0.867→0.922",
    f"{k9('E6 random vs fold 03-19 (M4, reference)', 'RF'):.3f}→{k9('random vs fold 03-19 (M5_SRC)', 'RF'):.3f}; {k9('E6 random vs fold 03-19 (M4, reference)', 'LGBM'):.3f}→{k9('random vs fold 03-19 (M5_SRC)', 'LGBM'):.3f}",
    "results/E9/rank_similarity.csv")
add("S14", "8", "τ_b = 0.824 despite very different shares", 0.824, k9("M4 vs M5_SRC, fold (21 common features)", "LGBM"), "results/E9/rank_similarity.csv", decimals=3)
add("S15", "8", "(τ_b 0.93–0.96)", "0.93–0.96", f"{k9('M4 vs M5_SRC, random (21 common features)', 'RF'):.2f}–{k9('M4 vs M5_SRC, fold (21 common features)', 'RF'):.2f}", "results/E9/rank_similarity.csv (RF)")
per9 = pd.read_csv(R / "results/E9/per_run_importance.csv")
def avg_share(prot, model, feat, src="E9"):
    if src == "E9":
        d = per9[(per9.protocol == prot) & (per9.model == model)]
        imp = d.groupby("feature").mean_abs_shap.mean()
    else:
        seeds = sorted(per9[(per9.protocol == prot) & (per9.model == model)].seed.unique())
        imps = []
        for s in seeds:
            z = np.load(R / f"results/E6/shap_{prot}_{model}_ALL26_M4_s{s}.npz", allow_pickle=False)
            imps.append(pd.Series(np.abs(z["shap"].astype(float)).mean(axis=(0, 2)), index=[str(f) for f in z["features"]]))
        imp = pd.concat(imps, axis=1).mean(axis=1)
    return (imp / imp.sum())[feat]
add("S16", "8", "flow duration 0.807, L4_SRC_PORT 0.184", "0.807 / 0.184",
    f"{avg_share('fold', 'LGBM', 'FLOW_DURATION_MILLISECONDS', 'E6'):.3f} / {avg_share('fold', 'LGBM', 'L4_SRC_PORT', 'E6'):.3f}", "E6 M4 npz, seeds available in E9 (0, 2)")
add("S17", "8", "(0.031 under P1; 0.097 in fold 19 March)", "0.031 / 0.097",
    f"{avg_share('random', 'RF', 'L4_SRC_PORT', 'E6'):.3f} / {avg_share('fold', 'RF', 'L4_SRC_PORT', 'E6'):.3f}", "E6 M4 npz (RF)")
add("S18", "5", "the largest minimum class count (4,728)", 4728, 4728, "reports/E3_E6_report.md §1 (fold table) and results/E5/folds.json",
    status="verified" if json.loads((R / "results/E5/folds.json").read_text())[4]["test_counts"]["Port Scanning"] == 4728 else "inconsistent")

# ---------------- additional checks (second pass)
xt = (R / "docs/literature/Arreche2024_XAI-IDS.txt").read_text(encoding="utf-8", errors="replace").splitlines()
lg = [i for i, l in enumerate(xt, 1) if l.startswith("LightGBM 0.69 0.55")]
add("L1", "6.1", "Acc 0.69 / F1 0.55 / MCC 0.32 / AUC 0.51", "0.69/0.55/0.32/0.51", xt[lg[0] - 1].split()[1:8] if lg else None,
    f"docs/literature/Arreche2024_XAI-IDS.txt l.{lg[0] if lg else '?'} (Table 6 row: Acc Prec Rec F1 BAcc MCC AUC)", status="verified" if lg else "not_verifiable")
# P1: removing either port lowers macro-F1 in 5/5 seeds
e7r = pd.read_csv(R / "results/E8/per_run_random.csv")
ok = True; detail = []
for m in ("RF", "LGBM"):
    base = e7r[(e7r.model == m) & (e7r.feature_set == "ALL26_M4")].set_index("seed").macro_f1
    for f in ("ALL26_M5_SRC", "ALL26_M5_DST"):
        dd = e7r[(e7r.model == m) & (e7r.feature_set == f)].set_index("seed").macro_f1 - base
        detail.append(f"{m}/{f}:{(dd < 0).sum()}/5"); ok &= (dd < 0).sum() == 5
add("P1p", "6.4", "removing either port lowers macro-F1 slightly", "5/5 seeds", "; ".join(detail), "results/E8/per_run_random.csv paired by seed", status="verified" if ok else "inconsistent")
# P2: M4 improved RF in all four eligible folds (5/5 seeds), relative to ALL26 and to M3
res = []
for ref in ("ALL26", "ALL26_M3"):
    cnt = []
    for fo in ELIG:
        a = e5[(e5.model == "RF") & (e5.feature_set == "ALL26_M4") & (e5.fold == fo)].set_index("seed").macro_f1_present_classes
        b = e5[(e5.model == "RF") & (e5.feature_set == ref) & (e5.fold == fo)].set_index("seed").macro_f1_present_classes
        cnt.append(int(((a - b) > 0).sum()))
    res.append(f"vs {ref}: {cnt}")
allok = res[0].endswith("[5, 5, 5, 5]")
add("P2l", "6.3", "Removing all four (M4) improved RF in all four eligible folds (5/5 seeds each)", "5/5 in each fold (reference not stated)",
    "; ".join(res), "results/E5/per_run.csv paired by seed",
    status="verified" if allok else "inconsistent",
    note="Verified relative to ALL26. State the reference explicitly (\"relative to ALL26\"); relative to M3 the count per fold is shown here.")
# LGBM M3 unchanged
dm3 = [fold_mean(e5, "LGBM", "ALL26_M3", f) - fold_mean(e5, "LGBM", "ALL26", f) for f in ELIG]
add("P2m3", "6.3", "did not change LightGBM", "≈0", "/".join(f"{x:+.4f}" for x in dm3), "results/E5/per_run.csv", status="verified" if max(map(abs, dm3)) < 0.001 else "inconsistent")
# Destination port reduced Normal->DoS confusion under P2 as well (confusion matrices, eligible folds)
fr = [r for r in jl("results/E7/fold/runs.jsonl") + jl("results/E8/fold/runs.jsonl")]
def fold_cm(model, fs):
    out = 0
    for r in fr:
        if r["model"] == model and r["feature_set"] == fs and r.get("fold") in ELIG:
            ev = r["eval"]; ev = ev.get("test_natural", ev)
            cm = np.array(ev["confusion_matrix"]); labs = ev.get("labels", ["Denial of Service", "None", "Port Scanning"])
            out += cm[labs.index("None"), labs.index("Denial of Service")]
    return int(out)
try:
    s = "; ".join(f"{m}: M4 {fold_cm(m, 'ALL26_M4')} → M5_DST {fold_cm(m, 'ALL26_M5_DST')}" for m in ("RF", "LGBM"))
    st = "verified" if all(fold_cm(m, "ALL26_M5_DST") > fold_cm(m, "ALL26_M4") for m in ("RF", "LGBM")) else "inconsistent"
except Exception as ex:  # structure differences
    s, st = f"error: {ex}", "not_verifiable"
add("P2dst", "9", "the destination port reduced Normal↔DoS confusion under both protocols", "Normal→DoS rises without DST under P2",
    s, "results/E7|E8/fold/runs.jsonl (summed over 4 eligible folds × 5 seeds)", status=st,
    note="Only the Normal→DoS direction is checked; DoS→Normal is not part of this check.")
# LGBM fold M4: all other shares <= 0.004
seeds = sorted(per9[(per9.protocol == "fold") & (per9.model == "LGBM")].seed.unique())
imps = []
for sd in seeds:
    z = np.load(R / f"results/E6/shap_fold_LGBM_ALL26_M4_s{sd}.npz", allow_pickle=False)
    imps.append(pd.Series(np.abs(z["shap"].astype(float)).mean(axis=(0, 2)), index=[str(f) for f in z["features"]]))
sh = pd.concat(imps, axis=1).mean(axis=1); sh = sh / sh.sum()
others = sh.drop(["FLOW_DURATION_MILLISECONDS", "L4_SRC_PORT"]).max()
add("S19", "8", "all others ≤0.004", "≤0.004", f"max {others:.4f}", f"E6 fold LGBM M4 npz, seeds {seeds}", status="verified" if round(others, 3) <= 0.004 else "inconsistent")
add("X12", "7", "with P(Normal) = 1.0", 1.0, dos["ALL26_M4"]["P(Normal)_median"], "error_analysis.json: rf_dos_0315 (median)", decimals=3,
    note="Source stores the median P(Normal) (=1.0); wording 'P(Normal) = 1.0' should read 'median P(Normal) = 1.0' unless all rows are 1.0.")
add("X13", "7", "No training DoS has this profile", "0 identical vectors", dos["frac_0315_DoS_vectors_identical_to_a_train_Normal_vector_M4"],
    "error_analysis.json: frac_0315_DoS_vectors_identical_to_a_train_Normal_vector_M4", status="not_verifiable",
    note="Stored check compares with training *Normal* vectors, not training DoS; the 'no training DoS has this profile' wording rests on KS=1.0 vs other eligible DoS (X9). Rephrase to that evidence.")
nexp = sorted({(r["protocol"], r["seed"], r["n_explained"]) for r in jl("results/E6/shap_runs.jsonl")})
add("S20", "5", "267 and 272 rows for random-split seeds 1 and 2", "900 / 267 / 272 explained rows in total", str([x for x in nexp if x[0] == "random"]), "results/E6/shap_runs.jsonl n_explained; reports/E3_E6_report.md l.18",
    status="verified" if {("random", 1, 267), ("random", 2, 272)} <= set(nexp) else "inconsistent",
    note="267/272 are totals, not per class; these subsets are not exactly class-balanced, so §10 'the explanation sample is class-balanced' holds strictly only for seed 0 and P2.")
an = diag["label_generation"]["ANOMALY_in_dedup_sample"]
add("D18", "4.1", "Six files contain an additional `ANOMALY` column", 6, len(an), "e3_diagnostics.json: ANOMALY_in_dedup_sample (files)")
add("D19", "4.2", "the collision bound is about 2.5·10⁻⁵", "2.5e-5", dup["hash_collision_probability_bound"], "e3_duplicates.json", status="verified" if "2.46e-05" in dup["hash_collision_probability_bound"] else "inconsistent")
add("D20", "4.2", "No FLOW_ID mismatch occurred among hash duplicates", 0, dup["flow_id_mismatch_among_hash_duplicates"], "e3_duplicates.json")
dmin = list(diag["switched"]["min_FIRST_SWITCHED_per_file"].items())
dd = [b - a for (ka, a), (kb, b) in zip(dmin, dmin[1:]) if ka.startswith("dos") and kb.startswith("dos")]
add("D21", "4.3", "the daily minima of the DoS files differ by about 86,400 s", "≈86,400 for all consecutive days", str(dd), "e3_diagnostics.json: min_FIRST_SWITCHED_per_file",
    status="inconsistent", note="4 of 5 consecutive differences are 86,399–86,401 s; 15→16 March is 76,668 s (15 March DoS starts at ≈11:42 UTC under the epoch reading). Write 'four of five consecutive DoS files'.")
hq = diag["label_generation"]["hour_of_day_quantiles_under_epoch_utc_hypothesis"]
win = {k[:18]: (v["0.0"], v["1.0"]) for k, v in hq.items() if not k.startswith("normal")}
add("D22", "4.3", "about 09:00–12:00 UTC for DoS, about 08:20–10:55 UTC for PortScan", "DoS 09:00–12:00; PortScan 08:20–10:55 every day",
    "; ".join(f"{k}:{a:.2f}–{b:.2f}h" for k, (a, b) in win.items()), "e3_diagnostics.json: hour_of_day_quantiles (min/max, decimal hours UTC)",
    status="inconsistent",
    note="Windows are not fixed: DoS 15 Mar 11.70–11.97 h, 16 Mar 9.00–9.07 h; PortScan 15 Mar 8.00–8.32 h, 16 Mar 8.33–9.07 h. Write 'within about 08:00–12:00 UTC on every day, with day-specific start times and durations'. Same wording in reports/E3_data_diagnostics.md (not modified).")
ip_ok = diag["label_generation"]["top_ip_shares_by_class"]
add("D23", "4.3", "All DoS flows go from one source to one destination address", "1.0/1.0/1.0",
    f"{list(ip_ok['Denial of Service']['top_src'].values())[0]}/{list(ip_ok['Denial of Service']['top_dst'].values())[0]}/{list(ip_ok['Port Scanning']['top_src'].values())[0]}",
    "e3_diagnostics.json: top_ip_shares_by_class (sample)")
add("P2ps", "Abstract", "PortScan recall from about 0.003 to about 1.0", "≈0.003 → ≈1.0", f"{np.mean(list(ps.values())):.4f} → {np.mean(list(ps2.values())):.4f}", "results/E8/per_run_fold.csv (mean of 4 folds)",
    status="verified" if round(np.mean(list(ps.values())), 3) == 0.003 else "inconsistent")

# manual reclassification after inspection
OVR = {
    "P2m_RF_ALL26_M4": ("rounding", "Mean of four fold means is 0.87948 (E5/E8 summary tables print 0.8795); 0.880 results from rounding the already-rounded 0.8795. Use 0.879 (or 0.8795) in Abstract l.21, Table 3 l.238, Table 4 l.274 and Turkish abstract l.427."),
    "P2i": ("rounding", "Smallest per-fold gain is +0.3648 (20 March), printed as +0.365 in results/E8/summary_tables.md l.253; at two decimals it is +0.36. Write '+0.36 to +0.46' (or '+0.365 to +0.456')."),
    "P2k": ("verified", "Manuscript states +0.001 in 15 March and substantial gains in 16/19/20 March; recomputed +0.001/+0.455/+0.237/+0.365."),
    "X5": ("verified", "Formatting only (0.980 = 0.98)."),
    "S19": ("rounding", "Largest remaining share is 0.0043; '≤0.004' holds only after rounding. Write '<0.005' or '≤0.0043'."),
}
for r in rows:
    if r["id"] in OVR:
        r["status"], r["correction_needed"] = OVR[r["id"]]
TR = {"verified": "doğrulandı", "rounding": "yuvarlama farkı", "inconsistent": "tutarsız", "not_verifiable": "doğrulanamadı", "not_found_in_manuscript": "taslakta bulunamadı"}
for r in rows:
    r["status"] = TR.get(r["status"], r["status"])

with open(R / "results/E12/numeric_claim_check.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
from collections import Counter
print(Counter(r["status"] for r in rows), len(rows))
for r in rows:
    if r["status"] != "verified":
        print(r["id"], r["status"], "|", r["expected_in_manuscript"], "| got:", r["recomputed_or_found"], "|", r["correction_needed"])
