# Auditing Identifier-Like Features in an Explainable NIDS Pipeline: Controlled Ablation and Export-File Hold-Out Evaluation on RoEduNet-SIMARGL Data

*First draft (E10), 18 October 2026. Working-title alternative: "Network Intrusion Detection Under Export-File Distribution Shifts: Feature Ablation and SHAP-Based Analysis" (see `reports/E10_literature_gap_report.md` §8 for the rationale of the proposed title).*

*[AUTHOR VERIFICATION REQUIRED: author list, affiliations, target venue and its formatting/word limits.]*

---

## Abstract
Explainable machine-learning pipelines for network intrusion detection are typically evaluated on random train/test splits of benchmark datasets. We independently re-implemented and audited the published XAI-IDS pipeline (Arreche et al., 2024) on the RoEduNet-SIMARGL network-flow data it uses, and examined whether the counter- and time-like fields highlighted in that work (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP) and related identifier-like fields (FLOW_ID and the two port fields) carry signal that transfers across export files.

**Audit findings.**
- The pipeline's code uses the Kaggle "Simargl2022" files rather than the 2021 release described in the dataset paper.
- 5,789,190 rows are exact duplicates across or within export files.
- TOTAL_FLOWS_EXP equals FLOW_ID in all 30,147,687 rows.
- The reported precision, recall and F1 correspond to micro-averaged accuracy.
- Two scripts mislabel 17 of 27 feature columns.

**Experimental findings.** On a record-level de-duplicated 1% sample, with Random Forest and LightGBM under identical splits:
- Each counter/time field alone reached a macro-F1 of 0.88–0.91 under a random split. When an entire export file/period was held out, the same models performed no better than a class-prior baseline: identical to it in five of six folds (0.19–0.22 in the four eligible folds) and below it in the sixth.
- Removing the four fields changed random-split macro-F1 by at most 0.0014 (Random Forest; ≈0 for LightGBM). Under the file/period hold-out, it raised Random Forest's mean macro-F1 over four eligible folds from 0.372 to 0.880.
- Removing only the source-port field additionally raised LightGBM's mean from 0.498 to 0.908, and restored its PortScan recall from about 0.003 to about 1.0.
- Removing the destination port did not help and increased Normal false alarms.

**Explanation findings.** TreeSHAP attribution rankings were stable across seeds and similar between protocols even when performance differed strongly, and global attribution shares did not anticipate the effect of removing a feature group.

**Scope.** The findings are dataset- and protocol-specific; the file/period hold-out is not a validated temporal evaluation, and none of the results establishes data leakage or causation.

**Keywords:** network intrusion detection; explainable AI; SHAP; feature ablation; dataset auditing; evaluation protocol; NetFlow; reproducibility

*[AUTHOR VERIFICATION REQUIRED: a Turkish abstract ("Öz") is not included in this draft; add if required by the venue or institution.]*

---

