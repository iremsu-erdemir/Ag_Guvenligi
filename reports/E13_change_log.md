# E13 — Değişiklik Günlüğü

Tarih: 18 Ekim 2026.

**Dosyalar:**
- Yeni taslak: `reports/E13_manuscript_revision.md`.
- Temel alınan taslak: `reports/E11_manuscript_revision.md` (değiştirilmedi).
- Uygulanan denetim: `reports/E12_final_quality_audit.md` ve `results/E12/numeric_claim_check.csv`.

**Yöntem:**
- Yeni taslak, E11 metninden **tam metin eşleşmeli değiştirmelerle** üretildi. Her eski ifadenin E11'de tam olarak bir kez bulunması zorunlu tutuldu: 59 değiştirme, ardından 5 küçük ifade düzeltmesi.
- Yeni deney, model eğitimi, veri toplama veya model seçimi yapılmadı.

**Kaynak kısaltmaları:**
- **E12A**: `reports/E12_final_quality_audit.md`
- **E12N**: `results/E12/numeric_claim_check.csv`
- **E12C**: `results/E12/citation_verification.md`

## 1. E0 ile E1–E9 protokollerinin ayrılması
| # | E12'deki sorun | Eski ifade (özet) | Yeni ifade (özet) | Kaynak | Neden gerekli |
|---|---|---|---|---|---|
| 1.1 | M2 / E0h: veri boyutu | §4.2: "Data used in our experiments … 243,743 rows" | §4.2 üç maddeye ayrıldı. **Sampling:** %1 örneklem 301.472 satır (Normal 195.731 / DoS 64.102 / PortScan 41.639). **E0:** bu örneklem, kayıt düzeyinde tekilleştirme yapılmadan; betiklerin kendi `drop_duplicates` adımı protokol içinde. **E1–E9:** tekilleştirme sonrası 243.743 satır | `reports/E0_report.md` §2; `results/E0/runs.jsonl` (`sample_rows`); `results/data_audit/e3_diagnostics.json` (`E1_dataset`) | E0 farklı veriyle yapılmıştı; eski metin bunu gizliyordu |
| 1.2 | M1: ön işleme | §5: "MinMax scaling and random oversampling … fitted on training data only" (tek protokol gibi) | §5 girişinde iki protokolün karıştırılmaması gerektiği belirtiliyor. **§5.1 Reproduction protocol (E0):** tüm örneklemde x/\|max\| ölçekleme (bölmeden önce); ölçeklenmiş özellik+etiket üzerinde tekilleştirme; tabakasız bölme (RF 0,80 / LGBM 0,70 / DNN 0,60); **eğitim ve test** kümesine oversampling; oversample edilmiş testte birleştirilmiş metrikler; kod hiperparametreleri; tohum 0–4. **§5.2 Controlled protocol (E1–E9):** önce bölme, ölçekleme ve oversampling yalnızca eğitimde, doğal test, otomatik kontroller | `configs/e0.json` (`variants.R`, `models`); `reports/E0_report.md` §3–4; `reports/E3_data_diagnostics.md` l.106; `reports/E1_report.md` l.19–21 | E12'nin en önemli bulgusu. E0'daki ölçekleme ve test oversampling'i yumuşatılmadan açıkça yazıldı |
| 1.3 | M1: karşılaştırma uyarısı | Yok | §5.1 "Why the results need care": tüm örneklemde ölçekleme test bilgisini kullanır; test oversampling test satırlarını çoğaltır ve sınıf oranlarını değiştirir; birleştirilmiş formüller F1'i mikro doğruluğa eşitler. E0 değerleri §6.2–6.4 ile karşılaştırılamaz ve RQ2–RQ4 için kanıt değildir | Aynı | Kullanıcı talebi: E0 ile standart protokolün doğrudan karşılaştırılmasının neden dikkat gerektirdiği açıklanmalıydı |
| 1.4 | M1 | §6.1: "Our reproduction (pipeline order of the code; 1% sample; same pooled formulas)" | "E0 protocol, Section 5.1: 301,472-row sample without record-level de-duplication, full-sample scaling, oversampled test sets, pooled formulas … not comparable with Sections 6.2–6.4" | Aynı | Okuyucu §6.1'de hangi protokolün kullanıldığını görmeli |
| 1.5 | M1 | Özet'te E0 yoktu | Özet ve Türkçe özete (A) altında E0 maddesi: protokol adımları, RF/DNN üretildi, LightGBM top-15 üretilemedi, karşılaştırılamaz. (B)/(C) paragrafına "scaling and oversampling fitted on training data only and natural test distributions" eklendi | `reports/E0_report.md` §1 | İki protokolün ayrımı özette de görünmeli |
| 1.6 | M1 | §10'da yoktu | Internal validity: "*Two protocols:* … only the controlled protocol (E1–E9) supports the experimental conclusions" | — | Sınırlılık olarak da belirtilmeli |
| 1.7 | — | §5 reproducibility | E0 DNN için TensorFlow 2.20 eklendi | `reports/E0_report.md` §4 | Yazılım tam listesi |

