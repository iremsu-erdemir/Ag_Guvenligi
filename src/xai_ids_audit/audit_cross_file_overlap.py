"""Check whether rows of one Simargl2022 file re-appear in another file.

For each candidate pair (A, B) with overlapping FLOW_ID ranges, reads FLOW_ID
(plus a few fields for an exact-row check) from the raw zips in a streaming
fashion and reports |A ∩ B| on FLOW_ID and on the full row.

Usage:
    python -m xai_ids_audit.audit_cross_file_overlap
"""
from __future__ import annotations

import hashlib
import json
import zipfile

import numpy as np
import pandas as pd

from .paths import DATA_RAW, RESULTS

PAIRS = [
    ("dos-03-17-2022-16-22-53.csv", "dos-03-18-2022-19-27-05.csv"),
    ("normal-03-17-2022-16-21-30.csv", "normal-03-18-2022-19-17-31.csv"),
    ("normal-03-17-2022-16-21-30.csv", "normal-03-18-2022-19-25-48.csv"),
    ("normal-03-18-2022-19-17-31.csv", "normal-03-18-2022-19-25-48.csv"),
    ("normal-03-15-2022-15-43-44.csv", "normal-03-16-2022-13-44-27.csv"),
    ("portscanning-03-17-2022-16-22-53.csv", "portscanning-03-18-2022-19-27-05.csv"),
]


def _open(fname):
    p = DATA_RAW / (fname + ".zip")
    if p.exists():
        zf = zipfile.ZipFile(p)
        return zf.open([m for m in zf.namelist() if m.endswith(".csv")][0])
    return open(DATA_RAW / fname, "rb")


def row_keys(fname):
    """Return (sorted FLOW_IDs, sorted 64-bit hashes of the full raw row text)."""
    id_parts, h_parts, ids, hashes, n = [], [], [], [], 0

    def flush():
        id_parts.append(np.array(ids, dtype=np.int64))
        h_parts.append(np.array(hashes, dtype=np.uint64))
        ids.clear()
        hashes.clear()

    with _open(fname) as f:
        f.readline()  # header
        for line in f:
            ids.append(int(line.split(b",", 1)[0]))
            hashes.append(int.from_bytes(hashlib.blake2b(line.rstrip(b"\r\n"),
                                                         digest_size=8).digest(), "little"))
            n += 1
            if len(ids) >= 250_000:
                flush()
    flush()
    return np.unique(np.concatenate(id_parts)), np.unique(np.concatenate(h_parts)), n


def main():
    cache, out = {}, []
    for a, b in PAIRS:
        for f in (a, b):
            if f not in cache:
                cache[f] = row_keys(f)
        ida, ha, na = cache[a]
        idb, hb, nb = cache[b]
        r = {"A": a, "B": b, "rows_A": na, "rows_B": nb,
             "unique_flow_ids_A": len(ida), "unique_flow_ids_B": len(idb),
             "flow_id_intersection": int(np.intersect1d(ida, idb, assume_unique=True).size),
             "identical_row_intersection": int(np.intersect1d(ha, hb, assume_unique=True).size)}
        r["frac_A_rows_identical_in_B"] = r["identical_row_intersection"] / max(len(ha), 1)
        out.append(r)
        print(json.dumps(r))
        # free memory of files not needed by later pairs
        later = {x for p in PAIRS[PAIRS.index((a, b)) + 1:] for x in p}
        for f in list(cache):
            if f not in later:
                del cache[f]
    dest = RESULTS / "data_audit" / "cross_file_overlap.json"
    dest.write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