## 1. Introduction and motivation
Machine-learning (ML) intrusion detectors often report near-perfect scores on public benchmark datasets. Recent work has shown that such scores can partly reflect properties of how datasets are produced rather than properties of attacks:
- metadata and other contaminant features can yield (near) perfect models (D'hooge et al., 2022a, 2022b);
- dataset design choices such as narrow attack time windows or near-duplicate flows can make individual features "highly dependent" and random splits leaky (Flood et al., 2024);
- spurious correlations and data snooping are common pitfalls in security ML (Arp et al., 2022).

Explainable AI (XAI) is frequently proposed to make NIDS decisions understandable. However, an explanation describes how a model uses its inputs; it does not by itself show whether the learned associations transfer beyond the evaluation setting (Warnecke et al., 2020).

XAI-IDS (Arreche et al., 2024) is a published, open-source framework that explains seven black-box models with SHAP and LIME on three datasets, including RoEduNet-SIMARGL2021 (Mihailescu et al., 2021). For this dataset, XAI-IDS lists FIRST_SWITCHED, TOTAL_FLOWS_EXP and LAST_SWITCHED among the top baseline features (taken from the K-best ranking of Mihailescu et al., 2021). One of its local explanations (Fig. 4 of Arreche et al., 2024) is accompanied by the authors' note that the model "wrongly learned from an unimportant feature" (TOTAL_FLOWS_EXP). To our knowledge, based on the full texts we examined, no controlled test of these fields has been reported for this dataset.

This paper audits the XAI-IDS pipeline on RoEduNet-SIMARGL data and uses the audited pipeline to test, under identical data and splits, what these fields and related identifier-like fields contribute under two evaluation protocols. We do not propose a new detection or explanation method. Our contribution is an audit and a set of controlled, reproducible experiments whose conclusions are limited to this dataset and protocol.

## 2. Related work
**Contaminant and metadata features.**
- D'hooge et al. (2022a) report that metadata features of NIDS datasets can produce (near) perfect models and should be removed. *[AUTHOR VERIFICATION REQUIRED: this statement is taken from the citation of that chapter in D'hooge et al. (2022b); the chapter's full text was not accessible in this review.]*
- D'hooge et al. (2022b) propose a classifier-agnostic "blind generalisation" test: per feature, a model trained on one attack class is evaluated on all classes. Using shallow random forests and logistic regression on NSL-KDD, UNSW-NB15 and four CIC datasets, they find non-metadata features that generalise "blindly" across attack classes, some of which alone exceed 90% balanced accuracy.
- Geirhos et al. (2020) describe the broader phenomenon as shortcut learning.

**Dataset design and auditing.**
- Engelen et al. (2021) re-processed CICIDS2017 and reconstructed or relabelled more than 20% of its traces.
- Flood et al. (2024) analyse seven benchmark NIDS datasets and identify six "data design smells". They show, for example, that in CIC-IDS2018 attacks reside in narrow time windows, which makes the Timestamp feature highly predictive without being connected to the attack mechanism. They also note that randomised splits with near-duplicate flows result in leakage.
- Kenyon et al. (2020) review whether public intrusion datasets are fit for purpose. *[full text not accessed]*

**NetFlow feature sets and generalisation.**
- Sarhan et al. (2021, 2022) propose standard NetFlow (nProbe) feature sets. As a pre-processing step, they drop flow identifiers, source/destination IP addresses and ports, and timestamps to avoid learning bias toward attacking and victim end nodes; the effect of this choice is not itself tested.
- Layeghy and Portmann (2023) evaluate NetFlow-based NIDS across datasets, observe large performance drops, and use SHAP to explain them.
- Outside the NIDS domain, Pendlebury et al. (2019) formalise spatial and temporal experimental bias in malware classification.
- Apruzzese et al. (2023) discuss the gap between laboratory results and operational value of ML for network intrusion detection.

**XAI for NIDS on RoEduNet-SIMARGL.**
- Besides XAI-IDS, Arreche and Abdallah (2025) compare white-box attribution methods for DNNs on the same dataset with a 70/30 split, using a feature table that includes the three fields.
- An ensemble-learning study on the same data (Ensemble-IDS, 2025) selects IPV4_SRC_ADDR, IPV4_DST_ADDR, FLOW_ID, TOTAL_FLOWS_EXP, ANALYSIS_TIMESTAMP and FIRST_SWITCHED among its top-10 features by information gain or ANOVA. *[AUTHOR VERIFICATION REQUIRED: author list of Ensemble-IDS 2025.]*

**Explanation evaluation.** Warnecke et al. (2020) define security-relevant criteria for explanation methods, including stability.

**Position of this work.** The concepts we use (contaminant features, ablation, non-random evaluation, SHAP) are established. In the sources we examined we did not find the specific combination studied here, applied to RoEduNet-SIMARGL data: a code-and-data audit of a published XAI pipeline, a controlled ablation of counter/time and port fields under an export-file hold-out, and a separation of source- and destination-port effects. Table R1 (`results/E10/literature_gap_matrix.md`) summarises the comparison.

## 3. Research questions and contributions
- **RQ1.** What do the counter/time-like fields (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID) and the port fields contribute to performance under identical data and splits, and does this contribution differ between a random split and an export-file/period hold-out?
- **RQ2.** Can the effects of the source-port and destination-port fields be separated?
- **RQ3.** To what extent do TreeSHAP attributions and their rank stability reflect the measured performance changes?
- **RQ4.** To what extent can the published XAI-IDS results be reproduced, and which data and code properties affect their interpretation?

**Contributions.**
1. **Audit.** An independent re-implementation and audit of the XAI-IDS pipeline for RoEduNet-SIMARGL data:
   - a dataset-version mismatch;
   - row-level duplicates across export files;
   - documented-vs-observed field semantics;
   - the definitions of the reported metrics;
   - code defects affecting feature naming and labels.
2. **Controlled ablation.** A controlled ablation of counter/time and port fields with Random Forest and LightGBM under identical data, splits and seeds, evaluated under a random split and an export-file/period hold-out, with per-seed and per-fold paired differences.
3. **Port separation.** A separation of source- and destination-port effects. In the sources we examined, these fields are usually removed jointly and a priori.
4. **SHAP comparison.** A comparison of TreeSHAP attributions, their stability, and the measured performance changes, including transparent reporting of one failed SHAP run.

## 4. Dataset and data preparation
### 4.1 Data source and version
- **Code and data used by XAI-IDS.** The XAI-IDS code (commit `2ba38d3`) reads 19 CSV files named `dos-*`, `normal-*` and `portscanning-*` (March 2022 captures). Its README links to the Kaggle dataset "Simargl2022" (h2020simargl; CC BY 4.0).
- **Dataset paper.** The paper (Mihailescu et al., 2021) describes the 2021 release: 44 features, about 12.2 million flows, four classes (normal, SYN scan, DoS RUDY, DoS Slowloris).
- **What the 19 files contain.** 30,147,687 rows, 3 classes (None/normal, Denial of Service, Port Scanning), and 29 features plus `ALERT` and `ANALYSIS_TIMESTAMP`. Six files additionally contain an `ANOMALY` column.
- **What XAI-IDS reports.** 31,433,875 records with 62.20% / 24.53% / 13.27% normal/DoS/PortScan. These values are reproduced exactly if the file `dos-03-17-2022-16-22-53.csv` (1,286,188 rows) is counted twice. We cannot determine why; the training code reads that file once.
- **Our usage.** We therefore refer to the data as "RoEduNet-SIMARGL (Kaggle Simargl2022 files)".

### 4.2 Duplicates and de-duplication
- **Detection method.** Each row's 31 common columns were hashed as raw text (64-bit). Duplicates were resolved by first occurrence in a fixed file/row order. No FLOW_ID mismatch was found among hash duplicates; the collision bound is ≈2.5·10⁻⁵.
- **What was found.** 5,789,190 exact duplicate rows:
  - 1,286,188 DoS rows of 17 March re-appear in the 18 March DoS file;
  - the 4,502,798 normal rows of 17 March re-appear across the two 18 March normal files;
  - 198 PortScan rows re-appear;
  - 6 rows are duplicated within one normal file.

  No other file pair overlaps. De-duplication leaves 24,358,497 rows, and the PortScan share changes from 13.83% to 17.12%.
- **Data used in our experiments.** We used a fixed, nested per-row Bernoulli sample. Each row received a uniform value from a per-file PCG64 stream (seed 20261018), and rows with value < 0.01 were kept; duplicate rows were then removed. This gives 243,743 rows (DoS 51,347; Normal 150,758; PortScan 41,638).
- **Why a sample.** Training on the full data was infeasible on the available hardware (8 GB RAM).

### 4.3 Field semantics
**TOTAL_FLOWS_EXP and FLOW_ID.**
- TOTAL_FLOWS_EXP equals FLOW_ID in 100% of the 30,147,687 rows.
- The value increases with time within a file (median within-file Spearman correlation with FIRST_SWITCHED: 0.999997).
- It behaves as an exporter serial counter, consistent with the documented meanings: "total number of exported flows" (RFC 3954; Claise, 2004) and "serial flow identifier" (nProbe).
- Because the two columns are identical, any condition containing one of them carries the information of both.

**FIRST_SWITCHED and LAST_SWITCHED.**
- *Documented meaning:* RFC 3954 and the nProbe documentation define these fields as system uptime in milliseconds.
- *Observed unit is seconds:* among 305,280 sampled flows lasting at least 2 s, FLOW_DURATION_MILLISECONDS matched (LAST − FIRST) × 1000 within 1 s in 100% of cases and (LAST − FIRST) in 0% of cases.
- *Values look like Unix epoch time:* interpreted as epoch seconds, they fall on the date in the file name for all attack files, and the daily minima of the DoS files differ by about 86,400 s.
- *Not validated as calendar time:* clock accuracy, time zone and exporter configuration are undocumented. We therefore never use these fields as calendar time.

**Label generation (descriptive).**
- Each file contains a single class.
- All DoS flows go from one source to one destination address, and all PortScan flows originate from one source address.
- Under the (unvalidated) epoch interpretation, attacks occur in fixed daily windows (about 09:00–12:00 UTC for DoS, about 08:20–10:55 UTC for PortScan).
- Normal traffic spans wider hours; 26.4% of sampled normal rows fall inside 08:20–12:00 UTC.

### 4.4 Features
**ALL26** contains 26 numeric features:
- the 15 K-best features of Mihailescu et al. (2021) used by XAI-IDS;
- FLOW_ID, L4_SRC_PORT, L4_DST_PORT;
- packet/byte counters.

PROTOCOL_MAP is omitted because the paper states it duplicates PROTOCOL. IP addresses are not used, as in XAI-IDS. Table 1 lists the derived feature sets.

**Table 1. Feature conditions** (`configs/e1.json`, `configs/e7.json`, `configs/e8.json`).
| Condition | Definition | # features |
|---|---|---|
| ALL26 | all numeric features | 26 |
| M3 | ALL26 − {FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP} | 23 |
| M4 | M3 − FLOW_ID | 22 |
| M5_SRC | M4 − L4_SRC_PORT | 21 |
| M5_DST | M4 − L4_DST_PORT | 21 |
| M6 | M4 − both ports | 20 |
| THREE / FOUR / FS | only the three fields / the three fields + FLOW_ID / only FIRST_SWITCHED | 3 / 4 / 1 |

## 5. Experimental design and evaluation protocols
**Models.**
- Random Forest (Breiman, 2001) with the XAI-IDS code settings: 50 trees, maximum depth 10, minimum split 2.
- LightGBM (Ke et al., 2017) with default settings.
- A class-prior baseline fitted on the natural training distribution.

No hyperparameters were tuned, and no test data were used for training, tuning, model selection or early stopping.

**Pre-processing.** MinMax scaling and random oversampling of the minority classes were fitted on training data only. Test sets keep their natural class distribution. Automated assertions in every run check that train and test rows are disjoint, that the scaler was fitted on training data, and that the test distribution is unchanged.

**Protocol P1 (random split).** A stratified 70/30 split per seed (seeds 0–4), shared by all feature conditions.

**Protocol P2 (export-file/period hold-out).**
- *Folds:* each fold holds out all files whose name carries one day (6 folds); all other days form the training set.
- *Why "period" and not "day":* some normal files also contain flows from the previous day, so the groups are export files/periods rather than calendar days.
- *Why this is not temporal generalisation:* the file timestamps are not validated as calendar time, and training also includes later periods.
- *Eligibility:* a fold enters the main summary only if every class has at least 100 test rows. This holds for 15, 16, 19 and 20 March. The 17 March fold (2 PortScan rows) and the 18 March fold (no PortScan) are reported separately.
- *Undefined metrics:* metrics of classes absent from a test fold are reported as not available (NA), never as zero.
- *Seeds:* folds are deterministic; seeds 0–4 vary only model and oversampling randomness.

**Metrics.**
- Accuracy, macro-F1, multiclass MCC, balanced accuracy, and per-class precision and recall. Under P2, macro-F1 and balanced accuracy are computed over the classes present in the fold.
- Normal false-alarm rate = 1 − recall(Normal).
- Differences between conditions are paired by seed (and fold), and reported with their per-seed signs and ranges, not only means.

**Explanations.**
- *Method:* TreeSHAP with interventional feature perturbation (Lundberg et al., 2020), SHAP 0.51.0. RF outputs are probabilities; LightGBM outputs are raw log-odds margins, so attribution magnitudes are not compared across models.
- *Rows:* 300 explained rows per class, drawn from the test set (900 rows; 267 and 272 rows for random-split seeds 1 and 2, so that no model explains its own training rows). The background is 200 natural training rows. Explained and background rows are identical across feature conditions.
- *Measures:* global importance (mean |SHAP| over rows and classes), shares of the total, summed group attributions, and Kendall τ_b, Spearman ρ and top-5 overlap between importance vectors.
- *Scope:* random split and fold 19 March. This fold was chosen because, among the eligible folds, it has the largest minimum class count (4,728); it was not chosen by performance.

**Reproducibility.** All experiments were re-implemented in Python 3.12 (scikit-learn 1.8.0, LightGBM 4.6.0, imbalanced-learn 0.14.1). The authors' original scripts were **not executed**. Code, configurations, per-run results and SHA-256 integrity records are in the project repository. *[AUTHOR VERIFICATION REQUIRED: public repository URL and archival DOI.]*

## 6. Results
### 6.1 Reproduction of the published baseline (RQ4)
**What XAI-IDS reports (Table 6).** For RoEduNet-SIMARGL with the top-15 features, XAI-IDS reports 0.99 for Random Forest and DNN, and Acc 0.69 / F1 0.55 / MCC 0.32 / AUC 0.51 for LightGBM.

**These are not standard metrics.** The XAI-IDS scripts sum one-vs-rest TP/FP/FN/TN over classes before applying binary formulas. As a result:
- precision = recall = F1 = micro-averaged accuracy;
- "Acc" = 1 − 2(1 − accuracy)/3.

This relation is consistent with the published LightGBM row (1 − 2·0.45/3 = 0.70 vs. the reported 0.69).

**Our reproduction (pipeline order of the code, 1% sample).**
- Using the same formulas, we reproduced the reported 0.99 for Random Forest (pooled F1 0.9980 ± 0.0002) and for DNN (pooled F1 0.9855 ± 0.0007; MCC 0.978).
- We could **not** reproduce the LightGBM result: pooled F1 was 0.9990 ± 0.0008 with the published top-15 feature list.
- With the 12-feature structure suggested by the published LightGBM SHAP figure, pooled F1 was 0.85 ± 0.11.

**Code-audit findings.** The following affect the interpretation of published figures:
- *Mislabelled features:* a positional column rename after `read_csv(usecols=…)` mislabels 17 of 27 features in `RF_all_final.py` and `DNN_all_final.py`.
- *Misaligned one-hot encoding:* the PROTOCOL_MAP one-hot columns are joined on a shuffled index, so they agree with a row's own protocol in only about 28% of rows in a simulation.
- *Non-runnable script:* `DNN_final.py` raises a KeyError as published.
- *Inconsistent label mapping:* the DNN maps predictions with the test set's label order.
- *Oversampled test sets:* test sets are oversampled before evaluation.

We cannot determine which code version produced each published figure.

### 6.2 Random split (P1; RQ1)
Table 2 reports macro-F1 (mean ± 95% CI over five seeds, `results/E1/summary_tables.md`).

**Table 2. Random split, macro-F1.**
| Condition | Random Forest | LightGBM |
|---|---|---|
| ALL26 | 0.9991 ± 0.0002 | 0.9997 ± 0.0001 |
| M3 (− three fields; FLOW_ID kept) | 0.9978 ± 0.0001 | 0.9997 ± 0.0001 |
| M4 (− four fields) | 0.9977 ± 0.0001 | 0.9995 ± 0.0001 |
| THREE | 0.9100 ± 0.0004 | 0.8932 ± 0.0018 |
| TOTAL_FLOWS_EXP only | 0.9093 ± 0.0004 | 0.8849 ± 0.0049 |
| FIRST_SWITCHED only | 0.9091 ± 0.0003 | 0.8844 ± 0.0022 |
| LAST_SWITCHED only | 0.9088 ± 0.0003 | 0.8842 ± 0.0042 |
| FLOW_DURATION_MILLISECONDS only (control) | 0.7492 ± 0.0011 | 0.7468 ± 0.0014 |
| Random-noise feature (control) | 0.2988 ± 0.0124 | 0.2995 ± 0.0039 |
| Class-prior baseline | 0.2548 | — |

- **Single fields are strong under P1.** Each counter/time field alone exceeded the strongest single K-best traffic feature (flow duration) by about 0.14–0.16 macro-F1. The fields largely duplicate each other's information; FLOW_ID and TOTAL_FLOWS_EXP gave identical results in every seed, as expected from their identity.
- **Removing the four fields barely matters under P1.** For RF the change was +0.0014 ± 0.0003 (5/5 seeds); for LightGBM it was ≈0.
- **Error pattern of single-field models.** In an exploratory analysis of one model (RF, FIRST_SWITCHED only, seed 0), all 5,890 Normal→DoS errors fell inside the raw-value intervals of training DoS rows of the same file-day. Normal recall was 0.319 inside these intervals and 0.990 outside.

### 6.3 Export-file/period hold-out (P2; RQ1)
Table 3 reports macro-F1 over present classes, per eligible fold (mean over five seeds), from `results/E5/summary_tables.md`, `results/E7/summary_tables.md` and `results/E8/summary_tables.md`.

**Table 3. File/period hold-out, macro-F1 per eligible fold.**
| Model | Condition | 15 Mar | 16 Mar | 19 Mar | 20 Mar | Mean of 4 |
|---|---|---|---|---|---|---|
| RF | ALL26 | 0.2021 | 0.2075 | 0.6257 | 0.4524 | 0.372 |
| RF | M3 | 0.2033 | 0.6621 | 0.8630 | 0.8178 | 0.637 |
| RF | M4 | 0.6598 | 0.9934 | 0.8681 | 0.9967 | 0.880 |
| RF | M5_SRC | 0.6592 | 0.9934 | 0.9938 | 0.9925 | 0.910 |
| RF | M5_DST | 0.6591 | 0.8692 | 0.8645 | 0.9927 | 0.846 |
| RF | M6 | 0.6585 | 0.9410 | 0.9901 | 0.9885 | 0.895 |
| LightGBM | ALL26 | 0.2021 | 0.2075 | 0.6257 | 0.6252 | 0.415 |
| LightGBM | M3 | 0.2021 | 0.2075 | 0.6257 | 0.6249 | 0.415 |
| LightGBM | M4 | 0.2067 | 0.5317 | 0.6256 | 0.6277 | 0.498 |
| LightGBM | M5_SRC | 0.6591 | 0.9882 | 0.9938 | 0.9925 | 0.908 |
| LightGBM | M5_DST | 0.2017 | 0.4832 | 0.6222 | 0.6211 | 0.482 |
| LightGBM | M6 | 0.6585 | 0.9410 | 0.9901 | 0.9885 | 0.895 |
| both | THREE and FIRST_SWITCHED only | 0.2021 | 0.2075 | 0.2181 | 0.1937 | 0.205 |
| — | class-prior baseline | 0.2021 | 0.2075 | 0.2181 | 0.1937 | 0.205 |

**Counter/time fields do not transfer.** For both models, THREE and FIRST_SWITCHED predicted a single class (Normal) for every test row in the four eligible folds and in the 18 March fold, giving results identical to the class-prior baseline. In the 17 March fold their predictions were not single-class, but macro-F1 (0.18–0.23) was below the class-prior baseline (0.29). The result is consistent with the observation that FLOW_ID ranges of different export periods do not overlap after de-duplication, so held-out values lie outside the training range. This explanation was not tested directly.

**Ablation helps under P2, especially for RF.**
- Removing the three fields while keeping FLOW_ID (M3) improved RF substantially in three of four folds (16, 19 and 20 March; +0.001 in 15 March) but did not change LightGBM. FLOW_ID carries the same counter information as TOTAL_FLOWS_EXP.
- Removing all four (M4) improved RF in all four eligible folds (5/5 seeds each).

**Effect of the source port.** Removing L4_SRC_PORT in addition (M5_SRC):
- raised LightGBM's macro-F1 in every eligible fold (+0.37 to +0.46);
- restored LightGBM's PortScan recall from 0.006 / 0.001 / 0.001 / 0.004 to 0.9998 / 0.9999 / 0.9994 / 1.0000;
- raised RF's PortScan recall in the 19 March fold from 0.511 to 0.999.

**Effect of the destination port.** Removing L4_DST_PORT alone (M5_DST) gave no improvement in either model. For RF in 16 March it lowered PortScan recall to 0.806, with seed range 0.46–1.00.

**Non-eligible folds (reported separately).**
- 18 March: PortScan is absent; its metrics are NA, and macro-F1 is computed over two classes only.
- 17 March: only two PortScan rows; their recall values are not reliable estimates.

### 6.4 Separate port effects (RQ2)
Table 4 compares the port conditions (`results/E8/summary_tables.md`).

**Table 4. Port conditions relative to M4.**
| Condition | Random-split macro-F1, RF / LGBM (mean of 5 seeds) | File-out mean macro-F1, RF / LGBM | Normal false-alarm rate (file-out mean), RF / LGBM |
|---|---|---|---|
| M4 | 0.9977 / 0.9995 | 0.880 / 0.498 | 0.0032 / 0.0005 |
| M5_SRC | 0.9958 / 0.9958 | 0.910 / 0.908 | 0.0066 / 0.0067 |
| M5_DST | 0.9936 / 0.9953 | 0.846 / 0.482 | 0.0111 / 0.0085 |
| M6 | 0.9916 / 0.9916 | 0.895 / 0.895 | 0.0145 / 0.0146 |

**Under P1, both ports help slightly.** Removing either port lowered macro-F1 in 5/5 seeds; attack recall stayed ≥0.999. The two removals produced complementary error types (confusion matrices summed over five seeds):
- removing the source port raised Normal→PortScan errors (RF 618→1,208; LightGBM 85→1,208);
- removing the destination port raised Normal→DoS errors (RF 38→1,478; LightGBM 16→1,487);
- removing both produced both error types.

**Under P2, the ports behave differently.**
- The source port was associated with the LightGBM PortScan failure.
- The destination port remained associated with lower Normal false alarms. M5_SRC therefore outperformed M6 (0.910/0.908 vs. 0.895), mainly through a lower Normal false-alarm rate.

## 7. Error analysis
These analyses re-fitted the stored seed-0 models with identical code. All 16 re-fitted models reproduced the stored confusion matrices exactly.

**LightGBM and PortScan (M4, P2).**
- *Model fit:* training accuracy was ≥0.997 for every class.
- *Test rows resemble PortScan, not Normal:* in 19 and 20 March, held-out PortScan flows had the same median TCP_FLAGS (22), TCP_WIN_MAX_IN (1024) and IN_BYTES (44) as training PortScan, and differed from training Normal. Despite this, the model assigned them P(Normal) ≈ 0.98–0.999.
- *Recall by boosting iteration:* this was computed only as a diagnostic; no iteration count was selected, and the default of 100 was kept. Held-out PortScan recall was 0.38–0.87 within the first 25 boosting iterations and about 0.001 at iteration 100.
- *Source-port shift:* the largest class-conditional train–test shift for PortScan in every fold was in L4_SRC_PORT (two-sample KS 0.50–0.58).
- *Interpretation:* these observations are consistent with, but do not prove, an over-fit of the default LightGBM configuration to period-specific details such as source-port ranges.

**Random Forest and DoS in the 15 March fold.**
- All 516 DoS test rows were assigned to Normal, with P(Normal) = 1.0.
- Their profile is disjoint from DoS in the other eligible periods: KS = 1.0 on six features, including TCP_FLAGS (median 31 vs. 2), OUT_PKTS (4 vs. 0) and TCP_WIN_MAX_OUT (27,960 vs. 0). This suggests completed TCP sessions rather than unanswered SYN flows.
- No training DoS has this profile, and the error persisted in every feature condition.

## 8. SHAP analyses (RQ3)
**Four fields and ports (ALL26 vs. M4; three seeds).**
- *Group share of the four fields:* 0.132–0.154 of total mean |SHAP| in ALL26 models. The share was similar under P1 and P2 (RF 0.145 vs. 0.154; LightGBM 0.153 vs. 0.132). The group share exceeded that of any individual member, consistent with attribution being split among correlated fields.
- *Shares do not predict removal effects:* removing the group changed RF macro-F1 by +0.0014 under P1 but raised it from 0.626 to 0.868 in fold 19 March.
- *Rankings stay similar while performance differs:* rankings were stable across seeds (Kendall τ_b 0.80–0.95) and similar between P1 and P2 (τ_b 0.84–0.89). Performance in fold 19 March was much lower for ALL26.
- *Port group share:* the port group received 0.16–0.27 of the attribution in LightGBM.
- *Model dependence:* RF and LightGBM rankings agreed only moderately (τ_b 0.53–0.62).

**Source-port removal (M5_SRC vs. M4).**
- *RF:* the share of L4_SRC_PORT (0.031 under P1; 0.097 in fold 19 March) was redistributed mainly to TCP window features; rankings of the 21 common features changed little (τ_b 0.93–0.96).
- *LightGBM, fold 19 March:* the M4 explanation was concentrated on two features (flow duration 0.807, L4_SRC_PORT 0.184; all others ≤0.004). The M5_SRC explanation was spread over TCP window features, L4_DST_PORT and IN_BYTES, resembling its random-split explanation.
- *P1–P2 agreement after removal:* agreement increased after removing the source port (RF τ_b 0.849→0.912; LightGBM 0.867→0.922).
- *Rank measures can hide concentration:* the M4–M5_SRC rank agreement for LightGBM in fold 19 March was τ_b = 0.824 despite the very different shares, so ranks must be read together with shares.

**Failed run.**
- *What failed:* the SHAP run for LightGBM, fold 19 March, seed 1, failed SHAP's additivity check in the main run.
- *Diagnostic re-computations:* two re-computations in a separate process showed no additivity violation with the check disabled (0 of 2,700 cells beyond tolerance; maximum difference 2·10⁻⁷) and no error with the check enabled.
- *Unexplained and excluded:* the cause of the original error is undetermined. Per protocol, the diagnostic values are **not** included, and LightGBM results for that fold rest on seeds 0 and 2.

**Interpretation.** SHAP describes how each model uses its inputs. The co-occurrence of concentrated attributions with poor transfer is an association, not evidence that a feature caused the performance difference.

## 9. Discussion
**RQ1.** The counter/time fields carry strong signal under a random split. That signal did not transfer to held-out export files/periods, where models using only these fields performed no better than a class-prior baseline. This pattern is consistent with the data-generation process documented above:
- attacks in fixed daily windows;
- single-class files;
- a monotone exporter counter.

The pattern mirrors the Timestamp smell reported for CIC-IDS2018 (Flood et al., 2024). It is compatible with the notion of a dataset-specific shortcut (Arp et al., 2022; Geirhos et al., 2020). Our experiments, however, do not isolate a mechanism and do not establish leakage. The fields are legitimate exporter outputs; what they encode in this dataset is the collection schedule.

**RQ2.** The two port fields play different roles:
- Removing the source port was associated with large file-out gains for LightGBM. This is consistent with the source-port shift observed for PortScan.
- The destination port contributed to separating Normal from DoS under both protocols. It is a semantically meaningful service indicator.

This nuance is lost when both ports are removed a priori, as in common NetFlow pre-processing (Sarhan et al., 2021, 2022).

**RQ3.** Global SHAP shares and rank stability were poor indicators of how much performance would change when a feature group was removed or when the evaluation protocol changed. Explanations were stable, but stability is not evidence of transfer.

**RQ4.** The published metrics are reproducible only under their non-standard definitions. Several code and data properties complicate the interpretation of the published feature rankings. These findings stem from a code audit and an independent re-implementation; they are not results obtained by running the authors' scripts.

## 10. Threats to validity and limitations
**Internal validity.**
- *Sample size and hyperparameters:* a 1% record-level de-duplicated sample; default hyperparameters (no tuning).
- *DNN:* not included beyond reproduction (E0).
- *Unresolved reproduction gap:* the LightGBM reproduction discrepancy is unresolved.
- *SHAP:* one SHAP run failed for an undetermined reason. The explanation sample is class-balanced, and the background has 200 rows; neither choice was varied.

**Construct validity.**
- *The hold-out is not temporal:* the file/period hold-out is not a validated temporal evaluation. The groups are export files whose contents can span adjacent days, and the time-field semantics are unvalidated.
- *Macro-F1 is fold-specific:* under P2 it is computed over the classes present in each fold. Class proportions vary strongly between folds.

**External validity.**
- *Coverage:* one dataset and two model families.
- *Eligible folds:* only four folds have all classes with at least 100 test rows; PortScan is nearly absent on 17–18 March.
- *SHAP scope:* SHAP results cover one fold.

**Conclusion validity.**
- *Uncertainty source:* folds are deterministic, so seed variability under P2 is small and the dominant uncertainty is between folds. Confidence intervals over four folds were not computed.

**Scope of claims.** No result is presented as evidence of data leakage or causation.

## 11. Conclusion and future work
**Conclusion.** On RoEduNet-SIMARGL (Kaggle Simargl2022 files), counter/time-like fields and the source-port field provided performance under a random split that did not carry over to held-out export files/periods. Removing them, while keeping the destination port, yielded the best file-out results for both models in our setting. An audit of the published XAI-IDS pipeline showed that its metrics, data version and some feature labels require care when its results are compared or reused.

**Future work.**
- validating the time-field semantics to enable a temporal evaluation;
- extending the analysis to the full data and other datasets;
- tuning models with group-aware validation that does not touch test data;
- testing alternative explanation settings (background size, natural-distribution samples, group-Shapley values);
- a broader literature check of RoEduNet-SIMARGL studies and of the DIMVA 2022 chapter.

## References
*(Only sources verified in `results/E10/literature_sources_E10.md`. Author–year style.)*

- Apruzzese, G., Laskov, P., & Schneider, J. (2023). SoK: Pragmatic assessment of machine learning for network intrusion detection. In *2023 IEEE 8th European Symposium on Security and Privacy (EuroS&P)* (pp. 592–614). https://doi.org/10.1109/EuroSP57164.2023.00042
- Arp, D., Quiring, E., Pendlebury, F., Warnecke, A., Pierazzi, F., Wressnegger, C., Cavallaro, L., & Rieck, K. (2022). Dos and don'ts of machine learning in computer security. In *Proceedings of the 31st USENIX Security Symposium*. arXiv:2010.09470. *[AUTHOR VERIFICATION REQUIRED: USENIX page numbers.]*
- Arreche, O., & Abdallah, M. (2025). A comparative analysis of DNN-based white-box explainable AI methods in network security. *EURASIP Journal on Information Security*, 2025, 16. https://doi.org/10.1186/s13635-025-00201-x
- Arreche, O., Guntur, T., & Abdallah, M. (2024). XAI-IDS: Toward proposing an explainable artificial intelligence framework for enhancing network intrusion detection systems. *Applied Sciences*, 14(10), 4170. https://doi.org/10.3390/app14104170
- Breiman, L. (2001). Random forests. *Machine Learning*, 45, 5–32. https://doi.org/10.1023/A:1010933404324
- Claise, B. (Ed.). (2004). *Cisco Systems NetFlow Services Export Version 9* (RFC 3954). https://doi.org/10.17487/RFC3954
- D'hooge, L., Verkerken, M., Volckaert, B., Wauters, T., & De Turck, F. (2022a). Establishing the contaminating effect of metadata feature inclusion in machine-learned network intrusion detection models. In *DIMVA 2022*, LNCS (pp. 23–41). https://doi.org/10.1007/978-3-031-09484-2_2
- D'hooge, L., Verkerken, M., Wauters, T., Volckaert, B., & De Turck, F. (2022b). Discovering non-metadata contaminant features in intrusion detection datasets. In *2022 19th Annual International Conference on Privacy, Security & Trust (PST)* (pp. 1–11). https://doi.org/10.1109/PST55820.2022.9851974
- Engelen, G., Rimmer, V., & Joosen, W. (2021). Troubleshooting an intrusion detection dataset: The CICIDS2017 case study. In *2021 IEEE Security and Privacy Workshops (SPW)* (pp. 7–12). https://doi.org/10.1109/SPW53761.2021.00009
- Ensemble-IDS (2025). Ensemble-IDS: An ensemble learning framework for enhancing AI-based network intrusion detection tasks. *Applied Sciences*, 15(19), 10579. https://doi.org/10.3390/app151910579 *[AUTHOR VERIFICATION REQUIRED: authors.]*
- Flood, R., Engelen, G., Aspinall, D., & Desmet, L. (2024). Bad design smells in benchmark NIDS datasets. In *2024 IEEE 9th European Symposium on Security and Privacy (EuroS&P)* (pp. 658–675). https://doi.org/10.1109/EuroSP60621.2024.00042
- Geirhos, R., Jacobsen, J.-H., Michaelis, C., Zemel, R., Brendel, W., Bethge, M., & Wichmann, F. A. (2020). Shortcut learning in deep neural networks. *Nature Machine Intelligence*, 2, 665–673. https://doi.org/10.1038/s42256-020-00257-z
- Ke, G., et al. (2017). LightGBM: A highly efficient gradient boosting decision tree. In *Advances in Neural Information Processing Systems 30 (NeurIPS 2017)*. *[AUTHOR VERIFICATION REQUIRED: full author list and pages.]*
- Kenyon, A., Deka, L., & Elizondo, D. (2020). Are public intrusion datasets fit for purpose characterising the state of the art in intrusion event datasets. *Computers & Security*, 99, 102022. https://doi.org/10.1016/j.cose.2020.102022
- Layeghy, S., & Portmann, M. (2023). Explainable cross-domain evaluation of ML-based network intrusion detection systems. *Computers and Electrical Engineering*, 108, 108692. https://doi.org/10.1016/j.compeleceng.2023.108692
- Lundberg, S. M., Erion, G., Chen, H., DeGrave, A., Prutkin, J. M., Nair, B., Katz, R., Himmelfarb, J., Bansal, N., & Lee, S.-I. (2020). From local explanations to global understanding with explainable AI for trees. *Nature Machine Intelligence*, 2, 56–67. https://doi.org/10.1038/s42256-019-0138-9
- Mihailescu, M.-E., Mihai, D., Carabas, M., Komisarek, M., Pawlicki, M., Hołubowicz, W., & Kozik, R. (2021). The proposition and evaluation of the RoEduNet-SIMARGL2021 network intrusion detection dataset. *Sensors*, 21(13), 4319. https://doi.org/10.3390/s21134319
- ntop. (n.d.). *nProbe flow information elements*. https://www.ntop.org/guides/nprobe/flow_information_elements.html *[AUTHOR VERIFICATION REQUIRED: access date / version.]*
- Pendlebury, F., Pierazzi, F., Jordaney, R., Kinder, J., & Cavallaro, L. (2019). TESSERACT: Eliminating experimental bias in malware classification across space and time. In *Proceedings of the 28th USENIX Security Symposium*. arXiv:1807.07838. *[AUTHOR VERIFICATION REQUIRED: page numbers.]*
- Sarhan, M., Layeghy, S., & Portmann, M. (2021). Towards a standard feature set for network intrusion detection system datasets. *Mobile Networks and Applications*, 27, 357–370. https://doi.org/10.1007/s11036-021-01843-0
- Sarhan, M., Layeghy, S., & Portmann, M. (2022). Evaluating standard feature sets towards increased generalisability and explainability of ML-based network intrusion detection. *Big Data Research*, 30, 100359. https://doi.org/10.1016/j.bdr.2022.100359
- Warnecke, A., Arp, D., Wressnegger, C., & Rieck, K. (2020). Evaluating explanation methods for deep learning in security. In *2020 IEEE European Symposium on Security and Privacy (EuroS&P)* (pp. 158–174). https://doi.org/10.1109/EuroSP48549.2020.00018

*Software/data:* XAI_NIDS repository, https://github.com/ogarreche/XAI_NIDS (commit 2ba38d3); Kaggle "Simargl2022", https://www.kaggle.com/datasets/h2020simargl/simargl2022 (CC BY 4.0); SHAP 0.51.0; scikit-learn 1.8.0; LightGBM 4.6.0. *[AUTHOR VERIFICATION REQUIRED: software citation format required by the venue.]*
