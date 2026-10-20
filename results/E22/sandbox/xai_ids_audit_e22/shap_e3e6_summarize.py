"""Summaries for E3-SHAP / E6 from results/E6/shap_runs.jsonl + npz files.

Importance definitions (all computed from stored SHAP arrays, shape n x f x k):
  global[f]      = mean over rows and classes of |phi[i, f, c]|
  per_class[c,f] = mean over rows of |phi[i, f, c]|
  group G        = mean over rows and classes of |sum_{f in G} phi[i, f, c]|
  group share    = group / mean over rows and classes of sum_f |phi[i, f, c]|
Rank similarity: Spearman rho and Kendall tau-b between importance vectors on the
common feature set; top-5 overlap = |top5(A) & top5(B)|.
Magnitudes are only compared within a model (RF: probability units, LGBM: log-odds).
Usage:  python -m xai_ids_audit.shap_e3e6_summarize
"""
from __future__ import annotations

import itertools
import json

import numpy as np
import pandas as pd
from scipy.stats import kendalltau, spearmanr

from xai_ids_audit_e22._e22_safe import guard as _e22_guard, prepare_out_dir as _e22_prepare_out_dir
from xai_ids_audit.paths import RESULTS
from xai_ids_audit.shap_e3e6 import G4, OUT, PORTS

CLS = ["DoS", "Normal", "PortScan"]


_SAFE = False


def load():
    runs = [json.loads(l) for l in (OUT / "shap_runs.jsonl").read_text().splitlines()]
    data = {}
    for r in runs:
        z = np.load(OUT / r["shap_file"], allow_pickle=False)
        data[(r["protocol"], r["model"], r["feature_set"], r["seed"])] = {
            "phi": z["shap"].astype(np.float64), "features": [str(f) for f in z["features"]],
            "run": r}
    return runs, data


def importances(d):
    phi, feats = d["phi"], d["features"]
    glob = pd.Series(np.abs(phi).mean(axis=(0, 2)), index=feats)
    per_class = pd.DataFrame(np.abs(phi).mean(axis=0), index=feats, columns=CLS)
    total = np.abs(phi).sum(axis=1).mean()
    groups = {}
    for name, G in (("G4", G4), ("PORTS", PORTS)):
        idx = [feats.index(f) for f in G if f in feats]
        if idx:
            s = np.abs(phi[:, idx, :].sum(axis=1))
            groups[name] = {"importance": float(s.mean()), "share": float(s.mean() / total),
                            "per_class": {CLS[c]: float(s[:, c].mean()) for c in range(3)}}
    return glob, per_class, groups


def sim(a: pd.Series, b: pd.Series):
    common = [f for f in a.index if f in b.index]
    a, b = a[common], b[common]
    return {"n_features": len(common), "spearman": float(spearmanr(a, b).statistic),
            "kendall_tau_b": float(kendalltau(a, b).statistic),
            "top5_overlap": len(set(a.nlargest(5).index) & set(b.nlargest(5).index))}


def perf_lookup():
    e1 = pd.read_csv(RESULTS / "E1" / "per_seed.csv")
    e5 = pd.read_csv(RESULTS / "E5" / "per_run.csv")
    p = {}
    for _, r in e1.iterrows():
        p[("random", r.model, r.feature_set, r.seed)] = (r.macro_f1, r.mcc)
    for _, r in e5[e5.fold == "03-19"].iterrows():
        p[("fold", r.model, r.feature_set, r.seed)] = (r.macro_f1_present_classes, r.mcc)
    return p


