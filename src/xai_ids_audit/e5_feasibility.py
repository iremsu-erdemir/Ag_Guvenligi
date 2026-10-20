"""E5 feasibility (data only, no models): can a file/day hold-out be evaluated?

Group = capture day taken from the FILE NAME (metadata independent of the
audited fields). Reports, on the record-level deduplicated data:
  * per-file class and row counts (full data and 1 % / 5 % samples);
  * class coverage of train/test for leave-one-day-out (LODO) and for
    blocked 2-day folds;
  * dependencies between files: overlapping FLOW_ID ranges (exporter counter)
    and overlapping FIRST_SWITCHED ranges (raw values; no calendar conversion).
An exploratory section (clearly separated) repeats the day assignment under the
Unix-epoch interpretation of FIRST_SWITCHED to show how far the two agree.

Usage:  python -m xai_ids_audit.e5_feasibility
"""
from __future__ import annotations

import json
import re

import numpy as np
import pandas as pd
import pyarrow.dataset as ds

from .paths import AUTHOR_FILES, DATA_INTERIM, RESULTS

DST = DATA_INTERIM / "simargl2022_sample_u0.05_seed20261018_dedup_v1"
CLASS_OF = {"dos": "Denial of Service", "normal": "None", "portscanning": "Port Scanning"}
CLASSES = ["Denial of Service", "None", "Port Scanning"]


def file_day(f):
    m = re.search(r"-(\d\d)-(\d\d)-2022-", f)
    return f"03-{m.group(2)}"


def coverage(counts: pd.DataFrame, test_days):
    tr = counts[~counts.day.isin(test_days)].groupby("cls")["n"].sum().reindex(CLASSES, fill_value=0)
    te = counts[counts.day.isin(test_days)].groupby("cls")["n"].sum().reindex(CLASSES, fill_value=0)
    return {"test_days": list(test_days),
            "train": {c: int(v) for c, v in tr.items()}, "test": {c: int(v) for c, v in te.items()},
            "classes_missing_in_train": [c for c in CLASSES if tr[c] == 0],
            "classes_missing_in_test": [c for c in CLASSES if te[c] == 0]}


def main():
    dup = json.loads((RESULTS / "data_audit" / "e3_duplicates.json").read_text())
    full = pd.DataFrame([{"file": f, "day": file_day(f), "cls": CLASS_OF[f.split("-")[0]],
                          "n": v["rows_after_dedup"]} for f, v in dup["per_file"].items()])
    s = ds.dataset(DST, format="parquet").to_table(
        columns=["SOURCE_FILE", "SAMPLE_U", "FLOW_ID", "FIRST_SWITCHED", "LAST_SWITCHED"]).to_pandas()
    s["day"] = s.SOURCE_FILE.map(file_day)
    s["cls"] = s.SOURCE_FILE.map(lambda f: CLASS_OF[f.split("-")[0]])
    out = {"group_definition": "capture day from file name (MM-DD); record-level dedup_v1 data"}

    def counts_for(df):
        return df.groupby(["SOURCE_FILE", "day", "cls"]).size().rename("n").reset_index() \
                 .rename(columns={"SOURCE_FILE": "file"})
    c1 = counts_for(s[s.SAMPLE_U < 0.01])
    c5 = counts_for(s)
    per_file = full.merge(c1[["file", "n"]].rename(columns={"n": "n_1pct"}), on="file", how="left") \
                   .merge(c5[["file", "n"]].rename(columns={"n": "n_5pct"}), on="file", how="left") \
                   .fillna(0)
    out["per_file"] = per_file.to_dict(orient="records")
    out["day_by_class_full"] = full.pivot_table(index="day", columns="cls", values="n",
                                                aggfunc="sum", fill_value=0).to_dict(orient="index")
    out["day_by_class_1pct"] = c1.pivot_table(index="day", columns="cls", values="n",
                                              aggfunc="sum", fill_value=0).to_dict(orient="index")
    days = sorted(full.day.unique())
    out["lodo_1pct"] = [coverage(c1, [d]) for d in days]
    out["lodo_full"] = [coverage(full, [d]) for d in days]
    blocks = [days[i:i + 2] for i in range(0, len(days), 2)]
    out["blocked2_1pct"] = [coverage(c1, b) for b in blocks]

    # dependencies between files (raw value ranges, 5 % dedup sample)
    rng = s.groupby("SOURCE_FILE").agg(fid_min=("FLOW_ID", "min"), fid_max=("FLOW_ID", "max"),
                                       fs_min=("FIRST_SWITCHED", "min"),
                                       fs_max=("FIRST_SWITCHED", "max"),
                                       day=("day", "first"), cls=("cls", "first"))
    dep = []
    files = list(rng.index)
    for i, a in enumerate(files):
        for b in files[i + 1:]:
            ra, rb = rng.loc[a], rng.loc[b]
            fo = max(0, min(ra.fid_max, rb.fid_max) - max(ra.fid_min, rb.fid_min))
            if fo > 0 and ra.day != rb.day:
                dep.append({"a": a, "b": b, "day_a": ra.day, "day_b": rb.day,
                            "flow_id_range_overlap": float(fo)})
    out["cross_day_flow_id_range_overlaps"] = dep
    out["file_ranges"] = rng.reset_index().to_dict(orient="records")
    # same-day files of different classes: are their raw FIRST_SWITCHED ranges interleaved?
    same = []
    for d in days:
        g = rng[rng.day == d]
        for cls_a in CLASSES:
            for cls_b in CLASSES:
                if cls_a >= cls_b:
                    continue
                A, B = g[g.cls == cls_a], g[g.cls == cls_b]
                if len(A) and len(B):
                    ov = max(0, min(A.fs_max.max(), B.fs_max.max()) - max(A.fs_min.min(), B.fs_min.min()))
                    same.append({"day": d, "a": cls_a, "b": cls_b,
                                 "FIRST_SWITCHED_range_overlap_raw_units": float(ov)})
    out["same_day_class_range_overlaps"] = same

    # ---- exploratory only: epoch interpretation of FIRST_SWITCHED
    ep_day = pd.to_datetime(s.FIRST_SWITCHED, unit="s", utc=True).dt.strftime("%m-%d")
    agree = (ep_day == s.day)
    out["exploratory_epoch_day_vs_filename_day"] = {
        "overall_agreement": float(agree.mean()),
        "by_file": {k: round(float(v), 4) for k, v in agree.groupby(s.SOURCE_FILE).mean().items()},
        "note": "Exploratory; FIRST_SWITCHED is not treated as validated calendar time."}
    (RESULTS / "E5").mkdir(parents=True, exist_ok=True)
    (RESULTS / "E5" / "feasibility.json").write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps({k: out[k] for k in ("day_by_class_full", "day_by_class_1pct",
                                          "lodo_1pct", "blocked2_1pct",
                                          "cross_day_flow_id_range_overlaps",
                                          "same_day_class_range_overlaps",
                                          "exploratory_epoch_day_vs_filename_day")},
                     indent=1, default=float))


if __name__ == "__main__":
    main()
