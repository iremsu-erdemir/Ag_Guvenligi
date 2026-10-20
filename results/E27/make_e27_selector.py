"""E27: build results/E27/sandbox/xai_ids_audit_e27/e5_pipeline_select.py from the ORIGINAL
src/xai_ids_audit/e5_pipeline.py (read only) by exact, counted replacements.

Added (all optional; without them the behaviour is the original one):
  --single-cell --fold F --feature-set FS --seed S   run exactly one recorded cell (needs exactly one --models value);
                                                      the --out file must not exist and its directory must be new or empty;
                                                      exactly one cell must be executed, otherwise SystemExit.
  --dry-run                                            list the cells that would run; no model fit, no file written,
                                                      no directory created.
Relative imports point to the original package (xai_ids_audit); nothing else is changed (training, metrics,
scaling, oversampling, record format and folds.json content are identical).
Run from the project root:  python -B results/E27/make_e27_selector.py
"""
from pathlib import Path

SRC = Path("src/xai_ids_audit/e5_pipeline.py")
DST_DIR = Path("results/E27/sandbox/xai_ids_audit_e27")
assert not DST_DIR.exists(), f"{DST_DIR} exists; refusing to overwrite"
t = SRC.read_text(encoding="utf-8")

R = [
("from . import e1_pipeline as e1\nfrom .paths import CONFIGS, RESULTS\n",
 "from xai_ids_audit import e1_pipeline as e1\nfrom xai_ids_audit.paths import CONFIGS, RESULTS\n"),
('    ap.add_argument("--out", type=Path, default=RESULTS / "E5" / "runs.jsonl")\n    args = ap.parse_args(argv)\n    cfg = json.loads(args.config.read_text())\n',
 '''    ap.add_argument("--out", type=Path, default=RESULTS / "E5" / "runs.jsonl")
    # ---- E27 additions (optional; absent = original behaviour) ----
    ap.add_argument("--single-cell", action="store_true", help="run exactly one recorded cell (E27)")
    ap.add_argument("--fold", help="fold id, e.g. 03-19 (single-cell mode)")
    ap.add_argument("--feature-set", help="feature-set name from the config (single-cell mode)")
    ap.add_argument("--seed", type=int, help="seed (single-cell mode)")
    ap.add_argument("--dry-run", action="store_true", help="list cells that would run; fit nothing, write nothing")
    args = ap.parse_args(argv)
    cfg = json.loads(args.config.read_text())
    sel_given = [args.fold is not None, args.feature_set is not None, args.seed is not None]
    target = None
    if any(sel_given) and not args.single_cell:
        raise SystemExit("--fold/--feature-set/--seed require --single-cell")
    if args.single_cell:
        if not all(sel_given):
            raise SystemExit("--single-cell requires --fold, --feature-set and --seed")
        if len(args.models) != 1:
            raise SystemExit("--single-cell requires exactly one --models value")
        if args.feature_set not in cfg["feature_sets"]:
            raise SystemExit(f"unknown feature set {args.feature_set!r}")
        if args.seed not in cfg["seeds"]:
            raise SystemExit(f"seed {args.seed} not in config seeds {cfg['seeds']}")
        if args.models[0] == "DUMMY" and args.feature_set != "ALL26":
            raise SystemExit("DUMMY runs only with ALL26 in E5")
        if not args.dry_run:
            od = args.out.parent.resolve()
            if args.out.exists():
                raise SystemExit(f"refusing: {args.out} exists")
            if od.exists() and any(od.iterdir()):
                raise SystemExit(f"refusing: output directory {od} is not empty")
        target = (args.fold, args.models[0], args.feature_set, args.seed)
'''),
("    args.out.parent.mkdir(parents=True, exist_ok=True)\n    done = set()\n",
 "    if not args.dry_run:\n        args.out.parent.mkdir(parents=True, exist_ok=True)\n    done = set()\n"),
('    print(f"loaded {len(df):,} rows; groups {groups}; config {cfg_hash}", flush=True)\n',
 '''    print(f"loaded {len(df):,} rows; groups {groups}; config {cfg_hash}", flush=True)
    if target is not None and target[0] not in groups:
        raise SystemExit(f"unknown fold {target[0]!r}; available {groups}")
    planned = []
'''),
('''                    if key in done or (model == "DUMMY" and fs_name != "ALL26"):
                        continue   # the prior model ignores features: one run per fold/seed
''',
 '''                    if key in done or (model == "DUMMY" and fs_name != "ALL26"):
                        continue   # the prior model ignores features: one run per fold/seed
                    if target is not None and key != target:
                        continue   # E27 single-cell mode
                    planned.append(key)
                    if args.dry_run:
                        continue
'''),
('''    # written next to --out (default: results/E5/folds.json, unchanged for E5)
    (args.out.parent / "folds.json").write_text(json.dumps(fold_info, indent=1))
''',
 '''    if args.dry_run:
        print(f"DRY RUN: {len(planned)} cell(s) would run", flush=True)
        for k in planned[:5]:
            print("  ", k, flush=True)
        return
    if target is not None and len(planned) != 1:
        raise SystemExit(f"single-cell mode executed {len(planned)} cells (expected 1)")
    # written next to --out (default: results/E5/folds.json, unchanged for E5)
    (args.out.parent / "folds.json").write_text(json.dumps(fold_info, indent=1))
'''),
]
for o, n in R:
    c = t.count(o)
    if c != 1:
        raise SystemExit(f"target found {c} times: {o[:80]!r}")
    t = t.replace(o, n)
DST_DIR.mkdir(parents=True)
(DST_DIR / "__init__.py").write_text('"""E27 sandbox: e5_pipeline with an explicit single-cell mode (see reports/E27_protocol_and_selection_design.md)."""\n', encoding="utf-8")
(DST_DIR / "e5_pipeline_select.py").write_text(t, encoding="utf-8")
print("ok:", len(R), "replacements")
