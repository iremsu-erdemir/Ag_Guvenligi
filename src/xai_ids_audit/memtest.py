"""Resource test only: peak RSS / wall time of load + prepare + fit for one E1
configuration. No predictions or metrics are computed.

Usage: python -m xai_ids_audit.memtest --frac 0.01 --model RF --feature-set ALL26
"""
from __future__ import annotations

import argparse
import json
import threading
import time

import psutil

from .paths import CONFIGS, RESULTS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frac", type=float, default=0.01)
    ap.add_argument("--model", default="RF")
    ap.add_argument("--feature-set", default="ALL26")
    a = ap.parse_args()
    proc, peak, stop = psutil.Process(), [0], [False]

    def watch():
        while not stop[0]:
            peak[0] = max(peak[0], proc.memory_info().rss)
            time.sleep(0.05)
    threading.Thread(target=watch, daemon=True).start()
    from . import e1_pipeline as e1
    cfg = json.loads((CONFIGS / "e1.json").read_text())
    cfg["data"]["sample_frac"] = a.frac
    t0 = time.time()
    df = e1.load(cfg)
    t_load, rss_load = time.time() - t0, proc.memory_info().rss
    tr, te = e1.split_ids(df[e1.LABEL], 0)
    Xtr, ytr, Xte, yte, info = e1.prepare(df, cfg["feature_sets"][a.feature_set], tr, te, 0)
    rss_prep = proc.memory_info().rss
    t1 = time.time()
    e1.make_model(a.model, 0).fit(Xtr, ytr)
    t_fit = time.time() - t1
    stop[0] = True
    res = {"frac": a.frac, "model": a.model, "feature_set": a.feature_set, "rows": len(df),
           "n_train_after_os": info["n_train_after_os"], "load_s": round(t_load, 1),
           "fit_s": round(t_fit, 1), "rss_after_load_MB": round(rss_load / 1e6),
           "rss_after_prepare_MB": round(rss_prep / 1e6), "peak_rss_MB": round(peak[0] / 1e6),
           "available_RAM_MB_at_end": round(psutil.virtual_memory().available / 1e6)}
    print(json.dumps(res))
    with open(RESULTS / "data_audit" / "memtest.jsonl", "a") as f:
        f.write(json.dumps(res) + "\n")


if __name__ == "__main__":
    main()
