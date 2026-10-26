# Protocol-Sensitive Generalization and Explanation Stability in an XAI-Based Network Intrusion Detection Pipeline

**Authors:** [AUTHOR NAMES]  
**Affiliations:** [AFFILIATIONS]  
**Corresponding author:** [NAME AND EMAIL]  
**Target venue:** [TARGET JOURNAL/CONFERENCE]

## Abstract

High intrusion-detection scores under random splits do not necessarily indicate that learned associations transfer across changes in data collection. Using the RoEduNet-SIMARGL files used by XAI-IDS, we conduct an independent audit and a controlled study of feature ablation, export-file/period hold-out evaluation, source- and destination-port removal, and stored TreeSHAP outputs. The study is not limited to reproducing Arreche, Guntur, and Abdallah (2024): it asks how identifier-like and port-related features behave when the evaluation grouping changes and what SHAP evidence can and cannot establish about that behavior.

The audit found a mismatch between the public dataset description and the inspected files, 5,789,190 exact duplicate rows, identity between `TOTAL_FLOWS_EXP` and `FLOW_ID` in all 30,147,687 inspected rows, metric definitions that reduce reported precision, recall and F1 to micro-averaged accuracy, and 17 mislabelled feature columns in two scripts. Controlled experiments used a record-level de-duplicated 1% sample, training-only preprocessing, natural test distributions, Random Forest and LightGBM, and two evaluation protocols. Under a stratified random split, the three counter/time-like fields individually reached macro-F1 values of 0.884-0.910. Under the export-file/period hold-out, the three-field condition and `FIRST_SWITCHED` alone were no better than a class-prior baseline. Removing the three fields and `FLOW_ID` increased Random Forest mean macro-F1 from 0.372 to 0.879 over four eligible folds. Removing `L4_SRC_PORT` increased the corresponding LightGBM mean from 0.498 to 0.908 and PortScan recall from approximately 0.003 to approximately 1.0; removing `L4_DST_PORT` did not improve the recorded hold-out means.

E29 re-analysed stored SHAP records without retraining or recomputing SHAP values. Kendall tau-b ranged from 0.743 to 0.973 for within-condition seed pairs and from 0.78 to 0.97 for same-seed protocol comparisons. In one LightGBM hold-out condition, rank similarity coexisted with attribution-share TVD values of 0.865 and 0.859 and total-attribution magnitude ratios of 212.90 and 92.91. Thus, rank similarity, attribution-share similarity, and performance transfer are separate empirical questions. The findings are dataset- and protocol-specific; they establish neither data leakage nor causation, temporal generalization, or cross-network generalization.

**Keywords:** network intrusion detection; explainable artificial intelligence; SHAP; feature ablation; protocol-sensitive evaluation; dataset auditing; reproducibility

## 1. Introduction

