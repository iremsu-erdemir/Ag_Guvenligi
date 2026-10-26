"""Summaries for E9 (SHAP of ALL26_M5_SRC) with E6 ALL26_M4 SHAP as reference.

Same definitions as shap_e3e6_summarize (imported):
  global[f] = mean over rows and classes of |phi|; share[f] = global[f] / sum_f global[f];
  rank similarity: Spearman, Kendall tau-b, top-5 overlap.
E6 reference (ALL26_M4) is read from stored npz files, not recomputed; its explained
rows are checked to be identical to E9's before any M4-vs-M5_SRC comparison.
Outputs: results/E9/{per_run_importance.csv, stability.csv, rank_similarity.csv,
         row_identity_check.json, summary_tables.md}
Supports missing runs: seed-averages, stability and comparisons use the seeds actually
available per (protocol, model); a run-status table lists main / failed / not-run runs.
Usage:  python -m xai_ids_audit.e9_summarize
"""
from __future__ import annotations

import itertools
import json

import numpy as np
import pandas as pd

from xai_ids_audit_e22._e22_safe import guard as _e22_guard, prepare_out_dir as _e22_prepare_out_dir
from xai_ids_audit.paths import RESULTS
from xai_ids_audit.shap_e3e6_summarize import CLS, sim

E6, E9 = RESULTS / "E6", RESULTS / "E9"
SEEDS = (0, 1, 2)


_SAFE = False


def load_phi(path):
    z = np.load(path, allow_pickle=False)
    return z["shap"].astype(np.float64), [str(f) for f in z["features"]], z["rows"].astype(np.int64)


def imp(phi, feats):
    g = pd.Series(np.abs(phi).mean(axis=(0, 2)), index=feats)
    pc = pd.DataFrame(np.abs(phi).mean(axis=0), index=feats, columns=CLS)
    return g, g / g.sum(), pc


