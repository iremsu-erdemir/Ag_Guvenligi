"""E22: build patched copies of 10 scripts in results/E22/sandbox/xai_ids_audit_e22/ (originals are only read).

Patch principles
  * Without the new options every script writes exactly where the original writes (default behaviour unchanged).
  * With an explicit output option the target directory must be new or empty (prepare_out_dir) and no existing file
    is ever overwritten (guard). For scripts with several outputs, all output options must be given together, so a
    run never mixes new and original locations.
  * Relative imports point to the ORIGINAL package (xai_ids_audit) so that unmodified modules are not copied.
Each replacement must match the original exactly once; otherwise the build stops.
Run from the project root:  python -B results/E22/make_sandbox.py
"""
from pathlib import Path

ROOT = Path(".")
SRC = ROOT / "src/xai_ids_audit"
DST = ROOT / "results/E22/sandbox/xai_ids_audit_e22"
assert not DST.exists(), f"{DST} exists; refusing to overwrite"

SAFE_MODULE = '''"""E22 helpers: safe, explicit output directories (sandbox only)."""
from pathlib import Path


def prepare_out_dir(p) -> Path:
    """An explicitly requested output directory must be new or empty; it is created if missing."""
    p = Path(p).resolve()
    if p.exists():
        if not p.is_dir():
            raise SystemExit(f"refusing: {p} exists and is not a directory")
        if any(p.iterdir()):
            raise SystemExit(f"refusing: {p} is not empty (existing files are never overwritten)")
    p.mkdir(parents=True, exist_ok=True)
    return p


def guard(path, active: bool):
    """When an explicit output directory is active, refuse to overwrite an existing file."""
    path = Path(path)
    if active and path.exists():
        raise SystemExit(f"refusing to overwrite existing file {path}")
    return path
'''

IMPORTS = [("from .paths import", "from xai_ids_audit.paths import"),
           ("from .e7_summarize import", "from xai_ids_audit.e7_summarize import"),
           ("from .shap_e3e6 import", "from xai_ids_audit.shap_e3e6 import"),
           ("from .shap_e3e6_summarize import", "from xai_ids_audit.shap_e3e6_summarize import")]


def summ_main(default_expr, what):
    return (f'''def main(argv=None):
    global _SAFE
    import argparse
    _ap = argparse.ArgumentParser(description="{what}. Without --out-dir the outputs go to the original location "
                                  "(unchanged behaviour).")
    _ap.add_argument("--out-dir", help="new or empty directory for the outputs; existing files are never overwritten")
    _a = _ap.parse_args(argv)
    _SAFE = _a.out_dir is not None
    OUTD = _e22_prepare_out_dir(_a.out_dir) if _SAFE else {default_expr}
''')


P = {}

# ---------------------------------------------------------------- e3_row_index
P["e3_row_index"] = [
    ('DUP_DIR = DATA_INTERIM / "dedup_v1"\n',
     'DUP_DIR = DATA_INTERIM / "dedup_v1"\nAUDIT_DIR = RESULTS / "data_audit"\n_SAFE = False\n'),
    ("    np.save(hp, h)\n    np.save(fp, fid)\n",
     "    np.save(_e22_guard(hp, _SAFE), h)\n    np.save(_e22_guard(fp, _SAFE), fid)\n"),
    ("def main():\n    IDX_DIR.mkdir(parents=True, exist_ok=True)\n",
     '''def main(argv=None):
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
'''),
    ('        np.save(DUP_DIR / f"{f}.dup.npy", dup[f])\n',
     '        np.save(_e22_guard(DUP_DIR / f"{f}.dup.npy", _SAFE), dup[f])\n'),
    ('    (RESULTS / "data_audit" / "e3_duplicates.json").write_text(',
     '    _e22_guard(AUDIT_DIR / "e3_duplicates.json", _SAFE).write_text('),
]

