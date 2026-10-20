"""Run a command while watching free disk space, pagefile growth and RAM.

Terminates the child process if
  * free disk on the project drive < --min-free-gb, or
  * free disk dropped by more than --max-drop-gb since start (pagefile growth proxy), or
  * available RAM < --min-ram-gb in --ram-strikes consecutive checks, or
  * the Windows pagefile allocated size grew by more than --max-pagefile-growth-mb
    (Win32_PageFileUsage.AllocatedBaseSize, queried every --pagefile-interval seconds).
Appends one JSON line per run to --log (never overwrites).

Usage:
    python -m xai_ids_audit.run_guarded --log ../results/E8/guard.jsonl --tag random -- \
        python -m xai_ids_audit.e1_pipeline --config ../configs/e8.json ...
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time

import psutil

from .paths import ROOT


def pagefile_mb():
    try:
        out = subprocess.run(["powershell", "-NoProfile", "-Command",
                              "(Get-CimInstance Win32_PageFileUsage | Measure-Object AllocatedBaseSize -Sum).Sum"],
                             capture_output=True, text=True, timeout=30).stdout.strip()
        return float(out.replace(",", "."))
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-free-gb", type=float, default=1.0)
    ap.add_argument("--max-drop-gb", type=float, default=0.5)
    ap.add_argument("--max-pagefile-growth-mb", type=float, default=512)
    ap.add_argument("--min-ram-gb", type=float, default=0.25)
    ap.add_argument("--ram-strikes", type=int, default=3)
    ap.add_argument("--interval", type=float, default=5.0)
    ap.add_argument("--pagefile-interval", type=float, default=30.0)
    ap.add_argument("--log", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.cmd[1:] if a.cmd and a.cmd[0] == "--" else a.cmd
    free = lambda: psutil.disk_usage(str(ROOT)).free / 1e9
    avail = lambda: psutil.virtual_memory().available / 1e9
    start_free, start_pf, t0 = free(), pagefile_mb(), time.time()
    base = {"tag": a.tag, "free_gb_start": round(start_free, 3), "pagefile_mb_start": start_pf,
            "ram_avail_gb_start": round(avail(), 2),
            "limits": {"min_free_gb": a.min_free_gb, "max_drop_gb": a.max_drop_gb,
                       "max_pagefile_growth_mb": a.max_pagefile_growth_mb,
                       "min_ram_gb": a.min_ram_gb, "ram_strikes": a.ram_strikes}}
    if start_free < a.min_free_gb:
        rec = {**base, "status": "not_started_low_disk"}
        with open(a.log, "a") as fh:
            fh.write(json.dumps(rec) + "\n")
        print(json.dumps(rec))
        sys.exit(3)
    p = subprocess.Popen(cmd)
    min_free, min_ram, max_pf, status = start_free, avail(), start_pf, "ok"
    last_pf, strikes = time.time(), 0
    while p.poll() is None:
        fr, ra = free(), avail()
        min_free, min_ram = min(min_free, fr), min(min_ram, ra)
        if fr < a.min_free_gb:
            status = "stopped_low_disk"
        elif start_free - fr > a.max_drop_gb:
            status = "stopped_disk_drop"
        strikes = strikes + 1 if ra < a.min_ram_gb else 0
        if status == "ok" and strikes >= a.ram_strikes:
            status = "stopped_memory_pressure"
        if status == "ok" and start_pf is not None and time.time() - last_pf >= a.pagefile_interval:
            pf = pagefile_mb()
            last_pf = time.time()
            if pf is not None:
                max_pf = max(max_pf, pf)
                if pf - start_pf > a.max_pagefile_growth_mb:
                    status = "stopped_pagefile_growth"
        if status != "ok":
            p.terminate()
            break
        time.sleep(a.interval)
    rc = p.wait()
    rec = {**base, "status": status, "returncode": rc, "seconds": round(time.time() - t0, 1),
           "free_gb_min": round(min_free, 3), "free_gb_end": round(free(), 3),
           "pagefile_mb_max_seen": max_pf, "pagefile_mb_end": pagefile_mb(),
           "ram_avail_gb_min": round(min_ram, 2), "cmd": " ".join(cmd)}
    with open(a.log, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    print(json.dumps(rec), flush=True)
    sys.exit(0 if status == "ok" and rc == 0 else 4)


if __name__ == "__main__":
    main()
