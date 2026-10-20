"""Summarise E7 (port-field ablation) and verify that the re-run ALL26 / ALL26_M4
conditions reproduce the stored E1 / E5 results exactly.

Inputs : results/E7/random/runs.jsonl (E1 code path), results/E7/fold/runs.jsonl
         + folds.json (E5 code path); stored results/E1/runs.jsonl, results/E5/runs.jsonl
Outputs: results/E7/{reproduction_check.json, random_per_seed.csv, fold_per_run.csv,
         paired_diffs.csv, summary_tables.md}
NA values (class absent from a test fold / never predicted) are kept as NA.
Usage:  python -m xai_ids_audit.e7_summarize
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from xai_ids_audit_e22._e22_safe import guard as _e22_guard, prepare_out_dir as _e22_prepare_out_dir
from xai_ids_audit.paths import RESULTS

E7 = RESULTS / "E7"
CLS = ["Denial of Service", "None", "Port Scanning"]
SH = {"Denial of Service": "DoS", "None": "Normal", "Port Scanning": "PortScan"}
CONDS = ["ALL26", "ALL26_M4", "ALL26_M6"]


_SAFE = False


def jl(p):
    return [json.loads(l) for l in p.read_text().splitlines()]


def f(x, d=4):
    return "NA" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.{d}f}"


def rows_from(runs, protocol):
    out = []
    for r in runs:
        ev = r["eval"]["test_natural"] if protocol == "random" else r["eval"]
        row = {"protocol": protocol, "fold": r.get("fold", "random"), "model": r["model"],
               "feature_set": r["feature_set"], "seed": r["seed"],
               "macro_f1": ev.get("macro_f1", ev.get("macro_f1_present_classes")),
               "mcc": ev["mcc"],
               "bacc": ev.get("balanced_accuracy", ev.get("balanced_accuracy_present_classes")),
               "k": ev.get("n_classes_in_test", 3), "cm": ev["confusion_matrix"],
               "time_s": r.get("time_fit_s", r.get("time_s"))}
        for c in CLS:
            pc = ev["per_class"][c]
            for m in ("precision", "recall", "f1"):
                row[f"{ {'precision': 'P', 'recall': 'R', 'f1': 'F1'}[m]}_{SH[c]}"] = pc[m]
            row[f"n_{SH[c]}"] = pc["support"]
        out.append(row)
    return pd.DataFrame(out)


def main(argv=None):
    global _SAFE
    import argparse
    _ap = argparse.ArgumentParser(description="E7 summary. Without --out-dir the outputs go to the original location "
                                  "(unchanged behaviour).")
    _ap.add_argument("--out-dir", help="new or empty directory for the outputs; existing files are never overwritten")
    _a = _ap.parse_args(argv)
    _SAFE = _a.out_dir is not None
    OUTD = _e22_prepare_out_dir(_a.out_dir) if _SAFE else E7
    rnd = rows_from(jl(E7 / "random" / "runs.jsonl"), "random")
    fld = rows_from(jl(E7 / "fold" / "runs.jsonl"), "fold")
    folds = {x["fold"]: x for x in json.loads((E7 / "fold" / "folds.json").read_text())}
    elig = [k for k in sorted(folds) if folds[k]["eligible_for_main_summary"]]

    # ---- reproduction check against stored E1/E5
    e1 = {(r["model"], r["feature_set"], r["seed"]): r["eval"]["test_natural"]["confusion_matrix"]
          for r in jl(RESULTS / "E1" / "runs.jsonl")}
    e5 = {(r["fold"], r["model"], r["feature_set"], r["seed"]): r["eval"]["confusion_matrix"]
          for r in jl(RESULTS / "E5" / "runs.jsonl")}
    e5_folds = {x["fold"]: x for x in json.loads((RESULTS / "E5" / "folds.json").read_text())}
    rep = {"random": {}, "fold": {}, "folds_identical_to_E5": all(
        folds[k]["test_rows_sha"] == e5_folds[k]["test_rows_sha"] and
        folds[k]["eligible_for_main_summary"] == e5_folds[k]["eligible_for_main_summary"] for k in folds)}
    for _, r in rnd[rnd.feature_set != "ALL26_M6"].iterrows():
        rep["random"][f"{r.model}|{r.feature_set}|{r.seed}"] = r.cm == e1[(r.model, r.feature_set, r.seed)]
    for _, r in fld[fld.feature_set != "ALL26_M6"].iterrows():
        rep["fold"][f"{r.fold}|{r.model}|{r.feature_set}|{r.seed}"] = r.cm == e5[(r.fold, r.model, r.feature_set, r.seed)]
    rep["summary"] = {"random_identical": f"{sum(rep['random'].values())}/{len(rep['random'])}",
                      "fold_identical": f"{sum(rep['fold'].values())}/{len(rep['fold'])}"}
    _e22_guard(OUTD / "reproduction_check.json", _SAFE).write_text(json.dumps(rep, indent=1))
    rnd.drop(columns="cm").to_csv(_e22_guard(OUTD / "random_per_seed.csv", _SAFE), index=False)
    fld.drop(columns="cm").to_csv(_e22_guard(OUTD / "fold_per_run.csv", _SAFE), index=False)

    # ---- paired differences
    pairs = [("ALL26_M6", "ALL26_M4"), ("ALL26_M6", "ALL26"), ("ALL26_M4", "ALL26")]
    metrics = ["macro_f1", "mcc", "R_PortScan", "R_DoS", "R_Normal"]
    prow = []
    for df, prot in ((rnd, "random"), (fld, "fold")):
        for (fold, model), g in df.groupby(["fold", "model"]):
            for a, b in pairs:
                A = g[g.feature_set == a].set_index("seed")
                B = g[g.feature_set == b].set_index("seed")
                for m in metrics:
                    d = (A[m].astype(float) - B[m].astype(float))
                    prow.append({"protocol": prot, "fold": fold, "model": model, "A": a, "B": b,
                                 "metric": m, "eligible": prot == "random" or fold in elig,
                                 "per_seed": [None if np.isnan(v) else round(v, 5) for v in d],
                                 "mean": d.mean(), "min": d.min(), "max": d.max(),
                                 "n_pos": int((d > 0).sum()), "n_neg": int((d < 0).sum())})
    pdf = pd.DataFrame(prow)
    pdf.to_csv(_e22_guard(OUTD / "paired_diffs.csv", _SAFE), index=False)

    md = ["# E7 port-field ablation — summary tables (auto-generated by xai_ids_audit.e7_summarize)\n",
          f"Reproduction of stored results by the re-run ALL26 / ALL26_M4 conditions (confusion matrices "
          f"identical): random {rep['summary']['random_identical']}, fold {rep['summary']['fold_identical']}; "
          f"fold definitions identical to E5: {rep['folds_identical_to_E5']}.\n"]

    def agg(sub, col):
        v = sub[col].astype(float)
        return f"{f(v.mean())} [{f(v.min(), 3)}–{f(v.max(), 3)}]" if v.notna().any() else "NA"

    md.append("\n## R1. Random 70/30 split (E1 protocol): mean [min–max] over 5 seeds\n")
    md.append("| Model | Condition | Macro-F1 | MCC | R DoS | R Normal | R PortScan | P PortScan | F1 PortScan | F1 DoS |")
    md.append("|---|---|---|---|---|---|---|---|---|---|")
    for model in ("RF", "LGBM"):
        for c in CONDS:
            s = rnd[(rnd.model == model) & (rnd.feature_set == c)]
            md.append(f"| {model} | {c} | {agg(s, 'macro_f1')} | {agg(s, 'mcc')} | {agg(s, 'R_DoS')} | "
                      f"{agg(s, 'R_Normal')} | {agg(s, 'R_PortScan')} | {agg(s, 'P_PortScan')} | "
                      f"{agg(s, 'F1_PortScan')} | {agg(s, 'F1_DoS')} |")
    md.append("\n### R1b. Per-seed macro-F1 (random)\n")
    md.append("| Model | Condition | seed 0 | 1 | 2 | 3 | 4 |")
    md.append("|---|---|---|---|---|---|---|")
    for model in ("RF", "LGBM"):
        for c in CONDS:
            s = rnd[(rnd.model == model) & (rnd.feature_set == c)].sort_values("seed")
            md.append(f"| {model} | {c} | " + " | ".join(f(v) for v in s.macro_f1) + " |")

    md.append(f"\n## F1. File/period-out (E5 protocol): eligible folds {', '.join(elig)} — mean [min–max over 5 seeds]\n")
    for metric, label in (("macro_f1", "Macro-F1*"), ("R_PortScan", "PortScan recall"), ("R_DoS", "DoS recall")):
        md.append(f"\n### {label}\n")
        md.append("| Model | Condition | " + " | ".join(elig) + " | mean of 4 folds |")
        md.append("|---|---|" + "---|" * len(elig) + "---|")
        for model in ("RF", "LGBM"):
            for c in CONDS:
                s = fld[(fld.model == model) & (fld.feature_set == c)]
                cells = [agg(s[s.fold == k], metric) for k in elig]
                m4 = s[s.fold.isin(elig)].groupby("fold")[metric].mean().mean()
                md.append(f"| {model} | {c} | " + " | ".join(cells) + f" | {f(m4)} |")

    md.append("\n## F2. All six folds (mean over seeds); † = not eligible; NA = class absent / never predicted\n")
    md.append("| Model | Condition | Fold | k | Macro-F1* | MCC | R DoS | R Normal | R PortScan | P DoS | P Normal | P PortScan | F1 PortScan |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for model in ("RF", "LGBM"):
        for c in CONDS:
            for k in sorted(folds):
                s = fld[(fld.model == model) & (fld.feature_set == c) & (fld.fold == k)]
                mean = lambda col: s[col].astype(float).mean() if s[col].notna().any() else None
                md.append(f"| {model} | {c} | {k}{'' if k in elig else ' †'} | {int(s.k.iloc[0])} | "
                          f"{f(mean('macro_f1'))} | {f(mean('mcc'))} | {f(mean('R_DoS'))} | {f(mean('R_Normal'))} | "
                          f"{f(mean('R_PortScan'))} | {f(mean('P_DoS'))} | {f(mean('P_Normal'))} | "
                          f"{f(mean('P_PortScan'))} | {f(mean('F1_PortScan'))} |")

    md.append("\n## C. Confusion matrices (sum over 5 seeds; rows = true DoS/Normal/PortScan; cols = predicted)\n")
    for df, prot in ((rnd, "random"), (fld, "fold")):
        for (fold, model, c), g in df.groupby(["fold", "model", "feature_set"]):
            tot = np.sum([np.array(x) for x in g.cm], axis=0)
            md.append(f"- {prot} {fold} {model} {c}: " + str(tot.tolist()))

    md.append("\n## P. Paired differences (same rows, same seed): mean [min–max] and sign counts (+/−)\n")
    md.append("| Protocol | Fold | Model | A − B | Δ macro-F1 | Δ R PortScan | Δ R DoS |")
    md.append("|---|---|---|---|---|---|---|")
    for (prot, fold, model, a, b), g in pdf.groupby(["protocol", "fold", "model", "A", "B"], sort=False):
        cell = lambda m: (lambda r: "NA" if pd.isna(r["mean"]) else
                          f"{r['mean']:+.4f} [{r['min']:+.3f}, {r['max']:+.3f}] ({r['n_pos']}+/{r['n_neg']}−)")(
            g[g.metric == m].iloc[0])
        tag = "" if prot == "random" or fold in elig else " †"
        md.append(f"| {prot} | {fold}{tag} | {model} | {a} − {b} | {cell('macro_f1')} | "
                  f"{cell('R_PortScan')} | {cell('R_DoS')} |")

    md.append("\n## X. Effect of removing the ports (M6 − M4): random split vs. eligible file/period-out folds\n")
    md.append("| Model | Metric | Random: mean [min–max over seeds] | Fold: mean over 4 folds | Fold: per-fold means |")
    md.append("|---|---|---|---|---|")
    for model in ("RF", "LGBM"):
        for m in ("macro_f1", "R_PortScan", "R_DoS"):
            r = pdf[(pdf.protocol == "random") & (pdf.model == model) & (pdf.A == "ALL26_M6") &
                    (pdf.B == "ALL26_M4") & (pdf.metric == m)].iloc[0]
            fl = pdf[(pdf.protocol == "fold") & (pdf.model == model) & (pdf.A == "ALL26_M6") &
                     (pdf.B == "ALL26_M4") & (pdf.metric == m) & pdf.fold.isin(elig)].set_index("fold")
            md.append(f"| {model} | {m} | {r['mean']:+.4f} [{r['min']:+.4f}, {r['max']:+.4f}] | "
                      f"{fl['mean'].mean():+.4f} | " + ", ".join(f"{k}: {fl.loc[k, 'mean']:+.3f}" for k in elig) + " |")

    md.append("\n## T. Runtime (sum of per-run fit/predict seconds)\n")
    for df, prot in ((rnd, "random"), (fld, "fold")):
        md.append(f"- {prot}: {len(df)} runs, {df.time_s.sum():.0f} s total; per condition: " +
                  ", ".join(f"{c} {df[df.feature_set == c].time_s.sum():.0f} s" for c in CONDS))
    _e22_guard(OUTD / "summary_tables.md", _SAFE).write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