# ---------------------------------------------------------------- e3_diagnostics
P["e3_diagnostics"] = [
    ('IDX = DATA_INTERIM / "row_index_v1"\n',
     'IDX = DATA_INTERIM / "row_index_v1"\nAUDIT_IN = RESULTS / "data_audit"\nAUDIT_OUT = RESULTS / "data_audit"\n_SAFE = False\n'),
    ('            DST / f.replace(".csv", ".parquet"), index=False',
     '            _e22_guard(DST / f.replace(".csv", ".parquet"), _SAFE), index=False'),
    ('def main():\n    out = {}\n    dupinfo = json.loads((RESULTS / "data_audit" / "e3_duplicates.json").read_text())\n',
     '''def main(argv=None):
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
'''),
    ('    (RESULTS / "data_audit" / "e3_diagnostics.json").write_text(',
     '    _e22_guard(AUDIT_OUT / "e3_diagnostics.json", _SAFE).write_text('),
    ("from xai_ids_audit.paths import AUTHOR_FILES, DATA_INTERIM, RESULTS\n",
     "from pathlib import Path\n\nfrom xai_ids_audit.paths import AUTHOR_FILES, DATA_INTERIM, RESULTS\n"),
]

# ---------------------------------------------------------------- ingest_simargl2022
P["ingest_simargl2022"] = [
    ('    url = KAGGLE_DOWNLOAD_URL.format(ds=KAGGLE_DATASET, fname=fname)\n',
     '    if NO_DOWNLOAD:\n        raise SystemExit(f"{fname} not found in {DATA_RAW} and --no-download was given")\n'
     '    url = KAGGLE_DOWNLOAD_URL.format(ds=KAGGLE_DATASET, fname=fname)\n'),
    ('def download(fname: str) -> Path:\n',
     'NO_DOWNLOAD = False\n_SAFE = False\n\n\ndef download(fname: str) -> Path:\n'),
    ('    sample.to_parquet(out, index=False, compression="zstd")\n',
     '    sample.to_parquet(_e22_guard(out, _SAFE), index=False, compression="zstd")\n'),
    ('    ap.add_argument("--only", nargs="*", help="subset of file names (debug)")\n    args = ap.parse_args(argv)\n',
     '''    ap.add_argument("--only", nargs="*", help="subset of file names (debug)")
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
'''),
    ('    out_dir = DATA_INTERIM / f"simargl2022_sample_u{args.store_frac:g}_seed{args.seed}"\n',
     '    out_dir = sample_root / f"simargl2022_sample_u{args.store_frac:g}_seed{args.seed}"\n'),
    ('    audit_dir = RESULTS / "data_audit"\n',
     '    audit_dir = _e22_prepare_out_dir(args.audit_dir) if _SAFE else RESULTS / "data_audit"\n'),
    ('    expected = kaggle_file_sizes()\n',
     '    expected = {} if NO_DOWNLOAD else kaggle_file_sizes()\n'),
]

# ---------------------------------------------------------------- summarizers
P["e0_summarize"] = [
    ("def main():\n", summ_main('RESULTS / "E0"', "E0 summary")),
    ('    long.to_csv(RESULTS / "E0" / "summary_long.csv", index=False)',
     '    long.to_csv(_e22_guard(OUTD / "summary_long.csv", _SAFE), index=False)'),
    ('    (RESULTS / "E0" / "summary_table.md").write_text(',
     '    _e22_guard(OUTD / "summary_table.md", _SAFE).write_text('),
]
P["e1_summarize"] = [("def main():\n", summ_main('RESULTS / "E1"', "E1 summary"))] + [
    (f'(RESULTS / "E1" / "{n}")', f'(_e22_guard(OUTD / "{n}", _SAFE))') for n in ("integrity.json", "summary_tables.md")] + [
    (f'.to_csv(RESULTS / "E1" / "{n}"', f'.to_csv(_e22_guard(OUTD / "{n}", _SAFE)') for n in ("per_seed.csv", "summary.csv", "paired_diffs.csv")]
