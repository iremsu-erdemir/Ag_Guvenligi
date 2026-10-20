# Disk audit before E8 (18 Oct 2026) — read-only, nothing deleted

## Measured
| Item | Size | Source of measurement |
|---|---|---|
| C: free | 0.62 GB (fluctuated 0.25–1.8 GB during the session) | Get-PSDrive C |
| pagefile.sys allocated | 12,972 MB (11,581 MB at session start) → +1,391 MB | Win32_PageFileUsage (file itself not readable without admin rights) |
| pagefile current / peak usage | 2,205 / 2,309 MB | Win32_PageFileUsage |
| Project total | 755 MB | du |
| — data/raw (19 Kaggle zips) | 613 MB | du |
| — data/interim E0 sample (5 %) | 48 MB | du |
| — data/interim dedup_v1 sample | 40 MB | du |
| — data/interim dedup_v1 flags | 29 MB | du |
| — external/XAI_NIDS | 16 MB | du |
| — results (all) | ~4 MB | du |
| %LOCALAPPDATA%\Temp | 441 MB (vscode-stable-user-x64 232 MB, Diagnostics 199 MB) | du |
| pip cache | 521 MB | du |
| miniconda3\pkgs | 1.3 GB | du |
| Session scratchpad | absent (removed outside the project; contained the pre-E7 hash list and a folds.json backup — the E7 hash check had already been run and reported) | ls |

## Deletion candidates (NOT deleted — decision is the user's)
Inside the project nothing is both large and unused: data/raw, the E0 sample, the dedup sample and flags are inputs of reported experiments; results are small.

Outside the project (not created by this project; re-downloadable, so reproducible):
| Candidate | Gain | How (user action) | Note |
|---|---|---|---|
| pip cache | ~0.52 GB | `pip cache purge` | only re-download cost |
| conda package cache | up to ~1.3 GB | `conda clean --packages --tarballs` | removes only packages not used by any env; review the dry run (`--dry-run`) first |
| Temp\vscode-stable-user-x64 | ~0.23 GB | delete when VS Code is closed | VS Code update staging |
| Temp\Diagnostics | ~0.20 GB | Windows Disk Cleanup | system diagnostics |
