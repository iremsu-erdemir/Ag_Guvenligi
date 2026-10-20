# Auditing Identifier-Like Features in an Explainable Network Intrusion Detection Pipeline

*[WORKING TITLE — not final; alternatives are listed in `reports/E13_remaining_issues.md`]*

*Revised draft (E30), 19 October 2026. Supersedes `reports/E20_manuscript_revision.md`, which is kept unchanged. E30 only adds seed-wise SHAP rank and share comparisons from a re-analysis of the stored SHAP records (E29) and narrows the related wording (Abstract, Section 5.2, Section 8, Section 9, Section 10, Türkçe Özet); see `reports/E30_change_log.md`. No experiment was re-run, no model was trained, no SHAP value was recomputed, and no previously reported number was changed.*

*Authors: [AUTHOR NAMES] · Affiliations: [AFFILIATIONS] · Corresponding author: [EMAIL] · Target venue: [TARGET JOURNAL/CONFERENCE] · Code and data records: [REPOSITORY URL] / [ARCHIVAL DOI]*

---

## Abstract
Explainable machine-learning pipelines for network intrusion detection are usually evaluated on random train/test splits of benchmark datasets. We audit the published XAI-IDS pipeline (Arreche et al., 2024) and the RoEduNet-SIMARGL network-flow data it uses, and test the audit's main concern with controlled experiments.

**(A) An independent audit of the code and data (main contribution).**
- The files read by the code are distributed on Kaggle as "Simargl2022". The Kaggle page describes the data as having 44 features and asks users to cite the 2021 dataset paper (Mihailescu et al., 2021), which XAI-IDS cites. The files themselves contain March 2022 captures, three classes and 31 common columns, which does not match that description (44 features, four classes). A dataset survey attributes Simargl2022 to a later paper (Komisarek et al., 2022; Goldschmidt & Chudá, 2025), which we could not read in full.
- 5,789,190 rows are exact duplicates across or within export files.
- TOTAL_FLOWS_EXP equals FLOW_ID in all 30,147,687 rows.
- The reported precision, recall and F1 equal micro-averaged accuracy.
- Two scripts mislabel 17 of 27 feature columns.
- A re-implementation that follows the scripts' order of operations (scaling on the full sample, oversampling of the test sets, pooled metrics; 1% sample without record-level de-duplication) reproduced the published Random Forest and DNN accuracy/F1 figures, but not the published LightGBM top-15 result. These figures are not comparable with the controlled experiments below.

**Experiments derived from the audit: (B) a controlled ablation and (C) an export-file/period hold-out evaluation.** These were run with Random Forest and LightGBM under identical data and splits, on a record-level de-duplicated 1% sample, with scaling and oversampling fitted on training data only and natural test distributions.
- Each counter- or time-like field (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP) alone reached a macro-F1 of 0.88–0.91 under a random split. When an entire export file/period was held out, models using the three fields together or FIRST_SWITCHED alone were no better than a class-prior baseline; the other two fields were not tested alone under the hold-out.
- Removing the three fields together with FLOW_ID changed random-split macro-F1 by at most 0.0014. Under the hold-out, it raised Random Forest's mean macro-F1 over four eligible folds from 0.372 to 0.879.
- Additionally removing only the source-port field raised LightGBM's four-fold mean from 0.498 to 0.908 and its PortScan recall from about 0.003 to about 1.0.
- Removing only the destination port did not help and increased Normal false alarms.

**Explanations.** In the analysed SHAP records (random split and one hold-out fold, three seeds), TreeSHAP attribution rankings were largely similar between seeds (pairwise Kendall τ_b 0.74–0.97) and between protocols for the same seed (0.78–0.97), also where performance differed strongly. Similar rankings did not imply similar attribution shares: for one LightGBM model, shares and total attribution magnitudes differed strongly between seeds. In the one hold-out fold examined, global attribution shares did not anticipate the effect of removing a feature group.

**Scope.** All findings are specific to this dataset version and experimental setup (a 1% sample, two untuned model families, four eligible hold-out folds). The hold-out stays within one dataset and is neither a temporal nor a cross-network evaluation. No result establishes data leakage or causation.

**Keywords:** network intrusion detection; explainable AI; SHAP; feature ablation; dataset auditing; evaluation protocol; NetFlow; reproducibility

---

