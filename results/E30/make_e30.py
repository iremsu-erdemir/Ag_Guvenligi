"""E30: build reports/E30_manuscript_revision.md from reports/E20_manuscript_revision.md by exact-match
replacements (each old string must occur exactly once in E20). E20 is only read.
Also writes results/E30/change_matrix.csv. Refuses to overwrite existing outputs.
Evidence: reports/E29_SHAP_seedwise_similarity_report.md and results/E29/*.csv (re-analysis of stored
SHAP records; no new SHAP values, no training)."""
import csv
import hashlib
from pathlib import Path

SRC = Path("reports/E20_manuscript_revision.md")
DST = Path("reports/E30_manuscript_revision.md")
CM = Path("results/E30/change_matrix.csv")
for p in (DST, CM):
    assert not p.exists(), f"refusing to overwrite {p}"
E20_SHA = "c41f755de4c22203aad7c8369b08a1f9c96e84a31b86f7dba3839d67b05d114b"
raw = SRC.read_bytes()
assert hashlib.sha256(raw).hexdigest() == E20_SHA, "E20 draft is not the expected version"
text = raw.decode("utf-8")

E29R = "reports/E29_SHAP_seedwise_similarity_report.md"
SW = "results/E29/seedwise_similarity.csv"
SC = "results/E29/seedmatched_cross_condition.csv"
SS = "results/E29/seedwise_share_comparison.csv"
CV = "results/E29/e20_claim_values.csv"

