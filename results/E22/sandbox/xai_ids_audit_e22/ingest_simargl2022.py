"""Download the Simargl2022 Kaggle files used by the XAI-IDS code, compute
full-file diagnostics in a streaming fashion, and store a reproducible
per-row Bernoulli sample.

Design constraints (see docs/data_requirements.md):
  * ~1.8 GB free disk, ~1 GB free RAM on the development machine.
  * Kaggle serves large files as .zip (compression ~6-7 %); the zip is kept
    in data/raw/ (with SHA-256) and the CSV is *never* extracted to disk.
  * The CSV is read in chunks; full-file statistics are accumulated per chunk.
  * Sampling: for file i, a PCG64 stream seeded with SeedSequence([seed, i])
    draws one uniform U per row in file order. Rows with U < store_frac are
    stored together with U, so any nested sub-sample (U < f, f <= store_frac)
    can be re-derived exactly, independent of chunk size.

Nothing here interprets FIRST_SWITCHED / LAST_SWITCHED / ANALYSIS_TIMESTAMP as
calendar time; min/max values are recorded only as diagnostics.

Usage:
    python -m xai_ids_audit.ingest_simargl2022 --store-frac 0.05 --seed 20261018
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from xai_ids_audit_e22._e22_safe import guard as _e22_guard, prepare_out_dir as _e22_prepare_out_dir
from xai_ids_audit.paths import (AUTHOR_FILES, DATA_INTERIM, DATA_RAW, KAGGLE_DATASET,
                    KAGGLE_DOWNLOAD_URL, KAGGLE_LIST_URL, RESULTS)

STRING_COLS = ["PROTOCOL_MAP", "IPV4_SRC_ADDR", "IPV4_DST_ADDR", "ALERT"]
CHUNK = 200_000


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def kaggle_file_sizes() -> dict:
    url = KAGGLE_LIST_URL.format(ds=KAGGLE_DATASET)
    with urllib.request.urlopen(url, timeout=60) as r:
        meta = json.load(r)
    return {f["name"]: f["totalBytes"] for f in meta["datasetFiles"]}


NO_DOWNLOAD = False
_SAFE = False


def download(fname: str) -> Path:
    """Download one file; returns the local path (.zip or .csv)."""
    DATA_RAW.mkdir(parents=True, exist_ok=True)
    for ext in (".zip", ""):
        p = DATA_RAW / (fname + ext)
        if p.exists() and p.stat().st_size > 0:
            return p
    if NO_DOWNLOAD:
        raise SystemExit(f"{fname} not found in {DATA_RAW} and --no-download was given")
    url = KAGGLE_DOWNLOAD_URL.format(ds=KAGGLE_DATASET, fname=fname)
    tmp = DATA_RAW / (fname + ".part")
    with urllib.request.urlopen(url, timeout=600) as r, open(tmp, "wb") as f:
        ctype = r.headers.get("Content-Type", "")
        shutil.copyfileobj(r, f, length=1 << 20)
    with open(tmp, "rb") as f:
        is_zip = f.read(4) == b"PK\x03\x04"
    final = DATA_RAW / (fname + (".zip" if is_zip else ""))
    tmp.replace(final)
    print(f"  downloaded {final.name} ({final.stat().st_size:,} B, {ctype})")
    return final


def open_csv(path: Path):
    if path.suffix == ".zip":
        zf = zipfile.ZipFile(path)
        members = [m for m in zf.namelist() if m.endswith(".csv")]
        if len(members) != 1:
            raise RuntimeError(f"{path.name}: expected 1 csv member, got {members}")
        info = zf.getinfo(members[0])
        return zf.open(members[0]), info.file_size, members[0]
    return open(path, "rb"), path.stat().st_size, path.name


class Stats:
    """Streaming per-file diagnostics."""

    def __init__(self):
        self.n = 0
        self.labels: dict = {}
        self.nan: dict = {}
        self.minmax: dict = {}
        self.tfe_eq_flowid = 0
        self.last_lt_first = 0
        self.dur_consistent = 0  # |dur_ms - (LAST-FIRST)*1000| <= 1000
        self.flowid_nondecreasing = 0  # consecutive pairs in file order
        self._prev_flowid = None
        self.columns = None

    def update(self, df: pd.DataFrame):
        if self.columns is None:
            self.columns = list(df.columns)
        self.n += len(df)
        for k, v in df["ALERT"].value_counts(dropna=False).items():
            self.labels[str(k)] = self.labels.get(str(k), 0) + int(v)
        for c, v in df.isna().sum().items():
            if v:
                self.nan[c] = self.nan.get(c, 0) + int(v)
        for c in ["FLOW_ID", "TOTAL_FLOWS_EXP", "FIRST_SWITCHED", "LAST_SWITCHED",
                  "ANALYSIS_TIMESTAMP", "FLOW_DURATION_MILLISECONDS"]:
            if c in df:
                lo, hi = df[c].min(), df[c].max()
                if c in self.minmax:
                    lo, hi = min(lo, self.minmax[c][0]), max(hi, self.minmax[c][1])
                self.minmax[c] = [float(lo), float(hi)]
        self.tfe_eq_flowid += int((df["TOTAL_FLOWS_EXP"] == df["FLOW_ID"]).sum())
        self.last_lt_first += int((df["LAST_SWITCHED"] < df["FIRST_SWITCHED"]).sum())
        gap = (df["FLOW_DURATION_MILLISECONDS"]
               - (df["LAST_SWITCHED"] - df["FIRST_SWITCHED"]) * 1000).abs()
        self.dur_consistent += int((gap <= 1000).sum())
        fid = df["FLOW_ID"].to_numpy()
        if self._prev_flowid is not None:
            fid = np.concatenate([[self._prev_flowid], fid])
        self.flowid_nondecreasing += int((np.diff(fid) >= 0).sum())
        self._prev_flowid = df["FLOW_ID"].iloc[-1]

    def to_dict(self):
        n = max(self.n, 1)
        return {
            "n_rows": self.n,
            "columns": self.columns,
            "label_counts": self.labels,
            "nan_counts": self.nan,
            "min_max": self.minmax,
            "frac_TOTAL_FLOWS_EXP_eq_FLOW_ID": self.tfe_eq_flowid / n,
            "frac_LAST_lt_FIRST": self.last_lt_first / n,
            "frac_duration_consistent_with_seconds": self.dur_consistent / n,
            "frac_FLOW_ID_nondecreasing_in_file_order":
                self.flowid_nondecreasing / max(self.n - 1, 1),
        }


def process_file(idx: int, fname: str, seed: int, store_frac: float, out_dir: Path):
    path = download(fname)
    digest = sha256(path)
    fh, usize, member = open_csv(path)
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed, idx])))
    st = Stats()
    kept = []
    row0 = 0
    t0 = time.time()
    with fh:
        reader = pd.read_csv(fh, chunksize=CHUNK, dtype={c: "string" for c in STRING_COLS},
                             low_memory=False)
        for chunk in reader:
            st.update(chunk)
            u = rng.random(len(chunk))
            m = u < store_frac
            if m.any():
                s = chunk.loc[m].copy()
                s["SAMPLE_U"] = u[m]
                s["ROW_IDX"] = np.arange(row0, row0 + len(chunk))[m]
                kept.append(s)
            row0 += len(chunk)
    sample = pd.concat(kept, ignore_index=True)
    for c in sample.columns:
        if c not in STRING_COLS and c not in ("ROW_IDX",):
            sample[c] = pd.to_numeric(sample[c], errors="coerce").astype("float64")
    sample["ROW_IDX"] = sample["ROW_IDX"].astype("int64")
    sample["SOURCE_FILE"] = fname
    sample["FILE_IDX"] = idx
    out = out_dir / fname.replace(".csv", ".parquet")
    sample.to_parquet(_e22_guard(out, _SAFE), index=False, compression="zstd")
    info = {
        "file": fname, "file_idx": idx, "local_path": str(path.relative_to(DATA_RAW.parents[2])),
        "local_bytes": path.stat().st_size, "sha256": digest, "csv_member": member,
        "csv_uncompressed_bytes": usize, "sample_rows": len(sample),
        "seconds": round(time.time() - t0, 1), **st.to_dict(),
    }
    print(f"  {fname}: rows={st.n:,} sample={len(sample):,} "
          f"labels={st.labels} ({info['seconds']} s)")
    return info


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=20261018)
    ap.add_argument("--store-frac", type=float, default=0.05)
    ap.add_argument("--only", nargs="*", help="subset of file names (debug)")
    ap.add_argument("--sample-root", help="new/empty dir in which the sample directory is created (default data/interim)")
    ap.add_argument("--audit-dir", help="new/empty dir for file_stats_seed<seed>.json (default results/data_audit)")
    ap.add_argument("--no-download", action="store_true",
                    help="never download: stop if a raw file is missing; skip the Kaggle file listing")
    args = ap.parse_args(argv)
    global NO_DOWNLOAD, _SAFE
    NO_DOWNLOAD = args.no_download
    if bool(args.sample_root) != bool(args.audit_dir):
        raise SystemExit("give --sample-root and --audit-dir together (no mixing with original locations)")
    _SAFE = bool(args.sample_root)
    sample_root = _e22_prepare_out_dir(args.sample_root) if _SAFE else DATA_INTERIM

    out_dir = sample_root / f"simargl2022_sample_u{args.store_frac:g}_seed{args.seed}"
    out_dir.mkdir(parents=True, exist_ok=True)
    audit_dir = _e22_prepare_out_dir(args.audit_dir) if _SAFE else RESULTS / "data_audit"
    audit_dir.mkdir(parents=True, exist_ok=True)
    stats_path = audit_dir / f"file_stats_seed{args.seed}.json"
    done = {}
    if stats_path.exists():
        done = {d["file"]: d for d in json.loads(stats_path.read_text())["files"]}

    expected = {} if NO_DOWNLOAD else kaggle_file_sizes()
    files = args.only or AUTHOR_FILES
    for idx, fname in enumerate(AUTHOR_FILES):
        if fname not in files:
            continue
        if fname in done and (out_dir / fname.replace(".csv", ".parquet")).exists():
            print(f"skip {fname} (done)")
            continue
        print(f"[{idx + 1}/{len(AUTHOR_FILES)}] {fname}")
        info = process_file(idx, fname, args.seed, args.store_frac, out_dir)
        info["kaggle_listed_bytes"] = expected.get(fname)
        info["uncompressed_matches_kaggle_listing"] = (
            info["csv_uncompressed_bytes"] == expected.get(fname))
        done[fname] = info
        stats_path.write_text(json.dumps({
            "dataset": KAGGLE_DATASET, "seed": args.seed, "store_frac": args.store_frac,
            "pandas": pd.__version__, "numpy": np.__version__,
            "files": [done[f] for f in AUTHOR_FILES if f in done]}, indent=1))
    total = sum(d["n_rows"] for d in done.values())
    print(f"TOTAL rows over {len(done)} files: {total:,}")


if __name__ == "__main__":
    sys.exit(main())
