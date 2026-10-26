from pathlib import Path
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "manuscript_figures_corrected"
OUT.mkdir(parents=True, exist_ok=True)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / f"{name}.png", dpi=320, bbox_inches="tight")
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight")
    plt.close(fig)


def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def fig1():
    conditions = ["ALL26", "M3", "M4", "M5_SRC", "M5_DST", "M6"]
    rf_random = [0.9991, 0.9978, 0.9977, 0.9958, 0.9936, 0.9916]
    lgbm_random = [0.9997, 0.9997, 0.9995, 0.9958, 0.9953, 0.9916]
    rf_holdout = [0.372, 0.637, 0.879, 0.910, 0.846, 0.895]
    lgbm_holdout = [0.415, 0.415, 0.498, 0.908, 0.482, 0.895]
    x = np.arange(len(conditions))
    width = 0.19
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    ax.bar(x - 1.5 * width, rf_random, width, label="RF, random split", color="#4472C4")
    ax.bar(x - 0.5 * width, lgbm_random, width, label="LightGBM, random split", color="#70AD47")
    ax.bar(x + 0.5 * width, rf_holdout, width, label="RF, file/period hold-out", color="#ED7D31")
    ax.bar(x + 1.5 * width, lgbm_holdout, width, label="LightGBM, file/period hold-out", color="#A5A5A5")
    ax.set_xticks(x, conditions)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Macro-F1")
    ax.set_xlabel("Feature condition")
    ax.set_title("Performance depends on the evaluation protocol")
    ax.legend(ncol=2, frameon=False)
    ax.grid(axis="y", alpha=0.25)
    save(fig, "Figure_1_protocol_feature_comparison")


def fig2():
    folds = ["15 Mar", "16 Mar", "19 Mar", "20 Mar"]
    rf_all = [0.2021, 0.2075, 0.6257, 0.4524]
    rf_m4 = [0.6598, 0.9934, 0.8681, 0.9967]
    lgbm_m4 = [0.2067, 0.5317, 0.6256, 0.6277]
    lgbm_src = [0.6591, 0.9882, 0.9938, 0.9925]
    x = np.arange(len(folds))
    width = 0.19
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    ax.bar(x - 1.5 * width, rf_all, width, label="RF ALL26", color="#9DC3E6")
    ax.bar(x - 0.5 * width, rf_m4, width, label="RF M4", color="#4472C4")
    ax.bar(x + 0.5 * width, lgbm_m4, width, label="LightGBM M4", color="#F4B183")
    ax.bar(x + 1.5 * width, lgbm_src, width, label="LightGBM M5_SRC", color="#ED7D31")
    ax.set_xticks(x, folds)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Macro-F1")
    ax.set_xlabel("Held-out export-file/period")
    ax.set_title("Fold-level hold-out performance for identifier and source-port ablations")
    ax.legend(ncol=2, frameon=False)
    ax.grid(axis="y", alpha=0.25)
    save(fig, "Figure_2_holdout_fold_ablation")


def fig3():
    folds = ["15 Mar", "16 Mar", "19 Mar", "20 Mar"]
    # Means over the five seeds for each eligible fold (E7/E8).
    rf_m4 = [0.9999, 0.9984, 0.5111, 1.0000]
    lgbm_m4 = [0.0064, 0.0006, 0.0008, 0.0039]
    rf_src = [0.9999, 0.9999, 0.9991, 1.0000]
    lgbm_src = [0.9998, 0.9999, 0.9994, 1.0000]
    x = np.arange(len(folds))
    width = 0.19
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    ax.bar(x - 1.5 * width, rf_m4, width, label="RF M4", color="#4472C4")
    ax.bar(x - 0.5 * width, rf_src, width, label="RF M5_SRC", color="#70AD47")
    ax.bar(x + 0.5 * width, lgbm_m4, width, label="LightGBM M4", color="#ED7D31")
    ax.bar(x + 1.5 * width, lgbm_src, width, label="LightGBM M5_SRC", color="#A5A5A5")
    ax.set_xticks(x, folds)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("PortScan recall")
    ax.set_xlabel("Held-out export-file/period")
    ax.set_title("Source-port removal changes LightGBM PortScan recall")
    ax.legend(ncol=2, frameon=False)
    ax.grid(axis="y", alpha=0.25)
    save(fig, "Figure_3_portscan_recall")


def fig4():
    rows = read_csv(ROOT / "results" / "E29" / "seedwise_share_comparison.csv")
    rows = [r for r in rows if r["model"] == "LGBM" and r["feature_set"] == "ALL26_M4"]
    similarity_rows = read_csv(ROOT / "results" / "E29" / "seedwise_similarity.csv")
    tau_by_pair = {
        r["seed_pair"]: float(r["value"])
        for r in similarity_rows
        if r["stage"] == "E6"
        and r["protocol"] == "fold"
        and r["fold"] == "03-19"
        and r["model"] == "LGBM"
        and r["feature_set"] == "ALL26_M4"
        and r["analysis"] == "primary (E6/E9 method, all common features)"
        and r["metric"] == "kendall_tau_b"
    }
    labels = []
    tau = []
    tvd = []
    ratio = []
    for r in rows:
        pair = r["seed_pair"]
        if pair in tau_by_pair:
            labels.append(pair)
            tau.append(tau_by_pair[pair])
            tvd.append(float(r["tvd_shares_common"]))
            ratio.append(float(r["magnitude_ratio_max_over_min"]))
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.8))
    x = np.arange(len(labels))
    axes[0].bar(x - 0.18, tau, 0.36, label="Kendall tau-b", color="#4472C4")
    axes[0].bar(x + 0.18, tvd, 0.36, label="Share TVD", color="#ED7D31")
    axes[0].set_xticks(x, labels)
    axes[0].set_ylim(0, 1.05)
    axes[0].set_ylabel("Value")
    axes[0].set_title("Rank similarity vs. share distance")
    axes[0].legend(frameon=False)
    axes[0].grid(axis="y", alpha=0.25)
    axes[1].bar(x, ratio, color="#70AD47")
    axes[1].set_xticks(x, labels)
    axes[1].set_yscale("log")
    axes[1].set_ylabel("Total attribution magnitude ratio (log scale)")
    axes[1].set_title("Seed-dependent attribution magnitude")
    axes[1].grid(axis="y", alpha=0.25, which="both")
    save(fig, "Figure_4_shap_rank_share_comparison")


def fig5():
    stages = ["1% sample", "De-duplicate", "P1/P2 split", "Train-only\npreprocess", "Evaluate"]
    fig, ax = plt.subplots(figsize=(12, 2.8))
    ax.set_xlim(0, len(stages))
    ax.set_ylim(0, 1)
    ax.axis("off")
    for i, stage in enumerate(stages):
        ax.text(i + 0.5, 0.5, stage, ha="center", va="center", fontsize=11,
                bbox=dict(boxstyle="round,pad=0.7", facecolor="#D9EAF7", edgecolor="#4472C4"))
        if i < len(stages) - 1:
            ax.annotate("", xy=(i + 1.08, 0.5), xytext=(i + 0.92, 0.5),
                        arrowprops=dict(arrowstyle="->", lw=1.5, color="#555555"))
    ax.set_title("Controlled experimental workflow (E1-E9)")
    save(fig, "Figure_5_experimental_workflow")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
