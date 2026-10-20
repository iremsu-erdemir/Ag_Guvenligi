"""E22: write results/E22/sharing_inventory.csv (UTF-8 BOM, all fields quoted).
Classes: A = potentially shareable · B = needs detailed review · C = do not share by default.
Basis: E18 inventory (content scan), E21 environment audit, E22 checks. Classification is a recommendation only;
technical anonymisation is not permission to share."""
import csv

R = [
# path_or_group, file_type, content, classification, rationale, risk, approval_needed, recommended_action
("src/xai_ids_audit/*.py (25 modules)", "Python", "Own experiment code", "A", "No personal data, IPs or user paths (E18 and E21 scans)", "Low; licence not chosen", "Code licence (author/institution)", "Share after licence decision; exclude __pycache__"),
("results/E22/sandbox/xai_ids_audit_e22/*.py", "Python", "Patched copies with optional safe output dirs", "A", "Own code; no data", "Low; not yet reviewed by authors", "Licence; author review of patch", "Adopt into src only after author review (new version)"),
("tests/*.py", "Python", "Synthetic tests", "A", "Synthetic data only", "Low", "Code licence", "Share with code"),
("configs/*.json", "JSON", "Feature sets, model settings, seeds, sample fraction", "A", "No personal data; needed for reproduction", "Low", "None beyond code release decision", "Share"),
("results/E22/sandbox/requirements_E22.txt", "Text", "Pinned dependencies without user path", "A", "Path removed; pytest/PyMuPDF pinned", "Low", "Author approval to replace requirements.txt", "Use instead of requirements.txt (original keeps a user path)"),
("requirements.txt", "Text", "Original dependency list", "B", "Comment contains local interpreter path with user name", "Personal path", "Author", "Do not share as is; use requirements_E22.txt"),
("reports/E18_reproduction_guide.md, reports/E22_reproduction_guide_revised.md", "Markdown", "Reproduction instructions", "A", "No data; revised guide adds overwrite warnings", "Low", "Author review", "Share revised guide after review"),
("docs/data_requirements.md", "Markdown", "Data version, size, sampling", "B", "Data source description; check for internal notes", "Low–medium", "Author", "Review, then share or summarise"),
("results/E1|E5|E7|E8/*.csv, summary_tables.md; results/E0/summary*", "CSV/MD", "Per-run metrics, summaries", "A", "Aggregate metrics; no row-level data", "Low", "Author", "Share"),
("results/*/runs.jsonl, folds.json", "JSONL/JSON", "Per-run metrics, confusion matrices, 16-hex test-set hashes, fold file lists", "B", "Test-set hashes are one-way digests of row-index sets; confusion matrices are aggregates", "Low; hashes identify the exact test set when combined with code and data", "Author/advisor", "Likely shareable; confirm hashes acceptable"),
("results/error_analysis/*", "JSON/CSV/MD", "Error analysis: medians, KS values on small subsets (e.g. 516 rows)", "B", "Aggregates over small groups", "Low–medium (profile of a small group)", "Advisor", "Review; share aggregate tables only"),
("results/E18/shap_*.csv; results/E6|E9/stability.csv, rank_similarity.csv, per_run_importance.csv", "CSV", "Feature-level SHAP shares, ranks, stability", "B", "No row identifiers (checked in E18)", "Low", "Advisor/institution (E17 B2)", "HOLD FOR REVIEW; then share"),
("results/E19/shap_seed_scope_check.csv", "CSV", "Aggregate SHAP magnitudes/shares per seed", "B", "Aggregates only; contains explained-row counts", "Low", "Advisor", "HOLD FOR REVIEW"),
("results/data_audit/file_stats_seed20261018.json", "JSON", "Raw file SHA-256s, row counts, label counts, min/max of fields", "B", "Needed to verify downloads; contains per-file summaries", "Low", "Author", "Review; hashes useful for reproduction"),
("results/data_audit/e3_duplicates.json", "JSON", "Duplicate counts per file pair", "B", "Aggregates; deduplication record", "Low", "Author", "Review, then share"),
("results/data_audit/e3_diagnostics.json, e3_attacker_ip_in_normal.json; results/logs/e3_diagnostics.log; reports/E3_data_diagnostics.md", "JSON/LOG/MD", "Diagnostics incl. dataset IP addresses (10.114.x.x, 8.8.8.8)", "C", "Network identifiers", "High", "Institution", "Do not share; a masked version only with approval"),
("data/raw/simargl2022/*", "ZIP/CSV", "Raw data (IP addresses)", "C", "Raw records with network identifiers", "High", "Institution (E17 B2)", "Do not share; users download from Kaggle"),
("data/interim/simargl2022_sample_u0.05_seed20261018*/ *.parquet", "Parquet", "Row-level samples incl. IPV4_SRC_ADDR/IPV4_DST_ADDR, ROW_IDX, SOURCE_FILE", "C", "Row-level records with identifiers", "High", "Institution", "Do not share"),
("data/interim/dedup_v1/*.dup.npy", "NPY", "Per-row duplicate flags (original row order)", "C", "Row mapping file", "Medium–high (re-identification of rows)", "Institution", "Do not share by default"),
("results/E6/shap_*.npz, results/E9/shap_*.npz, results/E9/diagnostic_only/*", "NPZ", "Row-wise SHAP values with row indices, labels, predictions", "C", "Row-level explanations linked to row indices", "Medium–high", "Institution", "Do not share; share aggregates instead"),
("results/E14/raw/*, results/E16/raw/*", "HTML/XML/JSON", "Web responses; include the user's own public IP and third-party e-mails", "C", "Personal data of the user and others", "High", "—", "Do not share"),
("results/E8|E9/guard.jsonl; results/logs/e8_*.log, e9_*.log; results/disk_audit_*.md; results/E8/incident_*.md, pre_run_state.txt", "JSONL/LOG/MD", "Machine state, user paths", "C", "Local paths with user name; no scientific value", "Medium", "—", "Do not share"),
("results/logs/* (other)", "LOG", "Progress output", "B", "Mostly progress lines; scan before sharing", "Low–medium", "Author", "Review individually"),
("results/E21/*, results/E22/logs/*", "TXT/CSV/MD", "Audit logs and checks", "B", "User paths masked (<PROJECT>, <USERHOME>)", "Low", "Author", "Internal; share selectively"),
("results/*/pre_hashes*.sha256", "Text", "Relative paths + SHA-256", "B", "No content; but list all project files incl. sensitive file names", "Low", "Author", "Share only hashes of shared files"),
("reports/E0–E22 working reports (Turkish)", "Markdown", "Internal working records", "B", "Some contain IPs (E3) or third-party e-mail (E16 draft)", "Medium", "Author/advisor", "Not as supplementary material without screening"),
("reports/E15|E19|E20_manuscript_revision.md", "Markdown", "Manuscript drafts", "B", "Placeholders; publication decision open", "Low", "Authors (preprint/journal policy)", "Undecided"),
("docs/literature/**", "PDF/TXT", "Third-party publications and text extractions", "C", "Copyright varies per source", "Legal", "—", "Do not share; cite"),
("external/XAI_NIDS/**", "Python/ipynb", "Authors' repository (commit 2ba38d3)", "C", "No licence found (GitHub license: null)", "Legal", "Copyright holders", "Do not copy or distribute; cite commit"),
("Yeni_Makale_Calisma_Plani_REVIZE.docx; README.md", "DOCX/MD", "Personal working plan; project README", "B", "README is project-specific; plan is internal", "Low–medium", "Author", "README: rewrite for release; plan: do not share"),
("src/xai_ids_audit/__pycache__/*", "PYC", "Bytecode cache", "C", "Build artefact", "Low", "—", "Exclude"),
]
cols = ["path_or_group", "file_type", "content", "classification", "rationale", "risk", "approval_needed", "recommended_action"]
with open("results/E22/sharing_inventory.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, quoting=csv.QUOTE_ALL); w.writerow(cols); w.writerows(R)
from collections import Counter
print(len(R), Counter(r[3] for r in R))
