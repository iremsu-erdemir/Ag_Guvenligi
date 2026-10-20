"""E22 helpers: safe, explicit output directories (sandbox only)."""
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
