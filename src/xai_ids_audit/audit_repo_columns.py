"""Static audit of the authors' RoEduNet-SIMARGL2021/*.py scripts.

For every script it extracts the module-level ``req_cols`` list and checks
whether the script later executes ``df.columns = req_cols``. pandas'
``read_csv(usecols=...)`` returns columns in *file* order, not in the order of
the ``usecols`` list, so a positional rename silently mislabels columns
whenever the two orders differ. This script simulates that rename against the
real CSV header and reports which data column ends up under which name.

The external repository is only parsed (ast), never imported or executed.

Usage:
    python -m xai_ids_audit.audit_repo_columns --header-from data/raw/simargl2022/<file>
"""
from __future__ import annotations

import argparse
import ast
import json
import re
import zipfile
from pathlib import Path

from .paths import DATA_RAW, EXTERNAL_REPO, RESULTS


def read_header(path: Path) -> list[str]:
    if path.suffix == ".zip":
        with zipfile.ZipFile(path) as zf:
            name = [m for m in zf.namelist() if m.endswith(".csv")][0]
            with zf.open(name) as f:
                line = f.readline().decode("utf-8")
    else:
        with open(path, encoding="utf-8") as f:
            line = f.readline()
    return line.strip().split(",")


def first_req_cols(src: str) -> list[str] | None:
    for node in ast.parse(src).body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and getattr(node.targets[0], "id", None) == "req_cols"):
            return [ast.literal_eval(e) for e in node.value.elts]
    return None


def audit_script(path: Path, header: list[str]) -> dict:
    src = path.read_text(encoding="utf-8", errors="replace")
    req = first_req_cols(src)
    renames = bool(re.search(r"^df\.columns\s*=\s*req_cols", src, re.M))
    uses_protocol_map = "df['PROTOCOL_MAP']" in src or 'df[["PROTOCOL_MAP"]]' in src \
        or "df[['PROTOCOL_MAP']]" in src
    split = re.findall(r"train_size\s*=\s*([0-9.]+)", src)
    missing = [c for c in req if c not in header]
    read_order = [c for c in header if c in req]  # what usecols actually returns
    res = {
        "script": path.name,
        "req_cols": req,
        "n_features_requested": len([c for c in req if c != "ALERT"]),
        "columns_missing_from_csv": missing,
        "positional_rename": renames,
        "uses_PROTOCOL_MAP": uses_protocol_map,
        "train_size": split[0] if split else None,
        "would_raise_KeyError_PROTOCOL_MAP": uses_protocol_map and "PROTOCOL_MAP" not in req,
        "mislabelled": [],
    }
    if renames and not res["would_raise_KeyError_PROTOCOL_MAP"]:
        actual = [c for c in read_order if c != "PROTOCOL_MAP"]
        claimed = [c for c in req if c != "PROTOCOL_MAP"]
        res["mislabelled"] = [{"name_used_in_script": n, "actual_data_column": a}
                              for n, a in zip(claimed, actual) if n != a]
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--header-from", type=Path,
                    default=DATA_RAW / "dos-03-15-2022-15-44-32.csv.zip")
    args = ap.parse_args(argv)
    header = read_header(args.header_from)
    scripts = sorted((EXTERNAL_REPO / "RoEduNet-SIMARGL2021").glob("*.py"))
    out = {"csv_header": header, "header_source": args.header_from.name,
           "scripts": [audit_script(p, header) for p in scripts]}
    dest = RESULTS / "code_audit"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "repo_column_audit.json").write_text(json.dumps(out, indent=1))
    for s in out["scripts"]:
        flag = ("KeyError" if s["would_raise_KeyError_PROTOCOL_MAP"]
                else f"{len(s['mislabelled'])} mislabelled" if s["positional_rename"] else "no rename")
        print(f"{s['script']:<20} feats={s['n_features_requested']:<3} split={s['train_size']} {flag}")
        for m in s["mislabelled"]:
            print(f"     '{m['name_used_in_script']}' actually holds {m['actual_data_column']}")


if __name__ == "__main__":
    main()
