# Identifier-Like Features, Protocol-Sensitive Generalization, and SHAP Stability in Network Intrusion Detection

*Complete scientific draft based on the E1-E30 evidence record. This document does not add experiments or recompute SHAP values. Administrative, ethical, authorship, licensing, and repository fields remain explicit placeholders.*

**Authors:** [AUTHOR NAMES]  
**Affiliations:** [AFFILIATIONS]  
**Corresponding author:** [NAME AND EMAIL]  
**Target venue:** [TARGET JOURNAL/CONFERENCE]

## Abstract

Machine-learning intrusion-detection studies commonly report high performance under random train/test splits, while the portability of the learned associations is less often examined. We study this issue in the RoEduNet-SIMARGL network-flow files used by the XAI-IDS study of Arreche, Guntur, and Abdallah (2024). Our work is not a reproduction of that study alone. We combine an independent audit with controlled feature ablations, an export-file/period hold-out protocol, source- and destination-port comparisons, and a seed-wise re-analysis of stored TreeSHAP results.

The audit found a mismatch between the public dataset description and the inspected files, 5,789,190 exact duplicate rows, identity between `TOTAL_FLOWS_EXP` and `FLOW_ID` in all 30,147,687 inspected rows, metric definitions that reduce reported precision, recall and F1 to micro-averaged accuracy, and 17 mislabelled feature columns in two scripts. Under the controlled protocol, a record-level de-duplicated 1% sample was evaluated with training-only preprocessing and natural test distributions. The three counter/time-like fields individually reached macro-F1 values of 0.884-0.910 under a stratified random split, but the three-field condition and `FIRST_SWITCHED` alone were no better than a class-prior baseline under the eligible export-file/period hold-out. Removing the three fields and `FLOW_ID` increased Random Forest mean macro-F1 from 0.372 to 0.879 over four eligible hold-out folds. Removing `L4_SRC_PORT` additionally increased the corresponding LightGBM mean from 0.498 to 0.908 and PortScan recall from approximately 0.003 to approximately 1.0; removing `L4_DST_PORT` did not improve performance.

Stored SHAP records were re-analysed without retraining or recomputing SHAP values. Across the analysed random-split and one hold-out-fold records, pairwise Kendall tau-b values ranged from 0.74 to 0.97 within conditions and from 0.78 to 0.97 for same-seed protocol comparisons. These rankings did not guarantee similar attribution shares: in one LightGBM hold-out condition, two seed pairs had attribution-share TVD values of 0.865 and 0.859, with total attribution magnitude ratios of 212.90 and 92.91. The results show that ranking agreement, attribution-share agreement, and performance transfer are distinct empirical questions. They do not establish data leakage, causation, temporal generalization, or cross-network generalization.

**Keywords:** network intrusion detection; explainable artificial intelligence; SHAP; feature ablation; protocol-sensitive evaluation; dataset auditing; NetFlow; reproducibility

## 1. Introduction

