"""E3 data diagnostics, step 2 (requires e3_row_index outputs).

1. Builds the deduplicated interim sample (new directory; raw data and the
   original sample are untouched): rows of the 5 % sample whose (file, row)
   is flagged as a duplicate in data/interim/dedup_v1 are dropped. SAMPLE_U is
   kept, so U < f gives the same nested sub-samples as before minus duplicates.
2. Label distributions before/after dedup (full data, 5 % and 1 % samples).
3. TOTAL_FLOWS_EXP vs FLOW_ID (file/row level) and FLOW_ID uniqueness.
4. FIRST_SWITCHED / LAST_SWITCHED: type, ranges, unit tests that discriminate
   between the documented semantics (sysUptime in ms, RFC 3954 sec. 8) and
   Unix-epoch seconds. Nothing is converted to calendar time for modelling.
5. Descriptive label-generation diagnostics (one class per file, hour-of-day
   ranges under the epoch hypothesis, ANOMALY vs ALERT, top source IPs).

Usage:  python -m xai_ids_audit.e3_diagnostics
"""
from __future__ import annotations

import json
import re
from collections import Counter

import numpy as np
import pandas as pd

from pathlib import Path

from xai_ids_audit_e22._e22_safe import guard as _e22_guard, prepare_out_dir as _e22_prepare_out_dir
from xai_ids_audit.paths import AUTHOR_FILES, DATA_INTERIM, RESULTS

SRC = DATA_INTERIM / "simargl2022_sample_u0.05_seed20261018"
DST = DATA_INTERIM / "simargl2022_sample_u0.05_seed20261018_dedup_v1"
DUP = DATA_INTERIM / "dedup_v1"
IDX = DATA_INTERIM / "row_index_v1"
AUDIT_IN = RESULTS / "data_audit"
AUDIT_OUT = RESULTS / "data_audit"
_SAFE = False
CLASS_OF = {"dos": "Denial of Service", "normal": "None", "portscanning": "Port Scanning"}


def build_dedup_sample():
    DST.mkdir(parents=True, exist_ok=True)
    parts = []
    for f in AUTHOR_FILES:
        d = pd.read_parquet(SRC / f.replace(".csv", ".parquet"))
        dup = np.load(DUP / f"{f}.dup.npy")
        d["IS_DUP"] = dup[d["ROW_IDX"].to_numpy()]
        d.loc[~d["IS_DUP"]].drop(columns="IS_DUP").to_parquet(
            _e22_guard(DST / f.replace(".csv", ".parquet"), _SAFE), index=False, compression="zstd")
        d["ALERT"] = d["ALERT"].astype("object").where(d["ALERT"].notna(), "None")
        parts.append(d.drop(columns=[c for c in ("ANOMALY",) if c in d]))
    return pd.concat(parts, ignore_index=True)


def label_counts(df):
    return {k: int(v) for k, v in Counter(df["ALERT"]).items()}


