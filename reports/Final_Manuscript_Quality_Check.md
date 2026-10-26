# Final Manuscript Quality Check

Date: 26 October 2026

## 1. Deliverables

- Manuscript: `reports/Final_Manuscript_XAI_IDS_Enhanced.md`
- Figure generator: `results/make_manuscript_figures.py`
- Figures: `results/manuscript_figures/`
  - `Figure_1_protocol_feature_comparison.png` and `.svg`
  - `Figure_2_holdout_fold_ablation.png` and `.svg`
  - `Figure_3_portscan_recall.png` and `.svg`
  - `Figure_4_shap_rank_share_comparison.png` and `.svg`
  - `Figure_5_experimental_workflow.png` and `.svg`

The new manuscript and figures were created without overwriting the E1-E30 reports, result files, or previous manuscript drafts.

## 2. Evidence used

Primary manuscript and claim sources:

- `reports/XAI_IDS_manuscript_complete_draft.md`
- `reports/E30_manuscript_revision.md`
- `reports/E30_claim_audit.md`
- `reports/E30_change_log.md`
- `reports/E29_SHAP_seedwise_similarity_report.md`
- `reports/E29_integrity_report.md`
- `reports/E27_reproduction_report.md`
- `reports/E28_reproduction_report.md`
- `reports/E24_execution_report.md`
- `reports/E25_execution_report.md`
- `reports/E10_literature_gap_report.md`

Numeric result sources:

- `results/E1/summary.csv`
- `results/E5/per_fold_summary.csv`
- `results/E7/fold_per_run.csv`
- `results/E8/per_run_fold.csv`
- `results/E18/shap_feature_importance_by_condition.csv`
- `results/E29/seedwise_similarity.csv`
- `results/E29/seedwise_share_comparison.csv`
- `results/E29/verification_vs_stored.csv`

## 3. Numeric checks

The following values were checked against the existing reports and CSV headers/records:

| Result | Manuscript value | Evidence status |
|---|---:|---|
| Raw rows inspected | 30,147,687 | Recorded in E30/E29 evidence |
| Exact duplicate rows | 5,789,190 | Recorded in E30 evidence |
| Controlled sample | 243,743 | Recorded in E30 and E1-E9 summaries |
| RF P2 ALL26 mean macro-F1 | 0.372 | E5 per-fold summary / E30 |
| RF P2 M4 mean macro-F1 | 0.879 | E5 per-fold summary / E30 |
| RF P2 M5_SRC mean macro-F1 | 0.910 | E7/E8 summary / E30 |
| LightGBM P2 M4 mean macro-F1 | 0.498 | E5 per-fold summary / E30 |
| LightGBM P2 M5_SRC mean macro-F1 | 0.908 | E8 summary / E30 |
| LightGBM P2 M5_DST mean macro-F1 | 0.482 | E8 summary / E30 |
| SHAP within-condition Kendall tau-b range | 0.743-0.973 | E29 `seedwise_similarity.csv` / E29 report |
| Same-seed protocol tau-b range | 0.78-0.97 | E29 report / E30 claim audit |
| LGBM M4 seed 0-1 TVD | 0.864692... | E29 `seedwise_share_comparison.csv` |
| LGBM M4 seed 1-2 TVD | 0.858547... | E29 `seedwise_share_comparison.csv` |
| LGBM M4 magnitude ratios | 212.899..., 92.911... | E29 `seedwise_share_comparison.csv` |

The manuscript preserves the scope of these values: P2 means are four eligible folds and five seeds where stated; SHAP values are stored-record re-analysis values; E24-E28 are four cell-level checks.

## 4. Figure checks

- Figures 1-3 use values already reported in E1/E5/E7/E8 summaries.
- Figure 4 reads the existing E29 share-comparison CSV and uses the existing E29 tau-b records; it does not calculate new SHAP values.
- Figure 5 is a schematic of the documented controlled workflow and contains no experimental result.
- PNG files are written at 320 DPI; SVG files are also provided.
- Figure titles, axes, legends, and labels are in English.
- No original XAI-IDS figure was copied.

## 5. Structural and claim checks

- Required sections are present: Title, Abstract, Keywords, Introduction, Related Work, Research Questions, Dataset and Audit, Materials and Methods, Experimental Results, Discussion, Threats to Validity, Conclusion, Declarations, and References.
- Tables 1-7 are numbered and have captions.
- Figures 1-5 are numbered and cited in the relevant sections.
- E0 is explicitly separated from controlled E1-E9.
- E29 is explicitly described as a stored-SHAP re-analysis with no retraining and no SHAP recomputation.
- The text does not claim proven data leakage, causality, temporal generalization, cross-network generalization, or universal novelty.
- The text states that E24-E28 validate four individual cells only.

## 6. Unresolved items

These are not fillable from the evidence record and require user, author, advisor, institutional, or venue decisions:

1. Author names, affiliations, corresponding author, and CRediT roles.
2. Target journal and its formatting, reference, table, and AI-use policy.
3. Funding and conflicts-of-interest statements.
4. Institutional ethics review or exemption, especially because inspected files contain IP addresses.
5. Raw/row-level/aggregated data-sharing scope.
6. Code license, repository URL, and archival DOI.
7. Whether and when to contact the XAI-IDS authors or data publisher.
8. Verification of the published Arreche et al. (2026) tables against the consulted arXiv text.
9. `ntop` access date.
10. Bibliographic completion of entries marked for venue-metadata verification, especially Layeghy and Sarhan entries.

No new model training, experiment, SHAP computation, external communication, data upload, or journal submission was performed.
