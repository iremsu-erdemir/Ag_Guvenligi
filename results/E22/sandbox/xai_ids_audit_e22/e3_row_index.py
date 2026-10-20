"""E3 data diagnostics, step 1: row-level duplicate analysis on the FULL data.

Raw zips are only read. For every row of the 19 author files:
  * the 31 columns common to all files are read as raw text tokens
    (dtype=str, keep_default_na=False, so "None" stays "None") and hashed
    with pandas.util.hash_pandas_object (64-bit, per row, column order fixed);
  * FLOW_ID is stored as uint32 (max value ~3.75e8 < 2**32, checked).
Outputs (data/interim/row_index_v1/): <file>.hash.npy, <file>.fid.npy.

Duplicate resolution ("first occurrence wins"): rows are ordered by
(file index in paths.AUTHOR_FILES, row position in file). A row is a duplicate
if an identical row (same hash) occurs earlier in that order. Implemented with
16 hash buckets so that at most ~2M rows are sorted at once.
Outputs: data/interim/dedup_v1/<file>.dup.npy (bool per row),
         results/data_audit/e3_duplicates.json (counts, file x file matrix,
         hash-collision check).

The 6 files of 19-20 March carry an extra ANOMALY column; it is excluded from
the hash so that all files are hashed on the same 31 columns.

Usage:  python -m xai_ids_audit.e3_row_index
"""
from __future__ import annotations

import json
import time
import zipfile

import numpy as np
import pandas as pd

from xai_ids_audit_e22._e22_safe import guard as _e22_guard, prepare_out_dir as _e22_prepare_out_dir
from xai_ids_audit.paths import AUTHOR_FILES, DATA_INTERIM, DATA_RAW, RESULTS

COMMON_COLS = ['FLOW_ID', 'PROTOCOL_MAP', 'L4_SRC_PORT', 'IPV4_SRC_ADDR', 'L4_DST_PORT',
               'IPV4_DST_ADDR', 'FIRST_SWITCHED', 'FLOW_DURATION_MILLISECONDS', 'LAST_SWITCHED',
               'PROTOCOL', 'TCP_FLAGS', 'TCP_WIN_MAX_IN', 'TCP_WIN_MAX_OUT', 'TCP_WIN_MIN_IN',
               'TCP_WIN_MIN_OUT', 'TCP_WIN_MSS_IN', 'TCP_WIN_SCALE_IN', 'TCP_WIN_SCALE_OUT',
               'SRC_TOS', 'DST_TOS', 'TOTAL_FLOWS_EXP', 'MIN_IP_PKT_LEN', 'MAX_IP_PKT_LEN',
               'TOTAL_PKTS_EXP', 'TOTAL_BYTES_EXP', 'IN_BYTES', 'IN_PKTS', 'OUT_BYTES',
               'OUT_PKTS', 'ALERT', 'ANALYSIS_TIMESTAMP']
IDX_DIR = DATA_INTERIM / "row_index_v1"
DUP_DIR = DATA_INTERIM / "dedup_v1"
AUDIT_DIR = RESULTS / "data_audit"
_SAFE = False
NBUCKET = 16


def _open(fname):
    p = DATA_RAW / (fname + ".zip")
    if p.exists():
        zf = zipfile.ZipFile(p)
        return zf.open([m for m in zf.namelist() if m.endswith(".csv")][0])
    return open(DATA_RAW / fname, "rb")


def index_file(fname):
    hp, fp = IDX_DIR / f"{fname}.hash.npy", IDX_DIR / f"{fname}.fid.npy"
    if hp.exists() and fp.exists():
        return np.load(hp, mmap_mode="r"), np.load(fp, mmap_mode="r")
    hs, fs = [], []
    with _open(fname) as f:
        for ch in pd.read_csv(f, usecols=COMMON_COLS, dtype=str, keep_default_na=False,
                              chunksize=500_000):
            ch = ch[COMMON_COLS]
            hs.append(pd.util.hash_pandas_object(ch, index=False).to_numpy(np.uint64))
            fid = ch["FLOW_ID"].astype(np.int64).to_numpy()
            assert fid.min() >= 0 and fid.max() < 2**32
            fs.append(fid.astype(np.uint32))
    h, fid = np.concatenate(hs), np.concatenate(fs)
    np.save(_e22_guard(hp, _SAFE), h)
    np.save(_e22_guard(fp, _SAFE), fid)
    return h, fid