## 2. Sayısal ve yöntemsel düzeltmeler
| # | E12'deki sorun | Eski ifade (özet) | Yeni ifade (özet) | Kaynak | Neden gerekli |
|---|---|---|---|---|---|
| 2.1 | M3 (aşırı genelleme) | Özet: "…held out, these models were no better than a class-prior baseline" | "…models using the three fields together or FIRST_SWITCHED alone were no better…; the other two fields were not tested alone under the hold-out". Aynı düzeltme Türkçe özette, §6.3 başlığında ve §9 RQ2'de yapıldı; Sonuç'a "(tested together, and FIRST_SWITCHED alone)" eklendi | `results/E5/per_run.csv` (koşullar: ALL26, M3, M4, THREE, FS) | LS-only ve TFE-only P2'de test edilmedi |
| 2.2 | §2 madde 9 | §6.1: "`DNN_final.py` raises a KeyError as published" | "*Script that cannot run as published (static reading):* uses `df['PROTOCOL_MAP']`, which is not among the columns it reads, so it would raise a KeyError. This was established by reading the code; the script was not executed." | `docs/code_audit.md` l.16, l.36 | Kodun çalıştırıldığı izlenimi kaldırıldı |
| 2.3 | D22 / M5 | §4.3: "attacks occur in fixed daily windows (about 09:00–12:00 … 08:20–10:55 UTC)" | "attack flows of every day fall within about 08:00–12:00 UTC, but start times and durations differ between days" + gün bazlı aralıklar + "observations about the values, not validated capture times" | `results/data_audit/e3_diagnostics.json` (`hour_of_day_quantiles_under_epoch_utc_hypothesis`, min/max) | Pencereler sabit değil; epoch yorumu doğrulanmamış |
| 2.4 | D21 | §4.3: "daily minima of the DoS files differ by about 86,400 s" | "the minima of four of the five consecutive DoS file pairs differ by 86,399–86,401 s (the 15→16 March pair differs by 76,668 s)" | `e3_diagnostics.json` (`min_FIRST_SWITCHED_per_file`) | Değer 5 çiftin 4'ünde geçerli |
| 2.5 | M5 (§9) | §9: "consistent with the documented data-generation process: attacks in fixed daily windows…" | §9 RQ2: "consistent with the data properties described in Sections 4.3 and 6.3" + "under the unvalidated epoch reading … morning windows whose start times and durations vary by day" + "we do not interpret them as capture times" + "evidence comes from a 1% sample and four eligible folds" | Aynı; `reports/E1_report.md` §5 (dönemler arası FLOW_ID aralığı örtüşmemesi) | "documented" yanlıştı; zaman alanları doğrulanmamış |
| 2.6 | Talep 4 (§9 DoS yorumu) | §9'da yoktu; §7'de "This suggests completed TCP sessions…" | §7: "compatible with completed TCP sessions …; we did not verify this further". §9'a temkinli paragraf: farkın nedeni (saldırı yapılandırması, kayıt koşulları, etiketleme) bilinmiyor; zaman alanlarından sonuç çıkarılmıyor | `results/error_analysis/error_analysis.json` (`rf_dos_0315`); `reports/error_analysis_report.md` l.61 | Sınırlı örneklem ve doğrulanmamış alanlar nedeniyle ihtiyat |
| 2.7 | X13 | §7: "No training DoS has this profile" | "The training DoS rows of this fold come from the other periods, whose distributions do not overlap with these rows on the six features"; "In our 1% sample, their distribution differs completely…" | `error_analysis.json` (`ks_0315_DoS_vs_other_eligible_DoS`: altı özellikte KS = 1,0) | Evrensel yokluk iddiası kaldırıldı; gözlenen dağılım farkı anlatılıyor |
| 2.8 | X12 | §7: "with P(Normal) = 1.0" | "(median P(Normal) = 1.0)" | `error_analysis.json` (`P(Normal)_median`) | Kaynak medyan saklıyor |
| 2.9 | X5 | §7: "P(Normal) ≈ 0.98–0.999" | "a median P(Normal) of 0.98–0.999 (per fold and seed)" | `error_analysis.json` (`lgbm_portscan`) | Aynı gerekçe |
| 2.10 | — | §7: "the error persisted in every feature condition" | "…(DoS recall 0.0 for both models in all conditions)" | `results/E5/per_class_by_fold.csv`; `results/E8/per_run_fold.csv` | E12'de doğrulanan dayanak eklendi |
| 2.11 | M8 | §9: "the destination port reduced Normal↔DoS confusion under both protocols" | §9 RQ3: "removing the destination port increased Normal→DoS errors under both protocols". §6.4'e P2 sayıları eklendi (RF 73→2.180; LightGBM 103→2.238) | E12N `P2dst`; `results/E7|E8/fold/runs.jsonl` | Yalnızca Normal→DoS yönü doğrulandı |
| 2.12 | P2m_RF_M4 | 0.880 (Özet, Tablo 3, Tablo 4, Türkçe özet) | 0.879 (dört yerde) | E12N; `results/E5/per_run.csv` (0,87948) | Çift yuvarlama hatası |
| 2.13 | P2i | "+0.37 to +0.46" | "+0.36 to +0.46" | E12N (en küçük kazanç +0,3648) | Yuvarlama |
| 2.14 | S19 | "all others ≤0.004" | "all others <0.005" | E12N (en büyük kalan pay 0,0043) | ≤0,004 yalnızca yuvarlamayla doğru |
| 2.15 | §2 madde 11 | Tablo 4 sütunları: "File-out mean macro-F1", "(file-out mean)" | "File-out macro-F1, mean of 4 eligible folds" ve "Normal false-alarm rate, mean of 4 eligible folds"; tablo açıklamasına "means over the four eligible folds (15, 16, 19, 20 March) and five seeds" | `results/E8/summary_tables.md` | Altı katlamayı temsil ediyormuş gibi okunmamalı |
| 2.16 | §2 madde 11 | Özet: "raised LightGBM's mean" | "raised LightGBM's four-fold mean" (Türkçe: "dört katlama ortalaması") | Aynı | Aynı |
| 2.17 | Talep 6 (tohum değişkenliği) | Tablo 3 notu: "All other eligible cells varied little across seeds"; §5: "seeds … vary only model and oversampling randomness" | Not: "Seed variability was therefore not small in every cell; the means of these cells should be read with their ranges". §5.2: "it was not small in every cell (Section 6.3)". §10'daki "small in most P2 cells, but large in three eligible cells" korundu | `results/E5/per_run.csv`; `results/E8/per_run_fold.csv` | Her koşulda küçük olduğu izlenimi verilmemeli |
| 2.18 | M4 | §6.2: "exceeded the strongest single traffic feature (flow duration)" | "exceeded the top-ranked K-best traffic feature (flow duration), used as a single-feature control … Other single traffic features were not tested" | `docs/E1_design.md` l.31 | "En güçlü" test edilmedi |
| 2.19 | §2 madde 1 / P2l | §6.3: "M4 improved RF in all four eligible folds" | "…relative to ALL26 (and to M3)…" | E12N `P2l` (her iki referansa göre 5/5) | Referans belirtilmeli |
| 2.20 | M9 / S20 | §5: "300 … per class (900; 267 and 272 rows …)"; §10: "class-balanced" | §5.2: 267/272'nin toplam olduğu ve tam sınıf dengeli olmadığı; §10 notu güncellendi | `results/E6/shap_runs.jsonl`; `reports/E3_E6_report.md` l.18 | İfade kesinliği |
| 2.21 | §2 madde 6 | Özet: "Global attribution shares did not anticipate…"; §9 RQ3 genel ifade | "In the one hold-out fold examined, …" (Özet, Türkçe özet, §9 RQ4) | `reports/E3_E6_report.md`; `reports/E9_SHAP_source_port_report.md` | Kanıt tek katlamaya dayanıyor |
| 2.22 | §2 madde 5 | Sonuç: "Removing them while keeping the destination port gave the best file-out results for both models in our setting." | "…gave the highest mean file-out macro-F1 among the tested conditions for both models; this is a within-dataset observation and not a recommendation to retain the destination port, a known shortcut candidate" | Tablo 3; E12C (D'hooge 2022a, özet) | Öneri gibi okunmamalı |
| 2.23 | §4 (sonuçta sınırlılık) | Sonuçta sınırlılık cümlesi yoktu | "These conclusions rest on one dataset version, a 1% record-level de-duplicated sample, two untuned model families and four eligible hold-out folds; the hold-out is neither temporal nor cross-network, and no result establishes leakage or causation." Özet ve Türkçe özet "Scope/Kapsam" paragraflarına da eklendi | E12A §4 | Sınırlılıklar sonuçta da korunmalı |
| 2.24 | Talep 5 (17 Mart) | §6.3'teki düzeltilmiş 17 Mart ifadesi | **Değiştirilmedi:** "In the 17 March fold their predictions were not single-class, but macro-F1 (0.18–0.23) was below the class-prior baseline (0.29)." | E12N `P2b` | Korunması istendi |
| 2.25 | Talep 8 | DNN MCC, eğitim doğruluğu, iterasyon | **Değiştirilmedi** (zaten doğruydu): MCC 0.978; "≥0.996"; "0.38–0.87 within the first 10 … (0.37–0.87 up to iteration 25) … about 0.001 at iteration 100" | E12N `E0c`, `X1`–`X4` | E12'de doğrulandı |
| 2.26 | — | §5.1'de "leakage-free protocol would avoid" (ilk E13 sürümü) | "two steps that the controlled protocol avoids (scaling on the full sample and oversampling of test sets)" | — | Kanıtsız "leakage" etiketinden kaçınmak için |

## 3. Başlık, araştırma soruları ve katkı yapısı
| # | E12'deki sorun | Eski | Yeni | Neden |
|---|---|---|---|---|
| 3.1 | §4 başlık | "Auditing Identifier-Like Features in an Explainable NIDS Pipeline: Controlled Ablation and Export-File Hold-Out Evaluation on RoEduNet-SIMARGL Data" | Çalışma başlığı: "Auditing Identifier-Like Features in an Explainable Network Intrusion Detection Pipeline", **nihai değil** olarak işaretlendi. Alternatifler `reports/E13_remaining_issues.md` §2'de | Denetim katkısını öne çıkarmak; son karar yazara ait |
| 3.2 | §4 RQ sırası | RQ1 alanlar, RQ2 portlar, RQ3 SHAP, RQ4 denetim | RQ1 denetim, RQ2 alanlar/protokol, RQ3 portlar, RQ4 SHAP. Katkı eşlemesi: A→RQ1; B→RQ2, RQ3; C→RQ2, RQ4. §9 bu sırayla yeniden düzenlendi | Ana katkı ilk sırada |
| 3.3 | §4 bölüm başlıkları | §6.1 "Contribution A — … (RQ4)"; §6.2 "Contribution B — Random split"; §6.3 "Contribution C — …"; §6.4 "Contribution B — …"; §8 "Contribution C — SHAP" | §6.1 "Audit and reproduction (A; RQ1)"; §6.2 "Ablation under the random split (B; P1; RQ2)"; §6.3 "Ablation under the export-file/period hold-out (B, C; P2; RQ2)"; §6.4 "Separate port effects (B; RQ3)"; §8 "SHAP analyses (C; RQ4)" | B ve C karışıyordu |
| 3.4 | §4 katkı konumu | "Contribution A is the core of the study; B and C are tests derived from it." | "…B and C are experimental examinations derived from it: they test whether fields that the audit identifies as identifier-like carry signal that transfers beyond a random split. They introduce no new method." Özet: "(main contribution)" ve "Experiments derived from the audit"; Giriş son paragrafı ve Sonuç ilk cümlesi denetimle başlıyor | Ana katkı açık olmalı; yeni yöntem iddiası yok |
| 3.5 | — | Katkı A maddeleri | "a reproduction of the published figures under the scripts' own protocol (Section 5.1)" eklendi | E0, denetimin parçası |

## 4. Literatür ve atıflar
| # | E12'deki sorun | Eski | Yeni | Kaynak |
|---|---|---|---|---|
| 4.1 | A-1 | "One of its explanations (Fig. 4) carries the authors' note…" | "The explanation text inside one of its figures (Fig. 4) states…" | E12C (PDF s. 18, şekil görseli) |
| 4.2 | A-2 | Özet: "The code reads the Simargl2022 files, a later dataset (Komisarek et al., 2022)" | "…the Kaggle 'Simargl2022' files, which a dataset survey attributes to a later dataset paper (Komisarek et al., 2022; Goldschmidt & Chudá, 2025)". §4.1'e: "(abstract consulted; the full text, including its feature definitions, could not be accessed)" ve bağlantının dayanağı. Türkçe özet de buna göre güncellendi | E12C |
| 4.3 | TON 2026 sürümü | "In the arXiv version of a later … study" | "In the arXiv version (arXiv:2410.10050) … we did not read the published version." Yazar doğrulama işareti korundu | E12C §3 |
| 4.4 | A-3 | "(nProbe documentation)" | "(ntop, n.d.)"; RFC 3954 maddesine "(Claise, 2004)". `[ACCESS DATE]` yer tutucusu korundu | E12C §1 #24 |
| 4.5 | A-4 | Cantone, Goldschmidt, Sarhan 2021/2022 künyelerinde sürüm notu yoktu | "(content cited from arXiv:2402.10974 …)", "(… arXiv:2502.06688)", "(… arXiv:2101.11315)", "(… arXiv:2104.07183)". Metinde Cantone ve Sarhan için "(arXiv versions read)"; Goldschmidt için "(arXiv version of the survey read)" | `docs/literature/E10`, `E11` TXT başlıkları |
| 4.6 | Erişim sınırları | Komisarek ve D'hooge 2022a künyeleri notsuz | Kaynakçaya "(abstract consulted)" eklendi; Komisarek için "[AUTHOR VERIFICATION REQUIRED: bibliographic details]" (yerel künye kaydı yok). §2 sonuna iki kaynağın yalnızca özet düzeyinde okunduğu eklendi | E12C §1 #11, #20 |
| 4.7 | Sistematik tarama | §2 ve §10'da belirtiliyordu | Korundu ve genişletildi | — |
| 4.8 | Dergi beyanları | Yoktu | Kaynakçadan önce "Declarations" bölümü; **yalnızca yer tutucular** (katkılar, finansman, çıkar çatışması, veri/kod erişimi, yapay zekâ kullanımı, etik) | E12 `unresolved_author_checks.md` A8–A9 |

## 5. Türkçe özet
Türkçe özet yeniden yazıldı; İngilizce özetle aynı yapıda:
- (A) denetim, E0 maddesi dahil;
- (B)/(C) deneyler, "yalnızca eğitim verisine" ifadesi dahil;
- M3 düzeltmesi;
- 0,879 ve "dört katlama ortalaması";
- "incelenen tek dosya dışı katlama";
- genişletilmiş kapsam paragrafı.

Ayrıca "sınıf öncelikli referans model" → "sınıf önseli (class-prior) referans modeli". Anahtar kelimeler değişmedi.

## 6. Değiştirilmeyen noktalar (bilinçli olarak)
- Tablo 2 ve Tablo 3'ün diğer hücreleri; Tablo 4'ün diğer hücreleri; E9 başarısız koşu anlatımı; 17 Mart ifadesi; XAI-IDS metrik cebiri; zaman alanı uyarıları; "temporal değil" ifadeleri.
- Yer tutucular (yazar, kurum, e-posta, hedef dergi, depo, arşiv DOI'si, erişim tarihi, yazar kararı ve doğrulama işaretleri) uydurulmadı; korundu.