CH = [
    # (id, section, old, new, rationale, evidence, e29_claim)
    ("X1", "Header note",
     "*Revised draft (E20), 18 October 2026. Supersedes `reports/E19_manuscript_revision.md`, which is kept unchanged. E20 only states the seed scope and aggregation of SHAP rank comparisons (Abstract, Section 5.2, Section 8, Section 9, Türkçe Özet); see `reports/E20_change_log.md`. No experiment was re-run, no rank coefficient was recomputed and no numerical result was changed.*",
     "*Revised draft (E30), 19 October 2026. Supersedes `reports/E20_manuscript_revision.md`, which is kept unchanged. E30 only adds seed-wise SHAP rank and share comparisons from a re-analysis of the stored SHAP records (E29) and narrows the related wording (Abstract, Section 5.2, Section 8, Section 9, Section 10, Türkçe Özet); see `reports/E30_change_log.md`. No experiment was re-run, no model was trained, no SHAP value was recomputed, and no previously reported number was changed.*",
     "Traceability", "reports/E30_change_log.md", ""),
    ("X2", "Abstract, Explanations",
     "**Explanations.** TreeSHAP attribution rankings were stable across seeds and similar across protocols even when performance differed strongly; attribution shares, however, differed strongly between seeds for one LightGBM model.",
     "**Explanations.** In the analysed SHAP records (random split and one hold-out fold, three seeds), TreeSHAP attribution rankings were largely similar between seeds (pairwise Kendall τ_b 0.74–0.97) and between protocols for the same seed (0.78–0.97), also where performance differed strongly. Similar rankings did not imply similar attribution shares: for one LightGBM model, shares and total attribution magnitudes differed strongly between seeds.",
     "E29 C1 partially supported: 'stable/similar' had no stated range or scope; seed-wise ranges and the rank/share distinction added",
     f"{E29R} §2, §3, §5, §6 (C1, C2); {SW}; {SC}; {SS}", "C1, C2"),
    ("X3", "§5.2 Explanations, Measures",
     "Comparisons between protocols, feature sets and models use importances averaged over the available seeds before ranking, so seeds with larger attribution magnitudes weigh more in these comparisons.",
     "Comparisons between protocols, feature sets and models use importances averaged over the available seeds before ranking, so seeds with larger attribution magnitudes weigh more in these comparisons. A later re-analysis of the stored SHAP values (no SHAP value was recomputed) adds: (i) all 34 within-condition seed pairs (eight ALL26/M4 conditions with three pairs each; four M5_SRC conditions with three pairs each, except one pair for LightGBM in fold 19 March); (ii) τ_b without the features whose importance is zero in both compared runs; (iii) the same comparisons between protocols, feature sets and models for each seed separately; and (iv) for attribution shares, the total variation distance ½ Σ_f |share_a − share_b| and the ratio of total attribution magnitudes (Σ_f mean |SHAP|) between two seeds of the same model.",
     "Method for the new seed-wise values must be stated; E29 is a re-analysis, not a new experiment",
     f"reports/E29_preflight_audit.md §3; {E29R} §1", "C3"),
    ("X4", "§8 Rankings stay similar",
     "- *Rankings stay similar while performance differs:* rankings were stable across seeds (pairwise Kendall τ_b, mean 0.80–0.95) and similar between P1 and P2 (τ_b 0.84–0.89), even though ALL26 performed much worse in fold 19 March. The P1–P2 values are computed on seed-averaged importances; for the LightGBM M4 model in fold 19 March this average is dominated by seeds 0 and 2 (see below).",
     "- *Rankings stay similar while performance differs:* over the 24 seed pairs of the eight ALL26/M4 conditions, pairwise Kendall τ_b was 0.74–0.97 (condition means 0.80–0.95), and two seeds shared at least four of their top-5 features in every pair. Rankings were also similar between P1 and P2 (τ_b 0.84–0.89 on seed-averaged importances; 0.78–0.97 when each seed is compared under both protocols), even though ALL26 performed much worse in fold 19 March. For the LightGBM M4 model in fold 19 March, the seed-averaged values are dominated by seeds 0 and 2 (see below).\n"
     "- *Features with zero importance:* MIN_IP_PKT_LEN, MAX_IP_PKT_LEN, TOTAL_PKTS_EXP and TOTAL_BYTES_EXP had an importance of exactly zero in every analysed SHAP record. These ties raise τ_b. Without the features that are zero in both compared runs, τ_b was lower in every seed pair (by 0.01–0.10, mean 0.042; range 0.65–0.96 over all 34 pairs). The lower values reflect the set of compared features; they are not by themselves evidence of less stable models.",
     "E29 C4/C5 partially supported: seed-pair range, same-seed P1–P2 range and the zero-importance tie effect were not stated",
     f"{E29R} §2, §5, §6 (C4, C5); {SW}; {SC}; {CV}", "C4, C5"),
    ("X5", "§8 Model dependence",
     "RF and LightGBM rankings agreed only moderately (τ_b 0.53–0.62, on seed-averaged importances).",
     "RF and LightGBM rankings agreed only moderately (τ_b 0.53–0.62 on seed-averaged importances; 0.48–0.65 for the same seed, ALL26 and M4).",
     "E29 C6 supported; seed-wise range added for consistency with X4", f"{E29R} §5, §6 (C6); {SC}", "C6"),
    ("X6", "§8 RF (M5_SRC vs. M4)",
     "rankings of the 21 shared features changed little (τ_b 0.93–0.96).",
     "rankings of the 21 shared features changed little (τ_b 0.93–0.96 on seed-averaged importances; 0.88–0.96 for the same seed).",
     "E29 C7 partially supported: seed 1 lower (0.88 / 0.90)", f"{E29R} §5, §6 (C7); {SC}", "C7"),
    ("X7", "§8 P1–P2 agreement after removal",
     "agreement increased after removing the source port (RF, seeds 0–2: τ_b 0.849→0.912; LightGBM, seeds 0–2 under P1 and seeds 0 and 2 in fold 19 March: 0.867→0.922).",
     "agreement increased after removing the source port (RF, seeds 0–2: τ_b 0.849→0.912; LightGBM, seeds 0–2 under P1 and seeds 0 and 2 in fold 19 March: 0.867→0.922). The increase also holds for each seed compared separately (RF: 3 of 3 seeds; LightGBM: both available seeds).",
     "E29 C9 supported; seed-wise direction added", f"{E29R} §5, §6 (C9); {CV}", "C9"),
    ("X8", "§8 Rank measures can hide concentration",
     "- *Rank measures can hide concentration:* the M4–M5_SRC rank agreement for LightGBM in fold 19 March (seeds 0 and 2) was τ_b = 0.824 despite very different shares, so ranks must be read together with shares.",
     "- *Rank measures can hide concentration:* the M4–M5_SRC rank agreement for LightGBM in fold 19 March (seeds 0 and 2) was τ_b = 0.824 (0.84 and 0.80 for each seed) despite very different shares, so ranks must be read together with shares.\n"
     "- *The same holds between seeds:* for the LightGBM M4 model in fold 19 March, seed 1 agreed with seeds 0 and 2 in rank (τ_b 0.87 and 0.86), although the total variation distance between its share vector and theirs was 0.86 in both pairs (1 would mean disjoint shares) and total attribution magnitudes differed by factors of 213 and 93. Seeds 0 and 2 of this model differed by a factor of 2.3 in magnitude (distance 0.08). In the other 31 seed pairs, the distance was at most 0.11 and magnitudes differed by at most 4%. Why seed 1 differs is unknown; the models were not re-fitted.",
     "E29 §3: rank similarity is not share similarity; values tied to E29 definitions and seed pairs; cause not inferred",
     f"{E29R} §3, §6 (C10, C12); {SS}; {SW}", "C10, C12"),
    ("X9", "§9 RQ4",
     "Attribution rankings can be stable without being evidence of transfer, and stable rankings coexisted with seed-dependent attribution shares for one LightGBM model (Section 8).",
     "Attribution rankings can be similar without being evidence of transfer, and similar rankings coexisted with strongly seed-dependent attribution shares for one LightGBM model (Section 8). Rank agreement and share agreement therefore need to be reported separately.",
     "Rank similarity must not be used as a synonym for share similarity (E29 §7); 'stable' replaced by 'similar' for consistency with X2/X4",
     f"{E29R} §6 (C12), §7", "C12"),
    ("X10", "§10 Internal validity, SHAP",
     "the background has 200 rows, and neither choice was varied.",
     "the background has 200 rows, and neither choice was varied; Kendall τ_b is raised by four features with zero importance in every record (Section 8).",
     "Limitation of the rank measure (E29 S1)", f"{E29R} §2, §8", "C4"),
    ("X11", "§10 External validity, SHAP scope",
     "- *SHAP scope:* SHAP results cover one fold.",
     "- *SHAP scope:* SHAP results cover the random split and one hold-out fold (19 March) with three seeds (0–2); LightGBM M5_SRC in fold 19 March rests on two seeds. All seed-wise rank and share comparisons are re-analyses of these stored records.",
     "E29 scope: 3 seeds, 2 for one comparison, one fold", f"{E29R} §4, §8", ""),
    ("X12", "Türkçe Özet, Açıklamalar",
     "**Açıklamalar.** TreeSHAP önem sıralamaları, başarım güçlü biçimde değiştiğinde bile tohumlar arasında kararlı, protokoller arasında benzer kalmıştır; ancak bir LightGBM modelinde katkı payları tohumlar arasında belirgin biçimde farklılaşmıştır.",
     "**Açıklamalar.** İncelenen SHAP kayıtlarında (rastgele bölme ve bir dosya dışı katlama, üç tohum) TreeSHAP önem sıralamaları, başarım güçlü biçimde değiştiğinde de tohumlar arasında (çift bazında Kendall τ_b 0,74–0,97) ve aynı tohum için protokoller arasında (0,78–0,97) büyük ölçüde benzer kalmıştır. Sıralamaların benzer olması katkı paylarının benzer olduğu anlamına gelmemiştir: bir LightGBM modelinde katkı payları ve toplam katkı büyüklükleri tohumlar arasında belirgin biçimde farklılaşmıştır.",
     "Consistency with X2", f"{E29R} §6 (C1, C2)", "C1, C2"),
]

out = text
for cid, sec, old, new, *_ in CH:
    n = out.count(old)
    assert text.count(old) == 1 and n == 1, (cid, text.count(old), n)
    out = out.replace(old, new.replace("\n", "\r\n"))
DST.write_bytes(out.encode("utf-8"))  # keep E20 CRLF line endings
with open(CM, "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh, quoting=csv.QUOTE_ALL)
    w.writerow(["change_id", "section", "old_text", "new_text", "rationale", "evidence", "e29_claim_ids"])
    w.writerows(CH)
print(len(CH), "changes; E30 sha256:", hashlib.sha256(DST.read_bytes()).hexdigest())