High scores in network intrusion detection (NIDS) can reflect properties of data collection and evaluation rather than associations that transfer to new traffic. Metadata, timestamps, ports, identifiers, duplicates, and file-specific distributions may provide shortcuts under random splitting. Prior work has documented contaminating metadata features, non-metadata contaminant features, and design problems in benchmark NIDS datasets (D'hooge et al., 2022a, 2022b, 2023a; Flood et al., 2024). Explainability does not remove this problem: SHAP describes how a fitted model uses its inputs, but does not by itself establish that the learned association generalizes (Warnecke et al., 2020).

Arreche, Guntur, and Abdallah (2024) introduced XAI-IDS, an open-source framework for applying explainability methods to intrusion-detection models and datasets. Their work is the methodological and empirical starting point for the present study, but our research question is different. We do not ask only whether their figures can be reproduced. We ask whether identifier-like and port-related features that are prominent under one evaluation protocol retain their apparent utility when the export-file/period composition changes, and whether SHAP rankings and attribution magnitudes provide consistent evidence about that behavior.

The present study makes four bounded contributions:

1. **Dataset and pipeline audit.** We document properties of the inspected Simargl2022 files and the XAI-IDS implementation that affect interpretation and comparability.
2. **Protocol-sensitive feature evaluation.** We compare a stratified random split with a file/period hold-out using the same data preparation, models, and feature conditions.
3. **Controlled port and identifier ablations.** We separate the effects of the counter/time-like fields, `FLOW_ID`, `L4_SRC_PORT`, and `L4_DST_PORT`, rather than treating all metadata as one group.
4. **Constrained explanation analysis.** We re-analyse stored TreeSHAP results across seeds and conditions, separating rank similarity from attribution-share similarity and from performance effects.

These contributions are specific to one dataset version, a 1% sample, two untuned model families, and the reported hold-out folds. We use “associated with” rather than causal language and do not claim that the hold-out is temporal or cross-network.

## 2. Research questions

**RQ1 — Audit and interpretation.** What data, code, feature-label, and metric properties of the XAI-IDS pipeline and its inspected input files affect the interpretation of published feature rankings and scores?

**RQ2 — Protocol sensitivity.** How do counter/time-like fields and `FLOW_ID` behave under a stratified random split compared with an export-file/period hold-out?

**RQ3 — Port asymmetry.** Do removing source and destination ports have different effects for Random Forest and LightGBM, under random and file/period evaluation?

**RQ4 — Explanation evidence.** How similar are stored TreeSHAP feature rankings across seeds and protocols, and does ranking similarity coincide with similar attribution shares or with the observed ablation effects?

## 3. Relation to XAI-IDS and prior work

XAI-IDS evaluates explainable intrusion-detection pipelines and reports feature importance and explanation outputs. In contrast, the present study uses XAI-IDS as a reproducible starting point while changing the analytical target in three ways. First, we audit the provenance and structure of the inspected files instead of treating the dataset description as sufficient. Second, we use a controlled evaluation protocol in which preprocessing and oversampling are fitted on training data only and test distributions remain natural. Third, we explicitly compare random splitting with a file/period hold-out and test feature removal, including separate source- and destination-port conditions.

This design connects the XAI-IDS case to the broader literature on shortcut learning, contaminant features, and cross-domain or group-aware NIDS evaluation. It does not claim that the present study is the first work to examine any individual feature type or any general phenomenon. Its defensible contribution is the combination of these audits and controlled comparisons for the inspected Simargl2022 files, together with the distinction between SHAP rank stability, attribution-share stability, and performance transfer.

## 4. Data and audit

The inspected files are distributed as “Simargl2022” on Kaggle. The public description and citation information do not fully match the inspected contents: the files contain March 2022 captures, three classes, and 31 common columns, whereas the description refers to 44 features and four classes. A survey attributes the dataset to later work, but the full text of Komisarek et al. (2022) was not available during this study. These are provenance observations, not claims about authors’ intentions.

Across the inspected files we found 5,789,190 exact duplicate rows. After record-level de-duplication, 24,358,497 rows remained. In the fixed 1% sample used for the controlled experiments, this yielded 243,743 rows: 150,758 Normal, 51,347 DoS, and 41,638 PortScan. The controlled sample was selected with the documented per-file PCG64 procedure and seed 20261018. The full data were not used because training on the full files was infeasible on the available 8 GB machine.

`TOTAL_FLOWS_EXP` equals `FLOW_ID` in all 30,147,687 inspected rows. Their values increase within files and therefore carry the same observed counter information. `FIRST_SWITCHED` and `LAST_SWITCHED` behave consistently with a seconds-scale difference in the inspected files, but their calendar-time interpretation was not validated. Accordingly, the hold-out is called an export-file/period hold-out, not a temporal evaluation.

The XAI-IDS scripts also contain feature-label inconsistencies: two scripts mislabel 17 of 27 feature columns. The published metric formulas make reported precision, recall, and F1 equal to micro-averaged accuracy in the audited reproduction protocol. These observations motivate, but do not by themselves prove, the controlled experiments.

## 5. Experimental design

### 5.1 Reproduction audit

The E0 protocol re-implements the published order of operations without executing the original scripts. It uses the 301,472-row 1% sample before record-level de-duplication, full-sample scaling, the scripts’ split fractions, oversampling of both training and test sets, and the scripts’ pooled metric formulas. E0 is reported only as an audit of comparability. Its values are not combined with the controlled macro-F1 results.

### 5.2 Controlled evaluation

The controlled experiments use the 243,743-row record-level de-duplicated sample. Random Forest uses 50 trees, maximum depth 10, minimum split 2, and the documented random state. LightGBM uses its documented default configuration. No hyperparameters were tuned, and no test data were used for training, tuning, selection, or early stopping.

Rows are split before MinMax scaling and random oversampling. Both are fitted only on training data; test rows retain their natural distribution. Automated assertions check train/test disjointness, training-only scaler fitting, and unchanged test distributions.

**P1, random split.** A stratified 70/30 split is made for seeds 0-4 and shared across feature conditions.

**P2, export-file/period hold-out.** Each fold holds out files associated with one recorded period. Six folds exist; the main summary includes 15, 16, 19, and 20 March because each has at least 100 test rows in every class. The 17 March fold has only two PortScan rows and the 18 March fold has no PortScan rows; they are reported separately. Folds are not calendar-time or cross-network tests.

The principal metrics are accuracy, macro-F1, multiclass MCC, balanced accuracy, and per-class precision and recall. Main tables report means over five seeds and, where relevant, four eligible folds. Large seed ranges are retained rather than hidden.

### 5.3 Feature conditions

`ALL26` contains the 26 numeric features used in the controlled experiments. `M3` removes `FIRST_SWITCHED`, `LAST_SWITCHED`, and `TOTAL_FLOWS_EXP`; `M4` additionally removes `FLOW_ID`; `M5_SRC` additionally removes `L4_SRC_PORT`; `M5_DST` instead removes `L4_DST_PORT`; `M6` removes both ports. `THREE` contains the three counter/time-like fields, and `FIRST_SWITCHED` is evaluated alone. Flow duration and a random-noise feature are controls.

### 5.4 SHAP re-analysis

E29 uses only stored E6 and E9 SHAP records. No model was retrained and no SHAP value was recomputed. Importance is the mean absolute SHAP value over rows and classes, as in the stored analyses. We compute Kendall tau-b, Spearman correlation, top-five overlap, same-seed cross-condition comparisons, total-variation distance (TVD) between normalized attribution shares, and within-model ratios of total attribution magnitude.

The scope is limited to the available records: random-split records and one hold-out fold, generally three seeds; the LightGBM M5_SRC hold-out comparison contains two available seeds. Four features are zero in every record, and removing shared zero-importance features lowers tau-b in every pair. This is reported as a metric-scope limitation, not as evidence of unstable models.

### 5.5 Reproducibility checks completed without expanding the experiments

Four individual cells were independently re-run in the same recorded environment:

| Stage | Cell | Verification |
|---|---|---|
| E24 | E1 / Random Forest / ALL26 / seed 0 | New run matched the stored configuration and output |
| E25 | E1 / LightGBM / ALL26 / seed 0 | New run matched the stored configuration and output |
| E27 | E5 / Random Forest / M4 / fold 03-19 / seed 0 | 34/34 comparison checks passed; maximum numeric difference 0 |
| E28 | E8 / LightGBM / M5_SRC / fold 03-19 / seed 0 | 34/34 comparison checks passed; maximum numeric difference 0 |

These checks establish cell-level reproducibility in that environment. They do not validate the remaining E5/E8 cells, all fold means, other operating systems, other hardware, or other library versions. E29’s 119/119 check is a stored-record re-analysis check, not a new training or SHAP reproduction.

## 6. Results

### 6.1 Audit and reproduction

Following the E0 protocol reproduced the published Random Forest and DNN accuracy/F1 figures but not the published LightGBM top-15 result. Because E0 scales before splitting, oversamples the test set, and uses pooled formulas, those values are not comparable with the controlled natural-test macro-F1 values. The audit therefore supports a comparability warning, not a claim that the published models are invalid.

### 6.2 Random-split ablation

Under P1, the three counter/time-like fields were individually strong: macro-F1 was 0.9091 for `FIRST_SWITCHED`, 0.9088 for `LAST_SWITCHED`, and 0.9093 for `TOTAL_FLOWS_EXP` with Random Forest; corresponding LightGBM values were 0.8844, 0.8842, and 0.8849. The three-field condition reached 0.9100 for Random Forest and 0.8932 for LightGBM. Flow duration, used as a single-feature traffic control, reached 0.7492 and 0.7468. The class-prior baseline was 0.2548.

Removing the three fields and `FLOW_ID` changed Random Forest macro-F1 by only +0.0014 ± 0.0003 and changed LightGBM by approximately zero under P1. `FLOW_ID` and `TOTAL_FLOWS_EXP` produced identical results in every recorded seed, consistent with their observed identity.

### 6.3 Export-file/period hold-out

The principal four-fold means were:

| Model | Condition | Mean macro-F1 |
|---|---|---:|
| Random Forest | ALL26 | 0.372 |
| Random Forest | M3 | 0.637 |
| Random Forest | M4 | 0.879 |
| Random Forest | M5_SRC | 0.910 |
| Random Forest | M5_DST | 0.846 |
| Random Forest | M6 | 0.895 |
| LightGBM | ALL26 | 0.415 |
| LightGBM | M3 | 0.415 |
| LightGBM | M4 | 0.498 |
| LightGBM | M5_SRC | 0.908 |
| LightGBM | M5_DST | 0.482 |
| LightGBM | M6 | 0.895 |
| Both models | THREE / FIRST_SWITCHED only | 0.205 baseline |

The three-field condition and `FIRST_SWITCHED` alone were no better than the class-prior baseline in the eligible folds. Removing the three fields while retaining `FLOW_ID` improved Random Forest in three of four eligible folds; removing all four improved it in all four. For LightGBM, the decisive change was removing `L4_SRC_PORT`: PortScan recall changed from 0.006/0.001/0.001/0.004 to 0.9998/0.9999/0.9994/1.0000 across the four folds. The result is an observed within-dataset association, not proof of leakage or causation.

### 6.4 Source and destination ports

Under P1, removing either port slightly reduced macro-F1 while attack recall remained at least 0.999. Under P2, the effects were asymmetric. Relative to M4, M5_SRC produced the highest recorded means for both models (0.910 RF, 0.908 LightGBM), whereas M5_DST produced 0.846 and 0.482. Keeping the destination port reduced Normal false alarms relative to removing both ports, but this does not establish that destination-port information transfers to another network. Destination port remains a known shortcut candidate in the prior literature.

### 6.5 Error analysis

Stored seed-0 models were re-fitted for the documented diagnostic analyses; all 16 re-fitted models reproduced the stored confusion matrices exactly. In the LightGBM M4 hold-out cells, held-out PortScan rows resembled training PortScan on several traffic features but were assigned high Normal probabilities. The largest class-conditional shift was in `L4_SRC_PORT` (two-sample KS 0.50-0.58). This is consistent with sensitivity to period-specific source-port distributions, but does not identify a causal mechanism.

In the 15 March fold, all 516 DoS test rows were assigned to Normal by both models across feature conditions. Their distributions differed sharply from DoS rows in other eligible periods, including KS = 1.0 for six features. This is a fold-specific distribution observation; its operational meaning was not independently verified.

### 6.6 SHAP results

Across the 34 within-condition seed pairs, Kendall tau-b ranged from 0.743 to 0.973 and every pair shared four or five of its top five features. For the random-split and hold-out protocol comparisons made with the same seed, tau-b ranged from 0.78 to 0.97. These values support substantial rank agreement within the analysed records, but not a universal stability threshold.

Rank agreement did not imply similar attribution shares. In the LightGBM M4 hold-out condition, seed 0 versus seed 1 and seed 1 versus seed 2 had TVD values 0.865 and 0.859, with total attribution magnitude ratios 212.90 and 92.91. Seed 0 versus seed 2 had TVD 0.080 and magnitude ratio 2.29. The corresponding tau-b values remained 0.867, 0.858, and 0.973. Thus, rank ordering and attribution magnitude can diverge.

The stored SHAP records also support the narrower statement that, in the one examined hold-out fold, global attribution shares did not anticipate the observed effect of removing a feature group. This is a single-fold, limited-seed observation and is not a general predictive law.

## 7. Discussion

The central finding is protocol sensitivity. Counter/time-like fields and identifiers can be highly predictive under a random split while failing to transfer across export-file/period groups. Conversely, removing source port produced a large improvement for LightGBM in the file/period protocol but not in the random split. The same feature can therefore appear useful, harmful, or neutral depending on what variation the test protocol requires the model to handle.

The port results also show why “remove metadata” is not a sufficient analysis. Source and destination ports behaved differently, and removing both was not optimal for the recorded file/period means. This does not recommend retaining destination port in operational NIDS: the result is confined to one dataset and may reflect dataset-specific associations.

The SHAP analysis adds a separate methodological result. Similar feature rankings across seeds do not guarantee similar attribution shares, and neither ranking agreement nor share agreement establishes performance transfer. Explanation stability should therefore be reported alongside the evaluation protocol and ablation results rather than treated as a substitute for held-out generalization.

Relative to XAI-IDS, our work changes the question from “which features are important in the published pipeline?” to “which apparent feature associations persist when the data grouping and feature set change, and what can SHAP actually support about them?” This is an empirical extension of the XAI-IDS case, not a claim that the original authors’ method or intentions were incorrect.

## 8. Limitations and threats to validity

The study uses one dataset version and a 1% sample because full-data training was infeasible on the available hardware. The models are two untuned model families. The main hold-out uses four eligible folds from the same network, attackers, victims, and dataset. It is not a temporal evaluation because the calendar-time interpretation of the fields was not validated and training includes later recorded periods. It is not cross-network evaluation.

Seed variability is non-negligible in some hold-out cells; means must be read with the reported ranges. Confidence intervals over the four folds were not computed. The E24-E28 reruns cover four individual cells, not the full experiment matrix. The E29 analysis uses stored SHAP records and does not resolve the missing LightGBM seed-1 SHAP condition. The SHAP background, sample size, and alternative explanation settings were not varied.

The literature search was targeted rather than systematic. The full text of Komisarek et al. (2022) was not consulted, the publisher version of D'hooge et al. (2022a) was not compared with the accepted manuscript, and the published version of Arreche et al. (2026) requires author verification against the arXiv text used here. These limitations constrain provenance and novelty claims.

## 9. Conclusion

This study shows, within the inspected Simargl2022 files and controlled scope, that feature importance in NIDS is inseparable from the evaluation protocol. Counter/time-like fields and `FLOW_ID` were highly predictive under a random split but did not transfer as standalone signals to the export-file/period hold-out. Removing `FLOW_ID` and the counter/time-like fields substantially improved Random Forest hold-out performance, while removing source port substantially improved LightGBM. Destination-port removal did not improve the recorded hold-out means. Stored SHAP rankings were often similar across seeds, but attribution shares could differ substantially, so rank stability cannot be used as evidence of explanation magnitude stability or generalization.

The resulting contribution is an independent, protocol-sensitive analysis of the XAI-IDS case, combining dataset auditing, controlled feature ablation, asymmetric port tests, and a bounded SHAP re-analysis. The conclusions are empirical and dataset-specific. They establish neither data leakage nor causation, and they do not justify temporal, cross-network, or universal claims.

## Declarations

- **Author contributions:** [AUTHOR CONTRIBUTIONS / CRediT — AUTHOR DECISION REQUIRED]
- **Funding:** [FUNDING STATEMENT — AUTHOR DECISION REQUIRED]
- **Conflicts of interest:** [CONFLICTS OF INTEREST — AUTHOR DECISION REQUIRED]
- **Ethics:** [INSTITUTIONAL ETHICS REVIEW OR EXEMPTION — INSTITUTIONAL DECISION REQUIRED. The inspected files contain IP addresses.]
- **Data availability:** [DECIDE WHETHER RAW, ROW-LEVEL, OR ONLY AGGREGATED DATA MAY BE SHARED; PROVIDE THE ACTUAL ACCESS STATEMENT.]
- **Code availability:** [CODE LICENSE, REPOSITORY URL, AND ARCHIVAL DOI — AUTHOR DECISION REQUIRED]
- **Generative AI use:** [VENUE-COMPLIANT STATEMENT — AUTHOR/EDITORIAL POLICY DECISION REQUIRED]
- **Original-author/data-publisher communication:** [DECIDE WHETHER AND WHEN TO CONTACT THEM; NO CONTACT HAS BEEN MADE.]

## Remaining verification items before submission

1. Insert author names, affiliations, corresponding author, and CRediT roles.
2. Decide the target venue and apply its format, word limits, declarations, and AI-use policy.
3. Obtain the institutional ethics determination or exemption statement.
4. Decide the permitted data-sharing scope for IP addresses, row identifiers, and SHAP outputs.
5. Select a code license, create/confirm the repository, and insert a real archival DOI if one exists.
6. Fill the funding and conflict-of-interest statements.
7. Add the `ntop` access date.
8. Verify the published version of Arreche et al. (2026) against the cited arXiv tables.
9. Decide whether to contact the XAI-IDS authors and dataset publisher; do not describe this as completed until it occurs.
10. Apply the selected journal’s reference, table, figure, and supplementary-material requirements.

## References

Apruzzese, G., Laskov, P., & Schneider, J. (2023). SoK: Pragmatic assessment of machine learning for network intrusion detection. *2023 IEEE European Symposium on Security and Privacy*, 592-614.

Arp, D., Quiring, E., Pendlebury, F., Warnecke, A., Pierazzi, F., Wressnegger, C., Cavallaro, L., & Rieck, K. (2022). Dos and don'ts of machine learning in computer security. *31st USENIX Security Symposium*, 3971-3988.

Arreche, O., Guntur, T., & Abdallah, M. (2024). XAI-IDS: Toward proposing an explainable artificial intelligence framework for enhancing network intrusion detection systems. *Applied Sciences, 14*(10), 4170. https://doi.org/10.3390/app14104170

Arreche, O., Guntur, T. R., & Abdallah, M. (2026). XAI-based feature selection for improved network intrusion detection systems. *IEEE Transactions on Networking, 34*, 7047-7062. [Published-version table verification required; the present study consulted arXiv:2410.10050.]

Breiman, L. (2001). Random forests. *Machine Learning, 45*, 5-32.

D'hooge, L., Verkerken, M., Volckaert, B., Wauters, T., & De Turck, F. (2022a). Establishing the contaminating effect of metadata feature inclusion in machine-learned network intrusion detection models. *DIMVA 2022*, 23-41.

D'hooge, L., Verkerken, M., Wauters, T., Volckaert, B., & De Turck, F. (2022b). Discovering non-metadata contaminant features in intrusion detection datasets. *PST 2022*, 1-11.

D'hooge, L., Verkerken, M., Wauters, T., Volckaert, B., & De Turck, F. (2023a). Castles built on sand: Observations from classifying academic cybersecurity datasets with minimalist methods. *IoTBDS 2023*, 61-72.

Flood, R., Engelen, G., Aspinall, D., & Desmet, L. (2024). Bad design smells in benchmark NIDS datasets. *2024 IEEE European Symposium on Security and Privacy*, 658-675.

Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q., & Liu, T.-Y. (2017). LightGBM: A highly efficient gradient boosting decision tree. *Advances in Neural Information Processing Systems 30*.

Warnecke, A., Arp, D., Wressnegger, C., & Rieck, K. (2020). Evaluating explanation methods for deep learning in security. *European Symposium on Research in Computer Security*, 655-674.

## Türkçe özet

Bu çalışma, XAI-IDS makalesinin yalnızca yeniden üretimi değildir; aynı veri dosyalarında özelliklerin farklı değerlendirme protokollerindeki taşınabilirliğini inceler. Bağımsız denetim, kontrollü özellik çıkarma, dosya/dönem dışı tutma, kaynak/hedef port karşılaştırması ve kayıtlı SHAP çıktılarının tohum bazında yeniden analizi birlikte kullanılmıştır. Sayaç/zaman benzeri alanlar rastgele bölmede güçlü olsa da dosya/dönem dışı değerlendirmede tek başına sınıf önceliği taban çizgisini aşmamıştır. `FLOW_ID` ve bu alanların çıkarılması Random Forest için, kaynak portun çıkarılması ise özellikle LightGBM için dosya/dönem sonuçlarını yükseltmiştir. SHAP sıraları çoğu karşılaştırmada benzer olsa da katkı payları bazı tohumlarda büyük ölçüde ayrışmıştır. Sonuçlar tek veri kümesi, %1 örneklem, iki ayarlanmamış model ailesi ve dört uygun hold-out katlamasıyla sınırlıdır; veri sızıntısı, nedensellik, zamansal genelleme veya başka ağlara genelleme kanıtlamaz.