P["e5_summarize"] = [("def main():\n", summ_main('RESULTS / "E5"', "E5 summary"))] + [
    (f'.to_csv(E5 / "{n}"', f'.to_csv(_e22_guard(OUTD / "{n}", _SAFE)') for n in ("per_run.csv", "per_class_by_fold.csv", "per_fold_summary.csv", "paired_diffs_by_fold.csv")] + [
    ('(E5 / "summary_tables.md").write_text(', '_e22_guard(OUTD / "summary_tables.md", _SAFE).write_text(')]
P["e7_summarize"] = [("def main():\n", summ_main("E7", "E7 summary"))] + [
    ('(E7 / "reproduction_check.json").write_text(', '_e22_guard(OUTD / "reproduction_check.json", _SAFE).write_text('),
    ('(E7 / "summary_tables.md").write_text(', '_e22_guard(OUTD / "summary_tables.md", _SAFE).write_text(')] + [
    (f'.to_csv(E7 / "{n}"', f'.to_csv(_e22_guard(OUTD / "{n}", _SAFE)') for n in ("random_per_seed.csv", "fold_per_run.csv", "paired_diffs.csv")]
P["e8_summarize"] = [("def main():\n", summ_main("E8", "E8 summary"))] + [
    ('(E8 / "pairing_check.json").write_text(', '_e22_guard(OUTD / "pairing_check.json", _SAFE).write_text('),
    ('(E8 / "summary_tables.md").write_text(', '_e22_guard(OUTD / "summary_tables.md", _SAFE).write_text(')] + [
    (f'.to_csv(E8 / "{n}"', f'.to_csv(_e22_guard(OUTD / "{n}", _SAFE)') for n in ("per_run_random.csv", "per_run_fold.csv", "paired_diffs.csv")]
P["shap_e3e6_summarize"] = [("def main():\n", summ_main("OUT", "E3/E6 SHAP summary"))] + [
    (f'.to_csv(OUT / "{n}"', f'.to_csv(_e22_guard(OUTD / "{n}", _SAFE)') for n in ("stability.csv", "rank_similarity.csv")] + [
    ('(OUT / "summary_tables.md").write_text(', '_e22_guard(OUTD / "summary_tables.md", _SAFE).write_text('),
    ('(OUT / "verification.json").write_text(', '_e22_guard(OUTD / "verification.json", _SAFE).write_text(')]
P["e9_summarize"] = [("def main():\n", summ_main("E9", "E9 summary"))] + [
    ('(E9 / "row_identity_check.json").write_text(', '_e22_guard(OUTD / "row_identity_check.json", _SAFE).write_text('),
    ('(E9 / "summary_tables.md").write_text(', '_e22_guard(OUTD / "summary_tables.md", _SAFE).write_text(')] + [
    (f'.to_csv(E9 / "{n}"', f'.to_csv(_e22_guard(OUTD / "{n}", _SAFE)') for n in ("run_status.csv", "per_run_importance.csv", "stability.csv", "rank_similarity.csv")]

DST.mkdir(parents=True)
(DST / "__init__.py").write_text('"""E22 sandbox: patched copies of selected xai_ids_audit scripts (see reports/E22_technical_changes.md)."""\n', encoding="utf-8")
(DST / "_e22_safe.py").write_text(SAFE_MODULE, encoding="utf-8")
report = []
for name, reps in P.items():
    t = (SRC / f"{name}.py").read_text(encoding="utf-8")
    for o, n in IMPORTS:
        t = t.replace(o, n)
    for o, n in reps:
        c = t.count(o)
        if c != 1:
            raise SystemExit(f"{name}: target found {c} times: {o[:70]!r}")
        t = t.replace(o, n)
    # helper import after the original-package import block
    anchor = "from xai_ids_audit.paths import"
    i = t.index(anchor)
    t = t[:i] + "from xai_ids_audit_e22._e22_safe import guard as _e22_guard, prepare_out_dir as _e22_prepare_out_dir\n" + t[i:]
    if name.endswith("_summarize") and "\n_SAFE = False\n" not in t:
        j = t.index("\n\ndef ")
        t = t[:j] + "\n\n_SAFE = False\n" + t[j:]
    (DST / f"{name}.py").write_text(t, encoding="utf-8")
    report.append((name, len(reps)))
print("patched:", report)