def main(argv=None):
    global _SAFE
    import argparse
    _ap = argparse.ArgumentParser(description="E3/E6 SHAP summary. Without --out-dir the outputs go to the original location "
                                  "(unchanged behaviour).")
    _ap.add_argument("--out-dir", help="new or empty directory for the outputs; existing files are never overwritten")
    _a = _ap.parse_args(argv)
    _SAFE = _a.out_dir is not None
    OUTD = _e22_prepare_out_dir(_a.out_dir) if _SAFE else OUT
    runs, data = load()
    perf = perf_lookup()
    imp = {k: importances(v) for k, v in data.items()}
    out = {"verification": {f"{k}": v["run"]["model_verified_against_stored_confusion_matrix"]
                            for k, v in data.items()}}
    configs = sorted({k[:3] for k in data})
    seeds = sorted({k[3] for k in data})
    # seed-averaged importances
    avg = {}
    for c in configs:
        gl = [imp[c + (s,)][0] for s in seeds if c + (s,) in imp]
        avg[c] = pd.concat(gl, axis=1).mean(axis=1)
    # stability across seeds
    stab = []
    for c in configs:
        pairs = [sim(imp[c + (a,)][0], imp[c + (b,)][0]) for a, b in itertools.combinations(seeds, 2)
                 if c + (a,) in imp and c + (b,) in imp]
        stab.append({"protocol": c[0], "model": c[1], "feature_set": c[2],
                     "kendall_mean": np.mean([p["kendall_tau_b"] for p in pairs]),
                     "kendall_min": np.min([p["kendall_tau_b"] for p in pairs]),
                     "spearman_mean": np.mean([p["spearman"] for p in pairs]),
                     "top5_overlap_min": int(np.min([p["top5_overlap"] for p in pairs]))})
    comps = []
    for (p, m) in itertools.product(["random", "fold"], ["RF", "LGBM"]):
        comps.append({"comparison": "ALL26 vs ALL26_M4 (22 common features)", "protocol": p, "model": m,
                      **sim(avg[(p, m, "ALL26")], avg[(p, m, "ALL26_M4")])})
    for (m, fs) in itertools.product(["RF", "LGBM"], ["ALL26", "ALL26_M4"]):
        comps.append({"comparison": "random vs fold 03-19", "protocol": "-", "model": m, "feature_set": fs,
                      **sim(avg[("random", m, fs)], avg[("fold", m, fs)])})
    for (p, fs) in itertools.product(["random", "fold"], ["ALL26", "ALL26_M4"]):
        comps.append({"comparison": "RF vs LGBM", "protocol": p, "feature_set": fs,
                      **sim(avg[(p, "RF", fs)], avg[(p, "LGBM", fs)])})
    pd.DataFrame(stab).to_csv(_e22_guard(OUTD / "stability.csv", _SAFE), index=False)
    pd.DataFrame(comps).to_csv(_e22_guard(OUTD / "rank_similarity.csv", _SAFE), index=False)

    md = ["# E3-SHAP / E6 summary (auto-generated by xai_ids_audit.shap_e3e6_summarize)\n",
          f"Runs: {len(runs)}; all models verified against stored E1/E5 confusion matrices: "
          f"{all(out['verification'].values())}. Explained rows per run: "
          f"{sorted({r['n_explained'] for r in runs})}; background {runs[0]['n_background']} rows; "
          "TreeExplainer (interventional). RF = probability units, LGBM = log-odds units.\n"]
    md.append("\n## 1. Top-10 features (global mean |SHAP|, averaged over seeds) and group importance\n")
    for c in configs:
        g = avg[c].sort_values(ascending=False)
        grp = [imp[c + (s,)][2] for s in seeds if c + (s,) in imp]
        gtxt = "; ".join(f"{n}: share {np.mean([x[n]['share'] for x in grp]):.3f} "
                         f"(seeds {', '.join(f'{x[n]['share']:.3f}' for x in grp)})"
                         for n in ("G4", "PORTS") if n in grp[0])
        pf = [perf.get(c + (s,)) for s in seeds]
        ptxt = ", ".join(f"{v[0]:.4f}" for v in pf if v is not None)
        md.append(f"**{c[0]} / {c[1]} / {c[2]}** — macro-F1 of these models (seeds {seeds}): {ptxt}  \n"
                  f"Groups: {gtxt}  \n"
                  "Top-10: " + ", ".join(f"{f} ({v:.4g})" for f, v in g.head(10).items()) + "\n")
    md.append("\n## 2. Class-specific top-5 (mean |SHAP| on that class's output, seed 0)\n")
    md.append("| Protocol | Model | Features | DoS output | Normal output | PortScan output |")
    md.append("|---|---|---|---|---|---|")
    for c in configs:
        if c + (0,) not in imp:
            continue
        pc = imp[c + (0,)][1]
        cells = [", ".join(pc[k].nlargest(5).index) for k in CLS]
        md.append(f"| {c[0]} | {c[1]} | {c[2]} | " + " | ".join(cells) + " |")
    md.append("\n## 3. Group importance per class output (G4 and PORTS, seed 0, mean |group sum|)\n")
    md.append("| Protocol | Model | Features | G4 DoS / Normal / PortScan | PORTS DoS / Normal / PortScan |")
    md.append("|---|---|---|---|---|")
    for c in configs:
        if c + (0,) not in imp:
            continue
        g = imp[c + (0,)][2]
        f = lambda n: " / ".join(f"{g[n]['per_class'][k]:.4g}" for k in CLS) if n in g else "—"
        md.append(f"| {c[0]} | {c[1]} | {c[2]} | {f('G4')} | {f('PORTS')} |")
    md.append("\n## 4. Stability across seeds (pairwise over seeds; global importance vectors)\n")
    md.append("| Protocol | Model | Features | Kendall τ_b mean (min) | Spearman mean | min top-5 overlap |")
    md.append("|---|---|---|---|---|---|")
    for s in stab:
        md.append(f"| {s['protocol']} | {s['model']} | {s['feature_set']} | {s['kendall_mean']:.3f} "
                  f"({s['kendall_min']:.3f}) | {s['spearman_mean']:.3f} | {s['top5_overlap_min']}/5 |")
    md.append("\n## 5. Rank similarity between conditions (seed-averaged importances)\n")
    md.append("| Comparison | Protocol | Model | Features | n feat | Spearman | Kendall τ_b | top-5 overlap |")
    md.append("|---|---|---|---|---|---|---|---|")
    for c in comps:
        md.append(f"| {c['comparison']} | {c.get('protocol', '-')} | {c.get('model', '-')} | "
                  f"{c.get('feature_set', '-')} | {c['n_features']} | {c['spearman']:.3f} | "
                  f"{c['kendall_tau_b']:.3f} | {c['top5_overlap']}/5 |")
    _e22_guard(OUTD / "summary_tables.md", _SAFE).write_text("\n".join(md), encoding="utf-8")
    _e22_guard(OUTD / "verification.json", _SAFE).write_text(json.dumps(out, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()