def main(argv=None):
    global DST, DUP, IDX, AUDIT_IN, AUDIT_OUT, _SAFE
    import argparse
    ap = argparse.ArgumentParser(description="Deduplicated sample + diagnostics. Without options the outputs go to the "
                                 "original locations (unchanged behaviour).")
    ap.add_argument("--dst-dir", help="new/empty dir for the deduplicated sample (default data/interim/..._dedup_v1)")
    ap.add_argument("--audit-out", help="new/empty dir for e3_diagnostics.json (default results/data_audit)")
    ap.add_argument("--dup-dir", help="input dir with <file>.dup.npy (default data/interim/dedup_v1)")
    ap.add_argument("--idx-dir", help="input dir with <file>.fid.npy (default data/interim/row_index_v1)")
    ap.add_argument("--audit-in", help="input dir with e3_duplicates.json (default results/data_audit)")
    a = ap.parse_args(argv)
    if bool(a.dst_dir) != bool(a.audit_out):
        raise SystemExit("give --dst-dir and --audit-out together (no mixing with original locations)")
    _SAFE = bool(a.dst_dir)
    if _SAFE:
        DST, AUDIT_OUT = _e22_prepare_out_dir(a.dst_dir), _e22_prepare_out_dir(a.audit_out)
    if a.dup_dir:
        DUP = Path(a.dup_dir)
    if a.idx_dir:
        IDX = Path(a.idx_dir)
    if a.audit_in:
        AUDIT_IN = Path(a.audit_in)
    out = {}
    dupinfo = json.loads((AUDIT_IN / "e3_duplicates.json").read_text())
    s = build_dedup_sample()

    # ---- 2. label distributions
    full_before, full_after = Counter(), Counter()
    for f, v in dupinfo["per_file"].items():
        c = CLASS_OF[f.split("-")[0]]
        full_before[c] += v["rows"]
        full_after[c] += v["rows_after_dedup"]
    def pct(c):
        t = sum(c.values())
        return {k: {"n": int(n), "pct": round(100 * n / t, 3)} for k, n in sorted(c.items())}
    out["label_distribution"] = {
        "full_before": pct(full_before), "full_after": pct(full_after),
        "sample5_before": pct(Counter(label_counts(s))),
        "sample5_after": pct(Counter(label_counts(s[~s.IS_DUP]))),
        "sample1_before": pct(Counter(label_counts(s[s.SAMPLE_U < 0.01]))),
        "sample1_after": pct(Counter(label_counts(s[(s.SAMPLE_U < 0.01) & ~s.IS_DUP]))),
        "sample1_removed_by_file": {k: int(v) for k, v in
                                    s[(s.SAMPLE_U < 0.01) & s.IS_DUP].SOURCE_FILE.value_counts().items()},
    }
    d1 = s[(s.SAMPLE_U < 0.01) & ~s.IS_DUP].copy()   # E1 data (dedup 1 %)
    d5 = s[~s.IS_DUP].copy()

    # ---- 3. TOTAL_FLOWS_EXP vs FLOW_ID
    stats = json.loads((RESULTS / "data_audit" / "file_stats_seed20261018.json").read_text())
    tfe = {f["file"]: f["frac_TOTAL_FLOWS_EXP_eq_FLOW_ID"] for f in stats["files"]}
    fids = np.concatenate([np.load(IDX / f"{f}.fid.npy")[~np.load(DUP / f"{f}.dup.npy")]
                           for f in AUTHOR_FILES])
    u, cnt = np.unique(fids, return_counts=True)
    out["flow_id"] = {
        "frac_TOTAL_FLOWS_EXP_eq_FLOW_ID_per_file": tfe,
        "rows_after_dedup": int(fids.size),
        "unique_flow_ids_after_dedup": int(u.size),
        "flow_ids_occurring_more_than_once_after_dedup": int((cnt > 1).sum()),
        "max_occurrences_of_one_flow_id": int(cnt.max()),
        "per_file_within_file": {f: {k: v[k] for k in ("rows", "unique_flow_ids",
                                                       "within_file_identical_rows")}
                                 for f, v in dupinfo["per_file"].items()},
        "sample1_dedup_unique_ratio": float(d1.FLOW_ID.nunique() / len(d1)),
        "spearman_FLOW_ID_vs_FIRST_SWITCHED_within_file_median": float(np.median([
            g.FLOW_ID.corr(g.FIRST_SWITCHED, method="spearman")
            for _, g in d5.groupby("SOURCE_FILE") if len(g) > 50])),
    }
    del fids, u, cnt

    # ---- 4. FIRST/LAST_SWITCHED semantics
    t = d5
    integral = bool(((t.FIRST_SWITCHED % 1 == 0) & (t.LAST_SWITCHED % 1 == 0)).all())
    long = t[t.FLOW_DURATION_MILLISECONDS >= 2000]
    dl = long.LAST_SWITCHED - long.FIRST_SWITCHED
    dur = long.FLOW_DURATION_MILLISECONDS
    ok_seconds = float(((dur - dl * 1000).abs() <= 1000).mean())
    ok_millis = float(((dur - dl).abs() <= 1000).mean())
    lag = t.ANALYSIS_TIMESTAMP - t.LAST_SWITCHED
    # date in file name vs epoch-interpreted date (dedup rows only)
    fn_date = t.SOURCE_FILE.str.extract(r"-(\d\d)-(\d\d)-(2022)-")
    fn = pd.to_datetime(fn_date[2] + "-" + fn_date[0] + "-" + fn_date[1])
    ep = pd.to_datetime(t.FIRST_SWITCHED, unit="s", utc=True).dt.tz_localize(None).dt.normalize()
    day_match = (ep == fn)
    # daily increment: median FIRST_SWITCHED of each attack file vs previous day's file
    med = t.groupby("SOURCE_FILE").FIRST_SWITCHED.min()
    out["switched"] = {
        "documented_meaning": {"RFC3954_sec8": "FIRST/LAST_SWITCHED: sysUptime in msec at which the "
                                               "first/last packet of this Flow was switched",
                               "nProbe_IE": "SysUptime (msec) of the first/last flow pkt; epoch fields "
                                            "are FLOW_START_SEC/FLOW_END_SEC (not in this dataset)",
                               "XAI-IDS_Table1": "SysUptime of First/Last Flow Packet",
                               "Sensors2021_Table6": "Time of appearance of the first flow"},
        "dtype_in_csv": "integer tokens" if integral else "non-integer values present",
        "range_full_data": {f["file"]: {"FIRST_SWITCHED": f["min_max"]["FIRST_SWITCHED"],
                                        "LAST_SWITCHED": f["min_max"]["LAST_SWITCHED"]}
                            for f in stats["files"]},
        "if_milliseconds_uptime_value_equals_days": round(1.647e9 / 1000 / 86400, 2),
        "if_seconds_uptime_value_equals_years": round(1.647e9 / 86400 / 365.25, 1),
        "unit_test_flows_with_duration_ge_2s": {
            "n": int(len(long)),
            "frac_consistent_with_seconds": ok_seconds,
            "frac_consistent_with_milliseconds": ok_millis},
        "ANALYSIS_TIMESTAMP_minus_LAST_SWITCHED_seconds_quantiles": {
            str(q): float(lag.quantile(q)) for q in (0.0, 0.01, 0.5, 0.99, 1.0)},
        "epoch_date_equals_filename_date_frac": float(day_match.mean()),
        "epoch_date_equals_filename_date_by_file": {k: round(float(v), 4) for k, v in
                                                    day_match.groupby(t.SOURCE_FILE).mean().items()},
        "min_FIRST_SWITCHED_per_file": {k: int(v) for k, v in med.items()},
    }

    # ---- 5. label-generation diagnostics (descriptive only)
    hour = pd.to_datetime(t.FIRST_SWITCHED, unit="s", utc=True).dt.hour + \
        pd.to_datetime(t.FIRST_SWITCHED, unit="s", utc=True).dt.minute / 60
    t = t.assign(HOUR_EPOCH_UTC=hour)
    windows = t.groupby("SOURCE_FILE").HOUR_EPOCH_UTC.quantile([0.0, 0.01, 0.99, 1.0]).unstack()
    top_src = {}
    for c, g in t.groupby("ALERT"):
        vc = g.IPV4_SRC_ADDR.value_counts(normalize=True).head(3)
        vd = g.IPV4_DST_ADDR.value_counts(normalize=True).head(3)
        top_src[c] = {"top_src": {k: round(float(v), 4) for k, v in vc.items()},
                      "top_dst": {k: round(float(v), 4) for k, v in vd.items()}}
    anomaly = {}
    for f in AUTHOR_FILES:
        p = DST / f.replace(".csv", ".parquet")
        cols = pd.read_parquet(p).columns
        if "ANOMALY" in cols:
            a = pd.read_parquet(p, columns=["ANOMALY"]).ANOMALY
            anomaly[f] = {"n": int(len(a)), "frac_ANOMALY_1": round(float((a == 1).mean()), 4)}
    out["label_generation"] = {
        "one_class_per_file": bool(t.groupby("SOURCE_FILE").ALERT.nunique().max() == 1),
        "hour_of_day_quantiles_under_epoch_utc_hypothesis": {
            k: {str(q): round(float(v), 2) for q, v in row.items()} for k, row in windows.iterrows()},
        "top_ip_shares_by_class": top_src,
        "ANOMALY_in_dedup_sample": anomaly,
    }
    out["E1_dataset"] = {"definition": "dedup_v1 sample, SAMPLE_U < 0.01",
                         "rows": int(len(d1)), "labels": label_counts(d1)}
    _e22_guard(AUDIT_OUT / "e3_diagnostics.json", _SAFE).write_text(json.dumps(out, indent=1, default=float))
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