## 1. Introduction
Machine-learning (ML) intrusion detectors often report near-perfect scores on public benchmark datasets. A growing body of work shows that such scores can partly reflect how a dataset was produced rather than what distinguishes attacks:
- A single metadata feature, the destination port, can separate ten benchmark datasets with 70–100% accuracy. This makes it "a prime target for shortcut learning" whose relationship to the label is "only meaningful within the dataset" (D'hooge et al., 2022a, p. 23).
- Non-metadata features can behave similarly (D'hooge et al., 2022b), and many datasets are separable with a single comparison per feature (D'hooge et al., 2023a).
- Dataset design choices, such as attacks confined to narrow time windows or near-duplicate flows, can make features "highly dependent" and random splits leaky (Flood et al., 2024).
- Spurious correlations and data snooping are recognised pitfalls of ML in security (Arp et al., 2022).

Explainable AI (XAI) is often proposed to make intrusion-detection decisions understandable. An explanation, however, describes how a model uses its inputs; it does not by itself show whether the learned associations transfer beyond the evaluation setting (Warnecke et al., 2020).

XAI-IDS (Arreche et al., 2024) is a published, open-source framework that explains seven black-box models with SHAP and LIME on three datasets, including RoEduNet-SIMARGL2021 (Mihailescu et al., 2021). The same group has continued to work with this dataset (Arreche et al., 2024b; Arreche & Abdallah, 2025; Bibers et al., 2025; Arreche et al., 2026).

For this dataset, XAI-IDS lists FIRST_SWITCHED, TOTAL_FLOWS_EXP and LAST_SWITCHED among the top baseline features. The explanation text inside one of its figures (Fig. 4) states that the model "wrongly learned from an unimportant feature" (TOTAL_FLOWS_EXP). In the arXiv version (arXiv:2410.10050) of a later XAI-based feature-selection study (Arreche et al., 2026), several attribution methods rank L4_SRC_PORT and FLOW_ID among the top five features for this dataset; we did not read the published version. [AUTHOR VERIFICATION REQUIRED: confirm these tables are unchanged in the published version.]

In the sources we examined (Section 2), we did not find a study that removes these fields and tests the effect on held-out export files of this dataset.

Our main contribution is an independent audit of the published pipeline and its data; the controlled experiments test a concern raised by the audit. We do not propose a new detection or explanation method, and our conclusions are limited to this dataset version and protocol.

## 2. Related work
**Shortcut, metadata and contaminant features.**
- D'hooge et al. (2022a) show that the destination port, used as the only predictor, separates ten datasets (the CIC collection, UNSW-NB15, CIDDS, CTU-13, NSL-KDD, ISCX-IDS2012) with 70–100% accuracy on class-balanced test sets. They recommend excluding it and other metadata features. They also report that timestamp-type metadata fields used as single predictors reach about 70% to above 85% accuracy because the models learn the time frames of the attacks (p. 37). *(Accepted manuscript consulted via the institutional repository; page numbers follow its printed pagination.)*
- D'hooge et al. (2022b) propose a "blind generalisation" test. Per feature, a model trained on one attack class is evaluated on all classes; using shallow random forests and logistic regression, they find non-metadata contaminant features in six datasets.
- D'hooge et al. (2023a) obtain excellent results on most of 17 traffic and malware datasets with a single comparison per feature.
- The broader phenomenon is known as shortcut learning (Geirhos et al., 2020).

**Dataset design and auditing.**
- Engelen et al. (2021) re-processed CICIDS2017 and reconstructed or relabelled more than 20% of its traces.
- Flood et al. (2024) identify six "data design smells" in seven benchmark datasets. In CIC-IDS2018, for example, attacks occur in narrow time windows, which makes the Timestamp feature highly predictive without any link to the attack mechanism. They also note that randomised splits with near-duplicate flows leak.
- Goldschmidt and Chudá (2025) survey NIDS datasets and list Simargl2022 as an nProbe/NetFlow v9 dataset collected in an academic network, citing Komisarek et al. (2022) (arXiv version of the survey read).

**Feature removal and generalisation.**
- *Ports and identifiers removed a priori:* standard NetFlow feature sets are usually used after dropping flow identifiers, IP addresses, ports and timestamps (Sarhan et al., 2021, 2022). Cantone et al. (2024) remove the source port, source and destination IPs, flow ID and protocol as flow identifiers, and the timestamp, but keep the destination port. We did not find a controlled test of these choices in the pre-processing sections of these papers (arXiv versions read).
- *Weak transfer across datasets:* performance often drops substantially across datasets (Layeghy & Portmann, 2023; D'hooge et al., 2023b; Cantone et al., 2024, abstract of the arXiv version).
- *Biased evaluation:* in malware classification, Pendlebury et al. (2019) formalise spatial and temporal experimental bias.
- *Lab-to-operations gap:* Apruzzese et al. (2023) discuss the gap between laboratory results and operational value of ML for network intrusion detection.

**XAI for NIDS and explanation stability.**
- *XAI for NIDS:* SHAP has been used to explain NetFlow-based NIDS (Sarhan et al., 2022) and cross-dataset behaviour (Layeghy & Portmann, 2023).
- *Stability as a criterion:* Warnecke et al. (2020) list stability among the criteria for evaluating explanation methods in security.
- *Stability on this dataset:* E-XAI (Arreche et al., 2024b) measures the stability of SHAP and LIME on RoEduNet-SIMARGL2021 as the overlap of top-k features across repeated trials.
- *Other work on the same data:* Arreche and Abdallah (2025) compare white-box attribution methods for DNNs on the same data. Bibers et al. (2025) select IPV4_SRC_ADDR, IPV4_DST_ADDR, FLOW_ID, TOTAL_FLOWS_EXP, ANALYSIS_TIMESTAMP and FIRST_SWITCHED among their top-10 features by information gain or ANOVA.

**Position of this work.** None of our methods is new: ablation, single-feature tests, non-random evaluation, SHAP and stability measures are all established, and ports, IP addresses and timestamp-like metadata fields are recognised shortcut candidates (D'hooge et al., 2022a). In the sources we examined we did not find the following, applied to this dataset:
1. an audit of the XAI-IDS code, metrics and data provenance;
2. a controlled ablation of the counter/time fields, FLOW_ID and each port field, evaluated under the same data and splits with both a random split and an export-file/period hold-out;
3. a comparison of SHAP attributions and their cross-protocol stability with the measured performance changes.

The search was targeted, not systematic: Google Scholar, Scopus, Web of Science and IEEE Xplore could not be queried, and a key source on the dataset version (Komisarek et al., 2022) was available at abstract level only. Access to one further full text (D'hooge et al., 2022a, accepted manuscript) does not make the search systematic. The comparison table is provided in `results/E10/literature_gap_matrix.md` and `results/E11/literature_extension.md`.

## 3. Research questions and contributions
- **RQ1 (audit).** To what extent can the published XAI-IDS results be reproduced, and which data and code properties affect their interpretation?
- **RQ2.** What do the counter/time-like fields (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP, FLOW_ID) and the port fields contribute to performance under identical data and splits, and does this differ between a random split and an export-file/period hold-out?
- **RQ3.** Can the effects of the source-port and destination-port fields be separated?
- **RQ4.** To what extent do TreeSHAP attributions and their rank stability reflect the measured performance changes?

**Contributions.**
- **(A) Audit (RQ1).** We independently re-implemented the XAI-IDS pipeline for RoEduNet-SIMARGL data without executing the authors' scripts. The audit covers:
  - data provenance (dataset page, cited dataset paper and file content);
  - row-level duplicates;
  - documented versus observed field semantics;
  - metric definitions;
  - code defects affecting feature names and labels;
  - a reproduction of the published figures under the scripts' own protocol (Section 5.1).
- **(B) Controlled ablation (RQ2, RQ3).** We removed the counter/time fields, FLOW_ID and each port field with Random Forest and LightGBM, under identical data, splits and seeds. We report per-seed and per-fold paired differences.
- **(C) Evaluation-protocol and explanation comparison (RQ2, RQ4).** We contrast a random split with an export-file/period hold-out, and relate TreeSHAP attributions and their stability to the measured performance changes. One failed SHAP run is reported transparently.

Contribution A is the core of the study. B and C are experimental examinations derived from it: they test whether fields that the audit identifies as identifier-like carry signal that transfers beyond a random split. They introduce no new method.

## 4. Dataset and data preparation
### 4.1 Data source and version
- **Files used by XAI-IDS.** The XAI-IDS code (commit `2ba38d3`) reads 19 CSV files named `dos-*`, `normal-*` and `portscanning-*` (March 2022 captures). Its README links to the Kaggle dataset "Simargl2022" (h2020simargl; CC BY 4.0).
- **What the dataset page states (publisher metadata).** The Kaggle page "Simargl2022" (owner H2020 SIMARGL; version 1, 13 May 2022; CC BY 4.0; accessed 18 October 2026) links to the 2021 dataset paper, describes the data as NetFlow v9 with "44 unique features", and asks users to cite Mihailescu et al. (2021). XAI-IDS cites this paper.
- **What the cited paper describes.** Mihailescu et al. (2021) describe RoEduNet-SIMARGL2021: 44 features, about 12.2 million flows, and four classes (normal, SYN scan, DoS RUDY, DoS Slowloris).
- **What other sources say.** A dataset survey attributes Simargl2022, with a link to the same Kaggle page, to a later paper (Goldschmidt & Chudá, 2025, citing Komisarek et al., 2022). The abstract of Komisarek et al. (2022) presents a refined dataset from an academic network derived from the experience with SIMARGL2021; it does not name "Simargl2022", and the full text, including its feature definitions, could not be accessed.
- **What the 19 files contain.** 30,147,687 rows, three classes (None/normal, Denial of Service, Port Scanning), and 29 features plus `ALERT` and `ANALYSIS_TIMESTAMP`. Six files contain an additional `ANOMALY` column.
- **Observed metadata inconsistency.** The file content (dates, classes, columns) does not match the description on the dataset page or in the paper the page asks users to cite. We report this as an observed inconsistency between publisher metadata and file content. We do not establish which description is correct, nor that the citation in XAI-IDS is wrong: it follows the dataset page's citation request.
- **What XAI-IDS reports.** 31,433,875 records with 62.20% / 24.53% / 13.27% normal/DoS/PortScan. These figures are reproduced exactly if the file `dos-03-17-2022-16-22-53.csv` (1,286,188 rows) is counted twice. We cannot determine why; the training code reads that file once.
- **Our terminology.** We refer to the data as "RoEduNet-SIMARGL (Simargl2022 files)".

### 4.2 Duplicates and de-duplication
- **Detection method.** Each row's 31 common columns were hashed as raw text (64-bit), and duplicates were resolved by first occurrence in a fixed file/row order. No FLOW_ID mismatch occurred among hash duplicates; the collision bound is about 2.5·10⁻⁵.
- **What was found.** 5,789,190 exact duplicate rows:
  - the 1,286,188 DoS rows of 17 March re-appear in the 18 March DoS file;
  - the 4,502,798 normal rows of 17 March re-appear across the two 18 March normal files;
  - 198 PortScan rows re-appear;
  - 6 rows are duplicated within one normal file.

  No other file pair overlaps. After de-duplication, 24,358,497 rows remain and the PortScan share changes from 13.83% to 17.12%.
- **Sampling.** A fixed, nested per-row Bernoulli sample: per-file PCG64 streams with seed 20261018, keeping rows with U < 0.01. This 1% sample has 301,472 rows (Normal 195,731; DoS 64,102; PortScan 41,639).
- **Data for the reproduction (E0, Section 6.1).** The 301,472-row sample *without* record-level de-duplication. The scripts' own duplicate-removal step (on scaled features and label) is applied inside that protocol (Section 5.1).
- **Data for the controlled experiments (E1–E9, Sections 6.2–8).** The same sample after removal of the record-level duplicates identified above: 243,743 rows (DoS 51,347; Normal 150,758; PortScan 41,638).
- **Why a sample.** Training on the full data was infeasible on the available hardware (8 GB RAM).

### 4.3 Field semantics
**TOTAL_FLOWS_EXP and FLOW_ID.**
- TOTAL_FLOWS_EXP equals FLOW_ID in 100% of the 30,147,687 rows.
- The value increases with time within a file (median within-file Spearman correlation with FIRST_SWITCHED: 0.999997).
- It behaves as an exporter serial counter, consistent with the documented meanings: "total number of exported flows" (RFC 3954; Claise, 2004) and "serial flow identifier" (ntop, n.d.).
- Any feature set containing either column carries the information of both.

**FIRST_SWITCHED and LAST_SWITCHED.**
- *Documented meaning:* RFC 3954 (Claise, 2004) and the nProbe documentation (ntop, n.d.) define these fields as system uptime in milliseconds.
- *Observed unit is seconds:* among 305,280 sampled flows lasting at least 2 s, FLOW_DURATION_MILLISECONDS matched (LAST − FIRST) × 1000 within 1 s in 100% of cases and (LAST − FIRST) in 0% of cases.
- *Values resemble Unix epoch seconds:* read as such, they fall on the date in the file name for all attack files, and the minima of four of the five consecutive DoS file pairs differ by 86,399–86,401 s (the 15→16 March pair differs by 76,668 s).
- *Not validated as calendar time:* clock accuracy, time zone and exporter configuration are undocumented, and Komisarek et al. (2022) could not be read in full. These fields are **never used as calendar time** in this study.

**Label generation (descriptive).**
- Each file contains a single class.
- All DoS flows go from one source to one destination address, and all PortScan flows originate from one source address.
- Under the unvalidated epoch reading, attack flows of every day fall within about 08:00–12:00 UTC, but start times and durations differ between days: DoS covers 09:00–12:00 UTC on 17–20 March, 11:42–11:58 on 15 March and 09:00–09:04 on 16 March; PortScan covers 08:00–08:19 on 15 March, 08:20–09:04 on 16 March and about 08:30–10:55 on 17–20 March. These are observations about the values, not validated capture times.
- Normal traffic spans wider hours; 26.4% of sampled normal rows fall within 08:20–12:00 UTC.

### 4.4 Features
**ALL26** comprises 26 numeric features:
- the 15 K-best features of Mihailescu et al. (2021) used by XAI-IDS;
- FLOW_ID, L4_SRC_PORT, L4_DST_PORT;
- eight packet/byte counters.

PROTOCOL_MAP is omitted because XAI-IDS states it duplicates PROTOCOL. IP addresses are not used, as in XAI-IDS. Table 1 lists the derived feature sets.

**Table 1. Feature conditions** (`configs/e1.json`, `configs/e7.json`, `configs/e8.json`).
| Condition | Definition | # |
|---|---|---|
| ALL26 | all numeric features | 26 |
| M3 | ALL26 − {FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP} | 23 |
| M4 | M3 − FLOW_ID | 22 |
| M5_SRC | M4 − L4_SRC_PORT | 21 |
| M5_DST | M4 − L4_DST_PORT | 21 |
| M6 | M4 − both ports | 20 |
| THREE / FS | only the three fields / only FIRST_SWITCHED | 3 / 1 |

## 5. Experimental design and evaluation protocols
The study uses two protocols that must not be confused. Section 5.1 describes the **reproduction protocol (E0)**, which deliberately follows the published scripts, including two steps that the controlled protocol avoids (scaling on the full sample and oversampling of test sets); it is part of the audit. Section 5.2 describes the **controlled evaluation protocol (E1–E9)** used for all other results.

### 5.1 Reproduction protocol (E0; Section 6.1 only)
- *Purpose:* to check whether the published figures can be obtained when the scripts' order of operations and metric formulas are followed. It is a re-implementation; the authors' scripts were not executed.
- *Data:* the 301,472-row 1% sample without record-level de-duplication (Section 4.2).
- *Order of operations, as in the scripts:* missing values set to 0; scaling by the maximum absolute value **on the full sample before splitting**; removal of duplicate rows (scaled features and label); an **unstratified** split with the scripts' training fractions (RF 0.80, LightGBM 0.70, DNN 0.60); random oversampling of minority classes applied to the **training and the test set**; evaluation on the oversampled test set with the scripts' pooled one-vs-rest formulas.
- *Models (code settings):* Random Forest (50 trees, maximum depth 10, minimum split 2); LightGBM (default settings); a DNN (dropout 0.1, one hidden layer with n_features + 1 units, 5 epochs, batch size 1024). Seeds 0–4.
- *Feature sets reported here:* the published top-15 list (F15) and, for LightGBM, the 12-feature list of the published Random Forest script (F12), which resembles the feature structure shown in the published LightGBM SHAP figure.
- *Why the results need care:* full-sample scaling uses test-set information; oversampling the test set duplicates test rows and changes the class proportions; the pooled formulas make precision, recall and F1 equal to micro-averaged accuracy (Section 6.1). E0 figures are therefore **not comparable** with the standard accuracy and macro-F1 values on natural test sets reported in Sections 6.2–6.4, and they are not used as evidence for RQ2–RQ4.

### 5.2 Controlled evaluation protocol (E1–E9)
**Data.** The record-level de-duplicated sample of 243,743 rows (Section 4.2).

**Models.**
- Random Forest (Breiman, 2001) with the XAI-IDS code settings: 50 trees, maximum depth 10, minimum split 2.
- LightGBM (Ke et al., 2017) with default settings.
- A class-prior baseline fitted on the natural training distribution.

No hyperparameters were tuned, and no test data were used for training, tuning, model selection or early stopping.

**Pre-processing.** Train and test rows are separated first. MinMax scaling and random oversampling of the minority classes are then fitted on training data only; test sets keep their natural class distribution. Automated assertions check, in every run, that train and test rows are disjoint, that the scaler was fitted on training data, and that the test distribution is unchanged.

**Protocol P1 (random split).** A stratified 70/30 split per seed (seeds 0–4), shared by all feature conditions (73,123 test rows per seed).

**Protocol P2 (export-file/period hold-out).**
- *Folds:* each fold holds out all files whose name carries one day (six folds) and trains on the others.
- *Why "period" and not "day":* some normal files also contain flows from the previous day, so the groups are export files/periods rather than calendar days.
- *Why this is not temporal generalisation:* the time fields are not validated as calendar time, and training includes later periods.
- *Within one dataset:* all data come from the same network, attackers and victims.
- *Eligibility:* a fold enters the main summary only if every class has at least 100 test rows. This holds for 15, 16, 19 and 20 March; the 17 March fold (2 PortScan rows) and the 18 March fold (no PortScan) are reported separately.
- *Undefined metrics:* metrics of classes absent from a fold are reported as not available (NA), never as zero.
- *Seeds:* folds are deterministic; seeds 0–4 vary only model and oversampling randomness. Seed variability is reported per cell; it was not small in every cell (Section 6.3).

**Metrics.**
- Accuracy, macro-F1, multiclass MCC, balanced accuracy, and per-class precision and recall. Under P2, macro-F1 and balanced accuracy are computed over the classes present in the fold.
- Normal false-alarm rate = 1 − recall(Normal).
- Differences are paired by seed (and fold) and reported with signs and ranges, not only means.

**Explanations.**
- *Method:* TreeSHAP with interventional feature perturbation (Lundberg et al., 2020), SHAP 0.51.0. RF outputs are probabilities; LightGBM outputs are raw log-odds margins, so magnitudes are not compared across models.
- *Rows:* 300 explained test rows per class (900 in total). For random-split seeds 1 and 2, only the 267 and 272 of these rows that are also test rows of that seed are explained, so that no model explains its own training rows; these subsets are not exactly class-balanced. The background is 200 natural training rows. Both sets of rows are identical across feature conditions.
- *Measures:* global importance (mean |SHAP|), shares of the total, summed group attributions, and Kendall τ_b, Spearman ρ and top-5 overlap between importance vectors. Stability across seeds compares the importance vectors of each pair of seeds. Comparisons between protocols, feature sets and models use importances averaged over the available seeds before ranking, so seeds with larger attribution magnitudes weigh more in these comparisons. A later re-analysis of the stored SHAP values (no SHAP value was recomputed) adds: (i) all 34 within-condition seed pairs (eight ALL26/M4 conditions with three pairs each; four M5_SRC conditions with three pairs each, except one pair for LightGBM in fold 19 March); (ii) τ_b without the features whose importance is zero in both compared runs; (iii) the same comparisons between protocols, feature sets and models for each seed separately; and (iv) for attribution shares, the total variation distance ½ Σ_f |share_a − share_b| and the ratio of total attribution magnitudes (Σ_f mean |SHAP|) between two seeds of the same model.
- *Scope:* random split and fold 19 March. This fold has the largest minimum class count (4,728) among the eligible folds; it was not chosen by performance.

**Reproducibility.** All experiments were re-implemented in Python 3.12 (scikit-learn 1.8.0, LightGBM 4.6.0, imbalanced-learn 0.14.1; TensorFlow 2.20 for the E0 DNN). The authors' original scripts were **not executed**. Configurations, per-run results and SHA-256 integrity records are to be archived at [REPOSITORY URL]. Whether raw or row-level data will be shared has not been decided (see Declarations).

## 6. Results
### 6.1 Audit and reproduction (A; RQ1)
**Published figures and their metrics.**
- For RoEduNet-SIMARGL with the top-15 features, XAI-IDS reports 0.99 for Random Forest and DNN, and Acc 0.69 / F1 0.55 / MCC 0.32 / AUC 0.51 for LightGBM.
- The XAI-IDS scripts sum one-vs-rest TP/FP/FN/TN over classes before applying binary formulas. Hence precision = recall = F1 = micro-averaged accuracy, and "Acc" = 1 − 2(1 − accuracy)/3.
- This is consistent with the published LightGBM row (1 − 2·0.45/3 = 0.70 vs. the reported 0.69).
- The published values are therefore not comparable with the standard accuracy and macro-F1 we report in Sections 6.2–6.4.

**Our reproduction** (E0 protocol, Section 5.1: 301,472-row sample without record-level de-duplication, full-sample scaling, oversampled test sets, pooled formulas). These numbers serve only to compare with the published figures; they are not comparable with Sections 6.2–6.4.
- *Random Forest:* the reported 0.99 was reproduced (pooled F1 0.9980 ± 0.0002).
- *DNN:* pooled accuracy and F1 were reproduced (pooled F1 0.9855 ± 0.0007); MCC was 0.978 against the reported 0.99.
- *LightGBM:* the published result was **not** reproduced. Pooled F1 was 0.9990 ± 0.0008 with the published top-15 list, and 0.85 ± 0.11 with the 12-feature structure suggested by the published LightGBM SHAP figure.

**Code-audit findings.**
- *Mislabelled features:* a positional column rename after `read_csv(usecols=…)` mislabels 17 of 27 features in `RF_all_final.py` and `DNN_all_final.py`.
- *Misaligned one-hot encoding:* PROTOCOL_MAP one-hot columns are joined on a shuffled index; in a simulation they agreed with the row's own protocol in only about 28% of rows.
- *Script that cannot run as published (static reading):* `DNN_final.py` uses `df['PROTOCOL_MAP']`, which is not among the columns it reads, so it would raise a KeyError. This was established by reading the code; the script was not executed.
- *Inconsistent label mapping:* the DNN maps predictions with the test set's label order.
- *Oversampled test sets:* test sets are oversampled before evaluation.

We cannot determine which code version produced each published figure.

### 6.2 Ablation under the random split (B; P1; RQ2)
**Table 2. Random split, macro-F1** (mean ± 95% CI over five seeds; `results/E1/summary_tables.md`).
| Condition | Random Forest | LightGBM |
|---|---|---|
| ALL26 | 0.9991 ± 0.0002 | 0.9997 ± 0.0001 |
| M3 | 0.9978 ± 0.0001 | 0.9997 ± 0.0001 |
| M4 | 0.9977 ± 0.0001 | 0.9995 ± 0.0001 |
| THREE | 0.9100 ± 0.0004 | 0.8932 ± 0.0018 |
| TOTAL_FLOWS_EXP only | 0.9093 ± 0.0004 | 0.8849 ± 0.0049 |
| FIRST_SWITCHED only | 0.9091 ± 0.0003 | 0.8844 ± 0.0022 |
| LAST_SWITCHED only | 0.9088 ± 0.0003 | 0.8842 ± 0.0042 |
| Flow duration only (control) | 0.7492 ± 0.0011 | 0.7468 ± 0.0014 |
| Random-noise feature (control) | 0.2988 ± 0.0124 | 0.2995 ± 0.0039 |
| Class-prior baseline | 0.2548 | — |

- **Single fields are strong under P1.** Each counter/time field alone exceeded the top-ranked K-best traffic feature (flow duration), used as a single-feature control, by 0.14–0.16 macro-F1. Other single traffic features were not tested. FLOW_ID and TOTAL_FLOWS_EXP gave identical results in every seed, as expected from their identity.
- **Removing the four fields barely matters under P1.** For RF the change was +0.0014 ± 0.0003 (5/5 seeds); for LightGBM it was ≈0.
- **Error pattern of single-field models.** In an exploratory analysis (RF, FIRST_SWITCHED only, seed 0), all 5,890 Normal→DoS errors fell inside the raw-value intervals of training DoS rows of the same file-day. Normal recall was 0.319 inside these intervals and 0.990 outside.

### 6.3 Ablation under the export-file/period hold-out (B, C; P2; RQ2)
**Table 3. File/period hold-out, macro-F1 per eligible fold** (mean over five seeds). Sources: `results/E5/summary_tables.md`, `results/E7/summary_tables.md`, `results/E8/summary_tables.md`.
| Model | Condition | 15 Mar | 16 Mar | 19 Mar | 20 Mar | Mean of 4 |
|---|---|---|---|---|---|---|
| RF | ALL26 | 0.2021 | 0.2075 | 0.6257 | 0.4524 † | 0.372 |
| RF | M3 | 0.2033 | 0.6621 | 0.8630 | 0.8178 † | 0.637 |
| RF | M4 | 0.6598 | 0.9934 | 0.8681 | 0.9967 | 0.879 |
| RF | M5_SRC | 0.6592 | 0.9934 | 0.9938 | 0.9925 | 0.910 |
| RF | M5_DST | 0.6591 | 0.8692 † | 0.8645 | 0.9927 | 0.846 |
| RF | M6 | 0.6585 | 0.9410 | 0.9901 | 0.9885 | 0.895 |
| LightGBM | ALL26 | 0.2021 | 0.2075 | 0.6257 | 0.6252 | 0.415 |
| LightGBM | M3 | 0.2021 | 0.2075 | 0.6257 | 0.6249 | 0.415 |
| LightGBM | M4 | 0.2067 | 0.5317 | 0.6256 | 0.6277 | 0.498 |
| LightGBM | M5_SRC | 0.6591 | 0.9882 | 0.9938 | 0.9925 | 0.908 |
| LightGBM | M5_DST | 0.2017 | 0.4832 | 0.6222 | 0.6211 | 0.482 |
| LightGBM | M6 | 0.6585 | 0.9410 | 0.9901 | 0.9885 | 0.895 |
| both | THREE / FIRST_SWITCHED only | 0.2021 | 0.2075 | 0.2181 | 0.1937 | 0.205 |
| — | class-prior baseline | 0.2021 | 0.2075 | 0.2181 | 0.1937 | 0.205 |

† Large seed variability (min–max over five seeds): RF ALL26 20 Mar 0.194–0.625; RF M3 20 Mar 0.627–0.987; RF M5_DST 16 Mar 0.736–0.942. Seed variability was therefore not small in every cell; the means of these cells should be read with their ranges.

**The three fields together and FIRST_SWITCHED alone do not transfer.** (LAST_SWITCHED and TOTAL_FLOWS_EXP were not tested alone under P2.) For both models, THREE and FIRST_SWITCHED predicted a single class (Normal) for every test row in the four eligible folds and the 18 March fold, with results identical to the class-prior baseline. In the 17 March fold their predictions were not single-class, but macro-F1 (0.18–0.23) was below the class-prior baseline (0.29). This is consistent with the observation that FLOW_ID ranges of different periods do not overlap after de-duplication, so held-out values lie outside the training range; the explanation was not tested directly.

**Ablation helps under P2.**
- Removing the three fields while keeping FLOW_ID (M3) improved RF substantially in three of four folds (16, 19 and 20 March; +0.001 in 15 March) and did not change LightGBM. FLOW_ID still carries the same counter information.
- Removing all four (M4) improved RF relative to ALL26 (and to M3) in all four eligible folds (5/5 seeds each).

**Source port (M5_SRC).** Removing L4_SRC_PORT in addition:
- raised LightGBM's macro-F1 in every eligible fold (+0.36 to +0.46);
- restored LightGBM's PortScan recall from 0.006 / 0.001 / 0.001 / 0.004 to 0.9998 / 0.9999 / 0.9994 / 1.0000;
- raised RF's PortScan recall in fold 19 March from 0.511 to 0.999.

**Destination port (M5_DST).** Removing L4_DST_PORT alone did not improve either model. For RF in 16 March it lowered PortScan recall to 0.806 (seed range 0.46–1.00).

**Non-eligible folds (reported separately).**
- 18 March: PortScan is absent; its metrics are NA, and macro-F1 is computed over two classes only.
- 17 March: only two PortScan rows; their recall values are not reliable estimates.

### 6.4 Separate port effects (B; RQ3)
**Table 4. Port conditions relative to M4** (`results/E8/summary_tables.md`). File-out values are means over the four eligible folds (15, 16, 19, 20 March) and five seeds; random-split values are means over five seeds.
| Condition | Random-split macro-F1, RF / LGBM | File-out macro-F1, mean of 4 eligible folds, RF / LGBM | Normal false-alarm rate, mean of 4 eligible folds, RF / LGBM |
|---|---|---|---|
| M4 | 0.9977 / 0.9995 | 0.879 / 0.498 | 0.0032 / 0.0005 |
| M5_SRC | 0.9958 / 0.9958 | 0.910 / 0.908 | 0.0066 / 0.0067 |
| M5_DST | 0.9936 / 0.9953 | 0.846 / 0.482 | 0.0111 / 0.0085 |
| M6 | 0.9916 / 0.9916 | 0.895 / 0.895 | 0.0145 / 0.0146 |

**Under P1, removing either port lowers macro-F1 slightly** (5/5 seeds); attack recall stays ≥0.999. The two removals produce different error types (confusion matrices summed over five seeds):
- source port removed: Normal→PortScan errors rise (RF 618→1,208; LightGBM 85→1,208);
- destination port removed: Normal→DoS errors rise (RF 38→1,478; LightGBM 16→1,487);
- both removed: both error types appear.

**Under P2, the ports differ.**
- The source port is associated with LightGBM's PortScan failure.
- Keeping the destination port is associated with fewer Normal false alarms, so M5_SRC outperformed M6 (0.910/0.908 vs. 0.895). Removing it increased Normal→DoS errors (summed over four eligible folds and five seeds: RF 73→2,180; LightGBM 103→2,238).
- These are **within-dataset** results. They do not show that the destination port carries information transferable to other networks; it is a known shortcut candidate (D'hooge et al., 2022a).

## 7. Error analysis
These analyses re-fitted the stored seed-0 models with identical code. All 16 re-fitted models reproduced the stored confusion matrices exactly.

**LightGBM and PortScan (M4, P2).**
- *Model fit:* training accuracy was ≥0.996 for every class.
- *Test rows resemble PortScan, not Normal:* held-out PortScan flows in 19 and 20 March had the same median TCP_FLAGS (22), TCP_WIN_MAX_IN (1024) and IN_BYTES (44) as training PortScan, and differed from training Normal. Yet the model assigned them a median P(Normal) of 0.98–0.999 (per fold and seed).
- *Recall by boosting iteration:* computed only as a diagnostic; no iteration count was selected, and the default of 100 was kept. Held-out PortScan recall was 0.38–0.87 within the first 10 boosting iterations (0.37–0.87 up to iteration 25) and about 0.001 at iteration 100.
- *Source-port shift:* the largest class-conditional train–test shift for PortScan in every fold was in L4_SRC_PORT (two-sample KS 0.50–0.58).
- *Interpretation:* these observations are consistent with, but do not demonstrate, an over-fit of the default LightGBM configuration to period-specific details such as source-port ranges.

**Random Forest and DoS in the 15 March fold.**
- All 516 DoS test rows were assigned to Normal (median P(Normal) = 1.0).
- In our 1% sample, their distribution differs completely from that of DoS rows in the other eligible periods: KS = 1.0 on six features, including TCP_FLAGS (median 31 vs. 2), OUT_PKTS (4 vs. 0) and TCP_WIN_MAX_OUT (27,960 vs. 0). These values are compatible with completed TCP sessions rather than unanswered connection attempts; we did not verify this further.
- The training DoS rows of this fold come from the other periods, whose distributions do not overlap with these rows on the six features. The error persisted in every feature condition (DoS recall 0.0 for both models in all conditions).

## 8. SHAP analyses (C; RQ4)
**ALL26 vs. M4 (three seeds).**
- *Group share of the four fields:* 0.132–0.154 of total mean |SHAP|, similar under P1 and P2 (RF 0.145 vs. 0.154; LightGBM 0.153 vs. 0.132). The group share exceeded that of any single member, consistent with attribution being split among correlated fields.
- *Shares do not predict removal effects:* removing the group changed RF macro-F1 by +0.0014 under P1 but raised it from 0.626 to 0.868 in fold 19 March.
- *Rankings stay similar while performance differs:* over the 24 seed pairs of the eight ALL26/M4 conditions, pairwise Kendall τ_b was 0.74–0.97 (condition means 0.80–0.95), and two seeds shared at least four of their top-5 features in every pair. Rankings were also similar between P1 and P2 (τ_b 0.84–0.89 on seed-averaged importances; 0.78–0.97 when each seed is compared under both protocols), even though ALL26 performed much worse in fold 19 March. For the LightGBM M4 model in fold 19 March, the seed-averaged values are dominated by seeds 0 and 2 (see below).
- *Features with zero importance:* MIN_IP_PKT_LEN, MAX_IP_PKT_LEN, TOTAL_PKTS_EXP and TOTAL_BYTES_EXP had an importance of exactly zero in every analysed SHAP record. These ties raise τ_b. Without the features that are zero in both compared runs, τ_b was lower in every seed pair (by 0.01–0.10, mean 0.042; range 0.65–0.96 over all 34 pairs). The lower values reflect the set of compared features; they are not by themselves evidence of less stable models.
- *Port group share:* the port group received 0.16–0.27 of the attribution in LightGBM.
- *Model dependence:* RF and LightGBM rankings agreed only moderately (τ_b 0.53–0.62 on seed-averaged importances; 0.48–0.65 for the same seed, ALL26 and M4).
- *Relation to E-XAI:* stability across repeated trials on this dataset has been studied before (Arreche et al., 2024b). What we add is rank agreement across protocols and ablations, examined alongside performance and attribution shares.

**Source-port removal (M5_SRC vs. M4).**
- *RF (seeds 0–2):* the share of L4_SRC_PORT (0.031 under P1; 0.097 in fold 19 March) moved mainly to TCP window features; rankings of the 21 shared features changed little (τ_b 0.93–0.96 on seed-averaged importances; 0.88–0.96 for the same seed).
- *LightGBM, fold 19 March:* the M4 explanation depended on the seed. In seeds 0 and 2 (the seeds also available for the M5_SRC comparison) it was concentrated on two features: computed from the mean importance over these two seeds, flow duration had a share of 0.807 and L4_SRC_PORT 0.184 (all others <0.005). In seed 1 it was not concentrated (flow duration 0.043; largest shares L4_DST_PORT 0.196, TCP_WIN_SCALE_IN 0.138 and TCP_WIN_MSS_IN 0.129), and its attributions were about two orders of magnitude smaller in total (sum of mean |SHAP| 5.6 vs. 1,195 and 521 log-odds units in seeds 0 and 2). Averaging importances over all three seeds still gives shares of 0.805 and 0.183, because seeds 0 and 2 dominate in magnitude. Held-out performance was nearly identical in the three seeds (macro-F1 0.625–0.626; PortScan recall ≤0.001). The two-feature concentration therefore cannot be generalised to all seeds. The M5_SRC explanation (seeds 0 and 2) was spread over TCP window features, L4_DST_PORT and IN_BYTES, resembling its random-split explanation.
- *P1–P2 agreement after removal:* agreement increased after removing the source port (RF, seeds 0–2: τ_b 0.849→0.912; LightGBM, seeds 0–2 under P1 and seeds 0 and 2 in fold 19 March: 0.867→0.922). The increase also holds for each seed compared separately (RF: 3 of 3 seeds; LightGBM: both available seeds).
- *Rank measures can hide concentration:* the M4–M5_SRC rank agreement for LightGBM in fold 19 March (seeds 0 and 2) was τ_b = 0.824 (0.84 and 0.80 for each seed) despite very different shares, so ranks must be read together with shares.
- *The same holds between seeds:* for the LightGBM M4 model in fold 19 March, seed 1 agreed with seeds 0 and 2 in rank (τ_b 0.87 and 0.86), although the total variation distance between its share vector and theirs was 0.86 in both pairs (1 would mean disjoint shares) and total attribution magnitudes differed by factors of 213 and 93. Seeds 0 and 2 of this model differed by a factor of 2.3 in magnitude (distance 0.08). In the other 31 seed pairs, the distance was at most 0.11 and magnitudes differed by at most 4%. Why seed 1 differs is unknown; the models were not re-fitted.

**Failed run.**
- *What failed:* the main SHAP run for LightGBM, fold 19 March, seed 1, failed SHAP's additivity check (one sample: sum −4.06 vs. model output −3.35).
- *Diagnostic re-computations:* two re-computations in a separate process showed no violation with the check disabled (0 of 2,700 cells beyond tolerance; maximum difference 2·10⁻⁷) and no error with the check enabled.
- *Unexplained and excluded:* the cause is undetermined. Per protocol, the diagnostic values are excluded, and LightGBM results for that fold rest on seeds 0 and 2. In total, 11 of 12 planned SHAP runs for M5_SRC are in the analysis.

**Interpretation.** SHAP describes how each model uses its inputs. Where concentrated attributions co-occurred with poor transfer, this is an association, not evidence that a feature caused the performance difference; for LightGBM in fold 19 March, seed 1 transferred equally poorly without this concentration.

## 9. Discussion
**RQ1 (audit).** The published metrics are reproducible only under their non-standard definitions and the scripts' own protocol, which scales on the full sample and oversamples test sets. Several code and data properties complicate the interpretation of the published feature rankings: an inconsistency between the dataset page's description and citation and the content of the files, duplicated export files, the identity of TOTAL_FLOWS_EXP and FLOW_ID, and mislabelled feature columns. These findings come from a code audit and an independent re-implementation; they are not obtained by running the authors' scripts and are not a judgement on the authors' intentions. Sharing them with the original authors is planned [AUTHOR DECISION REQUIRED].

**RQ2.** Under a random split, the counter/time fields carry strong signal. Under the export-file/period hold-out, models using the three fields together or FIRST_SWITCHED alone were no better than a class-prior baseline; LAST_SWITCHED and TOTAL_FLOWS_EXP were not tested alone under the hold-out. This is consistent with the data properties described in Sections 4.3 and 6.3:
- single-class files;
- a monotone exporter counter whose ranges do not overlap between periods after de-duplication;
- under the unvalidated epoch reading of the time fields, attacks confined to morning windows whose start times and durations vary by day.

The pattern resembles the Timestamp smell of CIC-IDS2018 (Flood et al., 2024) and is compatible with the notion of a dataset-specific shortcut (Arp et al., 2022; Geirhos et al., 2020). Our experiments do not isolate a mechanism and do not establish leakage: the fields are legitimate exporter outputs, and because their time semantics are unvalidated we do not interpret them as capture times. The evidence comes from a 1% sample and four eligible folds.

This is relevant to XAI-based feature selection on this dataset. Methods that rank FLOW_ID or L4_SRC_PORT highly (Arreche et al., 2026, arXiv version) may select features whose value is specific to the evaluation split.

**RQ3.** The two ports played different roles in our setting:
- removing the source port was associated with large file-out gains for LightGBM, consistent with the source-port shift observed for PortScan;
- removing the destination port increased Normal→DoS errors under both protocols.

The literature already treats ports as shortcut candidates (D'hooge et al., 2022a) and sometimes removes the source but not the destination port (Cantone et al., 2024). Our contribution is a controlled, within-dataset measurement of each port's effect, not a recommendation to keep the destination port. D'hooge et al. (2022a, p. 37) note that models using the destination port fare worse on datasets whose predefined test sets introduce attacks on ports not seen in training. Our hold-out stays within one network, with the same attacker address per attack class (and, for DoS, the same victim address) in every period (Section 4.3); whether this explains why the destination port helped here was not tested. Whether its benefit holds on other networks is untested.

**RQ4.** In the one hold-out fold examined, global SHAP shares and rank stability did not indicate how much performance would change when a feature group was removed or the protocol changed. Attribution rankings can be similar without being evidence of transfer, and similar rankings coexisted with strongly seed-dependent attribution shares for one LightGBM model (Section 8). Rank agreement and share agreement therefore need to be reported separately.

**DoS in the 15 March fold.** The complete failure on these rows coincides with a DoS profile that differs from the other periods in our sample (Section 7). We do not know whether this reflects a different attack configuration, capture conditions or labelling, and we do not draw conclusions from the time fields about it.

## 10. Threats to validity and limitations
**Internal validity.**
- *Two protocols:* the reproduction (E0) follows the scripts, including full-sample scaling and test-set oversampling; only the controlled protocol (E1–E9) supports the experimental conclusions.
- *Sample and hyperparameters:* a 1% record-level de-duplicated sample; untuned default hyperparameters.
- *DNN:* not included beyond reproduction.
- *Unresolved discrepancy:* the LightGBM reproduction gap remains unexplained.
- *SHAP:* one SHAP run failed for an undetermined reason; attribution shares of the LightGBM M4 model in fold 19 March differed strongly between seeds (Section 8); the explanation sample is class-balanced (300 rows per class; for random-split seeds 1–2, the 267/272 rows not used for training), the background has 200 rows, and neither choice was varied; Kendall τ_b is raised by four features with zero importance in every record (Section 8).

**Construct validity.**
- *The hold-out is not temporal:* the file/period hold-out is neither a temporal nor a cross-network evaluation. Groups are export files whose contents can span adjacent days; all data come from one network; the time-field semantics are unvalidated.
- *Macro-F1 is fold-specific:* under P2 it is computed over the classes present in each fold, and class proportions vary strongly between folds.

**External validity.**
- *Coverage:* one dataset and two model families.
- *Eligible folds:* only four folds have all classes with at least 100 test rows; PortScan is nearly absent on 17–18 March.
- *SHAP scope:* SHAP results cover the random split and one hold-out fold (19 March) with three seeds (0–2); LightGBM M5_SRC in fold 19 March rests on two seeds. All seed-wise rank and share comparisons are re-analyses of these stored records.

**Conclusion validity.**
- *Seed variability:* small in most P2 cells, but large in three eligible cells (Table 3, †).
- *Uncertainty source:* the dominant uncertainty is between folds; confidence intervals over four folds were not computed.

**Literature coverage.** The literature search was targeted, not systematic; Google Scholar, Scopus, Web of Science and IEEE Xplore were not searched. Komisarek et al. (2022) was consulted at abstract level only, D'hooge et al. (2022a) through its accepted manuscript (the publisher's version was not compared), and the published version of Arreche et al. (2026) could not be accessed (the arXiv version was read).

**Scope of claims.** No result is presented as evidence of data leakage or causation.

## 11. Conclusion and future work
**Conclusion.** The audit of the published XAI-IDS pipeline shows that its metrics, the provenance of its data, its evaluation protocol and some feature labels require care when its results are compared or reused. In experiments derived from the audit on RoEduNet-SIMARGL (Simargl2022 files), the counter/time-like fields (tested together, and FIRST_SWITCHED alone), and for LightGBM the source-port field, gave performance under a random split that did not carry over to held-out export files/periods of the same dataset. Removing them while keeping the destination port gave the highest mean file-out macro-F1 among the tested conditions for both models; this is a within-dataset observation and not a recommendation to retain the destination port, a known shortcut candidate (D'hooge et al., 2022a). These conclusions rest on one dataset version, a 1% record-level de-duplicated sample, two untuned model families and four eligible hold-out folds; the hold-out is neither temporal nor cross-network, and no result establishes leakage or causation.

**Future work.**
- validating the time-field semantics (e.g., with Komisarek et al., 2022) to enable a temporal evaluation;
- cross-network evaluation of the port fields;
- the full data and other datasets;
- group-aware hyperparameter tuning that does not touch test data;
- alternative explanation settings (background size, natural-distribution samples, group-Shapley values);
- a systematic literature search.

## Declarations
- *Author contributions:* [AUTHOR CONTRIBUTIONS (e.g., CRediT)]
- *Funding:* [FUNDING]
- *Conflicts of interest:* [CONFLICTS OF INTEREST]
- *Data and code availability:* [DATA AND CODE AVAILABILITY STATEMENT — repository URL and archival DOI. The source data are available from Kaggle under CC BY 4.0, but the files contain IP addresses; whether any raw or row-level data are redistributed requires an AUTHOR/INSTITUTION DECISION. The licence alone is not taken as sufficient grounds for sharing IP addresses.]
- *Use of generative AI:* [GENERATIVE AI USE STATEMENT, as required by the venue]
- *Ethics:* [ETHICS STATEMENT, if required by the venue]

## References
- Apruzzese, G., Laskov, P., & Schneider, J. (2023). SoK: Pragmatic assessment of machine learning for network intrusion detection. In *2023 IEEE 8th European Symposium on Security and Privacy (EuroS&P)* (pp. 592–614). https://doi.org/10.1109/EuroSP57164.2023.00042
- Arp, D., Quiring, E., Pendlebury, F., Warnecke, A., Pierazzi, F., Wressnegger, C., Cavallaro, L., & Rieck, K. (2022). Dos and don'ts of machine learning in computer security. In *31st USENIX Security Symposium (USENIX Security 22)* (pp. 3971–3988). USENIX Association.
- Arreche, O., & Abdallah, M. (2025). A comparative analysis of DNN-based white-box explainable AI methods in network security. *EURASIP Journal on Information Security*, 2025, 16. https://doi.org/10.1186/s13635-025-00201-x
- Arreche, O., Guntur, T., & Abdallah, M. (2024). XAI-IDS: Toward proposing an explainable artificial intelligence framework for enhancing network intrusion detection systems. *Applied Sciences*, 14(10), 4170. https://doi.org/10.3390/app14104170
- Arreche, O., Guntur, T. R., & Abdallah, M. (2026). XAI-based feature selection for improved network intrusion detection systems. *IEEE Transactions on Networking*, 34, 7047–7062. https://doi.org/10.1109/TON.2026.3731893 (content cited from arXiv:2410.10050)
- Arreche, O., Guntur, T. R., Roberts, J. W., & Abdallah, M. (2024b). E-XAI: Evaluating black-box explainable AI frameworks for network intrusion detection. *IEEE Access*, 12, 23954–23988. https://doi.org/10.1109/ACCESS.2024.3365140
- Bibers, I., Arreche, O., Alayed, W., & Abdallah, M. (2025). Ensemble-IDS: An ensemble learning framework for enhancing AI-based network intrusion detection tasks. *Applied Sciences*, 15(19), 10579. https://doi.org/10.3390/app151910579
- Breiman, L. (2001). Random forests. *Machine Learning*, 45, 5–32. https://doi.org/10.1023/A:1010933404324
- Cantone, M., Marrocco, C., & Bria, A. (2024). Machine learning in network intrusion detection: A cross-dataset generalization study. *IEEE Access*, 12, 144489–144508. https://doi.org/10.1109/ACCESS.2024.3472907 (content cited from arXiv:2402.10974, titled "On the Cross-Dataset Generalization of Machine Learning for Network Intrusion Detection")
- Claise, B. (Ed.). (2004). *Cisco Systems NetFlow Services Export Version 9* (RFC 3954). https://doi.org/10.17487/RFC3954
- D'hooge, L., Verkerken, M., Volckaert, B., Wauters, T., & De Turck, F. (2022a). Establishing the contaminating effect of metadata feature inclusion in machine-learned network intrusion detection models. In *DIMVA 2022*, LNCS (pp. 23–41). https://doi.org/10.1007/978-3-031-09484-2_2 (accepted manuscript consulted: https://imec-publications.be/handle/20.500.12860/40718)
- D'hooge, L., Verkerken, M., Wauters, T., Volckaert, B., & De Turck, F. (2022b). Discovering non-metadata contaminant features in intrusion detection datasets. In *2022 19th Annual International Conference on Privacy, Security & Trust (PST)* (pp. 1–11). https://doi.org/10.1109/PST55820.2022.9851974
- D'hooge, L., Verkerken, M., Wauters, T., De Turck, F., & Volckaert, B. (2023a). Castles built on sand: Observations from classifying academic cybersecurity datasets with minimalist methods. In *Proceedings of the 8th International Conference on Internet of Things, Big Data and Security (IoTBDS)* (pp. 61–72). https://doi.org/10.5220/0011853300003482
- D'hooge, L., Verkerken, M., Wauters, T., De Turck, F., & Volckaert, B. (2023b). Characterizing the impact of data-damaged models on generalization strength in intrusion detection. *Journal of Cybersecurity and Privacy*, 3(2), 118–144. https://doi.org/10.3390/jcp3020008
- Engelen, G., Rimmer, V., & Joosen, W. (2021). Troubleshooting an intrusion detection dataset: The CICIDS2017 case study. In *2021 IEEE Security and Privacy Workshops (SPW)* (pp. 7–12). https://doi.org/10.1109/SPW53761.2021.00009
- Flood, R., Engelen, G., Aspinall, D., & Desmet, L. (2024). Bad design smells in benchmark NIDS datasets. In *2024 IEEE 9th European Symposium on Security and Privacy (EuroS&P)* (pp. 658–675). https://doi.org/10.1109/EuroSP60621.2024.00042
- Geirhos, R., Jacobsen, J.-H., Michaelis, C., Zemel, R., Brendel, W., Bethge, M., & Wichmann, F. A. (2020). Shortcut learning in deep neural networks. *Nature Machine Intelligence*, 2, 665–673. https://doi.org/10.1038/s42256-020-00257-z
- Goldschmidt, P., & Chudá, D. (2025). Network intrusion datasets: A survey, limitations, and recommendations. *Computers & Security*, 156, 104510. https://doi.org/10.1016/j.cose.2025.104510 (content cited from arXiv:2502.06688)
- Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q., & Liu, T.-Y. (2017). LightGBM: A highly efficient gradient boosting decision tree. In *Advances in Neural Information Processing Systems 30* (NeurIPS 2017). Curran Associates.
- Komisarek, M., Pawlicki, M., Mihailescu, M.-E., Mihai, D., Carabas, M., Kozik, R., & Choraś, M. (2022). A novel, refined dataset for real-time network intrusion detection. In *Proceedings of the 17th International Conference on Availability, Reliability and Security (ARES 2022)* (pp. 1–8). https://doi.org/10.1145/3538969.3544486 (abstract consulted; full text not accessed)
- Layeghy, S., & Portmann, M. (2023). Explainable cross-domain evaluation of ML-based network intrusion detection systems. *Computers and Electrical Engineering*, 108, 108692. https://doi.org/10.1016/j.compeleceng.2023.108692
- Lundberg, S. M., Erion, G., Chen, H., DeGrave, A., Prutkin, J. M., Nair, B., Katz, R., Himmelfarb, J., Bansal, N., & Lee, S.-I. (2020). From local explanations to global understanding with explainable AI for trees. *Nature Machine Intelligence*, 2, 56–67. https://doi.org/10.1038/s42256-019-0138-9
- Mihailescu, M.-E., Mihai, D., Carabas, M., Komisarek, M., Pawlicki, M., Hołubowicz, W., & Kozik, R. (2021). The proposition and evaluation of the RoEduNet-SIMARGL2021 network intrusion detection dataset. *Sensors*, 21(13), 4319. https://doi.org/10.3390/s21134319
- ntop. (n.d.). *nProbe flow information elements*. https://www.ntop.org/guides/nprobe/flow_information_elements.html [ACCESS DATE]
- Pendlebury, F., Pierazzi, F., Jordaney, R., Kinder, J., & Cavallaro, L. (2019). TESSERACT: Eliminating experimental bias in malware classification across space and time. In *28th USENIX Security Symposium (USENIX Security 19)* (pp. 729–746). USENIX Association.
- Sarhan, M., Layeghy, S., & Portmann, M. (2021). Towards a standard feature set for network intrusion detection system datasets. *Mobile Networks and Applications*, 27, 357–370. https://doi.org/10.1007/s11036-021-01843-0 (content cited from arXiv:2101.11315)
- Sarhan, M., Layeghy, S., & Portmann, M. (2022). Evaluating standard feature sets towards increased generalisability and explainability of ML-based network intrusion detection. *Big Data Research*, 30, 100359. https://doi.org/10.1016/j.bdr.2022.100359 (content cited from arXiv:2104.07183)
- Warnecke, A., Arp, D., Wressnegger, C., & Rieck, K. (2020). Evaluating explanation methods for deep learning in security. In *2020 IEEE European Symposium on Security and Privacy (EuroS&P)* (pp. 158–174). https://doi.org/10.1109/EuroSP48549.2020.00018

*Software and data:* XAI_NIDS repository, https://github.com/ogarreche/XAI_NIDS (commit 2ba38d3); Kaggle "Simargl2022", https://www.kaggle.com/datasets/h2020simargl/simargl2022 (H2020 SIMARGL; version 1, 13 May 2022; CC BY 4.0; accessed 18 October 2026); SHAP 0.51.0; scikit-learn 1.8.0; LightGBM 4.6.0. [Software citation format as required by the venue.]

---

## Türkçe Özet
Ağ saldırısı tespitinde kullanılan açıklanabilir makine öğrenmesi iş akışları çoğunlukla veri kümelerinin rastgele eğitim/test bölmeleriyle değerlendirilir. Bu çalışmada yayımlanmış XAI-IDS iş akışı (Arreche vd., 2024) ve kullandığı RoEduNet-SIMARGL akış verisi denetlenmekte, denetimin ortaya koyduğu temel kaygı kontrollü deneylerle sınanmaktadır.

**(A) Kod ve verinin bağımsız denetimi (ana katkı).**
- Kodun okuduğu dosyalar Kaggle'da "Simargl2022" adıyla dağıtılmaktadır. Kaggle sayfası veriyi 44 özellikli olarak tanımlamakta ve kullanıcılardan XAI-IDS'in de atıf yaptığı 2021 veri kümesi yayınına (Mihailescu vd., 2021) atıf yapmalarını istemektedir. Dosyalar ise Mart 2022 kayıtları, üç sınıf ve 31 ortak sütun içermektedir; bu, söz konusu tanımla (44 özellik, dört sınıf) uyuşmamaktadır. Bir veri kümesi incelemesi Simargl2022'yi daha sonraki bir yayına bağlamaktadır (Komisarek vd., 2022; Goldschmidt ve Chudá, 2025); bu yayının tam metni okunamamıştır.
- 5.789.190 satır dosyalar arasında veya içinde birebir tekrardır.
- TOTAL_FLOWS_EXP alanı 30.147.687 satırın tamamında FLOW_ID ile aynıdır.
- Raporlanan precision, recall ve F1 değerleri mikro ortalama doğruluğa eşittir.
- İki betikte 27 özellikten 17'si yanlış adlandırılmaktadır.
- Betiklerin işlem sırasını izleyen yeniden uygulama (ölçeklemenin tüm örneklemde yapılması, test kümelerine oversampling uygulanması, birleştirilmiş metrikler; kayıt düzeyinde tekilleştirilmemiş %1'lik örneklem) Random Forest ve DNN için yayımlanan doğruluk/F1 değerlerini yeniden üretmiş, LightGBM top-15 sonucunu üretememiştir. Bu değerler aşağıdaki kontrollü deneylerle karşılaştırılamaz.

**Denetimden türeyen deneyler: (B) kontrollü özellik çıkarma ve (C) dışa aktarma dosyası/dönem dışı değerlendirme.** Bu deneyler kayıt düzeyinde tekilleştirilmiş %1'lik örneklem üzerinde, Random Forest ve LightGBM ile, aynı veri ve bölmeler altında yapılmıştır. Ölçekleme ve oversampling yalnızca eğitim verisine uygulanmış, test verisinin doğal sınıf dağılımı korunmuştur.
- Sayaç ve zaman benzeri alanların (FIRST_SWITCHED, LAST_SWITCHED, TOTAL_FLOWS_EXP) her biri rastgele bölmede tek başına 0,88–0,91 macro-F1 sağlamıştır. Bir dışa aktarma dosyası/dönemi tümüyle dışarıda bırakıldığında ise üç alanı birlikte veya yalnızca FIRST_SWITCHED'ı kullanan modeller sınıf önseli (class-prior) referans modelinden daha iyi sonuç vermemiştir; diğer iki alan bu değerlendirmede tek başına sınanmamıştır.
- Üç alanın FLOW_ID ile birlikte çıkarılması rastgele bölmede macro-F1'i en fazla 0,0014 değiştirmiştir. Dosya/dönem dışı testte ise Random Forest'ın dört uygun katlamadaki ortalamasını 0,372'den 0,879'a yükseltmiştir.
- Buna ek olarak yalnızca kaynak port alanının çıkarılması LightGBM'in dört katlama ortalamasını 0,498'den 0,908'e, PortScan duyarlılığını yaklaşık 0,003'ten yaklaşık 1,0'a çıkarmıştır.
- Yalnızca hedef portun çıkarılması iyileşme sağlamamış ve normal trafikte yanlış alarmları artırmıştır.

**Açıklamalar.** İncelenen SHAP kayıtlarında (rastgele bölme ve bir dosya dışı katlama, üç tohum) TreeSHAP önem sıralamaları, başarım güçlü biçimde değiştiğinde de tohumlar arasında (çift bazında Kendall τ_b 0,74–0,97) ve aynı tohum için protokoller arasında (0,78–0,97) büyük ölçüde benzer kalmıştır. Sıralamaların benzer olması katkı paylarının benzer olduğu anlamına gelmemiştir: bir LightGBM modelinde katkı payları ve toplam katkı büyüklükleri tohumlar arasında belirgin biçimde farklılaşmıştır. İncelenen tek dosya dışı katlamada genel SHAP payları bir özellik grubunu çıkarmanın etkisini öngörmemiştir.

**Kapsam.** Bulgular bu veri sürümü ve deney düzeniyle (%1'lik örneklem, ayarlanmamış iki model ailesi, dört uygun katlama) sınırlıdır. Dosya/dönem dışı değerlendirme aynı veri kümesi içinde kalır; zamansal veya ağlar arası bir değerlendirme değildir. Sonuçlar veri sızıntısını veya nedenselliği kanıtlamaz.

**Anahtar kelimeler:** ağ saldırısı tespiti; açıklanabilir yapay zekâ; SHAP; özellik çıkarma analizi; veri kümesi denetimi; değerlendirme protokolü; NetFlow; tekrarlanabilirlik