def main(argv=None):
    global _SAFE
    import argparse
    _ap = argparse.ArgumentParser(description="E9 summary. Without --out-dir the outputs go to the original location "
                                  "(unchanged behaviour).")
    _ap.add_argument("--out-dir", help="new or empty directory for the outputs; existing files are never overwritten")
    _a = _ap.parse_args(argv)
    _SAFE = _a.out_dir is not None
    OUTD = _e22_prepare_out_dir(_a.out_dir) if _SAFE else E9
    runs = [json.loads(l) for l in (E9 / "shap_runs.jsonl").read_text().splitlines()]
    data, ref, rowchk = {}, {}, {}
    for r in runs:
        k = (r["protocol"], r["model"], r["seed"])
        data[k] = load_phi(E9 / r["shap_file"])
        p6 = E6 / f"shap_{r['protocol']}_{r['model']}_ALL26_M4_s{r['seed']}.npz"
        ref[k] = load_phi(p6)
        rowchk["|".join(map(str, k))] = bool(np.array_equal(np.sort(data[k][2]), np.sort(ref[k][2])))
    _e22_guard(OUTD / "row_identity_check.json", _SAFE).write_text(json.dumps(
        {"explained_rows_identical_to_E6_M4": rowchk, "all": all(rowchk.values())}, indent=1))
    assert all(rowchk.values()), rowchk

    I = {k: imp(*v[:2]) for k, v in data.items()}
    AV = {(p, m): [sd for sd in SEEDS if (p, m, sd) in data] for p in ("random", "fold") for m in ("RF", "LGBM")}
    planned = [(p, m, sd) for p in ("random", "fold") for m in ("RF", "LGBM") for sd in SEEDS]
    diag = sorted(str(x.name) for x in (E9 / "diagnostic_only").glob("*")) if (E9 / "diagnostic_only").exists() else []
    status = []
    for k in planned:
        if k in data:
            st = "main_ok (E6 method, additivity check on, model verified vs E8)"
        elif k == ("fold", "LGBM", 1):
            st = ("failed in main run (shap ExplainerError: additivity check); NOT in main analysis; "
                  "diagnostic_only re-computations in results/E9/diagnostic_only/ (check off: 0/2700 cells over "
                  "tolerance; check on: no error) - excluded by protocol")
        else:
            st = "not run"
        status.append({"protocol": k[0], "model": k[1], "seed": k[2], "status": st})
    pd.DataFrame(status).to_csv(_e22_guard(OUTD / "run_status.csv", _SAFE), index=False)
    R = {k: imp(*v[:2]) for k, v in ref.items()}
    rows = []
    for k, (g, s, pc) in I.items():
        for f in g.index:
            rows.append({"protocol": k[0], "model": k[1], "seed": k[2], "feature": f,
                         "mean_abs_shap": g[f], "share": s[f], "rank": int(g.rank(ascending=False)[f]),
                         **{f"mean_abs_{c}": pc.loc[f, c] for c in CLS}})
    per = pd.DataFrame(rows)
    per.to_csv(_e22_guard(OUTD / "per_run_importance.csv", _SAFE), index=False)

    perf = {}
    for l in (RESULTS / "E8" / "random" / "runs.jsonl").read_text().splitlines():
        r = json.loads(l)
        if r["feature_set"] == "ALL26_M5_SRC":
            ev = r["eval"]["test_natural"]
            perf[("random", r["model"], r["seed"])] = (ev["macro_f1"], ev["per_class"]["Port Scanning"]["recall"],
                                                       1 - ev["per_class"]["None"]["recall"])
    for l in (RESULTS / "E8" / "fold" / "runs.jsonl").read_text().splitlines():
        r = json.loads(l)
        if r["feature_set"] == "ALL26_M5_SRC" and r["fold"] == "03-19":
            ev = r["eval"]
            perf[("fold", r["model"], r["seed"])] = (ev["macro_f1_present_classes"],
                                                     ev["per_class"]["Port Scanning"]["recall"],
                                                     1 - ev["per_class"]["None"]["recall"])
    perf_m4 = {}
    for l in (RESULTS / "E7" / "random" / "runs.jsonl").read_text().splitlines():
        r = json.loads(l)
        if r["feature_set"] == "ALL26_M4":
            ev = r["eval"]["test_natural"]
            perf_m4[("random", r["model"], r["seed"])] = (ev["macro_f1"], ev["per_class"]["Port Scanning"]["recall"],
                                                          1 - ev["per_class"]["None"]["recall"])
    for l in (RESULTS / "E7" / "fold" / "runs.jsonl").read_text().splitlines():
        r = json.loads(l)
        if r["feature_set"] == "ALL26_M4" and r["fold"] == "03-19":
            ev = r["eval"]
            perf_m4[("fold", r["model"], r["seed"])] = (ev["macro_f1_present_classes"],
                                                        ev["per_class"]["Port Scanning"]["recall"],
                                                        1 - ev["per_class"]["None"]["recall"])

    avg = {(p, m): pd.concat([I[(p, m, s)][0] for s in AV[(p, m)]], axis=1).mean(axis=1) for p in ("random", "fold") for m in ("RF", "LGBM")}
    avg4 = {(p, m): pd.concat([R[(p, m, s)][0] for s in AV[(p, m)]], axis=1).mean(axis=1) for p in ("random", "fold") for m in ("RF", "LGBM")}
    stab = []
    for p, m in avg:
        pr = [sim(I[(p, m, a)][0], I[(p, m, b)][0]) for a, b in itertools.combinations(AV[(p, m)], 2)]
        stab.append({"protocol": p, "model": m, "seeds": AV[(p, m)], "n_pairs": len(pr), "kendall_mean": np.mean([x["kendall_tau_b"] for x in pr]),
                     "kendall_min": np.min([x["kendall_tau_b"] for x in pr]),
                     "spearman_mean": np.mean([x["spearman"] for x in pr]),
                     "top5_min": int(np.min([x["top5_overlap"] for x in pr]))})
    comps = []
    for m in ("RF", "LGBM"):
        comps.append({"comparison": "random vs fold 03-19 (M5_SRC)", "model": m, **sim(avg[("random", m)], avg[("fold", m)])})
        comps.append({"comparison": "E6 random vs fold 03-19 (M4, reference)", "model": m, **sim(avg4[("random", m)], avg4[("fold", m)])})
        for p in ("random", "fold"):
            comps.append({"comparison": f"M4 vs M5_SRC, {p} (21 common features)", "model": m, **sim(avg4[(p, m)], avg[(p, m)])})
    for p in ("random", "fold"):
        comps.append({"comparison": f"RF vs LGBM, {p} (M5_SRC)", "model": "-", **sim(avg[(p, "RF")], avg[(p, "LGBM")])})
    pd.DataFrame(stab).to_csv(_e22_guard(OUTD / "stability.csv", _SAFE), index=False)
    pd.DataFrame(comps).to_csv(_e22_guard(OUTD / "rank_similarity.csv", _SAFE), index=False)

    md = ["# E9 SHAP (ALL26_M5_SRC) — summary tables (auto-generated by xai_ids_audit.e9_summarize)\n",
          f"Runs: {len(runs)}; all models reproduce stored E8 confusion matrices: "
          f"{all(r['model_verified_against_stored_E8_confusion_matrix'] for r in runs)}; explained rows identical "
          f"to E6 ALL26_M4 runs: {all(rowchk.values())}. Explained rows per run: {sorted({r['n_explained'] for r in runs})}; "
          f"background {runs[0]['n_background']}. RF = probability units, LGBM = log-odds units (magnitudes not comparable across models).\n",
          f"Features ({len(runs[0]['features'])}): {', '.join(runs[0]['features'])}. Removed vs ALL26: FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID, L4_SRC_PORT.\n"]
    md.append("\n## 0. Run status (12 planned)\n")
    md.append("| Protocol | Model | Seed | Status |")
    md.append("|---|---|---|---|")
    for st in status:
        md.append(f"| {st['protocol']} | {st['model']} | {st['seed']} | {st['status']} |")
    md.append(f"\nDiagnostic-only files (not used in any table below): {', '.join(diag) if diag else 'none'}\n")
    md.append("\n## 1. Top-10 features by share of total mean |SHAP| (mean over the available seeds listed per block) — M5_SRC, with M4 (E6) share for the same feature and seeds\n")
    for p in ("random", "fold"):
        for m in ("RF", "LGBM"):
            sh = avg[(p, m)] / avg[(p, m)].sum()
            sh4 = avg4[(p, m)] / avg4[(p, m)].sum()
            seeds_sh = [I[(p, m, s)][1] for s in AV[(p, m)]]
            pf = [perf[(p, m, s)] for s in AV[(p, m)]]
            pf4 = [perf_m4[(p, m, s)] for s in AV[(p, m)]]
            md.append(f"\n**{p}{' 03-19' if p == 'fold' else ''} / {m}** — E8 M5_SRC macro-F1 (s0–2): "
                      f"{', '.join(f'{x[0]:.4f}' for x in pf)}; PortScan recall {', '.join(f'{x[1]:.4f}' for x in pf)}; "
                      f"Normal false-alarm {', '.join(f'{x[2]:.4f}' for x in pf)} | M4 (E7) macro-F1 "
                      f"{', '.join(f'{x[0]:.4f}' for x in pf4)}; PortScan recall {', '.join(f'{x[1]:.4f}' for x in pf4)}\n")
            md.append(f"| Rank | Feature | Share M5_SRC (seeds {'/'.join(map(str, AV[(p, m)]))}) | Share M4 (E6, same seeds) |")
            md.append("|---|---|---|---|")
            for i, (f, v) in enumerate(sh.sort_values(ascending=False).head(10).items(), 1):
                md.append(f"| {i} | {f} | {v:.3f} ({' / '.join(f'{x[f]:.3f}' for x in seeds_sh)}) | {sh4.get(f, np.nan):.3f} |")
            md.append(f"| — | L4_SRC_PORT (removed) | — | {sh4['L4_SRC_PORT']:.3f} |")
    md.append("\n## 2. Class-specific top-5 (mean |SHAP| on that class's output, mean over seeds)\n")
    md.append("| Protocol | Model | DoS output | Normal output | PortScan output |")
    md.append("|---|---|---|---|---|")
    for p in ("random", "fold"):
        for m in ("RF", "LGBM"):
            pc = sum(I[(p, m, s)][2] for s in AV[(p, m)]) / len(AV[(p, m)])
            md.append(f"| {p} | {m} | " + " | ".join(", ".join(pc[c].nlargest(5).index) for c in CLS) + " |")
    md.append("\n## 3. Stability across seeds (pairwise; M5_SRC)\n")
    md.append("| Protocol | Model | seeds (pairs) | Kendall τ_b mean (min) | Spearman mean | min top-5 overlap |")
    md.append("|---|---|---|---|---|---|")
    for s in stab:
        md.append(f"| {s['protocol']} | {s['model']} | {s['seeds']} ({s['n_pairs']}) | {s['kendall_mean']:.3f} ({s['kendall_min']:.3f}) | {s['spearman_mean']:.3f} | {s['top5_min']}/5 |")
    md.append("\n## 4. Rank similarity (seed-averaged importances)\n")
    md.append("| Comparison | Model | n features | Spearman | Kendall τ_b | top-5 overlap |")
    md.append("|---|---|---|---|---|---|")
    for c in comps:
        md.append(f"| {c['comparison']} | {c['model']} | {c['n_features']} | {c['spearman']:.3f} | {c['kendall_tau_b']:.3f} | {c['top5_overlap']}/5 |")
    _e22_guard(OUTD / "summary_tables.md", _SAFE).write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