def main(argv=None):
    global IDX_DIR, DUP_DIR, AUDIT_DIR, _SAFE
    import argparse
    ap = argparse.ArgumentParser(description="Row hashes and duplicate flags on the full data. Without options the "
                                 "outputs go to the original locations (unchanged behaviour).")
    ap.add_argument("--idx-dir", help="new/empty dir for <file>.hash.npy and .fid.npy (default data/interim/row_index_v1)")
    ap.add_argument("--dup-dir", help="new/empty dir for <file>.dup.npy (default data/interim/dedup_v1)")
    ap.add_argument("--audit-dir", help="new/empty dir for e3_duplicates.json (default results/data_audit)")
    a = ap.parse_args(argv)
    given = [a.idx_dir, a.dup_dir, a.audit_dir]
    if any(given) and not all(given):
        raise SystemExit("give --idx-dir, --dup-dir and --audit-dir together (no mixing with original locations)")
    _SAFE = all(given)
    if _SAFE:
        IDX_DIR, DUP_DIR, AUDIT_DIR = (_e22_prepare_out_dir(a.idx_dir), _e22_prepare_out_dir(a.dup_dir),
                                       _e22_prepare_out_dir(a.audit_dir))
    IDX_DIR.mkdir(parents=True, exist_ok=True)
    DUP_DIR.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    per_file = {}
    for i, f in enumerate(AUTHOR_FILES):
        h, fid = index_file(f)
        uh = np.unique(h).size
        ufid = np.unique(fid).size
        per_file[f] = {"file_idx": i, "rows": int(h.size), "unique_row_hashes": int(uh),
                       "within_file_identical_rows": int(h.size - uh),
                       "unique_flow_ids": int(ufid),
                       "rows_sharing_flow_id": int(h.size - ufid)}
        print(f"indexed {f}: {h.size:,} rows ({time.time() - t0:.0f}s)", flush=True)

    nf = len(AUTHOR_FILES)
    dup = {f: np.zeros(per_file[f]["rows"], dtype=bool) for f in AUTHOR_FILES}
    matrix = np.zeros((nf, nf), dtype=np.int64)   # [first-occurrence file, duplicate file]
    collision_fid_mismatch = 0
    for b in range(NBUCKET):
        H, F, R = [], [], []
        for i, f in enumerate(AUTHOR_FILES):
            h = np.load(IDX_DIR / f"{f}.hash.npy", mmap_mode="r")
            sel = np.nonzero((h >> np.uint64(60)) == b)[0]
            H.append(np.asarray(h[sel]))
            F.append(np.full(sel.size, i, dtype=np.int16))
            R.append(sel.astype(np.int64))
        H, F, R = np.concatenate(H), np.concatenate(F), np.concatenate(R)
        order = np.lexsort((R, F, H))
        H, F, R = H[order], F[order], R[order]
        is_dup = np.zeros(H.size, dtype=bool)
        is_dup[1:] = H[1:] == H[:-1]
        # canonical (first) element index for every element
        first = np.maximum.accumulate(np.where(~is_dup, np.arange(H.size), 0))
        di = np.nonzero(is_dup)[0]
        np.add.at(matrix, (F[first[di]], F[di]), 1)
        # hash-collision sanity check: identical rows must share FLOW_ID
        fids = {i: np.load(IDX_DIR / f"{f}.fid.npy", mmap_mode="r") for i, f in enumerate(AUTHOR_FILES)}
        fd = np.array([fids[F[k]][R[k]] for k in di[:200_000]], dtype=np.int64)
        fc = np.array([fids[F[first[k]]][R[first[k]]] for k in di[:200_000]], dtype=np.int64)
        collision_fid_mismatch += int((fd != fc).sum())
        for i, f in enumerate(AUTHOR_FILES):
            m = di[F[di] == i]
            dup[f][R[m]] = True
        print(f"bucket {b}: {H.size:,} rows, {di.size:,} duplicates", flush=True)

    total = sum(v["rows"] for v in per_file.values())
    ndup = int(sum(d.sum() for d in dup.values()))
    for f in AUTHOR_FILES:
        np.save(_e22_guard(DUP_DIR / f"{f}.dup.npy", _SAFE), dup[f])
        per_file[f]["duplicate_rows_removed"] = int(dup[f].sum())
        per_file[f]["rows_after_dedup"] = per_file[f]["rows"] - int(dup[f].sum())
    pairs = [{"first_occurrence_in": AUTHOR_FILES[a], "duplicate_in": AUTHOR_FILES[b],
              "rows": int(matrix[a, b])}
             for a in range(nf) for b in range(nf) if matrix[a, b]]
    out = {"method": "64-bit pandas hash of 31 common columns as raw text; first occurrence "
                     "in (AUTHOR_FILES order, row order) kept",
           "hash_collision_probability_bound": f"n^2/2^65 = {total**2 / 2**65:.2e}",
           "duplicates_checked_for_flow_id_mismatch_up_to": "200k per bucket",
           "flow_id_mismatch_among_hash_duplicates": collision_fid_mismatch,
           "total_rows": total, "duplicate_rows": ndup, "rows_after_dedup": total - ndup,
           "per_file": per_file, "duplicate_pairs": pairs,
           "seconds": round(time.time() - t0, 1)}
    _e22_guard(AUDIT_DIR / "e3_duplicates.json", _SAFE).write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("total_rows", "duplicate_rows", "rows_after_dedup",
                                          "flow_id_mismatch_among_hash_duplicates")}))
    for p in pairs:
        print(p)


if __name__ == "__main__":
    main()