Network intrusion detectors can learn properties of data collection rather than associations that transfer to new traffic. Metadata, timestamps, ports, identifiers, duplicates, and file-specific distributions may create shortcuts under random splitting. Prior work documents contaminant features, benchmark design problems, and the limitations of random evaluation in security datasets (D'hooge et al., 2022a, 2022b, 2023a; Flood et al., 2024; Arp et al., 2022).

XAI-IDS (Arreche et al., 2024) provides the starting point for this study. It applies explainability methods to intrusion-detection models and reports feature-level explanations. We retain that connection but address a broader empirical question: do prominent identifier-like and port-related associations persist when the evaluation grouping changes, and do SHAP rankings provide evidence about transfer or only about the fitted model?

Our contributions are:

1. an independent audit of the inspected dataset files, pipeline assumptions, feature labels, and metric definitions;
2. a controlled comparison of stratified random splitting and export-file/period hold-out evaluation;
3. separate ablations of counter/time-like fields, `FLOW_ID`, `L4_SRC_PORT`, and `L4_DST_PORT` for Random Forest and LightGBM;
4. a bounded re-analysis of stored TreeSHAP results that separates rank similarity, attribution-share similarity, and performance effects.

These are empirical contributions for the inspected Simargl2022 files. We do not claim that any individual method or phenomenon is unprecedented, and we do not describe the hold-out as temporal or cross-network evaluation.

## 2. Related Work

### 2.1 XAI-based NIDS

Arreche et al. (2024) introduced XAI-IDS as an explainable intrusion-detection framework using several model and explanation families. Related work by the same research line applies explainability and feature selection to network intrusion detection (Arreche & Abdallah, 2025; Arreche et al., 2026). Our study uses XAI-IDS as the empirical starting point but changes the primary outcome from feature importance under the published pipeline to protocol-sensitive feature behavior and the evidential limits of SHAP comparisons.

SHAP and related explanation methods describe a model’s attribution pattern. Warnecke et al. (2020) treat explanation evaluation as a separate methodological problem, including stability considerations. Layeghy and Portmann (2023) use explainable cross-domain evaluation in NIDS. These studies motivate examining explanations alongside, rather than instead of, a generalization protocol.

### 2.2 Metadata, shortcuts, and dataset design

D'hooge et al. (2022a, 2022b, 2023a) study metadata and contaminant features and show why apparently strong NIDS performance can depend on dataset construction. Flood et al. (2024) describe benchmark design smells including narrow attack windows and near-duplicate flows. Engelen et al. (2021) demonstrates the importance of dataset troubleshooting, while Arp et al. (2022) discuss spurious correlations and data-snooping risks in computer security. These works support the conceptual motivation for our audit and ablations; they do not supply the results for the Simargl2022 files reported here.

### 2.3 Evaluation beyond random splits and port features

The literature includes group-, time-, or domain-aware evaluations that expose performance reductions hidden by random splits (Pendlebury et al., 2019; Layeghy & Portmann, 2023; Cantone et al., 2024). NetFlow-oriented studies commonly remove identifiers, addresses, ports, or timestamps as a preprocessing choice (Sarhan et al., 2021, 2022). In the verified sources used here, ports were generally treated as metadata groups rather than as separately tested source and destination ablations for this dataset. Our contribution is therefore a controlled comparison for these files, not a claim that source/destination port asymmetry is a new general principle.

### 2.4 Comparison with verified prior work

| Study | Dataset | Models/method | Evaluation approach | Main finding relevant here | Difference from this study |
|---|---|---|---|---|---|
| Arreche et al. (2024) | RoEduNet-SIMARGL and other NIDS datasets | XAI-IDS; multiple black-box models and explanations | Published pipeline and explanation analyses | Feature-level explanations for NIDS models | We audit the files/pipeline and test feature removal under two controlled protocols |
| D'hooge et al. (2022b) | Multiple NIDS datasets | Single-feature and blind-generalization analyses | Cross-class generalization | Non-metadata contaminant features can mislead models | Our single-field and ablation tests are within Simargl2022 and compare file/period groups |
| Flood et al. (2024) | Benchmark NIDS datasets | Dataset-design analysis | Dataset and evaluation critique | Dataset construction can create shortcuts | We quantify selected fields and ports in the XAI-IDS data case |
| Engelen et al. (2021) | CICIDS2017 | Dataset troubleshooting | Audit of labels and construction | Dataset problems affect interpretation | We audit Simargl2022 files and XAI-IDS assumptions |
| Sarhan et al. (2021, 2022) | NetFlow/NIDS datasets | ML and explainability | Cross-dataset or controlled feature handling | Identifier, address, port and time fields require care | We retain selected fields and measure their separate ablation effects |
| Layeghy & Portmann (2023) | NIDS datasets | Explainable cross-domain evaluation | Domain-aware evaluation | Random performance may not transfer across domains | Our grouping is export-file/period within one dataset, not cross-domain |
| Warnecke et al. (2020) | Security explanation settings | Explanation evaluation | Stability and other explanation criteria | Explanations require independent evaluation | We quantify stored SHAP rank and share differences alongside ablations |

The literature search was targeted rather than systematic. Full texts were not available for every cited work; claims above are restricted to the verified project records.

## 3. Research Questions

**RQ1 — Audit:** Which data, code, feature-label, and metric properties affect interpretation of the XAI-IDS case?

**RQ2 — Protocol sensitivity:** How do counter/time-like fields and `FLOW_ID` behave under random splitting versus export-file/period hold-out?

**RQ3 — Port asymmetry:** Do source- and destination-port removal have different effects for Random Forest and LightGBM?

**RQ4 — Explanation evidence:** Do stored SHAP rank similarities coincide with similar attribution shares or with performance transfer?

## 4. Dataset and Audit

The inspected input is the Kaggle “Simargl2022” file set used in the XAI-IDS workflow. The inspected files contain March 2022 captures, three classes, and 31 common columns, whereas the public description refers to 44 features and four classes. The full text of Komisarek et al. (2022) was not available during the project, so dataset provenance claims remain limited.

Across the inspected files, 5,789,190 rows were exact duplicates. The de-duplicated file inventory contained 24,358,497 rows. A fixed per-file Bernoulli sample used PCG64 streams with seed 20261018 and threshold 0.01. The resulting sample contained 301,472 rows before record-level de-duplication and 243,743 rows after it: 150,758 Normal, 51,347 DoS, and 41,638 PortScan.

`TOTAL_FLOWS_EXP` equalled `FLOW_ID` in all 30,147,687 inspected rows. The observed behavior is consistent with a within-file exporter counter, but no causal interpretation is made. `FIRST_SWITCHED` and `LAST_SWITCHED` showed seconds-scale differences in the inspected data; their calendar-time interpretation was not validated. Therefore P2 is called an export-file/period hold-out, not temporal generalization.

The audit also found that two scripts mislabelled 17 of 27 feature columns. In the E0 reproduction protocol, the published precision, recall, and F1 formulas reduce to micro-averaged accuracy. These findings motivate the controlled protocol but are not themselves claims about authors’ intent.

**Figure 5** presents the controlled workflow. **Table 1** summarizes the data and preprocessing.

### Table 1. Dataset and preprocessing summary

| Item | Recorded value |
|---|---|
| Inspected source | Kaggle “Simargl2022” files used by XAI-IDS |
| Raw rows inspected | 30,147,687 |
| Exact duplicate rows | 5,789,190 |
| Rows after file-level de-duplication | 24,358,497 |
| Sampling | Per-file PCG64 Bernoulli sample, threshold 0.01 |
| Sampling seed | 20261018 |
| Sample before record de-duplication | 301,472 |
| Controlled sample after record de-duplication | 243,743 |
| Controlled class counts | Normal 150,758; DoS 51,347; PortScan 41,638 |
| Controlled preprocessing | Split first; MinMax scaling and random oversampling fit on training data only |
| Test distribution | Natural, not oversampled |

## 5. Materials and Methods

### 5.1 Protocols

E0 is a non-comparable reproduction audit: it follows the published order of operations, including full-sample scaling, test-set oversampling, and pooled formulas. E1-E9 use the controlled protocol and must not be conflated with E0.

P1 is a stratified 70/30 random split per seed (0-4), shared across feature conditions. P2 holds out all files associated with one recorded period. Six folds exist; the main summary includes 15, 16, 19, and 20 March because each has at least 100 test rows in every class. The 17 March fold has two PortScan rows and the 18 March fold has no PortScan rows; both are reported separately.

### 5.2 Features and models

### Table 2. Experimental protocols and feature conditions

| Condition | Definition | Features |
|---|---|---:|
| ALL26 | All controlled numeric features | 26 |
| M3 | ALL26 minus `FIRST_SWITCHED`, `LAST_SWITCHED`, `TOTAL_FLOWS_EXP` | 23 |
| M4 | M3 minus `FLOW_ID` | 22 |
| M5_SRC | M4 minus `L4_SRC_PORT` | 21 |
| M5_DST | M4 minus `L4_DST_PORT` | 21 |
| M6 | M4 minus both ports | 20 |
| THREE | `FIRST_SWITCHED`, `LAST_SWITCHED`, `TOTAL_FLOWS_EXP` only | 3 |
| FS | `FIRST_SWITCHED` only | 1 |

Random Forest uses 50 trees, maximum depth 10, minimum split 2, and the documented random state. LightGBM uses the documented default configuration. No hyperparameters were tuned, and no test data were used for training, tuning, model selection, or early stopping.

### 5.3 Metrics and SHAP

We report accuracy, macro-F1, multiclass MCC, balanced accuracy, and class-wise precision and recall. Main P2 values are means over five seeds and four eligible folds; seed ranges are retained where reported.

E29 uses only stored E6 and E9 SHAP records. It did not retrain models and did not recompute SHAP values. Importance is the stored mean absolute SHAP value over rows and classes. We compare Kendall tau-b, Spearman correlation, top-five overlap, same-seed conditions, normalized attribution-share TVD, and within-model total-attribution magnitude ratios. Four features were zero in every record, and removing shared zero-importance features lowered tau-b in every pair; this is a metric-scope observation, not evidence of model instability.

### 5.4 Software and cell-level checks

The recorded environment was Python 3.12.7 with scikit-learn 1.8.0, LightGBM 4.6.0, imbalanced-learn 0.14.1, NumPy 2.2.2, pandas 2.2.3, SciPy 1.15.1, pyarrow 19.0.0, SHAP 0.51.0, and psutil 6.0.0. Four individual cells were independently re-run: E24 E1/RF/ALL26/seed 0, E25 E1/LightGBM/ALL26/seed 0, E27 E5/RF/M4/fold 03-19/seed 0, and E28 E8/LightGBM/M5_SRC/fold 03-19/seed 0. E27 and E28 each passed 34/34 comparisons with maximum numeric difference 0. These are cell-level checks, not full-matrix validation.

## 6. Experimental Results

### 6.1 Audit reproduction and random split

E0 reproduced the published Random Forest and DNN accuracy/F1 figures but not the published LightGBM top-15 result. E0 values are not compared numerically with controlled macro-F1 because their scaling, test oversampling, and metric definitions differ.

### Table 3. Random-split performance and ablation

| Condition | RF macro-F1 mean ± SD | LightGBM macro-F1 mean ± SD |
|---|---:|---:|
| ALL26 | 0.9991 ± 0.0001 | 0.9997 ± 0.0001 |
| M3 | 0.9978 ± 0.0001 | 0.9997 ± 0.0001 |
| M4 | 0.9977 ± 0.0001 | 0.9995 ± 0.0001 |
| THREE | 0.9100 ± 0.0004 | 0.8932 ± 0.0018 |
| `TOTAL_FLOWS_EXP` only | 0.9093 ± 0.0004 | 0.8849 ± 0.0049 |
| `FIRST_SWITCHED` only | 0.9091 ± 0.0003 | 0.8844 ± 0.0022 |
| `LAST_SWITCHED` only | 0.9088 ± 0.0003 | 0.8842 ± 0.0042 |
| Flow duration control | 0.7492 ± 0.0011 | 0.7468 ± 0.0014 |
| Class-prior baseline | 0.2548 | — |

Under P1, the three fields were individually strong, but removing the four counter/identifier fields changed RF by only +0.0014 ± 0.0003 and changed LightGBM by approximately zero. **Figure 1** shows that this high random-split performance does not predict P2 behavior.

### Table 4. Export-file/period hold-out macro-F1

| Model | ALL26 | M3 | M4 | M5_SRC | M5_DST | M6 |
|---|---:|---:|---:|---:|---:|---:|
| Random Forest | 0.372 | 0.637 | 0.879 | 0.910 | 0.846 | 0.895 |
| LightGBM | 0.415 | 0.415 | 0.498 | 0.908 | 0.482 | 0.895 |

THREE and `FIRST_SWITCHED` alone produced 0.205, equal to the class-prior baseline in the eligible-fold summary. **Figure 2** displays the fold-level values underlying Table 4. Some cells have large seed ranges, including RF ALL26 on 20 March (0.194-0.625), RF M3 on 20 March (0.627-0.987), and RF M5_DST on 16 March (0.736-0.942).

### Table 5. Source- and destination-port ablations

| Condition | P1 RF / LightGBM | P2 RF / LightGBM | P2 Normal false-alarm rate RF / LightGBM |
|---|---:|---:|---:|
| M4 | 0.9977 / 0.9995 | 0.879 / 0.498 | 0.0032 / 0.0005 |
| M5_SRC | 0.9958 / 0.9958 | 0.910 / 0.908 | 0.0066 / 0.0067 |
| M5_DST | 0.9936 / 0.9953 | 0.846 / 0.482 | 0.0111 / 0.0085 |
| M6 | 0.9916 / 0.9916 | 0.895 / 0.895 | 0.0145 / 0.0146 |

Removing `L4_SRC_PORT` raised LightGBM PortScan recall from 0.006/0.001/0.001/0.004 to 0.9998/0.9999/0.9994/1.0000 across the four eligible folds. Removing the destination port did not improve the recorded means and increased some Normal false alarms. **Figure 3** shows the fold-level PortScan recall comparison.

### 6.2 SHAP rank, share, and seed differences

### Table 6. Stored-SHAP similarity and attribution-share differences

| Comparison | Kendall tau-b | Share TVD | Magnitude ratio |
|---|---:|---:|---:|
| LGBM M4, seeds 0-1 | 0.867 | 0.865 | 212.90 |
| LGBM M4, seeds 0-2 | 0.973 | 0.080 | 2.29 |
| LGBM M4, seeds 1-2 | 0.858 | 0.859 | 92.91 |
| All 34 within-condition pairs | 0.743-0.973 | 0.034-0.107 for 31 pairs | 1.001-1.039 for 31 pairs |

All 34 pairs shared four or five top-five features. Same-seed protocol comparisons ranged from 0.78 to 0.97. **Figure 4** makes the central distinction visible: high rank similarity can coexist with large share distance and magnitude differences. The E29 analysis did not test a universal stability threshold, and the LightGBM M5_SRC hold-out comparison contains only two available seeds.

### Table 7. XAI-IDS and present study: verified methodological differences

| Dimension | XAI-IDS starting study | Present study |
|---|---|---|
| Primary aim | Explain intrusion-detection models and report feature-level explanations | Audit, protocol-sensitive ablation, port asymmetry, and explanation evidence |
| Dataset handling | Published pipeline/data context | File audit, duplicate assessment, record-level de-duplication for controlled experiments |
| Evaluation emphasis | Published pipeline evaluation | P1 stratified random split and P2 export-file/period hold-out |
| Preprocessing in controlled results | Not the present study’s controlled protocol | Split first; training-only scaling and oversampling; natural test distribution |
| Feature analysis | Feature importance/explanations | Counter/time-like fields, `FLOW_ID`, source port, destination port, and controls |
| Explanation analysis | XAI-IDS explanation outputs | Stored-record SHAP rank/share re-analysis; no new SHAP computation |
| Generalization claim | Not the present study’s claim | Within-dataset file/period behavior only; not temporal or cross-network |

## 7. Discussion

The results answer RQ2 by showing that random-split strength and export-file/period transfer can diverge sharply. The three counter/time-like fields reached approximately 0.88-0.91 as single features under P1 but did not exceed the class-prior baseline under P2. Removing `FLOW_ID` and the three fields improved RF P2 performance from 0.372 to 0.879, an observed protocol-dependent association rather than proof of leakage or causation.

The results answer RQ3 by showing source/destination asymmetry. Source-port removal was especially consequential for LightGBM in P2, while destination-port removal did not improve the mean and sometimes increased Normal false alarms. Retaining destination port is not a recommendation for deployment or cross-network use; it is a dataset-specific observation and destination port is a known shortcut candidate in prior work.

The results answer RQ4 by separating explanation evidence. SHAP rankings were often similar across seeds, but the LightGBM M4 hold-out records contain large share and magnitude differences. Similar ranks therefore cannot be treated as evidence that models use features with similar attribution strength or that the associated feature group will transfer.

Compared with XAI-IDS, the present study’s independent contribution is the combination of dataset/pipeline audit, controlled feature removal, file/period evaluation, separate port tests, and a bounded SHAP re-analysis in one case study. This is a defensible extension of the XAI-IDS setting, not a claim of universal novelty.

## 8. Threats to Validity

The study uses one dataset version and a 1% sample because full-data training was infeasible on the available hardware. The models are two untuned families. P2 uses four eligible folds within one network, with the same attackers and victims; it is not temporal or cross-network evaluation. Fold-level values in Tables 4-5 and Figures 2-3 are means over the five recorded seeds unless a seed range is explicitly shown. Some cells have substantial seed variability, and confidence intervals over four folds were not computed.

E24-E28 independently re-run four cells only. They do not validate the remaining E5/E8 cells, all fold means, other hardware, operating systems, or library versions. E29 re-analyses stored SHAP values and does not resolve missing SHAP conditions. Background-size, sample-size, and alternative explanation settings were not varied.

The literature search was targeted rather than systematic. The full text of Komisarek et al. (2022) was not consulted, the publisher version of D'hooge et al. (2022a) was not compared with the accepted manuscript, and the published Arreche et al. (2026) tables require verification against the arXiv text used here. These limits constrain provenance and novelty statements.

## 9. Conclusion

In the inspected Simargl2022 files, apparent feature utility depended strongly on the evaluation protocol. Counter/time-like fields and `FLOW_ID` were strong under random splitting but did not transfer as standalone signals to the export-file/period hold-out. Removing the four fields improved RF hold-out performance, and removing source port improved LightGBM hold-out performance, while destination-port removal did not improve the recorded means. Stored SHAP rankings were often similar, but attribution shares and total magnitudes could differ substantially.

The study therefore provides an independent, protocol-sensitive analysis of the XAI-IDS case. Its conclusions are restricted to the recorded dataset, sample, models, folds, and SHAP records. They do not establish data leakage, causation, temporal generalization, cross-network generalization, or a universal ranking-stability rule.

## 10. Declarations

- **Author contributions:** [AUTHOR CONTRIBUTIONS / CRediT — AUTHOR DECISION REQUIRED]
- **Funding:** [FUNDING — AUTHOR DECISION REQUIRED]
- **Conflicts of interest:** [CONFLICTS OF INTEREST — AUTHOR DECISION REQUIRED]
- **Ethics:** [INSTITUTIONAL ETHICS REVIEW OR EXEMPTION — INSTITUTIONAL DECISION REQUIRED; inspected files contain IP addresses]
- **Data availability:** [DECIDE WHETHER RAW, ROW-LEVEL, OR AGGREGATED DATA MAY BE SHARED]
- **Code availability:** [CODE LICENSE, REPOSITORY URL, AND ARCHIVAL DOI — AUTHOR DECISION REQUIRED]
- **Generative AI use:** [VENUE-COMPLIANT STATEMENT — AUTHOR/EDITORIAL POLICY DECISION REQUIRED]
- **Correspondence with original authors/data publisher:** [DECIDE WHETHER TO CONTACT; no contact has been made]

## References

Apruzzese, G., Laskov, P., & Schneider, J. (2023). SoK: Pragmatic assessment of machine learning for network intrusion detection. *IEEE European Symposium on Security and Privacy*, 592-614.

Arp, D., Quiring, E., Pendlebury, F., Warnecke, A., Pierazzi, F., Wressnegger, C., Cavallaro, L., & Rieck, K. (2022). Dos and don'ts of machine learning in computer security. *USENIX Security Symposium*, 3971-3988.

Arreche, O., Guntur, T., & Abdallah, M. (2024). XAI-IDS: Toward proposing an explainable artificial intelligence framework for enhancing network intrusion detection systems. *Applied Sciences, 14*(10), 4170. https://doi.org/10.3390/app14104170

Arreche, O., & Abdallah, M. (2025). A comparative analysis of DNN-based white-box explainable AI methods in network security. *EURASIP Journal on Information Security*, 2025, 16.

Arreche, O., Guntur, T. R., & Abdallah, M. (2026). XAI-based feature selection for improved network intrusion detection systems. *IEEE Transactions on Networking, 34*, 7047-7062. [Published-version table verification required; arXiv:2410.10050 was consulted.]

Cantone, M., Marrocco, C., & Bria, A. (2024). Machine learning in network intrusion detection: A cross-dataset generalization study. *IEEE Access, 12*, 144489-144508.

D'hooge, L., Verkerken, M., Volckaert, B., Wauters, T., & De Turck, F. (2022a). Establishing the contaminating effect of metadata feature inclusion in machine-learned network intrusion detection models. *DIMVA 2022*, 23-41.

D'hooge, L., Verkerken, M., Wauters, T., Volckaert, B., & De Turck, F. (2022b). Discovering non-metadata contaminant features in intrusion detection datasets. *PST 2022*, 1-11.

D'hooge, L., Verkerken, M., Wauters, T., Volckaert, B., & De Turck, F. (2023a). Castles built on sand: Observations from classifying academic cybersecurity datasets with minimalist methods. *IoTBDS 2023*, 61-72.

Engelen, G., Rimmer, V., & Joosen, W. (2021). Troubleshooting an intrusion detection dataset: The CICIDS2017 case study. *IEEE Security and Privacy Workshops*, 7-12.

Flood, R., Engelen, G., Aspinall, D., & Desmet, L. (2024). Bad design smells in benchmark NIDS datasets. *IEEE European Symposium on Security and Privacy*, 658-675.

Layeghy, S., & Portmann, M. (2023). Explainable cross-domain evaluation of machine learning for network intrusion detection. [Bibliographic record in project literature register; verify venue metadata before submission.]

Pendlebury, F., Penning, T., Pierazzi, F., Jordaney, R., Anderson, H. S., & Cavallaro, L. (2019). TESSERACT: Eliminating experimental bias in malware classification across space and time. *USENIX Security Symposium*.

Sarhan, M., Layeghy, S., & Portmann, M. (2021, 2022). NetFlow feature handling and explainable network intrusion detection studies. [Use the verified project bibliography and venue metadata before submission.]

Warnecke, A., Arp, D., Wressnegger, C., & Rieck, K. (2020). Evaluating explanation methods for deep learning in security. *European Symposium on Research in Computer Security*, 655-674.

## Figures

- **Figure 1.** Random-split and export-file/period hold-out macro-F1 by feature condition. See `results/manuscript_figures/Figure_1_protocol_feature_comparison.png`.
- **Figure 2.** Fold-level hold-out macro-F1 for RF and LightGBM ablations. See `results/manuscript_figures/Figure_2_holdout_fold_ablation.png`.
- **Figure 3.** Fold-level PortScan recall before and after source-port removal. See `results/manuscript_figures/Figure_3_portscan_recall.png`.
- **Figure 4.** Stored-SHAP rank similarity, attribution-share TVD, and magnitude ratios for LightGBM M4 seed pairs. See `results/manuscript_figures/Figure_4_shap_rank_share_comparison.png`.
- **Figure 5.** Controlled E1-E9 experimental workflow. See `results/manuscript_figures/Figure_5_experimental_workflow.png`.
